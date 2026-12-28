# Kubernetes

Use the [Flenoq Helm chart](https://github.com/Flenoq/flenoq-helm). Helm 3, a Kubernetes cluster, PostgreSQL and TLS termination are required. The chart does not provision PostgreSQL or certificates.

## Prepare

Configure the public HTTPS URL and ingress host consistently. Create the required API and worker Secrets in the target namespace using your secret manager. The worker needs a restricted provisioning connection; the API must not have database creation privileges. Supply encryption keys to both processes. Do not put secrets in Helm values: releases retain values.

Apply system migrations and grants using the server's migration and SQL tooling before starting the services. On upgrades, migrate existing workspaces as well. See [Operations](../operations.md).

## Validate and install

From the chart repository, validate the chart:

```sh
helm lint charts/flenoq
helm template demo charts/flenoq --set ingress.enabled=true
```

These commands do not deploy anything. Prepare a non-secret values file with the public URL, ingress and existing Secret references according to `charts/flenoq/values.yaml`. Then install into your chosen namespace:

```sh
helm upgrade --install flenoq charts/flenoq -n flenoq --create-namespace -f values.local.yaml
kubectl get pods,svc,ingress -n flenoq
```

The public ingress targets the dashboard only. The worker does not need an ingress. Verify your CNI enforces NetworkPolicy and plan backups before enabling traffic.
