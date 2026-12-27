# B-82 · De filas primas a progresiones con pasos arbitrarios

Codex, asiento pasos, 26 de diciembre de 2026. Argumento escrito para revisión.

## Resultado

Obtengo una equivalencia que delimita el alcance de explotar la primalidad, la densidad de los pasos y el intervalo común. También obtengo un factor de longitud para pasos arbitrarios. Queda abierta la cola pedida.

Para cada $0<b<1$ son equivalentes las afirmaciones siguientes.

* **T(b)**. Para cada $0<\eta<0.1$ fijo, en $[1,n]$ con una clase arbitraria por primo $n^{0.89}\le q\le n^{1-\eta}$ y multiplicidad $D$, uniformemente en las clases,
  $\sum_{D>n^{1-b}}D=o(n)$.
* **A(b)**. Dados $0<u\le v<\infty$, $0<\rho\le1$ y $\epsilon>0$ fijos, para $J$ suficientemente grande y $J^u\le K\le J^v$ entero, sean $J$ pasos enteros positivos distintos $d$, de tamaño arbitrario, con orígenes enteros arbitrarios $x_d$. Si $A\subset\mathbb Z$ finito contiene para cada $d$ al menos $\rho K$ de los términos $x_d+t d$, $0\le t<K$, entonces
  $$
  |A|\ge K J^{b-\epsilon}.
  $$

En particular, **el umbral exacto 0,359 equivale a A(0,641)**. Incluso la existencia de un mismo ahorro en el exponente para todo $\eta$ tiene que sobrevivir al paso a diferencias sin restricción de tamaño ni de factorización. La equivalencia usa todos los $\eta$ fijos y permite constantes dependientes de ellos. En A se requiere longitud polinómica y se admiten huecos de posición arbitraria. No afirmo equivalencia con el problema de longitud constante.

Incondicionalmente, si $\alpha$ es la raíz de $X^3-4X+2$ en $(3/2,2)$, para cada $0<\beta<1/\alpha$ pruebo
$$
 |A|\gg_{\rho,u,v,\beta} K (J/\log^2 J)^\beta. \tag{1}
$$
La ganancia para pasos arbitrarios frente a contar solo $JK$ diferencias distintas y aplicar proyecciones es el factor $K^{1-\beta}$ salvo logaritmos. Para las filas primas del encargo esto recupera el exponente de localización. No mejora $1/\alpha$ uniformemente.

## 1. De A a T, con margen en el extremo

La suma de las longitudes de las filas es $O(n)$ por Mertens para primos y el error de una posición por fila. Si T falla, en una sucesión el conjunto $H=\{D>n^{1-b}\}$ tiene $|H|=O(n^b)$ y recibe al menos $c n$ incidencias con $c>0$ fijo. Quitando filas que tienen en $H$ una proporción menor que cierta constante positiva queda masa $\ge cn/2$. Alguna banda $Q\le q<2Q$ de una partición diádica desde $n^{0.89}$ contiene $J\gg Q/\log n$ de esas filas, pues cada una pesa a lo sumo $2n/Q$. Tenemos $J\le 2Q$ y $Q\le n^{1-\eta}$.

Se prolongan las filas desde su primer término a $K=\lceil 2n/Q\rceil$ términos, manteniendo densidad positiva uniforme porque cada longitud inicial es $\ge n/(2Q)-1$. Por ejemplo $J^{\eta/2}\le K\le J$ para $n$ grande. A da
$$
 |H|\gg (n/Q)(Q/\log n)^{b-\epsilon}.
$$
Con $0<\epsilon<\min(b,\eta(1-b)/2)$ el exponente en $n$ es al menos $1-(1-\eta)(1-b+\epsilon)>b$ antes del logaritmo. Contradicción. El mismo argumento funciona para cualquier conjunto que recibe masa $cn$.

## 2. Muchas diferencias y orígenes repartidos en una partición común

Sea $L$ entero, fijo o creciente, con $K/L$ mayor que una potencia positiva de $J$. Se probará que hay un conjunto $A_0$ con
$$
 |A_0|\ll_\rho |A| L/K,\qquad
 j\gg_{\rho,v} J/(L\log^2 J) \tag{2}
$$
donde $j$ cuenta pasos distintos con una progresión de $L$ términos de densidad al menos $\rho/4$ en $A_0$. Solo necesitaremos el caso en que la cota inferior de $j$ tiende a infinito. El conjunto se obtiene tomando unas pocas celdas contiguas de una misma partición circular de $A$.

Pongamos $S=\lfloor\rho K/(32L)\rfloor$ y tomemos los primos $S\le s<2S$. Entre los productos $sd$ hay
$$
 \gg_v JS/\log^2 J \tag{3}
$$
valores distintos, incluso para pasos de altura ilimitada. En efecto, sea $V$ la unión de los pasos y sus productos. En el grafo que une $z$ con $sz$ en $V$, las aristas son distintas para cada par $(z,s)$. Es una parte de una retícula por las valuaciones primas, separando si hace falta el factor ajeno a los primos considerados. En $N$ vértices hay a lo sumo $N\log_2 N$ aristas. Para probarlo, si hay aristas se corta por un nivel de una coordenada variable, con tamaños $a\le N/2$ y $N-a$. Las aristas que cruzan forman un emparejamiento, a lo sumo $a$, y
$a\log_2 a+(N-a)\log_2(N-a)+a\le N\log_2 N$.
La inducción comienza con un vértice. Ahora $|V|\le J(1+2S)$ y hay al menos $\gg JS/\log S$ aristas por el teorema de los números primos. Restar $J$ vértices da (3).

Guardemos una representación por producto. Para $\theta$ uniforme en el círculo, un producto se acepta si
$$
 \|\theta d-a/s\|\le 1/(sK)\quad\text{para algún }1\le a<s.
$$
Los arcos son disjuntos y $\theta d$ es uniforme. La probabilidad es $2(s-1)/(sK)\ge1/K$. Elegimos un solo $\theta$ con $G\gg_v JS/(K\log^2 J)$ productos aceptados por promedio. Es un argumento determinista de existencia, también realizable recorriendo los intervalos entre extremos racionales.

Partimos el círculo en $S$ celdas iguales, y etiquetamos $z$ por la celda de $\theta z$. Para un producto aceptado, partimos los índices $t$ módulo $s$. Cada clase tiene a lo sumo $2K/s$ términos y al menos $\lfloor K/s\rfloor\ge 8L/\rho$. Al menos $\rho s/4$ clases tienen densidad $\ge\rho/2$, pues las otras aportan como máximo $\rho K/2$ marcas. En cada clase buena hay un bloque de $L$ términos consecutivos de esa clase con densidad $\ge\rho/4$, dividiendo en bloques y descartando menos de $L$ índices.

Para $0\le r<s$ todos los puntos de índices $t\equiv r\pmod s$ están en el círculo a distancia $\le1/s$ de $\theta x_d+ra/s$. Las posiciones ideales forman una malla de paso $1/s$. Cada celda contiene a lo sumo seis etiquetas iniciales de clases, contando las repeticiones de la etiqueta de $x_d+rd$, ya que ensancharla en $1/s$ por ambos lados da longitud $1/S+2/s\le4/s$. Toda la clase queda en la celda inicial y sus dos vecinas por lado, por la distancia $\le2/s$ entre puntos de la clase. Así cada producto aceptado sirve para al menos $\rho S/24$ celdas iniciales distintas.

Si $A_i$ reúne los elementos de $A$ etiquetados en las cinco celdas alrededor de $i$, entonces $\sum_i|A_i|\le5|A|$. Las celdas con $|A_i|>240|A|/(\rho S)$ son menos de $\rho S/48$. Por promedio en las demás, alguna conserva al menos $\rho G/48$ productos distintos. Tomando su $A_i$ queda (2). Esta cuenta usa los muchos orígenes por paso aumentado. Retener un solo origen antes de etiquetar perdería esa multiplicidad.

**Aplicación incondicional.** Para $\beta<1/\alpha$ positivo usamos el teorema de proyecciones racionales de Katz y Tao en la forma de [segunda ronda, §2](../../../concentracion/ronda2/RESULTADOS.md), con [contraste de fuentes](../../../concentracion/ronda2/REVISION.md). Hay un $k$ fijo tal que $m$ progresiones completas de $k$ términos con pasos distintos obligan a $\gg_\beta m^\beta$ puntos. En efecto, en la formulación con diferencia inyectiva se escogen dos índices distintos $u',v'$ de modo que $v'+(u'-v')/(1+r)$ sea entero para toda pendiente racional requerida $r\ne-1$, tomando un múltiplo común y trasladando. Esos índices y $v'$ para la vertical caben en un mismo intervalo fijo de $k$ índices. Las proyecciones son múltiplos fijos de términos de las filas. Tomemos $L$ fijo suficientemente grande por Szemerédi con densidad $\rho/4$ y longitud $k$. En (2) cada paso $h$ da uno completo $th$ con $1\le t\le L$. Se pierde a lo sumo un factor $L$ en el número de pasos. Aplicar proyecciones en $A_0$ y despejar da (1).

## 3. De pasos arbitrarios a una banda entera de primos

Supongamos que A(b) falla, con $|A|<K J^{b-\epsilon}$ en una sucesión y $0<\epsilon<b$ (se puede reducir). Fijemos $0<\lambda<\min(u/2,0.1,\epsilon/5)$ y $L=\lfloor J^\lambda\rfloor$. Por (2) podemos conservar exactamente $j=\lfloor J^{1-2\lambda}\rfloor$ pasos de $A_0$ para $J$ grande. Sea $p$ primo entre $j$ y $2j$ por Bertrand. Usaremos $n=p$.

Para $\phi$ uniforme en el círculo sea $f(z)=\lfloor p\{\phi z\}\rfloor$ módulo $p$. Dos pasos distintos $h,h'$ coinciden en imagen con probabilidad $\le2/p$, pues se requiere $\|\phi(h-h')\|\le1/p$. El número esperado de pares ordenados coincidentes, diagonal incluida, es $\le3j$. Elegimos un $\phi$ con a lo sumo ese número. Por Cauchy hay al menos $j/3$ imágenes distintas, y tras eliminar cero quedan $\ge(p-1)/8$ para $j$ grande.

En el ciclo módulo $p$ formamos
$$
 B=f(A_0)-\{0,\ldots,L-1\}.
$$
En efecto $f(x+th)-f(x)-t f(h)$ es congruente con un entero entre cero y $t$ por la parte entera de la suma de las fracciones. Por ello $B$ conserva las marcas de cada progresión para el paso $f(h)$. Multiplicando $B$ por $O(\log p)$ unidades y tomando la unión $C$ se obtienen todos los pasos no nulos con densidad $\ge\rho/4$ en alguna progresión de $L$ índices. Para verlo, en cada iteración se elige una unidad que cubra al menos un octavo de los pasos aún ausentes, por promedio en el grupo multiplicativo. En total
$$
 |C|\ll L\log p\, |A_0|\ll_\rho J^{b-\epsilon+2\lambda}\log J=o(p^b),
$$
porque $\epsilon>(2+2b)\lambda$. Las dos elecciones por promedio circular admiten barridos finitos, pues solo intervienen funciones escalonadas con extremos racionales.

Fijemos $\eta=\lambda/4$. Para **cada** primo $p^{1-2\eta}\le q\le p^{1-\eta}$, el entero $m=\lfloor p/q\rfloor$ cumple $m\le p^{2\eta}=o(L)$. Dividiendo la progresión de paso $q$ en bloques de $m$ índices, alguno tiene densidad $\ge\rho/8$ por descarte del resto. Llevamos los residuos $z$ a $1+z$ con $0\le z<p$. Ese bloque cruza el extremo del ciclo a lo sumo una vez, pues $(m-1)q<p$. Uno de los dos trozos aporta al menos $\rho m/16$ marcas en una sola clase real módulo $q$. Elegimos **toda** esa clase en $[1,p]$ y completamos arbitrariamente las demás filas del encargo. La misma imagen $H$ de $C$ sirve simultáneamente para todas.

Por Mertens y $m\ge p/(2q)$, la masa en $H$ es al menos
$$
 \frac{\rho p}{32}\left(\log\frac{1-\eta}{1-2\eta}+o(1)\right).
$$
La banda está dentro de la admisible. Los puntos de grado $\le p^{1-b}$ aportan a $H$ como máximo $p^{1-b}|H|=o(p)$. Esto contradice T(b) y completa la equivalencia. La pérdida de masa al reducir $\lambda$ explica por qué el argumento no da una equivalencia con una masa prefijada independiente del margen de exponente.

## 4. Corte y limitaciones

Con T(b), para cada $\eta$ fijo se puede truncar en $n^{1-b}$ con coste $o(n)$. Para una máscara común arbitraria de las posiciones, el peso truncado $w$ tiene $\sum w^2=O(n^{2-b})$. En una banda de $R\asymp P/\log n$ primos pequeños $P<r\le2P$, $P=n^\theta$, $1-b<\theta<1/2$, la suma $V$ de las discrepancias absolutas respecto de la media por clase cumple
$$
 V^2\le R(n+4P^2)\sum w^2=o(n^2R^2).
$$
Se aplica Cauchy en residuos, Parseval en cada módulo y la gran criba aditiva a las frecuencias no nulas separadas por $1/(4P^2)$, como en [B-76, §1](../sesgo/informe.md). La cola cuesta $o(nR)$ por triangular. Así un aumento uniforme de $b$ rebaja en igual cantidad el límite inferior estricto de $\theta$ para esta banda alta. En particular $b=0.641$ permitiría $0.36$. Con (1) solo se llega uniformemente a $\theta>1-1/\alpha$, aproximadamente $0.40303$ como frontera. La equivalencia no excluye una mejora por un argumento nuevo, ni ofrece un ejemplo que viole T.

## 5. Control finito

En esta carpeta, `python3 verificar.py` dio `CONTROL_OK`, código 0, con recibo local de 0,881 s bajo límites de 10 s y 2 GB. Con `python3 -O verificar.py --self-test` se exigió acarreo cero en el mismo cálculo y se obtuvo `VIOLATION: ('acarreo', 5, 1, -4, 1, 2, 1)`, código 10.

Se enumeraron las 1023 subfamilias no vacías de diez números con multiplicadores 2, 3 y 5, y 115128 casos de etiquetas con todas las máscaras no vacías para las tres tuplas $(s,S,L,K)$ del código, todos los numeradores no nulos, tres desplazamientos y errores extremos o cero. Se controlaron 8775 redondeos y la probabilidad de colisión integrando exactamente sobre las mallas de las parejas de pasos del 1 al 9 con módulos 5, 7 y 11. Se enumeraron 7948 retornos con todas las máscaras de cada bloque para módulos 7, 11, 13 y 17 y todos los pasos entre 2 y el módulo menos uno. Los márgenes se comprueban con racionales en ejemplos de distintas escalas. Son controles finitos, sin verificación Lean ni revisión independiente. El problema original sigue abierto.
