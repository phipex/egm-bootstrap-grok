# Publicar el plugin

Este archivo es la lista de envío. Publicar el repositorio o enviarlo al marketplace es un paso aparte y no forma parte del empaquetado local.

## Antes de enviar

- El repositorio Git es público.
- [LICENSE](../LICENSE) es Apache-2.0 y [NOTICE](../NOTICE) viaja con el árbol.
- [README.md](../README.md) explica el uso y la instalación local.
- [PRIVACY.md](../PRIVACY.md) explica que el plugin no recoge datos por su cuenta.
- `.cursor-plugin/plugin.json` tiene `name` en kebab-case, `version` semántica y `description`.
- No hay campo `author` hasta que quien mantiene el proyecto indique el nombre que debe aparecer.
- Las rutas del manifiesto son relativas. Este paquete no fija rutas: Grok Build descubre `skills/` y `agents/`.
- `python scripts/check_package.py` termina en cero.
- El plugin se probó en local: agente principal, `/egm-bootstrap` sobre `examples/tiny-tree`, contratos con citas `[archivo:símbolo]`.
- El plugin es gratuito. No incluye secretos ni variables de credenciales.

## Dónde enviar

El marketplace de Grok Build revisa plugins con manifiesto `.cursor-plugin/plugin.json` en un repositorio Git público. El envío se hace desde la página de publicación del marketplace, con el enlace del repositorio.

Apache-2.0 es una licencia permisiva admitida para ese tipo de envío.
