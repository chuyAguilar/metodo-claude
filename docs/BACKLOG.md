# BACKLOG.md — metodo-claude

**Lo que falta en el método.** Se escribe en el momento en que algo se deja para después, no en una revisión posterior.

**Prioridades:**

- **Alta:** puede hacer que un proyecto monte algo equivocado, o impide usar el método.
- **Media:** mejora clara del método o de su mantenimiento, sin riesgo.
- **Baja:** espera a tener datos, o solo se hace si llega a estorbar.

Cada entrada dice qué es, por qué está pendiente, de dónde viene y qué haría falta para cerrarla.
Última actualización: 2026-12-21 (se añaden B10 y B11).

## Índice de lo abierto

*Alta: 0 · Media: 4 · Baja: 5.*

- B2 · Falta el sandbox para probar el método · media
- B3 · La coherencia entre SKILL.md y plantillas se revisa a mano · media
- B6 · La plantilla del spec cita el principio 7 para lo medible, y es el 4 · media
- B7 · Ideas de otros sistemas de agentes que valdría llevar a las plantillas · media
- B4 · El README solo cubre Windows · baja
- B8 · Un panorama de todos los proyectos a la vez · baja
- B9 · Las plantillas nombran `/metodo:retomar` y en BigDaddy se llama `/retomar` · baja
- B10 · No se sabe si partir una pesada chica en dos tiempos ahorra cuota · baja
- B11 · El esfuerzo de razonamiento también podría salir del peso · baja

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
- Qué haría falta: un script `scripts/revisar.py` (solo biblioteca estándar) que haga las tres comprobaciones y salga con código distinto de 0 si falla alguna. Modelo a seguir: los validadores de `addyosmani/agent-skills` (`scripts/validate-*.js`: versión en los manifiestos, referencias rotas, formato de skills). Sumarle tres comprobaciones: que cada huella de §5 de `actualizar-proyecto/SKILL.md` esté en su plantilla (el script suelto del 2026-12-21 ya lo hace y sirve de base), que `version` viva solo en `plugin.json` (ADR-001 · Cómo se versiona el plugin) y que cada «principio N» citado en `plantillas/` exista en la constitución, que habría detectado B6. Su nivel de evals (cada skill con `claude -p` en un repo desechable) es la forma automática de B2 · Falta el sandbox para probar el método, a pedido porque gasta tokens. Revisión del 2026-12-11.

### B6 · La plantilla del spec cita el principio 7 para lo medible, y es el 4 · media

- Qué es: `plantillas/spec/spec.md:15` dice «medible (principio 7)», pero «Medir antes de decidir» es el principio 4 (`plantillas/docs/constitution.md:31`). Cada proyecto que monta el método copia la cita equivocada.
- Por qué queda: se encontró en una revisión de solo lectura; el cambio necesita el flujo de §3, con versión de parche.
- De dónde viene: revisión de herramientas de agentes frente al método, 2026-12-11.
- Qué haría falta: corregir el número en la plantilla, buscar otras citas de «principio N» en `plantillas/` y `SKILL.md`, y revisar si los proyectos ya montados copiaron la cita (con una entrada en §5 de `actualizar-proyecto/SKILL.md`, para que llegue a ellos).

### B7 · Ideas de otros sistemas de agentes que valdría llevar a las plantillas · media

- Qué es: ECC, oh-my-claudecode, Superpowers, Ruflo y agent-skills duplican los papeles, los hooks y la memoria del método, y varios se saltan las dos paradas del autor (`/autopilot`, `/build auto`, commits del agente). **No se instalan.** De ellos salen cuatro ideas que sí caben como texto:
  1. «Una sola autoridad de bucle por sesión» (oh-my-claudecode): la dirección es el único bucle, sin `/loop` ni otro orquestador dentro. Va en `plantillas/CLAUDE.md` §4.
  2. «Sin arreglo sin causa» (`systematic-debugging` de Superpowers): si una fase arregla un fallo, su primera casilla es la prueba que lo reproduce y falla; el cierre es que pase. Más el «scope check» de `writing-plans`: si el spec cubre subsistemas independientes, el plan propone partirlo. Va en `planear.md` y `spec/plan.md`.
  3. Reglas de cambios quirúrgicos para `desarrollo.md`: cada línea cambiada se traza al plan; lo que el cambio dejó sin uso se quita y lo ajeno va al BACKLOG; nada de abstracciones que el plan no pide. Se toman de `andrej-karpathy-skills`, parafraseadas porque ese repo no tiene licencia.
  4. El agente `requisitos` en plantilla, con la técnica de `interview-me` (agent-skills): una hipótesis con confianza, cada pregunta con «mi apuesta» y parar cerca del 95 %. Toma como base el que ya funciona en SegmentadorDicom.
- Por qué queda: cada idea cambia una plantilla y necesita su ADR o «autorizado».
- De dónde viene: revisión de herramientas guardadas, 2026-12-11. El análisis completo está en `~/Dev/personal/instagram-guardados/proyectos/metodo-claude.md`.
- Qué haría falta: elegir cuáles entran, una por cambio, con versión menor. Opcional, cuando exista B2 · Falta el sandbox para probar el método: correr AgentShield (de ECC, con `npx` puntual) sobre el `.claude/` del sandbox como auditoría de los hooks.

### B4 · El README solo cubre Windows · baja

- Qué es: la guía de instalación solo trae pasos de PowerShell; el autor también trabaja en Linux (Omarchy).
- Por qué queda: el equipo que instala desde el README usa Windows.
- De dónde viene: revisión del repo, 2026-12-08.
- Qué haría falta: una sección corta para Linux/macOS, solo si alguien del equipo la necesita.

### B8 · Un panorama de todos los proyectos a la vez · baja

- Qué es: una vista de una línea por proyecto en `~/Dev` (meta, fase y qué sigue), para elegir en cuál trabajar sin abrir cada uno.
- Por qué queda: el autor eligió el 2026-12-21 que `/metodo:retomar` cubra solo el proyecto actual (ADR-002 · El resumen para retomar vive en el plugin, no en las plantillas).
- De dónde viene: el autor, al pedir el comando para retomar, 2026-12-21.
- Qué haría falta: un argumento «todos» en `retomar`, o un script sin IA que lea la sección «Dónde estamos» de cada `memory.md`. Solo si el resumen por proyecto no basta.

### B9 · Las plantillas nombran `/metodo:retomar` y en BigDaddy se llama `/retomar` · baja

- Qué es: `direccion.md` (cambio 1.2.0-h de `actualizar-proyecto`), `iniciar-proyecto/SKILL.md` y el README nombran los comandos con el prefijo del plugin (`/metodo:retomar`). En BigDaddy las skills llegan por symlink y se llaman sin prefijo (`/retomar`, `/actualizar-proyecto`), así que el texto que se copia a los proyectos de esa máquina nombra un comando que ahí no existe con ese nombre.
- Por qué queda: funciona igual, porque el comando lo escribe el autor y la excepción de la dirección se entiende; solo es un nombre que no cuadra. Afecta solo a BigDaddy; el equipo tiene el plugin instalado.
- De dónde viene: el autor, al preparar la actualización de SegmentadorDicom, 2026-12-21.
- Qué haría falta: elegir entre (a) que el texto diga «`/metodo:retomar` (o `/retomar` si la skill llega por symlink)», (b) que `iniciar-proyecto` y `actualizar-proyecto` escriban el nombre que exista en esa máquina (con prefijo si la skill se cargó como plugin), o (c) instalar el plugin también en BigDaddy y dejar los symlinks solo para editar. Si cambia el texto de una plantilla, lleva su entrada en §5 de `actualizar-proyecto/SKILL.md`.

### B10 · No se sabe si partir una pesada chica en dos tiempos ahorra cuota · baja

- Qué es: con ADR-004 · El modelo de cada fase sale de su peso en el plan, una fase pesada son dos lanzamientos, y cada uno vuelve a leer el arranque (`CLAUDE.md`, `memory.md`, el spec). En una pesada chica, esa lectura doble puede costar más de lo que ahorra el modelo barato de «verifica».
- Por qué queda: la línea «Peso:» del reporte mide si el peso acertó, no la cuota. El resultado de `Agent` trae `usage` y `totalTokens` solo en primer plano, y la dirección lanza en segundo; un hook PostToolUse que lo anotara no tendría datos en esos lanzamientos.
- De dónde viene: el punto débil 6 del análisis del sistema de SegmentadorDicom, 2026-12-21.
- Qué haría falta: una medida de consumo por lanzamiento (el registro de sesiones de Claude Code o lanzamientos en primer plano en una meta de prueba) y, con datos, un umbral: por debajo de él, una pesada va entera con el fuerte.

### B11 · El esfuerzo de razonamiento también podría salir del peso · baja

- Qué es: `Agent` acepta `effort` por lanzamiento, además de `model` (documentación de Claude Code, verificado el 2026-12-21). Una ligera podría ir con menos esfuerzo y «verifica» con `medium`.
- Por qué queda: primero hay que ver cómo funcionan los modelos por peso; cambiar dos cosas a la vez no deja saber cuál ayudó.
- De dónde viene: la revisión del payload real de `Agent` para ADR-004, 2026-12-21.
- Qué haría falta: datos de B10 y de las líneas «Peso:», una columna `effort` en la tabla de `direccion.md` y su comprobación en `por_rol.py`.

## Cerrados

*Cada una con su fecha y qué la cerró.*

- B5 · Las reglas nuevas no llegan a los proyectos ya montados · media · cerrada 2026-12-21: ADR-003 · Los cambios llegan a los proyectos ya montados con una skill que trae su lista; `/metodo:actualizar-proyecto` en la 1.3.0, probada en un clon de SegmentadorDicom (sin escribir y con `.claude/` negado). NavegaciónFemto y PoyectoNavegacion siguen sin «Número con título» hasta que se corra ahí.

- B1 · La versión no sube con los cambios · alta · cerrada 2026-12-08: verificado en la documentación de Claude Code que sin subir `version` el equipo no recibe cambios; ADR-001 · Cómo se versiona el plugin; `version` solo en `plugin.json`, ahora `1.1.0`; README §9 corregido.
