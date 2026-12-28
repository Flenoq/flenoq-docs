# Contributing

See the repository README for development instructions. Use Markdown and relative
links, update both language versions together, and never include real secrets.

## Local development

Clone the server and dashboard repositories side by side. Install Go (see the server's `go.mod`), Bun (see the dashboard's `package.json`), Docker Compose, Python 3, OpenSSL and curl.

## Run locally

From the server repository:

```sh
./ops/dev/up.sh
./ops/dev/compose.sh ps
```

For development without OIDC, start with `FLENOQ_DEV_LOCAL_ONLY=1 ./ops/dev/up.sh`. This does not erase existing data. See the server README for onboarding and demo instructions.

## Run checks

```sh
go test ./...
```

Run the dashboard's checks from its own repository. Keep generated credentials and certificates under `.dev` private. Stop the stack with `./ops/dev/compose.sh stop`; do not remove volumes unless you intend to delete local data.
