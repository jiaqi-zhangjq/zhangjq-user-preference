from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "repo_check.py"

PAIRS = (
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


class RepoCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self._temporary_directory = tempfile.TemporaryDirectory()
        self.repo = Path(self._temporary_directory.name)
        self._write_valid_repository()

    def tearDown(self) -> None:
        self._temporary_directory.cleanup()

    def _write(self, relative_path: str, content: str) -> None:
        path = self.repo / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def _write_valid_repository(self) -> None:
        for english, chinese in PAIRS:
            self._write(english, "# English title\n\n## Shared section\n")
            self._write(chinese, "# 中文标题\n\n## 对应章节\n")

        self._write("User_Preference_Jiaqi_Zhang_06042026.md", "# Legacy English\n")
        self._write(
            "README.md",
            "# English title\n\n## Shared section\n\n"
            "[Chinese version](README.CN.md)\n\n"
            "[Project site](https://example.com/project)\n",
        )

    def _run_check(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.repo)],
            check=False,
            capture_output=True,
            text=True,
        )

    def assert_check_fails_with(self, expected: str) -> None:
        result = self._run_check()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(expected, result.stderr)

    def test_valid_repository_passes(self) -> None:
        result = self._run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("repo_check: OK", result.stdout)
        self.assertEqual(result.stderr, "")

    def test_forbidden_source_file_anywhere_fails(self) -> None:
        forbidden = (
            self.repo
            / "archive"
            / "User_Preference_Pengfei_Leon_Ye_06032026.md"
        )
        forbidden.parent.mkdir(parents=True, exist_ok=True)
        forbidden.write_bytes(b"\xffcontent must not be inspected")
        result = self._run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("forbidden file", result.stderr)
        self.assertNotIn("not valid UTF-8", result.stderr)
        self.assertIn("repo_check: 1 error(s)", result.stderr)

    def test_missing_required_pair_member_fails(self) -> None:
        (self.repo / "README.CN.md").unlink()
        self.assert_check_fails_with("missing paired file: README.CN.md")

    def test_heading_level_sequence_mismatch_fails(self) -> None:
        self._write("README.CN.md", "# 中文标题\n\n### 对应章节\n")
        self.assert_check_fails_with("heading level sequence differs")

    def test_high_confidence_secret_fails(self) -> None:
        access_key = "AKIA" + ("A" * 16)
        self._write("notes.txt", f"credential={access_key}\n")
        self.assert_check_fails_with("possible AWS access key ID")

    def test_legacy_english_still_checks_secrets(self) -> None:
        access_key = "AKIA" + ("A" * 16)
        self._write(
            "User_Preference_Jiaqi_Zhang_06042026.md",
            f"credential={access_key}\n",
        )
        self.assert_check_fails_with("possible AWS access key ID")

    def test_broken_local_markdown_link_fails(self) -> None:
        self._write(
            "README.md",
            "# English title\n\n## Shared section\n\n"
            "[Missing guide](docs/missing.md)\n",
        )
        self.assert_check_fails_with("local link target does not exist")

    def test_legacy_english_still_checks_links(self) -> None:
        self._write(
            "User_Preference_Jiaqi_Zhang_06042026.md",
            "[Missing guide](docs/missing.md)\n",
        )
        self.assert_check_fails_with("local link target does not exist")

    def test_legacy_english_is_exempt_from_markdown_formatting(self) -> None:
        legacy = self.repo / "User_Preference_Jiaqi_Zhang_06042026.md"
        legacy.write_bytes(b"# Legacy English  ")
        result = self._run_check()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_markdown_hygiene_violations_fail(self) -> None:
        path = self.repo / "notes.md"
        path.write_bytes(b"# Notes  \nlast line")
        result = self._run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("trailing whitespace", result.stderr)
        self.assertIn("does not end with a newline", result.stderr)

    def test_non_utf8_markdown_fails(self) -> None:
        (self.repo / "notes.md").write_bytes(b"# Notes\n\xff\n")
        self.assert_check_fails_with("not valid UTF-8")

    def test_unsafe_workflow_fails(self) -> None:
        self._write(
            ".github/workflows/unsafe.yml",
            "name: unsafe\n"
            "on:\n"
            "  pull_request_target:\n"
            "permissions:\n"
            "  contents: write\n"
            "jobs:\n"
            "  check:\n"
            "    runs-on: ubuntu-latest\n"
            "    steps:\n"
            "      - uses: actions/checkout@v4\n",
        )
        result = self._run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("pull_request_target is forbidden", result.stderr)
        self.assertIn("write permission is forbidden", result.stderr)
        self.assertIn("uses must pin a full 40-character commit SHA", result.stderr)

    def test_safe_workflow_and_local_action_pass(self) -> None:
        sha = "a" * 40
        self._write(
            ".github/workflows/safe.yaml",
            "name: safe\n"
            "on:\n"
            "  pull_request:\n"
            "permissions:\n"
            "  contents: read\n"
            "jobs:\n"
            "  check:\n"
            "    runs-on: ubuntu-latest\n"
            "    steps:\n"
            f"      - uses: actions/checkout@{sha}\n"
            "      - uses: ./.github/actions/local-check\n",
        )
        result = self._run_check()
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
