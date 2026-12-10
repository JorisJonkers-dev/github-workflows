# Renovate relock

Every repository sets a 7-day release age in its package manager's own config
(`global-min-publish-age` in `.cargo/config.toml`, `exclude-newer` in `pyproject.toml`). Renovate
opens a vulnerability fix at once and passes no release age for it, but it cannot lift the
repository's own: a fix younger than 7 days lands with the manifest pinned to it and the lockfile
untouched, and CI fails. pnpm needs nothing, because Renovate adds the fix to
`minimumReleaseAgeExclude` itself.

`renovate-relock.yml` finishes the update on Renovate's own pull request:

- **Cargo**, on a `[security]` pull request: each workspace whose manifests changed is locked with
  `cargo update --workspace` and the publish age off for that one command. It only adds what the
  new pins need; every other crate keeps its lock.
- **uv**, on a `[security]` pull request: each package whose requirement changed is let through by
  name with a timestamp, `exclude-newer-package = { boto3 = "2026-12-10T09:43:54Z" }`, and so is
  each package uv then reports as filtered (boto3 needs the botocore of the same day). The table
  stays one inline table; a second `exclude-newer-package` line is a TOML error.
- **uv**, on every Renovate pull request: a timestamp older than 7 days is removed and the lock
  refreshed. By then the release is old enough for the window itself.

It pushes the result as the release App, so CI runs on the new commit. `renovate-config` lists that
App under `gitIgnoredAuthors`, so Renovate still treats the branch as its own and merges it once
the required checks pass. The logic is `scripts/renovate_relock.py`.

## Calling it

A repository with a `Cargo.lock` or `uv.lock` adds:

```yaml
# .github/workflows/renovate-relock.yml
name: Renovate Relock

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: read

jobs:
  relock:
    uses: JorisJonkers-dev/github-workflows/.github/workflows/renovate-relock.yml@v1
    secrets:
      PACKAGES_PROXY_TOKEN: ${{ secrets.PACKAGES_PROXY_TOKEN }}
      RELEASE_APP_ID: ${{ secrets.RELEASE_APP_ID }}
      RELEASE_APP_PRIVATE_KEY: ${{ secrets.RELEASE_APP_PRIVATE_KEY }}
```

The secrets are named rather than inherited, which zizmor's `secrets-inherit` audit asks for.
The job runs only on a pull request Renovate opened from a branch of the repository, and does
nothing when the lock is already in order, including on its own push.

## By hand

The same steps, for a fix outside Renovate:

```sh
CARGO_REGISTRY_GLOBAL_MIN_PUBLISH_AGE=0 cargo update -p <crate> --precise <version>
```

Raise the requirement in `Cargo.toml` too, or a later `cargo update` puts the old version back.
For uv, add the name with the current time to `exclude-newer-package` and run
`uv lock --upgrade-package <pkg>`; the next Renovate pull request after 7 days removes it.
