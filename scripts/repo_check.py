#!/usr/bin/env python3
"""Run repository policy checks using only the Python standard library."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


FORBIDDEN_FILENAME = "User_Preference_Pengfei_Leon_Ye_06032026.md"
LEGACY_ENGLISH_FILENAME = "User_Preference_Jiaqi_Zhang_06042026.md"

# The legacy English checkpoint is intentionally not paired. Its original byte
# formatting is preserved, so newline and trailing-whitespace checks are also
# waived for this file; UTF-8, link, and secret checks still apply.
REQUIRED_PAIRS = (
    ("User_Preference_Jiaqi_Zhang_EN_07122026.md", "User_Preference_Jiaqi_Zhang_CN_07122026.md"),
    ("AGENTS.md", "AGENTS.CN.md"),
    ("CLAUDE.md", "CLAUDE.CN.md"),
    ("README.md", "README.CN.md"),
    ("CONTRIBUTING.md", "CONTRIBUTING.CN.md"),
    ("REVIEW_PROCESS.md", "REVIEW_PROCESS.CN.md"),
    ("CHANGELOG.md", "CHANGELOG.CN.md"),
    (
        ".github/PULL_REQUEST_TEMPLATE/english.md",
        ".github/PULL_REQUEST_TEMPLATE/chinese.md",
    ),
)

SKIP_DIRECTORIES = frozenset(
    {".git", "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache"}
)

HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+|$)")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_LINK_RE = re.compile(r"!?\[[^\]\n]*\]\(\s*(<[^>\n]+>|[^\s)]+)")
REFERENCE_LINK_RE = re.compile(r"^\s*\[[^\]\n]+\]:\s*(<[^>\n]+>|\S+)")
AUTOLINK_RE = re.compile(r"<([A-Za-z][A-Za-z0-9+.-]*:[^>\s]+)>")
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*$")
ALLOWED_EXTERNAL_SCHEMES = frozenset({"http", "https", "mailto"})

SECRET_PATTERNS = (
    (
        "AWS access key ID",
        re.compile(r"(?<![A-Z0-9])(?:AKIA|ASIA)[A-Z0-9]{16}(?![A-Z0-9])"),
    ),
    (
        "GitHub access token",
        re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{20,255})\b"),
    ),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
    ("Stripe live secret key", re.compile(r"\bsk_live_[0-9A-Za-z]{16,}\b")),
    (
        "OpenAI API key",
        re.compile(r"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}\b"),
    ),
    (
        "private key",
        re.compile(
            r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----"
        ),
    ),
)


def repository_files(root: Path) -> list[Path]:
    """Return regular, non-symlink repository files in deterministic order."""
    files: list[Path] = []
    for current, directories, filenames in os.walk(root, followlinks=False):
        directories[:] = sorted(
            directory
            for directory in directories
            if directory not in SKIP_DIRECTORIES
            and not (Path(current) / directory).is_symlink()
        )
        current_path = Path(current)
        for filename in sorted(filenames):
            path = current_path / filename
            if path.is_file() and not path.is_symlink():
                files.append(path)
    return files


def display_path(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def read_utf8(path: Path) -> tuple[str | None, str | None]:
    try:
        return path.read_text(encoding="utf-8"), None
    except UnicodeDecodeError:
        return None, "not valid UTF-8"
    except OSError as error:
        return None, f"cannot read file: {error.strerror or error}"


def check_forbidden_file(files: list[Path], root: Path) -> list[str]:
    return [
        f"{display_path(path, root)}: forbidden file must not exist"
        for path in files
        if path.name == FORBIDDEN_FILENAME
    ]


def heading_levels(text: str) -> tuple[int, ...]:
    levels: list[int] = []
    fence_character: str | None = None
    fence_length = 0

    for line in text.splitlines():
        fence = FENCE_RE.match(line)
        if fence:
            marker = fence.group(1)
            if fence_character is None:
                fence_character = marker[0]
                fence_length = len(marker)
            elif marker[0] == fence_character and len(marker) >= fence_length:
                fence_character = None
                fence_length = 0
            continue

        if fence_character is not None:
            continue

        heading = HEADING_RE.match(line)
        if heading:
            levels.append(len(heading.group(1)))

    return tuple(levels)


def check_required_pairs(root: Path) -> list[str]:
    errors: list[str] = []
    for english_name, chinese_name in REQUIRED_PAIRS:
        english_path = root / english_name
        chinese_path = root / chinese_name

        if not english_path.is_file():
            errors.append(f"missing paired file: {english_name}")
        if not chinese_path.is_file():
            errors.append(f"missing paired file: {chinese_name}")
        if not english_path.is_file() or not chinese_path.is_file():
            continue

        english_text, _ = read_utf8(english_path)
        chinese_text, _ = read_utf8(chinese_path)
        if english_text is None or chinese_text is None:
            continue

        english_levels = heading_levels(english_text)
        chinese_levels = heading_levels(chinese_text)
        if english_levels != chinese_levels:
            errors.append(
                f"{english_name} <-> {chinese_name}: heading level sequence differs "
                f"({english_levels} != {chinese_levels})"
            )
    return errors


def markdown_content_lines(text: str):
    """Yield line numbers and prose outside fenced code blocks."""
    fence_character: str | None = None
    fence_length = 0
    for line_number, line in enumerate(text.splitlines(), start=1):
        fence = FENCE_RE.match(line)
        if fence:
            marker = fence.group(1)
            if fence_character is None:
                fence_character = marker[0]
                fence_length = len(marker)
            elif marker[0] == fence_character and len(marker) >= fence_length:
                fence_character = None
                fence_length = 0
            continue
        if fence_character is None:
            yield line_number, re.sub(r"`+[^`]*`+", "", line)


def markdown_link_targets(text: str):
    for line_number, line in markdown_content_lines(text):
        for match in INLINE_LINK_RE.finditer(line):
            yield line_number, match.group(1)
        reference = REFERENCE_LINK_RE.match(line)
        if reference:
            yield line_number, reference.group(1)
        for match in AUTOLINK_RE.finditer(line):
            yield line_number, match.group(1)


def clean_link_target(target: str) -> str:
    if target.startswith("<") and target.endswith(">"):
        return target[1:-1]
    return target


def check_link(path: Path, root: Path, line_number: int, raw_target: str) -> str | None:
    target = clean_link_target(raw_target)
    if not target or target.startswith("#"):
        return None

    parsed = urlsplit(target)
    if parsed.scheme:
        scheme = parsed.scheme.lower()
        if not SCHEME_RE.fullmatch(parsed.scheme) or scheme not in ALLOWED_EXTERNAL_SCHEMES:
            return (
                f"{display_path(path, root)}:{line_number}: unsupported URL scheme "
                f"'{parsed.scheme}'"
            )
        return None

    if target.startswith("//"):
        return (
            f"{display_path(path, root)}:{line_number}: external link must include "
            "an allowed URL scheme"
        )

    relative_target = unquote(parsed.path)
    if not relative_target:
        return None
    if relative_target.startswith("/"):
        candidate = root / relative_target.lstrip("/")
    else:
        candidate = path.parent / relative_target
    if not candidate.exists():
        return (
            f"{display_path(path, root)}:{line_number}: local link target does not exist: "
            f"{relative_target}"
        )
    return None


def check_markdown(files: list[Path], root: Path) -> list[str]:
    errors: list[str] = []
    for path in files:
        if path.name == FORBIDDEN_FILENAME or path.suffix.lower() != ".md":
            continue
        text, read_error = read_utf8(path)
        relative_path = display_path(path, root)
        if read_error:
            errors.append(f"{relative_path}: {read_error}")
            continue
        assert text is not None

        if path.name != LEGACY_ENGLISH_FILENAME:
            if not text.endswith("\n"):
                errors.append(f"{relative_path}: does not end with a newline")
            for line_number, line in enumerate(text.splitlines(), start=1):
                if line.endswith((" ", "\t")):
                    errors.append(f"{relative_path}:{line_number}: trailing whitespace")

        for line_number, target in markdown_link_targets(text):
            link_error = check_link(path, root, line_number, target)
            if link_error:
                errors.append(link_error)
    return errors


def check_secrets(files: list[Path], root: Path) -> list[str]:
    errors: list[str] = []
    for path in files:
        if path.name == FORBIDDEN_FILENAME:
            continue
        try:
            data = path.read_bytes()
        except OSError as error:
            errors.append(
                f"{display_path(path, root)}: cannot scan for secrets: "
                f"{error.strerror or error}"
            )
            continue
        if b"\x00" in data:
            continue
        text = data.decode("utf-8", errors="ignore")
        for secret_name, pattern in SECRET_PATTERNS:
            for match in pattern.finditer(text):
                line_number = text.count("\n", 0, match.start()) + 1
                errors.append(
                    f"{display_path(path, root)}:{line_number}: possible {secret_name}"
                )
    return errors


def yaml_without_comment(line: str) -> str:
    return line.split(" #", maxsplit=1)[0]


def unquote_yaml_scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def check_workflow(path: Path, root: Path) -> list[str]:
    text, read_error = read_utf8(path)
    relative_path = display_path(path, root)
    if read_error:
        return [f"{relative_path}: workflow {read_error}"]
    assert text is not None

    errors: list[str] = []
    permissions_indent: int | None = None
    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        logical_line = yaml_without_comment(raw_line)
        stripped = logical_line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if re.search(r"(?<![A-Za-z0-9_-])pull_request_target(?![A-Za-z0-9_-])", stripped):
            errors.append(
                f"{relative_path}:{line_number}: pull_request_target is forbidden"
            )

        indentation = len(logical_line) - len(logical_line.lstrip(" "))
        permissions = re.match(r"^\s*permissions\s*:\s*(.*)$", logical_line)
        if permissions:
            value = permissions.group(1).strip()
            if re.search(r"\bwrite(?:-all)?\b", value, flags=re.IGNORECASE):
                errors.append(
                    f"{relative_path}:{line_number}: write permission is forbidden"
                )
            permissions_indent = indentation if not value else None
        elif permissions_indent is not None:
            if indentation <= permissions_indent:
                permissions_indent = None
            elif re.match(
                r"^\s*[A-Za-z-]+\s*:\s*write(?:-all)?\s*$",
                logical_line,
                flags=re.IGNORECASE,
            ):
                errors.append(
                    f"{relative_path}:{line_number}: write permission is forbidden"
                )

        uses = re.match(r"^\s*(?:-\s*)?uses\s*:\s*(.+?)\s*$", logical_line)
        if uses:
            action = unquote_yaml_scalar(uses.group(1))
            if not action.startswith("./") and not re.fullmatch(
                r"[^@\s]+@[0-9A-Fa-f]{40}", action
            ):
                errors.append(
                    f"{relative_path}:{line_number}: uses must pin a full "
                    "40-character commit SHA"
                )

    return errors


def check_workflows(files: list[Path], root: Path) -> list[str]:
    workflow_root = root / ".github" / "workflows"
    errors: list[str] = []
    for path in files:
        if path.suffix.lower() not in {".yml", ".yaml"}:
            continue
        try:
            path.relative_to(workflow_root)
        except ValueError:
            continue
        errors.extend(check_workflow(path, root))
    return errors


def run_checks(root: Path) -> list[str]:
    files = repository_files(root)
    errors: list[str] = []
    errors.extend(check_forbidden_file(files, root))
    errors.extend(check_required_pairs(root))
    errors.extend(check_markdown(files, root))
    errors.extend(check_secrets(files, root))
    errors.extend(check_workflows(files, root))
    return errors


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate repository policy constraints.")
    parser.add_argument(
        "repository",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="repository root (default: parent of the scripts directory)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.repository.resolve()
    if not root.is_dir():
        print(f"ERROR: repository root is not a directory: {root}", file=sys.stderr)
        return 2

    errors = run_checks(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"repo_check: {len(errors)} error(s)", file=sys.stderr)
        return 1

    print("repo_check: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
