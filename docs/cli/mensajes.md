# Proveedores y mensajes

[Guía común](../guides/first-email.md) · [Conceptos](../product/delivery.md) · [Webapp](../console/first-send.md)

## Configurar una salida

Solicita `providers:manage` para modificar proveedores y `providers:read`
para consultarlos. SMTP requiere TLS explícito o implícito.

```sh
flenoq config email-providers add -t smtp --name Production   --host smtp.example.com --port 587 --tls starttls --auth none   --from sender@example.com --limit 10
flenoq config email-providers list
flenoq config email-providers test PROVIDER_UUID
```

Para autenticación básica usa `--auth basic --auth-username USER --auth-password-stdin`
y suministra la contraseña por entrada estándar desde un gestor de secretos.
También hay adaptadores para SES, Mailgun, Postmark, SendGrid, SparkPost y Mailjet;
sus parámetros dependen del tipo. El tipo `test` acepta el envío sin entregar
el correo:

```sh
flenoq config email-providers add -t test --name Capture --from sender@example.com --limit 10
```

## Enviar

Solicita `messages:send`. Mantén la misma clave de idempotencia al reintentar
la misma solicitud. La aceptación en cola no confirma la entrega.

```sh
flenoq messages send --to recipient@example.com --template-version VERSION_UUID   --var Name=Ana --idempotency-key welcome-001
flenoq messages list
flenoq messages list --notification welcome
flenoq messages list --origin transactional
flenoq messages get MESSAGE_UUID
flenoq messages retry MESSAGE_UUID
```

Si el mensaje falló, el detalle incluye `failure_code` y, cuando el rechazo
vino de SMTP, `smtp_code`. No incluye la respuesta literal del servidor.
`messages retry` reencola un mensaje `failed`; no reenvía un resultado
`unknown`. Requiere `messages:send`.

Para seleccionar un sandbox sin modificar el proveedor predeterminado:

```sh
flenoq messages send --provider "SMTP Sandbox" --idempotency-key sandbox-001 < message.json
```

El JSON puede incluir `to`, `subject` y `html`, o `template_version_id` y
`variables`. También admite `provider`. Si falta o es ambiguo el proveedor
solicitado, se rechaza la petición sin usar producción. Un SMTP normal puede
entregar correo real: configura Mailpit u otro sandbox sin relay para capturar
mensajes. La captura externa no equivale a retención interna. Si el modo de
retención del workspace está activo, sigue aplicándose.
