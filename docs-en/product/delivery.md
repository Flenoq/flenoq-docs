# Providers and delivery

![Concept diagram: Workspace → Provider → Delivery](../assets/concepts/delivery.svg)

A provider defines an outgoing route for a workspace. It can be SMTP, an email service or the internal test provider. A send can select a route explicitly or use the default, depending on the operation.

The internal provider accepts without calling an external server. SMTP capture is different: it requires an isolated service without relay. Workspace hold mode is independent and holds messages for review.

Queue acceptance does not confirm delivery. Interpret processing states, delivery events and unknown outcomes separately.

**Shared workflows:** [first send](../guides/first-email.md) · [testing](../guides/sandbox.md) · [operations](../guides/operations.md).

**Tools:** [Web app](../console/first-send.md) · [CLI](../cli/mensajes.md).

## Related concepts

- [Providers](providers.md)
- [Delivery states](delivery-states.md)
