---
name: actualizar-proyecto
description: Lleva a un proyecto ya montado con el método los cambios de plantillas que salieron después de montarlo (CLAUDE.md, agentes, skills, plantilla de specs), sin pisar lo que el proyecto ajustó. Trae dentro la lista de cambios del método, propone cada cambio con su diff y aplica solo lo que el autor autoriza. Úsala cuando el autor pida «actualiza el método en este proyecto», «trae los cambios del método» o la invoque por nombre.
disable-model-invocation: true
allowed-tools:
  - Bash(git --no-optional-locks status *)
  - Bash(git --no-optional-locks log *)
  - Bash(git --no-optional-locks diff *)
  - Bash(git --no-optional-locks stash list *)
---

# Actualizar un proyecto al método de hoy

El proyecto copió las plantillas cuando se montó, y desde entonces son suyas: tienen sus marcadores llenos y, a menudo, reglas propias. Tu trabajo es llevarle **solo lo que cambió en el método**, cambio por cambio, sin reescribir nada más. Va por etapas, como `iniciar-proyecto`: **primero la propuesta, después el «autorizado» del autor, después los cambios.**

## 0. Lo que se lee

1. **Los cambios del método** están en §5 de esta misma skill: llegan con ella, sin leer nada de fuera del proyecto. La versión más nueva es su primer encabezado `### X.Y.Z`.
2. **`.claude/metodo.json`,** si existe: hasta qué versión de §5 tiene el proyecto (`plantillas`) y hasta qué etapa llegó. Si no existe, el proyecto es anterior a la 1.3.0; la etapa se deduce (3 si existe `.claude/hooks/por_rol.py`, 2 si existe `.claude/agents/direccion.md`, 1 si no).
3. **`git --no-optional-locks status --short`.** Si hay cambios sin commit en los archivos que vas a tocar, dilo y para: el autor primero commitea o guarda lo suyo, para que el diff de la actualización quede limpio.

Este es un proyecto del autor, no el repo del método: no hagas commit ni push.

## 1. Qué le falta (sin escribir nada)

Recorre **todos** los cambios de §5, de la versión más vieja a la más nueva. No te fíes solo de `plantillas` en `metodo.json`: la huella manda. Por cada cambio:

- **No aplica:** el archivo es de una etapa que el proyecto no montó, o el proyecto lo quitó a propósito.
- **Ya está:** la huella está en el archivo.
- **Ya está, con otras palabras:** la huella no está, pero en el lugar indicado la regla ya dice lo mismo. Cita la línea del proyecto que lo dice.
- **Falta:** ni la huella ni la idea. Prepara el cambio: el texto de §5, con los marcadores llenos con los valores del proyecto, puesto en el lugar indicado y adaptado solo en lo que el proyecto renombró (una sección con otro número, un papel con otro nombre).
- **Choca:** el proyecto tiene una regla propia que contradice el cambio. No lo prepares: explica el choque y que decida el autor.

## 2. La propuesta

Una tabla con todos los cambios (id y título, archivo, estado) y, debajo, el diff de cada uno que **falta**, corto, archivo por archivo. Incluye el `.claude/metodo.json` que quedará: `plantillas` con la versión más nueva de §5, la etapa y la fecha de hoy. Pregunta al autor con `AskUserQuestion`: aplicar todos los que faltan (recomendado si no hay choques), elegir cuáles, o ninguno. Espera.

## 3. Los cambios

1. Aplica solo lo autorizado, con la herramienta de edición, sin tocar nada fuera del lugar indicado. **Primero lo de `.claude/`**: Claude Code pide permiso aparte para escribir ahí, y es lo que más puede salir negado.
2. **Si una escritura sale negada, no dejes el proyecto a medias.** Una regla sin la skill que la cumple (1.2.0-a sin 1.2.0-f) promete algo que no pasa. Deshaz con la herramienta de edición lo que esta corrida ya aplicó (el árbol estaba limpio en esos archivos: paso 0), no escribas `metodo.json` y di qué se negó y cómo darle permiso.
3. **Corre las pruebas del proyecto que leen lo que tocaste**, no solo las de los hooks: busca en sus carpetas de pruebas las rutas de los archivos aplicados (`.claude/agents`, `.claude/skills`, `.claude/hooks`, `CLAUDE.md`, `specs/_plantilla`) y córrelas como dice su `CLAUDE.md`. Un proyecto puede tener sus propios topes, por ejemplo al tamaño del cuerpo de un agente. Si una falla por el cambio, no toques la prueba: propón al autor el mismo cambio con menos palabras (la versión corta de su entrada en §5, si la trae), aplícalo solo con su «autorizado» y vuelve a correrla. Si ni así pasa, deshaz ese cambio y dilo. Si no pudiste correrlas, dilo en el reporte.
4. Escribe `.claude/metodo.json`, lo último.
5. Comprueba que ninguna línea de lo que tocaste pasa de 2 000 caracteres y que no quedó ningún `{{`.

## 4. Al terminar

- Lo aplicado, lo que ya estaba y lo que quedó fuera (y por qué), con su id y título: «1.2.0-f · `/fase` se niega a correr una fase sin nombre».
- El título del commit, en el idioma del proyecto, en imperativo y corto («Actualiza el método a la 1.3.0»), y el `git add` exacto. El commit lo hace el autor.
- Si el proyecto tiene `memory.md`, propón la línea que lo diga en su sección de estado; no la escribas sin el «autorizado».

## 5. Los cambios, versión por versión

Solo cambios de **plantillas** (lo que `iniciar-proyecto` copia); lo que vive en el plugin, como `/metodo:retomar`, llega solo al actualizar el plugin. Lo escribe quien cambia una plantilla, en el mismo commit, y lo nuevo va arriba (`CLAUDE.md` del repo del método, §3).

Cada cambio dice:

- **Archivo:** su ruta en el proyecto y la etapa que lo crea. Si el proyecto no llegó a esa etapa, el cambio no aplica: cuando la monte, la plantilla ya viene al día.
- **Dónde:** la parte del archivo, por su sentido, porque el proyecto pudo reescribirla.
- **Texto:** lo que se agrega o cambia, tal cual. Un `{{MARCADOR}}` se llena con el valor que el proyecto ya usa.
- **Huella:** un fragmento que, si ya está en el archivo, dice que el cambio está aplicado.

### 1.3.0 · 2026-12-21

#### 1.3.0-a · El proyecto anota de qué versión del método salió

- **Archivo:** `.claude/metodo.json` (cualquier etapa). Es nuevo.
- **Dónde:** el archivo completo.
- **Texto:** `{"plantillas": "<la versión más nueva de §5>", "etapa": <la etapa más alta montada: 1, 2 o 3>, "actualizado": "<AAAA-MM-DD>"}`. La etapa se deduce: 3 si existe `.claude/hooks/por_rol.py`, 2 si existe `.claude/agents/direccion.md`, 1 si no.
- **Huella:** que el archivo exista.

### 1.2.0 · 2026-12-21

#### 1.2.0-a · La regla del nombre de una fase

- **Archivo:** `CLAUDE.md` (etapa 1).
- **Dónde:** §4, al final de la regla «Los nombres».
- **Texto:** «El nombre de una fase lo pone el plan y dice en pocas palabras qué entrega («Fase 2 · La bisagra y los ejes»); no vale repetir el número, «nombre», «parte 2», «ajustes» ni «pendientes». `/fase` no corre una fase sin nombre.»
- **Huella:** `no corre una fase sin nombre`

#### 1.2.0-b · El resumen de desarrollo nombra la fase

- **Archivo:** `CLAUDE.md` (etapa 1).
- **Dónde:** §6, el párrafo del resumen de seis líneas que `desarrollo` devuelve.
- **Texto:** «Fase N.N: hecha» pasa a «Fase N.N · nombre: hecha».
- **Huella:** `Fase N.N · nombre: hecha`

#### 1.2.0-c · El plan nombra cada fase

- **Archivo:** `specs/_plantilla/plan.md` (etapa 1). Los `plan.md` de specs ya escritos no se tocan.
- **Dónde:** la línea en cursiva bajo «## Fases».
- **Texto:** «*Una por fase:» pasa a «*Una por fase, con su número y su nombre descriptivo («Fase 2 · La bisagra y los ejes»; `CLAUDE.md` §4, «Los nombres»):».
- **Huella:** `con su número y su nombre descriptivo`

#### 1.2.0-d · Las casillas llevan el nombre del plan

- **Archivo:** `specs/_plantilla/tasks.md` (etapa 1). Los `tasks.md` de specs ya escritos no se tocan.
- **Dónde:** el párrafo que empieza «Una casilla por fase» y las dos casillas de ejemplo.
- **Texto:** «Una casilla por fase; el criterio» pasa a «Una casilla por fase, con el nombre que le dio el plan; sin nombre descriptivo, `/fase` no la corre. El criterio». En las casillas, «**Fase 1 · nombre.**» pasa a «**Fase 1 · qué entrega, en pocas palabras.**» (igual la 2).
- **Huella:** `con el nombre que le dio el plan`

#### 1.2.0-e · `planear` pone nombre a cada fase

- **Archivo:** `.claude/skills/planear/SKILL.md` (etapa 2).
- **Dónde:** paso 3 (la lista de lo que lleva `plan.md`) y paso 5 (`tasks.md`).
- **Texto:** en el paso 3, «las fases, cada una con su criterio» pasa a «las fases, cada una con su nombre descriptivo (`CLAUDE.md` §4, «Los nombres»), su criterio». En el paso 5, «con una casilla por fase.» pasa a «con una casilla por fase y el mismo nombre que en el plan.».
- **Huella:** `cada una con su nombre descriptivo`

#### 1.2.0-f · `/fase` se niega a correr una fase sin nombre

- **Archivo:** `.claude/skills/fase/SKILL.md` (etapa 2).
- **Dónde:** paso 2 «La casilla», el resumen de seis líneas del paso 8 y la línea de «Parado».
- **Texto:** en el paso 2, tras «Si no existe o ya está marcada, dilo y para.», agrega «Si su nombre no es descriptivo (`CLAUDE.md` §4, «Los nombres»), dilo y para: el nombre lo pone el plan, no esta skill.». En el resumen, «Fase N.N: hecha» pasa a «Fase N.N · nombre: hecha». En «Si algo te para antes (la marca, la casilla, el commit anterior,…», agrega «su nombre,» después de «la casilla,».
- **Huella:** `su nombre no es descriptivo`

#### 1.2.0-g · `cerrar-fase` anota la fase con su nombre

- **Archivo:** `.claude/skills/cerrar-fase/SKILL.md` (etapa 2).
- **Dónde:** paso 1, `memory.md`.
- **Texto:** «la meta y la fase (hecha,» pasa a «la meta y la fase, cada una con su número y nombre (hecha,».
- **Huella:** `cada una con su número y nombre`

#### 1.2.0-h · La dirección puede correr `/metodo:retomar`

- **Archivo:** `.claude/agents/direccion.md` (etapa 2).
- **Dónde:** el `description` del frontmatter y el primer párrafo del cuerpo.
- **Texto:** en el `description`, «ni ejecuta skills.» pasa a «ni ejecuta skills, salvo `/metodo:retomar`, que solo lee.». En el cuerpo, tras «si el autor te pide «/fase 3», se lo lanzas a `desarrollo`.», agrega «La excepción es `/metodo:retomar` cuando el autor la escribe: solo lee y le resume dónde está el proyecto.».
- **Corto** (si el proyecto limita el tamaño del cuerpo): en lugar de agregar la frase, la del cuerpo «ni ejecutas skills: si el autor te pide «/fase 3», se lo lanzas a `desarrollo`.» pasa a «ni corres skills salvo `/metodo:retomar`, que solo lee; «/fase 3» se lo lanzas a `desarrollo`.».
- **Huella:** `/metodo:retomar`

### 1.1.0 · 2026-12-08

#### 1.1.0-a · Número con título

- **Archivo:** `CLAUDE.md` (etapa 1).
- **Dónde:** §6 «Cómo reportar», como primer párrafo.
- **Texto:** «**Número con título.** Al autor, en el chat y en los reportes, toda meta, fase, entrada del BACKLOG, ADR o petición va con su número y su título corto, nunca el número solo: «Meta 78 · El kit OTA con los números del doctor», «fase 77.8 · La bisagra y los ejes», «B581 · El 3D se para 0.6 s la primera vez». El título es el del spec (`# Meta NNN — título`), el de la fase en `tasks.md`, el de la entrada del BACKLOG o el del ADR; una meta que aún no tiene spec lleva uno descriptivo marcado «(provisional)».»
- **Huella:** `Número con título`
