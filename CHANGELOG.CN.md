# 变更记录

[English](CHANGELOG.md)

本文件记录仓库级治理及受维护文档的变更。中英文条目必须同步更新。

## 2026-07-12

### 新增

- 为 `jiaqi-zhangjq/zhangjq-user-preference` 建立 private、GitHub-first、多设备治理模式。
- 新增配对的仓库说明、贡献指南、审核流程和变更记录。
- 新增中英文 Pull Request 模板与文档变更 issue form。
- 将 `docs-quality` 定义为必需 CI 检查，并规定必需批准数为 `0`、必须解决 review conversation、只允许 squash merge。
- 新增版本化 pre-commit hook 与跨设备换行策略。

### 明确

- GitHub 是唯一同步渠道；OneDrive 仅用于首次导入和有意创建的备份快照。
- 每个受维护 Markdown 文档都必须在同一 Pull Request 中包含中英文配对。
- `User_Preference_Jiaqi_Zhang_06042026.md` 是 legacy English checkpoint，也是唯一历史配对豁免。
- Pengfei 文件及任何源自 Pengfei 的材料永久排除。
- 禁止凭据、secret、session 数据和真实 token 值。
