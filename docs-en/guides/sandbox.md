# Test without external delivery

**Goal:** verify admission and processing without sending mail to people.

**Concept:** [providers and delivery](../product/delivery.md).

1. Decide whether you need the internal test provider or an isolated SMTP capture server. The former accepts without external calls; the latter lets you inspect captured mail and must prevent relay.
2. Configure the provider in the workspace. For SMTP, validate host, TLS and credentials without exposing secrets.
3. Select that provider for the send or carefully check the default. Do not assume a real route is safe.
4. Send a test message and inspect its status. For SMTP capture, also inspect the capture inbox.

Hold mode is different: it holds messages for review and does not release them when disabled.

**How to:** [Web app](../console/first-send.md) · [CLI](../cli/mensajes.md).
