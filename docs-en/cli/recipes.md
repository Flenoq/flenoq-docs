# CLI recipes


## Send your first email
You need an account with access to a workspace and an outbound SMTP service. Use a sandbox first if you do not want to deliver real mail.

## 1. Select a workspace

```sh
flenoq login --headless --url https://mail.example.com --scopes "providers:read providers:manage messages:read messages:send"
flenoq use-context Acme Production
flenoq context view
```

Your account needs provider management and message sending permissions. Request the appropriate scopes when authorizing a client.

## 2. Configure and test a provider

```sh
flenoq config email-providers add -t smtp --name Production --host smtp.example.com --port 587 --tls starttls --auth none --from sender@example.com --limit 10
flenoq config email-providers list
flenoq config email-providers test PROVIDER_UUID
```

Replace the example host and sender. For authenticated SMTP, use the secret-input option described in the [provider reference](../cli/mensajes.md).

## 3. Send and inspect

```sh
printf '%s' '{"to":"recipient@example.com","subject":"Hello","html":"<p>Hello from Flenoq</p>","provider":"Production"}' | flenoq messages send --idempotency-key first-email-001
flenoq messages list
flenoq messages get MESSAGE_UUID
```

Queue acceptance is not delivery confirmation. Inspect the message status; if it failed, the detail includes `failure_code` and the SMTP code when one exists. An operator with `messages:send` can requeue that message with `flenoq messages retry MESSAGE_UUID`. Reuse the same idempotency key if the same admission request must be repeated.

## Use a sandbox provider
The `test` type accepts the send inside Flenoq and does not deliver mail to any server:

```sh
flenoq config email-providers add -t test --name Capture --from sender@example.com --limit 10
```

You can also point SMTP at a capture service such as Mailpit configured without outbound relay.

```sh
flenoq config email-providers add -t smtp --name Sandbox --host mailpit.example.com --port 587 --tls starttls --auth none --from sender@example.com --limit 10
flenoq config email-providers list
```

Use TLS on the capture endpoint and configure its certificate trust. Replace the host and port with your capture service's settings.

```sh
printf '%s' '{"to":"recipient@example.com","subject":"Sandbox","html":"<p>Test</p>"}' | flenoq messages send --provider Sandbox --idempotency-key sandbox-001
```

Inspect the capture service to see the email. An unknown or ambiguous provider is rejected; it does not fall back to production. The workspace's hold mode, if enabled, still applies.

## Build an MJML template
The CLI accepts MJML source. Keep MJML in a file and use variables for personalized content. Versions are immutable.

Save this as `welcome.mjml`:

```xml
<mjml>
  <mj-body>
    <mj-section><mj-column>
      <mj-text>Hello {{.Name}}</mj-text>
    </mj-column></mj-section>
  </mj-body>
</mjml>
```

```sh
flenoq templates create --name Welcome --subject 'Hello {{.Name}}' --mjml-file welcome.mjml
flenoq templates list
flenoq templates render TEMPLATE_UUID --var Name=Ana --html-out preview.html
```

Review the preview, then send using the version ID returned by the API:

```sh
flenoq messages send --to recipient@example.com --template-version VERSION_UUID --var Name=Ana --idempotency-key welcome-001
```

For shared components, see [template blocks](../cli/plantillas.md).

## Import contacts safely
Prepare a CSV with `email` and `profile_json` columns. Quote JSON according to CSV rules. Do not include contacts without a valid basis for processing.

```sh
flenoq contacts validate < contacts.csv
flenoq contacts import --idempotency-key import-001 < contacts.csv
flenoq contacts list
```

Validation does not write. Each batch supports up to 1,000 rows and 1 MiB. Imports do not change list subscriptions; record consent separately. Reuse the key for an uncertain retry, not for a different file.

See [contacts and segments](../cli/contactos.md) for subscriptions and pagination.
