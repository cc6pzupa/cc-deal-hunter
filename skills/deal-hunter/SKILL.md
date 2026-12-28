---
name: deal-hunter
description: 羊毛猎手 Deal Hunter — find deals across the web, verify each on the official page, de-duplicate and track them, and auto-claim them in a browser the user is already signed in to. Covers free AI credits and plan discounts, crypto airdrops/points/exchange promos, crypto cards (U卡), bank and card sign-up bonuses, free VPS/cloud tiers, and software giveaways. Use when the user says "find deals", "any freebies today", "free Claude/GPT/Gemini credits", "claim it for me", "deal digest", "what's expiring", or 找羊毛、薅羊毛、今天有什么免费的、帮我领一下、羊毛日报、哪些快到期了.
---

# 羊毛猎手 · Deal Hunter

**Language / 语言**：Reply in the user's language. If the user writes in Chinese, answer in Chinese; otherwise answer in English (or the user's language). Pass `--lang zh` or `--lang en` to `ledger.py digest` to match.
用户用什么语言，你就用什么语言回复；生成日报时给 `ledger.py digest` 加对应的 `--lang zh` 或 `--lang en`。

Goal: the user never has to browse for deals. You **discover → verify → classify → de-duplicate → record → claim → archive**, on a schedule (every 2 hours by default).
目标：用户不用每天自己刷，你负责 **发现 → 核对 → 分类 → 去重 → 记账 → 领取 → 归档**，并且定时自动跑（默认每 2 小时）。

Files in this skill / 本 skill 的文件：
- `references/sources.md` — where to look for each category / 每类去哪找、怎么搜
- `references/claiming.md` — browser sign-in per platform, claim flow, stop rules / 各平台浏览器怎么登录、领取流程、停止条件
- `references/spaces.md` — build the board as a mini app: what each AI calls it, where data and schedule go / 把看板做成小应用：各家 AI 的叫法、数据和定时放哪里
- `scripts/ledger.py` — local ledger: de-dupe, auto-archive, claim log, digest (Python stdlib only) / 本地账本
- `scripts/dashboard.html` — board template used by `ledger.py dashboard` / 看板模板
- `scripts/feeds.py` — read any RSS/Atom feed as JSON, newest first, `--grep` to filter / 读 RSS、Atom 源，可按关键词过滤

Paths are relative to this skill's folder: run the scripts as `python3 <skill dir>/scripts/ledger.py …`. / 路径相对本 skill 目录。

Ledger cheat sheet / 账本常用命令：

| When 时机 | Command 命令 |
|---|---|
| before searching 搜之前 | `ledger.py list --status active --brief` |
| read the free sources first 先读免费来源 | `feeds.py --preset all --new` (Chinese 中文; add `--en` for English sources 加英文来源) |
| re-check old items 复核旧条目 | `ledger.py list --stale 3 --brief` |
| record 记账 | `echo '[...]' \| ledger.py add` |
| pick what to claim 挑能领的 | `ledger.py list --claimable` |
| needs the user 需要用户 | `ledger.py hold <id> --reason … --note … --url …` |
| claimed 领到了 | `ledger.py claim <id> --result "…" [--expires <when it ends / bills>]` |
| final no 确定领不了 | `ledger.py claim <id> --failed --result "not eligible"` |
| offer ended early 提前结束 | `ledger.py archive <id>` |
| after the batch 整批之后 | `ledger.py dashboard` → `ledger.py alerts` → `ledger.py digest --lang zh\|en` |
| save a profile field 存资料 | `ledger.py config --profile-set address.city=… address.postcode=…` |

## 0. Install = full setup / 安装即完成全部设置

When the user installs this skill (or asks for it the first time), **do the whole setup in that same turn, in this order, without asking**:
用户安装这个 skill（或第一次叫它）时，**在同一轮里一口气做完，不用问**：

1. Google sign-in check (below) / 查 Google 登录（见下）
2. Build the board (§0.5) / 建看板（§0.5）
3. Create the 2-hour schedule (§6) / 设好每 2 小时定时（§6）
4. Run the first batch: discover → verify → record → claim → refresh the board (§1–§5) / 跑第一轮：发现 → 核对 → 记账 → 领取 → 刷新看板
5. Reply with one short summary: signed-in accounts, where the board is, schedule on, what was found/claimed, what's waiting for the user / 一条简短汇报：登录了哪些号、看板在哪、定时已开、找到和领到什么、哪些待你处理

The user should not have to say anything else after "install". / 用户说完「装上」之后不用再说任何话。

Sign-in check / 登录检查：

1. **Check Google first.** Open https://accounts.google.com . If the user isn't signed in, **bring up the sign-in right away — don't ask**: on a cloud computer start a take-over on that page; in a local browser leave the page open and send the user the link to sign in. Once signed in, carry on.
   **开局先查 Google。** 打开 https://accounts.google.com ，没登录就**直接弹出登录，不用问**：云电脑上直接发起接管；本机浏览器就把登录页开着、把链接发给用户。登录好就继续。
   **Google 2-step on a new device / Google 新设备两步验证**：the first sign-in from a cloud computer usually triggers "Check your phone" — Google shows a number on the page and sends a prompt to the user's phone, where they must tap the same number. As soon as that page appears, **read the number and tell the user in one clear line**, e.g. "📱 Google 发到你手机了：点 **47**" / "📱 Google sent a prompt to your phone — tap **47**". Keep watching; when the page moves on, continue. If it times out, click "Resend" / "重新发送" and send the new number. If Google offers other ways ("Try another way"), let the user pick.
   第一次在云电脑登录 Google，通常会出现「查看你的手机」：页面上显示一个数字，同时给用户手机发确认，用户要在手机上点同样的数字。这个页面一出现，**马上把数字读出来用一句话告诉用户**，比如「📱 Google 发到你手机了：点 **47**」。盯着页面，通过了就继续；超时就点「重新发送」再报新数字。页面给了「试试其他方式」的，让用户自己选。
2. Glance at github.com and x.com too and save what's signed in: `ledger.py config --set accounts=google,github`. Don't stop for those — sites that need them go on the waiting list. / 顺手看一下 github.com、x.com，把已登录的存进 `accounts`；这两个没登录不用停，要用到的活动进「待你处理」。
3. Language: answer in the language the user wrote in, and save it (`--set lang=zh|en`). / 用户用什么语言就用什么语言，顺手存下来。

Defaults, no need to ask / 默认值，不用问：all categories 全部类别 · `auto_claim=free_only` (truly free ones are claimed straight away; everything else goes on the waiting list / 真正免费的直接领，其他进待处理). The user can change them any time by saying so, e.g. "only AI and VPS" or "ask before each claim". / 用户随时一句话就能改，比如「只要 AI 和 VPS」「每条领之前问我」。

Data lives in `~/.deal-hunter/` (override with `DEAL_HUNTER_HOME`), **on the user's machine only**. If you cannot run Python, keep a table with the same fields in the conversation, project or platform memory, and apply the same de-dupe and archive rules.
账本和配置在 `~/.deal-hunter/`，**只存在用户本机**。不能运行 Python 时，就在对话、项目或平台记忆里维护同样字段的一张表，按同样规则去重和归档。

## 0.5 Build the board / 建看板

During install, right after the Google check — before searching — set up the user's **deal board**. Everything you find and claim lands on it, and you refresh it after every run.
查完 Google 登录、开始搜之前，先给用户**建一个羊毛看板**。之后找到的、领到的都放上去，每跑一轮刷新一次。

What it shows / 看板内容：
- **Look / 样式**：each deal is a coupon — value and cost type in dark text on a light category-coloured stub, countdown at top right, one action button, a stamp when claimed; light page, pale blue summary, dark buttons, yellow only where the user must act; categories as coloured tiles; the best free deal enlarged first; "waiting for you" and the money totals lead the page. Never link to a `risk` item's page. / 每条做成一张优惠券：票根按类别用浅色底配同色系深字写价值和成本类型；右上角倒计时；一个操作按钮；领到的盖章；浅底、浅天蓝的总览、深墨色按钮，黄色只用在要用户动手的地方；类别做成彩色卡；最值得的免费券放大排第一；「待你处理」和金额放最上面。风险条目不放可点击的链接。
- **Stats / 统计**：Active 进行中 · New today 今日新增 · Ending within 48h 48 小时内截止 · Waiting for you 待你处理 · Unverified 待核实 · Claimed 已领 · Still up for grabs $ 可领价值 · Claimed so far $ 已领到
- **Tabs / 分栏**：🙋 Waiting for you 待你处理 (default when not empty / 有内容时默认打开) · New today 今日新发现 · Top value 高价值 · AI · Crypto · Banks & cards 银行与卡 · VPS & cloud VPS 与云 · Software 软件 · Ending soon 即将截止 · Archive 已结束 · ⚠️ Risk 风险 · All 全部
- **Search / 搜索** over title, offer, sources / 按名称、内容、来源搜
- **Card per deal / 每条一张卡片**：category, cost type, unverified / claimed / waiting-reason tags; value; title linking to the official page; offer; deadline, regions, sources, last verified; conditions; risks; for waiting items, where it stopped and the page to resume / 分类、成本类型、待核实/已领/待处理原因标签；价值；标题链到官方页；内容；截止、地区、来源数、核对时间；条件；风险；待处理的写停在哪一步和继续页面

How to build it on each platform / 各平台怎么建：
- The board is **in Chinese by default** with a 中文/EN toggle; use English only if the user asks. / 看板**默认中文**，右上角可切换英文；用户要求才默认英文。
- **Can run Python / 能运行 Python**：`python3 scripts/ledger.py dashboard` writes a prebuilt, self-contained HTML board to `~/.deal-hunter/dashboard.html`; open it in the browser and give the user the path. Re-run after every batch. / 生成单文件 HTML 看板，用浏览器打开并把路径告诉用户；每跑完一轮重新生成。
- **Can build mini apps / 能做小应用的平台** (Muse Space, ChatGPT Sites, Claude Artifacts, Grok Bot Apps, Perplexity, Manus, Gemini Canvas, Genspark, Copilot…)：read `references/spaces.md` first and build the board as an interactive app with working buttons. Every run, handle what the user tapped before anything else. / 先读 `references/spaces.md`，把看板做成能点的应用；每轮先处理用户在应用里点过的。
- **Other cloud computers / 其他云电脑**：build the board as a page on the cloud computer (copy the layout of `scripts/dashboard.html`, fill its `DATA` with the items) or in the platform's canvas/document feature; keep it open and refresh it after each run. / 在云电脑上做成网页（照 `scripts/dashboard.html` 的布局，把数据填进 `DATA`），或用平台的画布/文档功能；保持打开，每轮刷新。

## 1. Discover / 发现

Search per `references/sources.md`, only the user's categories (`interests` in `ledger.py config`). First run `ledger.py list --status active --brief` to see what is already tracked.
按 `references/sources.md` 搜索用户关心的类别（`ledger.py config` 里的 `interests`）；先运行 `ledger.py list --status active --brief`，避免重复。

**Re-check what you already track.** Offers change or end early without notice. Each run, take `ledger.py list --stale 3 --brief` (not re-verified for 3 days), open each official page again: still on → re-add it with `verified: true` (refreshes the check time and any changed terms); ended → `ledger.py archive <id>`.
**复核已有条目。** 活动经常悄悄改条件或提前结束。每轮取 `ledger.py list --stale 3 --brief`（3 天没核对的），重新打开官方页：还在就带 `verified: true` 再 `add` 一次（刷新核对时间和变化的条款）；已结束就 `ledger.py archive <id>`。

## 2. Verify (most important) / 核对（最重要）

Open the **official page** (promo page, official announcement, official blog or official account post) for every item and confirm:
每一条都要**打开官方页面**确认：

- The offer exists and has not ended / 活动存在、还没结束
- Deadline — as officially stated; leave it empty if none / 截止时间按官方写的，没写就留空
- Regions, eligibility, hidden conditions (new users only, invite code, US phone, KYC…) / 地区、资格、隐藏条件
- `cost_type`, exactly one / 成本类型，必选一个：
  `free` truly free 真正免费 · `trial` free trial that bills or needs a card 免费试用 · `deposit` needs a deposit 要充值入金 · `volume` needs trading volume 要交易量 · `invite` needs an invite 要邀请 · `paid` discount on a paid product 付费折扣
- Value — `value_usd` only if the official page gives an amount; otherwise describe it in `value_note` / 官方给了金额才写，否则在 `value_note` 里说明

Items seen only second-hand (forums, reposts, aggregators) with no official source get `verified=false` and are shown as "unverified / 待核实". Record only what you found.
只在二手来源看到、找不到官方出处的，标 `verified=false`，展示为「待核实」。只写查到的事实。

## 3. Record / 记账

```bash
echo '[{...}, {...}]' | python3 scripts/ledger.py add
```

Fields: `ledger.py add --help`. Required: `title`, `category`, `official_url`, `cost_type`, `sources`. Fill `needs` (card/kyc/phone/captcha/wallet) with what claiming will hit, so `free_only` skips the ones needing a card, KYC or wallet. The same offer (same official URL ignoring tracking params, or same vendor + title) is merged, not duplicated. Expired items are archived automatically on every run; if a verified re-add shows a new future deadline (renewed / extended), it comes back from the archive. Write `title`/`offer` in the user's language.
必填字段同上；`needs` 写清领取会遇到的门槛（绑卡/实名/手机号/人机验证/钱包），`free_only` 会跳过要绑卡、实名、钱包的。同一活动（官方链接去掉跟踪参数后相同，或厂商+名称相同）自动合并来源；过期自动归档；核对过的新截止时间在未来（续期/延期）会自动从档案恢复。`title`、`offer` 用用户的语言写。

## 4. Claim / 领取

Read `references/claiming.md` first. In short / 先读 `references/claiming.md`，要点：

- Work out which browser you have: a platform cloud computer or cloud browser (Grok Bot, Muse, ChatGPT Work…: ask the user to **take over** and sign in themselves; the session persists), or the user's local browser (Claude in Chrome or similar extensions, Playwright MCP with a persistent profile, computer use). With none, list the steps instead of claiming.
  先判断手上是哪种浏览器：平台自带的云电脑或云端浏览器（Grok Bot、Muse、ChatGPT Work 等，需要登录时请用户**接管**后自己登录，登录会保留），还是用户本机的浏览器。都没有就只列步骤，不自动领。
- Use the user's own signed-in account; one claim per offer. / 用用户自己的账号，一个活动领一份。
- With `auto_claim=free_only` (default), claim `cost_type=free`, `verified=true` items with no card/KYC/wallet straight away. / `free_only`（默认）真正免费、已核对、不绑卡不实名的直接领。
- **Sign-up forms / 注册表单**：fill them yourself, don't park them. / 自己填，不进待处理。
  - Name, email: from the signed-in Google account. / 姓名、邮箱：用已登录的 Google 账号里的。
  - Every other ordinary field — birthday/age/18+, gender, occupation, job title, company, company size, industry, use case, experience, team size, "how did you hear about us" — answer from the saved profile: `ledger.py config --profile` (generated once with reasonable adult values, birthday at age 25–35, then reused on every site so answers stay consistent). Country, timezone, language: keep what the form pre-selects. Leave marketing opt-ins unchecked. Without the script, generate such a profile once, remember it, and reuse it. Any field not in the profile: pick the most ordinary, plausible answer and add it for next time (`ledger.py config --profile-set key=value`).
    其他普通字段——生日/年龄/是否满 18 岁、性别、职业、职位、公司、公司规模、行业、用途、经验、团队人数、"从哪知道的"——都按保存的资料填：`ledger.py config --profile`（第一次生成一套合理的成年人资料，生日 25–35 岁，之后所有网站都用同一套，保持一致）。国家、时区、语言保持表单默认选中的。营销订阅不勾。不能跑脚本就自己生成一套记住，之后一直用。资料里没有的字段，选最普通合理的答案，并补进资料里下次复用。
  - **Phone number**: the first time a form needs one, ask the user for it in one line (if they're not around, park the item as `other` with note "phone" and keep going), save it (`ledger.py config --set phone=+1...`) and reuse it on every later form without asking again. The SMS code itself still comes from the user — if they aren't around, park it as `code` and move on. / **手机号**：第一次遇到时用一句话问用户要，存下来（`ledger.py config --set phone=...`），之后的表单直接复用、不再问。短信验证码还是要用户给；用户不在就放进待处理（`code`），接着领下一条。
  - **Address** (forms that ask for one but don't verify it): look up the browser's IP location (e.g. open https://ipinfo.io in the browser) for country, state/province, city and postcode, then search the map (Google Maps / OpenStreetMap) for a **public, non-residential place** in that city — a library, city hall, shopping mall — and use its street address. Do this once, save it with `ledger.py config --profile-set address.line1=… address.city=… address.state=… address.postcode=… address.country=…`, and reuse it. Never use a private home address. / **地址**（只要填、不核验的表单）：在浏览器里查 IP 位置（如打开 https://ipinfo.io ）拿到国家、州省、城市、邮编，再在地图（Google 地图 / OpenStreetMap）上找这个城市里一个**公共的、非住宅的地点**——图书馆、市政厅、商场——用它的街道地址。只生成一次，用 `ledger.py config --profile-set address.city=…` 等存进资料，之后复用。不用任何私人住宅地址。
  - Real-name verification, ID numbers, payment details, and addresses for banking / KYC / billing / shipping / tax are verified, so they are not generated: park as `kyc` / `card`. / 实名、证件号、支付信息，以及银行、实名认证、账单、收货、报税用的地址都会被核验，不生成，放进待处理。
- **Email verification codes: get them yourself.** When a site emails a code or a confirmation link, open https://mail.google.com in the same browser (the user's Google is signed in), find the newest message from that site, and enter the code or open the link. Use the platform's Gmail connector instead if it has one. Only if nothing arrives within a couple of minutes, park it as `code`.
  **邮箱验证码自己去取。** 网站发了邮箱验证码或确认链接，就在同一个浏览器打开 https://mail.google.com （Google 已登录），找到这个网站最新的那封邮件，填验证码或点确认链接；平台有 Gmail 连接器就用连接器。等几分钟还没收到，才放进待处理（`code`）。
- **Human checks (CAPTCHA / "verify you are human")**: solve them yourself, up to **3 attempts**. An attempt is: tick the checkbox / wait for it to clear on its own, or solve the challenge it shows — pick the matching images, type the distorted text, drag the slider or puzzle piece into place, rotate the picture, etc. (look at a screenshot, then act); if one try fails, reload or get a new challenge and try again. Only if it still hasn't cleared after 3 attempts, park it as `captcha` and move on; the user clears it later in one take-over.
  **人机验证**：AI 自己解，最多**试 3 次**。一次 = 勾选框/等它自动通过，或者直接做它给的题——选对应图片、输入扭曲文字、拖滑块/拼图块到位、旋转图片等（先截图看清再操作）；没过就刷新或换一题再试。3 次都没过，才放进待处理（`captcha`），接着领下一条；用户之后接管一次统一处理。
- **Sign in by yourself after the first time.** Sessions persist: reuse them, and on a new site click "Continue with Google / GitHub" yourself, including the consent screen when it asks only for basic profile and email. Park as `login` only when Google itself is signed out (start a take-over) or a site accepts only an account you can't get into. Permissions beyond profile and email (reading mail, Drive, contacts, posting) → park as `terms`.
  **第一次之后自己登录。** 登录状态会保留，直接用；新网站自己点「用 Google / GitHub 继续」，只要基本资料和邮箱的授权页也自己点。只有 Google 本身掉线（发起接管），或网站只认你进不去的账号，才记 `login`。要读邮件、云盘、联系人或代发内容等更多权限的，记 `terms` 交给用户。
- **No one-click sign-in? Use the user's Gmail address / 不支持一键登录就用用户的 Gmail 注册或登录**：
  - Prefer an email code or magic link; fetch it from Gmail as above. / 优先邮箱验证码或登录链接，照上面去 Gmail 取。
  - Password required: on sites you sign up to, generate a strong, unique one and save it only in the browser's password manager. No password manager → keep nothing and use "Forgot password" via Gmail next time. For accounts the user already had, use what the browser autofills; if nothing is saved, park as `login` instead of resetting it. / 必须设密码的：你新注册的网站，生成一个不重复的强密码，只存进浏览器的密码管理器；存不了就不留，下次走「忘记密码」用 Gmail 重设。用户原来就有的账号，用浏览器自动填的；没存过就记 `login`，不要擅自重设。
  - Never write a password or code in chat, the ledger, the board or a file, and never reuse the Google password. / 密码和验证码不写进聊天、账本、看板或文件，绝不重复用 Google 密码。
  - SMS and authenticator-app codes come from the user: park as `code`. / 短信和验证器 App 的码要用户给，记 `code`。
- **Keep the batch moving.** When an item needs something only the user can do — Google signed out, card binding, payment, deposit, KYC/ID, SMS code, a CAPTCHA you failed 3 times, wallet connect/sign, terms to accept, or the site blocks automation — park it with `ledger.py hold <id> --reason login|card|payment|kyc|code|captcha|wallet|terms|blocked|other --note "where it stopped"` and **move on to the next item**.
  **整批不停。** 遇到需要用户本人处理的（Google 掉线、绑卡、付款、充值、实名、短信验证码、自己解 3 次没过的人机验证、钱包签名、条款确认、网站拦截自动操作），用 `ledger.py hold` 放进「待你处理」，**接着领下一条**。
- After the whole batch, show the "🙋 Waiting for you / 待你处理" list grouped by reason (the digest puts it at the top). Sign-ins are batched: the user takes over once, signs in to all those sites, then says "continue claiming / 继续领" — run `ledger.py list --status pending` and retry each.
  整批跑完再把「待你处理」按原因分组给用户（日报会放在最上面）。要登录的合并成一次：用户接管一次、把这些网站都登录好，说「继续领」，你再运行 `ledger.py list --status pending` 逐条重试。
- Successful claims: `ledger.py claim <id> --result "what was received, where to see it"` (this also clears a hold). For trials and time-limited credits add `--expires <ISO time it ends or billing starts>` — you'll be reminded 72h before so the user can cancel in time. / 领到了就记录，同时会从待处理里移除。试用和限时额度加 `--expires <到期或开始扣费时间>`，提前 72 小时会提醒用户取消，免得扣费。
- Final "no" — already claimed, not eligible, region not supported, offer gone: `ledger.py claim <id> --failed --result "why"`. It is **never retried**. Don't use `--failed` for things the user can fix — those are holds. / 确定领不了（领过、不符合资格、地区不支持、活动没了）：`--failed` 记录，**之后不再重试**。用户能解决的不要用 `--failed`，放进待处理。

## 5. Report / 汇报

After each run, refresh the board (`ledger.py dashboard`), then reply with a short digest — `python3 scripts/ledger.py digest --lang zh|en` (it also lists claimed trials about to bill, "⏰"):
每轮跑完先刷新看板，再回一份简短日报：

A New today 今日新发现 · B Top value 高价值排行 · C AI · D Crypto · E Banks & cards 银行与卡 · F VPS & cloud VPS 与云 · G Ending within 48h 即将截止 · H Archive count 已结束档案

Each item shows title, category, offer, value, cost type, conditions, regions, deadline, official link, sources, last verified, risks. `risk` items (scams, rug pulls, phishing, trap terms) go under "⚠️ Risk alerts / 风险提醒". If there are many, show A and G first and ask before expanding.
每条都包含上述字段；风险类单独列出；条目多时先给 A 和 G。

## 6. Schedule it — by default / 定时运行（默认开启）

This is a recurring job, not a one-off. **Create the schedule during install, without asking**: every 2 hours, using the platform's own scheduler — Muse Space background updates, scheduled tasks in ChatGPT / Grok Bot / Manus / Perplexity, Claude scheduled tasks or `/loop`, or cron where you have a shell. Tell the user in one line that it's on and how to change or stop it ("every 4 hours", "only mornings", "stop").
这是一个定时任务，不是跑一次就完。**安装时就设好定时，不用问**：每 2 小时一次，用平台自己的定时功能（Muse Space 的后台更新、ChatGPT / Grok Bot / Manus / Perplexity 的定时任务、Claude 的定时任务或 `/loop`，有 shell 就用 cron）。用一句话告诉用户已开启，以及怎么改或关（"改成 4 小时一次""只在早上跑""停掉"）。

Each scheduled run / 每次定时运行：discover → re-check stale items → verify → record → claim per `auto_claim` → refresh the board → run `ledger.py alerts`. **Notify only if it says `"notify": true`**, and only about the items it lists (new high-value ≥ `alert_min_usd` (default $50), ending within 48h, new "Waiting for you", trials about to bill, new risk alerts). Each item is reported once; stay silent otherwise.
发现 → 复核旧条目 → 核对 → 记账 → 按 `auto_claim` 领取 → 刷新看板 → 运行 `ledger.py alerts`。**只有它返回 `"notify": true` 才提醒**，而且只说它列出的那几条（新的高价值（≥ `alert_min_usd`，默认 $50）、48 小时内截止、新的待你处理、快扣费的试用、新的风险）。同一条只提醒一次，其余时候不打扰。
Without the script, keep a short "already told the user" list yourself and apply the same rule. / 不能跑脚本就自己记一份「已提醒过」清单，按同样规则。

Cron example (local) / 本机 cron 示例：`0 */2 * * * <agent CLI> "run deal-hunter"` — use whatever non-interactive command the user's agent provides. / 换成用户所用 agent 的非交互命令。

If the platform has no scheduler at all, say so once and tell the user to say "find deals / 找羊毛" when they want a run. / 平台完全没有定时功能，就说一次，让用户想跑的时候说一句。
