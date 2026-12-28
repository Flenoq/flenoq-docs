# Docker Compose

El entorno Compose del repositorio está destinado a evaluación local, no a producción. Incluye PostgreSQL, API, worker, dashboard, proxy TLS, Keycloak y Mailpit.

## Arranque

Clona los repositorios [server](https://github.com/Flenoq/flenoq-server) y [dashboard](https://github.com/Flenoq/flenoq-dashboard) uno junto al otro. Instala Docker con Compose, Python 3, OpenSSL y curl. Desde el repositorio del servidor:

```sh
./ops/dev/up.sh
./ops/dev/compose.sh ps
```

Abre https://flenoq.localhost:8443. En una instalación vacía, recupera el token de inicialización de un solo uso desde los logs protegidos de API e introdúcelo en el formulario local. Crea el propietario y el tenant; crear un workspace es opcional. No compartas el token ni los logs.

El certificado local está firmado por una CA de desarrollo en `.dev/certs`. Confía en ella solo en una máquina de desarrollo si es necesario. Mailpit está disponible en http://localhost:8025.

## Detener

```sh
./ops/dev/compose.sh stop
```

Los datos locales se conservan. No uses credenciales, certificados ni el modo de desarrollo de Keycloak en producción.
