# Connect an MCP client

Configure the client with `https://<your-domain>/mcp` and automatic OAuth.
The client discovers authorization, opens the browser and requests consent for
a workspace. Sign in locally or with OIDC and review the client, callback and
permissions. No API key is required.

Access is limited to the workspace and your current permissions. Revoke access
in **MCP Connections**. To change workspace, authorize again.

## Operator configuration

The client must support Streamable HTTP, public OAuth clients, PKCE S256 and
dynamic registration. Loopback HTTP callbacks are allowed. For hosted clients,
add exact HTTPS callbacks to `FLENOQ_MCP_HOSTED_REDIRECTS`, separated by spaces.
Query strings and fragments are not allowed. Do not log tokens or OAuth codes.

Tools require the relevant permissions. Message sending requires
`messages:send`. Apply system and workspace migrations and runtime grants after
upgrades.

## Contact timelines

`flenoq_contacts_timeline` accepts `id`, `limit` (1–200) and `cursor`.
Repeat with `next_cursor` until empty, even if a page has no items.
Segment memberships are current snapshots, not a transition history.
