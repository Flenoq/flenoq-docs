# Notificaciones

Una notificación define un contrato estable entre una aplicación y el contenido de un mensaje. Se identifica por una clave y referencia una versión concreta de plantilla con sus variables.

![Clave → Versión de plantilla → Mensaje](../assets/concepts/notifications.svg)

## Cómo funciona

La aplicación envía la clave y los valores requeridos. Por ejemplo, `welcome` puede recibir el nombre del usuario. Mantén nombres y mayúsculas de variables coherentes.

## Consideraciones

Crear otra versión de plantilla no cambia la notificación existente. Vincula explícitamente la nueva versión y revisa el historial. Una solicitud aceptada no garantiza entrega.

[Guía práctica](../guides/notifications.md)
