# metodo-claude: los papeles y las barreras

*Contexto: metodo-claude es la forma de trabajo de un equipo con Claude Code. Esta fuente explica los cuatro agentes que reparte el método y las barreras automáticas que les impiden salirse de su papel.*

## Por qué separar papeles

Cuando una sola IA planea, programa y revisa su propio trabajo, arrastra sus suposiciones de un paso al siguiente: si se equivocó al entender el problema, también se equivocará al revisarlo. El método reparte el trabajo entre agentes distintos, **cada uno con su propio contexto**, es decir, sin ver la conversación de los otros. Dos principios lo resumen: **quien escribe el código no lo prueba, y quien planea no implementa.**

## Los cinco actores

- **El autor** es la persona. Decide, autoriza cada plan y guarda todos los cambios. Es la única autoridad.
- **La dirección** es la sesión con la que habla el autor (`claude --agent direccion`). Escribe las metas y las decisiones, lanza a los otros agentes, lee sus reportes y propone cada commit. No escribe código ni pruebas.
- **La planificación** piensa el cómo de una meta y lo deja escrito: archivos, funciones, fases y preguntas. Solo puede escribir el plan, las aclaraciones y la lista de tareas de esa meta. No programa ni corre las pruebas.
- **El desarrollo** implementa una sola fase a la vez, y solo si el plan está autorizado. Corre la suite de pruebas, mide el criterio y devuelve un resumen de seis líneas. No guarda commits ni toca el registro de pruebas ni la constitución.
- **Las pruebas** verifican lo entregado sin escribir código. Trabajan sobre la versión ya guardada, con el árbol de archivos limpio, buscando casos límite. Lo único que escriben en el repositorio es una entrada nueva al final del registro de pruebas.

Una regla importante para los subagentes: **no hacen preguntas.** Si algo los detiene, devuelven una sola línea, «Parado: por qué», y la dirección se lo presenta al autor.

## Reglas en dos lugares: en el texto y en una barrera

El método tiene una idea clave: **las reglas importantes están escritas dos veces.** Una vez en las instrucciones, para que se entiendan, y otra en una barrera automática (un «hook»), para que no se puedan saltar aunque la IA se confunda. Claude Code ejecuta el hook antes de cada acción, y el hook puede negarla.

**Barrera global, para todos.** Niega dos cosas:
- cualquier acción que nombre una carpeta privada, en una ruta de archivo o en un comando;
- cualquier intento de guardar o subir commits, escrito como sea: con opciones antes, dentro de otro comando, en otra línea.

**Barrera por papel.** Cada agente la declara con su nombre, y niega lo que no le toca:
- la dirección no escribe código ni el registro de pruebas;
- la planificación solo escribe dentro de la carpeta de metas, nunca el documento de la meta en sí, usa git solo para leer y no corre la suite;
- el desarrollo no toca lo de pruebas ni la constitución;
- las pruebas solo escriben su registro y sus reportes, y usan git solo para leer.

## Diseñadas para fallar cerrado

Las barreras siguen un principio de seguridad clásico: **si algo sale mal, niegan.**
- Si el script no puede correr, la acción se bloquea.
- Si el papel no se reconoce, se bloquea.
- Si hay un error interno, se bloquea.

Además, solo usan la biblioteca estándar de Python, sin dependencias que puedan romperse, y tienen sus propias 12 pruebas automáticas, que hoy pasan en menos de una décima de segundo.

## Lo que las barreras no ven

El método es honesto sobre sus límites, y los deja escritos en las propias barreras:
- rutas que se arman mientras el comando corre, por ejemplo con variables;
- un asterisco suelto que el sistema expande después;
- lo que un programa escribe por dentro: si un agente corre un script que modifica archivos, la barrera solo ve que corrió el script.

Para esos casos hay una segunda capa: los permisos de Claude Code y la lista de archivos que el control de versiones ignora.

## Dónde está en el código

- `plugins/metodo/skills/iniciar-proyecto/plantillas/agents/`: direccion.md, planificacion.md, desarrollo.md y pruebas.md.
- `plugins/metodo/skills/iniciar-proyecto/plantillas/hooks/sin_privados.py`: la barrera global.
- `plugins/metodo/skills/iniciar-proyecto/plantillas/hooks/por_rol.py`: la barrera por papel.
- `plugins/metodo/skills/iniciar-proyecto/plantillas/hooks/test_hooks.py`: sus pruebas.
- `plugins/metodo/skills/iniciar-proyecto/plantillas/docs/constitution.md`: el principio 2, «Cada quien su papel».
