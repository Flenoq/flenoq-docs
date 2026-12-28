# Providers and messages

[Shared guide](../guides/first-email.md) · [Concepts](../product/delivery.md) · [Web app](../console/first-send.md)

## Configure an outbound provider

Use `providers:manage` to change providers and `providers:read` to inspect them.
SMTP requires explicit or implicit TLS.

```sh
flenoq config email-providers add -t smtp --name Production   --host smtp.example.com --port 587 --tls starttls --auth none   --from sender@example.com --limit 10
flenoq config email-providers list
flenoq config email-providers test PROVIDER_UUID
```

For basic authentication use `--auth basic --auth-username USER --auth-password-stdin`
and supply the password through stdin from a secret manager.
SES, Mailgun, Postmark, SendGrid, SparkPost and Mailjet adapters are also
available; parameters depend on the type. The `test` type accepts the send
without delivering mail:

```sh
flenoq config email-providers add -t test --name Capture --from sender@example.com --limit 10
```

## Send

Request `messages:send`. Reuse the idempotency key when retrying the same
request. Queue acceptance does not confirm delivery.

```sh
flenoq messages send --to recipient@example.com --template-version VERSION_UUID   --var Name=Ana --idempotency-key welcome-001
flenoq messages list
flenoq messages list --notification welcome
flenoq messages list --origin transactional
flenoq messages get MESSAGE_UUID
flenoq messages retry MESSAGE_UUID
```

If the message failed, the detail includes `failure_code` and, when SMTP
rejected the attempt, `smtp_code`. It does not include the server's raw reply.
`messages retry` requeues a `failed` message and does not resend an `unknown`
outcome. It requires `messages:send`.

Select a sandbox without changing the default provider:

```sh
flenoq messages send --provider "SMTP Sandbox" --idempotency-key sandbox-001 < message.json
```

JSON accepts `to`, `subject` and `html`, or `template_version_id` and
`variables`. It also accepts `provider`. A missing or ambiguous selected
provider is rejected without falling back to production. Normal SMTP can
deliver real mail: configure Mailpit or another sandbox without relay to
capture messages. External capture is not internal holding. Workspace hold
mode still applies if enabled.
