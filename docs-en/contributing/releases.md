# Releases and versioning

A release is a deliberate, authorized publication of a tested revision, not every merge to `main`. There is no fixed public release calendar yet.

## Version selection

Use [Semantic Versioning](https://semver.org/) as the versioning convention: `MAJOR.MINOR.PATCH`. A patch fixes compatible defects, a minor adds compatible functionality, and a major signals incompatible public changes. During `0.x`, the public API is not yet stable; call out breaking changes explicitly. A candidate may use a suffix such as `1.2.0-rc.1`; Git tags can be prefixed with `v`.

## Release checklist

1. Select a green commit from `main` and review the changes since the previous tag.
2. Check tests, security scans, build artifacts and compatibility across affected repositories. Review migrations, backups and upgrade instructions.
3. Prepare release notes with changes, breaking changes and upgrade steps. Align related artifact versions where required; repositories can release independently.
4. Obtain explicit approval before creating a release, publishing packages or images, or deploying.
5. Tag the approved commit and publish the verified artifacts and notes. Verify downloads and record the release outcome.

## Fixes and maintenance

Prefer fixing trunk first. If an older supported release needs a critical fix, a temporary release branch may be cut from its tag and the tested fix cherry-picked. Do not use release branches for feature development. Supported versions and a maintenance schedule must be agreed before promising support.

## Further reading

[Kubernetes patch releases](https://kubernetes.io/releases/patch-releases/) illustrates a maintained-branch policy; Flenoq has not adopted its support calendar.
