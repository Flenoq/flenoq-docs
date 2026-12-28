# Installation

## Choose a deployment

For Kubernetes, use the Flenoq Helm chart. The chart does not provision PostgreSQL or TLS certificates. For local development, the server repository provides a separate Docker Compose environment; it is not a production deployment.

## Before installing

- Prepare PostgreSQL and separate roles for system migrations, API, worker and provisioning.
- Provide an HTTPS origin and a TLS termination point for the dashboard. The dashboard proxies API and authentication routes to the internal server service.
- Store database credentials and encryption keys in your secret manager. Reference existing Kubernetes Secrets in the chart; do not put secrets in Helm values.
- Plan coordinated backups of the system database, workspace databases and encryption keys.

## Validate and deploy

From the Helm repository, validate the chart before installation:

```sh
helm lint charts/flenoq
helm template demo charts/flenoq --set ingress.enabled=true
```

Configure the public URL, ingress host and existing Secrets for your environment. Apply system migrations and grants before starting the services. For upgrades, also migrate existing workspaces. Review the chart values and release instructions before installing; the commands above only render and validate.

See [operations and recovery](operations.md) and [security](security.md). To connect to an existing installation, use the [CLI guide](cli/index.md).
