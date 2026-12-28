# Recetas de la CLI


## Enviar el primer email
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

## Usar un proveedor de pruebas
El tipo `test` acepta el envío dentro de Flenoq y no entrega el correo a ningún servidor:

```sh
flenoq config email-providers add -t test --name Capture --from sender@example.com --limit 10
```

También puedes apuntar un SMTP a un servicio de captura como Mailpit configurado sin retransmisión externa.

```sh
flenoq config email-providers add -t smtp --name Sandbox --host mailpit.example.com --port 587 --tls starttls --auth none --from sender@example.com --limit 10
flenoq config email-providers list
```

Configura TLS y la confianza del certificado en el servicio de captura. Sustituye el host y puerto por los de tu servicio.

```sh
printf '%s' '{"to":"recipient@example.com","subject":"Sandbox","html":"<p>Test</p>"}' | flenoq messages send --provider Sandbox --idempotency-key sandbox-001
```

Consulta el servicio de captura para ver el email. Un proveedor desconocido o ambiguo se rechaza; no se usa el de producción como alternativa. El modo de retención del workspace, si está activado, sigue aplicándose.

## Crear una plantilla MJML
La CLI acepta el código fuente MJML. Guarda el MJML en un archivo y usa variables para personalizar el contenido. Las versiones son inmutables.

Guarda esto como `welcome.mjml`:

```xml
<mjml>
  <mj-body>
    <mj-section><mj-column>
      <mj-text>Hello {{.Name}}</mj-text>
    </mj-column></mj-section>
  </mj-body>
</mjml>
```

```sh
flenoq templates create --name Welcome --subject 'Hello {{.Name}}' --mjml-file welcome.mjml
flenoq templates list
flenoq templates render TEMPLATE_UUID --var Name=Ana --html-out preview.html
```

Revisa la vista previa y envía con el ID de versión devuelto por la API:

```sh
flenoq messages send --to recipient@example.com --template-version VERSION_UUID --var Name=Ana --idempotency-key welcome-001
```

Para componentes compartidos, consulta los [bloques de plantilla](../cli/plantillas.md).

## Importar contactos de forma segura
Prepara un CSV con columnas `email` y `profile_json`. Escapa el JSON según las reglas de CSV. No incluyas contactos sin una base válida para su tratamiento.

```sh
flenoq contacts validate < contacts.csv
flenoq contacts import --idempotency-key import-001 < contacts.csv
flenoq contacts list
```

La validación no escribe datos. Cada lote admite hasta 1.000 filas y 1 MiB. La importación no cambia las suscripciones; registra el consentimiento por separado. Reutiliza la clave al reintentar una operación incierta, no para otro archivo.

Consulta [contactos y segmentos](../cli/contactos.md) para suscripciones y paginación.
