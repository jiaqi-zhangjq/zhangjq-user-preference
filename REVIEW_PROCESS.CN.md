# 审核流程

[English](REVIEW_PROCESS.md)

本仓库采用单一所有者自审。分支政策的必需批准数为 `0`，但合并仍须满足 `docs-quality` status check 通过，并解决全部 review conversation。Pull Request 一律使用 squash merge。

## 审核顺序

### 1. 确认范围

- Pull Request 说明了一个完整且聚焦的预期结果。
- 每个变更文件都为该结果所必需。
- diff 中没有无关的用户工作。
- 未经明确决策，变更不会扩大仓库用途或外部权限。

### 2. 检查文档权威性与版本

- 带日期的偏好变更使用当日现有 checkpoint，或正确命名的新日期配对。
- 早期 checkpoint 均得到保留。
- 固定入口文件只在相关时原位更新。
- `User_Preference_Jiaqi_Zhang_06042026.md` 继续作为 legacy English checkpoint，并保持唯一历史配对豁免。

### 3. 检查中英文一致性

逐一比较每个受影响 Markdown 配对，确认结构、含义、决策、数值、日期、文件名、命令、链接、参考资料、状态与限定条件一致。语言表达可以不同，政策实质不得不同。

若带日期的偏好源文档发生变更，应确认所有受影响的运行时投影及其中文审阅记录已在同一 Pull Request 中更新。任何有意的平台特定差异都必须在 Pull Request 中解释。

### 4. 检查隐私与排除项

- 不存在 Pengfei 文件或任何源自 Pengfei 的材料；它们也未被引用、附加、作为来源、示例或 fixture 使用。
- 不存在凭据、secret、session 数据或真实 token 值。
- 不存在 OneDrive 冲突副本、同步元数据、导出文件或备份归档。
- 不存在把仓库或其内容公开的变更。

### 5. 验证实现

运行并记录：

```bash
python3 scripts/repo_check.py
python3 -m unittest discover -s tests -p 'test_*.py'
git diff --check
```

最后一次编辑后须重新检查最终 diff；过期的验证结果不能作为依据。

### 6. 满足合并门禁

只有同时满足以下条件，Pull Request 才可合并：

- 所有者已完成自审清单；
- 必需检查 `docs-quality` 已在当前 head commit 上通过；
- 全部 review conversation 已解决；
- checklist 或 comment 中没有被掩盖的实质性未决问题；
- 已选择 squash merge。

必需批准数保持为 `0`；不得仅为凑审核数量而添加名义批准者。自审证据应体现在 Pull Request 描述、diff 审核与已解决对话中。

## 审核结果

- **可合并：** 全部门禁通过，执行 squash merge。
- **需修改：** 在同一分支推送修正，重新运行本地检查，等待新的 CI，并复核变更后的 diff。
- **关闭：** 变更已被取代、超出范围或无法满足内容边界时，不合并并关闭。

不得绕过失败或缺失的必需检查。合并后，每台设备开始新工作前都应从 GitHub pull 默认分支；OneDrive 不参与合并后同步。
