# zhangjq-user-preference

[English](README.md)

本公开仓库采用 GitHub-first 模式，用于治理 Jiaqi Zhang 的用户偏好源文档及其运行时投影。受维护仓库为 `jiaqi-zhangjq/zhangjq-user-preference`；公开前的历史保留在一个独立的 private archive 中。

## 运行模式

- GitHub 是唯一的同步与协作渠道。
- 每台设备分别使用独立 clone；不要把工作 clone 放入 OneDrive 同步目录。
- 设备之间只能通过 GitHub 上的分支、Pull Request 和已合并 commit 交换变更。
- OneDrive 仅可用于首次导入或有意创建的备份快照，不得作为活动工作副本、合并机制或设备间同步渠道。
- 每个分支同一时间只在一台设备上编辑。换设备前，先完成或推送当前分支，再从 GitHub fetch 与 pull。

## 文档地图

| 文档 | 作用 | 配对状态 |
| --- | --- | --- |
| `User_Preference_Jiaqi_Zhang_EN_07122026.md` / `User_Preference_Jiaqi_Zhang_CN_07122026.md` | 当前带日期的偏好源文档 | 必须中英文配对 |
| `AGENTS.md` / `AGENTS.CN.md` | Codex 运行时投影及中文审阅记录 | 必须配对 |
| `CLAUDE.md` / `CLAUDE.CN.md` | Claude Code 运行时投影及中文审阅记录 | 必须配对 |
| `User_Preference_Jiaqi_Zhang_06042026.md` | legacy English checkpoint | 历史配对豁免；保留为单一英文 checkpoint |
| `README.md` / `README.CN.md` | 仓库说明 | 必须配对 |
| `CONTRIBUTING.md` / `CONTRIBUTING.CN.md` | 变更流程 | 必须配对 |
| `REVIEW_PROCESS.md` / `REVIEW_PROCESS.CN.md` | 单人审核与合并规则 | 必须配对 |
| `CHANGELOG.md` / `CHANGELOG.CN.md` | 仓库级变更记录 | 必须配对 |

`06042026` 文件是唯一获准的 Markdown 历史配对豁免。不得仅为满足现行规则而追溯创建中文对应文件。

## 内容边界

- Pengfei 文件及任何源自 Pengfei 的材料永不纳入本仓库。此禁令覆盖工作文件、附件、导出文件、备份、示例和复制的段落。
- 不得提交凭据、access key、secret、session 数据或真实 token 值。示例确需类似凭据的值时，必须使用一眼可辨的占位符。
- OneDrive 元数据、冲突副本、临时导出文件和备份归档均须留在工作树之外。
- 每个已提交文件、issue、Pull Request、workflow log 和 artifact 均应视为公开内容。不得添加未经批准公开的信息，也不得把 private archive 中的内容移入任何公开协作界面。

若在合并前发现被排除材料，应先从分支移除并重新运行验证。若材料已进入默认分支或远端历史，应停止继续传播，完成有计划的仓库历史清理后再恢复正常变更。

## Markdown 配对规则

每个新建或实质性维护的 Markdown 文档，都必须在同一 Pull Request 中包含语义同步的英文与简体中文对应文件。

- 固定入口文档采用 `NAME.md` 与 `NAME.CN.md`。
- 带日期的文档采用 `Document_Name_EN_MMDDYYYY.md` 与 `Document_Name_CN_MMDDYYYY.md`。
- GitHub template 可在目录已提供配对语境时使用 `english.md` 与 `chinese.md` 等用途型文件名。
- 配对文件须在结构、含义、决策、数值、链接、参考资料、状态和版本日期上对齐。两种语言都应自然表达，不要求逐句直译。

## 变更流程

1. 从 GitHub 更新本地默认分支，并创建一个短生命周期分支。
2. 每次新 clone 后，配置仅作用于本仓库的 GitHub `noreply` commit email：

   ```bash
   noreply_email=$(gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"')
   git config user.email "$noreply_email"
   ```

3. 执行一次以下命令，启用仓库自带的 pre-commit hook；它会在每次 commit 前检查实际生效的 author 与 committer identity：

   ```bash
   git config core.hooksPath .githooks
   ```

4. 只做最小且完整的变更；在同一分支中更新所有受影响的语言配对与运行时投影。
5. 运行本地质量门禁：

   ```bash
   python3 scripts/repo_check.py
   python3 -m unittest discover -s tests -p 'test_*.py'
   git diff --check
   ```

6. 使用英文或中文模板创建 Pull Request。
7. 完成单人自审，等待必需检查 `docs-quality` 通过，并解决全部 review conversation。
8. 使用 squash merge 合并；必需检查失败或缺失时不得合并。
9. 在任一设备开始下一项变更前，先 pull 已合并的默认分支。

写作规则见 [CONTRIBUTING.CN.md](CONTRIBUTING.CN.md)，审核门禁见 [REVIEW_PROCESS.CN.md](REVIEW_PROCESS.CN.md)。

## 必需仓库设置

默认分支必须受以下控制保护：

- 所有变更通过 Pull Request 进入；
- 必需批准数为 `0`；
- 必需 status check 为 `docs-quality`；
- `docs-quality` 会扫描每次 Pull Request 或 push 引入的全部 commit，检查 author 或 committer 是否使用了非 `noreply` 邮箱；
- 合并前必须解决全部 review conversation；
- squash merge 是唯一允许的合并方式。

这组设置服务于单人仓库：审核纪律来自文档化自审与自动化检查，而不是人为设置第二位批准者。

## 变更历史

仓库级治理和源文档变更记录在 [CHANGELOG.CN.md](CHANGELOG.CN.md)。详细理由保留在 Pull Request 中，使 squash commit 成为简明的历史 checkpoint。
