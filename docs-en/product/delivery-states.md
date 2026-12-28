# Delivery states

Flenoq distinguishes message processing state from the observed delivery outcome. **Accepted does not mean delivered.**

![Separate processing states and delivery outcomes](../assets/concepts/delivery-states.svg)

## Processing

| State | Meaning |
| --- | --- |
| `queued` | The message is waiting for processing. |
| `held` | The message is held for review. |
| `processing` | The worker is attempting delivery. |
| `accepted` | The provider accepted the message; recipient delivery is not confirmed. |
| `failed` | The attempt failed. Check the failure code and retry eligibility. |
| `unknown` | The outcome could not be confirmed. Investigate before resending to avoid duplicates. |

Temporary failures may return to the queue with a delay between attempts. The diagram summarizes possible paths, not every transition.

## Delivery outcome

`unobserved` means no outcome has been observed. Provider events may record `delivered`, `rejected`, `hard_bounce` or `complaint`. Observed delivery does not prove a person read the message.

Events depend on provider support and configuration. The internal test provider does not confirm external delivery. See [Providers](providers.md).
