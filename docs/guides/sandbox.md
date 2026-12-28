# Usar un proveedor de pruebas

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
