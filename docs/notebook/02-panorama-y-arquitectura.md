# metodo-claude: panorama y arquitectura

*Contexto: metodo-claude es la forma de trabajo de un equipo con Claude Code, empaquetada como plugin. Esta fuente explica de qué piezas está hecho y cómo se relacionan.*

## Una analogía para empezar

Piensa en el método como el **manual de procedimientos de un taller**, más un juego de formularios en blanco y unas cerraduras.

- **El manual** dice cómo se recibe un encargo, quién lo planea, quién lo construye, quién lo inspecciona y quién firma la entrega.
- **Los formularios** son los documentos que cada proyecto llena: qué se va a construir, el plan, las preguntas, las tareas, lo que quedó pendiente.
- **Las cerraduras** impiden físicamente que alguien entre donde no le toca: el que construye no puede firmar la inspección y nadie puede sacar la obra del taller sin el dueño.

## Las tres piezas grandes

El plugin trae tres herramientas, cada una con un trabajo distinto.

**1. Iniciar proyecto: el montaje.** Es la que instala el método en un proyecto. Hace preguntas al autor (de qué trata el proyecto, qué datos son privados, en qué idioma se escribe, cómo se comprueba que nada se rompió) y luego copia plantillas, llenando los huecos con esas respuestas. Lo hace en tres etapas:
- primero lo mínimo;
- luego los papeles de cada agente;
- al final las barreras de seguridad.

Después de copiar, las plantillas pasan a ser del proyecto, que puede adaptarlas.

**2. Retomar: la foto del momento.** Cuando el autor vuelve a un proyecto después de días, escribe `/metodo:retomar` y recibe en unas 15 líneas:
- qué está pasando;
- qué fue lo último;
- qué sigue;
- qué está esperando de él.

Solo lee: no cambia nada. Vive dentro del plugin y no se copia, así que cuando mejora, mejora para todos los proyectos a la vez.

**3. Actualizar proyecto: las mejoras que llegan después.** Como las plantillas se copian una sola vez, un proyecto montado en noviembre no tendría las reglas de diciembre. Esta herramienta trae dentro la lista de cambios del método, versión por versión. Revisa cada cambio en el proyecto y propone solo lo que falta, sin pisar lo que el proyecto personalizó.

## Cómo se reparte todo en el repositorio

Hay una separación clara entre **lo que se distribuye** y **lo que solo sirve para mantener el método**.

- **Lo que se distribuye** vive en una sola carpeta, el plugin `metodo`. Ahí están las tres herramientas, las plantillas y un archivo de manifiesto con el número de versión, hoy 1.3.0.
- **Lo que no se distribuye** es el registro del propio método: sus instrucciones de mantenimiento, sus decisiones y su lista de pendientes. Sirve para que quien cambie el método sepa cómo hacerlo bien.
- **Un catálogo (marketplace)** apunta al plugin para que el equipo lo instale con dos comandos desde Claude Code.

## Cómo llegan las mejoras al equipo

El camino de una mejora tiene cuatro pasos:
1. El autor cambia una plantilla en el repositorio.
2. En el mismo cambio, escribe la entrada correspondiente en la lista de la herramienta de actualización.
3. Cuando decide entregar, sube el número de versión.
4. El equipo actualiza el plugin con dos comandos y, en cada proyecto, corre la herramienta de actualización.

Sin subir la versión, nadie recibe nada. Esa fue una lección aprendida en diciembre.

## Un detalle de la máquina del autor

En la computadora principal del autor, el plugin no está instalado: las tres herramientas están conectadas directamente al repositorio. Cualquier cambio guardado se usa al instante, aunque no se haya publicado. Es cómodo para probar, pero exige no dejar una plantilla a medio editar.

## Lo que este proyecto no hace

- **No ejecuta código del proyecto donde se instala:** solo deja instrucciones, documentos y barreras.
- **No necesita internet ni servicios propios:** depende de Claude Code y, opcionalmente, de Python para las barreras.
- **No sincroniza proyectos entre sí:** cada proyecto lleva su propia copia de las plantillas.

## Dónde está en el código

- `plugins/metodo/skills/iniciar-proyecto/`: el montaje y sus plantillas.
- `plugins/metodo/skills/retomar/`: el resumen.
- `plugins/metodo/skills/actualizar-proyecto/`: las actualizaciones.
- `plugins/metodo/.claude-plugin/plugin.json`: la versión.
- `.claude-plugin/marketplace.json`: el catálogo.
