---
name: fase
description: Implementa solo la fase n de tasks.md del spec activo, con la suite en verde, marca su casilla con el número obtenido y devuelve el resumen de seis líneas. La invoca el agente de desarrollo cuando la dirección lo lanza con «/fase n».
argument-hint: "<n> [implementa|verifica]"
---

Implementa la fase $ARGUMENTS del spec activo (el que nombra `memory.md`), y solo esa.

**Los dos tiempos.** El argumento es «n» (una fase ligera, entera), «n implementa» o «n verifica» (una pesada, en dos lanzamientos con modelos distintos: `CLAUDE.md` §2). n es el número de la fase.
- «n implementa»: antes de editar, anota el SHA base (`git --no-optional-locks rev-parse --short HEAD`). Haz los pasos 1 a 4 y, del 5, solo las pruebas de la fase y el criterio medido. Deja `Claude outputs/fases/<NNN>/<fase>-implementa.md` con estas secciones: SHA base · Lo hecho · El criterio, con el comando que lo mide y su número · Decisiones · Qué comprobar y cómo · Sin comprobar o fuera de alcance (hardware, revisión manual de la interfaz). Devuelve «Implementada: el criterio con su número» (o «Parado: por qué»).
- «n verifica»: empieza en el árbol que dejó «implementa». Lee esa nota y `git --no-optional-locks diff <SHA base>`; vuelve a medir el criterio con el comando de la nota y, si el número no coincide, para con «Parado: el criterio da X, la nota dice Y». Luego los pasos 5 a 8. Arreglas solo lo pequeño: typos, nombres, imports, formato, textos, o ajustar una aserción o un fixture. Cualquier cambio de una rama, una condición o el comportamiento del código es «Parado: falla X», sin tocarlo. Lo de «Sin comprobar» no lo intentas: va al reporte.

1. **La marca.** La primera línea de `tasks.md` tiene que decir «Plan autorizado por el autor el AAAA-MM-DD». Si no lo dice, no hagas nada: dilo y para.
2. **La casilla.** Busca en `tasks.md` la de la fase $ARGUMENTS. Si no existe o ya está marcada, dilo y para. Si su nombre no es descriptivo (`CLAUDE.md` §4, «Los nombres»), dilo y para: el nombre lo pone el plan, no esta skill. Si la fase anterior está marcada pero su commit no está en git (`git --no-optional-locks log`), dilo y para: una fase empieza después del commit de la anterior. Si está en git y a su casilla le falta, pon el commit.
3. **Lo que se lee.** De `plan.md`, lo de esta fase; `clarify.md`; y el código que toca.
4. **La implementación.** Solo lo de esta fase. Lo que encuentres y no sea de ella va a `docs/BACKLOG.md` en el momento. Si es de prioridad alta, dilo antes de seguir.
5. **La verificación.**
   - `timeout {{TIMEOUT_S}} {{SUITE}}` en verde, con su tiempo.
   - El criterio de la fase, medido, con su número.
   - {{COMPROBACION_NO_CAMBIO}}, si la fase puede tocar lo que ya funcionaba.
6. **La casilla, marcada:** `[x]`, el número obtenido y la fecha.
7. **El cierre:** lo de la skill `cerrar-fase` (`.claude/skills/cerrar-fase/SKILL.md`).
8. **El reporte,** con el formato de `CLAUDE.md` §6 (también la línea del peso), completo en `Claude outputs/fases/<NNN>/<fase>.md` (fuera de git), con el título del commit y el `git add` exacto, que lleva solo lo de la fase.
   Lo que devuelves es el resumen de seis líneas como mucho: «Fase N.N · nombre: hecha» (o «parcial: qué falta»); el criterio clave con su número; la suite (cuántas, cuánto) y la comprobación de «no cambió»; lo que fue al BACKLOG, si hay; el título del commit y el `git add`; «Reporte: `Claude outputs/fases/<NNN>/<fase>.md`». No hagas commit.
   Si algo te para antes (la marca, la casilla, su nombre, el commit anterior, una prioridad alta fuera de alcance), devuelve una sola línea, «Parado: por qué», y termina: no esperes respuestas.
