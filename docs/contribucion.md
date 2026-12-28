# Contribución

Para editar esta documentación, consulta las instrucciones de desarrollo del README del repositorio. Usa Markdown y enlaces relativos entre páginas. No incluyas credenciales reales.

## Desarrollo local

Clona los repositorios del servidor y dashboard uno junto al otro. Instala Go (consulta `go.mod`), Bun (consulta `package.json` del dashboard), Docker Compose, Python 3, OpenSSL y curl.

## Ejecutar en local

Desde el repositorio del servidor:

```sh
./ops/dev/up.sh
./ops/dev/compose.sh ps
```

Para desarrollar sin OIDC, inicia con `FLENOQ_DEV_LOCAL_ONLY=1 ./ops/dev/up.sh`. Esto no borra datos existentes. Consulta el README del servidor para el asistente inicial y la demo.

## Ejecutar pruebas

```sh
go test ./...
```

Ejecuta las comprobaciones del dashboard desde su repositorio. Mantén privadas las credenciales y certificados generados en `.dev`. Detén el entorno con `./ops/dev/compose.sh stop`; no elimines volúmenes salvo que quieras borrar datos locales.
