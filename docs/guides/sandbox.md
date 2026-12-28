# Probar sin entregar correo externo

**Objetivo:** verificar el flujo de admisión y procesamiento sin enviar correo a personas.

**Concepto:** [proveedores y entrega](../product/delivery.md).

1. Decide si necesitas el proveedor interno de tipo test o un servidor SMTP de captura aislado. El primero acepta sin llamadas externas; el segundo permite inspeccionar el correo capturado y debe impedir el relay.
2. Configura el proveedor en el workspace. Para SMTP, valida host, TLS y credenciales sin exponer secretos.
3. Selecciona ese proveedor para el envío o verifica cuidadosamente el predeterminado. No asumas que una ruta real es segura.
4. Envía un mensaje de prueba y revisa su estado. Si usas captura SMTP, comprueba también el buzón de captura.

El modo de retención es distinto: deja mensajes retenidos para revisión y no los libera al desactivarlo.

**Cómo hacerlo:** [Webapp](../console/first-send.md) · [CLI](../cli/mensajes.md).
