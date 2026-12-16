# Cómo contribuir

Las contribuciones se aceptan bajo la Apache License, Version 2.0. Ver [LICENSE](LICENSE).

## Idioma

- Skills, agentes, nombres, comentarios y claves van en inglés.
- La documentación para personas va en español.

## Qué enviar

- Un cambio con un solo propósito.
- Sin secretos, tokens, credenciales ni datos personales reales.
- Sin copiar el resto del plugin Elephant-Goldfish Model. Este repositorio porta `egm-bootstrap` y `egm-drift-report`.

## Antes de abrir un cambio

Ejecuta:

```sh
python scripts/check_package.py
```

El comprobador revisa el manifiesto, el frontmatter, el tamaño de cada `SKILL.md`, los enlaces a `references/` y el esquema JSON del worker.
