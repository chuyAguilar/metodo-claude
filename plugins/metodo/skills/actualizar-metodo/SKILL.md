---
name: actualizar-metodo
description: Lleva la versión más nueva del método a un proyecto sin cortar el trabajo a la mitad. Revisa en qué va la sesión, elige el momento seguro para pausar (la fase cerrada y con su commit), actualiza el plugin y guía al autor con los comandos exactos, por la actualización y de vuelta al desarrollo. Úsala cuando el autor pida «actualiza el método», «quiero actualizar el método», «trae la versión nueva del método» o la invoque por nombre. La dirección la corre cuando el autor la escribe.
disable-model-invocation: true
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash(git --no-optional-locks status *)
  - Bash(git --no-optional-locks log *)
  - Bash(git --no-optional-locks diff *)
  - Bash(git --no-optional-locks stash list *)
  - Bash(claude plugin list *)
  - Bash(claude plugin marketplace update *)
  - Bash(claude plugin update *)
---

# Actualizar el método sin cortar el trabajo

El autor no quiere preguntar si es buen momento para actualizar. Tú decides cuándo pausar, haces todo lo que se pueda desde aquí y lo guías en lo demás, con cada comando listo para pegar, hasta que vuelve a trabajar donde iba.

## Reglas

- **Lo que no puedes hacer tú, y por qué.** El autor interviene solo en esto. Díselo así cuando le toque:
  1. `/metodo:actualizar-proyecto` solo lo puede escribir él: una skill no corre otra.
  2. Claude Code carga el plugin nuevo, los agentes y los hooks al arrancar. Por eso hay dos reinicios: uno para que entre el plugin nuevo y otro para que la dirección cargue sus archivos actualizados.
  3. Los commits los hace él.
- **No cortes una fase.** Nunca pauses con un subagente trabajando, con una fase a medias o con una fase sin su commit.
- **No toques las plantillas ni `.claude/`.** Eso lo hace `actualizar-proyecto`, con su propuesta y el «autorizado» del autor. Tampoco hagas commit, push ni stash. `git` va siempre con `--no-optional-locks`.
- **Los comandos.** Cada uno va en su bloque, con dónde se corre: «terminal» (PowerShell en Windows, la shell en Linux o macOS) o «dentro de Claude Code». Lleva la ruta absoluta del proyecto, la de esta sesión. Usa los nombres tal como el autor escribió este comando: si lo escribió sin `metodo:` (la skill llega por symlink), los demás también van sin prefijo (`/actualizar-proyecto`, `/retomar`).
- **Número con título.** Toda meta, fase, entrada del BACKLOG o ADR lleva su número y su título corto: «fase 3.2 · Las tablas con salto de página».

## 1. Diagnóstico

1. **¿Usa el método?** Si no hay `memory.md` ni `.claude/agents/`, di en una línea que el proyecto no usa el método y que se monta con `/metodo:iniciar-proyecto`, y para.
2. **La versión del proyecto.** En `.claude/metodo.json`, `plantillas` y `etapa`. Si no existe, es anterior a la 1.3.0, y la etapa es 3 si existe `.claude/hooks/por_rol.py`, 2 si existe `.claude/agents/direccion.md` y 1 si no.
3. **El plugin.** Corre `claude plugin list`.
   - Si aparece `metodo@<marketplace>`, corre `claude plugin marketplace update <marketplace>` y `claude plugin update metodo@<marketplace>`, y anota la versión que queda. Si un comando falla o sale negado (sin red, sin permiso), dale los dos al autor para la terminal y sigue cuando diga que ya.
   - Si no aparece, las skills llegan por symlink o con `--plugin-dir` y ya están al día con su repo: no hay plugin que actualizar. En ese caso la versión no se puede comparar; sigue.
4. **¿Hay algo nuevo?** Si la versión del plugin es igual a `plantillas` y el plugin no cambió en el paso 3, el proyecto ya está al día. Dilo en una línea («El proyecto ya tiene el método 1.4.0; sigue trabajando») y para.
5. **En qué va el trabajo.** Lee `memory.md` («Dónde estamos», «Siguiente», «Spec activo»). Del spec activo lee `tasks.md`: la línea 1, la casilla en curso y las `[x]` con su commit. Corre `git --no-optional-locks status --short --branch`, `git --no-optional-locks log --oneline -5` y `git --no-optional-locks stash list`. Si en esta sesión lanzaste un subagente que no ha vuelto, cuenta como fase en curso.

## 2. El momento

| Lo que ves | Cuándo se pausa | Qué haces |
| --- | --- | --- |
| Árbol limpio, y la última fase `[x]` con su commit en git, o la meta cerrada, el plan esperando autorización o sin spec activo | Ahora | §3 |
| Una fase sin marcar cuyo código ya tiene su commit, con el árbol limpio, que solo espera una prueba a mano del autor | Ahora: esperar no protege nada | §3; en «Ibas en» di qué prueba le falta |
| Una fase en curso (casilla sin marcar, trabajo en el árbol o un subagente trabajando), incluida una pesada entre «implementa» y «verifica» | Al cerrar esa fase | Sigue el flujo normal hasta que el autor haga su commit, sin lanzar la fase siguiente |
| Una fase `[x]` sin su commit | Después del commit | Dale el bloque `git add … && git commit …` que trae su reporte y espera a verlo en `git log` |
| Cambios sin commit que no son de una fase | Cuando el autor decida | Dile cuáles son y dale dos opciones con su comando: commitearlos o guardarlos con `git stash` |

Si toca esperar, díselo en una línea: «Actualizo el método al cerrar la fase 3.2 · Las tablas con salto de página; sigo con ella». Cuando veas el commit en git, pasa a §3 sin que te lo vuelva a pedir.

## 3. La pausa guiada

Con el árbol limpio, tu última respuesta es esta, sin nada después. `<ruta>` es la ruta absoluta del proyecto. El paso 3 usa `claude --agent direccion` si la etapa es 2 o 3, y solo `claude` si es 1.

~~~
**El método pasa de la <plantillas> a la <versión del plugin>.** Ibas en: <meta con título> — <la fase siguiente con nombre>.

**1 · Sal de esta sesión** (dentro de Claude Code):
```
/exit
```

**2 · Actualiza el proyecto** (terminal):
```
cd "<ruta>"
claude "/metodo:actualizar-proyecto"
```
Te enseña qué cambia en cada archivo. Elige aplicar y acepta los permisos para `.claude/`. Al final te da el commit: pégalo ahí mismo con `!` delante (`! git add … && git commit -m "…"`) y sal con `/exit`. Si dice que no falta nada, sal sin commit.

**3 · Vuelve a trabajar** (terminal):
```
claude --agent direccion "/metodo:retomar"
```
La línea del tiempo te dice dónde ibas y el comando para seguir.
~~~
