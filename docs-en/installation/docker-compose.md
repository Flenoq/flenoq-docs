# Docker Compose

The repository's Compose stack is intended for local evaluation, not production. It includes PostgreSQL, API, worker, dashboard, a TLS proxy, Keycloak and Mailpit.

## Start

Clone the [server](https://github.com/Flenoq/flenoq-server) and [dashboard](https://github.com/Flenoq/flenoq-dashboard) repositories side by side. Install Docker with Compose, Python 3, OpenSSL and curl. From the server repository:

```sh
./ops/dev/up.sh
./ops/dev/compose.sh ps
```

Open https://flenoq.localhost:8443. For an empty installation, retrieve the one-time bootstrap token from protected API logs and enter it in the local setup form. Create the installation owner and tenant; creating a workspace is optional. Do not share the token or logs.

The local certificate is signed by a development CA under `.dev/certs`. Trust it only on a development machine if needed. Mailpit is available at http://localhost:8025.

## Stop

```sh
./ops/dev/compose.sh stop
```

This preserves local data. Do not use the development credentials, certificates or Keycloak development mode in production.
