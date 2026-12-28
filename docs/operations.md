# Operación y recuperación

## Límites del despliegue

Expón el origen del dashboard por HTTPS. El dashboard redirige las peticiones API al servicio interno; el worker se conecta a PostgreSQL. No expongas un ingress independiente para la API por defecto.

Usa roles PostgreSQL separados para migraciones, API, worker y aprovisionamiento. La API no debe crear bases ni roles. El aprovisionamiento requiere una conexión de mantenimiento restringida al mismo clúster.

## Actualizaciones

1. Revisa las migraciones y realiza una copia de seguridad verificada.
2. Planifica una ventana de mantenimiento y detén tráfico o trabajos según corresponda.
3. Migra el sistema con el rol de migración y cada workspace con el comando administrativo `migrate-workspace ID --confirm`.
4. Verifica los estados antes de reactivar el tráfico. Si falla una migración, corrige la causa y reintenta; no uses binarios antiguos con un esquema posterior.

## Recuperación

Respalda de forma coordinada la base de sistema, cada base de workspace y el llavero externo de cifrado. Conserva de forma segura el inventario de roles y permisos. Restaura en un clúster aislado, verifica migraciones y conexiones restringidas y prueba un envío en un entorno de pruebas antes de habilitar tráfico. No restaures sobre producción sin aprobación.

## Rotación de claves

Distribuye las claves antigua y nueva a todos los procesos antes de seleccionar la nueva clave activa. Reescribe y verifica las referencias antes de retirar claves antiguas. Si falla la rotación, conserva las claves anteriores.
