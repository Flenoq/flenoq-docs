# Providers

A provider defines an outbound route for a workspace. The worker processes queued messages; a send can select a route explicitly or use the purpose or default configuration.

## Delivery routes

![Route selection, worker, SMTP, internal testing and external APIs](../assets/concepts/provider-routing.svg)

SMTP delivers to the configured server. The internal test provider accepts without sending externally: it is not an SMTP server or mailbox capture. To inspect SMTP messages, configure an isolated capture relay with no internet delivery as an SMTP provider.

## Provider catalog

### SMTP

Sends through the configured server using TLS. Supports optional authentication, connection checks and rate limits. Configure host, port, sender and TLS mode.

### Test / SMTP relay

The internal test type accepts messages without sending them. To capture and inspect mail, configure SMTP against an isolated test relay without external delivery. These are distinct mechanisms.

### Amazon SES <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Coming soon" data-tooltip="Coming soon" title="Coming soon"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Native integration with AWS region and credentials. Includes sending and SES event configuration.

### Mailgun <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Coming soon" data-tooltip="Coming soon" title="Coming soon"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Native integration with a domain and API credential. Includes sending and event verification.

### Postmark <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Coming soon" data-tooltip="Coming soon" title="Coming soon"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Native integration with a server token. Includes sending and event ingestion.

### SendGrid <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Coming soon" data-tooltip="Coming soon" title="Coming soon"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Native integration with an API key. Includes sending and signed event verification.

### SparkPost <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Coming soon" data-tooltip="Coming soon" title="Coming soon"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Native integration with an API key. Includes sending and event ingestion.

### Mailjet <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Coming soon" data-tooltip="Coming soon" title="Coming soon"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Native integration with API credentials. Includes sending and event ingestion.

Native features describe code present in the server; they are marked coming soon, not guaranteed publicly available. Queue acceptance does not confirm delivery. See [Delivery states](delivery-states.md).
