# Kubernetes

Utiliza el [chart Helm de Flenoq](https://github.com/Flenoq/flenoq-helm). Necesitas Helm 3, un clúster Kubernetes, PostgreSQL y terminación TLS. El chart no aprovisiona PostgreSQL ni certificados.

## Preparación

Configura de forma coherente la URL pública HTTPS y el host del ingress. Crea los Secrets de API y worker en el namespace de destino mediante tu gestor de secretos. El worker necesita una conexión de aprovisionamiento restringida; la API no debe crear bases de datos. Proporciona claves de cifrado a ambos procesos. No incluyas secretos en los valores Helm: los releases los conservan.

Aplica migraciones y permisos de sistema con las herramientas del servidor antes de iniciar los servicios. Al actualizar, migra también los workspaces existentes. Consulta [Operación](../operations.md).

## Validar e instalar

Desde el repositorio del chart:

```sh
helm lint charts/flenoq
helm template demo charts/flenoq --set ingress.enabled=true
```

Estos comandos no despliegan nada. Prepara un archivo de valores sin secretos con la URL pública, ingress y referencias a Secrets existentes según `charts/flenoq/values.yaml`. Después instala en el namespace elegido:

```sh
helm upgrade --install flenoq charts/flenoq -n flenoq --create-namespace -f values.local.yaml
kubectl get pods,svc,ingress -n flenoq
```

El ingress público apunta solo al dashboard. El worker no necesita ingress. Comprueba que el CNI aplica NetworkPolicy y planifica las copias antes de habilitar tráfico.
