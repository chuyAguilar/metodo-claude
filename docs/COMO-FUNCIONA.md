# Cómo funciona metodo-claude

> Recorrido generado el 2026-12-21 sobre el commit `772ccb3`. Las referencias
> `archivo:línea` valen para ese commit. Es una foto: si algo choca con
> `CLAUDE.md`, los `SKILL.md` o `docs/DECISIONS.md`, mandan ellos.

## 1. Qué es y para qué sirve

metodo-claude es la forma de trabajo del equipo con Claude Code, empaquetada como un plugin que se instala con dos comandos.

Monta en cualquier proyecto un sistema de trabajo por papeles:
- una sesión de dirección que habla con el autor;
- agentes separados para planear, programar y probar;
- documentos que guardan la memoria del proyecto en el repo;
- barreras (hooks) que impiden que un agente haga lo que no le toca.

La regla central es que el autor autoriza cada plan y hace cada commit.

El repo no tiene una aplicación ejecutable. Su «código» son instrucciones en Markdown (skills y plantillas) y dos hooks en Python (`CLAUDE.md:3`, `README.md:1-3`).

## 2. Cómo se ejecuta

**Instalar (equipo, Windows):** `README.md:5-83`. Son Git, Python (opcional, solo para los hooks) y Claude Code. Dentro de Claude Code:

```text
/plugin marketplace add chuyAguilar/metodo-claude
/plugin install metodo@metodo-claude
```

**Usar** (`README.md:85-113`):

| Comando | Qué hace |
|---|---|
| `/metodo:iniciar-proyecto` | Monta el método en el proyecto actual, por etapas |
| `claude --agent direccion` | El día a día desde la etapa 2 |
| `/metodo:retomar` | Resume dónde se quedó el proyecto |
| `/metodo:actualizar-proyecto` | Trae a un proyecto ya montado los cambios del método |

**Verificar este repo** (`CLAUDE.md:36-41`):

```bash
timeout 120 python3 -m unittest discover -s plugins/metodo/skills/iniciar-proyecto/plantillas/hooks -p "test_*.py"
timeout 60 claude plugin validate .
```

**Comprobado el 2026-12-21:**
- 12 pruebas en 0.046 s, OK.
- `✔ Validation passed`.

**Sin variables de entorno propias.** Las plantillas llevan `BASH_DEFAULT_TIMEOUT_MS` y `BASH_MAX_TIMEOUT_MS`, que se llenan por proyecto (`plugins/metodo/skills/iniciar-proyecto/plantillas/settings.json:7-10`).

## 3. Arquitectura

```
metodo-claude (repo)
|
+-- .claude-plugin/marketplace.json ---- el catálogo: apunta a ./plugins/metodo
|
+-- plugins/metodo/  (lo único que se distribuye)
|   +-- .claude-plugin/plugin.json ---- nombre, descripción, version 1.3.0
|   +-- skills/
|       +-- iniciar-proyecto/SKILL.md -- el procedimiento de montaje
|       |   +-- plantillas/ ------------- lo que se copia a cada proyecto
|       +-- retomar/SKILL.md ------------ resumen de solo lectura
|       +-- actualizar-proyecto/SKILL.md  lleva cambios + su lista §5
|
+-- CLAUDE.md, docs/ ---- registro de cómo evoluciona el método (no se distribuye)
```

**Hay tres skills con papeles distintos:**
- **`iniciar-proyecto`** copia plantillas una sola vez.
- **`retomar`** y **`actualizar-proyecto`** viven en el plugin y se usan desde ahí en cada proyecto (ADR-002 y ADR-003, `docs/DECISIONS.md:27-45`).

La versión del plugin vive solo en `plugin.json` (`plugins/metodo/.claude-plugin/plugin.json:4`; ADR-001, `docs/DECISIONS.md:17-25`).

**En BigDaddy el plugin no está instalado.** Las tres skills son symlinks a este repo (`~/.claude/skills/{iniciar-proyecto,retomar,actualizar-proyecto}`), así que sus comandos van sin el prefijo `metodo:`. Lo guardado aquí se usa al instante, aunque no esté commiteado (`CLAUDE.md:23`; verificado con `ls -l`).

## 4. Flujo principal: montar el método en un proyecto

```
autor: /metodo:iniciar-proyecto
   |
   v
Paso 0: mirar el proyecto + preguntas al autor -> tabla de marcadores
   |                                   (SKILL.md:21-31)
   v
propuesta de la etapa --> autor: «autorizado»
   |
   v
copiar plantillas con {{MARCADORES}} llenos -> grep "{{" = 0
   |
   v
.claude/metodo.json + lista de archivos + título y git add
   |
   v
autor: commit --> «commiteado» --> siguiente etapa (1 -> 2 -> 3)
```

Todas las rutas son relativas a `plugins/metodo/skills/iniciar-proyecto/`:

1. **Paso 0, sin escribir nada.** Lenguaje, dependencias, suite, git y si ya hay `CLAUDE.md` o `.claude/`. Seis preguntas al autor: dominio, datos privados, idioma, comprobación de «no cambió», modelos por agente y Python (`SKILL.md:21-31`).
2. **Marcadores.** 18 `{{MARCADOR}}` que se llenan al copiar (`SKILL.md:33-51`); verificado con `grep`: 18 distintos en `plantillas/`.
3. **Etapa 1 · Lo mínimo que ya funciona** (`SKILL.md:57-69`): constitución, `CLAUDE.md`, `memory.md`, BACKLOG, plantilla de specs, `settings.json` sin hooks y `.gitignore`.
4. **Etapa 2 · Los papeles** (`SKILL.md:71-83`): cuatro agentes, las skills `planear`, `fase` y `cerrar-fase`, y los documentos ARCHITECTURE, DECISIONS y PRUEBAS.
5. **Etapa 3 · Las barreras** (`SKILL.md:85-98`), solo si hay Python:
   - hooks `sin_privados.py` y `por_rol.py`, con sus pruebas, que deben pasar antes de registrarlos;
   - registro en `settings.json` y en el frontmatter de cada agente.
6. **Al terminar cada etapa** (`SKILL.md:116-122`): `.claude/metodo.json`, ningún `{{` pendiente, la lista de archivos con sus bytes, el título del commit y el `git add`. Después espera.

## 5. Flujos secundarios

### 5.1 Una meta en un proyecto montado (el día a día)

Lo definen las plantillas (`plantillas/CLAUDE.md:21-34`, `plantillas/agents/direccion.md:22-37`):

```
direccion escribe spec.md --> Agent(planificacion) «/planear NNN»
   --> plan.md + clarify.md + tasks.md («Plan pendiente de autorización.»)
   --> autor responde y autoriza --> tasks.md línea 1 «Plan autorizado…»
   --> por fase: Agent(desarrollo) «/fase n» --> 6 líneas + reporte en disco
       --> direccion revisa --> propone git add + commit --> autor commitea
   --> Agent(pruebas) sobre HEAD limpio --> docs/PRUEBAS.md + ronda.md
   --> cierre: memory.md, BACKLOG, índices
```

**Candados:**
- `/fase` no corre sin la marca de autorización, ni con una fase sin nombre descriptivo (`plantillas/skills/fase.md:9-10`).
- Pruebas trabaja sobre el commit de HEAD con el árbol limpio (`plantillas/agents/pruebas.md:29`).

### 5.2 Retomar

`/metodo:retomar` es de solo lectura; sus herramientas están limitadas a Read, Glob, Grep y git de lectura (`plugins/metodo/skills/retomar/SKILL.md:4-11`).

- **Qué lee:** `memory.md`, el spec activo, el índice del BACKLOG, git, el último reporte y el último checkpoint (`:26-33`).
- **Qué responde:** una línea del tiempo (2-3 cosas hechas, la que está en curso y 1-3 que siguen, `:54-62`) y debajo «Comando / Espera de ti / Ojo» (`:64-87`).
- **Sin el método:** también sirve, usando git y el README (`:33`).

**Checkpoints.** `/metodo:checkpoint` (`plugins/metodo/skills/checkpoint/SKILL.md`) resume lo nuevo desde el último tag `checkpoint/AAAA-MM-DD`: las fases y metas cerradas, los ADR, el BACKLOG y los commits, en lenguaje llano y con su referencia. Con `marcar` deja el resumen en `Claude outputs/checkpoints/` y da el `git tag -a … -F …` para el autor. `retomar` muestra el último checkpoint arriba de la línea del tiempo (ADR-006).

### 5.3 Llevar cambios del método a proyectos ya montados

Lo hace `/metodo:actualizar-proyecto`, que solo corre cuando el autor la escribe (`plugins/metodo/skills/actualizar-proyecto/SKILL.md:4`).

1. Trae en su §5 la lista de cambios por versión: 1.3.0, 1.2.0 y 1.1.0 (`:52-137`).
2. Clasifica cada cambio por su **huella** (`:24-32`): no aplica, ya está, ya está con otras palabras, falta o choca.
3. Propone los diffs y aplica solo lo autorizado, primero `.claude/`. Si algo sale negado, deshace lo suyo (`:34-44`).
4. El commit lo hace el autor (`:46-50`).

La forma guiada es `/metodo:actualizar-metodo` (`plugins/metodo/skills/actualizar-metodo/SKILL.md`). Se escribe en la sesión donde se trabaja y decide el momento con una tabla: ahora si la última fase tiene su commit, si no al cerrar la fase en curso. Actualiza el plugin y deja tres bloques para pegar: `/exit`, `claude "/metodo:actualizar-proyecto"` y `claude --agent direccion "/metodo:retomar"` (ADR-005).

### 5.4 Cambiar el método (en este repo)

`CLAUDE.md:25-32` define seis pasos:
1. anotar;
2. proponer, hasta que el autor diga «autorizado»;
3. editar la plantilla y, **en el mismo commit**, su entrada en §5 de `actualizar-proyecto`;
4. verificar;
5. versionar, solo cuando se entrega;
6. commit y push.

**Aquí Claude sí hace el commit y el push**, por autorización permanente del 2026-12-21 (`CLAUDE.md:32`). Es justo lo contrario de las plantillas.

## 6. Mapa del código

| Ruta | Responsabilidad |
|---|---|
| `.claude-plugin/marketplace.json` | Catálogo del marketplace; sin `version` |
| `plugins/metodo/.claude-plugin/plugin.json` | Manifiesto del plugin; la única `version` |
| `plugins/metodo/skills/iniciar-proyecto/SKILL.md` | Paso 0, marcadores, etapas 1–3, «una sola fuente» |
| `…/plantillas/CLAUDE.md` | Cómo se trabaja en el proyecto montado (§1–§6) |
| `…/plantillas/docs/constitution.md` | Principios 1–6 del método y 7+ del dominio |
| `…/plantillas/memory.md` | Estado del proyecto, ≤ 12 KB, «Spec activo: …» |
| `…/plantillas/agents/*.md` | direccion, planificacion, desarrollo, pruebas |
| `…/plantillas/skills/{planear,fase,cerrar-fase}.md` | Las rutinas que corren los agentes |
| `…/plantillas/spec/*.md` | spec, plan, clarify, tasks de cada meta |
| `…/plantillas/settings.json` | Permisos, denegaciones de git y hook global |
| `…/plantillas/hooks/sin_privados.py` | Niega carpetas privadas y todo `git commit`/`push` |
| `…/plantillas/hooks/por_rol.py` | Niega lo que no es del papel de cada agente |
| `…/plantillas/hooks/test_hooks.py` | 12 pruebas de los dos hooks |
| `plugins/metodo/skills/retomar/SKILL.md` | Resumen de solo lectura |
| `plugins/metodo/skills/actualizar-proyecto/SKILL.md` | Actualización por huellas + §5 de cambios |
| `README.md` | Guía de instalación (Windows) |
| `CLAUDE.md`, `docs/BACKLOG.md`, `docs/DECISIONS.md` | Registro del repo |

## 7. Datos y estado

El plugin no guarda datos propios. El estado vive en los proyectos que lo usan.

| Archivo | Qué guarda |
|---|---|
| `memory.md` | Dónde estamos y el spec activo |
| `specs/NNN-nombre/` | Una meta por carpeta |
| `docs/*` | Lo que no se negocia, el qué, el porqué, lo pendiente, lo probado |
| `.claude/metodo.json` | `{"plantillas", "etapa", "actualizado"}`: de qué versión salió el proyecto |
| `Claude outputs/` | Reportes de fases y pruebas, fuera de git |

Fuentes: `plugins/metodo/skills/iniciar-proyecto/SKILL.md:100-118`, `…/plantillas/gitignore:4-5`.

## 8. Integraciones externas

| Servicio | Para qué | Dónde | Si falla… |
|---|---|---|---|
| Claude Code (plugins, agentes, hooks) | Todo el método corre sobre él | `README.md:21-49` | Sin Claude Code no hay método |
| GitHub `chuyAguilar/metodo-claude` | Marketplace e instalación | `README.md:69-83` | Repo privado: `gh auth login` (`README.md:59-67`) |
| Python | Corre los hooks | `README.md:13-19`, `SKILL.md:30,87` | La etapa 3 queda solo con `permissions.deny` |

## 9. Pruebas

- **Hooks:** 12 pruebas con `unittest` en `plantillas/hooks/test_hooks.py`:
  - `SinPrivados`: git commit/push, carpeta privada, lo normal pasa, falla cerrado;
  - `PorRol`: lo que cada papel no puede escribir, rol desconocido, el hook de dirección se aparta ante un subagente.
- **Manifiestos:** `claude plugin validate .`
- **A mano** (`CLAUDE.md:43-47`):
  - marcadores en las dos direcciones;
  - ninguna línea de más de 2 000 caracteres;
  - las huellas de §5 presentes en sus plantillas;
  - pruebas en el sandbox. Ese sandbox todavía no existe: B2 · Falta el sandbox para probar el método.
- **Sin pruebas automáticas** para las skills en Markdown: B3 · La coherencia entre SKILL.md y plantillas se revisa a mano.

## 10. Glosario

| Término | Significado |
|---|---|
| **Etapa** | Cada uno de los tres bloques de montaje: lo mínimo, los papeles, las barreras |
| **Marcador** | `{{NOMBRE}}` en una plantilla, que se llena con un valor del proyecto |
| **Papel / agente** | direccion, planificacion, desarrollo, pruebas; cada uno con su contexto y sus límites |
| **Meta / spec** | Una unidad de trabajo con criterio de cierre medible, en `specs/NNN-nombre/` |
| **Fase** | Un paso de una meta, con nombre descriptivo y un commit propio |
| **Huella** | Fragmento de texto que prueba que un cambio del método ya está aplicado |
| **Hook** | Script que Claude Code corre antes de cada herramienta y que puede negarla |
| **«autorizado» / «commiteado»** | Las dos palabras con que el autor deja avanzar |

## 11. Dudas abiertas y riesgos

- **B6 sigue abierta.** `plantillas/spec/spec.md:15` cita «principio 7» para lo medible, pero es el 4 (`plantillas/docs/constitution.md:31`). Cada proyecto nuevo la copia.
- **Proyectos sin `.claude/metodo.json`.** Ninguno de los cuatro proyectos con el método en `~/Dev` tiene el archivo (verificado con `ls`): NavegaciónFemto, PoyectoNavegacion, organizador y SegmentadorDicom. Ninguno ha corrido `/metodo:actualizar-proyecto`. `docs/BACKLOG.md:122` dice que a dos de ellos les falta «Número con título».
- **Cambios en vivo.** Por los symlinks, una plantilla o skill a medio editar afecta al instante a cualquier sesión de BigDaddy que la use (`CLAUDE.md:23`).
- **Límites conocidos de los hooks:**
  - no ven rutas armadas en tiempo de ejecución ni un `*` suelto (`plantillas/hooks/sin_privados.py:8-9`);
  - no ven lo que un programa escribe por dentro (`plantillas/hooks/por_rol.py:15`).
- **README solo para Windows:** B4 · El README solo cubre Windows.
- **[Hipótesis]** `actualizar-proyecto` todavía no se ha probado aplicando cambios con las aprobaciones interactivas del autor (`docs/DECISIONS.md:45`).
