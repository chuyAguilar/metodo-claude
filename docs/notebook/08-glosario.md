# metodo-claude: glosario

*Contexto: metodo-claude es la forma de trabajo de un equipo con Claude Code, distribuida como plugin. Este glosario define los términos propios del método y algunos técnicos que aparecen en las demás fuentes.*

- **ADR (Architecture Decision Record):** registro de una decisión de diseño con su contexto, la decisión y sus consecuencias. Nunca se reescribe; si se reemplaza, se marca como tal y se escribe uno nuevo.
- **Agente:** una instancia de Claude con un papel, sus propias herramientas y su propio contexto. El método tiene cuatro: dirección, planificación, desarrollo y pruebas.
- **«Autorizado»:** la palabra con que el autor aprueba un plan o una etapa. Sin ella, nada avanza.
- **Autor:** la persona que dirige el proyecto. Decide, autoriza y guarda cada cambio.
- **BACKLOG:** la lista de lo pendiente. Cada entrada dice qué es, por qué quedó para después, de dónde viene y qué haría falta.
- **Barrera (hook):** un pequeño programa que Claude Code ejecuta antes de cada acción y que puede negarla. El método trae dos: una global y una por papel.
- **Claude Code:** el asistente de programación de Anthropic que trabaja en la terminal. El método es un plugin para él.
- **Commit:** guardar un cambio en el historial del proyecto (git). En los proyectos con el método, solo lo hace el autor.
- **«Commiteado»:** la palabra con que el autor avisa que ya guardó el cambio, para que empiece la siguiente fase o etapa.
- **Constitución:** el documento de lo que no se negocia en un proyecto. Los principios 1 a 6 son del método y del 7 en adelante son del proyecto.
- **Contexto propio:** cada agente trabaja sin ver la conversación de los demás, para no heredar sus suposiciones.
- **Etapa:** cada uno de los tres bloques de montaje. La 1 es lo mínimo, la 2 los papeles y la 3 las barreras.
- **Fallar cerrado:** si una barrera no puede decidir o tiene un error, niega la acción en lugar de dejarla pasar.
- **Fase:** un paso de una meta, con un nombre que dice qué entrega, un criterio medible y un commit propio.
- **Huella:** un fragmento de texto que solo existe cuando un cambio del método ya está aplicado. Sirve para saber qué le falta a un proyecto.
- **Marcador:** un hueco en una plantilla, escrito entre llaves dobles, que se llena con un dato del proyecto, como su nombre o su comando de pruebas. Hay 18.
- **Marketplace:** el catálogo desde el que el equipo instala el plugin con dos comandos.
- **Memoria del proyecto (`memory.md`):** el archivo que dice dónde estamos hoy y cuál es la meta activa. Máximo 12 KB.
- **Meta (spec):** una unidad de trabajo con su porqué, lo que se construye, su criterio de cierre medible y lo que no se toca.
- **Número con título:** la regla de nombrar siempre con número y título corto («B6 · La plantilla del spec cita el principio 7…»), nunca el número solo.
- **Plantilla:** un documento modelo que el método copia a cada proyecto al montarse. Después es del proyecto.
- **Plugin:** un paquete instalable que agrega herramientas a Claude Code.
- **Sandbox:** un proyecto desechable para ensayar cambios del método. Todavía no existe (B2).
- **Semver (versionado semántico):** la convención de versiones X.Y.Z: parche para redacción, menor para algo nuevo, mayor si hay que migrar.
- **Skill:** una herramienta de Claude Code escrita como instrucciones. El método trae tres en el plugin (iniciar-proyecto, retomar y actualizar-proyecto) y tres que copia a cada proyecto (planear, fase y cerrar-fase).
- **Suite:** el conjunto de pruebas automáticas de un proyecto.
