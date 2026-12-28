#!/usr/bin/env python3
"""Read RSS / Atom feeds and public Telegram channels as JSON / 读 RSS、Atom 源和 Telegram 公开频道. Stdlib only.

  feeds.py --preset all|ai|bank|crypto|vps|software|general
           built-in free Chinese sources; --new = unseen items only, --en = add English sources / 内置中文来源；--new 只看新的，--en 加上英文来源
  feeds.py URL [URL ...] [--limit 20] [--days 7] [--grep "free|credit|免费"]
"""
import argparse
import datetime as dt
import email.utils
import html
import json
import os
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET

UA = "deal-hunter-skill/1.0"
# Free, no login, read successfully on 2026-12-28 / 免费、免登录，2026-12-28 实测能读
# (category, url, keyword filter, days to look back or None for --days)
CN = r"免费|白嫖|限免|0元|零元|赠送|送\d|领取|红包|立减|优惠|促销|首月|额度|开户|空投|羊毛|抽奖|喜加一"
COIN = r"空投|交易赛|交易竞赛|瓜分|奖池|积分计划|申领|领取|代币奖励|测试网|体验金"
CARD = r"开卡|迎新|開戶|开户|返现|回贈|回赠|优惠|優惠|里程|奖励|bonus|offer|U卡|虚拟卡"
FREE = r"\bfree\b|giveaway|bonus|credit|trial|\$0|lifetime|100% off"
BANK = r"bonus|sign.?up|welcome|cashback|cash back|miles|points|offer|free|apply"
# Cracks, exploits, account sales: never a legitimate deal / 破解、漏洞、卖号不算羊毛
DROP = re.compile(r"破解|激活工具|激活码生成|注册机|漏洞|绕过|成品号|卖号|出号|卡网|盗版|代充|key ?分享|自动化脚本包", re.I)
# Games: only from GAME_SOURCE, newest 3; dropped everywhere else / 游戏只从一个来源拿最新 3 条，其他来源里的都去掉
GAME = re.compile(r"喜加[一二三四五]|\bEpic\b|\bSteam\b|\bGOG\b|\bPS[45]\b|\bXbox\b|游戏|手游|端游|电玩|赛博领鸡蛋|video game", re.I)
GAME_SOURCE = "https://free.apprcn.com/feed/"
CHINESE = [
    ("ai", "https://rhinoloot.pages.dev/feed.xml", None, 60),  # non-commercial use only; no query string (robots.txt) / 禁止商用，不带参数
    ("ai", "https://t.me/s/Free_to_AI", CN, 30),
    ("ai", "https://t.me/s/geekwo_deals", CN, None),
    ("ai", "https://t.me/s/linux_do_channel", CN, None),  # linux.do's channel, last ~20 posts / 只有最近约 20 条
    ("bank", "https://flyformiles.hk/feed", None, 14),  # Hong Kong / 香港
    ("bank", "https://hkcashrebate.com/feed/", None, 120),  # Hong Kong, guides / 香港，攻略为主
    ("bank", "https://www.uscardforum.com/latest.rss", CARD, None),  # US cards, Chinese forum / 美卡中文论坛
    ("crypto", "https://www.panewslab.com/zh/rss/newsflash.xml", COIN, None),
    ("crypto", "https://www.techflowpost.com/rss.aspx", COIN, None),
    ("crypto", "https://rss.odaily.news/rss/newsflash", COIN, None),
    ("vps", "https://t.me/s/vps_xhq", CN + "|补货|特惠", 30),
    ("vps", "https://t.me/s/VPS_spiders", None, 3),  # also carries non-Chinese shops / 也有外国商家
    ("vps", "https://rss.nodeseek.com/", CN, None),
    ("vps", "https://t.me/s/ruyoblog", CN, None),
    ("software", "https://free.apprcn.com/feed/", None, None),
    ("software", "https://feed.iplaysoft.com/", CN, None),
    ("software", "https://www.appinn.com/feed/", CN, 14),
    ("software", "https://www.ithome.com/rss/", r"限免|喜加一|免费领|免费送|白嫖|赠送", None),
    ("software", "https://t.me/s/TossTF", r"限免|兑换码", None),
    ("software", "https://t.me/s/Apps_Share", r"限免|免费|兑换", None),
    ("software", "https://t.me/s/BaccanoSoul", r"限免|限时免费|喜加一", None),
    ("general", "https://new.xianbao.fun/feed.php", CN, None),  # only the latest few minutes / 只有最近几分钟的
    ("general", "https://www.v2ex.com/feed/tab/deals.xml", r"免费|送码|赠送|抽奖|羊毛|白嫖|邀请码", None),
    ("all", "https://wool.eshop.us.ci/rss.xml", None, None),  # was empty on 2026-12-28 / 当天为空
]
ENGLISH = [
    ("ai", "https://aicredits.tech/api/extension-deals", None, 0),  # a directory, not news / 是目录，不按时间过滤
    ("ai", "https://hnrss.org/newest?q=%22free+credits%22", None, 30),
    ("ai", "https://hnrss.org/newest?q=%22free+tier%22", None, 30),
    ("bank", "https://www.doctorofcredit.com/category/bank-account-bonuses/feed/", None, 14),  # US
    ("bank", "https://www.doctorofcredit.com/category/credit-cards/feed/", None, 14),  # US
    ("bank", "https://frequentmiler.com/feed/", BANK, None),  # US
    ("bank", "https://www.headforpoints.com/feed/", BANK, None),  # UK
    ("bank", "https://milelion.com/feed/", BANK, 14),  # Singapore
    ("bank", "https://www.ozbargain.com.au/tag/bank-account/feed", None, 30),  # Australia
    ("crypto", "https://airdrops.io/feed/", None, 30),
    ("vps", "https://lowendbox.com/feed/", None, None),
    ("vps", "https://lowendspirit.com/categories/offers/feed.rss", None, 30),
    ("general", "https://www.ozbargain.com.au/freebies/feed", None, None),
    ("general", "https://www.hotukdeals.com/rss/tag/freebies", None, None),
    ("general", "https://slickdeals.net/newsearch.php?mode=frontpage&searcharea=deals&searchin=first&rss=1", FREE, None),
    ("general", "https://forums.redflagdeals.com/feed/forum/9", FREE, None),  # Canada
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


def telegram(page):  # public preview page https://t.me/s/<channel> / 公开频道的网页预览
    out = []
    for part in re.split(r'(?=data-post=")', page)[1:]:
        post = re.match(r'data-post="([^"]+)"', part)
        body = re.search(r'<div class="tgme_widget_message_text[^>]*>(.*?)</div>', part, re.S)
        time = re.search(r'<time[^>]*datetime="([^"]+)"', part)
        if post and body:
            text = strip(html.unescape(re.sub(r"<[^>]+>", " ", body[1])))
            links = [html.unescape(u) for u in re.findall(r'href="(https?://[^"]+)"', body[1]) if "//t.me/" not in u]
            out.append({"title": text[:80], "url": "https://t.me/" + post[1], "summary": text,
                        "published": time and time[1], "links": links[:3]})
    return out


def read(url, limit, since, pat=None, drop=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, */*"})
    with urllib.request.urlopen(req, timeout=15) as r:
        raw = r.read()
    out = []
    if raw.lstrip()[:1] == b"{":  # JSON list of deals (aicredits.tech) / JSON 格式的优惠列表
        for it in json.loads(raw).get("items", []):
            out.append({"title": strip(it.get("title")), "url": it.get("url") or "", "published": it.get("verified"),
                        "summary": strip(" · ".join(str(it[k]) for k in ("valueLabel", "offerType", "expiration", "code") if it.get(k)))})
        root = ET.Element("none")
    elif url.startswith("https://t.me/s/"):
        out = telegram(raw.decode("utf-8", "replace"))
        if not out:
            raise ValueError("no public posts (renamed or private?) / 没有公开内容，可能改名或转私密")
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
           and (not pat or pat.search(o["title"] + " " + o["summary"]))
           and not (drop and drop.search(o["title"] + " " + o["summary"]))]
    if drop and url != GAME_SOURCE:
        out = [o for o in out if not GAME.search(o["title"] + " " + o["summary"])]
    out.sort(key=lambda o: o["_t"].timestamp() if o["_t"] else 0, reverse=True)  # newest first / 最新的在前
    for o in out:
        del o["_t"]
    if drop and url == GAME_SOURCE:
        games = [o for o in out if GAME.search(o["title"])]
        out = [o for o in out if o not in games[3:]]
    return out[:limit]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--preset", choices=["all"] + sorted({c for c, *_ in CHINESE} - {"all"}), help="built-in free sources / 内置免费来源")
    ap.add_argument("--en", action="store_true", help="with --preset, also read the English sources / 加上英文来源")
    ap.add_argument("--limit", type=int, help="per source; default 20, or 100 with --preset / 每个来源最多几条")
    ap.add_argument("--days", type=float, default=7)
    ap.add_argument("--grep", help="keep only items whose title/summary match this regex (case-insensitive) / 只保留匹配的条目")
    ap.add_argument("--new", action="store_true", help="skip items returned by earlier --new runs / 跳过以前给过的")
    a = ap.parse_args()
    pat = re.compile(a.grep, re.I) if a.grep else None
    a.limit = a.limit or (100 if a.preset else 20)
    jobs = [(u, pat, a.days, None) for u in a.urls]
    if a.preset:
        jobs += [(u, pat or (re.compile(g, re.I) if g else None), a.days if n is None else n, DROP) for c, u, g, n in CHINESE + (ENGLISH if a.en else []) if a.preset == "all" or c in (a.preset, "all")]
    if not jobs:
        ap.error("give a URL or --preset / 给一个网址或 --preset")

    def one(job):
        since = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=job[2]) if job[2] else None
        try:
            return read(job[0], a.limit, since, job[1], job[3])
        except Exception as e:  # one bad feed must not break the others / 一个源坏了不影响其他源
            return {"error": f"{type(e).__name__}: {e}"}
    with ThreadPoolExecutor(16) as ex:
        res = dict(zip([u for u, *_ in jobs], ex.map(one, jobs)))
    if a.new:  # only links not returned by an earlier --new run / 只给以前没给过的
        home = os.path.expanduser(os.environ.get("DEAL_HUNTER_HOME", "~/.deal-hunter"))
        path = os.path.join(home, "feeds_seen.json")
        try:
            with open(path, encoding="utf-8") as f:
                seen = json.load(f)
        except (FileNotFoundError, ValueError):
            seen = {}
        today = dt.date.today().isoformat()
        for u, items in res.items():
            if isinstance(items, list):
                res[u] = [o for o in items if o["url"] not in seen]
                seen.update({o["url"]: today for o in items})
        cut = (dt.date.today() - dt.timedelta(days=120)).isoformat()  # forget links gone for 120 days / 120 天没出现就忘掉
        os.makedirs(home, mode=0o700, exist_ok=True)
        with open(path + ".tmp", "w", encoding="utf-8") as f:
            json.dump({k: v for k, v in seen.items() if v >= cut}, f, ensure_ascii=False)
        os.replace(path + ".tmp", path)
    if a.preset:  # keep it short for the agent; the page itself has the rest / 摘要截短，细节看原页
        for items in res.values():
            for o in items if isinstance(items, list) else []:
                o["summary"] = o["summary"][:160]
    print(json.dumps(res, ensure_ascii=False, indent=None if a.preset else 1))


if __name__ == "__main__":
    main()
