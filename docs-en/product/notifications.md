# Transactional notifications

A notification is a stable key, for example `welcome`, bound to a specific template version. The application sends with that key and the variable values; you do not need to paste the version UUID.

Transactional is the catalog: what the application can send and whether the key is enabled. Messages is the history of what went out.

## Console workflow

1. Create or edit the template. If the subject or body uses `{{.Name}}`, that variable is part of the send. Names are case-sensitive: `Name` is not `name`.
2. Open Transactional notifications, create the key and choose the template by name. The console detects the variables and stores them on the definition.
3. Copy the key or the API example. The application sends with `POST .../messages`, `notification_id` and `variables`. In the console you can test that key and open its messages.

Production sending does not happen from the console. Manual send in Messages is for tests or a one-off case.

Accepting a message does not confirm delivery. Check the status in the Messages history. From a definition, **Messages** opens that history filtered by the key.

Equivalent commands are in [templates and notifications](../cli/plantillas.md).
