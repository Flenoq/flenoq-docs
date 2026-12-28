# Contacts, lists and segments

[Shared guide](../guides/import-contacts.md) · [Concepts](../product/audience.md) · [Web app](../console/audience.md)

Request `contacts:read`, `contacts:write`, `lists:read`, `lists:write`,
`events:read`, `events:write` and `segments:read` / `segments:write` as needed.

```sh
flenoq contacts list --search example
printf '%s' '{"email":"ana@example.com","profile":{"first_name":"Ana"}}' | flenoq contacts upsert
flenoq contacts lists
printf '%s' '{"name":"News","public":true}' | flenoq contacts save-list
flenoq contacts timeline CONTACT_UUID --limit 50
flenoq contacts export > contacts.csv
flenoq contacts validate < contacts.csv
flenoq contacts import < contacts.csv
```

Imports accept `email,profile_json`, up to 1,000 rows and 1 MiB per batch.
`validate` does not write. Reuse `--idempotency-key` for retries; a new key
reapplies the file. Imports do not change subscriptions.

```sh
printf '%s' '{"status":"subscribed","source":"explicit consent"}' | flenoq contacts subscribe CONTACT_UUID LIST_UUID
printf '%s' '{"contact_id":"CONTACT_UUID","name":"purchase","external_id":"order-123"}' | flenoq events create
flenoq events list CONTACT_UUID
flenoq segments list
flenoq segments members SEGMENT_UUID --eligible-only
```

Pass rules as JSON on stdin to create a segment:

```sh
printf '%s' '{"name":"Buyers","rules":{"op":"and","rules":[{"field":"event","op":"exists","event":"purchase","within_days":30}]}}' | flenoq segments create
```

List subscriptions require real consent. Cursors continue lists and timelines;
an empty page does not always mean the end.
