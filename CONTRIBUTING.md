# Contributing

[简体中文](CONTRIBUTING.CN.md)

This is a public, single-owner repository. The same workflow applies whether a change begins as a local edit, an issue, or a direct request to the owner.

## Before editing

1. Work from an independent local clone that is not inside a OneDrive-synchronized directory.
2. Fetch from GitHub and update the local default branch.
3. On every new clone, configure the repository-scoped GitHub `noreply` address with `noreply_email=$(gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"')` followed by `git config user.email "$noreply_email"`.
4. Run `git config core.hooksPath .githooks` once to enable the versioned pre-commit hook, which rejects non-`noreply` effective author or committer identities.
5. Confirm that unrelated local work is preserved before changing files.
6. Create a short-lived branch with a descriptive name, such as `docs/clarify-evidence-rule` or `chore/update-governance`.
7. Use only one active editing device for that branch. GitHub is the only channel for moving the branch to another device.

An issue is optional for a small, already-defined change. Use one of the document-change issue forms when the scope, affected projections, or acceptance criteria need to be settled first.

## Choose the correct document path

### Dated preference source

- Within the same calendar date, update that date's English/Chinese checkpoint in place.
- On a later date, copy the latest dated pair to a new pair named `Document_Name_EN_MMDDYYYY.md` and `Document_Name_CN_MMDDYYYY.md`, then edit the new pair.
- Preserve prior dated checkpoints. Do not use `_vNext`, `_final`, or similar floating version labels.
- When a source change affects runtime behavior, update the applicable `AGENTS.md` / `AGENTS.CN.md` and `CLAUDE.md` / `CLAUDE.CN.md` projections in the same pull request.

### Fixed entry and governance documents

Update fixed pairs such as `AGENTS.md` / `AGENTS.CN.md`, `README.md` / `README.CN.md`, and the other governance pairs in place. Git history and the dated preference source preserve their evolution.

### Legacy checkpoint

`User_Preference_Jiaqi_Zhang_06042026.md` is a legacy English checkpoint and the sole historical pairing exemption. Preserve it as an unpaired historical record. Do not modernize, translate, or silently fold changes back into it.

## Pair every Markdown change

Every new or substantively maintained Markdown document requires an English and Simplified Chinese counterpart in the same pull request. A pair is complete only when both files align on:

- purpose and scope;
- heading structure and content coverage;
- rules, decisions, exceptions, and qualifiers;
- values, dates, filenames, commands, and repository settings;
- links, references, status, and version date; and
- material limitations or unresolved items.

Write each language idiomatically. Literal sentence order may differ, but neither file may introduce a material rule or implication absent from its counterpart. Language-specific navigation links may differ when they lead readers to the corresponding language file.

## Keep source and projections consistent

Treat the current dated English/Chinese preference pair as the maintained source. `AGENTS.md` and `CLAUDE.md` are platform-specific English runtime entry files; their `.CN.md` counterparts are synchronized Chinese review records.

For every substantive source change:

1. identify which runtime projections are affected;
2. update both language files for each affected projection;
3. preserve platform-specific constraints instead of forcing identical wording across platforms; and
4. explain any intentional source-to-projection difference in the pull request.

Do not direct a runtime entry file to import its Chinese review record unless an explicit design change requires that behavior.

## Content and privacy rules

- Never add Pengfei files or Pengfei-derived material. Do not use them as examples, attachments, sources, fixtures, or backup content.
- Do not add credentials, access keys, secrets, session data, or real token values. Use obvious placeholders such as `<TOKEN>` where a shape example is unavoidable.
- Do not add OneDrive conflict files, synchronization metadata, exports, or backup archives to the working tree.
- Treat repository content and all GitHub collaboration surfaces as public. Do not add personal contact details, non-public third-party or employer information, private-archive material, or any other content that has not been approved for public disclosure.
- Use the repository-scoped GitHub `noreply` address for every author and committer identity; do not expose a personal or work email in Git history. The hook checks local commits, and required CI independently scans every commit introduced by a pull request or push so that bypassing the hook cannot authorize a merge.
- Keep changes within the purpose of personal preference governance and its supporting repository controls.

## Validate locally

Run all three commands from the repository root:

```bash
python3 scripts/repo_check.py
python3 -m unittest discover -s tests -p 'test_*.py'
git diff --check
```

Then inspect the complete diff, including renamed and newly added files. Local success does not replace the required `docs-quality` check on the pull request.

## Open the pull request

Use `.github/PULL_REQUEST_TEMPLATE/english.md` or `chinese.md`. The description must make the review path reproducible:

- state the intended outcome and affected documents;
- identify the source file and every affected projection;
- confirm English/Chinese semantic synchronization;
- identify any intentional platform-specific divergence;
- confirm the `06042026` legacy exemption remains intact;
- confirm that no Pengfei material or real token value is included; and
- record the local validation results.

Keep the branch focused. Split unrelated policy, wording, tooling, or repository-setting changes into separate pull requests when they cannot be reviewed as one coherent decision.

## Review and merge

This repository uses single-owner self-review with `0` required approving reviews. Before merge, the owner must:

1. complete the review checklist in [REVIEW_PROCESS.md](REVIEW_PROCESS.md);
2. wait for the required `docs-quality` status check to pass;
3. resolve every review conversation; and
4. squash merge the pull request.

Do not bypass a failing or missing required check. After merge, delete the short-lived branch when appropriate and pull the updated default branch on each device before editing there again.
