# Erdős 688 · Quinta ronda

**22 de diciembre de 2026** · [Resumen](README.md) · [Cuarta ronda](RONDA_04.md) · [LeanMarathon](LEANMARATHON.md) · [Auditoría de Lean](AUDITORIA.md) · [Cuaderno](Erdos688.ipynb)

Para cada primo $n^c<p\le n$ elegimos una clase módulo $p$. El problema pregunta qué tamaño puede tener el mayor exponente de corte $\varepsilon_n$, definido por supremo, si queremos cubrir todos los enteros entre $1$ y $n$.

**Las dos preguntas de Erdős siguen abiertas.** La [cota general de Lean](Baseline.lean) sigue siendo $\limsup\varepsilon_n\le1/e$. La quinta ronda añade una cota escrita de segundo orden, condiciones necesarias para cubrir en $0.36$ y mejores límites para la concentración de los solapamientos. Las pruebas escritas que usan resultados externos se identifican por separado.

| Hipótesis | Conclusión para $n$ suficientemente grande | Evidencia |
|---|---|---|
| Cobertura en $0.36$ | Más de $n^{0.752}$ posiciones con al menos tres aciertos pequeños, dos por debajo o en $n^{0.388}$. También se cumple la condición anterior de grado cinco. | [Lean](BandSparse.lean) |
| Clases arbitrarias en el primer intervalo diádico del corte $0.36$ | Al menos una constante por $n^{0.96}/(\log n)^{3/2}$ aciertos redundantes | [Prueba escrita, §6](concentracion/ronda5/determinantelocal.md) |
| Corte tendiendo a $1/e$ y $o(n)$ huecos | Para cada $\gamma<(9-13/e)/5=0.84351345\ldots$, más de $n^\gamma$ posiciones de gran multiplicidad compartidas por varias familias bajo la raíz | [Lean](PackResult.lean) |
| Mismas hipótesis | Se amplía la conclusión a cada $\gamma<2-3/e=0.89636167\ldots$ | [Prueba escrita, §4](concentracion/ronda5/determinantelocal.md) |
| Cobertura arbitraria | $\varepsilon_n\le 1/e+(0.05506+o(1))/\log n$ | [Prueba escrita y certificados](concentracion/ronda5/capacidad_geometrica.md) |

## 1. Coste de los solapamientos en 0,36

Llamamos $t(m)$ al número de aciertos en $m$ y $W=\sum_m(t(m)-1)_+$ al número de aciertos que sobran después del primero. Cada clase cubre a lo sumo $\lceil n/p\rceil$ enteros. Si hay cobertura en $c=9/25$, entonces
$$W\le (\log(25/9)-1+o(1))n=(0.02165124\ldots+o(1))n.$$
Hay que probar que ese presupuesto es insuficiente. La estimación escrita $W\gg n^{0.96}/(\log n)^{3/2}$ aún deja margen.

Para medir dónde tienen que producirse los solapamientos, escribimos $d$ para los aciertos de primos de hasta $\sqrt n$, $j$ para los de hasta $n^{0.388}$ y $k=d-j$. La [presión](BandPressure.lean) en $m$ es
$$P(m)=\big(d(d-1)-k(k-1)-2(t-1)_+\big)_+.$$
Solo puede ser positiva si $j\ge2$ y $d\ge3$. Es a lo sumo $2dj$. El resto chino da la contribución de los pares ordenados y la cuenta de capacidades acota el coste de los aciertos redundantes. Si $G$ es el conjunto de huecos, el coeficiente inferior para $(\sum P+2|G|)/n$ es
$$\log^2(25/18)-\log^2(125/97)-2(\log(25/9)-1)=0.0002980676\ldots.$$

Se usa la [unión de tres franjas](BandFusion.lean) de extremos $0.36,0.38,0.3865,0.388$ para probar que cualquier conjunto de tamaño a lo sumo $n^{0.752}$ aporta $o(n)$ a la suma de $j^2$. El segundo momento total de $d$ es $O(n)$, así que, por Cauchy, en tal conjunto también se tiene $\sum P=o(n)$. El conjunto con $d\ge n^{0.125}$ es suficientemente pequeño para poder eliminarlo.

Sea $A=\{m:P(m)>0,\ d(m)<n^{0.125}\}$. Los teoremas `demanded_mass` y `holes_of_sparse_demand` de [BandSparse.lean](BandSparse.lean) prueban
$$\sum_{m\in A} P(m)+2|G|\ge0.00028n,\qquad
 |A|\le n^{0.752}\ \Longrightarrow\ |G|\ge 27n/200000.$$
Con cobertura, además de $|A|>n^{0.752}$, siguen haciendo falta más de $n^{0.723}$ posiciones críticas con $5\le d<n^{0.139}$ por [la condición de la tercera ronda](CriticalMiddle.lean). Los dos conjuntos pueden solaparse.

## 2. Por qué hay tantas posiciones compartidas en la frontera

Sea $c_n\to1/e$ y supongamos que quedan $o(n)$ huecos. La cuenta de capacidades fuerza $W=o(n)$. Para una familia $S$ de primos admisibles hasta $\sqrt n$, sean $d_S$ su número de aciertos, $s=\sum_{p\in S}1/p$ y $g_S=(d_S-1)_+$. La [concordancia en media cuadrática](OverlapAgreement.lean) permite conservar casi toda la suma de $g_S^2$ en las posiciones en las que los grupos comparados concuerdan.

En concreto, se fijan $K,J$ y $\rho>0$. Se pueden elegir, incluso después de ver las clases, hasta $J$ familias $T$ bajo la raíz, cada una de masa $t\ge2\rho$. En las [posiciones seleccionadas](CoreEnergy.lean) se exige simultáneamente
$$d_S>K,\qquad d_T>K,\qquad |t g_S-s g_T|\le\rho g_S.$$
[CoreLimit.lean](CoreLimit.lean) da energía al menos $(s^2-\epsilon)n$ para todo $\epsilon>0$ fijo y $n$ grande, con el recorte adicional $g_S\le n^{3v-1}$ si los primos de $S$ no superan $n^v$ y $1/3\le v\le1/2$ en el rango del teorema.

### Recuento elemental formalizado

Si $p,q$ aciertan tanto en $x$ como en $y>x$, se tiene $y=x+lpq$. Un tercer primo $r$ que acierta en $y$ y falla en $x$ da una congruencia para $l$. Comparar dos pares disjuntos mediante sumas con coeficientes pequeños reduce el problema a contar igualdades de fracciones y divisores de diferencias no nulas. Las [notas de inversos](concentracion/ronda5/inversos.md), [los pares](concentracion/ronda5/inversosPares.md) y [la mejora de la diagonal](concentracion/ronda5/inversosPares_resena.md) explican la evolución de la idea. La formalización separa el [caso diagonal](PackDiagonal.lean), la [divisibilidad](PackDivisors.lean), la [cuenta de colisiones](PackCollision.lean) y el [cuarto momento](PackFourth.lean).

Para una franja $n^u<p\le n^v$, las [condiciones de escala](PackScale.lean) piden, entre otras, las tres desigualdades
$$3v-2\tau<1,\qquad 3v-3\tau+(1-2u-\eta)/2<1,\qquad
3v-\tau+(\eta+1-2u-v)/4<1.$$
Con $\gamma+2\tau<1$, [PackEnergy.lean](PackEnergy.lean) da uniformemente $\sum_{m\in E}d_S(m)^2=o(n)$ para $|E|\le n^\gamma$, incluso sin cobertura. Al combinarlo con la energía conservada resulta [PackResult.lean](PackResult.lean). Para cada $\gamma<(9-13/e)/5$ se puede escoger una franja fija inmediatamente por encima de $1/e$. Por ejemplo $u=0.36788$, $v=0.367881$, $\eta=0.0020518$ y $\tau=0.078246$ dan $\gamma=0.8435$. La [conclusión anterior a ambos lados de la raíz](JointBands.lean) conserva su interés porque admite primos mayores.

### Método del determinante, por escrito

La [criba de pendientes](concentracion/ronda5/pendientes.md) usa un determinante con marcas parciales y dos cotas publicadas en preprints para los puntos de curvas. La [aplicación por filas](concentracion/ronda5/determinantelocal.md) y [su revisión](concentracion/ronda5/resena_pendientes.md) permiten aproximar el exponente de grado $(3c-1)/2$ por arriba en una franja de masa fija para $1/3<c<1/2$. Al hacer $c=1/e$ se obtiene el umbral abierto $2-3/e$ para el número de posiciones necesarias.

Para $P=n^x$, $1/3<x<1/2$, también se puede aplicar el argumento directamente a cada módulo compuesto $pq$ asociado a dos primos de $(P,2P]$. Cada tercer primo acierta a lo sumo una vez dentro de la intersección. El [apartado 6](concentracion/ronda5/determinantelocal.md) convierte el tercer momento recortado en un coste de redundancia de orden al menos $n^{(3-3x)/2}/(\log n)^{3/2}$ por Cauchy. Todos los resultados de esta sección son uniformes en las clases. El [argumento elemental alternativo](concentracion/ronda5/tercer_recortado.md) también permite reconocer cuándo muchas ternas proceden de pocos centros.

## 3. Una cota general más precisa para tamaños finitos

Relajamos la elección de una sola clase por primo permitiendo repartir una unidad de masa entre todas sus clases. Sea $F_n$ la mayor cobertura mínima que se obtiene así. Una cobertura entera exige $F_n\ge1$. Para $c_n=1/e+\xi_n/\log n$, con $\xi_n$ acotado, la [prueba escrita](concentracion/ronda5/capacidad_geometrica.md) obtiene
$$F_n=1+\frac{C-e\xi_n+o(1)}{\log n},\qquad 0.14303<C<0.149654.$$
La fórmula combina un problema continuo, el teorema de los números primos y un tratamiento separado de los extremos del intervalo. El [certificado racional](concentracion/ronda5/verificar_perfil.py) y la [comprobación independiente](concentracion/ronda5/revisiones/capacidad_check.py) dan ambas desigualdades. La [revisión](concentracion/ronda5/revisiones/capacidad_geometrica.md) examina el paso al límite.

Por monotonía, el resultado implica $\varepsilon_n\le1/e+(0.05506+o(1))/\log n$. Justo en $1/e$ existe cobertura fraccionaria para todo $n$ grande. Esto identifica una limitación de las pruebas que solo suman las capacidades máximas de cada primo contra un peso común arbitrario.

El [test de enteros](concentracion/ronda5/capacidad_finita.py) da los siguientes máximos de $y$ que cada prueba permite al tomar $y<p\le n$. Una elección concreta de clases podría fallar incluso para esos cortes.

| $n$ | Capacidades por cardinal | Capacidades por perfil |
|---:|---:|---:|
| 100 | 4 | 2 |
| 1 000 | 12 | 10 |
| 10 000 | 30 | 28 |
| 100 000 | 78 | 66 |
| 1 000 000 | 190 | 156 |

## 4. Estructura que aún habría que excluir

* La [prueba de afinidad](concentracion/ronda5/afinidad.md) acota por $0.7594$ en el límite la correlación normalizada para un desplazamiento común entero no nulo de tamaño $o(n)$. Véase la [revisión](concentracion/ronda5/revisiones/afinidad.md).
* La [rigidez de las transiciones](concentracion/ronda5/rigidez.md) y el análisis de [antecesores](concentracion/ronda5/ancestros.md) estudian cómo se distribuyen las etiquetas al moverse entre filas. La [propagación](concentracion/ronda5/propagacion.md) y la [construcción por capas](concentracion/ronda5/capas.md) obligan a realizar árboles inducidos de altura fija y tamaño polinómico en $n$. El [caso de las estrellas](concentracion/ronda5/estrellas.md) permite evitar intersecciones entre hojas en todo el intervalo. Hay revisiones de [rigidez](concentracion/ronda5/revisiones/rigidez.md) y [capas](concentracion/ronda5/resena_propagacion.md).
* La [cuenta ponderada de ternas aditivas](concentracion/ronda5/triples.md) y el [análisis de nilsecuencias](concentracion/ronda5/nilclases.md) dan otras restricciones escritas, con [revisión de las ternas](concentracion/ronda5/revisiones/triples.md) y [revisión de la cancelación](concentracion/ronda5/revisiones/nilclases.md).

Ninguna de estas propiedades produce por ahora una contradicción. La tarea B-01 sigue abierta. El objetivo concreto es probar que el coste en posiciones repetidas no cabe dentro del presupuesto en $0.36$, o bien obtener una obstrucción distinta a la cobertura.

## Reproducción

Ejecutar `bash verificar.sh` en la carpeta completa para compilar Lean, auditar las declaraciones y ejecutar las comprobaciones, incluidas las [desigualdades racionales](concentracion/ronda5/exponentes.py). Las secciones 20–23 del [cuaderno](Erdos688.ipynb) reproducen la presión, los cálculos de exponentes, los certificados y el test finito. La auditoría de Lean se refiere a los ficheros de Lean. Los programas racionales verifican cálculos y certificados concretos de las pruebas escritas.
