#!/usr/bin/env python3
"""Lock a Renovate vulnerability fix that a repository's own 7-day release age refuses.

Renovate opens a vulnerability fix at once and passes no release age to the package manager,
but Cargo's `global-min-publish-age` in `.cargo/config.toml` and uv's `exclude-newer` in
`pyproject.toml` still apply to its lockfile update. A fix younger than 7 days then lands with the
manifest pinned to it and the lockfile untouched, and CI fails. This script finishes that update
for the one fix, and keeps the 7-day age for everything else:

- Cargo: every workspace whose manifests the pull request changed is relocked with the age off
  for that one command (`cargo update --workspace`, which only adds what the new pins need).
- uv: every package whose requirement the pull request changed is let through by name with
  `exclude-newer-package = { <name> = "<now>" }`, and so is each package uv then reports as
  filtered by `exclude-newer` (boto3 needs the botocore released the same day).

On every Renovate pull request, a fix or not, an `exclude-newer-package` timestamp older than the
7 days is removed again and the lock refreshed: by then the release is old enough for the window
itself, so the name no longer needs letting through.

    renovate_relock.py --base <sha> [--security]
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

WINDOW = dt.timedelta(days=7)
# uv's hint names one filtered package at a time; a fix rarely drags in more than a few.
MAX_LOCK_ATTEMPTS = 25

FILTERED = re.compile(r"`([A-Za-z0-9._-]+)` was filtered by `exclude-newer`")
REQUIREMENT_NAME = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)")
SECTION = re.compile(r"^\s*\[\[?\s*([^\]]+?)\s*\]\]?\s*(#.*)?$")
EXEMPTIONS = re.compile(r"^(?P<indent>\s*)exclude-newer-package\s*=\s*(?P<table>\{.*\})\s*(?P<comment>#.*)?$")
WINDOW_LINE = re.compile(r"^\s*exclude-newer\s*=")


def normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def tracked(name: str) -> list[Path]:
    return [Path(p) for p in git("ls-files", "--", f"*{name}", name).split() if Path(p).name == name]


def at_base(base: str, path: Path) -> str | None:
    try:
        return git("show", f"{base}:{path.as_posix()}")
    except subprocess.CalledProcessError:
        return None


def requirements(pyproject: dict) -> dict[str, str]:
    """Every requirement string in a pyproject by normalized name, the way it is written."""
    found: list[str] = []
    project = pyproject.get("project", {})
    found += project.get("dependencies", [])
    for group in project.get("optional-dependencies", {}).values():
        found += group
    for group in pyproject.get("dependency-groups", {}).values():
        found += [r for r in group if isinstance(r, str)]
    found += pyproject.get("tool", {}).get("uv", {}).get("dev-dependencies", [])
    named: dict[str, str] = {}
    for requirement in found:
        match = REQUIREMENT_NAME.match(requirement)
        if match:
            named[normalize(match.group(1))] = " ".join(requirement.split())
    return named


def changed_requirements(base_text: str | None, head_text: str) -> list[str]:
    """The names whose requirement the pull request added or changed, in the order they appear."""
    base = requirements(tomllib.loads(base_text)) if base_text else {}
    return [name for name, spec in requirements(tomllib.loads(head_text)).items() if base.get(name) != spec]


def uv_section(lines: list[str]) -> tuple[int, int] | None:
    """The line range of the [tool.uv] table, without its header."""
    start = None
    for i, line in enumerate(lines):
        match = SECTION.match(line)
        if not match:
            continue
        if start is not None:
            return start, i
        if match.group(1) == "tool.uv":
            start = i + 1
    return (start, len(lines)) if start is not None else None


def has_window(text: str) -> bool:
    return "exclude-newer" in tomllib.loads(text).get("tool", {}).get("uv", {})


def read_exemptions(text: str) -> dict[str, object]:
    return dict(tomllib.loads(text).get("tool", {}).get("uv", {}).get("exclude-newer-package", {}))


BARE_KEY = re.compile(r"^[A-Za-z0-9_-]+$")


def toml_key(key: str) -> str:
    return key if BARE_KEY.match(key) else toml_value(key)


def toml_value(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, dt.datetime):
        return f'"{value.astimezone(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")}"'
    return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'


def write_exemptions(text: str, exemptions: dict[str, object]) -> str:
    """The pyproject with `exclude-newer-package` set to exactly these entries, on one line.

    A second `exclude-newer-package` line is a TOML error, so the table stays one inline table.
    """
    lines = text.splitlines(keepends=True)
    bounds = uv_section(lines)
    if bounds is None:
        raise ValueError("pyproject.toml has no [tool.uv] table")
    start, end = bounds
    body = ", ".join(f"{toml_key(key)} = {toml_value(value)}" for key, value in exemptions.items())
    existing = next((i for i in range(start, end) if EXEMPTIONS.match(lines[i].rstrip("\n"))), None)
    if existing is not None:
        match = EXEMPTIONS.match(lines[existing].rstrip("\n"))
        assert match is not None
        if not exemptions:
            del lines[existing]
        else:
            comment = f" {match.group('comment')}" if match.group("comment") else ""
            lines[existing] = f"{match.group('indent')}exclude-newer-package = {{ {body} }}{comment}\n"
    elif exemptions:
        anchor = next((i for i in range(start, end) if WINDOW_LINE.match(lines[i])), end - 1)
        lines.insert(anchor + 1, f"exclude-newer-package = {{ {body} }}\n")
    result = "".join(lines)
    tomllib.loads(result)
    return result


def parse_time(value: object) -> dt.datetime | None:
    if isinstance(value, dt.datetime):
        return value if value.tzinfo else value.replace(tzinfo=dt.UTC)
    if isinstance(value, str):
        try:
            parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.UTC)
    return None


def expired(exemptions: dict[str, object], now: dt.datetime) -> list[str]:
    """The names let through at a time more than the window ago; `false` entries stay."""
    return [name for name, value in exemptions.items() if (when := parse_time(value)) and now - when > WINDOW]


def uv_lock(directory: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["uv", "lock"], cwd=directory, capture_output=True, text=True)


def relock_uv(pyproject: Path, base: str, security: bool, now: dt.datetime) -> bool:
    """Let a fix through and drop expired names in one uv project; whether anything changed."""
    text = pyproject.read_text()
    if not has_window(text):
        return False
    exemptions = read_exemptions(text)
    stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    for name in expired(exemptions, now):
        del exemptions[name]
        print(f"{pyproject}: {name} is past the 7 days, no longer let through")
    if security:
        for name in changed_requirements(at_base(base, pyproject), text):
            if name not in exemptions:
                exemptions[name] = stamp
                print(f"{pyproject}: letting the fix for {name} through")
    if exemptions == read_exemptions(text) and not security:
        return False
    for _ in range(MAX_LOCK_ATTEMPTS):
        pyproject.write_text(write_exemptions(text, exemptions))
        result = uv_lock(pyproject.parent)
        if result.returncode == 0:
            return True
        filtered = FILTERED.search(result.stderr)
        name = normalize(filtered.group(1)) if filtered else None
        if not security or name is None or name in exemptions:
            sys.stderr.write(result.stderr)
            raise RuntimeError(f"uv lock failed in {pyproject.parent}")
        exemptions[name] = stamp
        print(f"{pyproject}: letting {name} through too, released with the fix")
    raise RuntimeError(f"uv lock still filters packages in {pyproject.parent} after {MAX_LOCK_ATTEMPTS} attempts")


def relock_cargo(lockfile: Path, base: str) -> bool:
    """Lock a Cargo workspace whose manifests changed, with the publish age off for this command."""
    workspace = lockfile.parent
    changed = git("diff", "--name-only", base, "--", (workspace / "**" / "Cargo.toml").as_posix(), (workspace / "Cargo.toml").as_posix())
    if not changed.strip():
        return False
    if subprocess.run(["cargo", "metadata", "--locked", "--format-version", "1"], cwd=workspace, capture_output=True).returncode == 0:
        return False
    env = {**os.environ, "CARGO_REGISTRY_GLOBAL_MIN_PUBLISH_AGE": "0", "CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE": "allow"}
    subprocess.run(["cargo", "update", "--workspace"], cwd=workspace, env=env, check=True)
    print(f"{lockfile}: locked the fix with the publish age off for this one update")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", required=True, help="the commit the pull request is compared with")
    parser.add_argument("--security", action="store_true", help="the pull request is a vulnerability fix")
    args = parser.parse_args(argv)
    now = dt.datetime.now(dt.UTC).replace(microsecond=0)
    changed = False
    for pyproject in tracked("pyproject.toml"):
        if (pyproject.parent / "uv.lock").exists():
            changed |= relock_uv(pyproject, args.base, args.security, now)
    if args.security:
        for lockfile in tracked("Cargo.lock"):
            changed |= relock_cargo(lockfile, args.base)
    print("changed" if changed else "nothing to change")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
