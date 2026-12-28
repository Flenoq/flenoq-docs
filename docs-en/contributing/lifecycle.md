# Contribution lifecycle

## 1. Define the change

Search existing issues and discussions. Describe the problem, expected behavior and acceptance criteria. Discuss architectural or security changes before implementation.

## 2. Implement and validate

Follow the repository's `AGENTS.md` and contribution instructions. Add tests for changed behavior, authorization boundaries and failure cases where relevant. Update OpenAPI and documentation when the public contract changes. Never commit credentials.

## 3. Review

Open a PR against `main` with the motivation, scope, test results and linked issue. Explain migrations, compatibility risks and rollback considerations. Address review feedback and wait for CI, including security checks where configured.

## 4. Integrate

Merge only when the change is reviewed and checks pass. Delete the short-lived branch and verify the trunk checks. A merge is not a public release or authorization to deploy production.

## Maintainer approval

Merge requires approval from `@Flenoq/maintainers` through CODEOWNERS. New commits dismiss stale approvals. The team can bypass the approval rule when merging through a PR, so a sole maintainer is not blocked. Review and approve external contributions before merging; the team bypass can also skip that approval. PR and required checks still apply.
