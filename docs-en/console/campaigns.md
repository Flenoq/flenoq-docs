# Campaigns and automations

[Shared guide](../guides/campaigns.md) · [Concepts](../product/campaigns.md) · [CLI](../cli/campanas.md)

## Campaigns

In **Marketing → Campaigns**, create a draft with a consent list, template version and provider. You can add a segment, exclusions and an external source. Enter the IANA time zone and, if scheduling, an RFC3339 date with offset.

Use **Preview audience** to review matches and eligibility. Save before sending a test of the saved version. You can then schedule the draft and inspect its report. Pause, resume and cancel actions depend on its state.

Tracking requires consent, and web versions must be enabled in Delivery. Review [delivery settings](operations.md) before enabling these options.

## Automations

Open **Journeys → Automations** and create a flow with the editor. Review its version before activating it. Under **Runs**, inspect each run's node and state, open details and cancel eligible runs.

Changes and actions require workspace permissions. Flow runs are distinct from message history.
