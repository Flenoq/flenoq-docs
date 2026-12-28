# Blocks

A block is a reusable MJML fragment identified by a key and version. It shares parts of a design across templates.

![Versioned block → Reference → Template](../assets/concepts/blocks.svg)

## How it works

For example, a footer can be maintained as a block and referenced by several templates. The reference pins the selected version.

## Considerations

Saving a new version does not update existing references. Review each template and validate its preview when changing the reference.

[Practical guide](../guides/mjml.md)
