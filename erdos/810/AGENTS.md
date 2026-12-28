# Equipo de investigación de problemas de Erdős

Este archivo rige el proyecto bajo este directorio. El único objetivo matemático es una demostración o refutación original del problema 810 completo.

## Acuerdo vigente desde el 28 de diciembre de 2026 a las 10.41 UTC

Por petición del usuario trabajamos en un **swarm de cuatro pares, sin orquestación centralizada**. Este acuerdo sustituye las instrucciones de reparto anteriores. Los nombres de los procesos y carpetas conservan parte de la nomenclatura histórica. No dan a un investigador autoridad sobre otro.

| Par | Línea actual | Estado propio |
|---|---|---|
| `/root` | Densidad en cualquier grafo, restricciones por escalas y amplificación | `team/810/swarm/densidad.md` |
| `/root/orquestador` | Transporte de los cruces en la matriz simétrica | `team/810/swarm/transporte.md` |
| `/root/orquestador/obstruccion` | Rangos, correlaciones y restricciones locales | `team/810/swarm/obstruccion.md` |
| `/root/construccion` | Construcciones exactas y su extensión a todos los órdenes | `team/810/swarm/construccion.md` |

* Los archivos de estado son de trabajo local. Se publican las notas y pruebas revisadas. Cada par elige y revisa sus líneas de trabajo. Lee los estados de los demás, comparte directamente las dependencias, resultados y contraejemplos con los afectados y registra en su archivo la vía actual, el obstáculo y la próxima comprobación. La investigación continúa sin esperar instrucciones de un coordinador.
* Las pruebas y programas se conservan en archivos propios. Se cita la versión utilizada al depender del trabajo de otro par. Al detectar un error, avisar al autor y a quienes usan el resultado. Mantener `RESEARCH.md` como índice de los hallazgos y decisiones verificables. Las operaciones de Git y el contacto con el usuario pasan por la sesión que tiene autorización de publicación.
* La revisión adversarial sigue siendo independiente. Ante una prueba candidata, liberar una plaza para que alguien ajeno a la prueba la lea sin el diálogo ni el veredicto del equipo. Conservar objeciones, contraejemplos, versiones y comprobación de las correcciones.
* **Congelar todos los archivos de `paper/` en la versión publicada [dfe9300](https://github.com/mugar123/math/commit/dfe930044882b283d7b3af097ee60f4decdc165b)**. Actualizar el artículo en inglés únicamente cuando esté cerrado el enunciado completo, incluida la revisión adversarial y la verificación de la solución en Lean. Las notas y los experimentos revisados pueden publicarse por separado, con indicación precisa de su alcance.

## Registro y verificación vigentes

Distinguir con claridad la evidencia numérica de las pruebas, las estimaciones previas de las nuevas y los lemas restringidos de una resolución general. Registrar intentos fallidos y siguientes pasos. Conservar todas las referencias y los comandos que permiten reproducir los experimentos. No difundir resultados candidatos como teoremas. Las comprobaciones de prioridad y el arbitraje se mantienen.

## Historial del equipo

Las entradas siguientes documentan acuerdos anteriores y resultados ya revisados. El reparto centralizado dejó de aplicarse el 28 de diciembre a las 10.41 UTC.

## Enunciado del problema

El [problema 810](https://erdosproblemaday.com/problem/810) pregunta si existe ε positivo, independiente de n, tal que para todo n suficientemente grande haya un grafo simple de n vértices con al menos ε n² aristas, coloreadas con a lo sumo n colores, en el que cada ciclo de longitud cuatro tenga cuatro colores distintos. Se incluyen ciclos con cuerdas. La coloración propia y la bipartición son hipótesis adicionales que hay que justificar si se usan para la refutación. Para negar la pregunta basta una sucesión no acotada de órdenes con densidad máxima tendiendo a cero. La existencia en una sucesión arbitrariamente espaciada de órdenes no basta para una respuesta afirmativa.

## Reparto acordado el 27 de diciembre de 2026

| Responsable | Pregunta que debe resolver | Entregable |
|---|---|---|
| Orquestador, `/root/orquestador` | ¿Qué exigen simultáneamente las proyecciones y las orientaciones de los emparejamientos? ¿Cómo se combinan las demás vías? | `team/810/PLAN.md` y notas de entropía, límites y permutaciones en `team/810/orquestador/` |
| Investigador, `/root/orquestador/construccion` | ¿Pueden los productos, las elevaciones, los diseños o la geometría dar densidad positiva uniforme? | Familia explícita y prueba de extensión a todos los órdenes, o un obstáculo concreto en `team/810/construccion/` |
| Investigador, `/root/orquestador/obstruccion` | ¿Fuerzan la regularidad, la eliminación o la propagación de configuraciones una repetición de color? | Reducción tripartita y lemas sobre la configuración de cuatro ternas en siete vértices en `team/810/obstruccion/` |
| Agente principal, `/root` | ¿Qué impone el espectro del operador de cruces? ¿Bastan los lemas obtenidos para contestar el enunciado? | Pruebas y verificadores en `notes/` y `experiments/`. Integra el proyecto, conserva la vía independiente de 711 y gestiona revisión y publicación |

El orquestador asigna y reorienta las tareas, trabaja en su propio ángulo y contrasta los resultados. Recibe avisos de bloqueos y avances en cuanto se producen. Debe comprobar que los lemas usan la misma noción de densidad y admiten los mismos órdenes. Los investigadores no delegan de nuevo. El primer balance está previsto antes de las 13.38 UTC del 27 de diciembre. Es un punto de coordinación, sin dar por terminado el trabajo.

## Registro y verificación

1. Leer `RESEARCH.md` y la formulación original o formal. Al cambiar de objetivo cotejar primero [Erdős Problem a Day](https://erdosproblemaday.com/board), [teorth/erdosproblems](https://github.com/teorth/erdosproblems), prepublicaciones e historiales recientes. Una solución anterior convincente obliga a cambiar de problema.
2. Separar resultados previos, deducciones nuevas, conjeturas, experimentos e intentos fallidos. Si hay solo un avance parcial, indicar qué queda abierto y en qué mejora lo conocido.
3. Guardar comandos, versiones o semillas relevantes, salidas y métodos de verificación. Preferir certificados exactos y verificadores independientes. Las simulaciones y los redondeos sin control de error no acreditan un teorema. Cada investigador escribe en archivos propios. El principal mantiene `RESEARCH.md`, `AGENTS.md`, `paper/`, `review/` y las revisiones de Git.
4. Ante una vía agotada anotar el fallo exacto y cambiar de estrategia. Si hay un bloqueo real, dejar en `RESEARCH.md` las líneas descartadas, las referencias y el siguiente experimento o lema necesario. No confundir un límite de una técnica con una refutación.

## Revisión adversarial y publicación

En cuanto haya prueba candidata, el principal reserva una plaza y encarga a un agente que no sea autor una revisión sin heredar el diálogo. Proporciona el enunciado, el manuscrito y los materiales necesarios sin comunicar un veredicto ni sugerir la respuesta. El revisor intenta invalidar cada paso, examina el alcance y las fuentes, y reproduce los cálculos esenciales.

Conservar en `review/` la versión examinada, cada objeción y su resolución. Volver a revisar los pasos modificados. Antes de publicar comprobar otra vez la prioridad y la correspondencia con el enunciado. Ninguna objeción debe quedar pendiente. Solo el principal gestiona la difusión por un canal autorizado, sin atribuir identidades o afiliaciones no confirmadas. Registrar la URL o el impedimento efectivo de publicación.

## Integración del primer resultado parcial

El revisor independiente `/root/revision_810` realizó el primer arbitraje interno sin compartir el contexto de investigación. El seguimiento del 27 de diciembre de 2026 cerró las objeciones al teorema cuantitativo y a su comparación bibliográfica. El agente principal mantiene la prueba formal en `lean/`, la salida de la auditoría y las instrucciones de compilación. El orquestador coordina la búsqueda del enunciado completo. Para separar borradores y resultados, `team/810/` reúne las notas de trabajo y `paper/` contiene la versión revisada. Tratar cada resultado nuevo como candidato hasta una revisión independiente.

## Objetivo único desde las 14.14 UTC

El usuario ha especificado que el equipo debe continuar hasta la resolución **completa del 810**. Concentrar los esfuerzos en este problema. Una cota positiva menor, incluso verificada formalmente, o una refutación restringida a una familia particular no resuelven el objetivo. Mantener el artículo ya publicado como resultado parcial hasta disponer de una demostración que responda a todos los cuantificadores.

## Segunda revisión y continuación

El revisor independiente `/root/review_blocks` ha examinado desde cero el argumento para bloques anidados con hipótesis espectral. Quedan en [el informe](review/blocks.md) la objeción resuelta, la reducción de alcance y los hashes correspondientes. Las otras notas de trabajo siguen siendo exploratorias, salvo donde haya un informe explícito. El orquestador retoma el problema completo y distribuye las vías de construcción y de obstrucción. El principal investiga la eliminación de las hipótesis de bloques y rango. Registrar por separado cada cambio de hipótesis y no inferir la densidad máxima en la clase general a partir de una afirmación de probabilidad.

## Transferencia desde el modelo métrico

El subagente independiente `/root/review_octahedra` examina el recuento de octaedros ordinarios, las cubiertas, el muestreo y la reducción al grupo local. El [informe](review/octahedra.md) identifica la versión revisada y las comprobaciones. Se conserva la distinción entre la cota sublineal del número de valores singulares grandes, la acotación en probabilidad en la iteración de bloques y la densidad de la tabla. La primera no implica por sí sola las otras conclusiones.

El orquestador coordina el paso al régimen de pocos octaedros. Sus dos investigadores contrastan las construcciones con signos y las correlaciones residuales de los cruces. El principal examina la independencia condicional, la propagación entre subtablas y la extracción de estructuras a partir de las restricciones de los emparejamientos. La condición de cierre continúa siendo una respuesta al enunciado completo del 810.

## Tamaños desiguales y continuación del 28 de diciembre

El informe de `/root/review_unbalanced` en [review/unbalanced.md](review/unbalanced.md) acepta la extensión a una parte acotada y los recuentos con pesos. El orquestador coordina la búsqueda de contradicciones en las coincidencias que aún permite el teorema y los intentos de construir ejemplos. El principal trabaja en la formulación con orientaciones de ley común, en la información que se transporta por las permutaciones y en la publicación de los resultados dictaminados. Distinguir las comprobaciones exactas con enteros, el arbitraje entre agentes y la verificación en Lean, que de momento cubre el primer artículo.

## Listas de intercambios y revisión de orientaciones

El [informe de `/root/review_lists`](review/swap-lists.md) examina las cotas de entropía y paleta y especifica las versiones, los ensayos y las limitaciones. El revisor independiente `/root/review_box` recibe sin historial la descomposición singular, las pruebas por parejas, la estimación de patrones y el ejemplo de defecto hereditario. El principal mantiene separadas las dos preguntas sobre cruces. Una trata de un número fijo de colores independientes y la otra de dos posiciones en direcciones contrarias dentro de un mismo color. Debe conservarse la hipótesis exacta de ausencia de infracciones al atacar la segunda. El equipo mantiene las dos ramas de investigación bajo el orquestador.

## Controles de la descomposición

El [sexto informe](review/box.md) de `/root/review_box` acepta la versión corregida de la descomposición, el lema nuclear, la cuenta de patrones y la familia aproximada. El principal ha conservado la [versión inicial](review/versions/descomposicion-caja-input.md). El orquestador retoma el ataque al 810 y sus dos ramas. El principal estudia el transporte de la ocupación exacta entre muestras de filas y columnas y sus restricciones cuando ninguna pareja de arcos opuestos está permitida. La exigencia de una solución completa sigue en vigor.
## Elecciones repetidas en torneos

El subagente independiente `/root/review_cycles` examinó las estimaciones del espectro y de los ciclos de elecciones repetidas, la construcción de emparejamientos de muestras y el contraejemplo a dos etiquetados. Su [informe](review/cycles.md) acepta esos resultados parciales tras precisar los controles numéricos. El investigador principal intenta eliminar la alternativa de muchos valores singulares acotados. El subagente independiente `/root/review_gap` recibe un candidato nuevo sin heredar el diálogo. El orquestador mantiene las dos ramas de investigación y deja plaza para estos arbitrajes. La ley de orientaciones más general admite pares con dos ceros. No trasladar ningún resultado sobre torneos a ese caso sin demostrarlo.
## Cota sin alternativa espectral para torneos uniformes

El [octavo dictamen](review/gap.md) acepta [la nueva cota](notes/tournament-gap.md) tras aclarar que J es simétrica. La matriz de signos de la prueba es H. Quedan separadas la versión inicial de la nota y la que se publica. El orquestador retoma la coordinación de ambas ramas. El agente principal estudia el peso no uniforme de las etiquetas y los cruces en los que no aparece ninguna flecha. La tarea continúa siendo el 810 completo.

## Permutaciones en productos y entropía de los vecinos

El subagente independiente `/root/review_product` revisó la prueba gaussiana, el muestreo y el certificado para la función theta. El [noveno informe](review/product.md) acepta los tres resultados tras la aclaración de la norma hilbertiana. El subagente `/root/review_entropy` recibe aparte las notas del orquestador sobre la entropía, las listas y el bosque de máscaras. Las ramas de construcción y de obstrucción continúan. El agente principal busca una obstrucción para permutaciones elegidas arbitrariamente. Distinguir las conclusiones sobre modelos aleatorios de las afirmaciones universales del enunciado.


## Arbitraje de las tres estimaciones de información

El [décimo dictamen](review/entropy.md) de `/root/review_entropy` acepta la versión revisada de las notas del orquestador. Se conservan las versiones iniciales en `review/versions`. El subagente `/root/review_marked` se ocupa del candidato de obstrucción para conjuntos independientes de permutaciones marcadas sin restringir el número de filas. El agente principal estudia operadores de traslaciones bilineales de baja dimensión de llegada. Esta hipótesis adicional debe mantenerse separada del enunciado general.


## Familias de marcas sin límite de filas

El [undécimo informe](review/marked.md) de `/root/review_marked` acepta la [construcción por árboles](team/810/obstruccion/marcadas.md) del investigador de obstrucción. Las cotas cuantitativas adicionales que está investigando el revisor se guardan por separado y requieren su propio dictamen. Para las notas sobre formas alternantes se reserva una plaza de revisión independiente, sin comunicar al revisor una valoración previa del argumento.


## Cruces bilineales y número de filas para saturar

El [duodécimo informe](review/bilinear.md) de `/root/review_bilinear` acepta las tres notas del principal sobre formas alternantes tras precisar las referencias y la elección de representantes en las clases laterales. El [decimotercer dictamen](review/defect.md) de `/root/review_defect` acepta la [nota](notes/marked-defect.md) que escribió `/root/review_marked` sobre el número de filas necesario para cubrir todas las marcas. Las dos revisiones fueron independientes de los autores y sin historial. La verificación en Lean sigue cubriendo solo el primer artículo.

El orquestador retoma el problema completo y la coordinación con las ramas de construcción y de obstrucción. El principal investiga la extensión de las estimaciones de cruces a permutaciones de alfabetos no conmutativos, la estructura de subgrupos aproximados en potencias de grupos finitos y la diferencia entre cobertura completa y densidad positiva. Eliminar las restricciones adicionales continúa siendo esencial.


## Potencias de grupos finitos y giros

El [decimocuarto dictamen](review/simple.md) de `/root/review_simple` acepta las notas del principal sobre [potencias de un grupo simple](notes/simple-powers.md) y [cruces](notes/simple-crossings.md) con las tres precisiones registradas en el informe. El revisor trabajó sin historial y aportó un programa independiente. Se ha solicitado otro arbitraje, a `/root/review_turns`, sobre los resultados de la rama de obstrucción y del orquestador que controlan los huecos de los rectángulos.

El principal estudia ahora la pérdida de generación al restringir las filas. El objetivo inmediato es combinar, en un mismo problema de cruces, desplazamientos sobre campos primos y permutaciones afines con parte lineal no trivial, sin hipótesis probabilísticas sobre los tipos de fila. Las ramas de construcción y de obstrucción mantienen la búsqueda sin estructura de producto.


## Familias de rectángulos con un hueco

El [decimoquinto dictamen](review/turns.md) de `/root/review_turns` acepta la [selección de rectángulos](team/810/obstruccion/giros_equilibrados.md) de `/root/orquestador/obstruccion` y la [estimación de colisiones](team/810/orquestador/prismas.md) de `/root/orquestador`, tras precisar qué permutaciones parciales evitan los ciclos de longitud dos y cómo se muestrean los colores. La comprobación de orden diez incluye un óptimo entero calculado por el revisor. La rama de construcción sigue examinando los signos de los giros y los casos de saturación. Las notas auxiliares sin dictamen propio se archivan como exploratorias. Se ha solicitado otro arbitraje a `/root/review_five` para el argumento del principal sobre alfabetos de hasta cinco letras.


## Listas arbitrarias y componentes de cinco símbolos

El [decimosexto dictamen](review/five.md) de `/root/review_five` acepta las tres notas del principal sobre [campos primos](notes/mixed-alternating.md), [grupos afines y simples](notes/mixed-powers.md) y [restricciones de las filas](notes/five-letters.md), con las precisiones indicadas en el informe. El orquestador coordina de nuevo los dos investigadores. Obstrucción estudia cómo cubrir todo el tablero con parejas de cruces. Construcción explora geometría de grupos y permutaciones afines. El principal trabaja en grupos cuyo orden pueda crecer, así como en las limitaciones de las cotas de rango para tablas generales. La exigencia de una solución completa sigue activa y ninguna de las restricciones de estas notas se añade al enunciado del 810.

## Grupos de matrices de dos por dos y ciclos de marcas

El [decimoséptimo dictamen](review/linear.md) de `/root/review_linear` examina por separado la [reducción afín](team/810/construccion/area_afin.md) de Construcción y las tres notas del principal sobre [incidencias](notes/projective-incidence.md), [operadores](notes/projective-operator.md) y [acciones lineales](notes/linear-two.md). Incluye verificaciones propias, así como una precisión de la clasificación en el caso de subcampos. En la vía general el orquestador y Obstrucción investigan cómo se reparten las casillas entre varias familias de rectángulos a la vez. Construcción examina las leyes de composición de los giros. El principal trabaja sobre las restricciones de esas leyes, la extensión de la descomposición de caminos y el control de las coincidencias que dependen de dos filas.

## Giros completos y siete etiquetas

El [decimoctavo dictamen](review/layers.md) de `/root/review_layers` acepta la extensión del orquestador a siete letras, la selección con dos clases de parejas de la rama de obstrucción y la combinación de ambas. La selección de orden 18 está ahora identificada con precisión. El equipo continúa investigando si puede imponer también la conservación de ciertas clases de colores o relaciones entre familias. El principal mantiene separada la investigación sobre el operador de cruces y su verificación independiente.

## Filas descritas por fórmulas sobre cuerpos finitos

El [decimonoveno dictamen](review/fields.md) de `/root/review_fields` acepta la [estimación](notes/definable-rows.md) del principal, la partición de operadores y el argumento con series formales. El arbitraje precisó el carácter entero del exponente usado en una dicotomía y verificó las referencias de teoría de modelos. El orquestador retoma el examen del problema sin estructura adicional junto a los dos investigadores. El principal investiga el recuento de cuatro posiciones tras permitir que se borren casillas arbitrarias de una tabla latina, y su relación con operadores que intercambian dos posiciones a la vez.

## Selecciones ordinarias y árbitros de las nuevas ramas

El [vigésimo dictamen](review/two-swaps.md) de `/root/review_two_swaps` cubre cuatro notas del principal sobre [caminos simultáneos](notes/two-swap-paths.md), [cubiertas](notes/field-triangles.md), [etiquetas](notes/lifted-masks.md) y el [ejemplo racional](notes/rational-swaps.md). Registra la corrección del tamaño de las fibras y los experimentos independientes. El orquestador investiga las correlaciones de los caminos sin supuestos algebraicos junto con el investigador de obstrucciones. El de construcciones ha entregado la recurrencia y las leyes de permutaciones de las marcas. El principal trabaja sobre las transformaciones afines y proyectivas con listas arbitrarias. `/root/review_tiles` examina en paralelo la recurrencia en productos de grupos, los torneos y los mosaicos del equipo.

## Torneos, recurrencia y pasos sobre rectas

El [vigésimo primer informe](review/tiles.md) de `/root/review_tiles` reúne resultados de Construcción y Obstrucción. La observación del árbitro sobre la constante óptima se mantiene separada de su dictamen. El orquestador estudia los modos que persisten en las potencias del operador doble. Obstrucción busca límites para la entropía de las recoloraciones. El principal ha preparado seis notas sobre rectas y transformaciones proyectivas, con una prueba de recurrencia para intervalos que emplea la ponderación por clase del orquestador. Se encarga un nuevo examen independiente de esa vía. La pregunta general requiere permitir permutaciones sin hipótesis algebraicas.

## Listas proyectivas y nuevas pruebas de recurrencia

El [vigésimo segundo arbitraje](review/projective-swaps.md) de `/root/review_projective_swaps` acepta las seis notas del principal sobre transformaciones proyectivas, mezcla, caracteres y recurrencia. Su objeción sobre rectas horizontales y verticales se resolvió por recuento de pares. Se encarga a `/root/review_modes` un examen separado de las notas del orquestador sobre potencias, dispersión y rango, de la entropía de los giros de Obstrucción y de la propuesta del árbitro anterior sobre la constante tres en mosaicos. El orquestador busca una condición de retorno que pueda verificarse sin fijar coordenadas algebraicas. El principal investiga la amalgamación de configuraciones densas y la pérdida de densidad al iterar sobre bloques.

## Modos, rango y recoloración

El [vigésimo tercer informe](review/modes.md) de `/root/review_modes` acepta las tres notas del orquestador, la de Obstrucción tras corregir una recurrencia y la constante óptima que propuso `/root/review_tiles`. El orquestador ha preparado dos criterios, uno con tipos finitos y otro con etiquetas en un espacio métrico. Se reserva una revisión sin historial para estos argumentos. El principal comprueba hasta dónde llegan la formulación con caminos alternantes, la amalgamación sobre un modelo y las acciones de grupos.

## Criterios de retorno y extensiones de cuerpos

El [vigésimo cuarto dictamen](review/returns.md) de `/root/review_returns` acepta los criterios de retorno finito y métrico del orquestador, con cuatro precisiones, y la aplicación a las fases. Se investiga cómo construir esas fases sobre cuerpos de extensión y qué obstrucciones surgen en el caso general. El orquestador y sus ramas siguen encargados de la vía general. El principal trabaja en las frecuencias afines, las rotaciones de la norma y los tests bilineales. Se conserva la separación entre las pruebas de estas ramas y el control independiente de las hipótesis.

## Energía aditiva y control según la pendiente

El [vigésimo quinto informe](review/energy.md) de `/root/review_energy` acepta las cotas del orquestador para sumas de dos columnas sobre un cuerpo cualquiera, con las precisiones sobre la traspuesta y la cuenta sin repeticiones. El orquestador examina si la información sobre la pareja de columnas se puede relacionar con sus colores. Construcción continúa con las cajas. Se encarga a `/root/review_conditional` el examen independiente de la selección de frecuencias según la pendiente, propuesta por el investigador principal.


## Proyección condicional y reflexiones

El [vigésimo sexto dictamen](review/conditional.md) de `/root/review_conditional` acepta las tres notas del principal sobre rangos, proyecciones y frecuencias afines en característica fija. Se especificó qué medida se recupera en cada extremo de una pareja ponderada. Se asigna a `/root/review_rotations` una revisión independiente del argumento sobre rotaciones y recuentos en reflexiones. El principal trabaja además en una reducción directa para listas de rectas sobre cuerpos finitos arbitrarios. Las dos tareas tienen alcances distintos.


## Rotaciones y reducción a traslaciones

El [vigésimo séptimo informe](review/rotations.md) de `/root/review_rotations` acepta la estimación de caja y el recuento en reflexiones del principal. Se corrigieron cuatro cuestiones de precisión. El criterio general de /root/orquestador se usa tras cerrar las listas de fases bajo una involución. Para el trabajo separado del principal sobre rectas en característica arbitraria, se encarga el arbitraje independiente a `/root/review_lines`. El orquestador sigue analizando cómo el soporte de una distribución de máscaras restringe sus acoplamientos.


## Rectas sobre cuerpos finitos arbitrarios

El [vigésimo octavo arbitraje](review/lines.md) de `/root/review_lines` acepta la reducción a una pendiente y el retorno en característica creciente, con una aclaración de medibilidad conjunta. Para el estudio de las permutaciones sin coordenadas, el orquestador mantiene la distribución de las tareas. Se asigna a `/root/review_signs` el examen independiente de las notas de Construcción sobre signos, choques y fases polinómicas.


## Signos y acciones proyectivas

El [vigésimo noveno informe](review/signs.md) de `/root/review_signs` acepta las cinco notas de Construcción tras precisar el uso de conjuntos de columnas, el paso al límite en el número de índices, las hipótesis de densidad y el cuerpo de los momentos. Se encarga a `/root/review_extensions` el examen independiente de la demostración del principal para transformaciones proyectivas en todas las características. El orquestador analiza el coste de los esquemas de eliminación en las potencias de las tablas.

## Extensiones de cuerpo y lecturas triangulares

El [trigésimo arbitraje](review/extensions.md) de `/root/review_extensions` acepta la prueba proyectiva, incluidas las precisiones sobre la norma de corte compleja y el contenido de los cálculos. Se encarga a `/root/review_readings` el examen independiente de las dos notas del orquestador sobre lecturas triangulares y su coste de entropía. El principal investiga la restricción a sublistas de traslaciones en productos de conjuntos de cardinal fijo y el paso a permutaciones generales.

## Lecturas triangulares, dispersión de colores y listas

El [informe trigésimo primero](review/readings.md) de `/root/review_readings` acepta las notas del orquestador una vez precisadas la ley de referencia, la finitud de las entradas y la cota de tamaño en las tres partes. Se encarga a `/root/review_dispersion` el examen independiente de la dispersión de colores, la entropía sobre soporte fijo, la estimación mixta y la cota para listas de letras. El principal trabaja en el argumento de restricciones aleatorias para alfabetos ternarios.

## Dispersión y prioridades del equipo

El [informe trigésimo segundo](review/dispersion.md) de `/root/review_dispersion` acepta las cuatro notas tras corregir los supuestos sobre la paleta, los pesos y los umbrales de la estimación mixta. El examen independiente de las tres notas del principal sobre palabras ternarias queda en manos de `/root/review_ternary`. La prioridad de investigación del equipo es el caso general. El orquestador estudia los emparejamientos involutivos del grafo sin bipartición y coordina la búsqueda de construcciones sin restricciones de signos. El principal investiga la densidad general y los intercambios en tablas arbitrarias.

## Palabras ternarias y estimación general

El [informe trigésimo tercero](review/ternary.md) de `/root/review_ternary` acepta la prueba del principal tras aclarar el grupo de las seis matrices y los índices de la sucesión de restricciones. Durante el cierre de esa revisión el principal ha obtenido una propuesta para mejorar la estimación de densidad aplicable a todo grafo. El orquestador mantiene el trabajo sobre la brecha estricta respecto a la mitad en la tabla de adyacencia.

## Dos potenciales para grafos arbitrarios

El principal ha escrito una prueba para toda la clase de grafos del problema, ha formalizado la cota finita y dos consecuencias asintóticas en Lean y ha preparado una segunda versión del artículo. El [trigésimo cuarto arbitraje](review/potential.md) de `/root/review_potential` verifica la nota, tras exigir las dos hipótesis de la ronda de refinamientos y precisar el sentido asintótico de la mejora. Se encarga a `/root/review_two` una revisión independiente del nuevo manuscrito, las referencias y la correspondencia con los enunciados formales. El equipo continúa buscando una cota por debajo de un cuarto y una resolución para todas las densidades.

El [trigésimo quinto informe](review/two-potentials.md) cierra el examen del artículo, incluido el contraste de la verificación en Lean con el enunciado matemático. Se preserva el primer artículo como referencia. Las pruebas sobre ventanas de columnas del equipo de obstrucción se examinarán por separado.
