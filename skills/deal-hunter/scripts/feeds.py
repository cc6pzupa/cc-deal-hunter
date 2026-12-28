#!/usr/bin/env python3
"""Read RSS / Atom feeds as JSON / 读 RSS、Atom 源. Stdlib only.

  feeds.py --preset all|ai|bank|vps|software    built-in free sources, no login / 内置免费来源，不用登录
  feeds.py URL [URL ...] [--limit 20] [--days 7] [--grep "free|credit|免费"]
"""
import argparse
import datetime as dt
import email.utils
import json
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET

UA = "deal-hunter-skill/1.0"
# Free, no login, read successfully on 2026-12-28 / 免费、免登录，2026-12-28 实测能读: (category, url, keyword filter)
PRESETS = [
    ("ai", "https://rhinoloot.pages.dev/feed.xml", None),  # non-commercial use only; no query string (robots.txt) / 禁止商用，不带参数
    ("ai", "https://aicredits.tech/api/extension-deals", None),
    ("bank", "https://www.doctorofcredit.com/category/bank-account-bonuses/feed/", None),
    ("vps", "https://lowendbox.com/feed/", None),
    ("vps", "https://rss.nodeseek.com/", r"免费|白嫖|优惠|促销|首月|抽奖|送|free"),
    ("software", "https://www.gamerpower.com/rss/giveaways", None),
    ("all", "https://wool.eshop.us.ci/rss.xml", None),  # was empty on 2026-12-28 / 当天为空
]
ATOM = "{http://www.w3.org/2005/Atom}"


def when(s):
    if not s:
        return None
    try:
        t = email.utils.parsedate_to_datetime(s)
    except (TypeError, ValueError):
        try:
            t = dt.datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
        except ValueError:
            return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)  # naive = UTC, so it compares / 无时区按 UTC


def strip(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()[:800]


def read(url, limit, since, pat=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, */*"})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = r.read()
    out = []
    if raw.lstrip()[:1] == b"{":  # JSON list of deals (aicredits.tech) / JSON 格式的优惠列表
        for it in json.loads(raw).get("items", []):
            out.append({"title": strip(it.get("title")), "url": it.get("url") or "", "published": it.get("verified"),
                        "summary": strip(" · ".join(str(it[k]) for k in ("valueLabel", "offerType", "expiration", "code") if it.get(k)))})
        root = ET.Element("none")
    else:
        root = ET.fromstring(raw)
    for it in root.iter("item"):  # RSS
        out.append({"title": strip(it.findtext("title")), "url": (it.findtext("link") or "").strip(),
                    "summary": strip(it.findtext("description")), "published": it.findtext("pubDate")})
    for it in root.iter(ATOM + "entry"):  # Atom
        link = next((l.get("href") for l in it.findall(ATOM + "link") if l.get("rel") in (None, "alternate")), "")
        out.append({"title": strip(it.findtext(ATOM + "title")), "url": link,
                    "summary": strip(it.findtext(ATOM + "summary") or it.findtext(ATOM + "content")),
                    "published": it.findtext(ATOM + "published") or it.findtext(ATOM + "updated")})
    for o in out:
        t = when(o["published"])
        o["published"] = t.isoformat() if t else None
        o["_t"] = t
    seen, uniq = set(), []
    for o in out:  # same link twice in one feed / 同一个源里重复的链接
        k = o["url"] or o["title"]
        if k not in seen:
            seen.add(k)
            uniq.append(o)
    out = [o for o in uniq if (not since or not o["_t"] or o["_t"] >= since)
           and (not pat or pat.search(o["title"] + " " + o["summary"]))]
    out.sort(key=lambda o: o["_t"].timestamp() if o["_t"] else 0, reverse=True)  # newest first / 最新的在前
    for o in out:
        del o["_t"]
    return out[:limit]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--preset", choices=["all"] + sorted({c for c, _, _ in PRESETS} - {"all"}), help="built-in free sources / 内置免费来源")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--days", type=float, default=7)
    ap.add_argument("--grep", help="keep only items whose title/summary match this regex (case-insensitive) / 只保留匹配的条目")
    a = ap.parse_args()
    pat = re.compile(a.grep, re.I) if a.grep else None
    since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=a.days) if a.days else None
    jobs = [(u, pat) for u in a.urls]
    if a.preset:
        jobs += [(u, pat or (re.compile(g, re.I) if g else None)) for c, u, g in PRESETS if a.preset == "all" or c in (a.preset, "all")]
    if not jobs:
        ap.error("give a URL or --preset / 给一个网址或 --preset")

    def one(job):
        try:
            return read(job[0], a.limit, since, job[1])
        except Exception as e:  # one bad feed must not break the others / 一个源坏了不影响其他源
            return {"error": f"{type(e).__name__}: {e}"}
    with ThreadPoolExecutor(8) as ex:
        res = dict(zip([u for u, _ in jobs], ex.map(one, jobs)))
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
