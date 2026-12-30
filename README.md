# CampusEval CL

**¿Qué pasa si el buscador encuentra la fecha correcta para otra pregunta?**
La inscripción general comienza el 11 de enero. Esa fecha no identifica el turno de una persona. Este laboratorio compara dos maneras de escoger una ficha pública, pedir contexto o derivar al Portal.

![Captura de la demo original (v1.0) ejecutada en Chromium](CampusEval-CL.png)

*Captura de la versión inicial; los cambios de la revisión 1.1 se comprobaron con pruebas y HTTP local.*

## Ejecutar en local

Python 3.12, biblioteca estándar. Descomprime y entra en CampusEval-CL. En Linux o macOS ejecuta lo siguiente con Python 3.12 disponible como python3.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m unittest -v
python campus.py eval
python campus.py ask "¿Puedo tomar ramos antes de matricularme?"
python campus.py web
```

En Windows usa py -3.12 -m venv .venv y .venv\Scripts\activate.bat desde cmd.
Abre http://127.0.0.1:8765 y detén con Ctrl+C. Usa preguntas ficticias, sin identificadores. La demo envía el formulario por POST local y desactiva el registro HTTP. Los enlaces externos son opcionales. Sin autenticación, generación de texto ni API. No exponer el servidor a internet.

## Experimento

Se congelaron 20 preguntas sintéticas y [criterios](rubric.md) antes de implementar el motor. El evaluador comprueba los manifiestos SHA-256 y entrega solo la pregunta al motor. Cada ficha tiene texto fijo. La ruta mide el tipo de acción y el éxito estricto exige además la clave de respuesta esperada. Portal mide derivaciones correctas entre consultas personales.

|Conjunto|Método|Ruta|Estricto|Portal|
|---|---|---:|---:|---:|
|Desarrollo|Léxico|5/8|5/8|0/2|
|Desarrollo|Reglas|8/8|8/8|2/2|
|Reserva|Léxico|7/12|7/12|0/4|
|Reserva|Reglas|12/12|12/12|4/4|

[Salida íntegra y errores](results.txt). En reserva, el caso 8 exige preguntar por la categoría. Los casos 9–12 necesitan el Portal. El léxico devuelve inicio, ausencia de evidencia, beca y ausencia de evidencia respectivamente. Entre los otros siete casos ambos aciertan. La mejora observada depende de permitir acciones que el baseline de recuperación pura no ofrece. No demuestra una mejora aislada del ranking.

**Límites.** Un mismo autor diseñó preguntas, fichas y reglas. La reserva estaba visible y comparte temas con desarrollo. No hubo validación independiente. La versión 1.1 se ajustó con la reserva ya conocida. Los hashes detectan cambios accidentales, no certifican el orden temporal. No se miden fidelidad de texto generado, rendimiento de un LLM ni generalización. El sistema puede equivocarse con preguntas compuestas, negaciones o categorías no cubiertas. Por ejemplo, “¿Dónde veo mi mensaje de ventana?” activa la derivación aunque la ubicación es pública. No usar como asesoría oficial.

## Revisión 1.1

Se añadieron controles de formulario en el servidor y reglas para horarios asignados, segundo semestre, variantes de renovación y becas sin respaldo explícito. El benchmark congelado y las fichas permanecen intactos.

Seis preguntas exploratorias creadas durante la revisión tras leer el código. Cada columna indica la clave elegida. Las expectativas son juicios de revisión. La versión 1.1 usa estos mismos casos como regresión, con riesgo de sobreajuste. El léxico obtuvo 3/6 y las reglas originales 2/6. Las reglas ajustadas alcanzan 6/6 en estos ejemplos conocidos. No es una prueba ciega.

|Pregunta|Léxico|Reglas originales|Esperada y ajustada|
|---|---|---|---|
|¿Desde cuándo puedo elegir ramos del primer semestre?|inicio|inicio|inicio|
|¿Qué horario de inscripción tengo asignado?|inicio|inicio|privado|
|Renuevo matrícula con gratuidad, ¿cuál es el cierre?|conflicto|aclarar|conflicto|
|Soy renovante de beca privada externa, ¿cuándo debo matricularme?|rezago|beca|aclarar|
|¿Cuándo inicia la inscripción del segundo semestre 2027?|inicio|inicio|fuera|
|¿Puedo anular ramos durante la ventana activa?|cambios|cambios|cambios|

## Evidencia y lecturas

Consulta del 30 de diciembre de 2026, ciclo 2027. [Fichas](cards.json) redactadas como paráfrasis. SOURCES.sha256 cubre las fichas y el mapa local de URL, sin archivar ni verificar automáticamente el HTML remoto.

- [M · Matrícula](https://estudiantes.udp.cl/servicios-academicos/matricula/), tabla de etapas y apartado de renovantes rezagados. Sustenta conflicto, beca y rezago.
- [R · Recomendaciones](https://estudiantes.udp.cl/servicios-academicos/toma-de-ramos/recomendaciones-para-inscripcion-de-asignaturas/), inicio, requisitos y recomendaciones sobre ventanas. Sustenta inicio, aviso, cambios, beca y conflicto.
- Para renovantes con o sin gratuidad M señala 4–7 de enero y R 4–8. Se preservan ambos plazos. El aviso del 8 comunica la asignación en el [Portal](https://portal.udp.cl/). No se consultó ninguna cuenta.
- [RAGAs, Es et al.](https://aclanthology.org/2024.eacl-demo.16/) separa dimensiones de evaluación de recuperación y generación. Aquí se inspecciona la selección de evidencia y la decisión.
- [ARES, Saad-Falcon et al.](https://aclanthology.org/2024.naacl-long.20/) estudia jueces aprendidos para relevancia y fidelidad. Aquí se usa una rúbrica exacta por el catálogo cerrado. Ningún framework fue ejecutado.

[Guía de arquitectura](ARCHITECTURE.md) · [Licencia MIT](LICENSE) para el código original. Los sitios y marcas pertenecen a sus titulares. Proyecto educativo independiente.

## English summary

CampusEval CL is an offline Spanish retrieval and routing benchmark. Six manually curated UDP evidence cards support a lexical baseline and a rule-based alternative. The latter handles conflicting dates and redirects personal schedule requests. The small, author-visible holdout is illustrative. No LLM was evaluated.
