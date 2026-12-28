# Mini-app boards / 小应用看板

Many AIs can build a small interactive app from a chat message and host it. Each has its own name for it: Muse calls it a **Space**. Where the platform can build one, the board should be that app, not a static page. It is not a project folder.
很多 AI 能按一句话做出能点、能用的小应用并托管，各家叫法不同，Muse 叫 **Space**。平台能做的，看板就做成应用，不要做静态页。它不是项目文件夹。

From public information (2026-12), not tested one by one; names change. If yours differs, use the feature that does the same job and tell the user what it's called.
按公开资料整理（2026-12），没有逐个实测，名称会变。对不上就用作用相同的功能，并告诉用户叫什么。

| Platform 平台 | App 应用叫什么 | Data 数据 | Schedule 定时 | Watch out 注意 |
|---|---|---|---|---|
| Muse | **Space** | In the Space / Space 里 | Background updates 后台更新 | Interval and how taps reach the agent aren't documented; can be made public / 更新间隔、按钮怎么传回 AI 没有公开说明；可能被设成公开 |
| ChatGPT | **Sites** | The Site's database 自带数据库 | Scheduled tasks | Starts private; tasks may not see Project files / 默认私有；定时任务可能读不到 Project 文件 |
| Claude | **Artifacts** | The artifact's database 自带数据库 | Scheduled tasks 定时任务 | Anyone who can open it sees the data / 能打开的人都能看到数据 |
| Grok Bot | **Apps** (grok.me) | Its own Postgres 自带数据库 | Routines | The user must press publish; eligible paid plans / 要用户点发布；部分付费套餐 |
| Perplexity | **Computer** website 网站 (pplx.app) | App database unconfirmed; else a Project file / 数据库未确认，否则用 Project 文件 | Automations (≥ 15 min) | Choose private visibility / 可见范围选私有 |
| Manus | **Web app** 网页应用 | Built-in database 自带数据库 | Scheduled tasks | One app, updated in place / 只更新一个 |
| Gemini | **Canvas** app | Google Sheet | Schedules in Task (formerly Spark) | Background tasks may not open Canvas / 后台任务可能打不开 Canvas |
| Genspark | **Genspark Code** app (formerly AI Developer) | Live database 线上数据库 | Genspark Claw | Development and live databases are separate / 开发库和线上库分开 |
| Microsoft Copilot | **Cowork** app / Copilot Pages | Excel in OneDrive | Scheduled tasks 定时任务 | App Builder is retired; needs Premium or Pro / App Builder 已停用；要 Premium 或 Pro |
| Others 其他 | Find its name 看它怎么叫 | App database, else a sheet 数据库或表格 | Built-in scheduler 自带定时 | Say what's missing 缺什么就直说 |

## What the app must do / 应用要做到

- **Look / 样子**：as in SKILL.md §0.5; `scripts/dashboard.html` is the layout to copy. / 同 SKILL.md §0.5，布局照 `scripts/dashboard.html`。
- **Buttons / 按钮**：Open 打开 · I claimed it 我已领 · Not interested 不要了 · Try again 继续领. Each tap is saved on the deal at once and can be undone. / 点了马上存到那一条上，可以撤销。
- **Handle taps first, and they win / 先处理用户点过的，并以它为准**：

| Tap 点了 | Do 处理 | With the ledger 有账本时 |
|---|---|---|
| I claimed it 我已领 | Mark claimed 标成已领 | `ledger.py claim <id> --result "claimed by user"` |
| Not interested 不要了 | Archive; never bring it back 归档，不再放回 | `ledger.py archive <id>` |
| Try again 继续领 | Retry this run 这一轮重试 | claim flow, then `claim` or `hold` 走领取流程 |

- **If taps can't reach you / 点击传不回来**：have the button give the user one line to paste in chat. / 让按钮给出一句能复制到聊天里的话。
- **One app, updated in place / 只做一个，一直更新**. Can't read its data → stop and tell the user, never overwrite it with an empty set. / 读不到数据就停下告诉用户，不要用空的盖掉。
- **Private / 私有**：never publish or share it; no phone, address, sign-up profile or codes in it. / 不公开不分享；手机号、地址、注册资料、验证码不放进去。
- **Pick one source of truth / 只认一份数据**：if `scripts/ledger.py` runs and its folder survives between runs, the ledger is the record and the app mirrors it (keep the ledger `id`); otherwise the app's own data is the record. / 能跑账本脚本且文件夹能跨轮保留，就以账本为准、应用同步显示（沿用账本 `id`）；否则以应用里的数据为准。
- **Check before finishing / 做完检查**：click every tab and button, test one scheduled run end to end, delete test data, tell the user the real update interval and what's missing. / 每个分栏和按钮点一遍，完整试跑一次定时，删掉测试数据，告诉用户实际更新频率和缺了什么。

Sources / 出处：[Muse](https://techcrunch.com/2026/11/06/meta-introduces-spaces-a-new-way-to-collaborate-with-your-muse-agent/) · [ChatGPT Sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites) · [Grok Bot Apps](https://www.testingcatalog.com/grok-bot-can-now-build-and-deploy-apps-with-hosting-and-sign-in/) · [Perplexity](https://www.perplexity.ai/help-center/en/articles/20260711-publishing-your-website-to-the-web) · [Manus](https://manus.im/features/webapp) · [Gemini](https://support.google.com/gemini/answer/17094507) · [Genspark](https://www.genspark.ai/helpcenter/ai-developer) · [Copilot](https://support.microsoft.com/en-us/microsoft-365-copilot/learning/changes-microsoft-copilot-app)
