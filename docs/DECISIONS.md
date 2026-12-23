# DECISIONS.md — metodo-claude

Registro de decisiones de diseño del método y de este repo (ADR). **Aditivo**: un ADR nunca se reescribe. Si una decisión se reemplaza, el ADR viejo cambia su estado a *superseded por ADR-MMM* y se añade el nuevo.

Formato: `ADR-NNN · Título · Fecha · Estado` seguido de **Contexto → Decisión → Consecuencias**.

Estados posibles: `propuesto` · `aceptado` · `superseded por ADR-MMM`

**Índice** (un ADR por línea; quien añade un ADR o cambia un estado actualiza esta lista):

- ADR-001 · Cómo se versiona el plugin · 2026-12-08 · aceptado
- ADR-002 · El resumen para retomar vive en el plugin, no en las plantillas · 2026-12-21 · aceptado
- ADR-003 · Los cambios llegan a los proyectos ya montados con una skill que trae su lista · 2026-12-21 · aceptado
- ADR-004 · El modelo de cada fase sale de su peso en el plan · 2026-12-21 · aceptado
- ADR-005 · Actualizar el método a mitad del trabajo con una pausa guiada · 2026-12-22 · aceptado
- ADR-006 · Cada avance presentado queda como un tag de git · 2026-12-22 · aceptado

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

## ADR-004 · El modelo de cada fase sale de su peso en el plan · 2026-12-21 · aceptado

**Contexto.** Todas las fases se implementaban con el modelo de `desarrollo`, el más fuerte, aunque buena parte de lo que gasta una fase no lo pide: la suite, el criterio, el reporte, `memory.md`. SegmentadorDicom resolvió esto en su ADR-043 · Fable solo para implementar las fases pesadas. Cada fase lleva en el plan su peso, «pesada» o «ligera». La pesada va en dos tiempos: «implementa» con el fuerte y «verifica» con uno barato. Una ligera va entera con uno intermedio. Lleva 124 notas `-implementa.md` y 57 fases con peso (29 pesadas, 28 ligeras), y solo una cambió de peso. El autor señaló cuatro puntos débiles: nadie mide si el peso acertó, nada obliga a elegir bien el modelo, «verifica» reconstruye el contexto de una nota sin forma fija, y el peso no se le muestra por separado. En la revisión salieron tres más: los nombres de modelos fijos, el costo de dos lanzamientos en una pesada chica, y «arreglo pequeño» sin definir.

**Decisión.** El sistema pasa a las plantillas, para todos los proyectos:
- **Los modelos.** Tres marcadores que se eligen al montar: `{{MODELO_DESARROLLO}}` (implementa), `{{MODELO_LIGERA}}` (ligera y respaldo) y `{{MODELO_VERIFICA}}`. Van como alias, que es lo único que acepta `model` al lanzar.
- **El peso.** Va en el encabezado de cada fase de `plan.md` («— pesada|ligera»), con una línea de por qué y el criterio de `planear`. Sin peso, la fase cuenta como pesada. La dirección se lo enseña al autor en una tabla antes de que autorice.
- **El contrato.** La primera línea de cada lanzamiento a `desarrollo` es fija: «Fase: n · Paso: implementa|verifica|ligera|respaldo|encargo» o «Paso: cerrar».
- **El hook.** En la etapa 3, `por_rol.py` de la dirección lee esa línea, el peso de la fase en el `plan.md` del spec activo y el `model`, y niega lo que no cuadra:
  - un lanzamiento sin `model`, o con uno que no es el del paso;
  - un paso que no corresponde al peso de la fase;
  - un encargo sobre una pesada sin marcar;
  - `cerrar` o `encargo` con el modelo de implementa, si es distinto de los otros dos;
  - un subagente fuera de su lista, o sin tipo;
  - trabajo de una fase por `SendMessage`.
- **La nota y «verifica».** La nota de «implementa» tiene secciones fijas, con el SHA base y lo que quedó sin comprobar. «Verifica» vuelve a medir el criterio, y solo arregla lo de una lista cerrada: typos, nombres, imports, formato, textos, una aserción o un fixture.
- **La medición.** Cada reporte dice «Peso: planeado X · real Y», con una regla explícita para «real». Al cerrar la meta, la dirección cuenta cuántos pesos acertaron y cuántos respaldos hubo.

**Alternativas descartadas.**
- Solo la regla escrita, como en SegmentadorDicom: depende de que la dirección se acuerde.
- El modelo barato por defecto en el frontmatter: un olvido daría peor código en una pesada.
- Un registro automático por hook PostToolUse: los lanzamientos en segundo plano no traen `usage`.
- Que el hook lea texto libre («continúa la fase n…»): una redacción descuidada degradaría una pesada.

**Consecuencias.**
- El fuerte gasta solo en el código difícil.
- Un lanzamiento con el modelo equivocado se niega antes de correr. Verificado el 2026-12-21: en una sesión real de dirección, `sonnet` en «implementa» se negó y `fable` pasó.
- El respaldo es una válvula blanda. El hook no puede saber si el fuerte se quedó sin cuota, y exigir la nota de «implementa» no sirve, porque se escribe al final. Por eso el respaldo consta en el reporte y se cuenta al cerrar.
- No se sabe aún si dos tiempos ahorran en una pesada chica (B10 · No se sabe si partir una pesada chica en dos tiempos ahorra cuota).
- Los hooks del frontmatter de un agente del proyecto corren solo si el autor aceptó la confianza de la carpeta, y una sesión `-p` no cuenta (documentación de Claude Code). En el uso normal, `claude --agent direccion` en una carpeta de confianza, sí corren. Para probarlos en `-p`, el agente se define con `--agents`.
- Los proyectos ya montados lo reciben con `/metodo:actualizar-proyecto` (1.4.0-a a 1.4.0-h). Sus planes ya escritos no llevan peso, así que esas fases cuentan como pesadas hasta que el plan se ponga al día. Uno con reglas propias, como SegmentadorDicom, tendrá casi todo «ya está, con otras palabras». Su prueba del `matcher` exacto va a fallar con el cambio del hook, y lo decide el autor.

## ADR-005 · Actualizar el método a mitad del trabajo con una pausa guiada · 2026-12-22 · aceptado

**Contexto.** Para llevar una versión nueva del método a un proyecto, el autor tenía que preguntar a la dirección si era buen momento, recordar el orden (actualizar el plugin, reiniciar, abrir una sesión normal, `/metodo:actualizar-proyecto`, commit, volver a `--agent direccion`) y luego recordar dónde iba. Hay tres límites de Claude Code que no se pueden quitar: una skill no corre otra ni lee su archivo (ADR-003); el plugin, los agentes y los hooks se cargan al arrancar (`claude plugin update` dice «restart required to apply»); y los commits son del autor. Se verificó el 2026-12-22 que `claude "/retomar"` arranca en modo interactivo y corre la skill, así que cada reinicio cabe en una sola línea.

**Decisión.** Una skill del plugin, `/metodo:actualizar-metodo` (`disable-model-invocation: true`), que el autor escribe en la sesión donde trabaja, también en la dirección. Hace el diagnóstico: si el proyecto usa el método, `plantillas` contra la versión del plugin, que actualiza ella misma con `claude plugin marketplace update` y `claude plugin update`, y en qué va el trabajo. Si no hay nada nuevo, lo dice y para. Elige el momento con una tabla: ahora si el árbol está limpio y la última fase tiene su commit; si no, al cerrar la fase en curso y después del commit del autor, sin lanzar la siguiente. En el punto seguro da tres bloques para pegar, con la ruta y el nombre del comando tal como el autor lo escribió: `/exit`, `claude "/metodo:actualizar-proyecto"` (con el commit pegado con `!` en esa sesión) y `claude --agent direccion "/metodo:retomar"`, cuya línea del tiempo dice dónde iba. No toca plantillas, `.claude/` ni git más allá de leer. `direccion.md` la suma a su excepción de skills (entrada 1.5.0-a de `actualizar-proyecto`).

**Alternativas descartadas.** Que la misma skill actualice las plantillas: no puede leer la lista de cambios de `actualizar-proyecto` (ADR-003), y la sesión tendría que reiniciarse igual para cargar los agentes nuevos. Anotar la pausa pendiente en `memory.md`: deja el árbol sucio en medio de la fase y el commit que propone el reporte no lo incluiría. Si la sesión se cierra antes del punto seguro, el autor vuelve a escribir el comando. Que el autor corra `claude plugin update`: es una intervención más sin ganancia, porque el plugin es de la máquina y no del proyecto.

**Consecuencias.** El autor escribe un comando y pega tres bloques; solo intervienen él en lo que el método o Claude Code exigen (autorizar, hacer el commit y los dos reinicios). Gasta tokens en el diagnóstico. En una máquina donde las skills llegan por symlink (BigDaddy), no hay plugin que actualizar y la versión no se compara: se pasa siempre a `actualizar-proyecto`, que decide por huella. Si `claude plugin update` cambia su salida o el nombre del marketplace no es `metodo-claude`, la skill toma el que muestra `claude plugin list`.

## ADR-006 · Cada avance presentado queda como un tag de git · 2026-12-22 · aceptado

**Contexto.** El autor presenta avances a sus superiores y, cuando le piden uno nuevo, no sabe con exactitud qué presentó la última vez ni qué se hizo después. Corre el riesgo de repetir cosas o de olvidar otras. `memory.md`, los specs y git dicen qué se hizo, pero no dónde quedó cada presentación. Una skill no lee fuera de la carpeta del proyecto (ADR-003), así que esto va por proyecto.

**Decisión.** Una skill del plugin, `/metodo:checkpoint` (`disable-model-invocation: true`).
- **Sin argumentos** solo lee. Busca el último tag `checkpoint/AAAA-MM-DD` y resume lo nuevo hasta `HEAD`: las fases y metas cerradas en `tasks.md`, los ADR y las entradas del BACKLOG del diff, y los commits sueltos que cambian algo visible. Cada punto va en lenguaje llano con su referencia entre paréntesis. Aparte va lo que está en curso, y al final, en una línea, lo ya presentado.
- **Con `marcar "<a quién y qué>"`** escribe ese resumen en `Claude outputs/checkpoints/<fecha>.md` y le da al autor el bloque `git tag -a … -F …` más el push del tag, si hay remoto.
- **Una fecha opcional** pone la marca en el último commit de un avance pasado: así se arranca en un proyecto que ya presentó antes.

El tag es la única fuente: su mensaje es lo presentado. El archivo, fuera de git, es una copia para pegar en la presentación. `/metodo:retomar` muestra «Último checkpoint» arriba de la línea del tiempo, y la dirección suma la skill a su excepción (1.5.0-b de `actualizar-proyecto`).

**Alternativas descartadas.**
- `docs/AVANCES.md` en cada proyecto: más legible, pero es una plantilla nueva, pide un commit en cada avance y el commit exacto hay que anotarlo a mano.
- Tag y archivo versionado a la vez: la misma información en dos lugares.
- Que la skill cree el tag: la dirección usa git de solo lectura, y un tag subido es difícil de quitar sin que se note.

**Consecuencias.** No cambia ninguna plantilla salvo la excepción de la dirección, y sirve en proyectos sin el método. Los tags no viajan con `git push` normal: el bloque incluye `git push origin checkpoint/<fecha>`. En otra máquina hay que `git fetch --tags` para verlos. Un tag creado para un avance pasado tiene fecha de creación de hoy; por eso se ordenan por nombre y no por fecha. Un avance que abarca varios proyectos se marca en cada uno; el panorama de todos queda en B8 · Un panorama de todos los proyectos a la vez.
