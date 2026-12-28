# Revisión independiente de las listas de intercambios

28 de diciembre de 2026. Revisión matemática y computacional de [la nota](../notes/swap-lists.md) en `7996e074703892509ecf3f8bc6494faecd339f6b`. Las líneas citadas corresponden a esa versión.

## Dictamen

**Acepto los dos teoremas y las consecuencias indicadas como resultados parciales.** No encontré objeciones materiales pendientes. La ganancia de $\log\log n$ en (1) se apoya en una pérdida cuadrática para las excepciones dentro de los rectángulos de los colores seleccionados. Las filas y columnas omitidas se contabilizan aparte. La comprobación de independencia para el paso oculto funciona incluso cuando la ley de los emparejamientos tiene pesos desiguales o estos se solapan.

**La nota deja abierto el 810.** Contrasté [el enunciado formal](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) y [la ficha del problema](https://erdosproblemaday.com/problem/810) en las copias locales. Se pide alguna constante $\epsilon>0$ válida para todos los órdenes suficientemente grandes. Se permiten cuerdas y repeticiones de color en un vértice fuera de los ciclos prohibidos. Una tabla propia de orden $n$ da un grafo de $2n$ vértices. Incluso la paleta de $n$ colores de la tabla ya excedería el umbral de (1) y sería admisible en el grafo. En sentido inverso, extraer una tabla propia mediante [un conjunto independiente y un corte](unbalanced.md) conserva una densidad positiva sin garantizar $|A|\ge n^2/2$ ni $m\le n/2$. Los dos umbrales son sustanciales.

## Teorema 2

**Hipótesis y uniformidad, líneas 26–57.** La diagonal da $b\ge(1-a)/n\ge1/(2n)$ para $d\le1/2$. De aquí
$$
1\le R:=1+\log(d/b)\le 1+\log n .
$$
La reducción a $d\to0$ es válida. De hecho se puede tomar $c_C=\tau\kappa/520$ para $n\ge3$, con los parámetros de la nota. Si $d>\tau/4$, resulta $d\log^2 n\ge(\tau/8)R$. En el resto de esta sección supongo $d\le\tau/4$.

No se puede prescindir de la dispersión (3). La identidad determinista con cualquier matriz de signos antisimétrica fuera de su diagonal tiene $a=0$, $b=1/n$ y satisface (4). Para ella (3) exigiría $C\ge n$. También comprobé la palabra «ordered» en (4). La matriz con filas $(+,-)$ y $(-,-)$, emparejada por la identidad, pasa el examen del par en orden creciente y falla en el inverso.

**Separación, líneas 57–73.** Que dos filas cubiertas sean idénticas en las dos columnas marcadas resulta compatible con signos marcados opuestos. El argumento empieza correctamente con tres filas. Una unión sobre las tres columnas aleatorias y las tres parejas de filas cuesta a lo sumo $72C\kappa$ además de $3/20$ por falta de cobertura. Queda probabilidad positiva de coincidencia simultánea. Dos de los tres signos marcados deben coincidir, en conflicto con (4). Por la desigualdad triangular las parejas buenas a distancia $\le4\kappa$ forman un emparejamiento fijo. Al invertir las biyecciones parciales y trasponer $H$ se preservan ambas hipótesis, pues solo se intercambian los dos cruces.

Para una pareja buena $x,u$ de distancia $\le\kappa$ que pasa los tres filtros, al comparar las columnas $p x,p u$ se pierden a lo sumo $\kappa n$ filas ausentes y $2\kappa n$ defectos. Las imágenes de las demás filas son distintas y aportan a lo sumo $\kappa n$ diferencias. Por tanto las columnas son compañeras en el emparejamiento fijo. En $(x,p x)$ uno de los dos cambios de compañero altera el signo por (4). La unión de las dos zonas de cambio tiene tamaño a lo sumo $5\kappa n^2$ y se define antes de elegir $p$.

Para precisar el término de error, las pérdidas esperadas de extremos, divididas por $n$, suman a lo sumo $2(a+20a+b/\kappa)+a/\kappa$. Las columnas malas cuestan una vez cada una por inyectividad. Por (3), al descartar además las filas malas, la fracción total eliminada es a lo sumo
$$
5C\kappa+62a+(a+2b)/\kappa
\le 5\cdot10^{-5}+(62+2/\kappa)\tau/4<0.01.
$$
Este cálculo vale también al trasponer. Las dos familias separadas se fijan sin observar la palabra.

**Composición y código, líneas 75–108.** Fijar una extensión por cada $p$ antes del muestreo garantiza que el prefijo observado determina su producto. Cada intercambio permuta los $2n$ índices, intercambiando lados. La preimagen de una fila o columna perdida vuelve a ser una sola fila o columna. Las excepciones interiores se transportan por biyecciones de celdas. La unión de esas preimágenes demuestra simultáneamente las dos cotas para cada subpalabra. Se puede usar solo la suma de los defectos de la subpalabra en cuestión.

Al condicionar en la palabra, las imágenes de una lista con reemplazo siguen siendo uniformes e independientes. Exigir separación en ambas direcciones cuesta por Chernoff a lo sumo $2n^2e^{-\kappa k/8}\le2n^{-6}$ de probabilidad. El coste en la esperanza de $E$ es a lo sumo $4n^{-6}$, pues $E\le2$. Si el verdadero índice pertenece al conjunto separado, menos de $\kappa k/4$ discrepancias garantizan el mínimo único por la desigualdad triangular. En cada lado la fracción esperada que supera o alcanza el umbral es a lo sumo $8\tau/\kappa$. Por tanto la probabilidad de fallo de (6) es a lo sumo
$$
8(0.02+16\tau/\kappa+4n^{-6}+2\tau)+1/20 < 0.3
\quad(n\ge3).
$$
Se han usado esperanzas conjuntas, sin condicionar el número de discrepancias al éxito de la separación.

**Listas, líneas 110–135.** A partir de los datos $D_j=(S,Z,p_1,\ldots,p_{j-1})$ se conoce $\widehat UQ^{-1}$. Invertir $Q$ basta, aunque $\widehat U$ pueda colapsar índices. Cada índice perdido o mal estimado cuesta a lo sumo una posición de cualquier emparejamiento. En (6), una puntuación de al menos $n/2$ obliga a cubrir al menos $3n/8$ excepciones de $V$. Fijada la palabra y su muestra, un candidato independiente cubre en esperanza a lo sumo $CnB_*$. Por tanto la masa de la lista es a lo sumo $(8/3)CB_*\le (160/3)CLb<q$. Esta cota se demuestra usando la palabra completa. La operación de vaciar la lista si supera $q$ solo requiere $D_j$, la ley y los parámetros fijos.

Para estimar la puntuación del paso verdadero se debe elegir el conjunto de excepciones **solo con la palabra posterior** $W$. Entonces $p_j$ es independiente de este conjunto antes de imponer (6). Markov da probabilidad de más de $n/8$ incidencias a lo sumo $8CLb\le8C\tau$. Basta sumar las probabilidades de los dos fallos para controlar la intersección del suceso favorable con (6), sin suponer independencia condicional. Sobre $M_{p_j}$ el intercambio omitido fija cada posición. La paridad de la longitud cambia, así que los aciertos de $W$ pasan a puntuar en (7), salvo errores de estimación. Como $A_*\le1/16$, la puntuación es al menos $(1-1/16-1/8-1/8)n=11n/16$. Para cada $j$ la probabilidad de inclusión supera $1/2$. No hace falta éxito simultáneo en todos los pasos.

**Información, líneas 137–148.** La ley producto $\nu\otimes P_{D_j}$ da al suceso de inclusión probabilidad a lo sumo $q$ por el recorte. La ley conjunta le da al menos $1/2$. La desigualdad log-suma aplicada a este suceso y a su complemento da
$$
I(p_j;D_j)\ge \tfrac12\log(1/q)-\log 2\ge R/2,
$$
pues $q\le60C\tau b/d$ y $60C\tau\le6\cdot10^{-12}<1/(4e)$. Por independencia de $p_j$ respecto de $S$ y del prefijo, el miembro izquierdo coincide con $I(p_j;Z\mid S,p_1,\ldots,p_{j-1})$. Al sumar, la regla de la cadena da $LR/2\le2k\log n$. Como $\tau/d\ge4$, redondear al par inferior deja $L\ge\tau/(2d)$. Además $k\le65\kappa^{-1}\log n$. Así se obtiene $d\log^2 n\ge(\tau\kappa/520)R$, con la constante anunciada.

## Teorema 1 y consecuencias

**Transferencia, líneas 150–169.** Hay $s^2$ parejas ordenadas. Los dos bits de los cruces suman $2e(U,V)$ sobre ellas. Las diagonales contribuyen $2s$ y cada pareja con signos diferentes contribuye uno. Toda otra pareja fuera de la diagonal aporta cero, pues ambos cruces ocupados violarían la condición arcoíris. Esto verifica (8), incluido el término $+2s$.

* Con $m\le n/2$, la capacidad $mn$ da $\epsilon\ge0$. Si $\epsilon<1/10$, quedan al menos $0.4n$ colores usados, de modo que $C=3$ basta. Al borrar las filas y columnas omitidas se pierden a lo sumo $2a_p n^2$ celdas. De (8) resulta $d\le 2\epsilon+5a+2/n\le12\epsilon+2/n$. La alternativa $d>1/2$ obliga a una separación constante para $n$ grande. En el resto, (5) permite tomar $c_3/24$ en (2) para $n$ grande.
* Con $|A|\ge n^2/2$, la media de $a_p$ en la paleta completa es a lo sumo $2\eta/(1+2\eta)$. Markov deja al menos $m/2$ colores con $a_p\le4\eta$. Si $\eta=0$ todos son completos. Para $\eta\to0$ la selección tiene al menos $n/4$ colores no vacíos y cada celda pertenece como máximo a uno. La cota de pérdida ahora es $2a_p nm$ por la coloración propia. En (8), $(1-a_p)^2-1+4a_p m/n=a_p^2+4\eta a_p$. Esto explica el término $32\eta^2$ de (9) y la necesidad de controlar cada color seleccionado.
* Para $\eta\ge(\log n)^{-3/2}$ basta observar que $\sqrt{\log n}/\log\log n\to\infty$. En el otro caso $d\le5\eta+2/n$ y $b\le34/(\log n)^3$ eventualmente. La primera aplicación de (5) da $d/b\ge(c_4/34)\log n$. La segunda da $d\ge(c_4/2)\log\log n/(\log n)^2$ para $n$ grande. Se puede tomar $c_4/20$ en (1) y el mínimo de ambas constantes en el enunciado conjunto.

**Signos exactos y torneos, líneas 49 y 171–179.** Si los signos cruzados son opuestos fuera de la diagonal, $b=(1-a)/n$. Para $d\le1/2$, la primera aplicación de (5) da $d/b\ge c_C n/(\log n)^2$ y la segunda $d\ge c_C/(2\log n)$ eventualmente. Restar $b\le1/n$ conserva el orden. Para $d>1/2$, $a>1/2-1/n$ directamente.

En [el modelo con marginal común](../notes/orientations.md), asignar átomos distintos en una realización exige $r\le N$. Rellenar con filas ausentes deja $a=1-r/N$ y cada incidencia tiene probabilidad a lo sumo $C/N$. En un torneo, las dos entradas cruzadas son opuestas para todo par distinto, independientemente de los lazos. Si hay coincidencias y $r\le N$, retener un representante por átomo utilizado solo reduce cada probabilidad de incidencia. Se obtiene $a=1-\mathbb E D/N$, donde $D$ cuenta los átomos distintos utilizados. Por ejemplo, con dos vértices, hacer que ambos elijan el mismo conjunto unitario al azar con probabilidades iguales da un torneo con lazos, $D=1$ y $r=N=2$. El ejemplo distingue las dos cantidades, sin pretensión asintótica.

**Comparación, líneas 22 y 186.** La [cota anterior](../team/810/construccion/parciales.md) aplicada con $|A|\ge n^2/2$ exige una fracción media omitida $\gg1/\log^2 n$. Por sí sola da $\eta\gg1/\log^2 n$. Contrasté los datos de [Gyárfás, Sárközy y Wagner](https://doi.org/10.1016/j.disc.2026.115005) en Crossref y la definición y el corolario de [Davis y OpenAI Codex](https://github.com/1337isnot1337/solved-conjectures/blob/dc0fa55e2bf8de81dc1e1f6d6d3986c2d520f91c/research/erdos-burr-graham-sos-rainbow-four-cycle/ALIGNMENTS.md), objeto Git `cd358320a987a436970ec6fce89722c6870c18e6`. En una coloración perfecta de grado $m$ se tiene $|A|=mn$ y el corolario da $n\ge2m$ para $m\ge3$. También se deduce la aplicabilidad de (2) sin invocar ese resultado. Para cualquier color completo, (8) y las diagonales dan $n^2-2mn+2n\ge n$, así que $m\le(n+1)/2$. Para $n$ grande (1) excluye entonces $m\ge n/2$. No se ha revisado íntegramente el artículo de la revista ni se certifica prioridad bibliográfica.

## Reproducción y comprobación independiente

Desde la raíz del proyecto con Python 3.12.14 y biblioteca estándar, ejecuté

```sh
set -o pipefail
python3 -B experiments/swap_lists.py | cmp - outputs/swap-lists.txt
python3 -B -u review/swap-lists-check.py | tee outputs/swap-lists-review.txt
python3 -B review/swap-lists-check.py | cmp - outputs/swap-lists-review.txt
```

Ambas comparaciones coincidieron byte por byte. El [programa original](../experiments/swap_lists.py), con semilla `810128`, contó 5152 palabras y 138 564 candidatos. Las 1086 pruebas dentro del presupuesto usan las pérdidas del sufijo en cada paso, lo que basta para la desigualdad local. Hubo 462 puntuaciones grandes, 420 del paso verdadero. La unión de las dos familias de intercambios sin puntos fijos consta de caminos y ciclos pares, pues en un ciclo de longitud al menos tres alternan las familias. Se comprueba la consistencia de los signos construidos.

El [control independiente](swap-lists-check.py) no importa el programa original. La [salida](../outputs/swap-lists-review.txt) recoge cuatro comprobaciones.

* Entre las 17 408 parejas de matriz de signos y biyección parcial de orden tres hay 11 636 admisibles, 2736 con signos marcados de ambos tipos. Se verificaron la trasposición y la cota de transferencia de distancia para cada pareja cubierta. Probar (4) en un solo orden aceptaría 1692 ejemplos adicionales.
* Se enumeraron las tablas propias arcoíris para $(n,m)=(3,3),(4,2),(4,3)$, permitiendo colores vacíos. Para cada primera fila de tamaño $k$ se fija la forma canónica por permutación de colores y columnas y se multiplica por $\binom nk m!/(m-k)!$. Resultan 7588, 25 905 y 1 230 721 tablas. Se verificaron (8), las cotas de pérdida y las desigualdades de selección aplicables. En estos tamaños pasan todos los colores en los casos de selección.
* Para probar el descarte de colores se enumeraron por separado los 843 perfiles de tamaños, salvo permutaciones de la paleta, con capacidad suficiente para llenar al menos la mitad de la tabla en los seis pares $(n,m)$ del programa. En 482 de ellos se descarta al menos un color. Se comprobó el número mínimo de colores retenidos y la cota cuadrática en sus déficits. Esta cuenta solo utiliza las restricciones de capacidad y no afirma que cada perfil admita una tabla arcoíris.
* En 49 filas, cuatro emparejamientos de pesos $(1,1,2,3)/7$ se solapan y hay defectos fuera de la diagonal. Se ensayaron todas las palabras de longitud cuatro y dos muestras de índices independientes de la palabra. Entre las 8192 pruebas de candidato hubo 976 puntuaciones grandes en los 640 pasos dentro del presupuesto de coordenadas. Se verificaron el transporte por prefijos, la independencia de la palabra posterior, las cotas de incidencias y que la lista final es función de los datos. Se usó un umbral de prueba $3/7$ para activar las dos ramas del recorte. Se vaciaron 800 listas. Con pesos enteros de masa total $T=4802$ se compararon exactamente las exponenciales de $T$ veces las informaciones, como cocientes de productos de potencias enteras. Para cada paso se verificó la desigualdad de procesamiento al pasar al suceso binario. El producto de las cuatro exponenciales coincide con la exponencial correspondiente de la entropía condicional del código.

La ley de muestras y el umbral finitos del último control se eligieron para ensayar el mecanismo. No se impone el régimen $L\le\tau/d$ ni se espera la probabilidad asintótica de éxito en ese ejemplo. Los cálculos finitos no demuestran los teoremas. Esta revisión tampoco es una formalización en Lean.

## SHA-256

```text
a8ef531e21e3b6ab88a6243ffbd4d742f8a3d3223fbe5e12955c4456e4bd95df  notes/swap-lists.md
6cb4e98c8bcad4b2777d6aa84a8decc5e30eb5e99784eafb5ca475b4c955df6f  experiments/swap_lists.py
21426de51a98785fa54879b34501ce380ff065fca72018fff7fbea2f63c3e10c  outputs/swap-lists.txt
8e70f5d0f69d98a6a5ab6c220279a19ba18d25b28bc124129bb1207f142ba9e0  notes/orientations.md
24d20b8296191ca2a1550cf63c9e780337aa009f4758555bdf713076454a419b  team/810/construccion/parciales.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
42c6784760e3dcff2eaf781d4a7d4443781bc6aa0f01b9705706a7d236520ca3  sources/810.html
a8f9fdec48a59126d71f4676828235066f991db989e2310831a2f6dcd8d13325  sources/GSWcross.json
f9bbb2393ac8fb565a18036dc19e864f84ad85f2068789312e4599592251ae91  review/swap-lists-check.py
7dc33f9a15561d4b42221b76ffe4b71c0a23d49d4b591dc0675e1c4ce33be4ef  outputs/swap-lists-review.txt
```
