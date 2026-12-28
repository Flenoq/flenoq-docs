# Workspaces

![Instance with labeled tenant and workspace boundaries](../assets/concepts/organization.svg)

## How many workspaces do I need?

**One workspace is enough.** Multiple workspaces are not required. Each workspace belongs to a tenant and isolates email data and configuration in its own database.

Add workspaces to separate applications, projects or business units within the same tenant. For example, billing and support applications can use different workspaces without deploying another Flenoq instance.

## Access

Permissions and technical keys are limited to authorized scopes. Switching workspaces does not grant access to another. A workspace does not require a separate PostgreSQL server.

[Tenants](tenants.md) · [Workspaces](workspaces.md)
