# Send your first email

**Goal:** admit a message and inspect its status without confusing acceptance with delivery.

**Concepts:** [workspaces](../product/workspaces.md), [providers and delivery](../product/delivery.md).

1. Choose a workspace and check your permissions to manage providers and send messages.
2. Configure an outgoing route. To avoid external delivery, use a [test provider](sandbox.md).
3. Check the default provider or explicitly select one where the send interface allows it.
4. Prepare the recipient, subject and content. Use an idempotency key so the same request can be retried without duplication.
5. Inspect the message status. Review the failure code before retrying; an unknown outcome requires checking delivery.

**How to:** [Web app](../console/first-send.md) · [CLI](../cli/mensajes.md).
