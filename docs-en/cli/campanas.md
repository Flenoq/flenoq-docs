# Campaigns and automations

[Shared guide](../guides/campaigns.md) · [Concepts](../product/campaigns.md) · [Web app](../console/campaigns.md)

Campaigns use lists, templates and outbound providers. Review eligible
recipients and variables before scheduling. Request `campaigns:read` /
`campaigns:write` as appropriate.

```sh
flenoq campaigns list
flenoq campaigns preview < campaign.json
flenoq campaigns create < campaign.json
flenoq campaigns get CAMPAIGN_UUID
flenoq campaigns schedule CAMPAIGN_UUID
flenoq campaigns report CAMPAIGN_UUID
flenoq campaigns pause CAMPAIGN_UUID
flenoq campaigns resume CAMPAIGN_UUID
```

Campaign documents include a name, list, template version, provider and time
zone. Campaign tests require a stable key:
`campaigns test CAMPAIGN_UUID --idempotency-key KEY` reads JSON from stdin.
Cancel, finalize and retry can affect deliveries; consult the API contract.

```sh
flenoq automations list
flenoq automations create < automation.json
flenoq automations get AUTOMATION_UUID
flenoq automations runs AUTOMATION_UUID
flenoq automations pause AUTOMATION_UUID
flenoq automations resume AUTOMATION_UUID
```

Automations require `automations:read` or `automations:write`. `run` and
`cancel` take the automation ID and the run ID.
