# Ronda 20 · Cuántas coincidencias harían falta para cubrir

**26 de diciembre de 2026.** La cota universal verificada en este proyecto sigue siendo $\limsup\varepsilon_n\le 1/e$. Las dos preguntas del [problema 688](https://www.erdosproblems.com/688) continúan abiertas. La novedad son condiciones necesarias para acercarse a una cobertura incluso si se toleran algunos huecos.

## 1. Diez primos con un corte fijado de antemano

En $[1,n]$ se elige una clase módulo cada primo $n^{0{,}36}<p\le n$. Supongamos que quedan como máximo $n/50000$ enteros sin cubrir. Fijemos cualquier entero $K\ge0$. Para $n$ suficientemente grande en función de $K$, se pueden tachar hasta $K\sqrt n$ posiciones cualesquiera y **todavía quedan al menos $n/16000$ conjuntos diferentes de diez primos**, cada conjunto con una coincidencia fuera de las posiciones tachadas.

En cada conjunto hay al menos cuatro primos hasta $n^{0{,}445}$ y al menos cuatro por encima. Todos son $\le n^{0{,}64}$ y todos los productos entre ambos lados son $\le n$. El [teorema con los diez primos](TenSets.lean) recupera los dos lados de cada conjunto sin conservar sus etiquetas. La [cota sobre posiciones](TenGroups.lean) es superior a $K\sqrt n$ para cada $K$ fijo.

El [argumento](research/packets/diez_grupos/informe.md) cuenta en un entero las parejas cuyo producto es pequeño y cuyos dos rangos permiten elegir los diez primos. Compara los cruces con la redundancia y con el número de parejas que hay hasta $\sqrt n$. La [lectura independiente de Claude Code](research/statement_checks/lectura20/contraste.md) reconstruye el argumento y distingue los dos recuentos. Un cuadrado de cinco por cinco es el [contraejemplo](research/packets/diez_grupos/verificar.py) a cambiar diez por once manteniendo la misma desigualdad.

## 2. Once primos al elegir un corte entre tres

La [prueba escrita revisada](research/packets/cuatro_once/alcance.md) mantiene el presupuesto de huecos y los cuatro primos por lado como mínimo. Garantiza **más de $n/7500$ conjuntos distintos de once primos** con todos los productos cruzados $\le n$. Una de las tres fronteras $n^b$, con $b\in\{0{,}4301,0{,}445,0{,}4599\}$, sirve para todos los conjuntos de esta conclusión. Se puede escoger después de ver las clases.

La clave es cobrar las intersecciones en franjas distintas en función del primo menor de cada pareja. El [control independiente](research/reviews/cuatro_once/control.py) contrasta las 539 ternas de tamaños a las que se reduce la prueba, incluidas 50176 maneras de partir la franja intermedia. El [modelo de un único corte](research/packets/cuatro_once/informe.md#5-qué-permiten-los-momentos-de-un-solo-corte) satisface seis masas agregadas de parejas sin producir los once. No aplica a todas las restricciones de las clases de congruencia.

## 3. Un avance en la dispersión de los grupos

El [nuevo recuento por rangos](research/packets/sitios/teorema.md) ordena en cada posición todos los primos que aciertan. Para el reparto de cuatro y siete, se miran los diez primeros y después se cuentan las parejas que tocan un primo posterior. Si entre ellas aparece una con rangos al menos cuatro y once y producto admisible, la pareja formada por el cuarto y el undécimo también lo cumple. Al elegir un corte de una lista finita se paga por las parejas que quedan en una misma franja.

Las [proyecciones aritméticas](research/packets/sitios/informe.md) se aplican dos veces. Primero se cuentan posiciones en bloques de enteros. Después se cuentan incidencias dentro de la clase del primo mayor. El [dictamen independiente](research/reviews/sitios/informe.md) incluye otro cálculo de los márgenes que prescinde del dilogaritmo.

| Reparto exacto | Cada producto entre lados es a lo sumo | Número de posiciones superior a | Pérdida en esas posiciones superior a |
|---|---:|---:|---:|
| Cuatro y siete | $n^{0{,}9928}$ | $n^{0{,}59987}$ | $n^{0{,}81801}$ |
| Tres y ocho | $n^{0{,}98976}$ | $n^{0{,}60109}$ | $n^{0{,}82429}$ |
| Cinco y cinco | $n^{0{,}99148}$ | $n^{0{,}60040}$ | $n^{0{,}80446}$ |
| Cuatro y seis | $n^{0{,}97942}$ | $n^{0{,}60526}$ | $n^{0{,}81651}$ |

Cada fila mantiene el presupuesto de $n/50000$ huecos y usa su propio corte común. En la primera se elige entre 50000 posibilidades y se conservan más de $n/10^{11}$ conjuntos. El [alcance completo](research/packets/sitios/alcance.md) incluye la resistencia al borrado de posiciones. El exponente anterior de posiciones para al menos cuatro por lado era $0{,}50125$. Si se aplican las proyecciones al recuento anterior ya se llega a $0{,}59797586$. La nueva desigualdad permite llegar a $0{,}59987$ y prescribir el reparto exacto. Los argumentos para once primos de esta ronda son pruebas escritas.

## 4. Qué falta para bajar de 1/e

En un punto con $d$ aciertos se desperdician $(d-1)_+$ incidencias. Con once aciertos se desperdician diez. Con veinte aciertos se desperdician diecinueve y se pueden formar hasta $\binom{20}{11}=167960$ conjuntos de once. Ese ejemplo aritmético solo ilustra la multiplicidad. La condición de producto limita qué grupos se pueden usar.

Para llegar a $0{,}36$ bastaría que la pérdida total por unidad de longitud superase uniformemente $-1-\log(0{,}36)=0{,}02165124753198\ldots$ por un margen fijo. Para cualquier mejora estricta de $1/e$ basta excluir pérdida sublineal en una sucesión de coberturas con exponentes que tienden a $1/e$. Nuestros recuentos todavía son compatibles con la concentración en un conjunto de densidad cero.

En este segundo régimen, la [revisión de B-157](research/packets/marca_tercera/alcance.md) controla destinos de grado alto para un mismo tercer primo. Los pesos, la separación de las tres franjas y la elección de las marcas son parte de las hipótesis. Una cota de la diagonal recortada para clases libres sigue abierta.

## 5. Qué se puede demostrar si se restringen las elecciones

El [cálculo para tres franjas](research/packets/marcas_exactas/alcance.md) muestra qué parte de la suma queda por dominar. En las franjas de ejemplo se controla toda la cola de desplazamientos de tamaño al menos $n^{0{,}05445}$. Con las clases de la tercera franja dadas por raíces de un polinomio común de grado fijo y altura polinómica se logra además la cota para la suma recortada. Los términos que faltan para clases libres incluyen las coincidencias exactas.

En otra prueba, para cada primo bajo la raíz se ofrece un conjunto aleatorio de clases. Si la probabilidad condicional de incluir cada clase tiende uniformemente a cero, incluso dada la historia de ofertas, se puede demostrar una [ley de Poisson del grado](research/packets/marcas_exactas/ley.md). En una franja fija y para una masa recíproca seleccionada $s$ la pérdida por unidad de longitud es $s-1+e^{-s}+o(1)$, con error máximo que tiende a cero en probabilidad. El resultado permite decidir después qué primos retener y qué clase escoger de sus ofertas. El [ejemplo del revisor](research/reviews/ley_grado/informe.md#6-tres-ensayos-que-distinguen-las-hipótesis) explica por qué ese argumento se detiene cuando cada oferta contiene una fracción positiva fija de las clases. El problema original permite cualquier clase.

## 6. Qué se comprobó

El [índice de Lean](AUDITORIA.md) contiene 1623 teoremas públicos de 314 módulos con Lean 4.36.0. La [reproducción serial](research/lean/314-serial.log) pasó por los 314 y volvió a comprobar los axiomas de 337 declaraciones seleccionadas. La [lectura independiente de los tipos](research/statement_checks/lectura20/contraste.md) delimita qué afirma el recuento formal de diez primos. El [cuaderno](Erdos688.ipynb) contiene 150 celdas, 74 de código, ejecutadas en orden.

Pasaron 115 verificadores de paquetes, 52 cotejos de manifiestos, ocho pruebas de coordinación y 14 programas de revisión. En la primera ejecución del control conjunto, el ensayo adverso de cuatro_once encontró la infracción prevista con código 10 y escribió el aviso en la salida de errores. Se corrigió el lector para exigir ese canal en ese ensayo y se repitió el tramo de revisión hasta el final. Las fuentes matemáticas de esa comprobación permanecieron intactas.

Esta entrega recoge la versión matemática 18, revisión de prioridades 5 y catálogo 22. Hay tres reservas de investigación en ramas separadas. Sus resultados quedan fuera de esta entrega. El próximo paso en Lean es probar directamente el recuento de once con cuatro primos pequeños. En paralelo se estudia qué parte del argumento probabilístico resiste elecciones con más libertad.
