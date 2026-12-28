# Installation

Choose how to run Flenoq based on your environment. The API and worker run as separate processes of the same backend; the dashboard provides the public entry point.

## Flenoq Cloud

**Coming soon.** Flenoq Cloud is planned as a managed hosting option. It is not yet available.

Cloud is intended to reduce infrastructure work: the service would manage hosting, platform updates and operational maintenance so teams can focus on sending email. It would also offer a simpler path to getting started without operating PostgreSQL and Kubernetes themselves. Service limits and pricing will be announced when available.

## Self-hosting

![Illustration of connected server racks and a protected database](../assets/installation/self-hosting.svg)

A self-hosted installation can serve multiple tenants and workspaces without commercial quotas. Plan PostgreSQL capacity, backups and access controls for your workload. Flenoq uses one system database and a separate database per workspace, not a separate PostgreSQL server per workspace.

For production, provide HTTPS, PostgreSQL, restricted database roles and an external encryption keyring. Keep secrets outside source control. The dashboard proxies API and authentication requests; do not expose the internal API by default.

## Choose an installation method

- [Docker Compose](docker-compose.md): run the local container stack for evaluation.
- [Kubernetes](kubernetes.md): deploy with the Flenoq Helm chart.
