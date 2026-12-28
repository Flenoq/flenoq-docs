# Templates and blocks

[Shared guide](../guides/mjml.md) · [Concepts](../product/templates.md) · [Web app](../console/content.md)

Request `templates:read` or `templates:write` as appropriate. Versions are
immutable: updating creates a new version. Prefer MJML for responsive email.

```sh
flenoq templates create --name Welcome --subject 'Hello {{.Name}}' --mjml-file welcome.mjml
flenoq templates list
flenoq templates get TEMPLATE_UUID
flenoq templates update TEMPLATE_UUID --name Welcome --subject 'Hello {{.Name}}' --mjml-file welcome.mjml
flenoq templates render TEMPLATE_UUID --var Name=Ana --html-out preview.html
```

## Reusable blocks

```sh
flenoq blocks put header --mjml-file header.mjml
flenoq blocks list
flenoq blocks get header --version 1
```

Reference a pinned version inside the template body:

```xml
<mjml><mj-body>
  <flenoq-block name="header" version="1" />
  <mj-section><mj-column><mj-text>Hello {{.Name}}</mj-text></mj-column></mj-section>
</mj-body></mjml>
```

Notifications bind a key to a template version:

```sh
flenoq notifications list
flenoq notifications get welcome
flenoq messages send --to recipient@example.com --notification welcome   --var Name=Ana --idempotency-key notification-001
```

`notifications put KEY` reads JSON from stdin. Use `--translations-file` when
creating or updating translated templates; `--locale` selects the language
when rendering or sending.
