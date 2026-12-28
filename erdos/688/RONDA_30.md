# Ronda 30 · Una condición para bajar de 0,36

28 de diciembre de 2026 UTC. [Estado matemático](docs/STATE.md) · [Ronda anterior](RONDA_29.md) · [Registro de encargos](docs/research/priority-state.json)

**Las dos preguntas de Erdős 688 siguen abiertas. La cota general verificada aquí sigue siendo $1/e=0{,}36787944\ldots$.** Hemos separado lo que bastaría para mejorarla de lo que ya se puede demostrar.

## 1. Qué bastaría demostrar

Se toma $N=2^j$. Para cada primo $N^2<q\le N^3$ se elige un resto cualquiera. Se cuentan los enteros entre $1$ y $N^3$ que pertenecen a una o varias de las clases, una sola vez por entero. La [hipótesis del cubo](SeventhCubes.lean) pide que **toda elección** ocupe al menos una fracción $1/7-o(1)$ del intervalo. Concretamente, para cada $d<1/7$ todos los $j$ suficientemente grandes deben dar densidad al menos $d$, de manera uniforme en las clases.

| Si se consigue | Qué se deduce |
|---|---|
| Una fracción positiva fija, tan pequeña como sea, en esos cubos | Una mejora estricta en $1/e$ por [B-336, §1.2](research/packets/umbral_filas/informe.md). |
| Una fracción $1/7-o(1)$ | Más de seis huecos por millón al corte $35999/100000$ para todo $n$ suficientemente grande. En particular, $\limsup\varepsilon_n\le0{,}35999$. |

La segunda implicación está escrita en [siete módulos de Lean](research/packets/septima_lean/informe.md) y termina en [tres teoremas](SeventhResult.lean). La hipótesis aparece explícitamente en cada uno. La estimación de las sumas sobre primos funciona [ordenando de mayor a menor y cancelando logaritmos consecutivos](SeventhTail.lean). El [control aritmético](research/packets/septima_lean/verificar.py) deja un margen de $6{,}26$ por millón después de redondear las cotas. El enunciado público retiene seis. Aún no se ha establecido la hipótesis.

## 2. Qué se sabe sobre la hipótesis

* [B-338](research/packets/filas_periodicas/alcance.md) prueba que si un conjunto periódico de periodo a lo sumo $5N^2$ contiene la unión, ese conjunto ocupa al menos $1/7-o(1)$ del intervalo. La unión podría ocupar menos.
* [B-339](research/packets/union_escalas/alcance.md) da una densidad de $1/5-o(1)$ para la unión de $N$ copias trasladadas, con desplazamientos distintos y diámetro $o(N^3)$. Para alcanzar $1/7-o(1)$ bastan $\lceil 2N/3\rceil$ copias. La hipótesis del cubo solo permite una.
* [B-340](research/packets/ciclos_cubos/alcance.md) exige más de $0{,}0024665N^3$ ciclos de ocho primos distintos si la séptima parte falla con margen fijo en una sucesión de cubos crecientes. Los ciclos tienen que ser compatibles entre sí. Falta excluirlos.

[B-343](research/packets/patrones_cubos/alcance.md) supera la séptima parte para casi todos los sistemas de ofertas aleatorias del §8.4. En ellos cada primo puede escoger después de ver las opciones de todos. Varios primos comparten opciones. Se alcanza una densidad superior a $9/50$, pero queda sin cubrir el caso de elección entre todos los restos posibles. Con esa libertad, una unión de densidad a lo sumo $1/7+o(1)$ obliga al exceso ponderado de (35) incluso si se retiran $M/1000$ incidencias.

Para cualquier mejora de primer orden hay otra vía. En una hipotética sucesión de coberturas con cortes tendiendo a $1/e$, el exceso de incidencias sobre la primera en cada entero tendría que ser $o(n)$. En una banda con exponentes estrictamente entre $1/e$ y $1/2$, el teorema chino del resto fija, en cambio, un número de parejas de incidencias de orden $n$. El [obstáculo central](docs/research/bottleneck-brief.md) sigue siendo impedir que casi todas las parejas se concentren en muy pocos enteros.

[B-342](research/packets/filas_desiguales/alcance.md) muestra qué pasaría si la pérdida relativa tendiera a cero. En la fila de un primo, las visitas largas y cortas tendrían distribuciones de posiciones casi iguales en promedio. Sin embargo, para las franjas de (12), una lista de los grupos de (13) tendría probabilidad de acierto tendente a cero al sortear una etiqueta larga en un cruce. Falta deducir una predicción de probabilidad positiva para todas las asignaciones o separar ambas distribuciones.

[B-345](research/packets/semilla_global/alcance.md) demuestra cómo pasar de una muestra de primos con sus clases verdaderas a una familia nueva con pérdida decreciente, si existiera una de pérdida decreciente. Emplea dos muestras por ronda y otra para escoger la escala. El exponente de la muestra ya aparecía en [B-190](research/packets/recuperacion/alcance.md). La dificultad sigue siendo excluir todas las opciones de pérdida pequeña.

[B-346](research/packets/etiquetas_previas/alcance.md) permite fijar de antemano una misma muestra de primos para representar todos los perfiles. Cada uno puede necesitar una respuesta auxiliar diferente. Para la regla C y el corte $0{,}36$, bastaría garantizar una pérdida de $0{,}030693$ en todas las salidas de las muestras de §9 para la franja que termina en $0{,}4665$. Se ha verificado el umbral suficiente. Todavía no se ha probado que se alcance.

[B-344](research/packets/ternas_bidireccionales/alcance.md) obtiene aproximaciones simultáneas de dos recuentos de visitas sin recibir la lista de ternas. Trabaja con primos entre $M^{0{,}583}$ y $M^{0{,}590}$. Si la densidad de la unión local es a lo sumo $10^{-5}$, se pueden predecir muchos de los residuos a partir de pocos datos. La demostración del margen de (33) utiliza condiciones sobre las ofertas de residuos.

[B-347](research/packets/pares_activos/alcance.md) permite que en cada cruce de dos etiquetas se elija la tercera **después de conocer todas las que pasan por el sitio**. Si la pérdida tendiese a cero, los rangos de las terceras etiquetas no se podrían predecir en una fracción fija de cruces con error $n^{0{,}2635}$ mediante una suma de dos valores, uno por etiqueta inicial. Se exige una misma ordenación para todos los cruces. Falta demostrar que existe alguna elección de éxito positivo uniforme.

[B-348](research/packets/variacion_filas/alcance.md) permite concentrarse en dos distribuciones de visitas en cada fila. Con los intervalos de primos de (7e), bastaría una distancia de variación total media separada de cero. El argumento usa que dos grados enteros positivos no pueden estar en razón $\sqrt{2}$ y la cuenta de parejas del intervalo original. El contraejemplo a las pruebas con pocas frecuencias tiene pérdida positiva y no excluye la posibilidad de pérdida decreciente en otras asignaciones.

### Corrección del argumento sobre muestras

El paso puntual de [B-349 §6.1, fórmula (18)](research/packets/muestras_forzadas/informe.md#61-el-contraste-con-clases-reales) es incorrecto. Con $d=2$, $b'=1$, $c=0$ el integrando de $J_D$ vale $-1/2$, inferior a $-(db'-c)/8=-1/4$. Se conserva la fuente y se excluye (18) general. La [revisión independiente de B-349](research/packets/muestras_forzadas/alcance.md) recupera (17) usando solo el perfil de clases cero. Esta observación por sí sola no refuta una desigualdad de medias. La prueba formal de la sección siguiente no depende de esta propuesta.

## 3. Verificación

El [cuaderno ejecutado](Erdos688.ipynb) tiene 153 celdas de código. Los apartados 148–153 ilustran la ocupación de los cubos, el precio de los primos que faltan, el cálculo racional del margen, las desigualdades estrictas de B-347, el papel de la irracionalidad en B-348 y la corrección de B-349. Los ejemplos pequeños no fijan el mínimo asintótico.

Se recompilaron los 522 módulos con los avisos tratados como errores. El [índice de los 2.537 teoremas públicos](AUDITORIA.md) coincide byte a byte con la unión de la auditoría anterior y el [control focalizado de los siete módulos nuevos](research/lean/7-condicional.log). En total se han usado solo `Classical.choice`, `Quot.sound` y `propext`. La [reproducción conjunta con el núcleo](research/lean/522-serial.log) ha pasado en los 522 módulos, junto con 1.182 controles de axiomas. Esa comprobación usa los tipos formales. El cotejo con el problema en lenguaje natural se hizo por separado. Una [lectura independiente de los tipos](research/statement_checks/lectura30/lectura.md) precedió al examen de los argumentos. El [dictamen](research/reviews/lectura_cubo341/informe.md) es favorable a la implicación condicional.

La ejecución conjunta de `bash verificar.sh` del 28 de diciembre llegó al control público final con resultado correcto. Incluyó 251 paquetes, 141 controles de revisor y las ocho pruebas de coordinación. Los nuevos trabajos escritos de B-348 y B-349 se comprobaron también por separado, con sus controles negativos. El registro conjunto tiene SHA-256 `d2074dfb13e2191916e1b3c6bd0a1908b985bd5e81998ebef13e402cec2faa65` y el índice de teoremas `6464059cdd5b4fca21d82e1c7d6721202ef2d1477f5cc253c23e53df9062c691`.

Para reproducir la comprobación completa desde la raíz de este proyecto con el entorno de Lean de la versión indicada en [lean-toolchain](lean-toolchain),

~~~sh
bash research/lean/compuerta.sh --serial --timeout 10800
bash verificar.sh
~~~
