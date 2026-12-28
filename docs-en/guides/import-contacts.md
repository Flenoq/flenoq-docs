# Import contacts safely

Prepare a CSV with `email` and `profile_json` columns. Quote JSON according to CSV rules. Do not include contacts without a valid basis for processing.

```sh
flenoq contacts validate < contacts.csv
flenoq contacts import --idempotency-key import-001 < contacts.csv
flenoq contacts list
```

Validation does not write. Each batch supports up to 1,000 rows and 1 MiB. Imports do not change list subscriptions; record consent separately. Reuse the key for an uncertain retry, not for a different file.

See [contacts and segments](../cli/contactos.md) for subscriptions and pagination.
