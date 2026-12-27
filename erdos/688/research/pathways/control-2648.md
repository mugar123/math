# Revisión de líneas del 26 de diciembre de 2026

**Control de dos horas agregadas.** En el ítem de Orca, el intervalo de trabajo acumulado de los 17 encargos concluidos de B-54 a B-69 hasta R65 suma 7202 segundos tras redondear cada duración. Incluye las revisiones en Orca. Quedan fuera el coordinador, los trabajos anteriores y los agentes sin un intervalo comparable. Es una medida de tiempo entre inicio y cierre de cada encargo. No mide ni coste de inferencia ni tiempo restante.

[Mapa de lemas](../maps/688_map.tsv), [regla de avance](../maps/688_stop.md), [antecedentes comprobados](../prior_work/revision-2647.md), [enunciado](../statement_checks/parte-II.md), [líneas que ya fallaron](688_graveyard.md).

## Resultado de la revisión

Las tres premisas que pueden cambiar la cota superior general siguen abiertas. La vía de pares necesita P o una sustitución con margen positivo. La de filas necesita L. La de rigidez necesita W. El número de estas premisas sin resolver pasa de tres a tres. Las rutas cuentan además los resultados a deducir y auxiliares en el mapa. Esas cuentas no comparan la dificultad de las preguntas.

| Ruta | A las 23:53 UTC | Control a las 00:48 UTC |
|---|---|---|
| I, II | 1 en cada ruta | 1 en cada ruta |
| Capacidad y estructura | 0 y 0 | 0 y 1 con el nuevo GC a la espera de la comprobación completa |
| Pares, filas, rigidez | 2, 3 y 3 | 2, 4 y 3 al añadir LI |
| Centro, variacional, cambios | 4, 2 y 2 | 4, 2 y 2 |
| Ventanas | 5 | 5 |
| Ciclos, bloques, primo común y traslaciones | Sin estas rutas | 2, 3, 1 y 1 pendientes, respectivamente |

Han pasado revisión ciega entre familias GT y GB, la tabla WR y el criterio CS. GT y GB dan una vía a ciclos de longitud fija. Janzer 3.1 ya cubre el criterio cualitativo de grafos. La nueva demostración en Lean usa constantes distintas. La cuenta de los grados se formalizó desde las incidencias orientadas para no depender de una definición implícita objetada en R65. El compilador verificó la cadena completa de catorce. A esta hora quedaba la comprobación serial con leanchecker. Las revisiones pendientes no cuentan.

**Decisión.** Las reducciones nuevas y comprobables cumplen el criterio de continuidad. Se detiene la búsqueda de más ciclos basada solo en la densidad local. Los perfiles aleatorios también admiten muchos de los patrones intermedios. Para reabrirla hará falta un argumento que fuerce un coste para cualquier elección de las clases, o un contraejemplo que invalide ese argumento. La evaluación del modelo de centro hasta un cuarto queda dentro del #688 y separada de estos objetivos. No se abre otro proyecto.

## Siguiente exploración acotada

En cada una de tres líneas se autoriza una primera exploración de hasta 50 minutos de trabajo de un investigador. El control de dos intentos sin cambio de hipótesis sigue vigente. La meta común es obtener, para algún intervalo fijo de exponentes contenido en $(1/e,1)$, una constante $\delta>0$ y un $N$ tales que para todo $n\ge N$ y toda elección de las clases se pierdan al menos $\delta n$ incidencias por repetición. Se consideran subconjuntos de primos si eso permite obtener la misma conclusión para el conjunto completo. Una respuesta positiva mejoraría $1/e$. Que falle una de las premisas suficientes solo cierra esa vía. Una secuencia con pérdida sublineal en una franja sola no resuelve el #688.

1. Estudiar productos de señales de Fourier con pesos equilibrados en primos, con el fin de detectar si concentrar la segunda masa en un conjunto de densidad cero contradice la periodicidad exacta. La [barrera de momentos](../../MomentBarrier.lean) impide decidirlo solo con marginales.
2. Aprovechar la dependencia entre las progresiones observadas desde distintos primos de la franja. Un mismo origen por primo debe servir para cada fila. Es una restricción que se pierde en la reducción de una fila aislada. El objetivo mínimo es una fracción positiva de filas con unión lineal, aunque la constante sea menor que 1/8.
3. Intentar una construcción que concentre las filas completas de productos con clases compatibles. Distinguir las filas completas de los bloques breves y aportar un testigo verificable o una barrera cuantificada para el nuevo mecanismo.
