# Configure a transactional notification

**Goal:** provide an application with a stable key for sending versioned content.

**Concept:** [transactional notifications](../product/notifications.md).

1. Prepare and validate a [template](mjml.md) with a subject and variables.
2. Create a definition with a stable key and associate a specific version. Review required variables and enable it.
3. Give the application the key and variable contract. It sends through the API with the key, values and idempotency.
4. Inspect history by notification. To change future content, explicitly associate another version.

**How to:** [Web app](../console/notifications.md) · [CLI](../cli/plantillas.md) · [API](../api.md).
