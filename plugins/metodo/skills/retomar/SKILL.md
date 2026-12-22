---
name: retomar
description: Resume en pocas líneas el estado del proyecto actual — qué está pasando, qué sigue y qué espera del autor — leyendo memory.md, el spec activo, el BACKLOG y git. Úsala cuando el autor pida «retomar», «¿dónde estamos?», «¿qué sigue?», «me perdí», o vuelva a un proyecto después de un tiempo. Solo lee: no cambia nada. Sirve también en proyectos sin el método.
allowed-tools:
  - Read
  - Glob
  - Grep
  - Bash(git --no-optional-locks status *)
  - Bash(git --no-optional-locks log *)
  - Bash(git --no-optional-locks diff *)
  - Bash(git --no-optional-locks stash list *)
---

# Retomar el contexto del proyecto

El autor salta entre proyectos y vuelve sin recordar dónde se quedó. Dale en menos de un minuto de lectura **qué está pasando, qué sigue y qué espera de él**. Es una foto del estado, no un informe.

## Reglas

- **Solo lectura.** No edites archivos, no hagas commit, no lances agentes, no corras la suite ni `git fetch`. `git` siempre con `--no-optional-locks`.
- **Sin inventar.** Cada afirmación sale de un archivo o de git. Si dos fuentes no coinciden, dilo en «Ojo»: no elijas una en silencio.
- **Número con título.** Toda meta, fase, entrada del BACKLOG o ADR va con su número y su título corto, tal como lo dice su documento: «Meta 3 · El exportador de PDF — fase 3.2 · Las tablas con salto de página», «B12 · El login no recuerda la sesión». Nunca el número solo.
- **Corto.** Como máximo unas 15 líneas. El detalle se queda en los archivos; nombra la ruta si hace falta.

## 1. Lo que se lee (lo que exista, en este orden)

1. `memory.md`: «Dónde estamos», «Siguiente», «Decisiones abiertas», «Pendientes del autor» y la línea «Spec activo: …».
2. Del spec activo: el título de `spec.md` (`# Meta NNN — título`); `tasks.md` completo (línea 1: ¿plan autorizado?; las casillas, con su nombre, número obtenido y commit); de `clarify.md`, solo las preguntas con «Respuesta del autor: pendiente».
3. `docs/BACKLOG.md`: solo el índice de lo abierto. Menciona las de prioridad alta.
4. git: `git --no-optional-locks status --short --branch`, `git --no-optional-locks log --oneline -5 --format="%h %ad %s" --date=short` y `git --no-optional-locks stash list`.
5. El reporte más reciente en `Claude outputs/fases/` si existe (por fecha de modificación): solo su resumen.

**Proyecto sin el método** (no hay `memory.md`): usa `CLAUDE.md`, las primeras líneas de `README.md`, un `TODO`, `BACKLOG` o `ROADMAP` si existe, y git. Dilo en la primera línea: «Este proyecto no usa el método; el resumen sale de git y del README».

## 2. Lo que espera del autor

Revísalo uno por uno; es la parte que más le sirve:

- El plan del spec activo sin autorizar (la línea 1 de `tasks.md` dice «Plan pendiente de autorización.»).
- Preguntas de `clarify.md` sin respuesta.
- Una fase marcada `[x]` cuyo commit no está en git, o cambios en el árbol: falta su commit.
- Commits sin subir (`ahead` en `status --branch`), si el proyecto los sube.
- Lo que listan «Pendientes del autor» y «Decisiones abiertas» de `memory.md`.

## 3. Lo que no cuadra

- `memory.md` dice una fase y `tasks.md` o git dicen otra: `memory.md` está desactualizado.
- Cambios sin commit que no son de la fase en curso.
- Una casilla de `tasks.md` sin nombre descriptivo (solo «nombre», el número o «parte 2»).
- Un `stash` olvidado.

## 4. La respuesta

Con este formato, y nada antes:

```
## <proyecto> · último commit <fecha>
**Ahora:** <meta con título> — <fase con nombre> (<estado: en curso / hecha sin commit / esperando autorización…>)
**Lo último:** <1-3 líneas: lo que cerraron los últimos commits>
**Sigue:** <1-3 pasos concretos, el primero con el comando exacto, por ejemplo «/fase 3.3 en claude --agent direccion»>
**Espera de ti:** <lista corta, o «nada»>
**Ojo:** <lo que no cuadra; omite la línea si no hay nada>
```

Si no hay spec activo, «Ahora» dice lo último que se cerró y «Sigue» lo que propone `memory.md` o el BACKLOG. Si no hay nada que leer (ni git ni documentos), dilo en una línea y para.
