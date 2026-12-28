# Plantillas y bloques

![Diagrama conceptual: Versión plantilla → Versión bloque → Contenido](../assets/concepts/content.svg)

Una plantilla combina asunto y contenido MJML o HTML con variables. Cada versión guardada es inmutable: un envío puede referirse a ella sin cambiar al editar la plantilla.

Un bloque es un fragmento MJML reutilizable, identificado por clave y versión. La referencia fija la versión; guardar otra no actualiza automáticamente las plantillas existentes. Los nombres de variables distinguen mayúsculas.

**Flujo común:** [crear y validar contenido](../guides/mjml.md).

**Herramientas:** [Webapp](../console/content.md) · [CLI](../cli/plantillas.md).

## Conceptos relacionados

- [Plantillas](templates-only.md)
- [Bloques](blocks.md)
