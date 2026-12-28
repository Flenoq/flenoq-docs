# Proveedores y entrega

![Diagrama conceptual: Workspace → Proveedor → Entrega](../assets/concepts/delivery.svg)

Un proveedor define una ruta de salida del workspace. Puede ser SMTP, un servicio de email o el proveedor interno de pruebas. Un envío puede seleccionar una ruta explícita o usar la predeterminada según la operación.

El proveedor interno acepta sin llamar a un servidor externo. Un SMTP de captura es distinto: requiere un servicio aislado sin relay. El modo de retención del workspace es independiente y retiene mensajes para revisión.

La aceptación en cola no confirma entrega. Los estados de procesamiento, los eventos de entrega y los resultados desconocidos deben interpretarse por separado.

**Flujos comunes:** [primer envío](../guides/first-email.md) · [pruebas](../guides/sandbox.md) · [operaciones](../guides/operations.md).

**Herramientas:** [Webapp](../console/first-send.md) · [CLI](../cli/mensajes.md).

## Conceptos relacionados

- [Proveedores](providers.md)
- [Estados de entrega](delivery-states.md)
