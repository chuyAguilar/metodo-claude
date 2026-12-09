# DECISIONS.md — metodo-claude

Registro de decisiones de diseño del método y de este repo (ADR). **Aditivo**: un ADR nunca se reescribe. Si una decisión se reemplaza, el ADR viejo cambia su estado a *superseded por ADR-MMM* y se añade el nuevo.

Formato: `ADR-NNN · Título · Fecha · Estado` seguido de **Contexto → Decisión → Consecuencias**.

Estados posibles: `propuesto` · `aceptado` · `superseded por ADR-MMM`

**Índice** (un ADR por línea; quien añade un ADR o cambia un estado actualiza esta lista):

- ADR-001 · Cómo se versiona el plugin · 2026-12-08 · aceptado

---

## ADR-001 · Cómo se versiona el plugin · 2026-12-08 · aceptado

**Contexto.** Los dos manifiestos tenían `"version": "1.0.0"` desde la publicación, y `2153aac Pide número con título al nombrar metas y fases` cambió una plantilla sin subirla (B1 · La versión no sube con los cambios). Según la documentación de Claude Code (*plugins/host-marketplace*, *plugins/loading*), un plugin instalado solo se reemplaza cuando su versión calculada cambia; con una `version` fija, `claude plugin update` responde «already at the latest version» y el equipo se queda con la copia vieja. La misma documentación pide no poner `version` en `plugin.json` y en la entrada del marketplace a la vez: gana `plugin.json` sin avisar. Las dos salidas que admite son subir la versión en cada entrega u omitirla para que la versión sea el SHA del commit. Además, Claude hace push tras cada commit autorizado en este repo (`CLAUDE.md` §3).

**Decisión.** `version` vive solo en `plugins/metodo/.claude-plugin/plugin.json`, con semver, y se sube a mano cuando el autor decide entregar al equipo. La entrada de `.claude-plugin/marketplace.json` no lleva `version`. La primera versión con esta regla es `1.1.0`.

**Alternativa descartada.** Omitir `version` (versión = SHA): no se olvida nunca, pero cada commit subido llegaría al equipo en su siguiente actualización, incluidos los intermedios, y la versión que ve el equipo es un hash ilegible.

**Consecuencias.** El autor controla qué recibe el equipo y puede juntar varios commits en una versión; las versiones se pueden nombrar en un aviso («ya está la 1.1.0»). El riesgo de olvidar la subida sigue: lo cubren `CLAUDE.md` §3 paso 5 (Claude avisa de cambios sin entregar) y, cuando exista, el script de B3 · La coherencia entre SKILL.md y plantillas se revisa a mano. El README §9 actualiza con `claude plugin marketplace update metodo-claude` seguido de `claude plugin update metodo@metodo-claude`, porque refrescar el marketplace solo no reemplaza el plugin instalado.
