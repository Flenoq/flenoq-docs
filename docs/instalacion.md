# Instalación

## Elegir un despliegue

Para Kubernetes, utiliza el chart Helm de Flenoq. El chart no aprovisiona PostgreSQL ni certificados TLS. Para desarrollo local, el repositorio del servidor ofrece un entorno Docker Compose independiente; no es un despliegue de producción.

## Antes de instalar

- Prepara PostgreSQL y roles separados para migraciones, API, worker y aprovisionamiento.
- Proporciona un origen HTTPS y terminación TLS para el dashboard. El dashboard redirige las rutas de API y autenticación al servicio interno.
- Guarda credenciales y claves de cifrado en tu gestor de secretos. Referencia Secrets existentes en el chart; no incluyas secretos en los valores Helm.
- Planifica copias coordinadas de la base de sistema, las bases de workspace y las claves de cifrado.

## Validar y desplegar

Desde el repositorio Helm, valida el chart antes de instalar:

```sh
helm lint charts/flenoq
helm template demo charts/flenoq --set ingress.enabled=true
```

Configura la URL pública, el host de ingress y los Secrets existentes para tu entorno. Aplica las migraciones y permisos del sistema antes de iniciar los servicios. Para actualizaciones, migra también los workspaces existentes. Revisa los valores del chart y las instrucciones de la versión antes de instalar; los comandos anteriores solo validan y renderizan.

Consulta [operación y recuperación](operations.md) y [seguridad](seguridad.md). Para conectar una instalación existente, usa la [guía de CLI](cli/index.md).
