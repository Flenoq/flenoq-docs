# Acceso y contextos

[Conceptos](../product/workspaces.md) · [Webapp](../console/index.md)

## Inicio de sesión

```sh
flenoq login --url https://mail.example.com
flenoq login --url https://mail.example.com --scopes 'messages:read messages:send templates:read'
```

El navegador solicita consentimiento OAuth con PKCE. Por defecto se solicitan
permisos de lectura. Para descubrir contextos por nombre con una cuenta local,
usa `login --headless`. El login de navegador/OIDC todavía no ofrece el mismo
descubrimiento de todos los contextos.

```sh
flenoq login --headless --url https://mail.example.com
flenoq tenant list
flenoq workspace list
flenoq use-context Acme Production
flenoq context view
flenoq context view -o json
```

`use-context Acme` selecciona solo el tenant y elimina el workspace
predeterminado, sin revocar credenciales. `-t` y `-w` sobrescriben el contexto
solo para una invocación:

```sh
flenoq -t Acme -w Staging messages list
flenoq tenant list -o json
flenoq -t Acme workspace list
```

Los nombres de tenant son únicos en la instalación y los de workspace dentro
del tenant. La selección de un workspace nuevo puede solicitar consentimiento.

## Perfiles y configuración inicial

```sh
flenoq profile list
flenoq profile use default
flenoq workspace create --tenant Acme --name Staging
flenoq logout
```

Para una instalación nueva, `flenoq setup --url https://mail.example.com --email owner@example.com --tenant Acme`
solicita el token de arranque y la contraseña de forma interactiva. El workspace
inicial es opcional (`--workspace Production`) y su creación es asíncrona.

En instalaciones con CA privada configura `FLENOQ_CA_FILE` con la ruta al
certificado de la CA. No desactives la verificación TLS.
