# Mini-app boards: Muse Spaces and similar / 小应用看板：Muse Space 及同类

A Muse **Space** is a small interactive app the AI builds from a chat message; it sits in the sidebar and updates in the background. It is not a project folder. Where the platform can build one, the board should be that app, not a static page.
Muse 的 **Space** 是 AI 按一句话做出来的互动小应用，放在侧边栏、后台自动更新，不是项目文件夹。平台能做这种应用的，看板就做成应用，不要做静态页。

Last checked 2026-12, from announcements and search results rather than hands-on use. If the platform behaves differently, follow the platform.
2026-12 根据公告和搜索结果整理，没有逐个实测；和实际不一致时以平台为准。

| Platform 平台 | Build with 用什么做 | Data 数据 | Watch out 注意 |
|---|---|---|---|
| **Muse** (Meta) | Space | Inside the Space / 存在 Space 里 | How taps reach the agent and the update interval aren't documented: test both. Spaces can be made public: keep it private / 按钮能否传回 AI、多久更新一次没有公开说明，要实测；Space 可以公开，要保持私有 |
| **ChatGPT** | Sites (paid plans, beta / 付费套餐公测) | The Site's database / Sites 数据库 | Starts private; publishing is a separate step / 默认私有，公开是另外一步 |
| **Claude** | Artifact with the database capability / 带数据库的 Artifact | The artifact's database / Artifact 数据库 | Starts private. Everyone who can open it sees the data / 默认私有；能打开的人都能看到数据 |
| **Manus** | Web app with a database / 带数据库的网页应用 | The app's database / 应用数据库 | Check who can open the link / 确认谁能打开链接 |
| Others 其他 (Perplexity, Grok Bot, Gemini…) | No equivalent found / 没查到同类功能 | — | Use the HTML board or a sheet (SKILL.md §0.5) / 用 HTML 看板或表格 |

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

Sources / 出处：[TechCrunch: Muse Spaces](https://techcrunch.com/2026/11/06/meta-introduces-spaces-a-new-way-to-collaborate-with-your-muse-agent/) · [Meta: Muse](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) · [ChatGPT Sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites)
