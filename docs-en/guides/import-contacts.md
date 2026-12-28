# Import contacts safely

**Goal:** import profiles without granting implicit subscriptions.

**Concept:** [contacts, lists and segments](../product/audience.md).

1. Prepare a CSV with `email` and `profile_json`. Quote JSON according to CSV rules. Each batch supports up to 1,000 rows and 1 MiB.
2. Validate without writing data. Review errors and duplicates and correct the file.
3. Import the validated batch. If the result is uncertain, reuse the same idempotency key for the same file where the interface supports it.
4. Check imported profiles. Record subscriptions separately with a valid consent source.

**How to:** [Web app](../console/audience.md) · [CLI](../cli/contactos.md).
