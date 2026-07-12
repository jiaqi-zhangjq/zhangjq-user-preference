# zhangjq-user-preference

[简体中文](README.CN.md)

Public, GitHub-first governance for Jiaqi Zhang's user-preference source documents and runtime projections. The maintained repository is `jiaqi-zhangjq/zhangjq-user-preference`; its pre-publication history remains in a separate private archive.

## Operating model

- GitHub is the sole synchronization and coordination channel.
- Each device uses its own independent clone. Do not place a working clone inside a OneDrive-synchronized directory.
- Exchange changes between devices only through branches, pull requests, and merged commits on GitHub.
- OneDrive is permitted only for the initial import or a deliberate backup snapshot. It is never an active working copy, merge mechanism, or peer-to-peer sync channel.
- Use one active editing device per branch. Before starting work on another device, finish or publish the current branch, then fetch and pull from GitHub.

## Document map

| Document | Role | Pairing status |
| --- | --- | --- |
| `User_Preference_Jiaqi_Zhang_EN_07122026.md` / `User_Preference_Jiaqi_Zhang_CN_07122026.md` | Current dated preference source | Required English/Chinese pair |
| `AGENTS.md` / `AGENTS.CN.md` | Codex runtime projection and Chinese review record | Required pair |
| `CLAUDE.md` / `CLAUDE.CN.md` | Claude Code runtime projection and Chinese review record | Required pair |
| `User_Preference_Jiaqi_Zhang_06042026.md` | Legacy English checkpoint | Historical pairing exemption; preserve as an unpaired checkpoint |
| `README.md` / `README.CN.md` | Repository orientation | Required pair |
| `CONTRIBUTING.md` / `CONTRIBUTING.CN.md` | Change workflow | Required pair |
| `REVIEW_PROCESS.md` / `REVIEW_PROCESS.CN.md` | Single-owner review and merge policy | Required pair |
| `CHANGELOG.md` / `CHANGELOG.CN.md` | Repository-level change record | Required pair |

The `06042026` file is the only approved historical exception to Markdown pairing. Do not create a retrospective Chinese counterpart merely to satisfy the current rule.

## Content boundary

- Never add Pengfei files or Pengfei-derived material to this repository. This exclusion covers working files, attachments, exports, backups, examples, and copied passages.
- Do not commit credentials, access keys, secrets, session data, or real token values. Use unmistakable placeholders when an example requires a credential-shaped value.
- Keep OneDrive metadata, conflict copies, temporary exports, and backup archives outside the working tree.
- Treat every committed file, issue, pull request, workflow log, and artifact as public. Do not add material that has not been approved for public disclosure, and never move private-archive content into a public collaboration surface.

If excluded material is discovered before merge, remove it from the branch and re-run validation. If it has already reached the default branch or remote history, stop further distribution and perform a deliberate repository-history cleanup before resuming normal changes.

## Markdown pairing rule

Every new or substantively maintained Markdown document must have a synchronized English and Simplified Chinese counterpart in the same pull request.

- Fixed entry documents use `NAME.md` and `NAME.CN.md`.
- Dated documents use `Document_Name_EN_MMDDYYYY.md` and `Document_Name_CN_MMDDYYYY.md`.
- GitHub template pairs may use purpose-specific names such as `english.md` and `chinese.md` when the directory provides the pairing context.
- Paired files must align in structure, meaning, decisions, values, links, references, status, and version date. Write each language idiomatically; do not force sentence-by-sentence translation.

## Change workflow

1. Update the local default branch from GitHub and create a short-lived branch.
2. On a new clone, configure the repository-scoped GitHub `noreply` commit address:

   ```bash
   noreply_email=$(gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"')
   git config user.email "$noreply_email"
   ```

3. Enable the versioned pre-commit hook once. It checks the effective author and committer identities before each commit:

   ```bash
   git config core.hooksPath .githooks
   ```

4. Make the smallest coherent change. Update every affected language pair and runtime projection in the same branch.
5. Run the local quality gate:

   ```bash
   python3 scripts/repo_check.py
   python3 -m unittest discover -s tests -p 'test_*.py'
   git diff --check
   ```

6. Open a pull request using the English or Chinese template.
7. Complete the single-owner self-review, allow the required `docs-quality` check to pass, and resolve every review conversation.
8. Squash merge the pull request. Do not merge with a failing or missing required check.
9. Pull the merged default branch on every device before starting the next change there.

See [CONTRIBUTING.md](CONTRIBUTING.md) for authoring rules and [REVIEW_PROCESS.md](REVIEW_PROCESS.md) for the review gate.

## Required repository settings

Protect the default branch with these controls:

- changes enter through pull requests;
- required approving-review count: `0`;
- required status check: `docs-quality`;
- `docs-quality` scans every commit introduced by a pull request or push for non-`noreply` author or committer email addresses;
- all review conversations must be resolved before merge; and
- squash merge is the only permitted merge method.

These settings support a single-owner repository: review discipline comes from the documented self-review and automated checks, not from an artificial second approver.

## Change history

Record repository-level governance and source-document changes in [CHANGELOG.md](CHANGELOG.md). Keep detailed rationale in the pull request so the squash commit remains a concise historical checkpoint.
