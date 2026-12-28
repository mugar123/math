# Ronda 31 · Qué queda para bajar de $1/e$

28 de diciembre de 2026. **Las dos preguntas de Erdős siguen abiertas.** La [cota general de primer orden](Baseline.lean) se mantiene en $1/e=0.367879441\ldots$.

## La pregunta auxiliar

En $[1,M]$ se elige una clase de restos por cada primo $M^a<p\le M^b$. Escribimos $F_{a,b}$ para el límite inferior, cuando $M$ tiende a infinito, de la menor fracción de sitios en la unión de esas clases. Se pueden volver a elegir todas las clases para cada longitud. Para mejorar la cota general basta una minoración positiva en **una** franja adecuada.

El ejemplo que estamos estudiando es $a=7/12$, $b=59/100$. En él $1/(e-1)<a<b<3/5$. La vía geométrica y la formalización se aplican a la vez. Aún no sabemos probar $F_{a,b}>0$.

## Qué alternativa se ha descartado

[B-337](research/packets/nucleo_rigido/alcance.md) selecciona grupos de progresiones si la unión tiene densidad tendente a cero. Sobre cada una se consideran funciones afines de su índice. Se exige que en los encuentros marcados las funciones coincidan. Las funciones $A+Bx$ de la posición entera siempre ofrecen dos grados de libertad. Podía quedar un tercero.

[B-353](research/packets/anclas_rigidas/alcance.md) excluye ese tercer grado de libertad en **todos** los grupos de la segunda selección para $1/(e-1)<a<b<3/5$ a partir de cierto tamaño. La demostración escrita ha pasado [revisión independiente](research/reviews/lectura_anclas353/informe.md). Hay muchos sistemas pequeños de ecuaciones que ya fuerzan la coincidencia entre dos progresiones. Esto sigue siendo necesario al restringir las posiciones a muchas clases de congruencia. El siguiente paso es comprobar si esos sistemas pueden coexistir con los pasos primos reales y los grados de solapamiento exigidos. La sola dimensión dos es compatible con ejemplos finitos.

## Qué comprobar en Lean

El [informe de B-356](research/packets/umbral_general_lean/informe.md) trabaja con [la densidad local](RowFractionBands.lean) y cuenta exactamente los aciertos anteriores [fila a fila](RowFractionRows.lean). La [cota básica](RowFractionCut.lean) para $0<\delta\le F_{a,b}$, $1/e\le u<v\le a/(1+a)$, $0<a<b\le1$ es

$$
 \limsup_n\varepsilon_n\le \exp(-1-\delta\log(v/u))<1/e .
$$

Al añadir otras filas, [el teorema general](RowFraction.lean) admite incluso $a>(1-\delta)/(e-1)$. [Las potencias de una base fija](RowFractionPowers.lean) bastan para comprobar la premisa. Las [instancias numéricas](RowFractionNumbers.lean) son condicionales.

| Hipótesis pendiente | Cota estricta de $\limsup\varepsilon_n$ si se cumple |
|---|---|
| $F_{3/4,99/100}\ge0.10504$ | $<0.36$ |
| [Una octava parte para toda longitud grande](FixedUnion.lean) | $<0.35798$ |
| [Una séptima parte en cubos diádicos](SeventhCubes.lean) | $<0.359986$ |

La última fila refuerza el corte de [la ronda 30](RONDA_30.md) bajo la misma hipótesis. Es una franja diferente de la estudiada en B-353.

Los nueve módulos han pasado una [comprobación focalizada](research/lean/9-fraccion.log) con reproducción del núcleo y lista de axiomas de los 43 teoremas nuevos. La [auditoría completa](AUDITORIA.md) ha vuelto a comprobar los 2.580 teoremas públicos de 531 módulos. El [dictamen independiente](research/reviews/lectura_fraccion356/informe.md) confirma el [alcance](research/packets/umbral_general_lean/alcance.md) tras una [lectura previa](research/statement_checks/lectura31/lectura.md) de los tipos y premisas. La [reproducción en serie](research/lean/531-serial.log) pasó en los 531 módulos y la auditoría de las 1.225 declaraciones seleccionadas. La correspondencia con los enunciados matemáticos se examina aparte. [verificar.sh](verificar.sh) terminó con éxito el 28 de diciembre a las 07:30 UTC. Pasaron 266 controles de cálculo, 157 de revisión y las ocho pruebas de coordinación. Los ensayos finitos comprueban las identidades y los ejemplos indicados en cada informe. La desigualdad general sigue abierta.

El [cuaderno ejecutado](Erdos688.ipynb) contiene 165 celdas de código. La celda 154 compara los cortes condicionales y la 155 comprueba márgenes con racionales. Las celdas 156 a 165 ilustran la rigidez, el divisor fijo, las colisiones y las seis consultas.

## Qué se conserva al dividir las progresiones

El argumento escrito de [B-359](research/packets/arcos_incidencias/alcance.md) ha pasado [revisión independiente](research/reviews/lectura_arcos359/informe.md). Compara longitudes diferentes. En la franja de exponentes $(0.582,0.5821]$ reparte las clases en segmentos de tamaños parecidos y representa los seleccionados por rectas enteras. Si la unión tuviera densidad tendente a cero, se conservarían muchos encuentros en posiciones distintas, incluso al exigir factores primos distintos en todos los encuentros de cada etiqueta. La prueba usa la desigualdad de Burgess para controlar las repeticiones.

Si se fijan las direcciones y **qué segmentos se encuentran**, los términos de las rectas se determinan con una cantidad de datos que, dividida por el número de etiquetas, tiende a cero. La elección de esos encuentros sigue siendo libre. Aún no se ha excluido su existencia.

Los recuentos de [B-353](research/packets/anclas_rigidas/alcance.md) también se han puesto a prueba con [familias de clases de primos](research/packets/bases_comprimidas/alcance.md) en las que las configuraciones ocupan muy pocas de las posiciones disponibles. La [revisión independiente](research/reviews/lectura_bases358/informe.md) confirma esa construcción y la condición adicional de pesos cuando se usan las mismas dos etiquetas en hasta tres progresiones a la vez. Tener muchas configuraciones y concentrar casi todas las marcas de las mismas progresiones son exigencias distintas.

## Cuántos datos bastan para identificar las clases

[B-362](research/packets/rango_sin_segmentos/alcance.md) ha pasado [revisión independiente](research/reviews/lectura_rango362/informe.md). Añade una retirada al elegir los encuentros. En su grafo se fija una lista de parejas de primos que deben cruzarse. No se dan los segmentos ni los enteros donde se cruzan. El informe distingue dos resultados.

1. Una muestra común que contiene una proporción decreciente de las etiquetas determinaría todas las clases. Después de la muestra, cada primo se puede resolver con los cruces prescritos con **hasta seis** primos ya conocidos.
2. En la selección anterior a dividir las progresiones, si se fija además qué etiquetas deben coincidir en un mismo sitio, las posiciones en las distintas realizaciones generan un espacio racional de dimensión $O(M^{0.1642}/L)$ con $L$ tendiendo a infinito.

Ambas afirmaciones permiten que la lista de cruces dependa de la elección inicial de las clases. Sigue faltando excluir la existencia de una sola lista que produzca una unión demasiado pequeña. El [apartado 8](research/packets/rango_sin_segmentos/informe.md#8-qué-sigue-faltando) muestra con tres primos por qué es distinto conocer los pares que saber qué pares comparten sitio.

## Otras líneas

- [B-350](research/packets/filas_compartidas/alcance.md) da una cuenta que tendría que divergir si las uniones fueran pequeñas en promedio. [B-355](research/packets/cuatro_posiciones/alcance.md) estudia las cuatro posiciones involucradas y los efectos del corte de densidad. [B-361](research/packets/choques_comunes/alcance.md) permite quitar coincidencias cuyas diferencias de índices estén en una lista común por grupo aun eligiendo el origen de cada progresión. El [dictamen](research/reviews/lectura_choques361/informe.md) confirma el control de esas marcas y señala las direcciones pendientes.
- [B-351](research/packets/sumas_conjuntas/alcance.md) y [B-352](research/packets/sumas_en_fila/alcance.md) limitan qué información se puede extraer al sumar posiciones. [B-354](research/packets/etiqueta_de_suma/alcance.md) analiza el efecto de revelar parte de la etiqueta del resultado.
- [B-360](research/packets/paridad_simultanea/alcance.md) reduce la pregunta a controlar el denominador de una sola suma positiva cuando los nodos alternan de paridad. Su [apartado 8.6](research/packets/paridad_simultanea/informe.md#86-una-clase-completa-separada-de-las-demás-determina-muchos-cocientes) da otra condición en caso de que una clase completa destaque en tamaño. El [dictamen](research/reviews/lectura_paridad360/informe.md) confirma la deducción y distingue el caso de empate. Su anexo A requiere otra revisión.
- [B-357](research/packets/denominadores_intervalos/alcance.md) estudia el máximo común divisor de los valores de un polinomio y cuánto cuesta interpolar la paridad. Permite preguntar por un solo denominador asociado a un conjunto de enteros. Sigue faltando acotar ese denominador en todos los conjuntos pequeños.

La [revisión de B-357](research/reviews/lectura_divisor357/informe.md) confirma que basta con interpolar la paridad. Su segunda prueba de la fórmula de grado acotado usa menores enteros. El criterio global pide superar $1/(e-1)=0.581976\ldots$ y por ahora se garantiza $1/2$. La [revisión de B-355](research/reviews/lectura_cuatro355/informe.md) confirma el control de una parte de la cuenta de cuatro posiciones. El resto sigue abierto. Para la situación exacta de cada prueba véase el [estado matemático](docs/STATE.md).
