# Notifications and messages

[Shared guide](../guides/notifications.md) · [Concepts](../product/notifications.md) · [CLI](../cli/plantillas.md)

A notification defines what an application can send. A message is one send instance. Keep the catalog separate from the history.

## Create a definition

1. Create and save a [template](content.md) with its subject and variables.
2. Open **Notifications → Transactional** and create a definition.
3. Enter a stable key such as `welcome` and select the template. The key starts with a lowercase letter and accepts lowercase letters, numbers, hyphens and underscores.
4. Review detected variables and add any additional required ones. Names are case-sensitive.
5. Save the active definition. Copy its key or API example from the detail view.

The definition references a specific template version. If you save another version, edit the definition to explicitly associate it. The key does not change when edited.

## Send and check

The application sends `notification_id` and `variables` through the API. Use **Test** for a one-off console send or **Messages** to open history filtered by that key.

In **Messages**, filter by status or origin. Text search applies to the loaded page. Open a record to see the recipient, subject, provider, date and observed delivery status.

A failed message can be requeued with the appropriate permission. An unknown outcome is not retried: check delivery before taking external action. See the [API reference](../api.md) to integrate sending.
