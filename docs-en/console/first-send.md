# Send your first message in the console

[Shared guide](../guides/first-email.md) · [Concepts](../product/delivery.md) · [CLI](../cli/mensajes.md)

**Prerequisites:** workspace access and permissions to manage providers and send messages. A real SMTP or API provider may deliver mail to the recipient.

1. Select the workspace and open **Settings → Outgoing providers**.
2. Add a **Test SMTP relay** provider to verify the flow without external delivery. For real delivery, choose the appropriate provider and enter its configuration.
3. Test the draft connection before saving. Check which provider is marked as default.
4. Open **Notifications → Messages** and choose **Send message**. Enter the recipient and content, or select a template or notification and fill in its variables.
5. Send and open the history entry. Check its status and any failure code.

When adding a provider, enter its name, sender and per-second limit. For a real provider, complete the credentials and options required by its type. The form only allows saving after a successful connection test. Do not share secrets in screenshots or tickets.

Acceptance does not confirm delivery. The internal test provider does not send external mail. **Test mode** under Advanced is different: it holds messages for review.

For recurring application sends, create a [transactional notification](notifications.md) and send it through the API.
