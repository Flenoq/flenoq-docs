# Campañas y automatizaciones

[Guía común](../guides/campaigns.md) · [Conceptos](../product/campaigns.md) · [Webapp](../console/campaigns.md)

Las campañas utilizan listas, plantillas y proveedores de salida. Revisa
destinatarios elegibles y variables antes de programar. Solicita los scopes
`campaigns:read` / `campaigns:write` según corresponda.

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

Los documentos de campaña incluyen nombre, lista, versión de plantilla,
proveedor y zona horaria. La prueba de campaña requiere una clave estable:
`campaigns test CAMPAIGN_UUID --idempotency-key KEY` lee JSON de stdin.
Cancelar, finalizar y reintentar pueden afectar envíos; consulta el contrato API.

```sh
flenoq automations list
flenoq automations create < automation.json
flenoq automations get AUTOMATION_UUID
flenoq automations runs AUTOMATION_UUID
flenoq automations pause AUTOMATION_UUID
flenoq automations resume AUTOMATION_UUID
```

Las automatizaciones requieren `automations:read` o `automations:write`.
`run` y `cancel` reciben el ID de automatización y el ID de ejecución.
