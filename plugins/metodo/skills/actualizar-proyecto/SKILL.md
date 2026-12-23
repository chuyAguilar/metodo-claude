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
- **Texto:** lo que se agrega o cambia, tal cual. Un `{{MARCADOR}}` se llena con el valor que el proyecto ya usa. Si es un marcador nuevo que el proyecto no tiene, pregúntale su valor al autor en la propuesta.
- **Huella:** un fragmento que, si ya está en el archivo, dice que el cambio está aplicado.

### 1.5.0 · 2026-12-22

La dirección corre `/metodo:actualizar-metodo` cuando el autor la escribe: elige el momento seguro para pausar, actualiza el plugin y guía al autor por la actualización y de vuelta al trabajo (ADR-005 del método). La skill vive en el plugin; aquí solo cambia la excepción de la dirección. También corre `/metodo:checkpoint`, que marca con un tag cada avance presentado y dice qué hay desde el último (ADR-006 del método).

#### 1.5.0-a · La dirección corre también `/metodo:actualizar-metodo`

- **Archivo:** `.claude/agents/direccion.md` (etapa 2).
- **Dónde:** la `description` del frontmatter y, en el cuerpo, la frase de la excepción a «no ejecutas skills».
- **Texto:** en la `description`, «salvo `/metodo:retomar`, que solo lee.» pasa a «salvo `/metodo:retomar`, que solo lee, y `/metodo:actualizar-metodo`, que elige cuándo pausar para actualizar el método.». En el cuerpo, «La excepción es `/metodo:retomar` cuando el autor la escribe: solo lee y le resume dónde está el proyecto.» pasa a «Las excepciones son dos, y solo cuando el autor las escribe: `/metodo:retomar`, que solo lee y le resume dónde está el proyecto, y `/metodo:actualizar-metodo`, con la que eliges el momento seguro para pausar, actualizas el plugin y le das los pasos para actualizar el proyecto y volver.». Si el proyecto renombró el comando (sin el prefijo `metodo:`), usa su forma.
- **Huella:** `/metodo:actualizar-metodo`

#### 1.5.0-b · La dirección corre también `/metodo:checkpoint`

- **Archivo:** `.claude/agents/direccion.md` (etapa 2).
- **Dónde:** los mismos dos lugares de 1.5.0-a. Aplica 1.5.0-a antes.
- **Texto:** en la `description`, «y `/metodo:actualizar-metodo`, que elige cuándo pausar para actualizar el método.» pasa a «`/metodo:actualizar-metodo`, que elige cuándo pausar para actualizar el método, y `/metodo:checkpoint`, que dice qué hay desde el último avance presentado.». En el cuerpo, «Las excepciones son dos» pasa a «Las excepciones son tres», el punto y la coma: «…`/metodo:retomar`, que solo lee y le resume dónde está el proyecto; `/metodo:actualizar-metodo`, con la que eliges el momento seguro para pausar, actualizas el plugin y le das los pasos para actualizar el proyecto y volver; y `/metodo:checkpoint`, que le dice qué se hizo desde el último avance que presentó y le da el tag para marcar el nuevo.». Si el proyecto usa los comandos sin el prefijo `metodo:`, usa su forma.
- **Huella:** `/metodo:checkpoint`

### 1.4.0 · 2026-12-21

El modelo de cada fase sale de su peso en el plan: una ligera va entera con un modelo intermedio; una pesada, en dos tiempos, «implementa» con el fuerte y «verifica» con uno barato (ADR-004 del método). `{{MODELO_DESARROLLO}}` es el `model` que ya tiene `.claude/agents/desarrollo.md`; `{{MODELO_LIGERA}}` y `{{MODELO_VERIFICA}}` son nuevos: pregúntaselos al autor en la propuesta (referencia `opus` y `sonnet`, como alias). Si el proyecto ya elige el modelo por fase con reglas propias, lo más probable es «Ya está, con otras palabras» o «Choca»: compáralo punto por punto y cita sus líneas. Los planes ya escritos no se tocan: sus fases sin peso cuentan como pesadas (dos lanzamientos cada una). Díselo al autor y, si quiere pesos en el plan activo, que la dirección relance `planear` con ese cambio.

#### 1.4.0-a · El plan pone peso a cada fase

- **Archivo:** `specs/_plantilla/plan.md` (etapa 1).
- **Dónde:** la sección «Fases», debajo de su línea en cursiva.
- **Texto:** agrega el párrafo «*Cada fase es un encabezado `### Fase n · nombre — pesada` o `### Fase n · nombre — ligera`, con la raya «—», y debajo una línea que diga por qué ese peso. El peso decide con qué modelo se implementa (`CLAUDE.md` §2); sin peso, cuenta como pesada.*».
- **Huella:** `### Fase n · nombre — pesada`

#### 1.4.0-b · `planear` decide el peso con su criterio

- **Archivo:** `.claude/skills/planear/SKILL.md` (etapa 2).
- **Dónde:** el paso 3, la viñeta de las fases.
- **Texto:** la viñeta pasa a «- las fases, cada una con su nombre descriptivo (`CLAUDE.md` §4, «Los nombres»), su criterio de cierre medible, cómo se mide y su peso, en el encabezado con el formato de la plantilla y con una línea de por qué: «pesada» si trae lógica nueva, un fallo sin causa conocida o toca lo que ya funcionaba ({{COMPROBACION_NO_CAMBIO}}); «ligera» si son textos, mover código sin cambiar lógica, ajustes o un caso más. Si dudas, pesada;».
- **Huella:** `Si dudas, pesada`

#### 1.4.0-c · `/fase` en dos tiempos, con la nota fija y verifica que vuelve a medir

- **Archivo:** `.claude/skills/fase/SKILL.md` (etapa 2).
- **Dónde:** el `argument-hint` del frontmatter, un bloque después de la primera línea del cuerpo y el paso 8.
- **Texto:** `argument-hint: "<n>"` pasa a `argument-hint: "<n> [implementa|verifica]"`. Después de la primera línea del cuerpo, agrega:

~~~~markdown
**Los dos tiempos.** El argumento es «n» (una fase ligera, entera), «n implementa» o «n verifica» (una pesada, en dos lanzamientos con modelos distintos: `CLAUDE.md` §2). n es el número de la fase.
- «n implementa»: antes de editar, anota el SHA base (`git --no-optional-locks rev-parse --short HEAD`). Haz los pasos 1 a 4 y, del 5, solo las pruebas de la fase y el criterio medido. Deja `Claude outputs/fases/<NNN>/<fase>-implementa.md` con estas secciones: SHA base · Lo hecho · El criterio, con el comando que lo mide y su número · Decisiones · Qué comprobar y cómo · Sin comprobar o fuera de alcance (hardware, revisión manual de la interfaz). Devuelve «Implementada: el criterio con su número» (o «Parado: por qué»).
- «n verifica»: empieza en el árbol que dejó «implementa». Lee esa nota y `git --no-optional-locks diff <SHA base>`; vuelve a medir el criterio con el comando de la nota y, si el número no coincide, para con «Parado: el criterio da X, la nota dice Y». Luego los pasos 5 a 8. Arreglas solo lo pequeño: typos, nombres, imports, formato, textos, o ajustar una aserción o un fixture. Cualquier cambio de una rama, una condición o el comportamiento del código es «Parado: falla X», sin tocarlo. Lo de «Sin comprobar» no lo intentas: va al reporte.
~~~~

  En el paso 8, «con el formato de `CLAUDE.md` §6,» pasa a «con el formato de `CLAUDE.md` §6 (también la línea del peso),».
- **Huella:** `**Los dos tiempos.**`

#### 1.4.0-d · `desarrollo` lee el paso en la primera línea

- **Archivo:** `.claude/agents/desarrollo.md` (etapa 2).
- **Dónde:** «Tu encargo», la lista de lo que llega.
- **Texto:** la lista pasa a:

~~~~markdown
Llega en el primer mensaje. Su primera línea dice qué es (`CLAUDE.md` §2):
- «Fase: n · Paso: ligera»: la skill `fase` con «n».
- «Fase: n · Paso: implementa» o «Paso: respaldo» (la misma, con otro modelo porque el primero se cortó: sigue sobre lo que hay en el disco): la skill `fase` con «n implementa».
- «Fase: n · Paso: verifica»: la skill `fase` con «n verifica».
- «Paso: cerrar»: la skill `cerrar-fase` suelta.
- «Fase: n · Paso: encargo» y debajo el encargo de la dirección («la fase n quedó parcial: falta X; corrige y devuelve el resumen»): haz solo eso.
Si la primera línea no es ninguna de esas, devuelve «Parado: el encargo no dice su paso». En el reporte va el paso con el que corriste.
~~~~

- **Huella:** `«Fase: n · Paso: ligera»: la skill`

#### 1.4.0-e · La dirección lanza cada fase con el modelo de su peso

- **Archivo:** `.claude/agents/direccion.md` (etapa 2).
- **Dónde:** cinco lugares de «Una meta» y «Reglas».
- **Texto:**
  - En «El plan», «Recibes dónde está el plan, cuántos bytes y las preguntas: se las presentas al autor» pasa a «Recibes dónde está el plan, cuántos bytes y las preguntas. Le presentas al autor una tabla con cada fase, su peso y la línea de por qué (el peso decide el modelo y lo autoriza con el plan), y las preguntas».
  - En «Cada fase», la viñeta «`Agent(desarrollo)` con «/fase n». Lo que vuelve son seis líneas o «Parado: por qué».» pasa a:

~~~~markdown
   - `Agent(desarrollo)` con el peso que la fase tiene en `plan.md` (sin peso, pesada), siempre con `model` y con esta primera línea (`CLAUDE.md` §2):

     | Fase | Primera línea | `model` |
     | --- | --- | --- |
     | ligera | «Fase: n · Paso: ligera» | `{{MODELO_LIGERA}}` |
     | pesada, 1.º | «Fase: n · Paso: implementa» | `{{MODELO_DESARROLLO}}` |
     | pesada, 2.º | «Fase: n · Paso: verifica», cuando «implementa» devolvió «Implementada» | `{{MODELO_VERIFICA}}` |
     | pesada cortada | «Fase: n · Paso: respaldo», si `{{MODELO_DESARROLLO}}` se quedó sin cuota a media fase | `{{MODELO_LIGERA}}` |

     Lo que vuelve son seis líneas, «Implementada: …» o «Parado: por qué». Si «verifica» para porque un fallo pide diseño, relanzas «implementa».
~~~~

  - En la misma lista, el encargo corto pasa a «Si algo falta, relanzas `desarrollo` con «Fase: n · Paso: encargo» y debajo el encargo corto («la fase n quedó parcial: falta X; corrige y devuelve el resumen»), con `{{MODELO_LIGERA}}` o `{{MODELO_VERIFICA}}`; en una pesada con la casilla sin marcar no es encargo: relanzas «implementa» o «verifica».».
  - En «El cierre de la meta», «`Agent(desarrollo)` con «/cerrar-fase» si la última fase no lo hizo;» pasa a «`Agent(desarrollo)` con «Paso: cerrar» y `{{MODELO_LIGERA}}` o `{{MODELO_VERIFICA}}` si la última fase no lo hizo; con la línea «Peso:» de cada reporte, le dices al autor cuántos pesos acertaron y cuántos respaldos hubo;».
  - En «Reglas», tras la de la negación del hook, agrega «- El trabajo de una fase va siempre en un `Agent` nuevo con su primera línea, nunca por `SendMessage`: el agente que sigue conserva el modelo con el que se lanzó.».
- **Huella:** `| pesada cortada |`

#### 1.4.0-f · `CLAUDE.md` dice de dónde sale el modelo

- **Archivo:** `CLAUDE.md` (etapa 1).
- **Dónde:** §2, el paso de «Las fases».
- **Texto:** «La dirección lanza a `desarrollo` con «/fase n»;» pasa a «La dirección lanza a `desarrollo` una fase por vez;», y al final del paso agrega «**El modelo sale del peso que el plan le dio a la fase:** una ligera va entera con `{{MODELO_LIGERA}}`; una pesada, en dos tiempos, «implementa» con `{{MODELO_DESARROLLO}}` y «verifica» con `{{MODELO_VERIFICA}}`. La primera línea de cada lanzamiento dice la fase y el paso («Fase: n · Paso: implementa»); `.claude/agents/direccion.md` trae la tabla.».
- **Huella:** `El modelo sale del peso`

#### 1.4.0-g · El reporte de cada fase dice si el peso acertó

- **Archivo:** `CLAUDE.md` (etapa 1).
- **Dónde:** §6, la lista del reporte completo, tras «qué quedó pendiente o dudoso».
- **Texto:** agrega la viñeta «- el peso: «Peso: planeado X · real Y · por qué». Real es pesada si verifica paró, si apareció una causa raíz nueva o si cambió lógica que el plan no preveía; si no, según el criterio de `planear`. Como dato, `git --no-optional-locks diff --shortstat HEAD -- . ':!*.md'`. Si corrió como respaldo, dilo;».
- **Huella:** `Peso: planeado X · real Y`

#### 1.4.0-h · El hook de la dirección revisa cada lanzamiento

- **Archivo:** `.claude/hooks/por_rol.py`, `.claude/hooks/test_hooks.py` y el frontmatter de `.claude/agents/direccion.md` (etapa 3).
- **Dónde:** no reemplaces el archivo: el proyecto pudo cambiar `ROLES` o sumar papeles. Son ocho piezas:
  1. El docstring, antes de «Con `claude --agent direccion`»: el párrafo de abajo.
  2. En CONFIGURACION, antes de `ROLES`: `MODELOS`.
  3. En `ROLES["direccion"]`: la clave `"lanza"` con los subagentes que la dirección lanza en este proyecto (los de su `tools: Agent(...)`).
  4. Tras `ESCRITURA = (...)`: `LANZAR = ("Agent", "Task")` y `MENSAJE = ("SendMessage",)`.
  5. Antes de `def quien_llama`: el bloque de abajo.
  6. En `decide`, tras `base = raiz(payload)`: la rama de abajo.
  7. Al final de `test_hooks.py`, antes de `if __name__`: las pruebas de abajo. Necesitan `import tempfile` y `from unittest import mock`.
  8. En el frontmatter de `direccion.md`, el `matcher` de su hook termina en `|Agent|SendMessage`.
- **Texto:**

  El docstring:

~~~~
Antes de Agent y SendMessage (solo los ve la direccion, que es quien lanza) mira el lanzamiento (ADR-004 del metodo):
- `lanza`: los subagentes que el papel puede lanzar; cualquier otro, o uno sin `subagent_type`, se niega;
- a `desarrollo`, la primera linea del prompt es el contrato «Fase: <n> · Paso: <paso>» (o «Paso: cerrar»), y el
  `model` tiene que ser el que toca al paso y al peso de la fase en el `plan.md` del spec activo (tabla PASOS);
- por SendMessage no va trabajo de una fase: un mensaje que empieza con el contrato se niega.
~~~~

  CONFIGURACION:

~~~~python
# los modelos de desarrollo (alias de `model`: fable, opus, sonnet, haiku), los mismos del frontmatter y de direccion.md
MODELOS = {"implementa": "{{MODELO_DESARROLLO}}", "ligera": "{{MODELO_LIGERA}}", "verifica": "{{MODELO_VERIFICA}}"}
~~~~

  El bloque:

~~~~python
# --- Lanzamientos de la direccion (ADR-004 del metodo) ---------------------------------------------------------------
# paso -> (peso que pide la fase: "pesada", "ligera", "cualquiera" o None si no lleva fase; los modelos que valen)
PASOS = {
    "implementa": ("pesada", lambda: {MODELOS["implementa"]}),
    "verifica": ("pesada", lambda: {MODELOS["verifica"]}),
    "ligera": ("ligera", lambda: {MODELOS["ligera"]}),
    "respaldo": ("pesada", lambda: {MODELOS["ligera"]}),  # valvula blanda: el reporte lo dice y el cierre lo cuenta
    "encargo": ("cualquiera", lambda: {MODELOS["ligera"], MODELOS["verifica"]}),
    "cerrar": (None, lambda: {MODELOS["ligera"], MODELOS["verifica"]}),
}
CONTRATO = re.compile(r"^(?:Fase:\s*(?P<id>\d+(?:\.\d+)*)\s*·\s*)?Paso:\s*(?P<paso>[a-z]+)$")
FORMA = "«Fase: <n> · Paso: implementa|verifica|ligera|respaldo|encargo» o «Paso: cerrar»"


def primera_linea(texto: str) -> str:
    for linea in str(texto or "").splitlines():
        if linea.strip():
            return linea.strip()
    return ""


def contrato(texto: str) -> tuple[str | None, str] | None:
    """(id de la fase o None, paso) si la primera linea es el contrato; None si no lo es."""
    m = CONTRATO.match(primera_linea(texto))
    return (m.group("id"), m.group("paso")) if m else None


def lineas_fuera_de_bloques(texto: str) -> list[str]:
    salida, dentro = [], False
    for linea in texto.splitlines():
        if linea.lstrip().startswith(("```", "~~~")):
            dentro = not dentro
            continue
        if not dentro:
            salida.append(linea)
    return salida


def peso(plan: str, fase: str) -> tuple[str | None, str]:
    """(«pesada», «ligera» o None si la fase no esta, y un aviso si su encabezado no trae un peso valido)."""
    hallados = []
    for linea in lineas_fuera_de_bloques(plan):
        m = re.match(r"^###\s+(?:Fase\s+)?(\d+(?:\.\d+)*)\s*·\s*(.*?)\s*$", linea)
        if m and m.group(1) == fase:
            hallados.append(m.group(2))
    if len(hallados) > 1:
        raise ValueError(f"`### {fase}` sale {len(hallados)} veces en plan.md")
    if not hallados:
        return None, f"no encontre `### {fase} · <nombre> — pesada|ligera` en plan.md"
    m = re.search(r"—\s*(pesada|ligera)$", hallados[0])
    if not m:
        return "pesada", f"no encontre peso valido (`— pesada|ligera`) en `### {fase}`: cuenta como pesada"
    return m.group(1), ""


def marcada(tareas: str, fase: str) -> bool:
    for linea in lineas_fuera_de_bloques(tareas):
        m = re.match(r"^\s*-\s*\[([ xX])\]\s*\**\s*(?:Fase\s+)?(\d+(?:\.\d+)*)\s*·", linea)
        if m and m.group(2) == fase:
            return m.group(1) in "xX"
    return False


def spec_activo(base: str) -> str:
    with open(os.path.join(base, "memory.md"), encoding="utf-8") as f:
        m = re.search(r"Spec activo:\s*`([^`]+)`", f.read())
    if not m:
        raise ValueError("memory.md no dice «Spec activo: `specs/NNN-nombre/`»")
    return os.path.join(base, m.group(1).strip().rstrip("/"))


def leer(ruta: str) -> str:
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def decide_lanzamiento(rol: str, entrada: dict, base: str) -> str | None:
    try:
        return revisa_lanzamiento(rol, entrada, base)
    except (OSError, ValueError) as exc:  # falla cerrado, pero diciendo que falto
        return f"No pude revisar el lanzamiento ({exc}): se niega."


def revisa_lanzamiento(rol: str, entrada: dict, base: str) -> str | None:
    lanza = ROLES[rol].get("lanza") or []
    tipo = str(entrada.get("subagent_type") or "").split(":")[-1].strip()
    if tipo not in lanza:
        return f"{rol} lanza solo a {', '.join(lanza) or 'nadie'} (pidio {tipo or 'general-purpose'!r})."
    if tipo != "desarrollo":
        return None
    hallado = contrato(entrada.get("prompt", ""))
    if not hallado:
        return f"A desarrollo, la primera linea del prompt es {FORMA}."
    fase, paso = hallado
    if paso not in PASOS:
        return f"Paso {paso!r} desconocido; la primera linea es {FORMA}."
    pide, validos = PASOS[paso][0], {m.strip().lower() for m in PASOS[paso][1]()}
    if (pide is None) != (fase is None):
        return f"El paso {paso} {'no lleva' if pide is None else 'lleva'} fase; la primera linea es {FORMA}."
    modelo = str(entrada.get("model") or "").strip().lower()
    if not modelo:
        return f"Falta `model` en el lanzamiento: el paso {paso} va con {' o '.join(sorted(validos))}."
    aviso = ""
    if fase is not None:
        carpeta = spec_activo(base)
        tiene, aviso = peso(leer(os.path.join(carpeta, "plan.md")), fase)
        if paso == "encargo":
            if tiene != "ligera" and not marcada(leer(os.path.join(carpeta, "tasks.md")), fase):
                return (f"La fase {fase} es pesada y su casilla no esta marcada: va con «Paso: implementa» o "
                        f"«Paso: verifica», no como encargo.{' ' + aviso if aviso else ''}")
        elif tiene is None and pide == "ligera":
            return f"La fase {fase} no tiene peso en plan.md ({aviso}); sin peso cuenta como pesada."
        elif (tiene or "pesada") != pide:
            return (f"La fase {fase} es {tiene or 'pesada'} y el paso {paso} es de una {pide}."
                    f"{' ' + aviso if aviso else ''}")
    if modelo not in validos:
        return f"El paso {paso} va con {' o '.join(sorted(validos))}, no con {modelo}.{' ' + aviso if aviso else ''}"
    return None
~~~~

  La rama de `decide`:

~~~~python
    if herramienta in LANZAR:
        return decide_lanzamiento(rol, entrada, base)
    if herramienta in MENSAJE:
        if contrato(entrada.get("message") or entrada.get("content") or ""):
            return "El trabajo de una fase va en un Agent nuevo con su contrato, no por SendMessage."
        return None
~~~~

  Las pruebas:

~~~~python
PLAN = """# Plan — Meta 001

## Fases

### Fase 8 · El aviso corto — ligera
### Fase 83 · La regla nueva — pesada
### 8.1 · Un ajuste de textos — ligera
### 83.7 · Hueso relleno en el panel — pesada
### Fase 9 · Sin peso escrito
### Fase 10 · Con guion corto - ligera

```
### Fase 11 · Un ejemplo dentro de un bloque — ligera
```
"""
TAREAS = """Plan autorizado por el autor el 2026-12-21.

- [x] **Fase 83 · La regla nueva.** Criterio: *el del plan.*
- [ ] **83.7 · Hueso relleno en el panel.** Criterio: *el del plan.*
"""
M = por_rol.MODELOS


class Lanzamientos(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.base = self.dir.name.replace("\\", "/")
        os.makedirs(os.path.join(self.base, "specs", "001-x"))
        for nombre, texto in (("memory.md", "- Spec activo: `specs/001-x/`.\n"),
                              ("specs/001-x/plan.md", PLAN), ("specs/001-x/tasks.md", TAREAS)):
            with open(os.path.join(self.base, nombre), "w", encoding="utf-8") as f:
                f.write(texto)
        self.env = mock.patch.dict(os.environ, {}, clear=False)
        self.env.start()
        os.environ.pop("CLAUDE_PROJECT_DIR", None)  # la raiz sale del cwd del JSON

    def tearDown(self):
        self.env.stop()
        self.dir.cleanup()

    def lanza(self, prompt, model=None, tipo="desarrollo", herramienta="Agent"):
        entrada = {"prompt": prompt, "subagent_type": tipo, "description": "x"}
        if model:
            entrada["model"] = model
        return por_rol.decide("direccion", {"tool_name": herramienta, "tool_input": entrada, "cwd": self.base})

    def test_cada_paso_con_su_modelo_pasa(self):
        for prompt, model in [("Fase: 83 · Paso: implementa", M["implementa"]),
                              ("Fase: 83 · Paso: verifica\nmira la nota", M["verifica"]),
                              ("Fase: 8 · Paso: ligera", M["ligera"]), ("Fase: 83.7 · Paso: respaldo", M["ligera"]),
                              ("Fase: 8.1 · Paso: encargo\nfalta X", M["verifica"]),
                              ("Fase: 83 · Paso: encargo", M["ligera"]), ("Paso: cerrar", M["verifica"])]:
            self.assertIsNone(self.lanza(prompt, model), prompt)

    def test_sin_contrato_sin_model_o_con_otro_modelo_niega(self):
        self.assertIn("primera linea", self.lanza("/fase 83 implementa", M["implementa"]))
        self.assertIn("Falta `model`", self.lanza("Fase: 83 · Paso: implementa"))
        self.assertIsNotNone(self.lanza("Fase: 83 · Paso: verifica", "haiku"))
        self.assertIsNotNone(self.lanza("Fase: 83 · Paso: dale", M["ligera"]))
        self.assertIsNotNone(self.lanza("Paso: implementa", M["implementa"]))
        self.assertIsNotNone(self.lanza("Fase: 8 · Paso: cerrar", M["verifica"]))

    def test_el_paso_tiene_que_ser_del_peso_de_la_fase(self):
        self.assertIsNotNone(self.lanza("Fase: 83 · Paso: ligera", M["ligera"]))
        self.assertIsNotNone(self.lanza("Fase: 8 · Paso: implementa", M["implementa"]))
        self.assertIsNotNone(self.lanza("Fase: 8 · Paso: respaldo", M["ligera"]))

    def test_una_pesada_sin_marcar_no_va_como_encargo(self):
        self.assertIn("implementa", self.lanza("Fase: 83.7 · Paso: encargo", M["ligera"]))

    def test_cerrar_nunca_con_el_modelo_de_implementa(self):
        with mock.patch.dict(por_rol.MODELOS, {"implementa": "fable", "ligera": "sonnet", "verifica": "sonnet"}):
            self.assertIsNotNone(self.lanza("Paso: cerrar", "fable"))
            self.assertIsNone(self.lanza("Paso: cerrar", "sonnet"))
        with mock.patch.dict(por_rol.MODELOS, {"implementa": "opus", "ligera": "opus", "verifica": "opus"}):
            self.assertIsNone(self.lanza("Paso: cerrar", "opus"))

    def test_el_id_coincide_exacto(self):
        # 8 es ligera; 83 y 8.1 no se confunden con ella, ni 83.7 con 83
        self.assertIsNone(self.lanza("Fase: 8 · Paso: ligera", M["ligera"]))
        self.assertIsNone(self.lanza("Fase: 8.1 · Paso: ligera", M["ligera"]))
        self.assertIsNotNone(self.lanza("Fase: 83 · Paso: ligera", M["ligera"]))
        self.assertIsNone(self.lanza("Fase: 83.7 · Paso: implementa", M["implementa"]))

    def test_sin_peso_cuenta_como_pesada_y_lo_dice(self):
        self.assertIsNone(self.lanza("Fase: 9 · Paso: implementa", M["implementa"]))
        self.assertIn("peso valido", self.lanza("Fase: 9 · Paso: ligera", M["ligera"]))
        self.assertIn("peso valido", self.lanza("Fase: 10 · Paso: ligera", M["ligera"]))  # «-» no es «—»

    def test_lo_de_un_bloque_de_codigo_no_cuenta_y_la_fase_que_falta_tampoco(self):
        self.assertIn("no encontre", self.lanza("Fase: 11 · Paso: ligera", M["ligera"]))
        self.assertIsNone(self.lanza("Fase: 12 · Paso: implementa", M["implementa"]))

    def test_un_id_repetido_niega(self):
        with open(os.path.join(self.base, "specs/001-x/plan.md"), "a", encoding="utf-8") as f:
            f.write("### 8.1 · Otra vez — pesada\n")
        self.assertIn("2 veces", self.lanza("Fase: 8.1 · Paso: ligera", M["ligera"]))

    def test_sin_plan_o_sin_spec_activo_niega(self):
        os.remove(os.path.join(self.base, "specs/001-x/plan.md"))
        self.assertIn("No pude revisar", self.lanza("Fase: 83 · Paso: implementa", M["implementa"]))
        with open(os.path.join(self.base, "memory.md"), "w", encoding="utf-8") as f:
            f.write("- Ningun spec activo.\n")
        self.assertIn("Spec activo", self.lanza("Fase: 83 · Paso: implementa", M["implementa"]))
        self.assertIsNone(self.lanza("Paso: cerrar", M["ligera"]))  # cerrar no lee el plan

    def test_solo_sus_subagentes_con_o_sin_prefijo(self):
        self.assertIsNone(self.lanza("Fase: 83 · Paso: implementa", M["implementa"], tipo="metodo:desarrollo"))
        self.assertIsNone(self.lanza("/planear 001-x", tipo="planificacion"))
        self.assertIsNotNone(self.lanza("haz la fase 83", M["implementa"], tipo="general-purpose"))
        self.assertIsNotNone(self.lanza("haz la fase 83", M["implementa"], tipo=None))
        self.assertIsNotNone(por_rol.decide("desarrollo", {"tool_name": "Agent", "cwd": self.base,
                                                           "tool_input": {"subagent_type": "pruebas"}}))

    def test_por_sendmessage_no_va_una_fase(self):
        msg = lambda texto: {"tool_name": "SendMessage", "cwd": self.base, "tool_input": {"to": "a1", "message": texto}}
        self.assertIsNotNone(por_rol.decide("direccion", msg("Fase: 83 · Paso: verifica")))
        self.assertIsNone(por_rol.decide("direccion", msg("¿ya terminaste?")))
~~~~

  Corre las pruebas de los hooks (§3) antes de dar el cambio por hecho. Si el proyecto prueba el `matcher` exacto de sus agentes en sus propias pruebas, esa prueba va a fallar: díselo al autor, no la cambies tú.
- **Huella:** `def decide_lanzamiento`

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
