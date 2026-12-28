# Bloques

Un bloque es un fragmento MJML reutilizable identificado por una clave y una versión. Sirve para compartir partes del diseño entre plantillas.

![Bloque versionado → Referencia → Plantilla](../assets/concepts/blocks.svg)

## Cómo funciona

Por ejemplo, un pie de correo puede mantenerse como bloque y referenciarse desde varias plantillas. La referencia fija la versión elegida.

## Consideraciones

Guardar una nueva versión no actualiza las referencias existentes. Revisa cada plantilla y valida su vista previa al cambiar la referencia.

[Guía práctica](../guides/mjml.md)
