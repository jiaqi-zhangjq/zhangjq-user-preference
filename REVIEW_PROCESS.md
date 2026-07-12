# Review Process

[简体中文](REVIEW_PROCESS.CN.md)

This repository uses single-owner self-review. The branch policy requires `0` approving reviews, but merge still requires the `docs-quality` status check and resolution of every review conversation. Pull requests are squash merged.

## Review sequence

### 1. Confirm scope

- The pull request states one coherent intended outcome.
- Every changed file is necessary for that outcome.
- Unrelated user work is absent from the diff.
- The change does not broaden repository purpose or external authority without an explicit decision.

### 2. Check document authority and versioning

- Changes to dated preferences use the current same-day checkpoint or a correctly named new-date pair.
- Earlier checkpoints remain preserved.
- Fixed entry files are updated in place only where relevant.
- `User_Preference_Jiaqi_Zhang_06042026.md` remains a legacy English checkpoint and the sole historical pairing exemption.

### 3. Check English/Chinese parity

For every affected Markdown pair, compare both files for aligned structure, meaning, decisions, values, dates, filenames, commands, links, references, status, and qualifiers. Natural language may differ; policy substance may not.

If the dated preference source changes, confirm that every affected runtime projection and its Chinese review record are updated in the same pull request. Any intentional platform-specific difference must be explained in the pull request.

### 4. Check privacy and exclusions

- No Pengfei file or Pengfei-derived material is present, quoted, attached, referenced as a source, or included in an example or fixture.
- No credential, secret, session data, or real token value is present.
- No OneDrive conflict copy, synchronization metadata, export, or backup archive is present.
- No change makes the repository or its contents public.

### 5. Verify the implementation

Run and record:

```bash
python3 scripts/repo_check.py
python3 -m unittest discover -s tests -p 'test_*.py'
git diff --check
```

Inspect the final diff after the last edit. A stale validation result is not sufficient.

### 6. Satisfy the merge gate

The pull request is mergeable only when all of the following are true:

- the owner has completed the self-review checklist;
- the required `docs-quality` check has passed on the current head commit;
- every review conversation is resolved;
- no material question remains hidden in a checklist or comment; and
- squash merge is selected.

The required approving-review count remains `0`; do not add a nominal approver solely to manufacture a review count. Self-review evidence belongs in the pull request description, diff review, and resolved conversations.

## Review outcomes

- **Ready:** all gates pass; squash merge.
- **Revise:** push corrections to the same branch, re-run local checks, wait for fresh CI, and re-review the changed diff.
- **Close:** close without merge when the change is superseded, out of scope, or cannot satisfy the content boundary.

Do not bypass a failed or missing required check. After merge, pull the default branch from GitHub on every device before starting new work there; OneDrive does not participate in post-merge synchronization.
