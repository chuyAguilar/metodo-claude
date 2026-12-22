# metodo-claude: el flujo principal, contado con un ejemplo

*Contexto: metodo-claude es la forma de trabajo de un equipo con Claude Code. Esta fuente recorre, con un ejemplo inventado pero típico, cómo se monta el método en un proyecto y cómo se trabaja con él después.*

## El ejemplo

Imagina un proyecto llamado **«facturador»**: un programa en Python que genera facturas en PDF y tiene una suite de pruebas que tarda tres minutos. El autor quiere empezar a trabajarlo con el método.

## Parte 1 · Montar el método

**1. El autor lo pide.** Abre Claude Code en la carpeta del proyecto y escribe `/metodo:iniciar-proyecto`.

**2. Claude observa sin tocar nada.** Antes de escribir un solo archivo, revisa:
- el lenguaje;
- cómo se instalan las dependencias y cómo se corren las pruebas, y cuánto tardan;
- si el proyecto ya tiene instrucciones propias que no debe pisar.

**3. Claude pregunta lo que no puede averiguar.** Son seis preguntas:
- de qué trata el proyecto y qué no se puede romper nunca (por ejemplo, «el total de una factura jamás debe redondearse mal»);
- qué carpeta tiene datos privados (por ejemplo, `clientes/`);
- en qué idioma van los documentos;
- qué comprobación demuestra que nada se rompió (por ejemplo, «la suite en verde y el PDF de referencia idéntico»);
- qué modelo de IA usará cada agente;
- si hay Python para las barreras de seguridad.

**4. Claude propone y espera.** Con esas respuestas arma una tabla de 18 «huecos» que se llenarán en las plantillas: el nombre del proyecto, la fecha, el comando de pruebas, la carpeta privada… Le muestra al autor qué archivos va a crear y qué dirá cada uno, en una línea. Y se detiene. Nada se escribe hasta que el autor responde «autorizado».

**5. Etapa 1 · Lo mínimo que ya funciona.** Claude crea:
- la **constitución**, con lo que no se negocia, incluido el principio propio del facturador sobre el redondeo;
- las **instrucciones de trabajo**;
- la **memoria del proyecto**, que dice dónde estamos;
- la **lista de pendientes**;
- las **plantillas para metas**;
- los **permisos** y la lista de archivos que nunca entran al control de versiones, como la carpeta de clientes.

Comprueba que no quedó ningún hueco sin llenar, propone el título del commit y espera. El autor guarda el cambio y responde «commiteado».

**6. Etapa 2 · Los papeles.** Cuando ya hay código de verdad, Claude monta cuatro agentes:
- **dirección**, que habla con el autor;
- **planificación**, que escribe planes sin código;
- **desarrollo**, que programa una fase a la vez;
- **pruebas**, que verifica sin programar.

También las tres rutinas que usan (planear, ejecutar una fase y cerrar una fase) y los documentos de arquitectura, decisiones y pruebas.

**7. Etapa 3 · Las barreras.** Si hay Python, Claude instala dos guardias automáticas:
- una impide a cualquier agente tocar la carpeta de clientes o guardar y subir commits;
- otra impide a cada agente salirse de su papel.

Antes de activarlas, corre sus pruebas: tienen que pasar todas.

## Parte 2 · Un día de trabajo con el método

El autor quiere que el facturador exporte también a Excel.

1. **Abre la sesión de dirección** con `claude --agent direccion` y lo pide.
2. **La dirección escribe la meta:** qué se construye, por qué, cómo se sabrá que está terminada con un número medible («las 40 facturas de prueba exportan con los mismos totales que el PDF») y qué no se debe tocar.
3. **La dirección le pasa la meta al agente de planificación.** Este escribe el plan sin programar: qué archivos cambian, qué funciones nuevas habrá, en qué fases se divide el trabajo (cada fase con un nombre que diga qué entrega, por ejemplo «Fase 2 · Las hojas con fórmulas») y qué preguntas necesita resolver con el autor.
4. **El autor responde las preguntas y autoriza el plan.** Hasta que la primera línea de la lista de tareas no dice «Plan autorizado por el autor» con la fecha, nadie puede programar nada.
5. **Fase por fase.** La dirección lanza al agente de desarrollo con una sola fase. El agente:
   - programa;
   - corre las pruebas;
   - mide el criterio;
   - deja un reporte completo en disco;
   - devuelve un resumen de seis líneas.

   La dirección revisa y le propone al autor el comando exacto para guardar el cambio. El autor lo guarda. Solo entonces empieza la siguiente fase.
6. **La verificación independiente.** Al final, el agente de pruebas, que nunca vio la conversación del de desarrollo, prueba lo entregado sobre la versión ya guardada. Busca casos límite, como una factura vacía o una con mil líneas, y anota lo que encontró.
7. **El cierre.** Se actualizan la memoria del proyecto, la lista de pendientes y los índices. La próxima vez que el autor vuelva, `/metodo:retomar` le dirá exactamente dónde quedó.

## Las dos paradas que nadie salta

En todo el recorrido hay dos momentos que dependen solo del autor:
- **autorizar cada plan;**
- **guardar cada cambio.**

Ningún agente puede hacer ninguna de las dos cosas, y las barreras automáticas lo refuerzan.

## Dónde está en el código

- `plugins/metodo/skills/iniciar-proyecto/SKILL.md`: el montaje por etapas.
- `plugins/metodo/skills/iniciar-proyecto/plantillas/CLAUDE.md`: el flujo de una meta.
- `plugins/metodo/skills/iniciar-proyecto/plantillas/agents/`: los cuatro papeles.
- `plugins/metodo/skills/iniciar-proyecto/plantillas/skills/`: planear, fase y cerrar-fase.
