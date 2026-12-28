# First-time setup

For a new installation, apply system migrations and grants, configure the public HTTPS origin and encryption keys, and start the API and worker. See [Installation](../installation/index.md) for deployment options.

1. Open the dashboard at the configured public origin.
2. Retrieve the one-time `bootstrap_token` from protected API logs. Enter it only in the setup form; never share the logs or token.
3. Create the local installation owner and complete the session setup.
4. Create the first tenant. A workspace is optional at this stage; create one when needed.

An initialized instance cannot be bootstrapped again. Keep the local owner account available for recovery and protect the database and encryption keyring with coordinated backups.
