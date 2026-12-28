# Identity and OIDC

Local accounts work without an OIDC provider. To enable external sign-in, register a client with your provider using Authorization Code and PKCE S256. Set its redirect URI to the exact public origin followed by `/auth/callback`.

The installation owner can manage OIDC in **Instance settings** (`/settings/instance`). Alternatively, configure the API environment:

| Variable | Purpose |
| --- | --- |
| `FLENOQ_OIDC_ISSUER` | HTTPS issuer URL |
| `FLENOQ_OIDC_CLIENT_ID` | Registered client ID |
| `FLENOQ_OIDC_CLIENT_SECRET` | Secret for confidential clients only |
| `FLENOQ_OIDC_REDIRECT` | Exact callback URL |

Environment configuration takes precedence and is read-only in the dashboard. Store secrets outside source control. Keep the local owner account for recovery.

To link an existing local account, sign in locally, select **Link OIDC account**, and confirm both identities. Matching email addresses do not automatically link accounts. Permissions remain scoped to internal memberships.
