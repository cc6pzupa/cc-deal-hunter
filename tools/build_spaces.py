#!/usr/bin/env python3
"""Build spaces/*.md: one ready-to-send message per AI, in that AI's own terms.
每个 AI 一份可直接发送的话，用它自己的叫法。改模板 tools/space_*.txt 或下面的表，再运行本脚本。

  python3 tools/build_spaces.py [--check]
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# thing: what this AI calls the app · data: where rows live · sched: its scheduler · login: how the user signs in
P = {
 "muse": dict(name="Muse", term="Space", where="Muse 聊天", where_en="the Muse chat",
  zh=("一个 Space", "做成一个 Space，固定在侧边栏。", "数据存在这个 Space 里。", "Space 的后台更新，每 2 小时一次", "让我接管你的浏览器登录", "不要把 Space 设成公开。"),
  en=("a Space", "Build it as a Space and pin it to the sidebar.", "Keep the data inside this Space.", "the Space's background updates, every 2 hours", "let me take over your browser to sign in", "Don't make the Space public.")),
 "chatgpt": dict(name="ChatGPT", term="Sites", where="ChatGPT 的 Work", where_en="ChatGPT Work",
  zh=("一个 Site", "用 Sites 做，部署后保持私有。", "数据存进这个 Site 自带的数据库，不要只放在 Project 文件里，定时任务可能读不到。", "Scheduled task（定时任务），每 2 小时一次", "让我在云端浏览器里登录", "不要在 Share 里改成公开。"),
  en=("a Site", "Build it with Sites and keep it private after deploying.", "Store the data in the Site's own database, not only in Project files: scheduled tasks may not see those.", "a Scheduled task, every 2 hours", "let me sign in in the cloud browser", "Don't open it up under Share.")),
 "claude": dict(name="Claude", term="Artifacts", where="Claude", where_en="Claude",
  zh=("一个 Artifact", "发布成一个 Artifact，以后都更新同一个链接。", "数据存进这个 Artifact 的数据库，按钮点了直接写进去。", "定时任务，每 2 小时一次", "让我在浏览器里登录", "保持私有，不要分享。没有连上浏览器（如 Claude in Chrome）就只找和核对，领取步骤列给我。"),
  en=("an Artifact", "Publish it as one Artifact and keep updating the same link.", "Store the data in the Artifact's database; buttons write straight to it.", "a scheduled task, every 2 hours", "let me sign in in the browser", "Keep it private and unshared. With no browser connected (such as Claude in Chrome), only find and verify, and list the claiming steps for me.")),
 "grok": dict(name="Grok Bot", term="Apps", where="Grok Bot（建议新建一个专门的 Bot）", where_en="Grok Bot (ideally a new, dedicated Bot)",
  zh=("一个 App", "用 Apps 做并发布，设成只有我登录后能看。我点了发布才会上线，到这一步提醒我点。", "数据存进这个 App 自带的数据库。", "Routine，每 2 小时一次", "让我在 Agent Computer 里点 Take over 登录", "套餐不支持 Apps 的，改成云电脑上一个固定的网页文件，并告诉我。"),
  en=("an App", "Build and publish it with Apps, visible only to me after sign-in. It goes live only when I press publish, so tell me when to press it.", "Store the data in the App's own database.", "a Routine, every 2 hours", "let me Take over the Agent Computer to sign in", "If my plan has no Apps, use one fixed page file on the cloud computer and tell me.")),
 "perplexity": dict(name="Perplexity", term="Computer 发布的网站（pplx.app）", term_en="a website published by Computer (pplx.app)", where="Perplexity 的 Computer（放进一个专门的 Project）", where_en="Perplexity Computer (inside a dedicated Project)",
  zh=("一个网站应用", "用 Computer 做成网站应用，发布到 pplx.app，可见范围选私有。以后都更新同一个网址。", "数据存进应用自己的数据库；做不了就存成这个 Project 里的一个固定文件，每轮更新它。", "Automation，每 2 小时一次", "让我在浏览器里登录", "可见范围不要改成公开。"),
  en=("a web app", "Build it with Computer and publish it to pplx.app with private visibility. Keep updating the same address.", "Store the data in the app's own database; if that isn't possible, in one fixed file in this Project, updated every run.", "an Automation, every 2 hours", "let me sign in in the browser", "Don't switch visibility to public.")),
 "manus": dict(name="Manus", term="网页应用（Web app）", term_en="a web app", where="Manus（放进一个专门的 Project）", where_en="Manus (inside a dedicated Project)",
  zh=("一个网页应用", "做成带数据库的网页应用并部署，只有我登录后能看。", "数据存进应用自带的数据库。", "Scheduled task（定时任务），每 2 小时一次", "让我接管云端浏览器登录", "以后都更新这一个应用，不要新建。"),
  en=("a web app", "Build and deploy it as a web app with a database, visible only to me after sign-in.", "Store the data in the app's built-in database.", "a Scheduled task, every 2 hours", "let me take over the cloud browser to sign in", "Keep updating this one app; don't create new ones.")),
 "gemini": dict(name="Gemini", term="Canvas 应用", term_en="a Canvas app", where="Gemini 的 Task 模式（以前叫 Spark）", where_en="Gemini's Task mode (formerly Spark)",
  zh=("一个 Canvas 应用", "用 Canvas 做成应用。后台任务打不开 Canvas 的话，每轮先更新表格，等我打开对话时再刷新应用。", "数据存进我 Google 云端硬盘里一个专门的 Google 表格，应用显示表格里的内容。", "Schedule（定时），每 2 小时一次", "让我在 Remote browser 里登录", "应用的按钮写不进表格时，让按钮给出一句能复制的话，或者我直接改表格里的状态列。"),
  en=("a Canvas app", "Build it in Canvas. If background tasks can't open Canvas, update the sheet every run and refresh the app when I open the chat.", "Store the data in one dedicated Google Sheet in my Drive; the app shows what's in the sheet.", "a Schedule, every 2 hours", "let me sign in in the Remote browser", "If buttons can't write to the sheet, have them give me a line to copy, or I'll edit the status column in the sheet myself.")),
 "genspark": dict(name="Genspark", term="Genspark Code 做的应用", term_en="an app built with Genspark Code", where="Genspark", where_en="Genspark",
  zh=("一个网页应用", "用 Genspark Code（以前叫 AI Developer）做成应用并发布。", "数据存进应用的数据库。开发库和线上库是分开的：每轮都读写线上那一个。", "Genspark Claw 的定时任务，每 2 小时一次", "让我在浏览器里登录", "要我登录后才能看，不要公开。"),
  en=("a web app", "Build and publish it with Genspark Code (formerly AI Developer).", "Store the data in the app's database. Development and live databases are separate: always read and write the live one.", "a Genspark Claw scheduled task, every 2 hours", "let me sign in in the browser", "Visible only to me after sign-in, not public.")),
 "copilot": dict(name="Microsoft Copilot", term="Cowork 做的应用 / Copilot Pages", term_en="an app made with Cowork / Copilot Pages", where="Microsoft Copilot 的 Cowork", where_en="Cowork in Microsoft Copilot",
  zh=("一个应用", "用 Cowork 做成应用，放在 Copilot Pages 里；不要用 App Builder，它已经停用。", "数据存进我 OneDrive 里一个专门的 Excel 表，应用显示表里的内容。", "定时任务，每 2 小时一次", "让我在浏览器里登录", "应用的按钮写不进表格时，让按钮给出一句能复制的话。"),
  en=("an app", "Build it with Cowork and keep it in Copilot Pages; don't use App Builder, which has been retired.", "Store the data in one dedicated Excel file in my OneDrive; the app shows what's in it.", "a scheduled task, every 2 hours", "let me sign in in the browser", "If buttons can't write to the file, have them give me a line to copy.")),
 "other": dict(name="其他 AI", name_en="Other AIs", term="看它自己怎么叫", term_en="whatever it calls it", where="豆包、Kimi、千问、MiniMax、扣子等", where_en="any other AI",
  zh=("一个小应用", "用你自己做应用或网页的功能来做，先告诉我它在你这里叫什么。", "数据存进应用自带的数据库；没有就存成一个固定的表格或文件。", "你自带的定时功能，每 2 小时一次", "让我在浏览器里登录", "做不了应用就用表格代替；没有定时或浏览器就直说，不要假装做了。"),
  en=("a mini app", "Use your own app or web page builder, and tell me what it's called here.", "Store the data in the app's own database; without one, in one fixed sheet or file.", "your built-in scheduler, every 2 hours", "let me sign in in the browser", "If you can't build apps, use a sheet. If you have no scheduler or browser, say so; don't pretend.")),
}


def block(p, lang):
    thing, build, data, sched, login, note = p[lang]
    if lang == "zh":
        plat = f"【用什么做】\n- 应用：{build}\n- 数据：{data}\n- 定时：{sched}。\n- 注意：{note}\n只做这一个，以后都更新它，不要每轮新建。保持私有，不公开、不分享。\n你这边的功能名称如果和上面不一样，用作用相同的那个，并告诉我。"
    else:
        plat = f"[What to build it with]\n- App: {build}\n- Data: {data}\n- Schedule: {sched}.\n- Note: {note}\nBuild it once and keep updating it; never create a new one each run. Keep it private: don't publish or share it.\nIf a feature has a different name on your side, use the one that does the same job and tell me."
    t = (ROOT / "tools" / f"space_{lang}.txt").read_text(encoding="utf-8").strip()
    for k, v in (("PLATFORM", plat), ("THING", thing), ("SCHED", sched), ("LOGIN", login)):
        t = t.replace("{{%s}}" % k, v)
    return t


def pages():
    out = {}
    for key, p in P.items():
        en_name, en_term = p.get("name_en", p["name"]), p.get("term_en", p["term"])
        out[f"spaces/{key}.md"] = (
            f"<!-- Generated by tools/build_spaces.py: edit the template there / 由脚本生成，别直接改 -->\n"
            f"# 羊毛猎手 × {p['name']}\n\n在这里叫：**{p['term']}**。复制下面整段，发到 {p['where']}。 / English: [below](#english)\n\n"
            f"```\n{block(p, 'zh')}\n```\n\n"
            f"做好后试一次：点一张卡片的「不要了」，再跟它说「处理我在应用里点的」。它能说出是哪一条，按钮就是通的。\n\n"
            f"## English\n\nHere it's called **{en_term}**. Copy the whole block and send it in {p['where_en']}.\n\n"
            f"```\n{block(p, 'en')}\n```\n\n"
            f"Then try it: tap \"Not interested\" on a card and say \"handle what I tapped in the app\". If {en_name if key != 'other' else 'it'} names the right one, the buttons work.\n")
    rows = "\n".join(f"| **{p['name']}** | {p['term']} | [中文](spaces/{k}.md) · [English](spaces/{k}.md#english) |" for k, p in P.items())
    out["SPACE.md"] = f"""<!-- Generated by tools/build_spaces.py / 由脚本生成，别直接改 -->
# 羊毛猎手 · 小应用版 / Deal Hunter · Mini-app edition

发一段话，AI 就做出一个「羊毛猎手」小应用：优惠券卡片、倒计时、待你处理，能直接点「我已领」「不要了」「继续领」，还会自己更新。不用自己找，把这句发给它就行：

```
帮我装好羊毛猎手，做成小应用：https://github.com/cc6pzupa/cc-deal-hunter
```

它打不开链接时，才在下面找到你用的那个，点进去整段复制发给它。

One message and your AI builds a "Deal Hunter" mini app that updates itself. Just send it:

```
Set up Deal Hunter for me as a mini app: https://github.com/cc6pzupa/cc-deal-hunter
```

Only if it can't open the link: find yours below, open it, copy the whole block and send it.

| 你用的 AI / Your AI | 它的叫法 / What it's called there | 复制这段 / Copy |
|---|---|---|
{rows}

- 这些功能大多要付费套餐，按公开资料整理（2026-12），**没有逐个实测**；名称和限制会变，以平台为准。 / Most need a paid plan. Based on public information (2026-12), **not tested one by one**; names and limits change.
- 建议用专门薅羊毛的账号；定时跑会消耗额度，嫌多就说「改成每天两次」。 / Use a dedicated deals account; if scheduled runs use too much allowance, say "twice a day".
"""
    return out


if __name__ == "__main__":
    stale = [f for f, t in pages().items() if not (ROOT / f).exists() or (ROOT / f).read_text(encoding="utf-8") != t]
    if "--check" in sys.argv:
        sys.exit(f"Out of date / 需要重新生成: {stale}" if stale else 0)
    (ROOT / "spaces").mkdir(exist_ok=True)
    for f, t in pages().items():
        (ROOT / f).write_text(t, encoding="utf-8")
    print(f"{len(P)} platforms")
