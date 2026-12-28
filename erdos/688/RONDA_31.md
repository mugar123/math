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

Los nueve módulos han pasado una [comprobación focalizada](research/lean/9-fraccion.log) con reproducción del núcleo y lista de axiomas de los 43 teoremas nuevos. La [auditoría](AUDITORIA.md) agrega esas declaraciones a las de la ronda 30. El [dictamen independiente](research/reviews/lectura_fraccion356/informe.md) confirma el [alcance](research/packets/umbral_general_lean/alcance.md) tras una [lectura previa](research/statement_checks/lectura31/lectura.md) de los tipos y premisas. La [reproducción en serie](research/lean/531-serial.log) pasó en los 531 módulos y la auditoría de las 1.225 declaraciones seleccionadas. La correspondencia con los enunciados matemáticos se examina aparte. Está en curso una ejecución completa de [verificar.sh](verificar.sh).

## Qué se conserva al dividir las progresiones

El argumento escrito de [B-359](research/packets/arcos_incidencias/informe.md), pendiente de revisión independiente, compara longitudes diferentes. En la franja de exponentes $(0.582,0.5821]$ reparte las clases en segmentos de tamaños parecidos y representa los seleccionados por rectas enteras. Si la unión tuviera densidad tendente a cero, seguirían quedando muchos encuentros en posiciones distintas, incluso al exigir factores primos distintos en todos los encuentros de cada etiqueta. La prueba usa la desigualdad de Burgess para controlar las repeticiones.

Si se fijan las direcciones y **qué segmentos se encuentran**, los términos de las rectas se determinarían con una cantidad de datos que, dividida por el número de etiquetas, tiende a cero. La elección de esos encuentros sigue siendo libre. Aún no se ha excluido su existencia.

Los recuentos de [B-353](research/packets/anclas_rigidas/alcance.md) también se han puesto a prueba con [familias de clases de primos](research/packets/bases_comprimidas/informe.md) en las que las configuraciones ocupan muy pocas de las posiciones disponibles. Esa construcción de autor requiere revisión. Tener muchas configuraciones y concentrar casi todas las marcas de las mismas progresiones son exigencias distintas.

## Otras líneas

- [B-350](research/packets/filas_compartidas/alcance.md) da una cuenta que tendría que divergir si las uniones fueran pequeñas en promedio. [B-355](research/packets/cuatro_posiciones/alcance.md) estudia las cuatro posiciones involucradas y los efectos del corte de densidad.
- [B-351](research/packets/sumas_conjuntas/alcance.md) y [B-352](research/packets/sumas_en_fila/alcance.md) limitan qué información se puede extraer al sumar posiciones. [B-354](research/packets/etiqueta_de_suma/alcance.md) analiza el efecto de revelar parte de la etiqueta del resultado.
- [B-357](research/packets/denominadores_intervalos/alcance.md) estudia el máximo común divisor de los valores de un polinomio y cuánto cuesta interpolar la paridad. Permite preguntar por un solo denominador asociado a un conjunto de enteros. Sigue faltando acotar ese denominador en todos los conjuntos pequeños.

La [revisión de B-357](research/reviews/lectura_divisor357/informe.md) confirma que basta con interpolar la paridad. Su segunda prueba de la fórmula de grado acotado usa menores enteros. El criterio global pide superar $1/(e-1)=0.581976\ldots$ y por ahora se garantiza $1/2$. La [revisión de B-355](research/reviews/lectura_cuatro355/informe.md) confirma el control de una parte de la cuenta de cuatro posiciones. El resto sigue abierto. Para la situación exacta de cada prueba véase el [estado matemático](docs/STATE.md).
