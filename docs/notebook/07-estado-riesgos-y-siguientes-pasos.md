# metodo-claude: estado actual, riesgos y siguientes pasos

*Contexto: metodo-claude es la forma de trabajo de un equipo con Claude Code, distribuida como plugin. Esta fuente resume qué funciona hoy (21 de diciembre de 2026), qué falta y qué riesgos conviene conocer.*

## Lo que funciona hoy

- **Versión 1.3.0**, con tres herramientas: montar el método, retomar el contexto y actualizar proyectos ya montados.
- **Las barreras** pasan sus 12 pruebas automáticas, y el validador oficial de plugins de Claude Code aprueba el paquete.
- **Cuatro proyectos** del autor tienen el método montado al menos hasta la etapa de papeles: dos de navegación quirúrgica, uno de segmentación de imágenes médicas y un organizador personal.
- **La guía de instalación** para Windows está probada con el equipo, e incluye qué hacer cuando Claude Code no queda en el sistema o cuando el catálogo no se encuentra.

## Lo pendiente, por prioridad

No hay pendientes de prioridad alta. De prioridad media hay cuatro:

- **B2 · Falta el sandbox para probar el método.** Un proyecto desechable donde ensayar cada cambio antes de entregarlo. Hoy las pruebas de los cambios se hacen en copias desechables de proyectos reales.
- **B3 · La coherencia entre SKILL.md y plantillas se revisa a mano.** Varias comprobaciones (huecos de las plantillas, líneas largas, huellas, versión en un solo lugar) se hacen con comandos sueltos. El plan es un script que las haga todas y avise si algo falla.
- **B6 · La plantilla del spec cita el principio 7 para lo medible, y es el 4.** Un error pequeño, pero que cada proyecto nuevo copia.
- **B7 · Ideas de otros sistemas de agentes que valdría llevar a las plantillas.** De una revisión de cinco sistemas de agentes salieron cuatro ideas:
  - una sola autoridad que coordina por sesión;
  - no arreglar un fallo sin antes tener la prueba que lo reproduce;
  - reglas de cambios quirúrgicos;
  - un agente de requisitos que entreviste al autor.

De prioridad baja hay dos:

- **B4 · El README solo cubre Windows.** El autor también trabaja en Linux.
- **B8 · Un panorama de todos los proyectos a la vez.** Una línea por proyecto para elegir en cuál trabajar.

## Riesgos que conviene conocer

- **Proyectos que aún no se actualizan.** Ninguno de los cuatro proyectos con el método ha corrido todavía la herramienta de actualización. Al menos dos no tienen aún la regla «número con título».
- **La herramienta de actualización falta probarla con las aprobaciones reales del autor.** Ya se probó en modo de solo lectura y con permisos bloqueados, pero no aplicando cambios en una sesión normal.
- **Cambios en vivo en la máquina principal.** Las tres herramientas están conectadas directamente al repositorio, así que una plantilla a medio editar afecta al instante a cualquier sesión que las use.
- **Los límites de las barreras.** No ven rutas que se arman mientras el comando corre, ni lo que un programa escribe por dentro. Hay una segunda capa (permisos y archivos ignorados), pero no es infalible.
- **Olvidar subir la versión.** Si se cambia una plantilla y no se sube el número, el equipo no recibe nada. Lo mitiga una regla escrita: Claude avisa de los cambios sin entregar. El script de comprobaciones pendiente (B3) lo cubriría del todo.

## Siguientes pasos naturales

1. Corregir la cita del principio (B6) y entregarla como versión de parche.
2. Correr la herramienta de actualización en los cuatro proyectos montados.
3. Crear el sandbox (B2) y el script de comprobaciones (B3), que juntos convierten las revisiones manuales en automáticas.
4. Decidir cuáles de las cuatro ideas de B7 entran al método, una por versión.

## Dónde está en el código

- `docs/BACKLOG.md`: el índice de lo abierto, con el detalle de cada entrada.
- `docs/DECISIONS.md`: las consecuencias de cada decisión.
- `CLAUDE.md`: §4, la verificación.
