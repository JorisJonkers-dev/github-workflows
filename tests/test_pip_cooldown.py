"""Every `pip install` in the workflows and actions keeps the 7-day release age.

Each `pip install` command line must pass `--uploaded-prior-to` (the 7-day
cooldown that keeps brand-new releases out of CI), or be the pinned pip upgrade
itself (`pip install --disable-pip-version-check "pip==<version>"`), which
Renovate moves. Checked line by line on the raw text, because folded scalars
(python-ci.yml's install-command default) span several lines.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

WORKFLOW_FILES = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
ACTION_FILES = sorted((ROOT / "actions").rglob("action.yml"))
SCRIPT_FILES = sorted((ROOT / "actions").rglob("*.sh"))

# The pip upgrade pin the cooldown rule allows instead of a cooldown flag.
PINNED_PIP_UPGRADE_RE = re.compile(
    r"pip install .*--disable-pip-version-check.*['\"]pip==[^'\"]+['\"]"
)


def pip_install_offenses(text: str) -> list[str]:
    """Describe each `pip install` line missing the cooldown or the pin."""
    findings: list[str] = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        stripped = raw.strip()
        if stripped.startswith("#") or "pip install" not in stripped:
            continue
        if "--uploaded-prior-to" in stripped:
            continue
        if PINNED_PIP_UPGRADE_RE.search(stripped):
            continue
        findings.append(f"line {lineno}: {stripped}")
    return findings


class PipCooldown(unittest.TestCase):
    def test_every_pip_install_has_the_cooldown_or_pin(self) -> None:
        failures = []
        for path in WORKFLOW_FILES + ACTION_FILES + SCRIPT_FILES:
            rel = path.relative_to(ROOT)
            findings = pip_install_offenses(path.read_text(encoding="utf-8"))
            failures += [f"{rel}: {finding}" for finding in findings]
        self.assertEqual([], failures)


if __name__ == "__main__":
    unittest.main()
