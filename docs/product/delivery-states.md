# Estados de entrega

Flenoq distingue el estado de procesamiento del mensaje del resultado de entrega observado. **Aceptado no significa entregado.**

![Estados de procesamiento y resultados de entrega separados](../assets/concepts/delivery-states.svg)

## Procesamiento

| Estado | Significado |
| --- | --- |
| `queued` | El mensaje está en cola para procesarse. |
| `held` | Está retenido para revisión. |
| `processing` | El worker está intentando enviarlo. |
| `accepted` | El proveedor aceptó el mensaje; no confirma llegada al destinatario. |
| `failed` | El intento falló. Revisa el código de fallo y si admite reintento. |
| `unknown` | No se pudo confirmar el resultado. Revisa antes de reenviar para evitar duplicados. |

Los fallos temporales pueden volver a la cola con espera entre intentos. El diagrama resume rutas posibles, no todas las transiciones.

## Resultado de entrega

`unobserved` indica que no hay resultado observado. Los eventos del proveedor pueden registrar `delivered`, `rejected`, `hard_bounce` o `complaint`. Una entrega observada tampoco demuestra que una persona leyó el mensaje.

La disponibilidad de eventos depende del proveedor y su configuración. El proveedor interno de pruebas no confirma entrega externa. Consulta [Proveedores](providers.md).
