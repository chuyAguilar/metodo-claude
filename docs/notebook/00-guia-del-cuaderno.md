# Guía del cuaderno: metodo-claude

*Contexto: estas fuentes describen metodo-claude, la forma de trabajo de un equipo con Claude Code distribuida como plugin, en su versión 1.3.0 (21 de diciembre de 2026). Esta guía dice qué contiene cada fuente y qué conviene seleccionar para cada producto.*

## Las fuentes

| Archivo | De qué trata |
|---|---|
| `01-historia-y-proposito.md` | El problema que lo originó, para quién es y cómo evolucionó de noviembre a diciembre de 2026 |
| `02-panorama-y-arquitectura.md` | Las tres herramientas del plugin y cómo se reparte el repositorio, con una analogía |
| `03-flujo-principal.md` | Un ejemplo completo: montar el método en un proyecto y trabajar una meta |
| `04-papeles-y-barreras.md` | Los cuatro agentes y las barreras automáticas que los limitan |
| `05-mantener-y-actualizar.md` | Cómo cambia el método, las versiones y cómo llegan las mejoras |
| `06-decisiones-y-alternativas.md` | Las decisiones de diseño, lo descartado y por qué |
| `07-estado-riesgos-y-siguientes-pasos.md` | Qué funciona, qué falta y qué riesgos hay |
| `08-glosario.md` | Definiciones de todos los términos |

## Qué seleccionar para cada producto

- **Video general (5–8 min):** 01, 02, 03 y 07.
- **Presentación técnica:** 02, 03, 04, 05 y 06.
- **Audio para superiores o clientes:** 01, 03 y 07.
- **Explicación para alguien del equipo que lo va a usar:** 03, 04 y 08.
- **Preguntas y respuestas libres:** todas.

## Prompts para pegar en la personalización

### Video para superiores no técnicos

> Explica qué es metodo-claude y por qué le da control al equipo sobre el trabajo de la IA. Público: directivos sin formación técnica. Duración: unos 5 minutos. Empieza por el problema (una IA que programa rápido pero se adelanta, mezcla papeles y olvida), sigue con la idea central («primero el plan, después la autorización, después el trabajo») y termina con el estado actual y los siguientes pasos. Usa el ejemplo del facturador. No leas rutas de archivos, nombres de funciones ni comandos.

### Presentación técnica (10–15 diapositivas)

> Crea una presentación técnica de metodo-claude para desarrolladores que usan asistentes de IA. Una diapositiva por idea: el problema, las tres herramientas, el montaje en tres etapas, los cuatro papeles, las barreras que fallan cerrado, la huella para actualizar proyectos, las decisiones con sus alternativas descartadas, y riesgos y pendientes. Incluye las cifras: 18 marcadores, 12 pruebas de las barreras, versión 1.3.0 y cuatro proyectos montados.

### Audio de conversación sobre la historia

> Conversación entre dos presentadores sobre cómo nació y evolucionó metodo-claude entre noviembre y diciembre de 2026: la lección de que sin subir la versión nadie recibía los cambios, el problema de las plantillas que envejecen y cómo lo resolvió la idea de la huella. Tono cercano, sin jerga innecesaria. Explica cada término técnico la primera vez que aparece.

### Explicación para un cliente

> Explica en 3–4 minutos cómo trabaja este equipo con IA y por qué es seguro: cada plan lo aprueba una persona, cada cambio lo guarda una persona, la IA trabaja con papeles separados y hay barreras automáticas que protegen los datos privados. Público: un cliente que va a encargar un proyecto. Sin detalles de implementación.

## Avisos

- **Fecha:** las fuentes describen el estado del 21 de diciembre de 2026. Si el método cambió después, conviene regenerarlas con la skill `recorrido-repo`.
- **Privacidad:** las fuentes no incluyen datos privados, llaves ni nombres de personas.
