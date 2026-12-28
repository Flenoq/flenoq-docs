# Operación y referencia

[Guía común](../guides/operations.md) · [Conceptos](../product/operations.md) · [Webapp](../console/operations.md)

## Formatos de salida

Los comandos muestran tablas o campos legibles por defecto. Para obtener JSON, usa la opción global:

```sh
flenoq status
flenoq -o json status
flenoq -o json messages list
```

Las exportaciones como `contacts export` siguen siendo CSV. El progreso y los errores se escriben en stderr.

## Consultas y configuración

| Grupo | Operaciones |
| --- | --- |
| `config email-providers`  /  `list`, `get ID`, `add`, `update ID`, `delete ID`, `test ID`, `set-default ID`, `purposes`, `set-purpose PURPOSE ID` |
| `config campaign-data-sources`  /  `list`, `add`, `update ID`, `delete ID` |
| `senders`  /  `list`, `add --email EMAIL --selector SELECTOR`, `verify ID`, `delete ID`, `policy`, `set-policy`, `brand`, `set-brand` |
| `assets`  /  `list`, `upload --file FILE`, `url ID`, `move ID --name NAME`, `delete ID` |
| `delivery`  /  `settings`, `set-settings`, `metrics`, `domain`, `set-domain`, `verify-domain`, `consent CONTACT_ID`, `message MESSAGE_ID`, `web-version get / set` |
| `webhooks`  /  `list`, `create`, `update ID`, `delete ID`, `rotate ID`, `deliveries ID` |
| `web-analytics`  /  `settings`, `set-settings`, `report`, `annotations`, `add-annotation`, `delete-annotation ID` |
| `integrations turnstile`  /  `get`, `set`, `delete` |
| `diagnostics` / `audit`  /  `list` con filtros y paginación |
| `retention`  /  `list`, `jobs`, `policy KEY`, `preview KEY`, `confirm KEY`, `cancel KEY`, `execute KEY` |

Las operaciones de escritura indicadas sin opciones suelen leer JSON de stdin;
consulta el contrato OpenAPI de tu versión. Los cambios destructivos requieren
revisión y permisos específicos.

```sh
flenoq diagnostics list --type incoming --limit 50
flenoq audit list --limit 50
flenoq delivery settings
flenoq webhooks list
```

## CI y solución de problemas

Para CI inyecta `FLENOQ_API_URL`, `FLENOQ_TENANT_ID`, `FLENOQ_WORKSPACE_ID` y
`FLENOQ_API_KEY` desde un gestor de secretos. No imprimas claves. Opcional:
`FLENOQ_CA_FILE` para una CA privada. La clave debe tener los permisos mínimos.

- **403:** revisa el workspace y los permisos del token.
- **TLS:** comprueba el origen HTTPS y la CA confiable.
- **409:** revisa conflictos de idempotencia o estado; no generes otra clave
  automáticamente al reintentar una operación incierta.
- **Contexto no disponible:** para cuentas locales usa `login --headless`.

Consulta `flenoq --help` y las opciones de cada comando con `--help` cuando
estén disponibles. El modo experimental de retención interna es independiente
de la salida SMTP de pruebas.

## Inventario rápido

| Grupo | Comandos |
| --- | --- |
| `profile`  /  `add NAME --url URL`, `list`, `use NAME`, `remove NAME` |
| `tenant` / `workspace`  /  `tenant list`, `workspace list`, `workspace create --name NAME`, `workspace use NAME` |
| `messages`  /  `list [--status STATUS] [--cursor CURSOR]`, `get ID`, `send`; `test` es el flujo experimental de retención, no el sandbox |
| `templates`  /  `list`, `get ID`, `create`, `update ID`, `render ID` |
| `blocks` / `notifications`  /  `blocks list|get|put`, `notifications list / get / put` |
| `contacts`  /  `list`, `get ID`, `upsert`, `delete ID`, `timeline ID`, `subscriptions ID`, `lists`, `save-list [ID]`, `delete-list ID`, `subscribe CONTACT LIST`, `validate`, `import`, `export` |
| `events` / `segments`  /  `events create`, `events list CONTACT`; `segments list / get / create / update / delete / preview / members` |
| `campaigns`  /  `list`, `get ID`, `create`, `update ID`, `preview`, `schedule ID`, `pause ID`, `resume ID`, `cancel ID`, `finalize ID`, `retry ID`, `report ID`, `test ID` |
| `automations`  /  `list`, `get ID`, `create`, `update ID`, `pause ID`, `resume ID`, `runs ID`, `run ID RUN`, `cancel ID RUN`, `reply` |
| `web-analytics`  /  `settings`, `set-settings`, `report`, `annotations`, `add-annotation`, `delete-annotation ID`, `identify`, `record` |
| `delivery`  /  `settings`, `set-settings`, `metrics`, `message ID`, `consent ID`, `domain`, `set-domain`, `verify-domain`, `delete-domain`, `web-version get / set`, `get-ses ID`, `set-ses ID`, `delete-ses ID`, `check-ses-reputation ID` |

Los nombres en mayúsculas son parámetros, no valores literales. Algunas
operaciones requieren un documento JSON por stdin. Los permisos efectivos
dependen del usuario o clave y del workspace seleccionado.
