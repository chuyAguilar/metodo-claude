# BACKLOG.md — metodo-claude

**Lo que falta en el método.** Se escribe en el momento en que algo se deja para después, no en una revisión posterior.

**Prioridades:**

- **Alta:** puede hacer que un proyecto monte algo equivocado, o impide usar el método.
- **Media:** mejora clara del método o de su mantenimiento, sin riesgo.
- **Baja:** espera a tener datos, o solo se hace si llega a estorbar.

Cada entrada dice qué es, por qué está pendiente, de dónde viene y qué haría falta para cerrarla.
Última actualización: 2026-12-08 (se crea el registro del repo).

## Índice de lo abierto

*Alta: 1 · Media: 2 · Baja: 1.*

- B1 · La versión no sube con los cambios · alta
- B2 · Falta el sandbox para probar el método · media
- B3 · La coherencia entre SKILL.md y plantillas se revisa a mano · media
- B4 · El README solo cubre Windows · baja

## Abiertos

### B1 · La versión no sube con los cambios · alta

- Qué es: los dos manifiestos siguen en `1.0.0` desde `cf229e6 Publica el método de trabajo como plugin`. Después, `2153aac Pide número con título al nombrar metas y fases` cambió `plantillas/CLAUDE.md` sin subir la versión.
- Por qué queda: se detectó al montar este registro; no se ha corregido.
- De dónde viene: revisión del repo, 2026-12-08.
- Riesgo (hipótesis, sin verificar): si `/plugin marketplace update` usa la versión para decidir si actualiza, el equipo sigue con la plantilla vieja y monta proyectos sin la regla de número con título.
- Qué haría falta: verificar en la documentación de Claude Code cómo decide la actualización; subir a `1.1.0` en `plugins/metodo/.claude-plugin/plugin.json` y `.claude-plugin/marketplace.json`; desde entonces, seguir `CLAUDE.md` §3 paso 5.

### B2 · Falta el sandbox para probar el método · media

- Qué es: `~/Dev/metodo-sandbox`, un proyecto desechable donde se corre `iniciar-proyecto` para ver lo que genera cada cambio.
- Por qué queda: se decidió el 2026-12-08 (forma híbrida), pero primero va el registro del repo.
- De dónde viene: el autor, 2026-12-08.
- Qué haría falta: un repo git mínimo con una suite trivial (para que `{{SUITE}}` tenga algo que correr), correr la etapa 1, y anotar en `CLAUDE.md` §4 cómo se resetea.

### B3 · La coherencia entre SKILL.md y plantillas se revisa a mano · media

- Qué es: las comprobaciones de `CLAUDE.md` §4 (marcadores en las dos direcciones, líneas de menos de 2 000 caracteres, que las tablas de etapas nombren cada archivo de `plantillas/`) se hacen hoy con `grep` y `awk` sueltos.
- Por qué queda: hoy cuadran (verificado 2026-12-08: 18 marcadores, todos en la tabla; ninguna línea larga). Con pocos cambios, basta a mano.
- De dónde viene: montaje de este registro, 2026-12-08.
- Qué haría falta: un script `scripts/revisar.py` (solo biblioteca estándar) que haga las tres comprobaciones y salga con código distinto de 0 si falla alguna.

### B4 · El README solo cubre Windows · baja

- Qué es: la guía de instalación solo trae pasos de PowerShell; el autor también trabaja en Linux (Omarchy).
- Por qué queda: el equipo que instala desde el README usa Windows.
- De dónde viene: revisión del repo, 2026-12-08.
- Qué haría falta: una sección corta para Linux/macOS, solo si alguien del equipo la necesita.

## Cerrados

*Cada una con su fecha y qué la cerró.*
