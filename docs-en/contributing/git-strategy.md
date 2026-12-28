# Git strategy

Flenoq uses **Trunk-Based Development**. Each repository has one integration branch, `main`. There is no permanent `develop` branch or environment branch.

## Short-lived branches

1. Start from the latest `main`.
2. Create a focused branch such as `fix/123-smtp-timeout`, `feat/124-workspace-filter` or `docs/125-installation`.
3. Keep the change small, sync with `main` and open a pull request early.
4. Merge after review and successful checks. Delete the branch after merging.

Aim to integrate daily where practical. Split larger work into compatible increments; use a feature flag only where the implementation supports one. Do not keep a long-running branch as a substitute for integration.

## Commits and review

Use clear imperative commit messages, for example `fix: handle SMTP timeout` or `docs: explain workspace isolation`. Prefer squash merging a focused PR to keep `main` readable. Do not force-push shared branches or bypass failing checks. Fix a broken trunk promptly or revert the offending change through a reviewed PR.

See [Trunk Based Development](https://trunkbaseddevelopment.com/) for the underlying model.
