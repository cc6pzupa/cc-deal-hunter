# Persistent workspaces: Spaces, Projects… / 长期空间：Space、Project 等

Read this when the platform has a persistent workspace. Platforms change fast (last checked 2026-12): if what you see differs, follow the platform. Entries marked † come from third-party write-ups, not official docs.
平台有长期空间时读这份。各家变化很快（2026-12 查过），和实际不一致时以平台为准；带 † 的来自第三方文章，不是官方文档。

## Rules for every workspace / 通用规则

1. **Ledger, board and settings live in the workspace, not in chat.** A scheduled run may start in a new session: read the ledger first, write it back last. / 账本、看板、设置放在空间里，不放聊天记录里。定时任务可能是新会话：先读账本，最后写回。
2. **Can't read the ledger → stop and tell the user.** Never start an empty one over it. / 读不到账本就停下告诉用户，不要用空的盖掉。
3. **Update the same board every run**, never create a new page. / 每轮更新同一个看板，不要新建。
4. **Test the schedule once**: confirm a scheduled run can read and write the ledger and still has the browser sign-ins. Report the real interval. / 定时建好先试跑一次，确认能读写账本、浏览器登录还在，并告诉用户实际频率。
5. **Keep it private.** Workspaces can be shared or published on some platforms. Never put the sign-up profile, phone, address or codes on the board or in the ledger. / 保持私有；注册资料、手机号、地址、验证码不进看板和账本。
6. **Where Python works, use `scripts/ledger.py`** with `DEAL_HUNTER_HOME` set to a folder that survives between runs, and publish the output of `ledger.py dashboard` as the board. That folder's `config.json` holds the profile: never publish the folder. / 能跑 Python 就用 `scripts/ledger.py`，把 `DEAL_HUNTER_HOME` 设到跨轮保留的文件夹，看板用 `ledger.py dashboard` 的输出。文件夹里的 `config.json` 有注册资料，不要发布整个文件夹。

## Per platform / 各平台

| Platform 平台 | Workspace 长期空间 | Board 看板 | Schedule 定时 | Watch out 注意 |
|---|---|---|---|---|
| **Muse** (Meta) | A dedicated Space, built from chat / 在聊天里建专门的 Space | The Space itself; pin it / Space 本身，固定到侧边栏 | Background updates; interval not documented / 后台更新，间隔没有公开说明 | Spaces can now be made public: keep it private. Generated pages can have bugs: click through it once / Space 可以公开，要保持私有；生成后自己点一遍检查 |
| **ChatGPT Work** | Project | Sites (has a database; starts private; paid plans, beta) / 有数据库，默认私有，付费套餐公测 | Scheduled tasks | Scheduled tasks may not see Project files†, so keep the ledger in the Site's database / 定时任务可能读不到项目文件，账本放 Sites 数据库 |
| **Perplexity** (Computer) | Project (called Space before 2026-07) / 以前叫 Space | A page or file made by Computer / Computer 做的网页或文件 | Automations, at least 15 min apart / 最短 15 分钟 | Instructions are limited to 8,000 characters: use `SPACE.md`; skills (SKILL.md) are supported / 指令上限 8,000 字符；支持 skill |
| **Manus** | Project + master instruction | A web page it deploys / 它部署的网页 | Scheduled tasks | Skills import from a public GitHub URL (point at `skills/deal-hunter`) / 可从 GitHub 链接导入 skill |
| **Grok Bot** (xAI) | A dedicated Bot; all Bots share one cloud computer / 专门的 Bot，所有 Bot 共用一台云电脑 | A fixed HTML file on that computer / 云电脑上的固定 HTML | Routines, at least 5 min apart† / 最短 5 分钟 | Every Bot can see the files and sign-ins / 其他 Bot 也能看到文件和登录 |
| **Gemini** (Spark / Task) | A skill plus a schedule / skill 加 schedule | Google Sheets as ledger, a doc as board / 表格当账本，文档当看板 | Schedules | The remote browser pauses when a site needs sign-in / 要登录时远程浏览器会暂停等用户 |

Frequent runs use up plan allowance or credits on most of these. / 跑得越勤，套餐额度消耗越快。

## Sources / 出处

[Muse](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) · [ChatGPT Sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites) · [ChatGPT scheduled tasks](https://learn.chatgpt.com/docs/automations.md?surface=app) · [Perplexity Automations](https://www.perplexity.ai/help-center/en/articles/11521526-perplexity-tasks) · [Perplexity skills](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills) · [Manus Projects](https://manus.im/docs/features/projects) · [Manus skills](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus) · [Grok Bot routines](https://docs.grok.com/grok-bot/skills-routines-and-automations) · [Gemini Spark](https://support.google.com/gemini/answer/17094507)
