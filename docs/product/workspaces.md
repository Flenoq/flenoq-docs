# Workspaces

![Instancia con tenants y workspaces delimitados](../assets/concepts/organization.svg)

## ¿Cuántos workspaces necesito?

**Un solo workspace es suficiente.** No necesitas crear varios. Cada workspace pertenece a un tenant y aísla los datos y la configuración de correo en su propia base de datos.

Puedes añadir workspaces cuando quieras separar aplicaciones, proyectos o unidades de negocio dentro del mismo tenant. Por ejemplo, una aplicación de facturación y otra de soporte pueden usar workspaces distintos sin desplegar otra instancia de Flenoq.

## Acceso

Los permisos y las claves técnicas se limitan a los ámbitos autorizados. Cambiar de workspace no concede acceso al otro. Un workspace no requiere un servidor PostgreSQL independiente.

[Tenants](tenants.md) · [Workspaces](workspaces.md)
