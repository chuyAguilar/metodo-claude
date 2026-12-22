"""Hook de rol PreToolUse. Cada agente de `.claude/agents/` lo declara en su frontmatter con su papel como argumento
(`por_rol.py pruebas`) y corre solo mientras ese agente trabaja, ademas de `sin_privados.py`, que vale para todos.

Antes de Edit, MultiEdit, Write, NotebookEdit, Bash y PowerShell niega lo que no es del papel (tabla ROLES):
- `escribe`: si no es None, las unicas rutas que el papel puede escribir (todo lo demas se niega);
- `nunca`: rutas que el papel no escribe nunca;
- `nunca_nombre`: nombres de archivo que no escribe en ningun sitio (p. ej. `spec.md` para planificacion);
- `git_solo_lectura`: todo git que no sea de lectura se niega;
- `sin_suite`: no corre la suite (dos suites a la vez no caben, y planificacion no mide: lo pide como fase).

Antes de Agent y SendMessage (solo los ve la direccion, que es quien lanza) mira el lanzamiento (ADR-004 del metodo):
- `lanza`: los subagentes que el papel puede lanzar; cualquier otro, o uno sin `subagent_type`, se niega;
- a `desarrollo`, la primera linea del prompt es el contrato «Fase: <n> · Paso: <paso>» (o «Paso: cerrar»), y el
  `model` tiene que ser el que toca al paso y al peso de la fase en el `plan.md` del spec activo (tabla PASOS);
- por SendMessage no va trabajo de una fase: un mensaje que empieza con el contrato se niega.

Con `claude --agent direccion`, los hooks de la direccion corren tambien sobre sus subagentes: si el payload dice que
quien llama es otro papel (`agent_type`), este hook se aparta y decide el del subagente.

Reglas: solo biblioteca estandar; falla cerrado (sin rol, rol desconocido o error = niega).
Lo que no mira hoy: escrituras que hace un programa por dentro (`python guion.py` que escribe en src/). Va al BACKLOG.
"""
from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sin_privados  # noqa: E402  # el partir comandos vive ahi; aqui solo decido por papel

# --- CONFIGURACION (la rellena iniciar-proyecto) -------------------------------------------------------------------
CODIGO = ["src/", "tests/"]  # lo que escribe solo desarrollo (con su manifiesto: pyproject.toml, package.json...)
MANIFIESTOS = ["pyproject.toml"]
SUITE = [r"\bpytest\b", r"-m\s+pytest\b"]  # patrones que reconocen que un comando corre la suite

# los modelos de desarrollo (alias de `model`: fable, opus, sonnet, haiku), los mismos del frontmatter y de direccion.md
MODELOS = {"implementa": "{{MODELO_DESARROLLO}}", "ligera": "{{MODELO_LIGERA}}", "verifica": "{{MODELO_VERIFICA}}"}

ROLES = {
    "direccion": {"escribe": None, "nunca": CODIGO + MANIFIESTOS + ["docs/PRUEBAS.md"],
                  "lanza": ["planificacion", "desarrollo", "pruebas"]},
    "planificacion": {"escribe": ["specs/"], "nunca_nombre": ["spec.md"], "git_solo_lectura": True,
                      "sin_suite": True},
    "desarrollo": {"escribe": None, "nunca": ["docs/PRUEBAS.md", "Claude outputs/pruebas/", "docs/constitution.md"]},
    "pruebas": {"escribe": ["docs/PRUEBAS.md", "Claude outputs/pruebas/"], "git_solo_lectura": True},
}
# ------------------------------------------------------------------------------------------------------------------

ESCRITURA = ("Edit", "MultiEdit", "Write", "NotebookEdit")
LANZAR = ("Agent", "Task")
MENSAJE = ("SendMessage",)
COMANDOS = ("Bash", "PowerShell")
GIT_LECTURA = {"log", "status", "diff", "show", "blame", "rev-parse", "ls-files", "grep", "describe", "shortlog"}
PROGRAMAS_QUE_ESCRIBEN = {"rm", "mv", "cp", "touch", "mkdir", "rmdir", "tee", "truncate", "ln",
                          "remove-item", "move-item", "copy-item", "new-item", "set-content", "add-content",
                          "out-file"}
SEPARADORES = {";", "&&", "||", "|", "&", "(", ")"}


def raiz(payload: dict) -> str:
    return (os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or os.getcwd()).replace("\\", "/").rstrip("/")


def relativa(ruta: str, base: str) -> str | None:
    """La ruta relativa a la raiz, con / y en minusculas; None si cae fuera del repo o sube con `..`."""
    r = ruta.strip().strip("'\"").replace("\\", "/")
    if re.match(r"^/[a-zA-Z]/", r):  # /c/Dev/... de Git Bash
        r = r[1] + ":" + r[2:]
    b = base
    if re.match(r"^/[a-zA-Z]/", b):
        b = b[1] + ":" + b[2:]
    if re.match(r"^[a-zA-Z]:/", r) or r.startswith("/"):
        if not r.lower().startswith(b.lower() + "/"):
            return None
        r = r[len(b) + 1:]
    partes = []
    for p in r.split("/"):
        if p in ("", "."):
            continue
        if p == "..":
            if not partes:
                return None
            partes.pop()
        else:
            partes.append(p)
    return "/".join(partes).lower()


def cae_en(rel: str, sitio: str) -> bool:
    s = sitio.replace("\\", "/").lower()
    if s.endswith("/"):
        return rel.startswith(s) or rel + "/" == s
    return rel == s


def prohibida(rol: str, ruta: str, base: str) -> bool:
    reglas = ROLES[rol]
    rel = relativa(ruta, base)
    if rel is None:  # fuera del repo
        return reglas.get("escribe") is not None
    if any(rel.split("/")[-1] == n.lower() for n in reglas.get("nunca_nombre", [])):
        return True
    if any(cae_en(rel, s) for s in reglas.get("nunca", [])):
        return True
    permitidas = reglas.get("escribe")
    return permitidas is not None and not any(cae_en(rel, s) for s in permitidas)


def tramos(comando: str) -> list[list[str]]:
    """El comando partido en tramos por `;`, `&&`, `|`..., cada uno como lista de tokens."""
    salida, actual = [], []
    for t in sin_privados.tokens(comando):
        if t in SEPARADORES:
            if actual:
                salida.append(actual)
            actual = []
        else:
            actual.append(t)
    if actual:
        salida.append(actual)
    return salida


def destinos(comando: str) -> list[str]:
    """Las rutas que un comando parece escribir: redirecciones, `sed -i`, rm/mv/cp/tee/... y sus equivalentes en PS."""
    salida = []
    for tramo in tramos(comando):
        for i, t in enumerate(tramo):
            if t in (">", ">>") and i + 1 < len(tramo) and tramo[i + 1] not in ("&1", "&2", "/dev/null", "$null"):
                if not tramo[i + 1].startswith("&"):
                    salida.append(tramo[i + 1])
        programa = os.path.basename(tramo[0]).lower() if tramo else ""
        if programa in ("timeout",) and len(tramo) > 2:
            programa = os.path.basename(tramo[2]).lower()
        args = [a for a in tramo[1:] if not a.startswith("-") and a not in (">", ">>")]
        if programa in PROGRAMAS_QUE_ESCRIBEN:
            salida += args
        if programa == "sed" and any(a.startswith("-i") for a in tramo):
            salida += args[1:]
    return salida


def git_subcomandos(comando: str) -> list[str]:
    subs = []
    for tramo in tramos(comando):
        for i, t in enumerate(tramo):
            if os.path.basename(t).lower() in ("git", "git.exe"):
                resto = tramo[i + 1:]
                j = 0
                while j < len(resto) and resto[j].startswith("-"):
                    j += 2 if resto[j] in ("-C", "-c") else 1
                subs.append(resto[j].lower() if j < len(resto) else "")
                break
    return subs


def corre_suite(comando: str) -> bool:
    return any(re.search(p, comando) for p in SUITE)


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


def quien_llama(payload: dict) -> str | None:
    return payload.get("agent_type") or None


def decide(rol: str | None, payload: dict) -> str | None:
    if rol not in ROLES:
        return f"Hook de rol sin papel valido ({rol!r}); papeles: {', '.join(ROLES)}."
    llama = quien_llama(payload)
    if llama in ROLES and llama != rol:
        return None  # es un subagente: decide su propio hook
    herramienta = payload.get("tool_name", "")
    entrada = payload.get("tool_input") or {}
    base = raiz(payload)
    if herramienta in LANZAR:
        return decide_lanzamiento(rol, entrada, base)
    if herramienta in MENSAJE:
        if contrato(entrada.get("message") or entrada.get("content") or ""):
            return "El trabajo de una fase va en un Agent nuevo con su contrato, no por SendMessage."
        return None
    if herramienta in ESCRITURA:
        ruta = entrada.get("file_path") or entrada.get("notebook_path") or ""
        if prohibida(rol, ruta, base):
            return f"`{ruta}` no es del papel de {rol}."
        return None
    if herramienta in COMANDOS:
        comando = str(entrada.get("command", ""))
        reglas = ROLES[rol]
        if reglas.get("git_solo_lectura"):
            for sub in git_subcomandos(comando):
                if sub not in GIT_LECTURA:
                    return f"{rol} usa git solo de lectura (`git {sub}` no lo es)."
        if reglas.get("sin_suite") and corre_suite(comando):
            return f"{rol} no corre la suite: lo que haya que medir se pide como fase de desarrollo."
        for d in destinos(comando):
            if prohibida(rol, d, base):
                return f"El comando escribe `{d}`, que no es del papel de {rol}."
    return None


def main() -> int:
    try:
        rol = sys.argv[1] if len(sys.argv) > 1 else None
        payload = json.loads(sys.stdin.read() or "{}")
        motivo = decide(rol, payload)
    except Exception as exc:  # falla cerrado
        motivo = f"por_rol.py fallo ({type(exc).__name__}): se niega la herramienta."
    if motivo:
        sin_privados.niega(motivo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
