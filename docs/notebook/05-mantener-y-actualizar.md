# metodo-claude: cómo se mantiene y cómo llegan las mejoras

*Contexto: metodo-claude es la forma de trabajo de un equipo con Claude Code, distribuida como plugin. Esta fuente explica cómo cambia el método y cómo esas mejoras llegan al equipo y a los proyectos que ya lo usan.*

## El reto: copias que envejecen

Cuando el método se monta en un proyecto, sus plantillas se **copian**. Desde ese momento son del proyecto: tienen sus datos y, a menudo, reglas propias. Uno de los proyectos de segmentación médica, por ejemplo, renombró una sección de sus instrucciones.

Eso es bueno, porque cada proyecto se adapta. Pero tiene un costo: una regla nueva del método no llega sola a un proyecto montado semanas antes. Este problema estuvo en la lista de pendientes como «B5 · Las reglas nuevas no llegan a los proyectos ya montados» hasta que se resolvió en diciembre de 2026.

## Cómo se cambia el método

Quien mantiene el método sigue seis pasos:

1. **Anotar.** Si el cambio no se hace ahora, va a la lista de pendientes en ese momento. Si cambia una regla de fondo, se propone como decisión formal (un ADR).
2. **Proponer.** Qué archivos cambian y qué dirá cada uno, hasta que el autor dice «autorizado».
3. **Editar.** Se edita la plantilla y, en el mismo cambio, se escribe su entrada en la lista de cambios de la herramienta de actualización. Sin esa entrada, el cambio nunca llega a un proyecto ya montado.
4. **Verificar.**
   - Se corren las pruebas de las barreras y el validador oficial de plugins.
   - Se revisa que los huecos de las plantillas coincidan con la tabla y que ninguna línea sea demasiado larga para el lector de archivos.
5. **Versionar,** solo cuando el autor decide entregar.
6. **Guardar y subir.** En este repositorio, a diferencia de los proyectos, Claude sí guarda y sube los cambios verificados, porque el autor lo autorizó de forma permanente.

## Las versiones: el interruptor de la entrega

**La lección de diciembre.** Claude Code solo reemplaza un plugin instalado cuando cambia su número de versión. Al principio la versión se quedó fija en 1.0.0 mientras las plantillas cambiaban, así que el equipo seguía con la copia vieja sin saberlo.

**La decisión (ADR-001):**
- la versión vive en un solo archivo;
- sigue la convención semántica: parche para redacción, versión menor para una regla o plantilla nueva, versión mayor si un proyecto tiene que migrar;
- se sube a mano cuando el autor decide entregar.

Así el autor puede juntar varios cambios en una entrega y anunciarla con un nombre claro: «ya está la 1.3.0».

## Actualizar un proyecto: la idea de la huella

La herramienta `/metodo:actualizar-proyecto` resuelve el problema de las copias con una idea sencilla: la **huella**. Cada cambio del método trae un fragmento de texto que solo existe si el cambio ya está aplicado. La herramienta busca esa huella en el proyecto y clasifica cada cambio en cinco casos:

- **No aplica:** el proyecto no llegó a esa etapa.
- **Ya está:** la huella aparece.
- **Ya está con otras palabras:** la huella no aparece, pero la regla dice lo mismo.
- **Falta:** se prepara el cambio adaptado al proyecto.
- **Choca:** el proyecto tiene una regla propia que contradice el cambio. No se toca y decide el autor.

Después muestra una tabla con todo, propone cada cambio con su diferencia exacta y aplica solo lo autorizado. Empieza por la carpeta de configuración, que es la que más puede tener negado el permiso. Si algo sale negado, deshace lo que alcanzó a aplicar, para no dejar el proyecto a medias. Al final anota en el proyecto hasta qué versión quedó al día.

**Prueba de diciembre de 2026.** Se probó en una copia desechable de un proyecto real. Detectó que la regla «número con título» ya estaba aplicada, adaptó las referencias a una sección renombrada y, con la carpeta de configuración bloqueada a propósito, no dejó nada a medias.

## Retomar: el resumen que mejora para todos

`/metodo:retomar` vive en el plugin y no se copia. Por eso, cada mejora llega a todos los proyectos con solo actualizar el plugin.

Lee la memoria del proyecto, la meta activa, la lista de pendientes y el historial de cambios, y responde en unas 15 líneas:
- qué está pasando;
- qué fue lo último;
- qué sigue;
- qué espera del autor;
- qué no cuadra.

En su prueba real detectó que la memoria de un proyecto se había quedado atrás de lo que ya estaba guardado.

## Dónde está en el código

- `CLAUDE.md`: §3, el flujo de un cambio, y §4, la verificación.
- `docs/DECISIONS.md`: ADR-001, ADR-002 y ADR-003.
- `plugins/metodo/skills/actualizar-proyecto/SKILL.md`: la herramienta y su lista de cambios.
- `plugins/metodo/skills/retomar/SKILL.md`: el resumen.
