from __future__ import annotations

import datetime as dt
import os
import shutil
import subprocess
import tempfile
import tomllib
import unittest
from contextlib import chdir
from pathlib import Path

from scripts.renovate_relock import changed_requirements, expired, main, read_exemptions, write_exemptions

PYPROJECT = """\
[project]
name = "t"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["boto3==1.44.0", "requests[socks]==2.32.0"]

[dependency-groups]
dev = ["pytest==8.0.0"]

[tool.uv]
# uv resolves only releases at least 7 days old.
exclude-newer = "7 days"

[tool.ruff]
line-length = 100
"""

NOW = dt.datetime(2026, 12, 10, 12, 0, tzinfo=dt.UTC)


class FindingTheFix(unittest.TestCase):
    def test_a_changed_pin_is_the_fix(self) -> None:
        head = PYPROJECT.replace("boto3==1.44.0", "boto3==1.44.22")
        self.assertEqual(changed_requirements(PYPROJECT, head), ["boto3"])

    def test_extras_groups_and_spelling_are_read(self) -> None:
        head = PYPROJECT.replace("requests[socks]==2.32.0", "requests[socks]==2.32.4").replace("pytest==8.0.0", "pytest==8.0.1")
        self.assertEqual(changed_requirements(PYPROJECT, head), ["requests", "pytest"])

    def test_an_unchanged_project_has_no_fix(self) -> None:
        self.assertEqual(changed_requirements(PYPROJECT, PYPROJECT), [])

    def test_a_new_project_counts_every_requirement(self) -> None:
        self.assertEqual(changed_requirements(None, PYPROJECT), ["boto3", "requests", "pytest"])


class WritingTheExemptions(unittest.TestCase):
    def test_the_first_name_goes_under_the_window_as_one_inline_table(self) -> None:
        text = write_exemptions(PYPROJECT, {"boto3": "2026-12-10T12:00:00Z"})
        self.assertIn('exclude-newer = "7 days"\nexclude-newer-package = { boto3 = "2026-12-10T12:00:00Z" }\n', text)
        self.assertEqual(read_exemptions(text), {"boto3": "2026-12-10T12:00:00Z"})

    def test_more_names_stay_on_the_one_line(self) -> None:
        text = write_exemptions(PYPROJECT, {"boto3": "2026-12-10T12:00:00Z"})
        text = write_exemptions(text, {"boto3": "2026-12-10T12:00:00Z", "botocore": False, "zope.interface": "2026-12-10T12:00:00Z"})
        self.assertEqual(text.count("exclude-newer-package"), 1)
        self.assertEqual(read_exemptions(text), {"boto3": "2026-12-10T12:00:00Z", "botocore": False, "zope.interface": "2026-12-10T12:00:00Z"})

    def test_a_comment_on_the_line_is_kept(self) -> None:
        text = PYPROJECT.replace('exclude-newer = "7 days"\n', 'exclude-newer = "7 days"\nexclude-newer-package = { boto3 = false } # by hand\n')
        self.assertIn("exclude-newer-package = { boto3 = false, botocore = false } # by hand\n", write_exemptions(text, {"boto3": False, "botocore": False}))

    def test_no_names_left_removes_the_line(self) -> None:
        text = write_exemptions(PYPROJECT, {"boto3": "2026-12-10T12:00:00Z"})
        self.assertEqual(write_exemptions(text, {}), PYPROJECT)

    def test_other_tables_are_untouched(self) -> None:
        text = write_exemptions(PYPROJECT, {"boto3": False})
        self.assertEqual(tomllib.loads(text)["tool"]["ruff"], {"line-length": 100})


class ExpiringTheExemptions(unittest.TestCase):
    def test_a_name_let_through_over_7_days_ago_expires(self) -> None:
        exemptions = {"old": "2026-12-01T00:00:00Z", "new": "2026-12-09T00:00:00Z", "kept": False}
        self.assertEqual(expired(exemptions, NOW), ["old"])


def git(directory: Path, *args: str) -> str:
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}
    return subprocess.run(["git", *args], cwd=directory, env=env, check=True, capture_output=True, text=True).stdout.strip()


@unittest.skipUnless(os.environ.get("RELOCK_INTEGRATION") == "1", "set RELOCK_INTEGRATION=1 to lock against PyPI and crates.io")
class RelockingARenovateFix(unittest.TestCase):
    """Real locks: needs uv, cargo 1.100 or newer, and a release under 7 days old (set below)."""

    # A pin in the window and a release inside it; boto3 needs the botocore of the same day.
    UV_OLD, UV_NEW = os.environ.get("RELOCK_UV_OLD", "boto3==1.44.0"), os.environ.get("RELOCK_UV_NEW", "boto3==1.44.22")
    CARGO_OLD, CARGO_NEW = os.environ.get("RELOCK_CARGO_OLD", "=1.0.154"), os.environ.get("RELOCK_CARGO_NEW", "=1.0.157")

    def setUp(self) -> None:
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo)
        git(self.repo, "init", "-q")

    def commit(self) -> str:
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "x")
        return git(self.repo, "rev-parse", "HEAD")

    def test_a_young_python_fix_is_let_through_with_what_it_needs(self) -> None:
        pyproject = self.repo / "pyproject.toml"
        pyproject.write_text(PYPROJECT.replace("boto3==1.44.0", self.UV_OLD))
        subprocess.run(["uv", "lock", "-q"], cwd=self.repo, check=True)
        base = self.commit()
        pyproject.write_text(pyproject.read_text().replace(self.UV_OLD, self.UV_NEW))
        self.commit()
        with chdir(self.repo):
            main(["--base", base, "--security"])
        self.assertEqual(set(read_exemptions(pyproject.read_text())), {"boto3", "botocore"})
        subprocess.run(["uv", "lock", "--check"], cwd=self.repo, check=True)

    def test_an_expired_name_is_dropped_and_the_lock_follows(self) -> None:
        pyproject = self.repo / "pyproject.toml"
        eight_days_ago = (dt.datetime.now(dt.UTC) - dt.timedelta(days=8)).strftime("%Y-%m-%dT%H:%M:%SZ")
        pyproject.write_text(write_exemptions(PYPROJECT, {"boto3": eight_days_ago}))
        subprocess.run(["uv", "lock", "-q"], cwd=self.repo, check=True)
        base = self.commit()
        with chdir(self.repo):
            main(["--base", base])
        self.assertEqual(read_exemptions(pyproject.read_text()), {})
        subprocess.run(["uv", "lock", "--check"], cwd=self.repo, check=True)

    def test_a_young_crate_is_locked_with_the_age_off_once(self) -> None:
        (self.repo / "src").mkdir()
        (self.repo / "src" / "main.rs").write_text("fn main() {}\n")
        (self.repo / ".cargo").mkdir()
        (self.repo / ".cargo" / "config.toml").write_text('[registry]\nglobal-min-publish-age = "7 days"\n')
        manifest = self.repo / "Cargo.toml"
        manifest.write_text(f'[package]\nname = "t"\nversion = "0.1.0"\nedition = "2024"\n\n[dependencies]\nserde_json = "{self.CARGO_OLD}"\n')
        subprocess.run(["cargo", "generate-lockfile", "-q"], cwd=self.repo, check=True)
        base = self.commit()
        manifest.write_text(manifest.read_text().replace(self.CARGO_OLD, self.CARGO_NEW))
        self.commit()
        with chdir(self.repo):
            main(["--base", base, "--security"])
        self.assertIn(f'version = "{self.CARGO_NEW.lstrip("=")}"', (self.repo / "Cargo.lock").read_text())
        subprocess.run(["cargo", "metadata", "--locked", "--format-version", "1"], cwd=self.repo, check=True, capture_output=True)


if __name__ == "__main__":
    unittest.main()
