# 羊毛猎手 · Deal Hunter

**中文** | [English](#english)

让 AI 每 2 小时自动帮你薅一轮羊毛：**找 → 回官方页核对 → 去重 → 自动领 → 只提醒新的。**

覆盖 AI 订阅和免费额度、海外银行和银行卡、U卡、Crypto 空投、VPS 和云、软件限免。适合 Grok Bot、Muse、ChatGPT Work 这类自带浏览器的 AI。

## 怎么用

三选一：

**1. 小应用版（推荐）**：AI 给你做一个「羊毛猎手」小应用，能看、能点、会更新。打开 [`SPACE.md`](SPACE.md)，找到你用的 AI，整段复制发给它。

**2. 一句话安装**：把这句发给 AI。

```
帮我装上这个 skill：https://github.com/cc6pzupa/cc-deal-hunter
```

**3. 复制一段话**：AI 装不了 skill 时用。打开 [`PROMPT.md`](PROMPT.md)，复制「中文版」那段发给它。

发完它会自己做完全部设置：检查 Google 登录 → 建看板 → 设好每 2 小时跑一次 → 跑第一轮 → 汇报。之后想改就直接说，比如「只要 AI 和 VPS」「改成 4 小时一次」「停掉」。

## 你会看到什么

- **优惠券看板**：每条羊毛一张券，写明价值、剩余时间、门槛，以及是真免费、试用还是要充值。
- **只提醒新的**：高价值、快截止、待你处理、试用快扣费，同一条只提醒一次。
- **不会卡住**：遇到要你本人做的事就放进「🙋 待你处理」，继续领下一条。跑完你接管一次浏览器统一处理，说「继续领」就行。

## 哪些它做，哪些你做

| AI 自己做 | 留给你 |
|---|---|
| 填注册资料、去你的 Gmail 取邮箱验证码 | 登录、短信验证码 |
| 解人机验证，试 3 次不过才交给你 | 付款、绑卡、充值 |
| 领取、记录、到期归档 | 实名认证、连接钱包、签名授权 |

- 注册资料里，姓名和邮箱用你 Google 账号的，手机号只问你一次；生日、职业等由 AI 生成一套固定的成年人资料。想用真实信息，直接告诉它。
- 第一次登录 Google 时，它会把手机上要点的数字告诉你。
- 建议用专门薅羊毛的账号，**不要在云电脑里登录主力邮箱、银行或交易所**。
- 一人一份，不注册小号。细则见 [`claiming.md`](skills/deal-hunter/references/claiming.md)。

## 羊毛从哪来

默认读 23 个免费、免登录的**中文来源**，再上网搜：

| 类别 | 部分来源 |
|---|---|
| AI | Rhinoloot、LINUX DO 等 Telegram 频道 |
| 银行卡 | 小斯、HKCashRebate（香港）、美卡论坛 |
| Crypto | PANews、深潮、Odaily，外加币安和 OKX 公告 |
| VPS | NodeSeek、VPS信号旗 |
| 软件 | 异次元、小众软件、iOS限免 |
| 综合 | 线报酷、V2EX |

另有 16 个英文来源可选。游戏每轮最多 3 条。这些只是线索，每条都要回官方页核对。完整清单见 [`sources.md`](skills/deal-hunter/references/sources.md)。

## 装到电脑上的 AI 工具

Codex、Gemini CLI、Cursor 等支持 Agent Skills 的工具（需要 Node.js）：

```bash
npx skills add cc6pzupa/cc-deal-hunter
```

Claude Code：

```
/plugin install deal-hunter --marketplace cc6pzupa/cc-deal-hunter
```

其他工具：把 `skills/deal-hunter` 文件夹复制到它的 skills 目录。这种方式用你电脑上的浏览器领取，登录状态不离开你的电脑。

<details>
<summary>文件说明</summary>

```
SPACE.md、spaces/           小应用版，每个 AI 一份（由 tools/build_spaces.py 生成）
PROMPT.md                   一段话版，中文和英文
skills/deal-hunter/
  SKILL.md                  主流程
  references/               来源清单、领取规则、小应用做法
  scripts/ledger.py         账本：去重、归档、待你处理、提醒、日报、看板
  scripts/feeds.py          读 RSS 和 Telegram 公开频道
  scripts/dashboard.html    看板模板
tests/                      测试：python3 -m unittest discover tests
```

脚本只用 Python 标准库，不用装别的。
</details>

<details>
<summary>给 AI 看的说明 / For AI agents</summary>

「安装」= 在这一轮里把全部设置做完，不要只复制文件就停。

- **能安装 skill**：把 `skills/deal-hunter/` 复制到 skills 目录，然后**立刻**按 `SKILL.md` 第 0 节做完五步。
- **不能安装 skill**（Grok Bot、Muse、ChatGPT Work 等）：能做小应用的，在 [`SPACE.md`](SPACE.md) 里找自己的名字，读取 `spaces/` 下对应的那份；否则读取 [`PROMPT.md`](PROMPT.md) 里用户语言的那一段。当作长期指令，**立刻**做完五步。
- 五步：查 Google 登录（没登录直接弹接管）→ 建看板 → 设每 2 小时定时 → 跑第一轮 → 一条消息汇报。

"Install" means finishing the whole setup in this turn, not just copying files.

- **Can install skills**: copy `skills/deal-hunter/` into your skills directory, then **immediately** do the five steps in §0 of `SKILL.md`.
- **Can't install skills** (Grok Bot, Muse, ChatGPT Work…): if you can build mini apps, find your name in [`SPACE.md`](SPACE.md) and use your file in `spaces/`; otherwise use the block in the user's language from [`PROMPT.md`](PROMPT.md). Treat it as standing instructions and do the five steps **immediately**.
- The five steps: Google sign-in check (take-over if signed out) → build the board → create the 2-hour schedule → run the first batch → report in one message.
</details>

## 许可与联系

[PolyForm Noncommercial 1.0.0](LICENSE.md)：个人和非营利用途免费，**禁止商业用途**。商业授权请在 X 上联系 [@cc6pazpo](https://x.com/cc6pazpo)。

本项目只整理公开信息，并按你的指令操作你自己的账号，不构成投资或消费建议。参与前请自行核实条款和风险，遵守各平台规则。

---

## English

[中文](#羊毛猎手--deal-hunter) | **English**

Your AI hunts deals for you every 2 hours: **find → verify on the official page → de-duplicate → claim → alert you only about new ones.**

Covers AI plans and free credits, overseas banks and cards, crypto cards, airdrops, VPS and cloud, and software giveaways. Made for AIs with their own browser, such as Grok Bot, Muse and ChatGPT Work. It replies in your language.

### How to use it

Pick one:

**1. Mini app (recommended):** your AI builds a Deal Hunter app you can tap and that updates itself. Open [`SPACE.md`](SPACE.md), find your AI, copy the block and send it.

**2. One line:** send this to your AI.

```
Install this skill: https://github.com/cc6pzupa/cc-deal-hunter
```

**3. Paste a prompt:** for AIs that can't install skills. Copy the English block from [`PROMPT.md`](PROMPT.md#english).

It then sets everything up itself: Google sign-in check → board → 2-hour schedule → first run → summary. Change things any time by saying so, for example "only AI and VPS", "every 4 hours" or "stop".

### What you get

- **A coupon board:** each deal shows its value, time left, requirements, and whether it's truly free, a trial or needs a deposit.
- **Alerts for new things only:** high value, ending soon, waiting for you, or a trial about to bill. Each item alerts once.
- **It never gets stuck:** anything that needs you goes on a "🙋 Waiting for you" list and it moves on. Take over the browser once at the end, then say "continue claiming".

### Who does what

| The AI does | You do |
|---|---|
| Fills sign-up forms, fetches email codes from your Gmail | Sign-ins, SMS codes |
| Solves CAPTCHAs, handing over after 3 failed tries | Payments, cards, deposits |
| Claims, records, archives | Identity checks, wallet connections, signatures |

- Sign-up forms use the name and email from your Google account and a phone number it asks for once; birthday, occupation and similar fields come from one generated adult profile. Tell it if you want your real details used.
- Use a dedicated deals account. **Don't sign in to your main email, bank or exchange on a cloud computer.**
- One claim per person, no alt accounts. Details: [`claiming.md`](skills/deal-hunter/references/claiming.md).

### Sources

By default it reads 23 free Chinese sources that need no login, then searches the web. The 16 English ones (Doctor of Credit, LowEndBox, OzBargain, Slickdeals and more) are added when you write in English. Every lead is verified on the official page. Full list: [`sources.md`](skills/deal-hunter/references/sources.md).

### Tools on your computer

- **Codex, Gemini CLI, Cursor and other Agent Skills tools** (needs Node.js): `npx skills add cc6pzupa/cc-deal-hunter`
- **Claude Code:** `/plugin install deal-hunter --marketplace cc6pzupa/cc-deal-hunter`
- **Others:** copy `skills/deal-hunter` into the tool's skills folder.

### License and contact

[PolyForm Noncommercial 1.0.0](LICENSE.md): free for personal and non-profit use, **no commercial use**. For a commercial licence, contact [@cc6pazpo](https://x.com/cc6pazpo) on X.

This project only organises public information and operates your own accounts on your instructions. It is not investment or purchasing advice; check the terms and risks yourself and follow each platform's rules.
