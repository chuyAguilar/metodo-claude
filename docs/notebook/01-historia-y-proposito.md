# metodo-claude: historia y propósito

*Contexto: metodo-claude es la forma de trabajo de un equipo con Claude Code, el asistente de programación de Anthropic, empaquetada como un plugin instalable. Esta fuente cuenta por qué existe, para quién es y cómo ha evolucionado.*

## El problema que lo originó

Trabajar con un asistente de IA que programa es rápido, pero tiene riesgos que aparecen pronto:

- **El asistente puede adelantarse.** Escribe código antes de que alguien haya pensado bien qué construir.
- **Mezcla papeles.** Quien programa es el mismo que revisa, así que nadie mira el trabajo con ojos frescos.
- **Olvida.** Al cerrar la conversación se pierde el contexto: qué se decidió, qué faltaba, por qué se hizo algo de cierta forma.
- **Puede hacer cambios que nadie aprobó,** incluido guardar versiones del código (los «commits») o subirlas al servidor.

El autor trabaja en varios proyectos a la vez, algunos delicados, como software médico de segmentación de tomografías y de navegación quirúrgica. Necesitaba una forma de trabajar que fuera igual en todos, que no dependiera de la memoria de nadie y que mantuviera el control en manos de una persona.

## La idea en una frase

**Primero el plan, después la autorización del autor, después el trabajo.**

El método se aplica a sí mismo: incluso al instalarse en un proyecto nuevo, va por etapas y se detiene en cada una hasta que el autor dice «autorizado».

## Para quién es

- **Para el autor,** que lo usa a diario en sus proyectos.
- **Para su equipo,** que lo instala en Windows siguiendo una guía paso a paso y recibe las mejoras cuando el autor publica una versión nueva.
- **Para cualquier proyecto de software,** sin importar el lenguaje: el método no trae código de aplicación, sino instrucciones, plantillas de documentos y unas barreras de seguridad.

## Cómo ha evolucionado

El proyecto es joven: 12 cambios guardados entre noviembre y diciembre de 2026.

- **2 de noviembre de 2026 · Nace el plugin.** El método se publica como plugin instalable, junto con una guía de instalación para Windows. Ese mismo día la guía se simplifica dos veces y se corrige para que Claude Code quede bien instalado en el sistema.
- **6 y 7 de diciembre · Primeros ajustes de uso real.** La guía aclara que los comandos se escriben de uno en uno. Nace la regla «número con título»: nunca decir «la fase 3» a secas, sino «la fase 3 · La bisagra y los ejes», para que nadie tenga que recordar qué era cada número.
- **8 de diciembre · El repo empieza a llevar su propio registro.** Se detecta un problema serio: cambiar el método no servía de nada si no se subía el número de versión, porque el equipo nunca recibía la mejora. Se decide cómo se versiona (decisión ADR-001) y se entrega la versión 1.1.0.
- **21 de diciembre · Dos herramientas nuevas.** La 1.2.0 trae `/metodo:retomar`, un resumen instantáneo de dónde se quedó cada proyecto. La 1.3.0 trae `/metodo:actualizar-proyecto`, que lleva las mejoras del método a proyectos que ya lo tenían montado sin pisar lo que cada uno ajustó.

## Dónde está hoy

- **Versión actual:** 1.3.0.
- **Uso:** cuatro proyectos del autor lo tienen montado al menos hasta la etapa de papeles. Dos son de navegación quirúrgica, uno de segmentación de imágenes médicas y uno es un organizador personal.
- **Pruebas:** las 12 pruebas automáticas de sus barreras pasan, y el validador oficial de plugins lo aprueba.
- **Pendiente:** todavía no hay un proyecto de prueba desechable para ensayar cada cambio antes de entregarlo (más detalle en la fuente de estado y riesgos).

## Lo que este proyecto no es

- **No es una aplicación:** no tiene pantallas ni servidor. Es un conjunto de instrucciones que Claude Code sigue.
- **No reemplaza al autor:** al contrario, el método existe para que el autor decida y apruebe cada paso.
- **No es un sistema que trabaje solo:** el método rechaza a propósito el «piloto automático» que ofrecen otras herramientas.

## Dónde está en el código

- `README.md`: la guía de instalación.
- `docs/DECISIONS.md`: las decisiones y su porqué.
- `docs/BACKLOG.md`: lo pendiente.
- `plugins/metodo/`: el plugin que se distribuye.
