# Design templates and blocks

[Shared guide](../guides/mjml.md) · [Concepts](../product/templates.md) · [CLI](../cli/plantillas.md)

Open **Content → Templates** to create or edit a template. Each save creates a version; existing sends do not change retroactively.

## Visual editor

1. Enter a name and subject.
2. Drag components from the library onto the canvas or click to insert them. Use sections and columns to structure content.
3. Select a component to edit its properties. Edit text on the canvas. Move, duplicate or delete elements as needed.
4. Review the **Preview** at desktop or mobile width. Enter values for any variables used by the content.
5. Choose **Save version**. Switch to **Code** to edit the source; MJML is validated during compilation.

The visual editor supports keyboard interaction: Alt + arrows moves selected elements; Ctrl or ⌘ + Z undoes and Ctrl or ⌘ + S saves. If MJML cannot be represented visually, retain the code rather than forcing conversion.

## Reuse blocks

In **Content → Blocks**, save a fragment with a key. Insert it into a template from the saved-block library. The reference pins a version: after editing a block, review which version to insert in future templates.

Legacy HTML templates are edited as source. See the [MJML guide](../guides/mjml.md).
