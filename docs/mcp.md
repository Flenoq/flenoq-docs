# Conectar un cliente MCP

Configura el cliente con la URL `https://<tu-dominio>/mcp` y la opción OAuth
automática. No necesitas una API key. El cliente descubre el servidor de
autorización, abre el navegador y solicita consentimiento para un workspace.
Inicia sesión con tu cuenta local u OIDC y revisa el cliente, el callback y
los permisos antes de autorizar.

El acceso se limita a ese workspace y a los permisos actuales de tu cuenta.
En **Conexiones MCP** puedes revocarlo. Para cambiar de workspace, inicia una
nueva autorización.

## Configuración del operador

El cliente debe soportar Streamable HTTP, OAuth de cliente público, PKCE S256
y registro dinámico. Los callbacks HTTP de loopback están permitidos. Para un
cliente alojado, añade su callback HTTPS exacto a
`FLENOQ_MCP_HOSTED_REDIRECTS` en la API (varios valores separados por espacios).
No se permiten query strings ni fragmentos en los callbacks. No se admiten
clientes confidenciales ni documentos remotos de identificación de cliente.

Las herramientas permiten consultar mensajes y gestionar recursos del workspace
según el consentimiento y los permisos efectivos. Las operaciones de escritura
requieren autorización específica; el envío remoto solo aparece con el permiso
`messages:send`. Los cambios de configuración requieren los permisos del
recurso correspondiente. Los clientes locales pueden deshabilitar escrituras
y envíos independientemente.

Mantén TLS y evita registrar tokens, códigos y parámetros OAuth en el proxy.
Tras actualizar, aplica las migraciones de sistema y workspace y reaplica
los privilegios de ejecución.

## Cronología de contactos

La herramienta `flenoq_contacts_timeline` acepta `id`, `limit` (1–200)
y `cursor`. Repite la llamada con `next_cursor` hasta que esté vacío.
Una página puede no contener entradas y aun así tener continuación.
Las pertenencias a segmentos son snapshots actuales, no un historial de
transiciones. Las fuentes visibles dependen de los permisos efectivos.
