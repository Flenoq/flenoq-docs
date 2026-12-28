# Ciclo de contribución

## 1. Definir el cambio

Busca issues y conversaciones existentes. Describe el problema, el comportamiento esperado y los criterios de aceptación. Consulta cambios arquitectónicos o de seguridad antes de implementarlos.

## 2. Implementar y validar

Sigue el `AGENTS.md` del repositorio. Añade pruebas de comportamiento, autorización y fallos cuando corresponda. Actualiza OpenAPI y documentación si cambia el contrato público. No comitees credenciales.

## 3. Revisar

Abre un PR contra `main` con motivación, alcance, pruebas e issue relacionada. Explica migraciones, riesgos de compatibilidad y reversión. Resuelve comentarios y espera CI, incluidos los controles de seguridad configurados.

## 4. Integrar

Integra tras la revisión y las comprobaciones correctas. Elimina la rama corta y verifica trunk. Un merge no equivale a una release pública ni autoriza despliegues en producción.

## Aprobación de mantenedores

El merge requiere una aprobación de `@Flenoq/maintainers` mediante CODEOWNERS. Los nuevos commits descartan aprobaciones anteriores. El equipo puede omitir la regla de aprobación al integrar mediante PR, para no bloquear el trabajo del único mantenedor. Para contribuciones externas, revisa y aprueba antes de integrar; el bypass del equipo también permite omitir esa aprobación. El PR y los checks obligatorios siguen aplicándose.
