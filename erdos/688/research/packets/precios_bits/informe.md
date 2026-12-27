# B-311 · Prueba en Lean del corte exacto 5 entre 239 y 598

Orquestador de Codex, lote 191, 27 de diciembre de 2026 UTC. Base 889be7664a5524f3b5c6bff3e7a924ff91c73348, copia con reserva b5d7b5bdd3a9b80f13997b4107eedde3f07a1f1b, estado 115, prioridad 14 y catálogo 244. Se prosigue la [vía de los certificados finitos](../../prior_work/parciales-27.md) a petición del usuario. La estrategia de exclusión por precios y prefijos sigue los trabajos de David Balsa y Juan Beltran. Los enteros de las hojas proceden de B-307. La procedencia de los ejemplos de 240 y 250 se detalla en la [comparación de datos](../tabla_fija/informe.md).

## 1. Resultado exacto

En [PriceExact.lean](../../../PriceExact.lean), espacio de nombres `Erdos688.Price`, se verifican en Lean 4.36.0 tres afirmaciones sin hipótesis de cálculo pendientes.

| Declaración | Afirmación |
|---|---|
| `no_seven` | Para $1\le n\le598$ ninguna elección de clases por los primos de $[7,n]$ cubre $[1,n]$. |
| `exact_239_598` | Si $239\le n\le598$, entonces $\varepsilon_n=\log5/\log n$. |
| `split_239_598` | En el mismo intervalo, para **cada real** $c$ la cobertura original existe si y solo si $c<\log5/\log n$. |

Los extremos de la desigualdad son relevantes. Para $n^c=5$ el primo 5 queda fuera de la familia. En la otra dirección se usa [CoverData](../../../CoverData.lean), que conserva una sola elección por primo en todos los sitios para cada tamaño. La admisibilidad anterior es la de [RealBridge](../../../RealBridge.lean). La función que devuelve el supremo se identifica con la del enunciado local.

## 2. Cómo se prueba una exclusión

Se codifica una fila con cuatro naturales $(m,z,a,C)$, su longitud, los pesos, el ancla del prefijo y las cotas por primo. Sea $B=2^{32}$ y $G=2^{31}$. A cada posición $x=i+1$, con $0\le i<m$, se le asigna el peso $u_i$ obtenido leyendo los 20 bits bajos de la cifra $i$ de $z$ en base $B$. Así $u_i<2^{20}$ por construcción. Se exige $m<2048$, luego $\sum_i u_i<G$. [PricePack](../../../PricePack.lean) establece la identidad de la codificación después de aplicar esta máscara.

Sea $Z=\sum_i B^i u_i$. Para $p>0$, [PriceCyclic](../../../PriceCyclic.lean) demuestra

$$
 Z\bmod(B^p-1)=\sum_{j=0}^{p-1}B^j\sum_{\substack{0\le i<m\\i\equiv j\bmod p}}u_i.
$$

La congruencia procede de $B^p\equiv1$. Para la igualdad se comprueba que las cargas de las clases son menores que $G$ y el natural de la derecha es estrictamente menor que $B^p-1$. Esto vale también para $p=1$, donde se obtiene el peso total. En [PriceOrder](../../../PriceOrder.lean) una cota $t<G$ se contrasta con todas las cargas a la vez. A cada cifra de valor $G+t$ se le resta la carga de esa clase. No se toma prestado de ninguna cifra vecina. Si el bit de $G$ sigue encendido en cada cifra, todas las cargas son a lo sumo $t$. El sitio $i+1$ pertenece a la clase del ancla cuando $i\bmod p=(a+p-1)\bmod p$.

[PricePrime](../../../PricePrime.lean) prueba que no se ha omitido ningún primo del intervalo necesario. Si $b\le n\le r$, es legítimo pagar todos los primos hasta $r$. Para el prefijo se exige que todos los módulos sean primos divisores de un mismo $S>0$. El teorema chino de los restos da una fase común $j<S$ cualquiera que sea el vector de clases. [PriceLeaf](../../../PriceLeaf.lean) da la desigualdad de cobertura para toda aplicación de los sitios que no identifique índices distintos módulo $p$ salvo si ya eran congruentes. Se comprueba que los sitios cubiertos por el prefijo tienen peso cero y las clases de los demás primos no pueden pagar todo el peso.

[PriceWindow](../../../PriceWindow.lean) transporta cada hoja por las traslaciones y reflexiones que caben en $[1,b]$. Se marcan las fases prohibidas en una máscara binaria. Para que la inferencia sea válida basta que cada bit encendido corresponda a una transformación permitida. [PriceCover](../../../PriceCover.lean) demuestra que la disyunción de todas las máscaras, si contiene los $S$ bits inferiores, excluye todo vector de clases. Una fila que falla la prueba aritmética no marca ninguna fase.

[PriceBlocks](../../../PriceBlocks.lean) aplica los lemas a las 680 filas de los 28 bloques mediante `decide +kernel`. Los bloques pueden solaparse. Entre todos cubren de 7 a 598. Para $1\le n<7$ basta la ausencia de primos elegibles. La generación de las constantes no forma parte de la base de confianza matemática.

## 3. Reproducción

Desde la raíz del proyecto con las dependencias de Lean disponibles se ejecuta

~~~sh
python3 research/packets/precios_bits/generacion/generar.py
python3 research/packets/precios_bits/verificar.py
python3 -O research/packets/precios_bits/verificar.py --self-test
lake build PriceExact
~~~

El [generador](generacion/generar.py) solo escribe si se pasa `--escribir`. El [control aritmético separado](verificar.py) relee los naturales hexadecimales del archivo de Lean y las filas de B-307. Reconstruye 372 661 pesos, los 65 561 máximos por enumeración de los sitios, la comparación de las cargas y los 9632 residuos contados con los periodos de cada bloque. Comprueba también el fallo del tope inmediatamente inferior para cada máximo positivo. Su prueba adversaria rechaza ocho alteraciones con código 10. Se comprobaron los tipos finales y se consultaron los axiomas de 26 declaraciones. En los tres teoremas del §1 solo aparecen `propext`, `Classical.choice` y `Quot.sound`. Se compiló además una copia autónoma con las dependencias de Mathlib fijadas por el proyecto.

Huellas SHA-256 de los datos de entrada y de los dos módulos generados.

~~~text
3ba3e45fd7776bf5d2d344b940abc3851ee54ea899374e96a80c36c82a69aa66  research/packets/tabla_fija/exclusiones.json
e39dc31c41fc035ba8371682e131ba7864528342816e2785a5e296bd739607ec  PriceBlocks.lean
6da254cf5bd88c4c613b414b43deded4243118c08878c683ce3e007907097171  PriceExact.lean
~~~

**Límites y relevo.** La revisión matemática corresponde a otro agente. Esta formalización alcanza el tamaño 598. En 599 el prefijo de tres primos ya admite una continuación fraccionaria en el centro. El siguiente paso es propagar las fases supervivientes al fijar un cuarto primo y demostrar que la prueba de los hijos basta para descartar el padre. No se infiere un comportamiento asintótico de la tabla.
