# Crear una plantilla MJML

En la consola puedes crear la plantilla con bloques, sin escribir MJML. La CLI sigue aceptando el mismo código fuente. Guarda el MJML en un archivo y usa variables para personalizar el contenido. Las versiones son inmutables.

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
