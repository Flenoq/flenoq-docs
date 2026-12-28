# Notificaciones transaccionales

Una notificación es una clave estable, por ejemplo `welcome`, unida a una versión concreta de plantilla. La aplicación envía con esa clave y los valores de las variables; no hace falta pegar el UUID de la versión.

Transactional es el catálogo: qué puede enviar la aplicación y si la clave está activa. Messages es el historial de lo que salió.

## Flujo en la consola

1. Crea o edita la plantilla. Si el asunto o el cuerpo usan `{{.Name}}`, esa variable forma parte del envío. Los nombres distinguen mayúsculas: `Name` no es `name`.
2. Abre Notificaciones transaccionales, crea la clave y elige la plantilla por nombre. La consola detecta las variables y las deja en la definición.
3. Copia la clave o el ejemplo de API. La aplicación envía con `POST .../messages`, `notification_id` y `variables`. En la consola puedes probar esa clave y abrir sus mensajes.

El envío de producción no se hace desde la consola. El envío manual en Messages sirve para pruebas o un caso puntual.

La aceptación del mensaje no confirma la entrega. Consulta el estado en el historial de Mensajes. Desde una definición, **Mensajes** abre ese historial filtrado por la clave.

Los comandos equivalentes están en [plantillas y notificaciones](../cli/plantillas.md).
