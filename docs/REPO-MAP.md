# REPO-MAP — ppt-master 的位置与依赖（简版）

全景总图在 **Easel** 的 `docs/REPO-MAP.md`：https://github.com/mosjin/Easel/blob/main/docs/REPO-MAP.md

## 本仓是谁

**ppt-master** — https://github.com/mosjin/ppt-master

AI 生成原生可编辑 PPTX 的工具 fork（真实 PowerPoint 形状、非图片）。

- 上游：**hugohe3/ppt-master** — https://github.com/hugohe3/ppt-master
- 同步机制：cron 每天查上游新版 tag → 备份 → cherry-pick → 审计本地定制 .py 文件 → 仅干净时推送（`sync-upstream-v*` 分支线，绝不碰 main）；2026-12-11 起由每周三/周日改为每 48 小时，2026-12-18 再改每天。推送 PAT 只存本地 `~/.ppt-master-push-pat`（0600），不进 git config、**不入库**；其写权限已被收（能读不能写），2026-12-09 起 PAT 推送失败自动改走 SSH 钥匙直推兜底。
- 本地克隆：VM `~/workspace/repos/mosjin-ppt-master`。

## 关系

- 与 mosjin 其他工作仓**无代码依赖**：只向上游 hugohe3/ppt-master 同步，独立使用。本仓被排除在仓群「全部 fork 每 3 天服务端同步」（2026-12-29 改定，原每天）之外，走上面的专属每天流程；为公有 fork，不进每天 GitHub→Gitee 备份范围（见 Easel 总图「仓群级同步与备份」）。

## 全景一句话

ppt-master 是独立的 PPTX 生成工具 fork：与仓群无代码往来，唯一的纪律是每天跟上游对表、保住本地定制。
