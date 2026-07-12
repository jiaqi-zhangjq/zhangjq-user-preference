# 贡献与变更指南

[English](CONTRIBUTING.md)

这是一个 public、单一所有者仓库。无论变更来自本地编辑、issue 还是所有者的直接请求，都适用同一流程。

## 编辑前准备

1. 使用独立的本地 clone，且 clone 不得位于 OneDrive 同步目录内。
2. 从 GitHub fetch，并更新本地默认分支。
3. 每次新 clone 后，先运行 `noreply_email=$(gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"')`，再运行 `git config user.email "$noreply_email"`，配置仅作用于本仓库的 GitHub `noreply` 地址。
4. 运行一次 `git config core.hooksPath .githooks`，启用会拒绝实际 author 或 committer identity 使用非 `noreply` 邮箱的版本化 pre-commit hook。
5. 修改文件前，确认无关的本地工作已妥善保留。
6. 创建名称清楚的短生命周期分支，例如 `docs/clarify-evidence-rule` 或 `chore/update-governance`。
7. 同一分支同时只在一台设备上编辑；把分支转移到其他设备时，GitHub 是唯一渠道。

对于范围明确的小改动，可以不创建 issue。若需先确定范围、受影响投影或验收标准，则使用相应的文档变更 issue form。

## 选择正确的文档路径

### 带日期的偏好源文档

- 同一自然日内，直接更新该日期的中英文 checkpoint。
- 日期变化后，把最新带日期配对复制为 `Document_Name_EN_MMDDYYYY.md` 与 `Document_Name_CN_MMDDYYYY.md`，再修改新配对。
- 保留此前所有带日期 checkpoint；不得使用 `_vNext`、`_final` 等浮动版本标签。
- 源文档变更影响运行时行为时，应在同一 Pull Request 中更新适用的 `AGENTS.md` / `AGENTS.CN.md` 与 `CLAUDE.md` / `CLAUDE.CN.md` 投影。

### 固定入口与治理文档

`AGENTS.md` / `AGENTS.CN.md`、`README.md` / `README.CN.md` 及其他固定治理配对应原位更新。它们的演变由 Git 历史和带日期的偏好源文档保留。

### Legacy checkpoint

`User_Preference_Jiaqi_Zhang_06042026.md` 是 legacy English checkpoint，也是唯一的历史配对豁免。须将其保留为未配对的历史记录；不得现代化改写、翻译，或把新变更静默回写其中。

## 每项 Markdown 变更均须配对

每个新建或实质性维护的 Markdown 文档，都必须在同一 Pull Request 中包含英文和简体中文对应文件。只有以下方面在两份文件中一致，才算完成配对：

- 目的与范围；
- 标题结构与内容覆盖；
- 规则、决策、例外和限定条件；
- 数值、日期、文件名、命令和仓库设置；
- 链接、参考资料、状态和版本日期；
- 重要限制或未决事项。

两种语言都应自然表达，句序可以不同，但任何一份文件都不得单方面引入另一份没有的重要规则或含义。语言导航链接若分别指向相应语言文件，可以合理不同。

## 保持源文档与投影一致

当前带日期的中英文偏好配对是受维护的源文档。`AGENTS.md` 与 `CLAUDE.md` 是面向相应平台的英文运行时入口，`.CN.md` 对应文件是语义同步的中文审阅记录。

每次实质性修改源文档时：

1. 判断哪些运行时投影受到影响；
2. 更新每个受影响投影的中英文文件；
3. 保留平台特定约束，不强求跨平台逐字一致；
4. 在 Pull Request 中解释任何有意保留的源文档—投影差异。

除非明确的设计变更要求这样做，否则不要让英文运行时入口去导入其中文审阅记录。

## 内容与隐私规则

- Pengfei 文件及任何源自 Pengfei 的材料永不纳入。不得把它们用作示例、附件、来源、fixture 或备份内容。
- 不得添加凭据、access key、secret、session 数据或真实 token 值。确需展示值的形状时，使用 `<TOKEN>` 等明显占位符。
- 不得把 OneDrive 冲突文件、同步元数据、导出文件或备份归档加入工作树。
- 仓库内容与全部 GitHub 协作界面均应视为公开。不得添加个人联系方式、非公开的第三方或雇主信息、private archive 材料，或任何未经批准公开的内容。
- 每个 author 与 committer identity 都必须使用仅作用于本仓库的 GitHub `noreply` 地址；不得在 Git 历史中暴露个人或工作邮箱。hook 检查本地 commit，必需 CI 会独立扫描每次 Pull Request 或 push 引入的全部 commit，因此绕过 hook 也不能获得合并授权。
- 变更范围应限于个人偏好治理及其配套仓库控制。

## 本地验证

在仓库根目录运行以下三条命令：

```bash
python3 scripts/repo_check.py
python3 -m unittest discover -s tests -p 'test_*.py'
git diff --check
```

随后检查完整 diff，包括重命名和新建文件。本地通过不能替代 Pull Request 上必需的 `docs-quality` 检查。

## 创建 Pull Request

使用 `.github/PULL_REQUEST_TEMPLATE/english.md` 或 `chinese.md`。描述必须让审核路径可复现：

- 说明预期结果与受影响文档；
- 指明源文件和每个受影响投影；
- 确认中英文语义同步；
- 说明任何有意的平台特定差异；
- 确认 `06042026` 历史豁免保持不变；
- 确认未包含 Pengfei 材料或真实 token 值；
- 记录本地验证结果。

分支应保持聚焦。若互不相关的政策、措辞、工具或仓库设置变更无法作为一个完整决策审核，应拆成不同 Pull Request。

## 审核与合并

本仓库采用单一所有者自审，必需批准数为 `0`。合并前，所有者必须：

1. 完成 [REVIEW_PROCESS.CN.md](REVIEW_PROCESS.CN.md) 中的审核清单；
2. 等待必需 status check `docs-quality` 通过；
3. 解决全部 review conversation；
4. 使用 squash merge 合并 Pull Request。

不得绕过失败或缺失的必需检查。合并后，可在适当时删除短生命周期分支；每台设备再次开始编辑前，都应先 pull 更新后的默认分支。
