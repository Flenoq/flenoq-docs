# Access and contexts

[Concepts](../product/workspaces.md) · [Web app](../console/index.md)

## Sign in

```sh
flenoq login --url https://mail.example.com
flenoq login --url https://mail.example.com --scopes 'messages:read messages:send templates:read'
```

The browser requests OAuth consent with PKCE. Read permissions are requested
by default. To discover named contexts with a local account, use
`login --headless`. Browser/OIDC login does not yet discover all contexts in
the same way.

```sh
flenoq login --headless --url https://mail.example.com
flenoq tenant list
flenoq workspace list
flenoq use-context Acme Production
flenoq context view
flenoq context view -o json
```

`use-context Acme` selects only the tenant and clears the default workspace
without revoking credentials. `-t` and `-w` override the context for one
invocation only:

```sh
flenoq -t Acme -w Staging messages list
flenoq tenant list -o json
flenoq -t Acme workspace list
```

Tenant names are unique per installation; workspace names are unique per tenant.
Selecting a new workspace may prompt for consent.

## Profiles and initial setup

```sh
flenoq profile list
flenoq profile use default
flenoq workspace create --tenant Acme --name Staging
flenoq logout
```

For a new installation, `flenoq setup --url https://mail.example.com --email owner@example.com --tenant Acme`
prompts for the bootstrap token and password. The initial workspace is optional
(`--workspace Production`) and is provisioned asynchronously.

For a private CA, set `FLENOQ_CA_FILE` to the CA certificate path. Do not disable
TLS verification.
