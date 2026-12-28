# Campaigns and automations

![Concept diagram: Audience + template → Campaign → Delivery](../assets/concepts/campaigns.svg)

A campaign combines a consent list, template version, provider and schedule. A segment and exclusions refine the audience. Eligibility depends on consent.

An automation coordinates steps from a trigger. Its definition and runs are distinct resources; inspect each run's state before cancelling it.

**Shared workflow:** [prepare campaigns and automations](../guides/campaigns.md).

**Tools:** [Web app](../console/campaigns.md) · [CLI](../cli/campanas.md).

## Related concepts

- [Campaigns](campaigns-only.md)
- [Automations](automations.md)
