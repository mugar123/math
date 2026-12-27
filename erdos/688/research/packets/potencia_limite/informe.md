# B-252 · La potencia límite de la separación en Lean

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva ae699d0124a989e79e20a903ac20b311bc5fe3c3, copia 86efd62574e89744637b89ababbbc85c9a0f78b7 en r20/potencia_limite. Versiones 81/11/138. El ejemplo de ensamblaje del productor de [B-249](../precio_movil/informe.md) sirvió para probar los denominadores. La compilación de esta ficha usa directamente los teoremas.

## 1. Resultado

En el problema original se elige una clase módulo $p$ por cada primo $n^c<p\le n$. El número de sitios de $\{1,\ldots,n\}$ que escapan a todas las clases es $g(c,a)$. En la versión fraccionaria se reparte una unidad de peso por primo entre sus clases, y se pide carga conjunta al menos uno en cada sitio. Sean $E=\varepsilon_n$ y $F=\varepsilon_n^*$ los supremos sobre los cortes positivos factibles en las dos versiones, con cero para el conjunto vacío.

Escribo
$$
 \alpha=1/e,\qquad \delta=3\alpha-1,\qquad
 A=10^{-20},\qquad V=A n^{-\delta}.
$$
Para todo $n$ suficientemente grande,
$$
 \boxed{F-E>V,\qquad
  \forall c\ge F-\tfrac32 V\quad \forall a,\quad
      g(c,a)>40nV.}                                                     \tag{1}
$$
En particular, en **cada** corte de $[F-V,F)$ se puede cubrir con fracciones y ninguna elección entera cubre todo. En el [enunciado con supremos positivos](../../../EdgeResult.lean) se cuantifica el conjunto de sitios perdidos después de la elección de las clases y se desarrollan las desigualdades de los primos y las congruencias. El corte $F-V$ del [testigo](../../../EdgeResult.lean) es positivo.

El [teorema anterior de Lean](../../../GapResult.lean) servía para toda potencia fija $\rho>\delta$. No se puede poner $\rho=\delta$ por un paso al límite en ese enunciado, pues el primer tamaño dependía de $\rho$. Ahora se alcanza la potencia exacta con una constante positiva. Matemáticamente, para todo $\rho>\delta$ fijo, $A n^{-\delta}/n^{-\rho}\to\infty$. El tamaño a partir del cual hay mejora puede ser enorme.

La [prueba escrita de B-240](../efectivo/alcance.md) es más fuerte en la constante y en el umbral. [B-241](../curvatura/alcance.md) y [B-228](../brecha_entera/alcance.md) usan una estimación adicional de las ternas y mejoran la potencia. (1) no identifica un primer $n$. El término $V$ tiende a cero y es $o(1/\log n)$. No mejora la cota general $\limsup E\le1/e$.

## 2. Cómo se pagan los dos cambios de escala

1. **Del umbral real al tamaño.** Sea $P=n^F$. [Mobile.holes_at_endpoint](../../../MobileHoles.lean) da $g(F,a)>n^2/(2\cdot10^{10}P^3)$ para toda elección. [CutEstimate.numerical_scale](../../../CutEstimateScale.lean) da $n^{2-3/e}/4\,000\,000<n^2/P^3$. Por tanto
$$
 g(F,a)>\frac{n^{1-\delta}}{8\cdot10^{16}}>1000\,A n^{1-\delta}.
$$
El primer factor de la izquierda procede de cruzar las franjas $(P,2P]$ y $(n^{0{,}38},n^{0{,}43}]$, con certificado de coste para todo el conjunto de primos del extremo. Se utiliza la versión **sin hipótesis de recuento adicional**.
2. **De un corte al otro.** [SieveSlice.cost](../../../SieveSlice.lean) demuestra [Pass.Cost](../../../PassWindow.lean) para cada $n$, usando el recuento de primos de [SieveSliceCount](../../../SieveSliceCount.lean). La [transferencia](../../../PassScale.lean) admite $V$ porque $0<\delta<3/20$. Bajar hasta $F-3V/2$ cuesta a lo sumo $960nV$. Los nuevos primos incluyen $P$ si es primo. Quedan más de $40nV$ huecos allí y en cada corte mayor. Se obtiene $E\le F-3V/2<F-V$. El [enlace de las pruebas](../../../EdgePower.lean) no toma como hipótesis ni Cost ni una estimación de la posición de $P$ o de los pesos.
3. **Del supremo al testigo.** La [comparación de supremos](../../../PassRange.lean) proporciona las versiones restringidas a exponentes positivos y la afirmación para todos los $c$ de la ventana inferior cerrada y superior abierta. En $c=F$ siguen quedando huecos enteros, pero la cobertura fraccionaria ya no existe.

## 3. Coeficientes y uso futuro de las ternas

El [resultado con coeficiente variable](../../../EdgeCoeff.lean) admite en (1) todo $A$ fijo con
$$
 0<A<A_0=\frac{\exp(-3(3+\log4+1/e))}{2\cdot10^{13}}.
$$
Basta elegir $K=-\log(2\cdot10^{13}A)/3$ en la [estimación por el teorema de los números primos](../../../CutEstimateScale.lean). En particular, para cada tal $A$ se tiene eventualmente $n^\delta(F-E)>A$. El umbral puede depender de $A$. Se mantiene la fórmula con el factor $40$ en el recuento y $3/2$ en el desplazamiento del corte. No se afirma que se admita $A=A_0$.

Por separado se obtiene la [interfaz condicional](../../../EdgeTrim.lean). Sean $S=(P,2P]\cap\mathbb P$, $s=|S|$, $x_i$ el grado de $S$ en $i$. Si en un tamaño grande $n$ se dan $L\ge n$, $n^{-3/20}\le V$, $12V\log n\le1$, y
$$
 \forall a\qquad
 \sum_{i\colon x_i^2\le4s} x_i(x_i-1)(x_i-2)\le L,\qquad
 2\cdot10^{13} V P^3 L \le n s^3,
$$
se recuperan las dos conclusiones de (1) para ese $V$. La escala y el límite de ternas se cuantifican después de $n$. Cuando $1000nV$ queda por debajo de la cota ya disponible en $F$ se usa esa cota. En caso contrario se aplica [Mobile.holes_with_triples](../../../MobileTrim.lean). El recorte está en el grado de los primos de $S$ y las ternas son ordenadas, sin ponderación. Esta interfaz es una consecuencia adicional y no se usa para (1).

## 4. Controles

Dos pasadas de Lean 4.36.0 con avisos como errores, la segunda en orden EdgePower, EdgeCoeff, EdgeResult, EdgeTrim. Los nueve teoremas declaran exclusivamente propext, Classical.choice y Quot.sound. Pasaron git diff --check y python3 tools/check_public.py. Las fuentes y sus huellas están en el relevo. La revisión de los tipos finales y la compilación común corresponden a la integración.

El siguiente ensayo es estimar las ternas en todo $(P,2P]$ mediante varias traslaciones de las filas de cada pareja. El argumento de B-241 se aplicó a una franja más corta. No se le atribuye la hipótesis de §3 sin una nueva comprobación.
