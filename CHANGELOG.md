# Changelog

## Unreleased

### Features

* enforce zero-warning reusable CI gates for Node, Nix, Python, and JVM workflows
* fail Gradle warnings and deprecations while making JVM lint static-only by default

## [1.2.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v1.2.0...v1.2.1) (2026-12-11)


### Bug Fixes

* **attribution:** pass Claude Code product links in quoted release notes ([#277](https://github.com/JorisJonkers-dev/github-workflows/issues/277)) ([314efce](https://github.com/JorisJonkers-dev/github-workflows/commit/314efcea7dc284f92917d593580d2b00bfbe903e))

## [1.2.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v1.1.0...v1.2.0) (2026-12-10)


### Features

* install from the public registries instead of the packages proxy ([#275](https://github.com/JorisJonkers-dev/github-workflows/issues/275)) ([04366df](https://github.com/JorisJonkers-dev/github-workflows/commit/04366df7a31414101e36ba5eacf408d11f8627a8))

## [1.1.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v1.0.0...v1.1.0) (2026-12-10)


### Features

* reusable Rust CI with a main-only cache, gated Windows and macOS jobs, and cargo shear ([#272](https://github.com/JorisJonkers-dev/github-workflows/issues/272)) ([c6ca644](https://github.com/JorisJonkers-dev/github-workflows/commit/c6ca644ef5bcacce33e417812771a46bfb413b0a))


### Bug Fixes

* **add-to-project:** accept the package proxy secret callers pass ([#273](https://github.com/JorisJonkers-dev/github-workflows/issues/273)) ([e7523de](https://github.com/JorisJonkers-dev/github-workflows/commit/e7523deff459443c5e901d509f387cc23b7894e0))

## [1.0.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.52.0...v1.0.0) (2026-12-10)


### ⚠ BREAKING CHANGES

* call github-workflows at its major tag, and relock Renovate vulnerability fixes ([#269](https://github.com/JorisJonkers-dev/github-workflows/issues/269))

### Features

* call github-workflows at its major tag, and relock Renovate vulnerability fixes ([#269](https://github.com/JorisJonkers-dev/github-workflows/issues/269)) ([9fb2549](https://github.com/JorisJonkers-dev/github-workflows/commit/9fb2549ae61c4cb610db55543624ad18b1e8a3b3))


### Miscellaneous Chores

* release 1.0.0 ([#271](https://github.com/JorisJonkers-dev/github-workflows/issues/271)) ([9ee3b8c](https://github.com/JorisJonkers-dev/github-workflows/commit/9ee3b8c6227a68ae8747dfc06b5f6fb8afd2e684))

## [0.52.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.51.2...v0.52.0) (2026-12-08)


### Features

* **pr-title:** allow repository-specific commit types with --extra-types ([#267](https://github.com/JorisJonkers-dev/github-workflows/issues/267)) ([1f1ddb3](https://github.com/JorisJonkers-dev/github-workflows/commit/1f1ddb3ff32f136bb2f63afa12032804ade561ee))

## [0.51.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.51.1...v0.51.2) (2026-12-01)


### Bug Fixes

* **publish-fragment:** retry the cosign download by installing with cosign-installer v4.1.4 ([#264](https://github.com/JorisJonkers-dev/github-workflows/issues/264)) ([a2e5a34](https://github.com/JorisJonkers-dev/github-workflows/commit/a2e5a347dffbe51148333f68b8e38bc3e687ee62))

## [0.51.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.51.0...v0.51.1) (2026-11-28)


### Bug Fixes

* **deploy:** pack Intent Fragments with deploy-kit 1.13.1 so job Processes validate ([#262](https://github.com/JorisJonkers-dev/github-workflows/issues/262)) ([11d09ab](https://github.com/JorisJonkers-dev/github-workflows/commit/11d09ab2327f4fc6fae3aa8b8bafd682d59199e7))

## [0.51.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.50.4...v0.51.0) (2026-11-25)


### Features

* publish fragments with deploy-kit 1.12.1 ([#260](https://github.com/JorisJonkers-dev/github-workflows/issues/260)) ([31cd87b](https://github.com/JorisJonkers-dev/github-workflows/commit/31cd87b0b4129a988251bd5840bd3e889dbd23e5))

## [0.50.4](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.50.3...v0.50.4) (2026-11-15)


### Bug Fixes

* **hygiene:** do not read quoted release notes in a Renovate body as an AI credit ([#258](https://github.com/JorisJonkers-dev/github-workflows/issues/258)) ([ebe430a](https://github.com/JorisJonkers-dev/github-workflows/commit/ebe430a51b770b4b82f648d10c32b4776fb6d874))

## [0.50.3](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.50.2...v0.50.3) (2026-11-13)


### Bug Fixes

* **ci:** pin every action by commit SHA ([#256](https://github.com/JorisJonkers-dev/github-workflows/issues/256)) ([2b42c2c](https://github.com/JorisJonkers-dev/github-workflows/commit/2b42c2ce5459387f646918297f1d3b96820796b4))

## [0.50.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.50.1...v0.50.2) (2026-11-12)


### Bug Fixes

* **rulesets:** preserve existing bypass actors when applying the Main ruleset ([#254](https://github.com/JorisJonkers-dev/github-workflows/issues/254)) ([a3d90df](https://github.com/JorisJonkers-dev/github-workflows/commit/a3d90df4f1d6372a5caf0bab1aa17de8d8906972))

## [0.50.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.50.0...v0.50.1) (2026-11-12)


### Bug Fixes

* **package-proxy:** retry package fetches in setup-node and setup-java-gradle ([#252](https://github.com/JorisJonkers-dev/github-workflows/issues/252)) ([f08c511](https://github.com/JorisJonkers-dev/github-workflows/commit/f08c511de454c01d5b7ef8f5cbf77f62da9f3cb1))

## [0.50.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.49.1...v0.50.0) (2026-11-12)


### Features

* **guard:** lint AGENTS.md for a missing file, dead paths and dead symbols ([#248](https://github.com/JorisJonkers-dev/github-workflows/issues/248)) ([d47fc0a](https://github.com/JorisJonkers-dev/github-workflows/commit/d47fc0aa9302ee009ae9d4d2c87a58c8dca9f6bb))
* **rulesets:** apply the Main ruleset org-wide and require the Agent Attribution Guard ([#249](https://github.com/JorisJonkers-dev/github-workflows/issues/249)) ([17c9a7c](https://github.com/JorisJonkers-dev/github-workflows/commit/17c9a7c3ff07cb56ed131137598ec7818351dfd9))


### Bug Fixes

* **guard:** fail with a clear error when the hygiene guard has no merge base ([#246](https://github.com/JorisJonkers-dev/github-workflows/issues/246)) ([99c6346](https://github.com/JorisJonkers-dev/github-workflows/commit/99c63466630a83b93b6c29d91305f52ade9c1b5e))
* **package-proxy:** retry package fetches through a short edge restart ([#251](https://github.com/JorisJonkers-dev/github-workflows/issues/251)) ([397dd08](https://github.com/JorisJonkers-dev/github-workflows/commit/397dd081daacade9311ac533ed2285a427cde879))

## [0.49.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.49.0...v0.49.1) (2026-11-10)


### Bug Fixes

* **retrigger:** read checks through Actions jobs, with the App's own permissions ([#243](https://github.com/JorisJonkers-dev/github-workflows/issues/243)) ([15038b7](https://github.com/JorisJonkers-dev/github-workflows/commit/15038b7e47a71becd8671a267c6265fc42ed7ac9))

## [0.49.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.48.0...v0.49.0) (2026-11-10)


### Features

* **guard:** flag apk and apt installs outside the package proxy ([#240](https://github.com/JorisJonkers-dev/github-workflows/issues/240)) ([07cbaca](https://github.com/JorisJonkers-dev/github-workflows/commit/07cbaca49c67c8cbcf906e32e368247d608b7c9e))
* **package-proxy:** flag task install and mise install jobs without proxy setup ([#239](https://github.com/JorisJonkers-dev/github-workflows/issues/239)) ([66112fe](https://github.com/JorisJonkers-dev/github-workflows/commit/66112fe969573c6f2127e746899dfec11cdc2f3f))
* reopen pull requests whose required check never reported ([#242](https://github.com/JorisJonkers-dev/github-workflows/issues/242)) ([11c12e4](https://github.com/JorisJonkers-dev/github-workflows/commit/11c12e43f7178905dbfe501429dc28d202bf0eab))

## [0.48.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.47.0...v0.48.0) (2026-11-10)


### Features

* **container:** pull base images through the package proxy ([#236](https://github.com/JorisJonkers-dev/github-workflows/issues/236)) ([532b0ca](https://github.com/JorisJonkers-dev/github-workflows/commit/532b0ca38a8e092a6ffad131e508cc88e1aa61b6))
* **setup-java-gradle:** give the Gradle wrapper the proxy's credentials ([#237](https://github.com/JorisJonkers-dev/github-workflows/issues/237)) ([c6ec371](https://github.com/JorisJonkers-dev/github-workflows/commit/c6ec371a2233146bc78cb18881db0b87dab78ed6))

## [0.47.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.46.0...v0.47.0) (2026-11-10)


### Features

* **guard:** flag Gradle wrappers and HelmRepositories outside the proxy ([#233](https://github.com/JorisJonkers-dev/github-workflows/issues/233)) ([bffa5aa](https://github.com/JorisJonkers-dev/github-workflows/commit/bffa5aaab2e14f569169aefc1eae22f3044ea6e0))


### Bug Fixes

* **guard:** stop fetching the base branch in the hygiene guard jobs ([#235](https://github.com/JorisJonkers-dev/github-workflows/issues/235)) ([7a3e34a](https://github.com/JorisJonkers-dev/github-workflows/commit/7a3e34a7a78047959a35805c873714b3566003f3))

## [0.46.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.45.4...v0.46.0) (2026-11-10)


### Features

* **repository-hygiene:** refuse pull requests that credit an AI agent ([#222](https://github.com/JorisJonkers-dev/github-workflows/issues/222)) ([989235d](https://github.com/JorisJonkers-dev/github-workflows/commit/989235d772e8e858166f85f1b01f01489eb7a02c))

## [0.45.4](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.45.3...v0.45.4) (2026-11-09)


### Bug Fixes

* **container-publish:** mount the packages proxy netrc and npmrc through secret-files ([#230](https://github.com/JorisJonkers-dev/github-workflows/issues/230)) ([fc3b65f](https://github.com/JorisJonkers-dev/github-workflows/commit/fc3b65fed73e0d5489b12869787c60081e327125))

## [0.45.3](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.45.2...v0.45.3) (2026-11-09)


### Bug Fixes

* **repository-hygiene:** run the guard without the package proxy token ([10c75a9](https://github.com/JorisJonkers-dev/github-workflows/commit/10c75a9cd136f4afa0bb30d394858d229a8934fb))
* **repository-hygiene:** run the guard without the package proxy token ([#228](https://github.com/JorisJonkers-dev/github-workflows/issues/228)) ([10c75a9](https://github.com/JorisJonkers-dev/github-workflows/commit/10c75a9cd136f4afa0bb30d394858d229a8934fb))

## [0.45.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.45.1...v0.45.2) (2026-11-09)


### Bug Fixes

* **setup-java-gradle:** rewrite third-party repository URLs in place instead of adding the proxy ([#226](https://github.com/JorisJonkers-dev/github-workflows/issues/226)) ([df18c6c](https://github.com/JorisJonkers-dev/github-workflows/commit/df18c6cc311c6945a87260a30db6a6c59b90718e))

## [0.45.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.45.0...v0.45.1) (2026-11-09)


### Bug Fixes

* **package-proxy:** write a Cargo registry that sends its token ([55952ae](https://github.com/JorisJonkers-dev/github-workflows/commit/55952ae14657072882b04546a798785364f4fb54))
* **setup-java-gradle:** add the proxy to a project only when it decla… ([285066e](https://github.com/JorisJonkers-dev/github-workflows/commit/285066ec9d23fb0230288fa4fcda809319c8dd40))
* **setup-java-gradle:** add the proxy to a project only when it declared its own repositories ([#224](https://github.com/JorisJonkers-dev/github-workflows/issues/224)) ([285066e](https://github.com/JorisJonkers-dev/github-workflows/commit/285066ec9d23fb0230288fa4fcda809319c8dd40))

## [0.45.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.44.0...v0.45.0) (2026-11-09)


### Features

* **package-proxy:** route every install through the proxy, and guard callers ([#220](https://github.com/JorisJonkers-dev/github-workflows/issues/220)) ([80c945a](https://github.com/JorisJonkers-dev/github-workflows/commit/80c945a4d3375e355c8d49bccfb7eb0a13940fc9))

## [0.44.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.43.0...v0.44.0) (2026-11-09)


### Features

* **package-proxy:** opt-in package proxy settings for CI, and a pip upload cooldown ([#218](https://github.com/JorisJonkers-dev/github-workflows/issues/218)) ([03e6713](https://github.com/JorisJonkers-dev/github-workflows/commit/03e6713fb474ca509fd992c777621c3bcb4b41e1)), closes [#216](https://github.com/JorisJonkers-dev/github-workflows/issues/216)

## [0.43.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.42.0...v0.43.0) (2026-11-02)


### Features

* publish fragments with deploy-kit 1.10.0 ([#214](https://github.com/JorisJonkers-dev/github-workflows/issues/214)) ([5ec74bc](https://github.com/JorisJonkers-dev/github-workflows/commit/5ec74bc12c1b55a2e09340bdb0fcb0d8649850a0))

## [0.42.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.41.0...v0.42.0) (2026-11-01)


### Features

* publish fragments with deploy-kit 1.9.0 ([#211](https://github.com/JorisJonkers-dev/github-workflows/issues/211)) ([c601786](https://github.com/JorisJonkers-dev/github-workflows/commit/c601786a183f80c7c9e4db84b1d8c9eae3ea01a7))

## [0.41.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.40.0...v0.41.0) (2026-11-01)


### Features

* publish fragments with deploy-kit 1.8.0 ([#209](https://github.com/JorisJonkers-dev/github-workflows/issues/209)) ([c586f5d](https://github.com/JorisJonkers-dev/github-workflows/commit/c586f5ddb83f518ab470ed085dc53b2d23b45142))

## [0.40.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.39.0...v0.40.0) (2026-11-01)


### Features

* publish fragments with deploy-kit 1.7.1 ([#207](https://github.com/JorisJonkers-dev/github-workflows/issues/207)) ([abd6eea](https://github.com/JorisJonkers-dev/github-workflows/commit/abd6eea99ba4129f7d1a5532aab88db31e3fbb3a))

## [0.39.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.38.0...v0.39.0) (2026-10-31)


### Features

* publish fragments with deploy-kit 1.6.0 ([#205](https://github.com/JorisJonkers-dev/github-workflows/issues/205)) ([391b3a7](https://github.com/JorisJonkers-dev/github-workflows/commit/391b3a7567252486c97d9f212c57a179555a00d8))

## [0.38.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.37.0...v0.38.0) (2026-10-29)


### Features

* publish fragments with deploy-kit 1.3.0 ([#203](https://github.com/JorisJonkers-dev/github-workflows/issues/203)) ([04d4f26](https://github.com/JorisJonkers-dev/github-workflows/commit/04d4f2621b754c8b1e7458ef40dca1870e2b1f3f))

## [0.37.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.36.0...v0.37.0) (2026-10-29)


### Features

* publish fragments with deploy-kit 1.2.0 ([#201](https://github.com/JorisJonkers-dev/github-workflows/issues/201)) ([b9dfb23](https://github.com/JorisJonkers-dev/github-workflows/commit/b9dfb232bb9df5c7572da26982cbb5e93df274ab))

## [0.36.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.35.0...v0.36.0) (2026-10-27)


### Features

* publish fragments with deploy-kit 1.0.0 ([#199](https://github.com/JorisJonkers-dev/github-workflows/issues/199)) ([e05ad55](https://github.com/JorisJonkers-dev/github-workflows/commit/e05ad55e0f8bf925253057e4f31176da95a61b6c)), closes [#197](https://github.com/JorisJonkers-dev/github-workflows/issues/197)

## [0.35.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.34.3...v0.35.0) (2026-10-22)


### Features

* add a reusable PR title and agent attribution check ([#195](https://github.com/JorisJonkers-dev/github-workflows/issues/195)) ([351f1cb](https://github.com/JorisJonkers-dev/github-workflows/commit/351f1cb74c7af015d068eb109aca11d16e86b33d))

## [0.34.3](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.34.2...v0.34.3) (2026-10-21)


### Bug Fixes

* publish fragments with deploy-kit 0.28.0 ([#193](https://github.com/JorisJonkers-dev/github-workflows/issues/193)) ([b6ee68c](https://github.com/JorisJonkers-dev/github-workflows/commit/b6ee68c1c45d40e51244dc5b8f8eaa7d9d1b4379))

## [0.34.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.34.1...v0.34.2) (2026-10-21)


### Bug Fixes

* image publishes write the Docker cache only on a default-branch push ([#191](https://github.com/JorisJonkers-dev/github-workflows/issues/191)) ([d8a226f](https://github.com/JorisJonkers-dev/github-workflows/commit/d8a226f03a04a4a0222809f0be519990729ebcb5))

## [0.34.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.34.0...v0.34.1) (2026-10-21)


### Bug Fixes

* only a push to the default branch saves the Gradle, Node, Docker and mise caches ([#189](https://github.com/JorisJonkers-dev/github-workflows/issues/189)) ([6861b39](https://github.com/JorisJonkers-dev/github-workflows/commit/6861b397e601f0a0ae27978e26d43b3676e2e299))

## [0.34.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.33.0...v0.34.0) (2026-10-21)


### Features

* publish fragments with deploy-kit 0.26.1 ([#187](https://github.com/JorisJonkers-dev/github-workflows/issues/187)) ([8220ea2](https://github.com/JorisJonkers-dev/github-workflows/commit/8220ea2b17997d0e7d2788734e7b9ded9968c282))

## [0.33.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.32.1...v0.33.0) (2026-10-20)


### Features

* images carry their software's version, and one shared step writes the images lock ([#184](https://github.com/JorisJonkers-dev/github-workflows/issues/184)) ([f5cb7d9](https://github.com/JorisJonkers-dev/github-workflows/commit/f5cb7d94f1963c56a9deba2bc1942895d561d21a)), closes [#183](https://github.com/JorisJonkers-dev/github-workflows/issues/183)
* publish fragments with deploy-kit 0.25.0 ([#185](https://github.com/JorisJonkers-dev/github-workflows/issues/185)) ([68082c8](https://github.com/JorisJonkers-dev/github-workflows/commit/68082c8e3f4a8e541251b115347bb8861c1f1f35))

## [0.32.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.32.0...v0.32.1) (2026-10-19)


### Bug Fixes

* the mutation report runs Stryker for real and stays short ([#180](https://github.com/JorisJonkers-dev/github-workflows/issues/180)) ([7fef8b6](https://github.com/JorisJonkers-dev/github-workflows/commit/7fef8b6c8f78f5db2f32e857e8442ece14b200ff)), closes [#167](https://github.com/JorisJonkers-dev/github-workflows/issues/167)

## [0.32.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.31.0...v0.32.0) (2026-10-19)


### Features

* publish fragments with deploy-kit 0.23.0 ([#178](https://github.com/JorisJonkers-dev/github-workflows/issues/178)) ([e2ce940](https://github.com/JorisJonkers-dev/github-workflows/commit/e2ce94034dff029f5ab0a28a4b732dc0618cc37e))

## [0.31.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.30.0...v0.31.0) (2026-10-19)


### Features

* publish fragments with deploy-kit 0.21.0 ([#176](https://github.com/JorisJonkers-dev/github-workflows/issues/176)) ([33c6c89](https://github.com/JorisJonkers-dev/github-workflows/commit/33c6c89982274bcd834e418a6bfc21eef786ecb4))

## [0.30.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.29.0...v0.30.0) (2026-10-19)


### Features

* publish fragments with deploy-kit 0.20.0 ([#174](https://github.com/JorisJonkers-dev/github-workflows/issues/174)) ([f855c4b](https://github.com/JorisJonkers-dev/github-workflows/commit/f855c4bdbdd6e00a6f2079c4c194f9be29a9b998))

## [0.29.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.28.0...v0.29.0) (2026-10-18)


### Features

* publish fragments with deploy-kit 0.19.2 ([#172](https://github.com/JorisJonkers-dev/github-workflows/issues/172)) ([8a0fd08](https://github.com/JorisJonkers-dev/github-workflows/commit/8a0fd08557e7f323107fd4da1617fd77be27a919))

## [0.28.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.27.3...v0.28.0) (2026-10-17)


### Features

* publish fragments with deploy-kit 0.19.0 ([#170](https://github.com/JorisJonkers-dev/github-workflows/issues/170)) ([9211c9b](https://github.com/JorisJonkers-dev/github-workflows/commit/9211c9bc7d12d269583bde302ed00be9063fa89f))

## [0.27.3](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.27.2...v0.27.3) (2026-10-16)


### Bug Fixes

* a Stryker run that tested no mutant is not reported as survivors ([#168](https://github.com/JorisJonkers-dev/github-workflows/issues/168)) ([19c3daa](https://github.com/JorisJonkers-dev/github-workflows/commit/19c3daaf1d7d21052d35e7f32d97012d7d9afda2))

## [0.27.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.27.1...v0.27.2) (2026-10-16)


### Bug Fixes

* mutants in package main are tested, not reported as survived ([#165](https://github.com/JorisJonkers-dev/github-workflows/issues/165)) ([a4ea90b](https://github.com/JorisJonkers-dev/github-workflows/commit/a4ea90bcb0f9b1f5a3a55cb8b0536480d4098572))

## [0.27.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.27.0...v0.27.1) (2026-10-16)


### Bug Fixes

* the mutation report runs gremlins and Stryker the way each actually works ([#163](https://github.com/JorisJonkers-dev/github-workflows/issues/163)) ([e47e025](https://github.com/JorisJonkers-dev/github-workflows/commit/e47e025bd5b95b9563b574bca8b71ef22b102559))

## [0.27.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.26.0...v0.27.0) (2026-10-16)


### Features

* publish fragments with deploy-kit 0.18.0 ([#161](https://github.com/JorisJonkers-dev/github-workflows/issues/161)) ([98cca73](https://github.com/JorisJonkers-dev/github-workflows/commit/98cca73a2eac8f1474353732c3c9e36b21292008))

## [0.26.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.25.0...v0.26.0) (2026-10-16)


### Features

* a quarantine check that fails the build once a quarantine runs out ([#159](https://github.com/JorisJonkers-dev/github-workflows/issues/159)) ([429a72d](https://github.com/JorisJonkers-dev/github-workflows/commit/429a72dcd8301feb6e8f382c537de4fb67b50f07))

## [0.25.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.24.0...v0.25.0) (2026-10-16)


### Features

* a mutation report on the lines a pull request changes ([#157](https://github.com/JorisJonkers-dev/github-workflows/issues/157)) ([686eacd](https://github.com/JorisJonkers-dev/github-workflows/commit/686eacda43c2e626109aa1fce86c744f6bcffa6b))

## [0.24.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.23.0...v0.24.0) (2026-10-16)


### Features

* publish fragments with deploy-kit 0.17.0 ([#153](https://github.com/JorisJonkers-dev/github-workflows/issues/153)) ([1c2f2f1](https://github.com/JorisJonkers-dev/github-workflows/commit/1c2f2f182cabbeb3511354bc1dc9017453a25df5))

## [0.23.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.22.0...v0.23.0) (2026-10-15)


### ⚠ BREAKING CHANGES

* run deploy-kit in Publish Fragment at the version this repository pins ([#150](https://github.com/JorisJonkers-dev/github-workflows/issues/150))

### Features

* run deploy-kit in Publish Fragment at the version this repository pins ([#150](https://github.com/JorisJonkers-dev/github-workflows/issues/150)) ([12c4b58](https://github.com/JorisJonkers-dev/github-workflows/commit/12c4b580c25900847317681c432ad7628b4ec58f))

## [0.22.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.21.0...v0.22.0) (2026-10-15)


### Features

* decide which path buckets a pull request reaches, as a shared action and workflow ([#147](https://github.com/JorisJonkers-dev/github-workflows/issues/147)) ([e4724be](https://github.com/JorisJonkers-dev/github-workflows/commit/e4724be8805c3aedb5cb8f546f800ded5a8c070a))

## [0.21.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.20.0...v0.21.0) (2026-10-14)


### Features

* **publish-fragment:** title the estate's delivery run with the release that started it ([#144](https://github.com/JorisJonkers-dev/github-workflows/issues/144)) ([65e7556](https://github.com/JorisJonkers-dev/github-workflows/commit/65e7556d14c18f8ae8963c6e3a96b355cb311dc2))

## [0.20.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.19.0...v0.20.0) (2026-10-07)


### Features

* validate a fragment beside the published fragments it references ([#139](https://github.com/JorisJonkers-dev/github-workflows/issues/139)) ([a131d44](https://github.com/JorisJonkers-dev/github-workflows/commit/a131d4486ff52166e91e513a9d50da2b359b909f))


### Bug Fixes

* accept a fragment only when a repository of this owner signed it ([#142](https://github.com/JorisJonkers-dev/github-workflows/issues/142)) ([174a54a](https://github.com/JorisJonkers-dev/github-workflows/commit/174a54a756ff1b80f6eaa3bd87df4cbe443de266))
* publish the Platform document's fragment under its dotted project ([#143](https://github.com/JorisJonkers-dev/github-workflows/issues/143)) ([a819810](https://github.com/JorisJonkers-dev/github-workflows/commit/a819810989fc21314eca9e16fb1275e32386c5ee))
* verify a fragment's signature before validating beside it ([#141](https://github.com/JorisJonkers-dev/github-workflows/issues/141)) ([d303857](https://github.com/JorisJonkers-dev/github-workflows/commit/d30385775572969b56ee25694343df90524840e3))

## [0.19.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.18.0...v0.19.0) (2026-10-04)


### Features

* pack the project's share of the images lock in publish-fragment ([#138](https://github.com/JorisJonkers-dev/github-workflows/issues/138)) ([a4689fa](https://github.com/JorisJonkers-dev/github-workflows/commit/a4689fa72fd543583cb9518a9122cd90c5bb18c3))
* publish-fragment workflow and the render-diff step for deploy-kit projects ([#136](https://github.com/JorisJonkers-dev/github-workflows/issues/136)) ([0bb656a](https://github.com/JorisJonkers-dev/github-workflows/commit/0bb656a0904b89edb7ddac0a366aa407e01608b5))

## [0.18.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.17.0...v0.18.0) (2026-08-30)


### Features

* **budget:** price runs from the Actions API when billing is unreachable ([#132](https://github.com/JorisJonkers-dev/github-workflows/issues/132)) ([4d0f476](https://github.com/JorisJonkers-dev/github-workflows/commit/4d0f4764d8b5ad71f2bc1d6583ea4d5fb9ced4e2)), closes [#126](https://github.com/JorisJonkers-dev/github-workflows/issues/126)
* **budget:** warn before the org runs out of Actions minutes ([#128](https://github.com/JorisJonkers-dev/github-workflows/issues/128)) ([3256457](https://github.com/JorisJonkers-dev/github-workflows/commit/325645792914d9cb1b70f5105fe5c9faaa431114)), closes [#126](https://github.com/JorisJonkers-dev/github-workflows/issues/126)


### Bug Fixes

* **budget:** make the billing permission opt-in so it degrades instead of dying ([#131](https://github.com/JorisJonkers-dev/github-workflows/issues/131)) ([12dd0fb](https://github.com/JorisJonkers-dev/github-workflows/commit/12dd0fb1c90a5e849c059db422bf4c2a472facf6)), closes [#126](https://github.com/JorisJonkers-dev/github-workflows/issues/126)
* **budget:** refuse to report a percentage the watchdog cannot substantiate ([#133](https://github.com/JorisJonkers-dev/github-workflows/issues/133)) ([010c41c](https://github.com/JorisJonkers-dev/github-workflows/commit/010c41ce5319572a810de7ed5cd070103298cddc)), closes [#126](https://github.com/JorisJonkers-dev/github-workflows/issues/126)
* **budget:** request the billing permission and say so when it is missing ([#130](https://github.com/JorisJonkers-dev/github-workflows/issues/130)) ([a7f77c0](https://github.com/JorisJonkers-dev/github-workflows/commit/a7f77c0576dcd6866bb05bb3aa007fae2481e73a)), closes [#126](https://github.com/JorisJonkers-dev/github-workflows/issues/126)

## [0.17.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.16.1...v0.17.0) (2026-08-29)


### Features

* **add-to-project:** add a manual recovery hatch ([#111](https://github.com/JorisJonkers-dev/github-workflows/issues/111)) ([744261c](https://github.com/JorisJonkers-dev/github-workflows/commit/744261c3b34b2d089a0a65fff080b398add3af76))
* **add-to-project:** add an org-wide backfill scope ([#124](https://github.com/JorisJonkers-dev/github-workflows/issues/124)) ([592d6df](https://github.com/JorisJonkers-dev/github-workflows/commit/592d6df404471d7fdb2587b071edac4271793937)), closes [#122](https://github.com/JorisJonkers-dev/github-workflows/issues/122)
* **hygiene:** add an advisory org-wide repository hygiene sweep ([#125](https://github.com/JorisJonkers-dev/github-workflows/issues/125)) ([345d473](https://github.com/JorisJonkers-dev/github-workflows/commit/345d473dad8dcd606c44022b3d56c108d358da6d)), closes [#123](https://github.com/JorisJonkers-dev/github-workflows/issues/123)


### Bug Fixes

* **leak-scan:** exclude the action's own checkout from the deny-list scan ([#109](https://github.com/JorisJonkers-dev/github-workflows/issues/109)) ([5dfb39d](https://github.com/JorisJonkers-dev/github-workflows/commit/5dfb39d326130059e86b2808e948e62e37b8ff7b))
* **leak-scan:** repair four rules that could never fire ([#127](https://github.com/JorisJonkers-dev/github-workflows/issues/127)) ([300e8af](https://github.com/JorisJonkers-dev/github-workflows/commit/300e8af5256ff419adea3a4b309c91e848a631c3))
* **renovate:** drop the deprecated match keys that break config validation ([#112](https://github.com/JorisJonkers-dev/github-workflows/issues/112)) ([d9027a8](https://github.com/JorisJonkers-dev/github-workflows/commit/d9027a8b8dbf4a387617772616e4c4185355982c))

## [0.16.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.16.0...v0.16.1) (2026-08-20)


### Bug Fixes

* **deploy-check:** write an explicit boolean for provenance in the contract ([#104](https://github.com/JorisJonkers-dev/github-workflows/issues/104)) ([10b9b90](https://github.com/JorisJonkers-dev/github-workflows/commit/10b9b90fa3eb5c9d8c24c90e0398c32a735e864b))

## [0.16.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.15.2...v0.16.0) (2026-08-20)


### Features

* **deploy-check:** let a workload with no HTTP surface opt out of health ([#100](https://github.com/JorisJonkers-dev/github-workflows/issues/100)) ([2733754](https://github.com/JorisJonkers-dev/github-workflows/commit/27337543fade6288ba65bd4b029bd454f7b5c7d8))

## [0.15.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.15.1...v0.15.2) (2026-08-20)


### Bug Fixes

* **reusable:** pin the self-checkout to a literal instead of an empty context ([#98](https://github.com/JorisJonkers-dev/github-workflows/issues/98)) ([7d19693](https://github.com/JorisJonkers-dev/github-workflows/commit/7d19693695eeb622e1420694de219c47c24a1f8f))

## [0.15.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.15.0...v0.15.1) (2026-08-20)


### Bug Fixes

* **deploy-check:** resolve the context to a file instead of a package root ([#95](https://github.com/JorisJonkers-dev/github-workflows/issues/95)) ([c15011b](https://github.com/JorisJonkers-dev/github-workflows/commit/c15011bd03a1cdb60d34950616854df58f895882))

## [0.15.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.14.2...v0.15.0) (2026-08-20)


### Features

* **deploy-check:** replace the duplicated render script with one tested package ([#94](https://github.com/JorisJonkers-dev/github-workflows/issues/94)) ([7fbbe54](https://github.com/JorisJonkers-dev/github-workflows/commit/7fbbe540336546225832d6b7e7c82f21604d6d6e))


### Bug Fixes

* **deploy-artifact:** report an unsupported raw-manifests guard honestly ([#92](https://github.com/JorisJonkers-dev/github-workflows/issues/92)) ([e59679c](https://github.com/JorisJonkers-dev/github-workflows/commit/e59679c6027420f4d2f7a18ed576c000e034a0fb))

## [0.14.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.14.1...v0.14.2) (2026-08-20)


### Bug Fixes

* **deploy-preview:** render each fragment to a file so previews stop failing ([#90](https://github.com/JorisJonkers-dev/github-workflows/issues/90)) ([1a8c957](https://github.com/JorisJonkers-dev/github-workflows/commit/1a8c95726423d99be09776652ee949c5d98f645c))

## [0.14.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.14.0...v0.14.1) (2026-08-19)


### Bug Fixes

* **ci:** bound every reusable workflow job with a timeout ([#88](https://github.com/JorisJonkers-dev/github-workflows/issues/88)) ([119f6fd](https://github.com/JorisJonkers-dev/github-workflows/commit/119f6fdb29a9de4e48f9cad665d01b63108d805a))

## [0.14.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.13.0...v0.14.0) (2026-08-19)


### Features

* **deploy-artifact:** emit an applyable bundle so Flux can consume the artifact ([#86](https://github.com/JorisJonkers-dev/github-workflows/issues/86)) ([aa05b95](https://github.com/JorisJonkers-dev/github-workflows/commit/aa05b95a6314c3b33b2bf87a2c3b1bbf0e26b38c))

## [0.13.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.9...v0.13.0) (2026-08-18)


### Features

* **tofu-ci:** add a reusable OpenTofu workflow ([#83](https://github.com/JorisJonkers-dev/github-workflows/issues/83)) ([30e21ce](https://github.com/JorisJonkers-dev/github-workflows/commit/30e21ceb60f484e9f372466ce290de14a24e6a48))


### Bug Fixes

* **leak-scan:** scan the diff in pr-diff mode, not whole files ([#82](https://github.com/JorisJonkers-dev/github-workflows/issues/82)) ([7dd71fb](https://github.com/JorisJonkers-dev/github-workflows/commit/7dd71fbe1573f82cb20a3416b0e9ffa762c9657f))

## [0.12.9](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.8...v0.12.9) (2026-08-18)


### Bug Fixes

* **leak-scan:** stop the ipv6 pattern matching Actions annotations ([#80](https://github.com/JorisJonkers-dev/github-workflows/issues/80)) ([5d42ac7](https://github.com/JorisJonkers-dev/github-workflows/commit/5d42ac7c9ccfc6cd80b70f5614678d3abeb98936))

## [0.12.8](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.7...v0.12.8) (2026-08-18)


### Bug Fixes

* **leak-scan:** stop the ipv6 pattern matching timestamps ([#78](https://github.com/JorisJonkers-dev/github-workflows/issues/78)) ([d759a6c](https://github.com/JorisJonkers-dev/github-workflows/commit/d759a6cd907bf95a72fd40c672cd43b2e675ebb9))

## [0.12.7](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.6...v0.12.7) (2026-07-12)


### Bug Fixes

* **leak-scan:** replace --files-at-commit with gitleaks git --log-opts for pr-diff mode ([#75](https://github.com/JorisJonkers-dev/github-workflows/issues/75)) ([4be901c](https://github.com/JorisJonkers-dev/github-workflows/commit/4be901c3d65af28583ed8f429b334326e0292ab0))

## [0.12.6](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.5...v0.12.6) (2026-07-12)


### Bug Fixes

* **deploy-artifact:** anchor kind=Secret grep to prevent SecretStore over-match ([#73](https://github.com/JorisJonkers-dev/github-workflows/issues/73)) ([8e57f62](https://github.com/JorisJonkers-dev/github-workflows/commit/8e57f6243ae6373a0031f6cdad0d4b9cdc57f22c))

## [0.12.5](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.4...v0.12.5) (2026-07-10)


### Bug Fixes

* **leak-scan:** replace --all with --log-opts=--all for gitleaks v8.x ([#67](https://github.com/JorisJonkers-dev/github-workflows/issues/67)) ([d993ef7](https://github.com/JorisJonkers-dev/github-workflows/commit/d993ef74677700593e4e11e770542c3257403e4f))

## [0.12.4](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.3...v0.12.4) (2026-07-10)


### Bug Fixes

* **leak-scan:** install gitleaks+trufflehog with SHA pins; fail-closed all-refs mode ([#63](https://github.com/JorisJonkers-dev/github-workflows/issues/63)) ([1ddf81e](https://github.com/JorisJonkers-dev/github-workflows/commit/1ddf81e6128055f44585c449aee1b445faf40f67))

## [0.12.3](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.2...v0.12.3) (2026-07-10)


### Bug Fixes

* **deploy-preview:** fail loud on render failures and anchor the raw-secret match ([#62](https://github.com/JorisJonkers-dev/github-workflows/issues/62)) ([36710bd](https://github.com/JorisJonkers-dev/github-workflows/commit/36710bd96fd04d182b9181df40b21dafab11014f))

## [0.12.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.1...v0.12.2) (2026-07-10)


### Bug Fixes

* **deploy-preview:** scorecard gate misjudges not_applicable, no_raw_secrets, and npm_signatures_verified ([#60](https://github.com/JorisJonkers-dev/github-workflows/issues/60)) ([77c8d5c](https://github.com/JorisJonkers-dev/github-workflows/commit/77c8d5cc86d6dbffc67c6345a81b7b37c724b0eb))

## [0.12.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.12.0...v0.12.1) (2026-07-10)


### Bug Fixes

* **deploy-artifact:** handle npm audit no-deps skip for GHPR scoped packages ([5039ff0](https://github.com/JorisJonkers-dev/github-workflows/commit/5039ff071bd7472c6544771949b634f3aec570aa))

## [0.12.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.11...v0.12.0) (2026-07-09)


### Features

* **leak-scan:** add exclude-paths input for pr-diff mode ([c8c23b5](https://github.com/JorisJonkers-dev/github-workflows/commit/c8c23b5e0e5a8ef62927d5febee04bf4be9013ef))

## [0.11.11](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.10...v0.11.11) (2026-07-09)


### Bug Fixes

* remove tag from attest subject-name ([#53](https://github.com/JorisJonkers-dev/github-workflows/issues/53)) ([597a48f](https://github.com/JorisJonkers-dev/github-workflows/commit/597a48fc51401264687bc9b32b16b11bda428d62))

## [0.11.10](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.9...v0.11.10) (2026-07-09)


### Bug Fixes

* add subject-name to attest-build-provenance step ([#51](https://github.com/JorisJonkers-dev/github-workflows/issues/51)) ([07eff62](https://github.com/JorisJonkers-dev/github-workflows/commit/07eff62df010b9a16afd7ea5310df1091da655cb))

## [0.11.9](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.8...v0.11.9) (2026-07-09)


### Bug Fixes

* use deploy- tag prefix and fix oras resolve for artifact digest ([#49](https://github.com/JorisJonkers-dev/github-workflows/issues/49)) ([ca4ace3](https://github.com/JorisJonkers-dev/github-workflows/commit/ca4ace3e455f019b32b4edcd9dc0ddcc759d94c5))

## [0.11.8](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.7...v0.11.8) (2026-07-09)


### Bug Fixes

* add GHCR auth and fix idempotency check in deploy-artifact publish ([#47](https://github.com/JorisJonkers-dev/github-workflows/issues/47)) ([1dcc8d0](https://github.com/JorisJonkers-dev/github-workflows/commit/1dcc8d03be3027ac095d9298c39f3e34e3b3d226))

## [0.11.7](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.6...v0.11.7) (2026-07-09)


### Bug Fixes

* remove kubeconform and kustomize validation for fragment output ([#45](https://github.com/JorisJonkers-dev/github-workflows/issues/45)) ([99dfaf6](https://github.com/JorisJonkers-dev/github-workflows/commit/99dfaf601ee57ea10fb03331ca036731fefeeea4))

## [0.11.6](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.5...v0.11.6) (2026-07-09)


### Bug Fixes

* pass per-fragment file path to --output in render loop ([#43](https://github.com/JorisJonkers-dev/github-workflows/issues/43)) ([a212a6e](https://github.com/JorisJonkers-dev/github-workflows/commit/a212a6eda85b00b1e9fef006520805ae0ab395b1))

## [0.11.5](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.4...v0.11.5) (2026-07-09)


### Bug Fixes

* skip deploy-config-schema validate for ClusterContext file ([#41](https://github.com/JorisJonkers-dev/github-workflows/issues/41)) ([97d6e32](https://github.com/JorisJonkers-dev/github-workflows/commit/97d6e32dd12f3318dac3727ad5fd67ed43d0f6d8))

## [0.11.4](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.3...v0.11.4) (2026-07-09)


### Bug Fixes

* skip npm audit signatures for packages from private registry (GHPR not supported) ([#39](https://github.com/JorisJonkers-dev/github-workflows/issues/39)) ([1ead5ca](https://github.com/JorisJonkers-dev/github-workflows/commit/1ead5ca059c4b4cd51a63aadb55a196508b1b024))

## [0.11.3](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.2...v0.11.3) (2026-07-09)


### Bug Fixes

* read schema version from package.json instead of non-existent --version flag ([#37](https://github.com/JorisJonkers-dev/github-workflows/issues/37)) ([0cc8c8a](https://github.com/JorisJonkers-dev/github-workflows/commit/0cc8c8a09fc457d0a6cc72c2f5861e2edaa9abe8))

## [0.11.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.1...v0.11.2) (2026-07-09)


### Bug Fixes

* correct invalid action SHA pins ([#35](https://github.com/JorisJonkers-dev/github-workflows/issues/35)) ([351fd23](https://github.com/JorisJonkers-dev/github-workflows/commit/351fd23e045364b3daad8300024f92f74f740033))

## [0.11.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.11.0...v0.11.1) (2026-07-08)


### Bug Fixes

* align deploy actions with the real deploy-config-schema 0.16.0 CLI ([#33](https://github.com/JorisJonkers-dev/github-workflows/issues/33)) ([c77dd90](https://github.com/JorisJonkers-dev/github-workflows/commit/c77dd90dd5a810be9291a0a31a07480410da24f2))

## [0.11.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.10.2...v0.11.0) (2026-07-08)


### Features

* deploy-artifact, leak-scan and deploy-validate reusable workflows ([#31](https://github.com/JorisJonkers-dev/github-workflows/issues/31)) ([2cbc78f](https://github.com/JorisJonkers-dev/github-workflows/commit/2cbc78fdd3bd6e522f54af65be9c391f65916a70))

## [0.10.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.10.1...v0.10.2) (2026-07-01)


### Bug Fixes

* **node-ci:** exclude vendored tree via config, not deletion ([#26](https://github.com/JorisJonkers-dev/github-workflows/issues/26)) ([bde2ec0](https://github.com/JorisJonkers-dev/github-workflows/commit/bde2ec0d720ec2f484c8c479bbfa31f5c9c4e075))

## [0.10.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.10.0...v0.10.1) (2026-07-01)


### Bug Fixes

* **node-ci:** remove vendored actions tree before quality checks ([#24](https://github.com/JorisJonkers-dev/github-workflows/issues/24)) ([15e0845](https://github.com/JorisJonkers-dev/github-workflows/commit/15e0845b8f6dc72948884b47b8efca406cf38e3f))

## [0.10.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.9.0...v0.10.0) (2026-07-01)


### Features

* enforce zero-warning reusable CI ([#22](https://github.com/JorisJonkers-dev/github-workflows/issues/22)) ([c8ac6ff](https://github.com/JorisJonkers-dev/github-workflows/commit/c8ac6ffc8d9645639c3c2eec79d532c9f27c1073))

## [0.9.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.8.1...v0.9.0) (2026-06-29)


### Features

* add deploy automation reusables ([#17](https://github.com/JorisJonkers-dev/github-workflows/issues/17)) ([e6b6073](https://github.com/JorisJonkers-dev/github-workflows/commit/e6b607326865b03a8db1518b485338d2f2f64943))
* **ci:** migrate reusable workflows to JorisJonkers-dev coordinates ([#3](https://github.com/JorisJonkers-dev/github-workflows/issues/3)) ([7d1b8f3](https://github.com/JorisJonkers-dev/github-workflows/commit/7d1b8f33c02bc8deed9b5f68cd5018365c61ac5d))
* **clients:** add shared publish-api-clients reusable workflow + api-client-publish action ([#9](https://github.com/JorisJonkers-dev/github-workflows/issues/9)) ([96a2b65](https://github.com/JorisJonkers-dev/github-workflows/commit/96a2b650adae8a0f3fcef39262a63bd1fd3e7ab1))


### Bug Fixes

* **clients:** declare sourcesJar/javadocJar dependency on generate ([#13](https://github.com/JorisJonkers-dev/github-workflows/issues/13)) ([f67200c](https://github.com/JorisJonkers-dev/github-workflows/commit/f67200c6f04eed1040097fc59f761dc13d15ee24))
* **clients:** link npm package to its repo for public visibility ([#15](https://github.com/JorisJonkers-dev/github-workflows/issues/15)) ([8bccf4d](https://github.com/JorisJonkers-dev/github-workflows/commit/8bccf4d5d7a34d3e972c3d5930ccb0e59b15553a))
* **clients:** use plain setup-node (no install in empty dir) ([#11](https://github.com/JorisJonkers-dev/github-workflows/issues/11)) ([bd9c029](https://github.com/JorisJonkers-dev/github-workflows/commit/bd9c0294ca7841fc74f3d043263522a44f8dbf91))
* make reusable publishes idempotent ([#19](https://github.com/JorisJonkers-dev/github-workflows/issues/19)) ([2189fbe](https://github.com/JorisJonkers-dev/github-workflows/commit/2189fbe8b8c17fde54b1e501de888246484b7fd2))
* **reusable:** check out github-workflows at github.job_workflow_sha ([#7](https://github.com/JorisJonkers-dev/github-workflows/issues/7)) ([78a598a](https://github.com/JorisJonkers-dev/github-workflows/commit/78a598a5a69acb28269bf84554789bcb3c108113))

## [0.8.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.8.0...v0.8.1) (2026-06-29)


### Bug Fixes

* make reusable publishes idempotent ([5f173b4](https://github.com/JorisJonkers-dev/github-workflows/commit/5f173b4189f38d9e683a4c51af2f0fc3a1e45f9d))

## [0.8.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.7.3...v0.8.0) (2026-06-29)


### Features

* add deploy automation reusables ([#17](https://github.com/JorisJonkers-dev/github-workflows/issues/17)) ([e6b6073](https://github.com/JorisJonkers-dev/github-workflows/commit/e6b607326865b03a8db1518b485338d2f2f64943))

## [0.7.3](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.7.2...v0.7.3) (2026-06-28)


### Bug Fixes

* **clients:** link npm package to its repo for public visibility ([#15](https://github.com/JorisJonkers-dev/github-workflows/issues/15)) ([8bccf4d](https://github.com/JorisJonkers-dev/github-workflows/commit/8bccf4d5d7a34d3e972c3d5930ccb0e59b15553a))

## [0.7.2](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.7.1...v0.7.2) (2026-06-28)


### Bug Fixes

* **clients:** declare sourcesJar/javadocJar dependency on generate ([#13](https://github.com/JorisJonkers-dev/github-workflows/issues/13)) ([f67200c](https://github.com/JorisJonkers-dev/github-workflows/commit/f67200c6f04eed1040097fc59f761dc13d15ee24))

## [0.7.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.7.0...v0.7.1) (2026-06-28)


### Bug Fixes

* **clients:** use plain setup-node (no install in empty dir) ([#11](https://github.com/JorisJonkers-dev/github-workflows/issues/11)) ([bd9c029](https://github.com/JorisJonkers-dev/github-workflows/commit/bd9c0294ca7841fc74f3d043263522a44f8dbf91))

## [0.7.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.6.1...v0.7.0) (2026-06-28)


### Features

* **clients:** add shared publish-api-clients reusable workflow + api-client-publish action ([#9](https://github.com/JorisJonkers-dev/github-workflows/issues/9)) ([96a2b65](https://github.com/JorisJonkers-dev/github-workflows/commit/96a2b650adae8a0f3fcef39262a63bd1fd3e7ab1))

## [0.6.1](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.6.0...v0.6.1) (2026-06-28)


### Bug Fixes

* **reusable:** check out github-workflows at github.job_workflow_sha ([#7](https://github.com/JorisJonkers-dev/github-workflows/issues/7)) ([78a598a](https://github.com/JorisJonkers-dev/github-workflows/commit/78a598a5a69acb28269bf84554789bcb3c108113))

## [0.6.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.5.0...v0.6.0) (2026-06-28)


### Features

* **ci:** migrate reusable workflows to JorisJonkers-dev coordinates ([#3](https://github.com/JorisJonkers-dev/github-workflows/issues/3)) ([7d1b8f3](https://github.com/JorisJonkers-dev/github-workflows/commit/7d1b8f33c02bc8deed9b5f68cd5018365c61ac5d))

## [0.5.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.4.0...v0.5.0) (2026-06-10)


### Features

* GitHub Packages npm auth + reusable deploy-config render-drift ([#13](https://github.com/JorisJonkers-dev/github-workflows/issues/13)) ([48578c4](https://github.com/JorisJonkers-dev/github-workflows/commit/48578c429faa5cc8298126cc97ecd65ddc3d63ba))

## [0.4.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.3.0...v0.4.0) (2026-06-10)


### Features

* reusable flux-render-validate workflow + composite action (spec 009) ([#11](https://github.com/JorisJonkers-dev/github-workflows/issues/11)) ([cae8c61](https://github.com/JorisJonkers-dev/github-workflows/commit/cae8c61ee10701ded2509aa38f4a664f3a58049a))
* reusable platform-config-validate workflow + action ([#10](https://github.com/JorisJonkers-dev/github-workflows/issues/10)) ([512033e](https://github.com/JorisJonkers-dev/github-workflows/commit/512033e7b4e2fc288243a42120ef2e112d7b98c1))

## [0.3.0](https://github.com/JorisJonkers-dev/github-workflows/compare/v0.2.0...v0.3.0) (2026-06-09)


### Features

* per-service CRaC sidecar topology + compose system-test action skeleton (round 3) ([#6](https://github.com/JorisJonkers-dev/github-workflows/issues/6)) ([76c09b0](https://github.com/JorisJonkers-dev/github-workflows/commit/76c09b0069c7a40d028d7e47a2cc5e041ffcdc9a))
* round 2 reusable workflows + migration guard ([#5](https://github.com/JorisJonkers-dev/github-workflows/issues/5)) ([7650398](https://github.com/JorisJonkers-dev/github-workflows/commit/7650398d37e9715be5643f2a606595fb9dc1584a))
* working compose system-test composite action (round 4) ([#7](https://github.com/JorisJonkers-dev/github-workflows/issues/7)) ([c7e593f](https://github.com/JorisJonkers-dev/github-workflows/commit/c7e593f9b5365cface340ae1eb1429f68e492c26))
