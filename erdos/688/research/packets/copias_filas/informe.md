# B-253 · Trasladar las filas para contar ternas en todo un intervalo de razón dos

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva b9b0ec22b0d7c97a09aaa40dcd30433e6d8db819, copia 498c44d40ce52cb4384f29f6c74243b22cb346b2 en r20/copias_filas. Versiones 82/12/141. Prueba escrita.

## 1. Resultado

Sean $P\ge2$ real, $1\le n<P^3$ entero y $S\subset(P,2P]$ un conjunto de $s$ primos. Fijada una clase $a_p\bmod p$ por cada $p\in S$, escribo
$$
 x_i=\#\{p\in S:\ i\equiv a_p\bmod p\},\qquad
 K=\left\lceil\frac n{P^2}\right\rceil,\qquad B=\sqrt{sK}.
$$
Para **toda** elección de las clases,
$$
 \boxed{\quad
 U_*:=\sum_{i=1}^n x_i(x_i-1)\min\big((x_i-2)_+,2K\big)
              \ \le\ 24 s^2 B .
 \quad}                                                               \tag{1}
$$
En particular, si $s\le K^2$, se tiene
$$
 U:=\sum_{\substack{1\le i\le n\\ x_i^2\le4s}}x_i(x_i-1)(x_i-2)
       \le U_*\le24s^2 B .                                             \tag{2}
$$
La primera desigualdad de (2) incluso conserva las ternas completas hasta grado $2K+2$ y una parte de los aciertos de grado superior. El recuento es de ternas ordenadas, sin pesos. No se supone cobertura.

**Motivación.** En [B-241](../curvatura/informe.md) se probó una cota $8s^2B$ para $U$ en una franja de razón $1{,}21$ del problema 688 bajo las condiciones explícitas de aquel trabajo. Aquí se obtiene una constante mayor, una afirmación finita para conjuntos arbitrarios de la franja completa y un tratamiento distinto de los conjuntos de rango insuficiente. Se conserva la potencia de esa estimación. La franja y el recorte de (2) son los del [criterio de Lean](../../../EdgeTrim.lean). La prueba de (1) es matemática y queda fuera de lo comprobado por el núcleo de Lean.

**Ensayo y falsación.** El punto de partida es la fila por pareja de [B-218, §§1–3](../incidencias_altas/informe.md), el traslado de representantes del §6 de ese informe y las alineaciones de [B-239](../listas_dobles/informe.md). Una relación de grado del orden de $B$ entre los productos y sus residuos puede tener muchos términos y factores. Se hacen $K$ copias de cada fila alta antes de buscar la relación. El índice de la marca pasa de $t$ a $t-j$, de modo que el número de etiquetas posibles crece menos del doble. Las copias fuerzan a los factores de la relación a aparecer en grupos de $K$ traslaciones. Se conserva una de cada $K$ y se obtiene una relación de grado como máximo $B/(5K)$ en una selección de representantes. Las excepciones se pagan contando raíces y primos divisores de la parte de grado máximo. El argumento fallaría si se contaran varias copias de un mismo producto al limitar la multiplicidad de una raíz, o si se supusiera que la parte superior nunca se anula en una dirección. Comprobaremos ambos puntos.

## 2. Filas y marcas

Para cada pareja no ordenada $e=\{p,q\}$ de primos distintos de $S$, sean $M_e=pq$ y $1\le z_e\le M_e$ el representante simultáneo de las dos clases. Los $M_e$ son distintos. Los sitios de la pareja en $[1,n]$ son los $i=z_e+t M_e\le n$ con $t\ge0$. Se cumple $t<K$ porque $M_e>P^2$. En ese sitio se eligen arbitrariamente
$$
 \min(x_i-2,2K)
$$
de los otros primos que inciden en él. Cada uno da una marca $(r,t)$ de la fila $e$. Dado $r$, hay a lo sumo una marca en la fila, pues $pqr>P^3>n$. Si $m_e$ es el número de marcas de la fila, entonces
$$
 2\sum_e m_e=U_*,\qquad m_e\le s,\qquad
 \#\{\text{marcas de }e\text{ con índice }t\}\le2K.                    \tag{3}
$$
El factor dos es el de los dos órdenes de la pareja.

Basta considerar $s\ge1$. Si $K\ge s$, entonces $s\le B$ y (3) basta. Si $B<5$, entonces $s/B=B/K<5$ y también basta. Suponemos en adelante $1\le K<s$ y $B\ge5$. Como todos los primos de $S$ son impares y el intervalo tiene longitud $P$, se tiene $s\le P/2+1\le P$. En particular $K<B<s\le P$.

Llamo alta a una fila con $m_e>23B$. De cada una tomo los $K$ puntos enteros
$$
 v_{e,j}=(M_e,z_e+jM_e),\qquad 0\le j<K.                                \tag{4}
$$
No importa que la segunda coordenada exceda $n$. Ambas coordenadas son a lo sumo $4P^2K\le P^5$. En cada copia se conservan todas las marcas de la fila, con etiqueta cambiada a $(r,\tau)$, $\tau=t-j$. En esa copia se tiene
$$
 Y+\tau X\equiv a_r\bmod r,\qquad -(K-1)\le\tau\le K-1 .                \tag{5}
$$
Para cada $r$ una copia tiene a lo sumo una etiqueta. Para distintos $j$ se permiten distintas etiquetas de un mismo primo. La cantidad total de etiquetas posibles es a lo sumo $s(2K-1)$.

## 3. Una relación para todas las copias

Escribo $H(l)=(l+1)(l+2)/2$, $l=\lfloor B/5\rfloor\ge1$ y $J=H(l)$. Existe un polinomio no nulo $G\in\mathbb Q[X,Y]$ de grado total a lo sumo $l$ que se anula en todos los puntos (4).

Si no existiera, podríamos escoger $J$ puntos con determinante entero $\Delta\ne0$ de evaluación en los $J$ monomios de grado a lo sumo $l$. Tenemos $J\le3l^2\le P^4$, luego
$$
 |\Delta|\le J!\,P^{5lJ}\le P^{(5l+4)J}.                              \tag{6}
$$
Para cada $r\in S$ sea $v_r$ el número de puntos escogidos marcados por $r$. Las $v_r$ filas de evaluación módulo $r$ pertenecen a la unión de $2K-1$ familias. En cada familia el rango es a lo sumo $l+1$, pues al sustituir $Y=a_r-\tau X$ los monomios se hacen polinomios univariados de grado a lo sumo $l$. Por tanto
$$
 \operatorname{rank}_{\mathbb F_r}\Delta_{\rm mat}
 \le J-v_r+(2K-1)(l+1),
$$
donde $\Delta_{\rm mat}$ es la matriz que define $\Delta$. Si su rango es $j_r$, entonces $r^{J-j_r}\mid\Delta$. Basta restar a cada fila fuera de una base de filas una combinación entera de las de la base que la reproduzca módulo $r$ y extraer $r$ de las filas resultantes. Solo se usa el rango módulo el primo.

Los primos son distintos y $r>P$. Así, tomando logaritmos de base $P$,
$$
 \frac{\log_P|\Delta|}{J}
 \ge\frac1J\sum_r (J-j_r)
 \ge \frac1J\sum_r v_r-\frac{s(2K-1)(l+1)}J
 >23B-\frac{4B^2}{l+2}>3B.
$$
Cada copia escogida tenía más de $23B$ marcas y $l+2>B/5$. Esto contradice (6), pues $5l+4\le B+4<3B$. Queda demostrada la existencia de $G$. No se necesita un determinante en el cociente por una curva ni una estimación de potencias sucesivas de una recta.

## 4. Retirar las copias con coste de grado $1/K$

Sea $T^jG(X,Y)=G(X,Y+jX)$, para $j$ entero. Todos los puntos base $(M_e,z_e)$ de las filas altas anulan simultáneamente $T^jG$, $0\le j<K$. Sea $H_*$ el máximo común divisor en $\mathbb Q[X,Y]$ de esos $K$ polinomios. Hay a lo sumo $l^2$ filas altas cuyos puntos base no anulan $H_*$.

En efecto, tales puntos anulan a la vez los cocientes $Q_j=T^jG/H_*$. Si $Q_0$ es constante, no hay ninguno. En otro caso, para cada factor irreducible de $Q_0$ alguna $Q_j$ no es divisible por el factor. Elijo una combinación lineal racional de los $Q_j$ coprima con $Q_0$. Solo hay que evitar una unión finita de subespacios propios en el espacio de coeficientes sobre el cuerpo infinito $\mathbb Q$. Por ejemplo se pueden ensayar los coeficientes $1,t,\ldots,t^{K-1}$, ya que cada condición excluye finitos enteros $t$. Ambos polinomios tienen grado a lo sumo $l$ y los puntos son distintos. Se aplica la cota de Bézout de [B-241, §3.1](../curvatura/informe.md).

Para recordar la justificación, si dos polinomios coprimos de grados positivos $a,b$ compartieran $ab+1$ puntos racionales, un cambio $X'=X+cY,\ Y'=Y$ separaría sus primeras coordenadas y haría constantes no nulos los coeficientes de $Y'^a,Y'^b$, evitando finitos enteros $c$. Siguen siendo coprimos en $\mathbb Q(X')[Y']$ por el lema de Gauss. El determinante de Sylvester en $Y'$ no es nulo porque el mapa $(U,V)\mapsto U f+V g$ en grados menores que $b,a$ es inyectivo. En las $ab+1$ abscisas hay raíz común, luego el determinante se anula. Su grado en $X'$ no supera
$2ab+\binom b2+\binom a2-\binom{a+b}2=ab$,
sumando por cada columna de $Y'^j f$ la cota $a+j-i$ en la fila $Y'^i$ y análogamente para $g$. Es una contradicción. Un polinomio constante no nulo no tiene ceros.

Descarto además los puntos base que anulan algún factor de $H_*$ que solo dependa de $X$. Son a lo sumo $l$ por la distinción de los productos. Si no quedan filas, se omiten los pasos de selección y se pasa al balance del §6.

Agrupo los factores irreducibles distintos de $G$ que dependen de $Y$, salvo escalares racionales no nulos, por sus órbitas bajo $T$. Cada órbita es libre. En efecto, para $h=\sum_{i=0}^m h_i(X)Y^i$, $m>0$ y $h_m\ne0$, la igualdad $T^a h=\lambda h$ exige $\lambda=1$ por el coeficiente de $Y^m$, y $m a X h_m=0$ por el siguiente. Así $a=0$. El operador es un automorfismo y conserva el grado total.

En cada órbita elijo un representante $h_i$ y pongo
$$
 A_i=\{a\in\mathbb Z:T^a h_i\hbox{ divide a }G\}.
$$
Son conjuntos finitos y $\sum_i |A_i|\deg h_i\le l$. Si $T^b h_i\mid H_*$, entonces $T^{b-j}h_i\mid G$ para todo $0\le j<K$. Es decir, $[b-K+1,b]\cap\mathbb Z\subseteq A_i$. Para cada $i$ escojo una clase módulo $K$ de cardinal mínimo dentro de $A_i$. Sea $F_0$ el producto de los factores de $G$ cuyos índices están en las clases escogidas, sin repetirlos. Su grado $d$ cumple
$$
 d\le l/K.                                                             \tag{7}
$$
Para cada fila alta que queda, su punto base anula algún $T^b h_i\mid H_*$. En los $K$ enteros consecutivos anteriores hay un $c$ de la clase escogida. Con $j=b-c$ se tiene $0\le j<K$ y $T^c h_i(M_e,z_e+jM_e)=0$. Por ello $F_0$ se anula en **una copia seleccionada por cada fila**. En adelante solo uso esa copia. Si queda alguna fila entonces $d\ge1$.

## 5. Una segunda relación de altura pequeña

No se requiere controlar los coeficientes de $F_0$. En la matriz de evaluación de los monomios de grado a lo sumo $2d$ sobre las copias seleccionadas, el número de columnas es $J'=H(2d)\le6d^2\le6P$, pues $d\le B/(5K)\le\sqrt s$. Los múltiplos de $F_0$ por monomios de grado a lo sumo $d$ están en el núcleo y son independientes. El rango $m$ cumple
$$
 m\le J'-H(d),\qquad \frac{m}{J'-m}\le\frac{3d}{d+2}<3 .
$$
Conservo $m$ filas independientes y considero los polinomios con cada coeficiente entero en $[0,N]$, $N=\lfloor P^{48d}\rfloor$. Por (4) dan a lo sumo
$$
 (2J' N P^{10d}+1)^m\le ((N+1)P^{16d})^m < (N+1)^{J'}
$$
listas de valores en esas filas. Se ha usado $3J'\le18P\le P^6$ y $P^{48d}<N+1$. Restando dos polinomios se obtiene un polinomio entero no nulo $F$ de grado $1\le D\le2d$ con coeficientes de valor absoluto $\le P^{48d}$ que se anula en **todas** las copias seleccionadas. La extensión desde las $m$ filas se hace por linealidad racional.

## 6. Direcciones excepcionales y raíces

Sea $F_D$ la parte homogénea de grado $D$. Para cada entero $-K<\tau<K$ pongo $Z_\tau=F_D(1,-\tau)$. El polinomio en $\tau$ es no nulo, de grado a lo sumo $D$. En particular
$$
 |Z_\tau|\le(2d+1)P^{50d}\le P^{52d} .
$$
En la última desigualdad se usa $2d+1\le4^d$. Divido las marcas de las copias seleccionadas en tres casos.

1. Si $Z_\tau=0$ como entero, hay a lo sumo $2d$ valores de $\tau$. Para cada uno se pagan a lo sumo $2K$ marcas por fila por (3), pues $j$ ya está fijado para cada fila.
2. Si $Z_\tau\ne0$ pero $r\mid Z_\tau$, para cada valor de $\tau$ hay a lo sumo $52d$ primos posibles $r>P$. Cada uno aparece a lo sumo una vez en la fila. El coste acumulado de los dos primeros casos por fila es a lo sumo
$$
             4dK+104dK\le108l\le21{,}6B<23B.                           \tag{8}
$$
3. Si $r\nmid Z_\tau$, el polinomio $F(X,a_r-\tau X)$ módulo $r$ tiene grado $D$, por su coeficiente principal $Z_\tau$. Por (5) los $M_e$ de las filas con esa etiqueta son raíces, luego tienen a lo sumo $2d$ residuos distintos. Fijado el residuo, hay a lo sumo $s/2$ parejas no ordenadas que no contienen $r$ y lo producen. En efecto, fijado $p\ne r$, el primo $q$ queda determinado módulo $r$ y por ello también dentro del intervalo de longitud $P<r$. Cada pareja cuenta dos veces en esta prueba. Al conservar una única copia se gasta una sola marca por pareja y etiqueta. Así, sumando en todas las filas seleccionadas, el coste del tercer caso es a lo sumo
$$
 s(2K-1)\,2d\,s/2\le2s^2 l\le(2/5)s^2B.                                \tag{9}
$$

Las filas bajas tienen a lo sumo $23B$ marcas cada una y en las altas supervivientes basta esa misma cantidad para (8). Las filas que se apartaron por el máximo común divisor y por los factores verticales cuestan en total a lo sumo $(l^2+l)s\le(2/25)s^2B$ porque $B\le s$. Incluyendo (9),
$$
 U_*/2 \ \le\ 23 B\binom{s}{2}+(2/25+2/5)s^2B
             \ \le\ 11{,}98\,s^2B .
$$
Esto prueba (1). Si $x_i^2\le4s$ y $s\le K^2$, se tiene $x_i\le2K$, lo que da (2).

## 7. Aplicación y límite del método

Escribo $F_n$ para el exponente fraccionario, $E_n$ para el entero, $P=n^{F_n}$, $R=n/P^3$, $\delta=3/e-1$. Considero **todos** los primos de $(P,2P]$. Para todo $n$ suficientemente grande se tiene
$$
 n^{0{,}36}\le P\le n^{3/8},\qquad s\ge P/(4\log n),\qquad
 n^{-\delta}/4\,000\,000<R\le n^{-0{,}08},
$$
por [los extremos](../../../MobileBounds.lean), [el recuento](../../../MobileCount.lean) y [la escala numérica](../../../CutEstimateScale.lean). En particular $n<P^3$ y $s\le P\le K^2$ ya que $K\ge n^{1/4}$. Ahora $K\le2n/P^2$ da $K/s\le8R\log n$. Se obtiene para toda asignación
$$
 U\le24s^3\sqrt{K/s}\le L:=72s^3\sqrt{R\log n}.
$$
Se tiene $L/n\ge9/(8\sqrt{R}(\log n)^{5/2})\to\infty$.
Tomando
$$
 V=10^{-19}\,\frac{n^{-\delta/2}}{\sqrt{\log n}},
$$
se cumplen $n^{-3/20}\le V$ y $12 V\log n\le1$ eventualmente. Además,
$$
 \frac{2\cdot10^{13} V P^3 L}{n s^3}
 <2\cdot10^{13}\cdot72\cdot2000\cdot10^{-19}=0{,}288 .
$$
La [implicación de B-252](../../../EdgeTrim.lean) da en consecuencia $F_n-E_n>V$ y más de $40nV$ huecos para toda elección en todo corte $c\ge F_n-3V/2$, eventualmente. Solo la implicación condicionada y los antecedentes citados en este apartado se han codificado en Lean.

**Alcance.** [B-228](../brecha_entera/alcance.md) y [B-241](../curvatura/alcance.md) ya dan constantes mejores en la separación escrita. La aportación es (1), sus hipótesis finitas, el recorte más amplio y el método de prueba. En el régimen relevante $B/K=\sqrt{s/K}$ tiende a infinito. Una prueba por el mismo recuento que busque una pérdida fija precisaría eliminar esa divergencia en las franjas fijas de exponentes, además de sumar las escalas sin perder masa. Por sí sola (1) no rebaja $1/e$.

**Siguiente ensayo.** En vez de imponer otra potencia en (1), estudiar si los sitios de grado que crece pueden llevar todas las parejas a la vez en franjas separadas de masa fija bajo la obligación de cubrir $n-o(n)$ sitios. Las copias del §2 se pagan una por pareja al final. No se puede tratar la misma asignación como independiente a distintas escalas.

## 8. Controles de autor

El [control exacto](verificar.py) reconstruye el recuento por sitios y por parejas en 267 asignaciones, incluidas 22 con recorte efectivo, 4249 marcas originales y 50270 copias con índice negativo. Incluye copias fuera del intervalo, representantes iguales al módulo, índices de factores no consecutivos y el rango de 75 matrices de rectas sobre cuerpos primos. En 20432 bloques se recupera el factor con el signo indicado. Una primera prueba de mala reducción con los factores de pendientes $3,-10$ módulo $13$ tenía las dos direcciones congruentes y no llegaba a una dirección excepcional no nula dentro del rango de prueba. Se cambió la segunda a $-11$ para incluir ese caso. Los recuentos se repitieron con Python normal y con optimización. Al sustituir $t-j$ por $t+j$ se detecta el error con $M=221,z=1,r=19,t=0,j=1$ y salida 10. Los controles finitos no demuestran la existencia de $G$ para todos los tamaños ni la estimación asintótica.
