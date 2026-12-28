# Correo de plataforma

SMTP de plataforma es independiente de los proveedores de envío de cada workspace. Configúralo para mensajes de plataforma, como invitaciones y recuperación de contraseña cuando estén disponibles.

Define estas variables en el entorno de API y worker:

| Variable | Ejemplo o uso |
| --- | --- |
| `FLENOQ_SYSTEM_SMTP_HOST` | `smtp.example.com` |
| `FLENOQ_SYSTEM_SMTP_PORT` | `587` |
| `FLENOQ_SYSTEM_SMTP_TLS` | `starttls` o `implicit` |
| `FLENOQ_SYSTEM_SMTP_FROM` | `system@example.com` |
| `FLENOQ_SYSTEM_SMTP_USERNAME` | Usuario SMTP opcional |
| `FLENOQ_SYSTEM_SMTP_PASSWORD` | Contraseña desde un gestor de secretos |

Usa un endpoint TLS de confianza y configura el origen HTTPS público para los enlaces. No guardes credenciales en Git ni logs. Reinicia los procesos tras cambiar el entorno. Verifica la entrega en un entorno de pruebas antes de habilitar destinatarios reales.
