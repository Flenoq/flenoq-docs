# Seguridad

Flenoq separa identidad, permisos y credenciales técnicas. Cada operación debe autorizarse por tenant, workspace y permiso.

No incluyas secretos reales en ejemplos ni registros. Las guías de configuración OIDC y recuperación se ampliarán con procedimientos verificados.

## Controles operativos

El segundo factor local utiliza TOTP y códigos de recuperación de un uso.
Las invitaciones y la recuperación de contraseñas usan el SMTP de plataforma,
separado de los proveedores de cada workspace. El operador puede configurar
plantillas de texto de sistema; los enlaces se generan desde el origen HTTPS
de la instalación.

Los datos de seguimiento e identificación web requieren las políticas y el
consentimiento correspondientes. Una apertura observada no prueba lectura
humana. La retención destructiva requiere vista previa, confirmación y demora;
la ejecución es explícita. Los registros diagnósticos no muestran cuerpos,
direcciones ni secretos.
