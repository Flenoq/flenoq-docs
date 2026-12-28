# Importar contactos de forma segura

**Objetivo:** incorporar perfiles sin conceder suscripciones implícitas.

**Concepto:** [contactos, listas y segmentos](../product/audience.md).

1. Prepara un CSV con `email` y `profile_json`. Escapa el JSON según las reglas de CSV. Cada lote admite hasta 1.000 filas y 1 MiB.
2. Valida sin escribir datos. Revisa errores y duplicados y corrige el archivo.
3. Importa el lote validado. Si el resultado es incierto, reutiliza la misma clave de idempotencia para el mismo archivo cuando la interfaz lo permita.
4. Comprueba los perfiles importados. Registra las suscripciones por separado, con una fuente de consentimiento válida.

**Cómo hacerlo:** [Webapp](../console/audience.md) · [CLI](../cli/contactos.md).
