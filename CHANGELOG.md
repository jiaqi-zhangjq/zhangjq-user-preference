# Changelog

[简体中文](CHANGELOG.CN.md)

This file records repository-level governance and maintained-document changes. English and Chinese entries must be updated together.

## 2026-07-12

### Added

- Established public, GitHub-first, multi-device governance for `jiaqi-zhangjq/zhangjq-user-preference`, with pre-publication history retained in a separate private archive.
- Added paired repository orientation, contribution, review, and changelog documents.
- Added English and Chinese pull-request templates and document-change issue forms.
- Defined `docs-quality` as the required CI check, with `0` required approvals, required conversation resolution, and squash-only merging.
- Added a versioned pre-commit hook and cross-device line-ending policy.
- Added repository-scoped GitHub `noreply` configuration, effective-identity pre-commit enforcement, and required-CI scanning of introduced commits to prevent personal or work email exposure.

### Clarified

- GitHub is the sole synchronization channel; OneDrive is limited to initial import and deliberate backup snapshots.
- Every maintained Markdown document requires an English/Chinese pair in the same pull request.
- `User_Preference_Jiaqi_Zhang_06042026.md` is a legacy English checkpoint and the sole historical pairing exemption.
- Pengfei files and Pengfei-derived material are permanently excluded.
- Credentials, secrets, session data, and real token values are prohibited.
- Every committed file and GitHub collaboration surface is public; only material approved for public disclosure belongs in the maintained repository.
