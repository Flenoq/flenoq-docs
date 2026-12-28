# Templates

A template combines a subject, MJML or HTML content and variables. Saved versions are immutable and can be referenced by sends or notifications.

![Content → Saved version → Send](../assets/concepts/templates-only.svg)

## How it works

Prepare the subject and body. Use consistent variable names and preview representative values before saving. MJML structures the email layout.

## Considerations

An edit creates another version; sends referencing the previous one do not change. Check compilation and layout before linking a version to a notification.

[Practical guide](../guides/mjml.md)
