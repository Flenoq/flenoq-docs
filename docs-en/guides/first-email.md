# Send your first email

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
