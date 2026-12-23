# metodo-claude

Nuestra forma de trabajo con Claude Code, como plugin. Pasos para Windows: los comandos van en **PowerShell**, salvo donde dice «dentro de Claude Code».

## 1. Instalar Git for Windows

Descárgalo de <https://git-scm.com/downloads/win> e instálalo con las opciones por defecto. Comprueba:

```powershell
git --version
```

## 2. Instalar Python (opcional, solo para los hooks)

Descárgalo de <https://www.python.org/downloads/> y marca **«Add python.exe to PATH»**. Comprueba:

```powershell
python --version
```

## 3. Instalar Claude Code

```powershell
irm https://claude.ai/install.ps1 | iex
```

El instalador **no siempre agrega Claude Code al PATH**. Este bloque lo agrega solo si falta (no duplica nada) y lo recarga en esta ventana:

```powershell
$dir = "$env:USERPROFILE\.local\bin"
$userPath = [Environment]::GetEnvironmentVariable("Path","User")
if ($userPath -notlike "*$dir*") { [Environment]::SetEnvironmentVariable("Path", "$userPath;$dir", "User") }
$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")
claude --version
```

Tiene que imprimir algo como `2.1.xxx (Claude Code)`. Si sigue diciendo «claude no se reconoce…», comprueba que se instaló (debe decir `True`) y, si dice `False`, repite el instalador:

```powershell
Test-Path "$env:USERPROFILE\.local\bin\claude.exe"
```

Si usas la terminal dentro de VS Code u otro editor, cierra y vuelve a abrir el editor.

**Si dice «la ejecución de scripts está deshabilitada…»:** permite los scripts para tu usuario (responde S o Y) y repite este paso:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## 4. Iniciar sesión

```powershell
claude
```

Se abre el navegador. Entra con tu cuenta de Claude (Pro, Max o Team) y vuelve a la terminal.

## 5. Solo si el repo es privado: acceso a GitHub

- Pide que te añadan como colaborador del repo.
- Instala GitHub CLI y autentícate:

```powershell
winget install GitHub.cli
gh auth login
```

## 6. Instalar el método

Dentro de Claude Code, **un comando a la vez** (pega uno, Enter, espera a que termine, y luego el otro):

```text
/plugin marketplace add chuyAguilar/metodo-claude
```

```text
/plugin install metodo@metodo-claude
```

Si se abre una ventana «Add Marketplace» pidiendo la fuente, escribe solo `chuyAguilar/metodo-claude` y Enter. Si dice que no lo encuentra (repo privado), usa la URL completa: `https://github.com/chuyAguilar/metodo-claude.git`.

Sal con `/exit` y vuelve a abrir con `claude`.

## 7. Usarlo en un proyecto

```powershell
cd C:\ruta\de\tu\proyecto
git init
claude
```

Dentro de Claude Code:

```text
/metodo:iniciar-proyecto
```

Claude te hará preguntas y te propondrá cada etapa. Respondes **«autorizado»**, haces el commit que te propone y respondes **«commiteado»**.

## 8. El día a día (a partir de la etapa 2)

```powershell
claude --agent direccion
```

Si vuelves al proyecto y no recuerdas dónde ibas, dentro de Claude Code:

```text
/metodo:retomar
```

Te dice qué está pasando, qué sigue y qué espera de ti. Solo lee: no cambia nada.

### Antes de presentar un avance

```text
/metodo:checkpoint
```

Te dice qué se hizo desde el último avance que presentaste, en lenguaje para presentar, y qué está a medias. Después de presentar, márcalo:

```text
/metodo:checkpoint marcar "Avance a dirección: el exportador PDF"
```

Te da el comando que deja la marca en git. La primera vez, si ya habías presentado antes, dile la fecha: `/metodo:checkpoint marcar "Avance a dirección" 2026-12-15`.

## 9. Cuando haya cambios del método

Te avisarán con el número de la versión nueva (por ejemplo, «ya está la 1.1.0»).

**La forma corta.** En la sesión donde trabajas, también en la de dirección, escribe:

```text
/metodo:actualizar-metodo
```

Revisa en qué vas, espera a que la fase en curso tenga su commit, actualiza el plugin y te da los comandos para pegar hasta que vuelvas a trabajar donde ibas. Si prefieres hacerlo a mano, o si tu versión del plugin todavía no trae ese comando, sigue estos pasos.

**A mano.** En PowerShell, uno a la vez:

```powershell
claude plugin marketplace update metodo-claude
```

```powershell
claude plugin update metodo@metodo-claude
```

El primero trae la lista nueva; el segundo instala la versión nueva. Si dice «already at the latest version», ya la tenías. Cierra y vuelve a abrir Claude Code.

Eso actualiza el plugin, pero **no los proyectos que ya montaste**: sus `CLAUDE.md`, agentes y skills son copias. En cada uno, con el árbol limpio (todo commiteado), abre `claude` (sesión normal, no `--agent direccion`) y escribe:

```text
/metodo:actualizar-proyecto
```

Te muestra qué le falta al proyecto y el cambio exacto en cada archivo, sin pisar lo que el proyecto ajustó. Aplica solo lo que autorices; Claude Code te pedirá permiso para escribir en `.claude/`. Al final, el commit lo haces tú.

## Si algo falla

```powershell
claude doctor
claude update
```

---

**Para quien mantiene el repo:** la skill está en `plugins/metodo/skills/iniciar-proyecto/`. Para que el equipo reciba los cambios, sube `version` **solo** en `plugins/metodo/.claude-plugin/plugin.json` (la entrada de `.claude-plugin/marketplace.json` no lleva `version`) y valida con `claude plugin validate .`. Sin subir la versión, nadie recibe nada. El detalle está en `CLAUDE.md` y en ADR-001 de `docs/DECISIONS.md`.
