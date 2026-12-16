# egm-bootstrap para Grok Build

Porte independiente de las skills `egm-bootstrap` y `egm-drift-report` del plugin [Elephant-Goldfish Model](https://github.com/google/elephant-goldfish-model) para [Grok Build](https://docs.grok.com/build/agents-window/reference/plugins). Este repositorio no es un proyecto de Google ni está afiliado a quienes mantienen el plugin de origen.

Estado: experimental, versión 0.1.0, sin publicar.

## Qué hace

`egm-bootstrap` recorre un directorio y escribe contratos Markdown:

- **Peanuts.** Contrato de un directorio que contiene código. Secciones: Overview, Interface, Invariants, Side Effects y Verification.
- **Hay.** Blueprint del directorio raíz, con los límites de los subdirectorios, invariantes globales y efectos globales.
- **Blueprint intermedio.** Directorio sin código propio que agrupa contratos hijos.

Cada afirmación de interfaz, invariante o efecto cita `[archivo:símbolo]` leído en el código, o `None`. La skill no genera código de producto y no hace commits.

`egm-drift-report` compara contratos o diseños con el código y escribe `{YYYY-MM-DD}_DRIFT_REPORT.md`. Solo lista diferencias. No edita código ni documentos. Al terminar bootstrap, el agente pregunta si quieres ese informe sobre los contratos que acaba de escribir.

## Cómo se reparte el trabajo

Invoca la skill en el agente principal. Grok Build permite que ese agente y sus hijos directos lancen subagentes. Un nieto no puede lanzar más.

1. Con 5 directorios podados o menos, el agente principal escribe los contratos y puede lanzar scouts de solo lectura.
2. Con más de 5, lanza como máximo 5 workers en el mismo checkout. Cada worker escribe solo su partición y lanza scouts.
3. Si un worker no puede lanzar scouts, detiene ese subárbol y lo devuelve como incompleto. No lee el código en su propio contexto para rellenar el contrato.
4. Con más de 15 directorios, el agente pide permiso antes de lanzar workers.

Los workers comparten el checkout. Las particiones no se solapan, así que los contratos se pueden reunir sin unir worktrees.

## Instalación local

El manifiesto está en `.cursor-plugin/plugin.json`. Grok Build descubre `skills/` y `agents/` desde la raíz de este repositorio.

Abre esta carpeta en Grok Build e instala el plugin desde aquí. Si el anfitrión pide una ruta, usa la raíz del repositorio. Después aparecen `/egm-bootstrap` y `/egm-drift-report`.

Las dos skills tienen `disable-model-invocation: true`. El agente no las aplica solo: hay que invocarlas por nombre.

## Uso

En el agente principal:

```text
/egm-bootstrap path=examples/tiny-tree
```

Entradas:

- `path` (obligatoria): directorio raíz a documentar.
- `target_filename` (opcional): nombre del contrato. Por defecto `README.md`.

`is_worker` y `sub_tree_root` son internas. Las usa el worker.

Para el ejemplo, revisa que los contratos citen símbolos que existen en `examples/tiny-tree`, como `greet` y `normalize`. Ese árbol tiene menos de 5 directorios, así que no ejercita el reparto en workers.

Otro directorio:

```text
/egm-drift-report path=docs/designs
```

## Privacidad y licencia

El plugin no envía datos a un servidor propio. Ver [PRIVACY.md](PRIVACY.md).

Apache License 2.0. Ver [LICENSE](LICENSE) y [NOTICE](NOTICE).

La lista para un envío futuro al marketplace está en [docs/publishing.md](docs/publishing.md). Este árbol no crea el remoto ni envía el plugin.
