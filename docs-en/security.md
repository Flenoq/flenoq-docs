# Security

Flenoq separates identity, permissions and technical credentials. Every operation
must be authorized for the tenant, workspace and permission. Never include real
secrets in examples or logs.

Local two-factor authentication uses TOTP and recovery codes. Invitations and
password recovery use platform SMTP, separate from workspace providers.
Tracking requires the applicable policies and consent; an observed open does not
prove human readership. Destructive retention requires preview, confirmation
and delay.
