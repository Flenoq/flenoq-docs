# Enviar el primer email

**Objetivo:** admitir un mensaje y comprobar su estado sin confundir aceptación con entrega.

**Conceptos:** [workspaces](../product/workspaces.md), [proveedores y entrega](../product/delivery.md).

1. Elige el workspace y comprueba que puedes gestionar proveedores y enviar mensajes.
2. Configura una ruta de salida. Para evitar entrega externa, usa un [proveedor de pruebas](sandbox.md).
3. Comprueba el proveedor predeterminado o selecciona uno explícitamente cuando el envío lo permita.
4. Prepara destinatario, asunto y contenido. Envía con una clave de idempotencia para poder repetir la misma solicitud sin duplicarla.
5. Consulta el mensaje y revisa su estado. Si falla, revisa el código antes de reintentar; un resultado desconocido requiere comprobar la entrega.

**Cómo hacerlo:** [Webapp](../console/first-send.md) · [CLI](../cli/mensajes.md).
