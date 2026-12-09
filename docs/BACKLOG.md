# BACKLOG.md — metodo-claude

**Lo que falta en el método.** Se escribe en el momento en que algo se deja para después, no en una revisión posterior.

**Prioridades:**

- **Alta:** puede hacer que un proyecto monte algo equivocado, o impide usar el método.
- **Media:** mejora clara del método o de su mantenimiento, sin riesgo.
- **Baja:** espera a tener datos, o solo se hace si llega a estorbar.

Cada entrada dice qué es, por qué está pendiente, de dónde viene y qué haría falta para cerrarla.
Última actualización: 2026-12-08 (se añade B5).

## Índice de lo abierto

*Alta: 0 · Media: 3 · Baja: 1.*

- B2 · Falta el sandbox para probar el método · media
- B3 · La coherencia entre SKILL.md y plantillas se revisa a mano · media
- B5 · Las reglas nuevas no llegan a los proyectos ya montados · media
- B4 · El README solo cubre Windows · baja

## Abiertos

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

### B5 · Las reglas nuevas no llegan a los proyectos ya montados · media

- Qué es: `iniciar-proyecto` copia las plantillas una sola vez. Al subir de versión, un proyecto ya montado conserva sus copias viejas (`CLAUDE.md`, agentes, skills, hooks). Ejemplo: la regla «Número con título» de la 1.1.0 no llega a ningún proyecto montado con la 1.0.0.
- Por qué queda: hoy se resuelve a mano (copiar el párrafo), y con una sola regla nueva basta.
- De dónde viene: el autor, al revisar qué entregó la 1.1.0, 2026-12-08.
- Qué haría falta: decidir con un ADR entre (a) notas de versión que digan qué copiar a mano, (b) una etapa o skill «actualizar-proyecto» que compare las copias del proyecto con las plantillas y proponga los cambios sin pisar lo propio, o (c) que el proyecto guarde de qué versión salió para saber qué le falta. Probarlo en el sandbox (B2 · Falta el sandbox para probar el método).

### B4 · El README solo cubre Windows · baja

- Qué es: la guía de instalación solo trae pasos de PowerShell; el autor también trabaja en Linux (Omarchy).
- Por qué queda: el equipo que instala desde el README usa Windows.
- De dónde viene: revisión del repo, 2026-12-08.
- Qué haría falta: una sección corta para Linux/macOS, solo si alguien del equipo la necesita.

## Cerrados

*Cada una con su fecha y qué la cerró.*

- B1 · La versión no sube con los cambios · alta · cerrada 2026-12-08: verificado en la documentación de Claude Code que sin subir `version` el equipo no recibe cambios; ADR-001 · Cómo se versiona el plugin; `version` solo en `plugin.json`, ahora `1.1.0`; README §9 corregido.
