# Identidad y OIDC

Las cuentas locales funcionan sin proveedor OIDC. Para habilitar acceso externo, registra un cliente con Authorization Code y PKCE S256. Su URI de retorno debe ser el origen público exacto seguido de `/auth/callback`.

El propietario de la instalación puede gestionar OIDC en **Configuración de instancia** (`/settings/instance`). También se puede configurar el entorno de la API:

| Variable | Uso |
| --- | --- |
| `FLENOQ_OIDC_ISSUER` | URL HTTPS del issuer |
| `FLENOQ_OIDC_CLIENT_ID` | ID del cliente registrado |
| `FLENOQ_OIDC_CLIENT_SECRET` | Secreto solo para clientes confidenciales |
| `FLENOQ_OIDC_REDIRECT` | URL exacta de retorno |

La configuración del entorno tiene prioridad y es de solo lectura en el dashboard. Guarda secretos fuera del repositorio y conserva la cuenta local del propietario para recuperación.

Para vincular una cuenta local existente, inicia sesión localmente, selecciona **Vincular cuenta OIDC** y confirma ambas identidades. Compartir email no vincula cuentas automáticamente. Los permisos siguen limitados a las membresías internas.
