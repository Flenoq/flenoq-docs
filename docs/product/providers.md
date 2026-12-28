# Proveedores

Un proveedor define la ruta de salida de un workspace. El worker procesa los mensajes en cola; la selección puede ser explícita o usar la configuración por propósito o predeterminada.

## Rutas de entrega

![Selección de ruta, worker, SMTP, prueba interna y APIs externas](../assets/concepts/provider-routing.svg)

SMTP entrega al servidor configurado. El proveedor interno de prueba acepta sin enviar al exterior: no es un servidor SMTP ni captura un buzón. Para inspeccionar mensajes por SMTP, utiliza un relay de captura aislado sin salida a Internet y configúralo como SMTP.

## Catálogo de proveedores

### SMTP

Envío al servidor configurado mediante TLS. Permite autenticación opcional, prueba de conexión y límite de tasa. Configura host, puerto, remitente y modo TLS.

### Test / SMTP relay

El tipo interno test acepta mensajes sin enviarlos. Para capturar y visualizar correos, configura SMTP contra un relay de pruebas aislado sin entrega externa. Son mecanismos distintos.

### Amazon SES <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Próximamente" data-tooltip="Próximamente" title="Próximamente"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Integración nativa con región y credenciales AWS. Incluye envío y configuración de eventos SES.

### Mailgun <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Próximamente" data-tooltip="Próximamente" title="Próximamente"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Integración nativa con dominio y credencial de API. Incluye envío y verificación de eventos.

### Postmark <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Próximamente" data-tooltip="Próximamente" title="Próximamente"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Integración nativa con token de servidor. Incluye envío y recepción de eventos.

### SendGrid <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Próximamente" data-tooltip="Próximamente" title="Próximamente"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Integración nativa con API key. Incluye envío y verificación de eventos firmados.

### SparkPost <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Próximamente" data-tooltip="Próximamente" title="Próximamente"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Integración nativa con API key. Incluye envío y recepción de eventos.

### Mailjet <span class="status-badge status-soon" tabindex="0" role="img" aria-label="Próximamente" data-tooltip="Próximamente" title="Próximamente"><svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4l-5.6 5.6a2.1 2.1 0 0 0 3 3l5.6-5.6a5 5 0 0 0 6.4-6.4l-3.1 3.1-3-3z"/></svg></span>

Integración nativa con credenciales de API. Incluye envío y recepción de eventos.

Las funciones de integraciones nativas describen código presente en el servidor; se marcan como próximas, no como disponibilidad pública garantizada. La aceptación en cola no confirma la entrega. Consulta [Estados de entrega](delivery-states.md).
