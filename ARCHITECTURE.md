# Del texto a una decisión

Una ficha es una respuesta corta con ruta, fuentes y año académico. Recuperar significa elegir una de ellas. Derivar significa reconocer que la respuesta pertenece a una cuenta privada.

```mermaid
flowchart LR
  CLI[CLI] --> A[engine.ask]
  W[Formulario local] --> A
  T[Preguntas y etiquetas] --> E[Evaluador]
  E -->|solo pregunta y modo| A
  A --> C[choose]
  C --> L[Solapamiento de palabras]
  C --> G[Reglas y filtro]
  G --> L
  F[Fichas y URL] --> A
  F --> L
  A -->|ruta y clave| E
  E --> I[Informe]
```

```mermaid
sequenceDiagram
  participant U as Estudiante
  participant D as Demo
  participant M as Motor
  participant F as Fichas
  U->>D: ¿A qué hora abre mi ventana de inscripción de asignaturas?
  D->>M: ask sin reglas
  M->>F: Contar coincidencias
  F-->>M: inicio
  M-->>D: Fecha general
  D->>M: ask con reglas
  M-->>D: privado y enlace al Portal
  D-->>U: Mostrar ambas decisiones
```

## Sigue una ejecución

1. Abre campus.py y busca page. Escapa la entrada para que el navegador la trate como texto. Llama dos veces a ask.
2. En engine.py, normalize elimina tildes y puntuación. tokens descarta palabras frecuentes y repeticiones. El método léxico cuenta palabras únicas en común. En empate gana la primera ficha del JSON. Con cero coincidencias se abstiene.
3. En modo protegido, “mi” junto con “ventana” activa la derivación antes del ranking. No hay llamada al Portal. Si la consulta es pública, se rechazan años explícitos fuera del ciclo y se revisan expresiones de categoría. Una matrícula ambigua pide aclaración. El resto compite solo entre fichas públicas tras expandir “toma de ramos”.
4. ask revisa el año y la presencia de enlaces de cada ficha elegida con reglas. La discrepancia ya está codificada por revisión humana. El motor no descubre desacuerdos ni comprueba vigencia web. Las acciones sin ficha tienen mensajes propios.

## Decisiones y costos

Seis fichas permiten revisar cada respuesta a mano. El barrido crece linealmente con el catálogo y favorece textos largos. Las reglas se explican fácilmente pero su orden importa. “Mi ventana” puede ser parte de una pregunta general. Un fallo de selección puede ocultarse bajo una ruta correcta, por eso se registra también la clave. Para experimentar, copia los datos a una nueva versión y conserva la referencia original.

## Tres ejercicios

1. **Trazar.** Imprime las intersecciones de tokens para la pregunta del diagrama. Explica qué palabra se pierde al quitar “mi”. Comprueba que results.txt sigue idéntico.
2. **Separar efectos.** Agrega un tercer modo que use solo la regla privada y el ranking original. Compara sus errores de categoría en desarrollo. ¿Cuánto cambia la cobertura?
3. **Validar.** Pide a otra persona 30 preguntas inéditas con negaciones y categorías mixtas. Congela criterios y datos antes de abrir la nueva reserva. Reporta la matriz de confusión y tasa de derivación indebida.

## Ensayo de entrevista

**¿Por qué una fecha real puede producir un error?** La fecha general y la asignación individual responden preguntas distintas. La coincidencia temática no basta.

**¿Qué demuestra 12/12?** Que esta versión satisface doce ejemplos conocidos por el diseñador. Faltan casos independientes para estimar desempeño futuro.

**¿Cómo detectarías degradación?** Versionaría fuentes y rúbricas, repetiría las pruebas y revisaría cada cambio de decisión, especialmente ante excepciones nuevas.

**¿Qué cambiaría con un LLM?** Mantendría el control de privacidad antes de generar. Evaluaría por separado evidencia recuperada, respaldo de cada afirmación, utilidad y abstenciones con revisión humana.

## Camino a producción

Primero, registrar vigencia por ficha, responsables y revisión de cambios antes de habilitar un ciclo nuevo. Luego, comparar BM25 y búsqueda semántica sobre las mismas acciones permitidas. Incorporar pruebas de ambigüedad y consultas fuera de dominio. Antes de desplegar, aislar el servidor, limitar peticiones, evitar guardar preguntas y medir solo conteos agregados. Mantener el acceso personal dentro del Portal institucional.
