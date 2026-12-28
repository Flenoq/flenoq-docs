# Use a sandbox provider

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
