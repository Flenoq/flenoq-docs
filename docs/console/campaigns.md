# Campañas y automatizaciones

[Guía común](../guides/campaigns.md) · [Conceptos](../product/campaigns.md) · [CLI](../cli/campanas.md)

## Campañas

En **Marketing → Campañas**, crea un borrador con una lista de consentimiento, una versión de plantilla y un proveedor. Puedes añadir un segmento, exclusiones y una fuente externa. Introduce la zona horaria IANA y, si programas el envío, una fecha RFC3339 con offset.

Usa **Previsualizar audiencia** para revisar coincidencias y elegibilidad. Guarda antes de enviar una prueba de la versión guardada. Después puedes programar el borrador y consultar su informe. Las acciones de pausar, reanudar o cancelar dependen del estado.

El seguimiento requiere consentimiento y la versión web debe habilitarse en Entregabilidad. Revisa la [configuración de entrega](operations.md) antes de activar estas opciones.

## Automatizaciones

Abre **Flujos → Automatizaciones** y crea un flujo con el editor. Revisa su versión antes de activarlo. Desde **Ejecuciones** puedes consultar el nodo y el estado de cada ejecución, abrir su detalle y cancelar las que lo permitan.

Los cambios y las acciones requieren permisos del workspace. No confundas las ejecuciones de flujos con el historial de mensajes.
