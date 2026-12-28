# Operations and recovery

## Deployment boundaries

Expose the dashboard origin over HTTPS. The dashboard proxies API requests to the internal server service; the worker connects to PostgreSQL. Do not expose a separate API ingress by default.

Use separate PostgreSQL roles for system migrations, API runtime, worker and provisioning. The API must not have database creation or role creation privileges. Provisioning requires a restricted maintenance connection to the same cluster.

## Upgrades

1. Review the release migrations and take a verified backup.
2. Plan a maintenance window and stop traffic or jobs as appropriate.
3. Run system migrations with the migration role, then migrate each workspace with the administrative command `migrate-workspace ID --confirm`.
4. Verify workspace state and restore traffic only after validation. If a workspace migration fails, correct the cause and retry; do not downgrade against a newer schema.

## Recovery

Back up the system database, each workspace database and the external encryption keyring together. Keep role and grant inventories securely. Restore into an isolated cluster, verify migrations and restricted connections, and test delivery through a sandbox before enabling traffic. Never restore over production without approval.

## Key rotation

Distribute both old and new encryption keys to all processes before selecting the new active key. Rewrap references and verify them before retiring old keys. Retain the old keys if rotation fails.
