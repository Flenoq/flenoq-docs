# Releases y versiones

Una release es una publicación deliberada y autorizada de una revisión probada, no cada merge a `main`. Aún no hay un calendario público fijo.

## Selección de versión

Usa [Semantic Versioning](https://semver.org/) como convención: `MAJOR.MINOR.PATCH`. Patch corrige defectos compatibles, minor añade funcionalidad compatible y major indica cambios públicos incompatibles. En `0.x` la API aún no es estable; documenta explícitamente las incompatibilidades. Una candidata puede usar `1.2.0-rc.1`; los tags Git pueden llevar prefijo `v`.

## Lista de release

1. Selecciona un commit correcto de `main` y revisa los cambios desde el tag anterior.
2. Comprueba pruebas, análisis de seguridad, artefactos y compatibilidad entre repositorios afectados. Revisa migraciones, backups e instrucciones de actualización.
3. Prepara notas con cambios, incompatibilidades y pasos de actualización. Alinea versiones de artefactos cuando sea necesario; los repositorios pueden versionarse independientemente.
4. Obtén autorización explícita antes de crear una release, publicar paquetes o imágenes, o desplegar.
5. Etiqueta el commit aprobado y publica artefactos verificados y notas. Comprueba descargas y registra el resultado.

## Correcciones y mantenimiento

Corrige primero en trunk. Si una versión anterior con soporte necesita una corrección crítica, se puede crear una rama temporal desde su tag y aplicar la corrección probada mediante cherry-pick. No desarrolles funcionalidades en ramas de release. Acuerda versiones soportadas y calendario antes de prometer mantenimiento.

## Lecturas adicionales

[Releases de parche de Kubernetes](https://kubernetes.io/releases/patch-releases/) ilustra una política de ramas mantenidas; Flenoq no ha adoptado su calendario.
