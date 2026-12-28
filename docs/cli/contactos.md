# Contactos, listas y segmentos

[Guía común](../guides/import-contacts.md) · [Conceptos](../product/audience.md) · [Webapp](../console/audience.md)

Solicita los permisos `contacts:read`, `contacts:write`, `lists:read`,
`lists:write`, `events:read`, `events:write` y `segments:read` / `segments:write`
según las operaciones necesarias.

```sh
flenoq contacts list --search example
printf '%s' '{"email":"ana@example.com","profile":{"first_name":"Ana"}}' | flenoq contacts upsert
flenoq contacts lists
printf '%s' '{"name":"News","public":true}' | flenoq contacts save-list
flenoq contacts timeline CONTACT_UUID --limit 50
flenoq contacts export > contacts.csv
flenoq contacts validate < contacts.csv
flenoq contacts import < contacts.csv
```

La importación admite `email,profile_json`, hasta 1.000 filas y 1 MiB por lote.
`validate` no escribe. Reutiliza `--idempotency-key` en reintentos; una clave
nueva vuelve a aplicar el archivo. No modifica suscripciones.

```sh
printf '%s' '{"status":"subscribed","source":"explicit consent"}' | flenoq contacts subscribe CONTACT_UUID LIST_UUID
printf '%s' '{"contact_id":"CONTACT_UUID","name":"purchase","external_id":"order-123"}' | flenoq events create
flenoq events list CONTACT_UUID
flenoq segments list
flenoq segments members SEGMENT_UUID --eligible-only
```

Para crear o previsualizar un segmento pasa sus reglas JSON por stdin:

```sh
printf '%s' '{"name":"Buyers","rules":{"op":"and","rules":[{"field":"event","op":"exists","event":"purchase","within_days":30}]}}' | flenoq segments create
```

El alta en listas requiere consentimiento real. Los cursores permiten continuar
listados y cronologías; una página vacía no siempre indica el final.
