# Notificaciones y mensajes

[Guía común](../guides/notifications.md) · [Conceptos](../product/notifications.md) · [CLI](../cli/plantillas.md)

Una notificación define qué puede enviar una aplicación. Un mensaje es una instancia del envío. Mantén separados el catálogo y el historial.

## Crear una definición

1. Crea y guarda una [plantilla](content.md) con su asunto y variables.
2. Abre **Notificaciones → Transaccionales** y crea una definición.
3. Introduce una clave estable, como `welcome`, y selecciona la plantilla. La clave empieza por una letra minúscula y admite letras minúsculas, números, guion y guion bajo.
4. Revisa las variables detectadas y añade las obligatorias adicionales si procede. Los nombres distinguen mayúsculas.
5. Guarda la definición activa. Puedes copiar la clave o el ejemplo de API desde su detalle.

La definición referencia una versión concreta de plantilla. Si guardas otra versión, edita la definición para asociarla explícitamente. La clave no cambia al editarla.

## Enviar y comprobar

La aplicación envía por API con `notification_id` y `variables`. Usa **Probar** para un envío puntual desde la consola o **Mensajes** para abrir el historial filtrado por esa clave.

En **Mensajes**, filtra por estado u origen. La búsqueda de texto se aplica a la página cargada. Abre un registro para ver destinatario, asunto, proveedor, fecha y estado de entrega observado.

Un mensaje fallido se puede reencolar con el permiso correspondiente. Un resultado desconocido no se reintenta: comprueba la entrega antes de decidir una acción externa. Consulta la [referencia API](../api.md) para integrar el envío.
