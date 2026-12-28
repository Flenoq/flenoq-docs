# Templates and blocks

![Concept diagram: Template version → Block version → Content](../assets/concepts/content.svg)

A template combines a subject and MJML or HTML content with variables. Each saved version is immutable: a send can reference it without changing when the template is edited.

A block is a reusable MJML fragment identified by key and version. The reference pins the version; saving another does not automatically update existing templates. Variable names are case-sensitive.

**Shared workflow:** [create and validate content](../guides/mjml.md).

**Tools:** [Web app](../console/content.md) · [CLI](../cli/plantillas.md).

## Related concepts

- [Templates](templates-only.md)
- [Blocks](blocks.md)
