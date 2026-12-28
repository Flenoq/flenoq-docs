# Operations and reference

[Shared guide](../guides/operations.md) · [Concepts](../product/operations.md) · [Web app](../console/operations.md)

## Output formats

Commands show readable tables or fields by default. Use the global option for JSON:

```sh
flenoq status
flenoq -o json status
flenoq -o json messages list
```

File exports such as `contacts export` remain CSV. Progress and errors go to stderr.

## Queries and configuration

| Group | Operations |
| --- | --- |
| `config email-providers`  /  `list`, `get ID`, `add`, `update ID`, `delete ID`, `test ID`, `set-default ID`, `purposes`, `set-purpose PURPOSE ID` |
| `config campaign-data-sources`  /  `list`, `add`, `update ID`, `delete ID` |
| `senders`  /  `list`, `add --email EMAIL --selector SELECTOR`, `verify ID`, `delete ID`, `policy`, `set-policy`, `brand`, `set-brand` |
| `assets`  /  `list`, `upload --file FILE`, `url ID`, `move ID --name NAME`, `delete ID` |
| `delivery`  /  `settings`, `set-settings`, `metrics`, `domain`, `set-domain`, `verify-domain`, `consent CONTACT_ID`, `message MESSAGE_ID`, `web-version get / set` |
| `webhooks`  /  `list`, `create`, `update ID`, `delete ID`, `rotate ID`, `deliveries ID` |
| `web-analytics`  /  `settings`, `set-settings`, `report`, `annotations`, `add-annotation`, `delete-annotation ID` |
| `integrations turnstile`  /  `get`, `set`, `delete` |
| `diagnostics` / `audit`  /  `list` with filters and pagination |
| `retention`  /  `list`, `jobs`, `policy KEY`, `preview KEY`, `confirm KEY`, `cancel KEY`, `execute KEY` |

Write operations without options often read JSON from stdin; consult the
OpenAPI contract for your version. Destructive changes require review and
specific permissions.

```sh
flenoq diagnostics list --type incoming --limit 50
flenoq audit list --limit 50
flenoq delivery settings
flenoq webhooks list
```

## CI and troubleshooting

For CI inject `FLENOQ_API_URL`, `FLENOQ_TENANT_ID`, `FLENOQ_WORKSPACE_ID` and
`FLENOQ_API_KEY` from a secret manager. Never print keys. Optionally set
`FLENOQ_CA_FILE` for a private CA. Grant only the required permissions.

- **403:** check the workspace and token permissions.
- **TLS:** verify the HTTPS origin and trusted CA.
- **409:** check idempotency or state conflicts; do not automatically generate
  another key when retrying an uncertain operation.
- **Context unavailable:** for local accounts use `login --headless`.

See `flenoq --help` and command-specific `--help` where available. Experimental
internal holding is independent of the test SMTP output.

## Quick inventory

| Group | Commands |
| --- | --- |
| `profile`  /  `add NAME --url URL`, `list`, `use NAME`, `remove NAME` |
| `tenant` / `workspace`  /  `tenant list`, `workspace list`, `workspace create --name NAME`, `workspace use NAME` |
| `messages`  /  `list [--status STATUS] [--cursor CURSOR]`, `get ID`, `send`; `test` is the experimental hold flow, not sandbox routing |
| `templates`  /  `list`, `get ID`, `create`, `update ID`, `render ID` |
| `blocks` / `notifications`  /  `blocks list|get|put`, `notifications list / get / put` |
| `contacts`  /  `list`, `get ID`, `upsert`, `delete ID`, `timeline ID`, `subscriptions ID`, `lists`, `save-list [ID]`, `delete-list ID`, `subscribe CONTACT LIST`, `validate`, `import`, `export` |
| `events` / `segments`  /  `events create`, `events list CONTACT`; `segments list / get / create / update / delete / preview / members` |
| `campaigns`  /  `list`, `get ID`, `create`, `update ID`, `preview`, `schedule ID`, `pause ID`, `resume ID`, `cancel ID`, `finalize ID`, `retry ID`, `report ID`, `test ID` |
| `automations`  /  `list`, `get ID`, `create`, `update ID`, `pause ID`, `resume ID`, `runs ID`, `run ID RUN`, `cancel ID RUN`, `reply` |
| `web-analytics`  /  `settings`, `set-settings`, `report`, `annotations`, `add-annotation`, `delete-annotation ID`, `identify`, `record` |
| `delivery`  /  `settings`, `set-settings`, `metrics`, `message ID`, `consent ID`, `domain`, `set-domain`, `verify-domain`, `delete-domain`, `web-version get / set`, `get-ses ID`, `set-ses ID`, `delete-ses ID`, `check-ses-reputation ID` |

Uppercase names are parameters, not literal values. Some operations read JSON
from stdin. Effective permissions depend on the user or key and selected workspace.
