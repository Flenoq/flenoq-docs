# Transactional notifications

A notification defines a stable contract between an application and message content. It has a key and references a specific template version and its variables.

![Key → Template version → Message](../assets/concepts/notifications.svg)

## How it works

The application sends the key and required values. For example, `welcome` might receive a user name. Keep variable names and case consistent.

## Considerations

Creating a new template version does not change an existing notification. Explicitly link the new version and inspect history. Acceptance does not guarantee delivery.

[Practical guide](../guides/notifications.md)
