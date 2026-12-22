# DECISIONS.md — metodo-claude

Registro de decisiones de diseño del método y de este repo (ADR). **Aditivo**: un ADR nunca se reescribe. Si una decisión se reemplaza, el ADR viejo cambia su estado a *superseded por ADR-MMM* y se añade el nuevo.

Formato: `ADR-NNN · Título · Fecha · Estado` seguido de **Contexto → Decisión → Consecuencias**.

Estados posibles: `propuesto` · `aceptado` · `superseded por ADR-MMM`

**Índice** (un ADR por línea; quien añade un ADR o cambia un estado actualiza esta lista):

- ADR-001 · Cómo se versiona el plugin · 2026-12-08 · aceptado
- ADR-002 · El resumen para retomar vive en el plugin, no en las plantillas · 2026-12-21 · aceptado

---

## ADR-001 · Cómo se versiona el plugin · 2026-12-08 · aceptado

**Contexto.** Los dos manifiestos tenían `"version": "1.0.0"` desde la publicación, y `2153aac Pide número con título al nombrar metas y fases` cambió una plantilla sin subirla (B1 · La versión no sube con los cambios). Según la documentación de Claude Code (*plugins/host-marketplace*, *plugins/loading*), un plugin instalado solo se reemplaza cuando su versión calculada cambia; con una `version` fija, `claude plugin update` responde «already at the latest version» y el equipo se queda con la copia vieja. La misma documentación pide no poner `version` en `plugin.json` y en la entrada del marketplace a la vez: gana `plugin.json` sin avisar. Las dos salidas que admite son subir la versión en cada entrega u omitirla para que la versión sea el SHA del commit. Además, Claude hace push tras cada commit autorizado en este repo (`CLAUDE.md` §3).

**Decisión.** `version` vive solo en `plugins/metodo/.claude-plugin/plugin.json`, con semver, y se sube a mano cuando el autor decide entregar al equipo. La entrada de `.claude-plugin/marketplace.json` no lleva `version`. La primera versión con esta regla es `1.1.0`.

**Alternativa descartada.** Omitir `version` (versión = SHA): no se olvida nunca, pero cada commit subido llegaría al equipo en su siguiente actualización, incluidos los intermedios, y la versión que ve el equipo es un hash ilegible.

**Consecuencias.** El autor controla qué recibe el equipo y puede juntar varios commits en una versión; las versiones se pueden nombrar en un aviso («ya está la 1.1.0»). El riesgo de olvidar la subida sigue: lo cubren `CLAUDE.md` §3 paso 5 (Claude avisa de cambios sin entregar) y, cuando exista, el script de B3 · La coherencia entre SKILL.md y plantillas se revisa a mano. El README §9 actualiza con `claude plugin marketplace update metodo-claude` seguido de `claude plugin update metodo@metodo-claude`, porque refrescar el marketplace solo no reemplaza el plugin instalado.

## ADR-002 · El resumen para retomar vive en el plugin, no en las plantillas · 2026-12-21 · aceptado

**Contexto.** El autor salta entre proyectos y, al volver a uno, no recuerda qué estaba pasando ni qué seguía. El estado ya está escrito (`memory.md`, el spec activo, el BACKLOG, git), pero hay que leer cuatro fuentes y cruzarlas. Las plantillas se copian una vez a cada proyecto y no reciben mejoras (B5 · Las reglas nuevas no llegan a los proyectos ya montados). La dirección no tiene la herramienta `Skill`; se verificó el 2026-12-21 que una skill que el autor escribe como `/nombre` corre igual en una sesión `--agent` sin `Skill` (`claude -p --agent`, agente con solo `Read, Glob, Grep`).

**Decisión.** Una skill del plugin, `plugins/metodo/skills/retomar/` (`/metodo:retomar`), de solo lectura, que resume el proyecto actual en unas 15 líneas: ahora, lo último, lo que sigue, lo que espera del autor y lo que no cuadra entre las fuentes. No se copia a los proyectos. Sirve también en proyectos sin el método, con git y el README. Es la única skill que la dirección corre, y solo cuando el autor la escribe.

**Alternativas descartadas.** Un script sin IA: instantáneo y gratis, pero solo copia secciones fijas y no detecta que `memory.md` quedó atrás de git. Una plantilla por proyecto: cada mejora habría que copiarla a mano (B5). El panorama de todos los proyectos a la vez queda en B8 · Un panorama de todos los proyectos a la vez.

**Consecuencias.** Gasta tokens en cada uso. Se actualiza con la versión del plugin, sin tocar los proyectos. Su utilidad depende de que `memory.md` y `tasks.md` estén al día; cuando no lo están, lo dice en «Ojo» en lugar de ocultarlo (probado en SegmentadorDicom el 2026-12-21: detectó que `memory.md` daba la fase 82.9 sin commit cuando ya estaba en git).
