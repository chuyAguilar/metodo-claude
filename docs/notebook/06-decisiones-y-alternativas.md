# metodo-claude: decisiones de diseño y alternativas descartadas

*Contexto: metodo-claude es la forma de trabajo de un equipo con Claude Code. Esta fuente reúne las decisiones de diseño más importantes, qué se eligió, qué se descartó y por qué. Las decisiones formales se registran como ADR (Architecture Decision Record), un formato donde una decisión nunca se reescribe: si cambia, se marca como reemplazada y se escribe una nueva.*

## Decisión 1 · El autor guarda cada cambio, ningún agente

**Qué se eligió.** En los proyectos que usan el método, ningún agente puede guardar commits ni subirlos al servidor. El autor revisa y guarda cada fase, con un título corto y sin firma de coautor de la IA.

**Por qué.** Es la parada más importante: garantiza que cada cambio que entra a la historia del proyecto pasó por los ojos de una persona. Se refuerza con permisos y con una barrera automática que niega el commit escrito de cualquier forma.

**Lo que se descartó.** Otros sistemas de agentes que se revisaron en diciembre de 2026 tienen modos de «piloto automático» o dejan que el agente guarde sus propios cambios. El método los rechaza explícitamente.

**Matiz.** En el repositorio del propio método la regla es la contraria: Claude sí guarda y sube los cambios verificados. Las reglas de las plantillas son para los proyectos, no para este repositorio.

## Decisión 2 · Las reglas importantes van dos veces

**Qué se eligió.** Cada regla clave está escrita en las instrucciones, para que se entienda, y en una barrera automática, para que no se salte.

**Por qué.** Una IA puede malinterpretar o pasar por alto un texto; una barrera que niega la acción no depende de la interpretación. Y las barreras fallan cerradas: si no pueden correr, niegan.

**Costo.** Requiere Python. Sin Python, el método funciona igual, pero las barreras quedan solo en los permisos de Claude Code, que son menos finos.

## Decisión 3 · La memoria vive en archivos del repositorio

**Qué se eligió.** El estado del proyecto, las decisiones, lo pendiente y lo probado viven en documentos dentro del propio repositorio, cada cosa en un solo archivo. La memoria privada de Claude Code se desactiva.

**Por qué.** Lo que no está escrito no existe. Una conversación se pierde, pero un archivo versionado lo puede leer cualquier persona o agente, hoy o dentro de un año. Y «una sola fuente por cosa» evita que dos documentos terminen diciendo cosas distintas.

## Decisión 4 (ADR-001) · Cómo se versiona el plugin

**Qué se eligió.** El número de versión vive en un solo archivo y se sube a mano cuando el autor decide entregar.

**Lo que se descartó.** Omitir la versión y dejar que Claude Code use el identificador de cada cambio guardado. Nunca se olvidaría, pero cada cambio intermedio llegaría al equipo, y la versión visible sería un código ilegible en lugar de «1.3.0».

## Decisión 5 (ADR-002) · El resumen para retomar vive en el plugin

**Qué se eligió.** Una herramienta del plugin, de solo lectura, que resume el estado del proyecto. No se copia a los proyectos.

**Lo que se descartó:**
- **Un script sin IA:** instantáneo y gratis, pero solo copia secciones fijas y no detecta cuando la memoria del proyecto se quedó atrás.
- **Una plantilla por proyecto:** cada mejora habría que copiarla a mano.

**Costo.** Gasta tokens de IA en cada uso.

## Decisión 6 (ADR-003) · Las mejoras llegan con una herramienta que trae su lista

**Qué se eligió.** La herramienta de actualización lleva dentro la lista de cambios, versión por versión, cada uno con su huella. Así decide qué falta sin pisar lo propio de cada proyecto.

**Lo que se descartó:**
- **Notas de versión para copiar a mano:** correcto, pero el trabajo recae en el autor en cada proyecto.
- **La lista como archivo aparte del plugin:** Claude Code no deja a una herramienta leer fuera de las carpetas de trabajo, y se verificó que eso falla.
- **Comparar huellas digitales de archivos completos:** casi todos los archivos están modificados por cada proyecto, así que la huella por cambio es más fina.

## Decisión 7 · Número con título

**Qué se eligió.** Toda meta, fase, pendiente o decisión se nombra con su número y un título corto: «B6 · La plantilla del spec cita el principio 7 para lo medible, y es el 4». Nunca el número solo. Una fase sin nombre descriptivo no se ejecuta.

**Por qué.** El autor salta entre proyectos. Un número suelto obliga a ir a buscar qué era; un título se entiende al instante, también en un reporte o en una presentación.

## Dónde está en el código

- `docs/DECISIONS.md`: ADR-001 a ADR-003.
- `plugins/metodo/skills/iniciar-proyecto/SKILL.md`: la sección «La idea, para que no la pierdas».
- `plugins/metodo/skills/iniciar-proyecto/plantillas/docs/constitution.md`: los principios 1 a 6.
- `docs/BACKLOG.md`: B7, las ideas de otros sistemas de agentes.
