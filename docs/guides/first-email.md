# Enviar el primer email

Necesitas una cuenta con acceso a un workspace y un servicio SMTP de salida. Usa primero un proveedor de pruebas si no quieres entregar correo real.

## 1. Seleccionar un workspace

```sh
flenoq login --headless --url https://mail.example.com --scopes "providers:read providers:manage messages:read messages:send"
flenoq use-context Acme Production
flenoq context view
```

Tu cuenta necesita permisos para gestionar proveedores y enviar mensajes. Solicita los scopes correspondientes al autorizar el cliente.

## 2. Configurar y probar un proveedor

```sh
flenoq config email-providers add -t smtp --name Production --host smtp.example.com --port 587 --tls starttls --auth none --from sender@example.com --limit 10
flenoq config email-providers list
flenoq config email-providers test PROVIDER_UUID
```

Sustituye el host y remitente de ejemplo. Para SMTP autenticado, usa la entrada segura descrita en la [referencia de proveedores](../cli/mensajes.md).

## 3. Enviar y consultar

```sh
printf '%s' '{"to":"recipient@example.com","subject":"Hello","html":"<p>Hello from Flenoq</p>","provider":"Production"}' | flenoq messages send --idempotency-key first-email-001
flenoq messages list
flenoq messages get MESSAGE_UUID
```

La aceptación en cola no confirma la entrega. Consulta el estado; si falló, el detalle incluye `failure_code` y el código SMTP cuando exista. Un operador con `messages:send` puede reencolar ese mensaje con `flenoq messages retry MESSAGE_UUID`. Reutiliza la misma clave de idempotencia si debes repetir la misma solicitud de admisión.
