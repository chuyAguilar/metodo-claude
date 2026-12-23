# CLAUDE.md — instrucciones para Claude Code en metodo-claude

Este repo **es** el método: el plugin `metodo` con la skill `iniciar-proyecto` y sus plantillas. Aquí no se aplica el método completo. Solo se usan sus piezas de registro (`CLAUDE.md`, `docs/BACKLOG.md`, `docs/DECISIONS.md`), sin agentes, sin hooks y sin specs. El método se prueba en un proyecto aparte, el sandbox (§4).

## 1. Al arrancar

1. Lee completo este archivo y `docs/BACKLOG.md` (primero su índice).
2. Si el cambio toca una plantilla, lee la plantilla **y** la parte de `SKILL.md` que la nombra, antes de editar.
3. `docs/DECISIONS.md` por sección: el índice y solo el ADR que haga falta.

## 2. Qué hay y dónde

| Ruta | Qué es |
| --- | --- |
| `plugins/metodo/skills/iniciar-proyecto/SKILL.md` | El procedimiento: paso 0, marcadores, etapas 1-3 |
| `plugins/metodo/skills/iniciar-proyecto/plantillas/` | Lo que se copia a cada proyecto. Es la fuente: se edita aquí, nunca en un proyecto que ya lo usa |
| `plugins/metodo/skills/retomar/SKILL.md` | La skill `/metodo:retomar`: no se copia, la usa cada proyecto desde el plugin (ADR-002 · El resumen para retomar vive en el plugin, no en las plantillas) |
| `plugins/metodo/skills/actualizar-metodo/SKILL.md` | La skill `/metodo:actualizar-metodo`: elige cuándo pausar, actualiza el plugin y guía al autor por `actualizar-proyecto` y de vuelta al trabajo (ADR-005 · Actualizar el método a mitad del trabajo con una pausa guiada) |
| `plugins/metodo/skills/checkpoint/SKILL.md` | La skill `/metodo:checkpoint`: marca con un tag cada avance presentado y resume lo nuevo desde el último (ADR-006 · Cada avance presentado queda como un tag de git) |
| `plugins/metodo/skills/actualizar-proyecto/SKILL.md` | La skill `/metodo:actualizar-proyecto`. Su §5 es **la lista de cambios de plantillas, versión por versión**: lleva a los proyectos ya montados lo que cambió (ADR-003 · Los cambios llegan a los proyectos ya montados con una skill que trae su lista) |
| `plugins/metodo/.claude-plugin/plugin.json` y `.claude-plugin/marketplace.json` | Manifiestos; solo `plugin.json` lleva `version` |
| `README.md` | Guía de instalación para el equipo (Windows) |
| `CLAUDE.md`, `docs/` | El registro de cómo evoluciona el método. No se distribuyen: el plugin solo lleva `plugins/metodo/` |

**En vivo.** En BigDaddy, `~/.claude/skills/iniciar-proyecto`, `~/.claude/skills/retomar`, `~/.claude/skills/actualizar-proyecto`, `~/.claude/skills/actualizar-metodo` y `~/.claude/skills/checkpoint` son symlinks a las skills de este repo (el plugin no está instalado ahí; los comandos van sin el prefijo `metodo:`). Lo que se guarda aquí lo usa **de inmediato** cualquier sesión que corra esas skills, aunque no esté commiteado. Una skill nueva del plugin necesita su symlink para usarse en BigDaddy. No dejes una plantilla a medio editar entre sesiones.

## 3. El flujo de un cambio

1. **Anotar.** Si el cambio no se hace ahora, va a `docs/BACKLOG.md` en ese momento. Si se hace ahora y es una decisión de diseño del método (una regla nueva, quitar un paso, cambiar un papel), se propone como ADR.
2. **Proponer.** Qué archivos cambian y qué dirá cada uno, en una línea. El autor dice «autorizado».
3. **Editar** la plantilla y, en el mismo cambio, todo lo que la nombra (§5). **Si cambia una plantilla, en el mismo commit va su entrada en §5 de `actualizar-proyecto/SKILL.md`**, bajo la versión que se va a entregar: archivo del proyecto y etapa, dónde, el texto exacto y una huella que aparezca en la plantilla. Sin esa entrada, el cambio no llega a ningún proyecto ya montado.
4. **Verificar** (§4).
5. **Versionar** (ADR-001 · Cómo se versiona el plugin). El equipo solo recibe un cambio cuando sube `version`, y vive **solo** en `plugins/metodo/.claude-plugin/plugin.json`: la entrada de `marketplace.json` no la lleva. Se sube cuando el autor decide entregar al equipo, no en cada commit; varios commits pueden ir en una versión. Semver: parche para redacción, menor para una regla o plantilla nueva, mayor si un proyecto ya montado tiene que migrar. Al cerrar una tarea que tocó `plugins/metodo/` sin subir la versión, Claude lo dice: «hay cambios sin entregar desde la X.Y.Z».
6. **Commit y push.** Claude hace el commit y el `git push` a `main` al terminar cada cambio verificado, sin pedir autorización: el autor la dio de forma permanente el 2026-12-21. Título en español, imperativo y corto, con la línea `Co-Authored-By` del modelo de la sesión; `git add` solo con lo del cambio. En el reporte dice el commit y lo que se subió. Nunca `--force`, `--amend` sobre lo ya subido ni reescribir el historial. (Distinto de las plantillas, donde el autor hace los commits sin coautor: §5.)

## 4. Verificación

Antes de dar un cambio por terminado, y reportar cada número:

```bash
timeout 120 python3 -m unittest discover -s plugins/metodo/skills/iniciar-proyecto/plantillas/hooks -p "test_*.py"
timeout 60 claude plugin validate .
```

- Que cada `{{MARCADOR}}` usado en `plantillas/` esté en la tabla de marcadores de `SKILL.md`, y al revés.
- Que ninguna línea de `plantillas/` ni de `SKILL.md` pase de 2 000 caracteres.
- Que cada huella de §5 de `actualizar-proyecto/SKILL.md` esté en su plantilla (hoy, con un script suelto; va a B3 · La coherencia entre SKILL.md y plantillas se revisa a mano).
- Si el cambio toca `actualizar-proyecto`, probarla sobre un clon desechable de un proyecto montado (`git clone --depth 1`, sin remoto, con un `.venv` para sus hooks), primero sin escritura.
- **Sandbox** (`~/Dev/metodo-sandbox`, desechable): si el cambio altera lo que se genera en un proyecto, se corre ahí `iniciar-proyecto` (o la etapa afectada) y se revisa lo generado. El sandbox no se commitea a este repo.

## 5. Reglas

- **Una sola fuente.** Una regla vive en un solo archivo. Si una plantilla nueva entra o sale, cambian en el mismo cambio: la tabla de su etapa en `SKILL.md`, la tabla «Una sola fuente por cosa» si aplica, y la descripción del plugin en los manifiestos si cambia lo que monta.
- **Plantilla ≠ este repo.** Las reglas de las plantillas son para los proyectos que las usan; aquí mandan las de este archivo (por ejemplo, quién hace los commits). No copies a la raíz `.claude/agents/`, `.claude/settings.json` ni hooks.
- **Alcance.** Lo que convendría y no se pidió va al BACKLOG, no al cambio.
- **Los nombres.** Toda entrada del BACKLOG o ADR se nombra con número y título: «B1 · La versión no sube con los cambios».
- **Idioma.** Español para personas, también los commits. Los identificadores, como estén.
