---
name: checkpoint
description: Marca en git cada vez que el autor presenta un avance y le dice con exactitud qué se hizo desde el último, para no repetir lo ya presentado. «/metodo:checkpoint» solo lee y resume lo nuevo desde la última marca; «/metodo:checkpoint marcar "<a quién y qué>"» registra el avance de hoy (o de una fecha pasada) con un tag `checkpoint/AAAA-MM-DD`. Úsala cuando el autor pida «¿qué hay desde el último avance?», «voy a presentar», «me pidieron avances», «marca este avance» o la invoque por nombre. Sirve también en proyectos sin el método.
disable-model-invocation: true
argument-hint: "[marcar \"<a quién y qué>\"] [AAAA-MM-DD]"
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash(git --no-optional-locks status *)
  - Bash(git --no-optional-locks log *)
  - Bash(git --no-optional-locks diff *)
  - Bash(git --no-optional-locks show *)
  - Bash(git --no-optional-locks tag --list *)
  - Bash(git --no-optional-locks remote *)
---

# Checkpoint: qué se hizo desde el último avance

El autor presenta avances a sus superiores, que no son técnicos, y necesita saber con exactitud qué es nuevo desde la última vez para no repetir lo ya presentado. Cada avance queda como un tag anotado de git, `checkpoint/AAAA-MM-DD`, en el commit de ese momento; su mensaje es lo que se presentó. El tag es la única fuente: el archivo en `Claude outputs/checkpoints/` es una copia de trabajo para pegar en la presentación, fuera de git.

## Reglas

- **Solo lees git.** Siempre con `--no-optional-locks`. El tag y su push los corre el autor: le das el bloque listo para pegar.
- **Sin inventar.** Cada punto sale de un commit, de una casilla de `tasks.md`, de un ADR o del BACKLOG, y lleva su referencia.
- **Cuenta solo lo que tiene commit.** Lo que está en el árbol sin commit, o una fase en curso, va aparte, como «en curso», y nunca como hecho.
- **Dos niveles de texto.** Cada punto, en lenguaje llano para quien no es técnico: el resultado y no el cómo, sin jerga ni códigos. Al final de la línea, entre paréntesis, la referencia para el autor: «(fase 3.2 · Las tablas con salto de página, `a1b2c3d`)».
- **Nunca** pongas datos de pacientes, nombres de personas, secretos ni rutas privadas.

## 1. La última marca

1. `git --no-optional-locks tag --list "checkpoint/*" --sort=-refname`. La primera es la última. Si hay dos del mismo día, la segunda lleva `-2`.
2. Su mensaje y su commit: `git --no-optional-locks tag --list <tag> --format="%(contents)"` y `git --no-optional-locks log -1 --format="%h %ad" --date=short <tag>`.
3. **Si no hay ninguna,** es el primer checkpoint. Con `marcar`, cuenta desde el inicio del proyecto, sin preguntar: lo presentado es todo lo anterior. Sin argumentos, pregunta con `AskUserQuestion` desde cuándo contar: desde el inicio del proyecto, o desde la fecha del último avance que presentó, y sugiérele que lo marque con `marcar "<a quién y qué>" <fecha>`. El punto de una fecha es `git --no-optional-locks log -1 --before="<fecha> 23:59" --format="%h %ad" --date=short`.

## 2. Lo nuevo desde la marca

Lee, entre el commit de la marca y `HEAD`:

1. `git --no-optional-locks log --reverse --format="%h %ad %s" --date=short <marca>..HEAD`.
2. De `specs/*/tasks.md`, las fases `[x]` cuyo commit está en esa lista, y las metas que quedaron cerradas (todas sus fases `[x]`). El título de cada meta sale de su `spec.md`.
3. `git --no-optional-locks diff <marca>..HEAD -- docs/DECISIONS.md docs/BACKLOG.md`: los ADR nuevos y las entradas del BACKLOG que se cerraron o se abrieron.
4. `git --no-optional-locks status --short` y la casilla en curso de `tasks.md`: lo que va en «En curso».

Junta los commits que son de la misma fase en un solo punto. Un commit suelto, sin fase, es un punto si cambia algo que se ve («Corrige el login que no recordaba la sesión»). Los de mantenimiento (formato, docs internos, versiones) se cuentan en una línea, sin detalle.

## 3. La respuesta

**Sin argumentos** (solo mira). Este formato, sin nada antes:

```
## <proyecto> · desde el checkpoint <fecha> (<a quién, de su mensaje>)

**Nuevo desde entonces** (<n> puntos, <n> commits):
- <resultado en lenguaje llano>  (<referencia>)
- …
**En curso** (aún no presentar como hecho):
- <lo que está a medias>  (<referencia>)
**Ya presentado el <fecha>:** <una línea con lo que dice el mensaje del tag>
```

Si no hay nada nuevo, dilo en una línea y para. Guarda el mismo texto en `Claude outputs/checkpoints/<hoy>-borrador.md` y nombra la ruta al final.

**`marcar "<a quién y qué>"` [fecha]** (registra un avance):

1. Arma el resumen de lo nuevo, como arriba, hasta `HEAD`. Si viene una fecha, hasta el último commit de ese día. Ese commit es el punto del tag.
2. Escribe `Claude outputs/checkpoints/<fecha>.md` con este contenido. Es el mensaje del tag:

   ```
   <a quién y qué>

   Presentado el <fecha>, hasta el commit <sha>.

   - <cada punto, en lenguaje llano, con su referencia>
   ```

3. Enséñaselo al autor y dale el bloque para la terminal, o para pegar dentro de Claude Code con `!` delante. Si `git --no-optional-locks remote` no da nada, quita el `push`:

   ```
   git tag -a checkpoint/<fecha> <sha> -F "Claude outputs/checkpoints/<fecha>.md" && git push origin checkpoint/<fecha>
   ```

   Si ya existe `checkpoint/<fecha>`, usa `checkpoint/<fecha>-2`.
4. Si hay cambios sin commit, avisa antes del bloque: no entran en el checkpoint.
