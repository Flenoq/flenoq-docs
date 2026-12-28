# Plantillas y bloques

[Guía común](../guides/mjml.md) · [Conceptos](../product/templates.md) · [Webapp](../console/content.md)

Solicita `templates:read` o `templates:write` según la operación. Las versiones
son inmutables: actualizar crea una nueva versión. Prefiere MJML para email
responsive.

```sh
flenoq templates create --name Welcome --subject 'Hola {{.Name}}' --mjml-file welcome.mjml
flenoq templates list
flenoq templates get TEMPLATE_UUID
flenoq templates update TEMPLATE_UUID --name Welcome --subject 'Hola {{.Name}}' --mjml-file welcome.mjml
flenoq templates render TEMPLATE_UUID --var Name=Ana --html-out preview.html
```

## Bloques reutilizables

```sh
flenoq blocks put header --mjml-file header.mjml
flenoq blocks list
flenoq blocks get header --version 1
```

Dentro del cuerpo de la plantilla referencia una versión fija:

```xml
<mjml><mj-body>
  <flenoq-block name="header" version="1" />
  <mj-section><mj-column><mj-text>Hola {{.Name}}</mj-text></mj-column></mj-section>
</mj-body></mjml>
```

Las notificaciones vinculan una clave con una versión de plantilla:

```sh
flenoq notifications list
flenoq notifications get welcome
flenoq messages send --to recipient@example.com --notification welcome   --var Name=Ana --idempotency-key notification-001
```

`notifications put KEY` lee la configuración JSON desde stdin. Usa
`--translations-file` al crear o actualizar plantillas con traducciones;
`--locale` selecciona el idioma al renderizar o enviar.
