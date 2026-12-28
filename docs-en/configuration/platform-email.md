# Platform email

Platform SMTP is separate from workspace delivery providers. Configure it for platform messages such as invitations and password recovery where supported.

Set these variables in the API and worker environments:

| Variable | Example or purpose |
| --- | --- |
| `FLENOQ_SYSTEM_SMTP_HOST` | `smtp.example.com` |
| `FLENOQ_SYSTEM_SMTP_PORT` | `587` |
| `FLENOQ_SYSTEM_SMTP_TLS` | `starttls` or `implicit` |
| `FLENOQ_SYSTEM_SMTP_FROM` | `system@example.com` |
| `FLENOQ_SYSTEM_SMTP_USERNAME` | Optional SMTP username |
| `FLENOQ_SYSTEM_SMTP_PASSWORD` | SMTP password, from a secret manager |

Use a trusted TLS endpoint and configure the public HTTPS origin for links. Do not put credentials in Git or logs. Restart the processes after changing environment settings. Verify delivery in a safe test environment before enabling real recipients.
