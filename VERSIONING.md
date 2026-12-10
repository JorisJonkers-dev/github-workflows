# Versioning & release

Every JorisJonkers-dev repo is versioned and released the same way. Nothing resolves
or deploys from a moving branch — `main` is an integration branch, not a
deploy target.

## Releasing this repo

1. Land changes via squash-merged PRs with conventional-commit titles
   (`feat:`, `fix:`, `chore:`, `feat!:` / `BREAKING CHANGE:` for majors).
2. `release.yml` (release-please) maintains a release PR. Merging it tags
   `vX.Y.Z`, writes `CHANGELOG.md`, and bumps `.release-please-manifest.json`.
3. The published-release event publishes artifacts at that exact version:
   - Maven libraries/plugins → GitHub Packages under `dev.jorisjonkers.*`
   - npm packages → GitHub Packages under `@jorisjonkers-dev/*`
   - container images → `ghcr.io/jorisjonkers-dev/<repo>/<image>:X.Y.Z`

SemVer: pre-1.0 (`0.y.z`) treats minor as the breaking lever
(`bump-minor-pre-major`). Promote to `1.6.0` once an artifact's API is stable.

## Consuming shared artifacts (exact pins, no ranges)

- **Gradle**: declare versions only in `gradle/libs.versions.toml`; reference
  them via the catalog. Example:
  ```toml
  [versions]
  jorisjonkers-kotlin-commons = "0.3.1"
  [libraries]
  jorisjonkers-command = { module = "dev.jorisjonkers.kotlin-commons:command", version.ref = "jorisjonkers-kotlin-commons" }
  ```
- **npm**: pin exact versions in the manifest (no `^`/`~`).
- **GitHub Actions / reusable workflows**: call `JorisJonkers-dev/github-workflows` at its
  major tag, e.g. `uses: JorisJonkers-dev/github-workflows/.github/workflows/jvm-ci.yml@v1`,
  never at a digest or an exact version. See "The major tag" below.

[Renovate](renovate.json) opens exact-version bump PRs (JorisJonkers-dev artifacts
grouped into one platform bump). Every bump PR must pass `Pipeline Complete`
before merge.

## The major tag of github-workflows

`github-workflows` is the one exception to exact pins. Its consumers are pipelines, not
deployed software, and a change to a shared check should reach every repository the day it
is released, not through sixty bump pull requests.

- Every release moves the major tag (`v1`) to itself (`release.yml`, job `major-tag`). The
  `vX.Y.Z` tags stay immutable, so a run log still names the exact release.
- Consumers call `@v1`. Renovate leaves it alone: `renovate-config` turns digest pinning off
  for this repository, and a major tag only ever updates to the next major.
- A change that would break a caller somewhere (a removed or renamed input, secret, output or
  workflow; a new required input; a check that now fails code it passed) is a breaking
  change: `feat!:` or a `BREAKING CHANGE:` footer. release-please then releases `v2.0.0`
  and starts the `v2` tag, and Renovate proposes `@v1` → `@v2` in each calling repository
  as a major update, which a person merges once the caller is adapted.
- Before marking a change breaking, check whether any repository uses what it breaks. An
  input nobody passes can be removed in a minor release.
- Inside a reusable workflow, the checkout of this repository stays a literal
  `ref: vX.Y.Z # x-release-please-version` (docs/action-pinning.md): the release commit names
  its own exact tag, so `@v1` runs that release's actions and scripts.

## Deploying a specific version (apps, e.g. personal-stack)

Deployment is version-pinned and explicit:

1. A release tag builds version-tagged images.
2. A release PR bumps the explicit image tags in the Flux manifests to that
   version. There is no `:latest` and no Keel auto-roll.
3. Deploying a version = reconciling the commit that pins it. **Rollback = `git
   revert`** of the bump.

This makes "which version is live" a reviewable, revertable fact in git.
