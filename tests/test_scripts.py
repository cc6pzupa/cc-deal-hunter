"""Smoke tests for the skill's scripts. Stdlib only: python3 -m unittest discover tests"""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = pathlib.Path(__file__).resolve().parent.parent / "skills" / "deal-hunter" / "scripts"


def iso_in(**kw):
    return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(**kw)).strftime("%Y-%m-%dT%H:%M:%S+00:00")


class Ledger(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.env = {**os.environ, "DEAL_HUNTER_HOME": self.tmp.name}

    def tearDown(self):
        self.tmp.cleanup()

    def run_(self, *args, stdin=None, ok=True):
        p = subprocess.run([sys.executable, str(SCRIPTS / "ledger.py"), *args], input=stdin, env=self.env,
                           capture_output=True, text=True)
        if ok:
            self.assertEqual(p.returncode, 0, p.stderr)
        return p

    def js(self, *args, stdin=None):
        return json.loads(self.run_(*args, stdin=stdin).stdout)

    def add(self, **kw):
        d = {"title": "Free credits", "category": "ai", "official_url": "https://ex.ai/promo", "cost_type": "free",
             "sources": ["https://src/1"], "verified": True, **kw}
        return self.js("add", stdin=json.dumps(d))

    def test_dedupe_ignores_tracking_and_param_order(self):
        a = self.add(official_url="https://www.ex.ai/p?b=1&a=2&utm_source=x")
        b = self.add(official_url="https://ex.ai/p/?a=2&b=1&ref=y", sources=["https://src/2"])
        self.assertEqual(b["merged_into_existing"], a["added"])
        item = self.js("list", "--status", "all")[0]
        self.assertEqual(len(item["sources"]), 2)

    def test_unverified_does_not_overwrite_verified(self):
        i = self.add(offer="$10")["added"][0]
        self.add(offer="$999", verified=False)
        self.assertEqual(self.js("list")[0]["offer"], "$10", i)

    def test_failed_claim_is_final(self):
        i = self.add()["added"][0]
        self.assertEqual(len(self.js("list", "--claimable")), 1)
        self.assertEqual(self.js("claim", i, "--failed", "--result", "not eligible")["status"], "failed")
        self.assertEqual(self.js("list", "--claimable"), [])
        self.assertEqual(len(self.js("list", "--status", "failed")), 1)

    def test_hold_then_claim(self):
        i = self.add()["added"][0]
        self.js("hold", i, "--reason", "login", "--note", "sign-in page")
        self.assertEqual(self.js("list", "--claimable"), [])
        self.assertEqual(self.js("list", "--status", "pending")[0]["hold"]["reason"], "login")
        self.assertEqual(self.js("claim", i, "--result", "ok")["status"], "claimed")
        self.assertEqual(self.js("list", "--status", "pending"), [])

    def test_expired_archives_and_renewal_restores(self):
        self.add(deadline="2020-01-01")
        self.assertEqual(self.js("list", "--status", "archived")[0]["archived_why"], "deadline passed")
        self.add(deadline=iso_in(days=30))
        self.assertEqual(self.js("list")[0]["status"], "active")

    def test_alerts_report_once(self):
        i = self.add(value_usd=200, deadline=iso_in(hours=10))["added"][0]
        first = self.js("alerts")
        self.assertTrue(first["notify"])
        self.assertEqual([x["id"] for x in first["high_value"]], [i])
        self.assertEqual([x["id"] for x in first["expiring"]], [i])
        self.assertFalse(self.js("alerts")["notify"])
        self.js("hold", i, "--reason", "captcha")
        again = self.js("alerts")
        self.assertTrue(again["notify"])
        self.assertEqual([x["id"] for x in again["pending"]], [i])

    def test_trial_billing_reminder(self):
        i = self.add(cost_type="trial", title="Trial")["added"][0]
        self.js("claim", i, "--result", "7-day trial", "--expires", iso_in(days=1))
        self.assertEqual([x["id"] for x in self.js("alerts")["billing_soon"]], [i])
        self.assertIn("⏰", self.run_("digest").stdout)

    def test_stale(self):
        self.add()
        self.assertEqual(self.js("list", "--stale", "7"), [])
        self.assertEqual(len(self.js("list", "--stale", "0")), 1)

    def test_profile_set_and_validation(self):
        prof = self.js("config", "--profile-set", "address.city=Austin", "address.postcode=78701")
        self.assertEqual(prof["address"], {"city": "Austin", "postcode": "78701"})
        self.assertTrue(prof["birthdate"])
        self.assertNotEqual(self.run_("config", "--set", "interests=ai,nope", ok=False).returncode, 0)
        p = self.run_("add", stdin=json.dumps({"title": "t", "category": "ai", "official_url": "https://a.b", "cost_type": "free",
                                              "sources": ["s"], "needs": ["blood"]}), ok=False)
        self.assertNotEqual(p.returncode, 0)

    def test_digest_and_dashboard(self):
        i = self.add(title="</script><b>x", value_usd=5)["added"][0]
        self.js("hold", i, "--reason", "login")
        for lang in ("zh", "en"):
            self.assertIn("🙋", self.run_("digest", "--lang", lang).stdout)
        out = os.path.join(self.tmp.name, "b.html")
        self.js("dashboard", "--out", out)
        html = pathlib.Path(out).read_text(encoding="utf-8")
        self.assertNotIn("/*DATA*/{}", html)
        self.assertNotIn("</script><b>", html)


class Feeds(unittest.TestCase):
    def test_rss_and_atom(self):
        now = dt.datetime.now(dt.timezone.utc)
        rss = f"""<rss><channel>
<item><title>Free GPU credits</title><link>https://a/1</link><pubDate>{now.strftime('%a, %d %b %Y %H:%M:%S -0000')}</pubDate></item>
<item><title>Free GPU credits</title><link>https://a/1</link></item>
<item><title>Old news</title><link>https://a/2</link><pubDate>Mon, 01 Jan 2001 00:00:00 +0000</pubDate></item>
<item><title>Paid thing</title><link>https://a/3</link></item>
</channel></rss>"""
        atom = f"""<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Free tier</title><link href="https://b/1"/>
<updated>{now.strftime('%Y-%m-%dT%H:%M:%S')}</updated></entry></feed>"""
        with tempfile.TemporaryDirectory() as d:
            f1, f2 = pathlib.Path(d, "r.xml"), pathlib.Path(d, "a.xml")
            f1.write_text(rss)
            f2.write_text(atom)
            p = subprocess.run([sys.executable, str(SCRIPTS / "feeds.py"), f1.as_uri(), f2.as_uri(), "--grep", "free"],
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            res = json.loads(p.stdout)
            self.assertEqual([o["url"] for o in res[f1.as_uri()]], ["https://a/1"])
            self.assertEqual([o["url"] for o in res[f2.as_uri()]], ["https://b/1"])


class JsonFeed(unittest.TestCase):
    def test_json_deals_and_bad_source(self):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, "x.json")
            f.write_text(json.dumps({"items": [{"title": "T", "url": "https://a/1", "verified": iso_in()[:10], "valueLabel": "$5", "code": None}]}))
            bad = pathlib.Path(d, "missing.xml").as_uri()
            p = subprocess.run([sys.executable, str(SCRIPTS / "feeds.py"), f.as_uri(), bad], capture_output=True, text=True)
            res = json.loads(p.stdout)
            self.assertEqual([(o["title"], o["summary"]) for o in res[f.as_uri()]], [("T", "$5")])
            self.assertIn("error", res[bad])


class NewOnly(unittest.TestCase):
    def test_new_returns_each_item_once(self):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, "x.json")
            env = {**os.environ, "DEAL_HUNTER_HOME": d}

            def run(*urls):
                f.write_text(json.dumps({"items": [{"title": u, "url": u} for u in urls]}))
                p = subprocess.run([sys.executable, str(SCRIPTS / "feeds.py"), f.as_uri(), "--new"], capture_output=True, text=True, env=env)
                return [o["url"] for o in json.loads(p.stdout)[f.as_uri()]]
            self.assertEqual(run("https://a/1"), ["https://a/1"])
            self.assertEqual(run("https://a/1", "https://a/2"), ["https://a/2"])


class Telegram(unittest.TestCase):
    def test_posts_and_drop_rule(self):
        sys.path.insert(0, str(SCRIPTS))
        import feeds
        page = ('<div class="m" data-post="ch/7"><div class="tgme_widget_message_text js" dir="auto">免费 &amp; 1 年<br/>'
                '<a href="https://x.com/a?b=1&amp;c=2">go</a></div><time datetime="2026-12-28T00:00:00+00:00" class="time">'
                '<div class="m" data-post="ch/8">photo only</div>')
        got = feeds.telegram(page)
        self.assertEqual([(o["url"], o["title"], o["links"]) for o in got], [("https://t.me/ch/7", "免费 & 1 年 go", ["https://x.com/a?b=1&c=2"])])
        self.assertTrue(feeds.DROP.search("谷歌又出现漏洞") and feeds.DROP.search("生图key分享"))
        self.assertFalse(feeds.DROP.search("Epic 喜加一 免费领取"))

    def test_few_games(self):
        sys.path.insert(0, str(SCRIPTS))
        import feeds
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, "x.json")
            f.write_text(json.dumps({"items": [{"title": f"Steam 游戏 {i}", "url": f"https://a/{i}"} for i in range(5)] + [{"title": "PDF 工具限免", "url": "https://a/x"}]}))
            u, old = f.as_uri(), feeds.GAME_SOURCE
            self.assertEqual([o["url"] for o in feeds.read(u, 20, None, None, feeds.DROP)], ["https://a/x"])
            feeds.GAME_SOURCE = u
            try:
                self.assertEqual(len(feeds.read(u, 20, None, None, feeds.DROP)), 4)
            finally:
                feeds.GAME_SOURCE = old


class Spaces(unittest.TestCase):
    ROOT = SCRIPTS.parents[2]

    def test_generated_pages(self):
        """Per-AI pages are up to date, fully filled in, and short enough to paste."""
        p = subprocess.run([sys.executable, str(self.ROOT / "tools" / "build_spaces.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        pages = list((self.ROOT / "spaces").glob("*.md"))
        readme = (self.ROOT / "README.md").read_text(encoding="utf-8")
        for page in pages:  # the one-line install lets the AI pick its own page by name / 一句话安装靠这个名单
            self.assertIn(f"`{page.stem}`", readme)
        self.assertGreaterEqual(len(pages), 10)
        for page in pages:
            blocks = page.read_text(encoding="utf-8").split("```")[1::2]
            self.assertEqual(len(blocks), 2, page.name)
            for b in blocks:
                self.assertNotIn("{{", b, page.name)
                self.assertLess(len(b), 8000, page.name)


if __name__ == "__main__":
    unittest.main()
