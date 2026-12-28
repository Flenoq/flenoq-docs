# Importar contactos de forma segura

Prepara un CSV con columnas `email` y `profile_json`. Escapa el JSON según las reglas de CSV. No incluyas contactos sin una base válida para su tratamiento.

```sh
flenoq contacts validate < contacts.csv
flenoq contacts import --idempotency-key import-001 < contacts.csv
flenoq contacts list
```

La validación no escribe datos. Cada lote admite hasta 1.000 filas y 1 MiB. La importación no cambia las suscripciones; registra el consentimiento por separado. Reutiliza la clave al reintentar una operación incierta, no para otro archivo.

Consulta [contactos y segmentos](../cli/contactos.md) para suscripciones y paginación.
