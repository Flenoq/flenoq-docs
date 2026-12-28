# Configurar una notificación transaccional

**Objetivo:** ofrecer a una aplicación una clave estable para enviar contenido versionado.

**Concepto:** [notificaciones transaccionales](../product/notifications.md).

1. Prepara y valida una [plantilla](mjml.md) con asunto y variables.
2. Crea una definición con una clave estable y asóciala a una versión concreta. Revisa las variables obligatorias y actívala.
3. Entrega la clave y el contrato de variables a la aplicación. Esta envía mediante la API con la clave, valores e idempotencia.
4. Consulta el historial por notificación. Para cambiar el contenido futuro, asocia explícitamente otra versión.

**Cómo hacerlo:** [Webapp](../console/notifications.md) · [CLI](../cli/plantillas.md) · [API](../api.md).
