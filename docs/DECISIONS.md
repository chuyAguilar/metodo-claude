# DECISIONS.md — metodo-claude

Registro de decisiones de diseño del método y de este repo (ADR). **Aditivo**: un ADR nunca se reescribe. Si una decisión se reemplaza, el ADR viejo cambia su estado a *superseded por ADR-MMM* y se añade el nuevo.

Formato: `ADR-NNN · Título · Fecha · Estado` seguido de **Contexto → Decisión → Consecuencias**.

Estados posibles: `propuesto` · `aceptado` · `superseded por ADR-MMM`

**Índice** (un ADR por línea; quien añade un ADR o cambia un estado actualiza esta lista):

- ADR-001 · Cómo se versiona el plugin · 2026-12-08 · aceptado
- ADR-002 · El resumen para retomar vive en el plugin, no en las plantillas · 2026-12-21 · aceptado
- ADR-003 · Los cambios llegan a los proyectos ya montados con una skill que trae su lista · 2026-12-21 · aceptado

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

## ADR-003 · Los cambios llegan a los proyectos ya montados con una skill que trae su lista · 2026-12-21 · aceptado

**Contexto.** `iniciar-proyecto` copia las plantillas una vez; desde entonces son del proyecto, con sus marcadores llenos y reglas propias (SegmentadorDicom renombró «Los nombres» como «Al hablar con el autor»). Las reglas nuevas no llegaban (B5 · Las reglas nuevas no llegan a los proyectos ya montados). Recopiar las plantillas pisaría lo propio, y comparar hashes solo sirve para archivos que nadie tocó. Se verificó el 2026-12-21 que Claude Code no deja a una skill leer fuera de las carpetas de trabajo de la sesión, ni siquiera de su propia carpeta, ni con `Read` ni con la inyección `!`: solo su propio texto le llega siempre.

**Decisión.** Una skill del plugin, `/metodo:actualizar-proyecto` (`disable-model-invocation: true`), que lleva dentro, en su §5, la lista de cambios de plantillas versión por versión: archivo y etapa, dónde, texto exacto y huella. Recorre todos los cambios y decide por huella y por sentido (ya está, ya está con otras palabras, falta, choca, no aplica), propone cada diff adaptado al proyecto, aplica solo lo autorizado empezando por `.claude/`, deshace lo suyo si una escritura sale negada, y escribe `.claude/metodo.json` (`plantillas`, `etapa`, `actualizado`). `iniciar-proyecto` escribe ese mismo archivo al montar. Quien cambie una plantilla escribe su entrada en el mismo commit (`CLAUDE.md` §3).

**Alternativas descartadas.** Notas de versión que el autor copia a mano: correcto, pero el trabajo es del autor en cada proyecto. `CAMBIOS.md` como archivo aparte del plugin: no se puede leer sin un permiso que en `-p` se niega. Hashes por archivo (idea de Ruflo): casi todos los archivos están tocados; la huella por cambio es más fina.

**Consecuencias.** Cada mejora futura llega a los proyectos ya montados con `/metodo:actualizar-proyecto`, sin recopiar nada. La skill crece con cada versión (unos 10 KB con tres versiones). La calidad depende de la huella: tiene que ser un fragmento que solo exista con el cambio aplicado. Probado el 2026-12-21 en un clon de SegmentadorDicom: detectó 1.1.0-a · Número con título ya aplicado, adaptó las referencias a la regla renombrada, no encontró choques y, con `.claude/` negado, no dejó nada a medias. Falta probarla aplicando con las aprobaciones interactivas del autor.
