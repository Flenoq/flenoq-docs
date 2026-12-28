# Primer envío desde la consola

[Guía común](../guides/first-email.md) · [Conceptos](../product/delivery.md) · [CLI](../cli/mensajes.md)

**Requisitos:** acceso al workspace y permisos para gestionar proveedores y enviar mensajes. Un proveedor SMTP o de API real puede entregar correo al destinatario.

1. Selecciona el workspace y abre **Configuración → Proveedores de salida**.
2. Añade un **Relay SMTP de pruebas** si quieres verificar el flujo sin entregar correo externo. Para entrega real, elige el proveedor correspondiente e introduce su configuración.
3. Prueba la conexión del borrador antes de guardar. Comprueba qué proveedor está marcado como predeterminado.
4. Abre **Notificaciones → Mensajes** y elige **Enviar mensaje**. Completa destinatario y contenido, o selecciona una plantilla o notificación y rellena sus variables.
5. Envía y abre el registro en el historial. Revisa el estado y, si falla, el código de error.

Al añadir el proveedor, indica el nombre, remitente y límite por segundo. Para un proveedor real, completa las credenciales y opciones solicitadas por su tipo. El formulario solo permite guardar después de una prueba de conexión correcta. No compartas secretos en capturas o tickets.

La aceptación no confirma entrega. El proveedor de pruebas interno no envía correo externo. El **Modo de pruebas** de Avanzado es distinto: retiene mensajes para revisión.

Para envíos recurrentes de una aplicación, crea una [notificación transaccional](notifications.md) y envíala por API.
