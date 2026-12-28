# Build an MJML template

In the console you can create the template with blocks, without writing MJML. The CLI still accepts the same source. Keep MJML in a file and use variables for personalized content. Versions are immutable.

Save this as `welcome.mjml`:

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

Review the preview, then send using the version ID returned by the API:

```sh
flenoq messages send --to recipient@example.com --template-version VERSION_UUID --var Name=Ana --idempotency-key welcome-001
```

For shared components, see [template blocks](../cli/plantillas.md).
