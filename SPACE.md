# 羊毛猎手 · Space 版 / Deal Hunter · Space edition

发一段话，AI 就给你做出一个「羊毛猎手」小应用：能看、能点、会自己更新。主要给 **Muse 的 Space** 用；ChatGPT Sites、Claude Artifacts、Manus 网页应用也用**同一段话**，AI 会按自己的平台来做。
One message and the AI builds you a "Deal Hunter" mini app you can look at, tap, and that keeps itself updated. Made for **Muse Spaces**; the **same message** works for ChatGPT Sites, Claude Artifacts and Manus web apps.

**怎么用**：复制[中文版](#中文版)整段，发到 Muse 的聊天里。它会先做应用，再查登录、设定时、跑第一轮。
**How to use**: copy the whole [English](#english) block and send it in chat. It builds the app first, then checks sign-in, sets the schedule and does the first run.

做好后试一次：点一张卡片的「不要了」，再跟 AI 说「处理我在应用里点的」。它能说出你点了哪条，就说明按钮通了。
Then try it once: tap "Not interested" on a card and tell the AI "handle what I tapped in the app". If it names the right card, the buttons work.

其他平台（Perplexity、Grok Bot、Gemini 等）用 [`PROMPT.md`](PROMPT.md)。建议用专门薅羊毛的账号；定时跑会消耗套餐额度，嫌多就说「改成每天两次」。
On other platforms (Perplexity, Grok Bot, Gemini…) use [`PROMPT.md`](PROMPT.md). Use a dedicated deals account; scheduled runs use up your plan's allowance, so say "twice a day" if it's too much.

## 中文版

<!-- block:zh -->
```
给我做一个小应用「羊毛猎手」，并且一直替我维护它：你负责找羊毛、回官方页核对、领取，结果都放进应用里。现在就做完，不用问我：① 做应用 ② 查 Google 登录 ③ 设每 2 小时定时 ④ 跑第一轮 ⑤ 一条消息汇报。

【用什么做】
- Muse：做成一个 Space，固定在侧边栏，后台自动更新。
- ChatGPT：用 Sites 做，数据存进它的数据库。
- Claude：做成 Artifact，数据存进它的数据库。
- Manus：做成带数据库的网页应用。
- 都不是：用你最接近的功能，并告诉我缺了什么。
只做这一个，以后都更新它，不要每轮新建。保持私有，不公开、不分享。

【应用长什么样】中文，手机上也好用。
- 最上面三块：几条等我处理（点了直接看清单）、可领价值 $、已领到 $。下面一行小字：进行中、今日新增、48 小时内截止、待核实、上次更新时间。
- 分栏带数量：待你处理（有内容时默认打开）、今日新发现、高价值、AI、Crypto、银行与卡、VPS 与云、软件、即将截止、已领、已结束、风险、全部。再加一个搜索框。
- 每条羊毛是一张优惠券：左边票根按类别上色，写价值和成本类型；右边是名称、内容、标签；右上角倒计时，48 小时内用醒目颜色。条件、步骤、来源、核对时间收起来，点开才显示。
- 排序：快截止和试用快扣费的在前，然后按价值；已领、没领成的在后。
- 待你处理按原因分组，写清停在哪一步，按钮直接打开要继续的页面。
- 风险条目只写文字，不放能点的链接。
- 没内容时写「暂时没有」，不要放假数据。

【能点的按钮】
- 打开：去官方页。
- 我已领：标成已领，可以撤销。
- 不要了：收进已结束，以后再发现同一条也不要放回来，可以撤销。
- 继续领：标成「等 AI 重试」。
点完马上保存，刷新页面还在。你每轮先处理我点过的，而且以我点的为准，不要用旧数据盖掉。如果应用里的点击传不到你这里，就让按钮给出一句能复制的话，我发到聊天里。

【存的数据】每条：编号、名称、厂商、类别、内容、价值、成本类型、条件、步骤、地区、截止时间、官方链接、来源、发现时间、最后核对时间、状态、停在哪一步、继续页面、领取结果、试用扣费时间、我点过的操作、是否提醒过。手机号、地址、密码、验证码不放进应用。

【每一轮】
1. 读应用里的数据，处理我点过的。读不到就停下告诉我，不要用空的盖掉。
2. 过了截止时间的归档；3 天没核对的重开官方页，结束了就归档。
3. 找最近几天的：先看 https://wool.eshop.us.ci/rss.xml ，再看各家官方公告和定价页、Reddit、Doctor of Credit、LowEndTalk、NodeSeek、linux.do。
4. 打开官方页核对：还在不在、截止时间、地区、条件，属于哪种：真正免费/免费试用/要充值/要交易量/要邀请/付费折扣。官方没写的就写「未写明」，找不到官方出处的标「待核实」。
5. 去掉跟踪参数后官方链接相同，或厂商和名称相同的，合并成一条。
6. 领取：只自动领已核对、真正免费、不用绑卡、实名、钱包的。用浏览器里我自己登录的账号，一个活动领一份，先核对域名。普通注册信息用我的 Google 账号资料，没有的问我一次并记住。邮箱验证码去我的 Gmail 取。
7. 写回应用，更新「上次更新时间」。

【需要我的】登录、付款、绑卡、充值、实名、短信验证码、没通过的人机验证、钱包签名、要我判断的条款：放进待你处理，接着做下一条。我说「继续领」，就把浏览器交给我登录，再逐条重试。领过、不符合资格、地区不支持的记「没领成」，不再重试。Google 登录页出现数字时，马上告诉我点哪个。

【提醒】只在有这些时提醒：$50 以上的新活动、48 小时内截止、新的待你处理、试用 3 天内要扣费、新的风险。同一条只提醒一次。

【做完检查】自己把每个分栏和按钮点一遍，再试跑一次定时，确认它能读写应用里的数据。测试数据删掉。平台做不到每 2 小时就用最接近的频率。汇报时说清楚：应用在哪、实际多久更新一次、哪些功能没做成。
```
<!-- /block -->

## English

<!-- block:en -->
```
Build me a mini app called "Deal Hunter" and keep it running: you find deals, verify them on the official page and claim them, and everything lands in the app. Do it all now without asking: (1) build the app (2) check Google sign-in (3) schedule every 2 hours (4) first run (5) report in one message.

[What to build it with]
- Muse: a Space, pinned to the sidebar, updating in the background.
- ChatGPT: Sites, with the data in its database.
- Claude: an Artifact, with the data in its database.
- Manus: a web app with a database.
- None of these: your closest feature, and tell me what's missing.
Build it once and keep updating it; never create a new one each run. Keep it private: don't publish or share it.

[How it looks] English, comfortable on a phone.
- Three blocks on top: how many wait for me (tap to see the list), value still up for grabs $, value claimed $. One small line below: active, new today, ending within 48h, unverified, last updated.
- Tabs with counts: Waiting for you (opens first when not empty), New today, Top value, AI, Crypto, Banks & cards, VPS & cloud, Software, Ending soon, Claimed, Archive, Risk, All. Plus a search box.
- Each deal is a coupon: a stub on the left coloured by category with value and cost type; name, offer and tags on the right; countdown top right, in a strong colour under 48h. Conditions, steps, sources and check time stay folded until tapped.
- Order: ending soon and trials about to bill first, then by value; claimed and not-claimed last.
- Waiting items are grouped by reason, say where it stopped, and their button opens the page to resume.
- Risk items are plain text with no tappable links.
- When a tab is empty say so; never show fake data.

[Buttons]
- Open: the official page.
- I claimed it: marks it claimed; can be undone.
- Not interested: moves it to Archive and never comes back if found again; can be undone.
- Try again: marks it "waiting for AI to retry".
Save each tap at once so it survives a reload. Each run, handle my taps first; my taps win over older data. If taps can't reach you, have the button give me one line to copy into the chat.

[Data] Per deal: id, name, vendor, category, offer, value, cost type, conditions, steps, regions, deadline, official link, sources, found at, last verified, status, where it stopped, page to resume, claim result, trial billing date, my tap, already alerted. Never store my phone number, address, passwords or codes in the app.

[Every run]
1. Read the app's data and handle my taps. If you can't read it, stop and tell me; never overwrite it with an empty one.
2. Archive what's past its deadline; re-open the official page of anything not checked for 3 days and archive it if it ended.
3. Search the last few days: https://wool.eshop.us.ci/rss.xml first, then official announcement and pricing pages, Reddit, Doctor of Credit, LowEndTalk, NodeSeek, linux.do.
4. Verify on the official page: still on, deadline, regions, conditions, and which kind: truly free / free trial / needs deposit / needs volume / needs invite / paid discount. Write "not stated" if the page doesn't say; mark "unverified" if there is no official source.
5. Same official link ignoring tracking parameters, or same vendor and name = one deal.
6. Claim only what is verified, truly free and needs no card, KYC or wallet. Use accounts I signed in to myself, one claim per offer; check the domain first. For ordinary sign-up fields use my Google account details; ask me once for anything missing and remember it. Get email codes from my Gmail.
7. Write back to the app and update "last updated".

[Needs me] Sign-in, payment, card, deposit, KYC, SMS code, a human check that didn't clear, wallet signature, terms I should judge: put it under Waiting for you and go on to the next. When I say "continue claiming", hand me the browser to sign in, then retry each. Already claimed, not eligible or wrong region = "not claimed", never retried. If Google's sign-in page shows a number, tell me right away which one to tap.

[Alerts] Only for: new deals of $50+, ending within 48 hours, new items waiting for me, trials billing within 3 days, new risks. Each item once.

[Check before you finish] Click through every tab and button yourself, then do one test run of the schedule and confirm it can read and write the app's data. Delete test data. If every 2 hours isn't possible, use the closest interval. In the report say where the app is, how often it really updates, and what couldn't be built.
```
<!-- /block -->
