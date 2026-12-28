# Instalación

Elige cómo ejecutar Flenoq según tu entorno. La API y el worker son procesos del mismo backend; el dashboard proporciona el punto de entrada público.

## Flenoq Cloud

**Próximamente.** Flenoq Cloud está previsto como opción de alojamiento gestionado. Todavía no está disponible.

Cloud busca reducir el trabajo de infraestructura: el servicio gestionaría el alojamiento, las actualizaciones y el mantenimiento operativo para que los equipos se centren en enviar email. También facilitaría empezar sin operar PostgreSQL o Kubernetes por cuenta propia. Los límites y precios del servicio se anunciarán cuando estén disponibles.

## Autoalojamiento

![Ilustración de servidores conectados y una base de datos protegida](../assets/installation/self-hosting.svg)

Una instalación autoalojada puede servir a varios tenants y workspaces sin cuotas comerciales. Planifica la capacidad de PostgreSQL, las copias de seguridad y los controles de acceso. Flenoq utiliza una base de sistema y una base por workspace, no un servidor PostgreSQL por workspace.

En producción, proporciona HTTPS, PostgreSQL, roles de base de datos restringidos y un anillo de claves de cifrado externo. Mantén los secretos fuera del código. El dashboard actúa como proxy de la API y de autenticación; no expongas la API interna por defecto.

## Métodos de instalación

- [Docker Compose](docker-compose.md): ejecuta el entorno local de contenedores para evaluación.
- [Kubernetes](kubernetes.md): despliega con el chart Helm de Flenoq.
