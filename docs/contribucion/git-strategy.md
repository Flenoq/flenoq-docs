# Estrategia Git

Flenoq utiliza **Trunk-Based Development**. Cada repositorio tiene una rama de integración, `main`. No hay una rama `develop` permanente ni ramas por entorno.

## Ramas de corta duración

1. Parte de la última versión de `main`.
2. Crea una rama acotada como `fix/123-smtp-timeout`, `feat/124-workspace-filter` o `docs/125-installation`.
3. Mantén pequeño el cambio, sincroniza con `main` y abre un PR pronto.
4. Integra tras la revisión y las comprobaciones correctas. Elimina la rama después.

Intenta integrar a diario cuando sea viable. Divide trabajos grandes en incrementos compatibles; usa feature flags solo si están implementados. No sustituyas la integración por ramas largas.

## Commits y revisión

Usa mensajes claros en imperativo, por ejemplo `fix: handle SMTP timeout` o `docs: explain workspace isolation`. Se prefiere squash para PR acotados. No fuerces ramas compartidas ni omitas comprobaciones fallidas. Corrige o revierte pronto un cambio que rompa trunk mediante un PR revisado.

Consulta [Trunk Based Development](https://trunkbaseddevelopment.com/).
