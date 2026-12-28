# Primer inicio

Para una instalación nueva, aplica migraciones y permisos de sistema, configura el origen HTTPS público y las claves de cifrado, e inicia API y worker. Consulta [Instalación](../instalacion/index.md).

1. Abre el dashboard en el origen público configurado.
2. Recupera `bootstrap_token` de los logs protegidos de API. Introdúcelo solo en el formulario inicial; no compartas los logs ni el token.
3. Crea el propietario local de la instalación y completa la sesión inicial.
4. Crea el primer tenant. El workspace es opcional en este momento.

Una instancia inicializada no puede reinicializarse. Conserva la cuenta local del propietario para recuperación y protege la base y el anillo de claves con copias coordinadas.
