# B-241 · Ternas en la primera franja y separación efectiva de los exponentes

Orquestador, encargo B-241, 26 de diciembre de 2026 UTC. Base de reserva 12829dfe76d025e929e1244ab49d1129d50bcaac, copia 09652407b0575ac70b056698ff380872c3a88e9f en la rama local r20/curvatura. Versiones 73/10/122. Autoría de esta prueba escrita. La aplicación usa los §§3–7 de [B-240](../efectivo/informe.md). Para el determinante se parte de [B-218, §2](../incidencias_altas/informe.md) y de su [revisión](../../reviews/lectura_incidencias/informe.md). Se reconstruye la parte necesaria.

## 1. Objetivo y resultado

Para $n\ge2$ entero, el conjunto a cubrir es $I=[1,n]\cap\mathbb Z$. En el corte $c>0$ están disponibles todos los primos $n^c<p\le n$. Una elección entera $a$ toma un residuo por primo. En la relajación se distribuye una unidad no negativa entre los residuos de cada primo y se exige carga al menos uno en cada entero. $E=\varepsilon_n$ y $F=\varepsilon_n^*$ son los respectivos supremos de los cortes factibles, con valor cero si no hay ninguno. $g(c,a)$ cuenta las posiciones de $I$ sin cubrir con la elección entera.

Escribo
$$
 L=\log n,\qquad \alpha=1/e,\qquad
 \sigma=\frac{n^{-(3\alpha-1)/2}}{\sqrt L}.
$$
Para **todo** $n$ con $L\ge1000$ pruebo
$$
 \boxed{F-E>0{,}000028\,\sigma,\qquad
 \forall c\ge F-0{,}000020\,\sigma\quad\forall a,\quad
 g(c,a)>0{,}000020\, n\sigma .}                                    \tag{1}
$$
Se puede cubrir fraccionariamente en el corte inferior de esa segunda afirmación. También se pueden recuperar las dos conclusiones de [B-236](../brecha_lean/informe.md) con $\rho=0{,}10364$, e incluso con $\rho=0{,}067$, ya desde $L=1000$. La prueba es escrita. El resultado en Lean garantiza que existe un umbral en B-236. No da el valor 1000 para el logaritmo del tamaño.

La [prueba de B-228](../brecha_entera/alcance.md) sigue dando una constante mucho mejor, $0{,}09520$ para $F-E$ a la misma escala $\sigma$, desde algún tamaño suficientemente grande. Lo que se busca aquí es un umbral explícito y una prueba de la potencia que evite la estimación de puntos enteros mediante arcos de curvas de grado grande. La cantidad $\sigma$ tiende a cero. La cota general $\limsup E\le1/e$ no disminuye como consecuencia de (1).

**Ensayo y falsación.** En la última parte de B-240 se precisa cuánto hay que ganar en la cuenta de ternas. El ensayo inicial consistió en volver a agrupar los puntos de rango insuficiente directamente en sus componentes algebraicas, aun cuando el grado de estas componentes crezca como una potencia de $n$. El problema es que una recta usada en una reducción modular puede ser componente de la curva reducida. Excluyo esas rectas contando divisores de un solo entero **por punto**, el numerador de su curvatura. Para que el coste sea lineal en el grado hace falta un múltiplo de altura controlada. Las inflexiones y las rectas reales requieren recuentos separados. Una reducción con derivadas nulas o una clase centrada en un mismo entero sirven para comprobar la necesidad de estas reservas. El criterio de parada era una cota efectiva de las ternas que se aplique a (21) de B-240, o aislar el primer coste que lo impidiera.

## 2. El recuento finito que se necesita

Sea $P=n^F$, $R=n/P^3$ y
$$
 S=(P,1{,}21P]\cap\mathbb P,\qquad
 s=|S|,\qquad K=\lceil n/P^2\rceil,\qquad B=\sqrt{sK}.
$$
Por [B-240, (13)–(14)](../efectivo/informe.md), para $L\ge1000$ se cumple
$$
 n^{0{,}36}<P\le (7/4)n^\alpha<n^{0{,}3685},\quad
 s>0{,}02P/L,\quad (4/7)^3 n^{1-3\alpha}\le R<n^{-0{,}08}.
                                                                    \tag{2}
$$
Son las únicas cotas sobre los primos que se necesitan para el recuento. En particular
$$
 n^{0{,}263}<K\le1{,}001n/P^2,\quad
 K/s<50{,}05 L e^{-0{,}08 L}<10^{-28},\qquad
 B/s<10^{-14},\quad B>10^{50},\quad s<P .
                                                                    \tag{3}
$$
La función $L e^{-0{,}08 L}$ es decreciente aquí. El intervalo de primos tiene longitud $0{,}21P$. La cantidad $P$ supera $e^{360}$ y $K<P$. Sea $x(i)$ el número de aciertos de $S$ en $i$. Afirmo que, para **cada** elección de las clases, sin pedir cobertura,
$$
 \boxed{\quad \sum_{\substack{i\in I\\x(i)\le 2\sqrt s}}
 x(i)(x(i)-1)(x(i)-2)\ \le\ 8s^2 B.\quad}                          \tag{4}
$$
No se necesita imponer grado mínimo, ni que otra franja toque el sitio. El límite superior de grado se mantiene.

Para una pareja no ordenada $e=\{p,q\}\subset S$ sean $M_e=pq$ y $1\le z_e\le M_e$ el representante de la clase común. Se usan los $N=\binom s2$ puntos enteros $(M_e,z_e)$, todos distintos por factorización única, con coordenadas a lo sumo
$$
 (1{,}21P)^2<P^{2{,}002}.
$$
En la fila de $e$, formada por $i=z_e+tM_e\le n$ con $0\le t<K$, una marca es un primo $r\in S\setminus e$ que acierta también en $i$, siempre que $x(i)\le2\sqrt s$. Cada $r$ da como máximo una marca en la fila porque $pqr>n$. Si $a_r$ es su residuo, la marca implica
$$
 Y+tX-a_r=0\bmod r \quad\text{en } (M_e,z_e).                       \tag{5}
$$
Hay $sK=B^2$ etiquetas $(r,t)$ posibles. La suma de (4) es dos veces el número de marcas por los dos órdenes de la pareja. Basta probar que el número medio de marcas por fila es a lo sumo $8B$.

## 3. Tres lemas elementales sobre curvas

### 3.1. Intersecciones y rango

Usamos la cota de Bézout en la siguiente forma. Dos polinomios de $\mathbb Q[X,Y]$ de grados positivos $d,k$ sin factor común no constante tienen a lo sumo $dk$ ceros comunes **racionales** distintos. Para verlo, si hubiera $dk+1$, mediante $X'=X+bY,\ Y'=Y$ con $b$ entero se separan sus primeras coordenadas y se hacen no nulos los coeficientes de $Y'^{\,d},Y'^{\,k}$ en los términos principales. Solo se excluyen finitos $b$. Por el lema de Gauss, los polinomios son coprimos como polinomios en $Y'$ sobre $\mathbb Q(X')$. La matriz de Sylvester de la aplicación $(A,C)\mapsto Af+Cg$, con grados en $Y'$ menores que $k,d$ respectivamente, es invertible en este cuerpo por coprimalidad. Su determinante se anula en cada una de las primeras coordenadas de los puntos indicados por la existencia de una raíz común. El grado en $X'$ es a lo sumo $dk$. En efecto, al multiplicar $f$ por $Y'^j$ el coeficiente de $Y'^i$ tiene grado a lo sumo $d+j-i$ si no es nulo, y análogamente para $g$. En cada producto del determinante la suma de estas cotas es
$$
 2dk+\binom k2+\binom d2-\binom{k+d}2=dk .
$$
El caso de un polinomio constante no nulo no exige la matriz.

Escribo $H(l)=\binom{l+2}2$ para $l\ge0$, y cero en grado negativo. Para una curva irreducible sobre los racionales de ecuación entera primitiva $G$ de grado $d$, los monomios de grado a lo sumo $l$ tienen rango a lo sumo
$$
 h_d(l)=H(l)-H(l-d)
$$
sobre cualquier conjunto de sus puntos, por los múltiplos de $G$. Si el rango es menor, hay un polinomio de grado a lo sumo $l$ que se anula en los puntos y no es múltiplo de $G$. Por el recuento anterior quedan a lo sumo $dl$ puntos.

### 3.2. Altura de un factor con suficientes puntos

Supongo $2\le d\le P$ y que $G$ contiene más de $32d^2$ de los puntos indicados en §2. Probaré
$$
 \|G\|_\infty\le P^{4{,}30 d},                                      \tag{6}
$$
donde se usa la norma máxima de los coeficientes. No se aplica una cota de altura por menores de tamaño comparable con $d^2$ a los coeficientes de $G$.

Pongo $l=32d$, $J=H(l)$, $m$ el rango de evaluación en esos puntos. Entonces $m\le J-H(31d)$ y
$$
 \frac m{J-m}\le\frac{63}{961}.
$$
La desigualdad se comprueba comparando los dos factores de $H(32d)/H(31d)$ con $32/31$. Elijo $m$ filas independientes. Para todos los polinomios con los $J$ coeficientes entre 0 y $T=\lfloor P^{4{,}21d}\rfloor$, sus evaluaciones en esas filas son enteros de valor absoluto a lo sumo $JT P^{2{,}002l}$. Como $3J\le P^{0{,}02d}$ para $P>e^{360}$ y $d\ge2$ (basta $J\le 600d^2$ y $d\le2^d$),
$$
 (3J P^{2{,}002l})^m < (T+1)^{J-m}
$$
por $(64{,}064+0{,}02)63/961<4{,}21$. Hay menos de $(T+1)^J$ vectores de evaluación. Restando dos polinomios distintos se obtiene uno no nulo, $A$, de altura a lo sumo $T$ que se anula en las filas independientes y por tanto en todos los puntos escogidos. Por §3.1, $G\mid A$ al haber más de $dl$ puntos. Por primitividad y el lema de Gauss se tiene $A=GC$ con $C$ entero.

Para que quede clara la cota al pasar a factores, en una variable usemos
$$
 \mathcal M(f)=|c|\prod_a \max(1,|a|)\quad\text{si } f(Z)=c\prod_a(Z-a).
$$
Tomamos $\mathcal M(0)=0$. Es multiplicativa, domina el módulo de cada coeficiente tras multiplicarla por $2^{\deg f}$, y es a lo sumo el máximo de $|f|$ en la circunferencia unidad. Para esta última afirmación se sustituyen los factores con $|a|>1$ por $|a|(Z-1/\bar a)$, que tienen el mismo módulo en la circunferencia. El módulo del nuevo coeficiente principal es $\mathcal M(f)$. Cada coeficiente se obtiene por la media discreta con la fase correspondiente sobre más raíces de la unidad que el grado.

Sean $G_i(X)$ y $C_j(X)$ los coeficientes de $Y^i,Y^j$. Para $|z|=1$, aplicando las cotas univariantes en $Y$ se deduce
$$
 |G_i(z) C_j(z)|\le 2^l\max_{|w|=1}|A(z,w)|\le 2^l JT.
$$
Si una especialización se anula, el producto de esos coeficientes es cero. Elijo $C_j$ no nulo, con $\mathcal M(C_j)\ge1$ por integridad. Ahora en $X$, $\mathcal M(G_i)\le\mathcal M(G_i C_j)\le2^l JT$. Luego $\|G\|_\infty\le 2^{d+l}JT\le P^{4{,}30d}$, usando $33\log2/360+0{,}02+4{,}21$ como primera cota del exponente por grado.

### 3.3. Un solo entero para todas las rectas modulares en cada punto

Para una curva de §3.2 defino
$$
 \mathcal K_G=G_Y^2G_{XX}-2G_XG_YG_{XY}+G_X^2G_{YY}.
$$
Su grado es a lo sumo $3d-4$. **No** es múltiplo de $G$ en característica cero. En efecto $G$ no depende solo de $X$, pues tiene puntos racionales y es irreducible de grado al menos dos. Luego $G_Y\ne0$, y por §3.1 hay un punto de la lista en que $G_Y$ no se anula. En un entorno real de tal punto, la curva es la gráfica de una función $Y=f(X)$ con
$$
 f'=-G_X/G_Y,\qquad f''=-\mathcal K_G/G_Y^3 .
$$
Si $G\mid\mathcal K_G$, la gráfica contendría un segmento de su tangente en ese punto. El punto y la pendiente son racionales. Al sustituir su recta en $G$ se obtendría un polinomio idénticamente nulo, por tanto un factor lineal racional, imposible. No hace falta suponer irreducibilidad absoluta.

Se apartan los puntos de la lista con $\mathcal K_G=0$. Son a lo sumo $3d^2$ por §3.1, incluidas las singularidades. Para cualquiera de los demás puntos $v=(M_e,z_e)$ se tiene
$$
 0<|\mathcal K_G(v)|<P^{19d}.                                       \tag{7}
$$
En efecto, cada derivada de primer o segundo orden tiene valor absoluto a lo sumo $H(d)d^2P^{(4{,}30+2{,}002)d}\le P^{6{,}31d}$. Basta $H(d)\le(d+1)^2\le4^d$, $d^2\le4^d$ y $\log16/360<0{,}008$. Los tres productos de derivadas, incluido el coeficiente dos del central, quedan por debajo de $4P^{18{,}93d}$ o son iguales a esa cota, que es menor que $P^{19d}$.

Supóngase que una marca de esa fila tiene la recta $T=Y+tX-a_r$ de (5) como **factor** de $G$ reducido módulo $r$. Por primitividad el polinomio reducido es no nulo. Escribiendo $G=TQ\bmod r$, en $v$ las dos primeras derivadas son $tQ,Q$ y
$$
 G_{XX}-2tG_{XY}+t^2G_{YY}=0\bmod r .
$$
Lo último se obtiene derivando dos veces en la dirección $(1,-t)$, a lo largo de la recta. Por tanto $r\mid\mathcal K_G(v)$, incluso si $Q(v)=0\bmod r$ o si se reduce el grado del polinomio. Por (7), al retirar **todas** esas marcas se pierden menos de $19d$ en la fila. Cada primo cuenta una sola vez. No se multiplica el coste por el número de términos de la progresión.

### Rectas en característica cero

Si $G=AX+CY+E$ es lineal y contiene al menos dos puntos, se usa el producto vectorial de sus coordenadas homogéneas dividido por el contenido. Así $|C|\le P^{2{,}002}$ y $|E|\le 2P^{4{,}004}$. Para $C=0$ la reducción no puede ser múltiplo de $T$ dado que $T$ tiene coeficiente de $Y$ igual a uno. Para $C\ne0$, si $T$ es factor se tiene $E\equiv-Ca_r\bmod r$. En el término $i=z_e+tM_e$ la marca satisface $r\mid Ci+E$. Salvo si $i=-E/C$, es un entero no nulo de valor absoluto menor que $P^5$, pues $n<P^{25/9}$. Así se pierden a lo sumo cinco marcas por término. El posible término de igualdad se cobra con el tope de grado $2\sqrt s$. Esto pierde a lo sumo $5K+2\sqrt s<0{,}01B$ marcas por fila, por (3). Si solo hay un punto en la recta se puede apartar la fila completa.

## 4. Grupos de rango completo

Sea $l$ un grado entero positivo. Se usan o bien todos los monomios de grado a lo sumo $l$ en el plano, o bien monomios que dan una base módulo $G$ si los puntos se han asignado a una misma curva de grado $d\le l$. Se homogeneíza con una tercera variable $Z$, evaluando con $Z=1$. Denoto por $J$ la dimensión y por $D$ una cota para su incremento en un grado,
$$
 \begin{array}{c|c|c}
 &J&D\\ \hline
 \text{plano}&H(l)&l+1\\
 \text{curva}&h_d(l)=d(l+(3-d)/2)&d .
 \end{array}
$$
En ambos casos se escogen $J$ filas de rango completo y $J$ columnas monomiales con determinante entero $\Delta\ne0$. Solo en el caso de la curva se han retirado previamente las marcas cuyo $T$ divide a la reducción de $G$ como en §3.3. Si la homogeneización de $G$ tiene tras la reducción un factor $Z$, no afecta a esta regla. Un factor $T$ homogeneizado daría el factor afín al poner $Z=1$.

Sea $v_{r,t}$ el número de marcas restantes en este grupo con etiqueta $(r,t)$ y sea $m=J^{-1}\sum_{r,t}v_{r,t}$. Se tiene
$$
 \log_P |\Delta|\ \ge\ \sum_{r,t}
       \left(\frac{v_{r,t}^2}{2D}-\frac{v_{r,t}}2\right).
                                                                    \tag{8}
$$

**Demostración.** Para un primo fijo, las filas de sus distintos $t$ son disjuntas. Considero primero las $v=v_{r,t}$ de una sola etiqueta. En el espacio de formas homogéneas de grado $l$ sobre $\mathbb F_r$, en su caso módulo los múltiplos de la homogeneización de $G$, las imágenes divisibles por $T^j$ tienen dimensión $H(l-j)$ o $h_d(l-j)$ respectivamente. Para la curva se usa que $T$ no es factor de la reducción, por lo que la multiplicación por $T^j$ es inyectiva en el cociente, aun si el polinomio reducido tiene factores múltiples. La dimensión del cociente se conserva pues la homogeneización primitiva no se reduce a cero.

Estos subespacios están encajados y la pérdida de dimensión por nivel es a lo sumo $D$. Elíjase una base adaptada, levantando cada elemento de nivel $j$ como un múltiplo entero de $T^j$. En la curva, complétese con múltiplos de la homogeneización entera de $G$ para tener una base de todas las formas módulo $r$. El determinante del cambio de base es primo a $r$. Los múltiplos de $G$ se anulan al evaluar en los puntos, y una columna de nivel $j$ es divisible por $r^j$ en las $v$ filas. Al deshacer el cambio, con denominadores primos a $r$, cada menor de orden $v$ en esas filas tiene valoración al menos
$$
 \sum_{j=0}^{v-1}\left\lfloor j/D\right\rfloor
 \ \ge\ v^2/(2D)-v/2 .
$$
Si $v=kD+a$ con $0\le a<D$, el margen es $a(D-a)/(2D)$. El argumento sirve para cualquier elección de las columnas originales. En particular, no se presupone que una base de monomios del cociente en característica cero siga siendo base tras reducir.

Expandiendo $\Delta$ por Laplace según las filas de cada etiqueta del mismo primo y las filas sin marcar por él, se suman los exponentes de esos menores en cada producto. Se puede usar una base diferente para justificar cada cota. Las sumas de suelos son no negativas y $\log_P r>1$, de donde (8) al sumar en $r$ y minorar luego las sumas de suelos.

Por Cauchy, $\sum v_{r,t}^2\ge (mJ)^2/B^2$. En consecuencia
$$
 \left(\frac mB\right)^2\le
 \frac{2D}{J}\frac{\log_P|\Delta|}{J}+\frac DJ\,m.                   \tag{9}
$$

## 5. Presupuesto de las filas y constantes

Tomo
$$
 l_0=\lfloor 0{,}29 B\rfloor,\qquad l_1=\lceil100B\rceil.
$$
Ambos son menores que $P$ por (3), con $l_0\ge10^4$. En todos los grupos $J\le H(l_i)\le P^2$ y $\log_P(J!)\le 2J$. Para un determinante en el plano con $l=l_0$ la suma de los grados de los monomios es $2l_0 J/3$. Así $\log_P|\Delta|\le(2+2{,}002\cdot 2l_0/3)J<1{,}34 l_0 J$. En la curva, con $l=l_1$, $d\le l_0$, vale $\log_P|\Delta|\le(2+2{,}002 l_1)J<2{,}01 l_1 J$.

* En el plano $D/J=2/(l_0+2)$. Poniendo $z=m/B$ se obtiene $z^2\le5{,}36+2z/0{,}29$, de donde $z<7{,}7$.
* Para la curva $D/J=1/(l_1+(3-d)/2)\le1/(99B)$ y $l_1\le101B$. Se obtiene $z^2\le4{,}02\cdot101/99+z/99$, luego $z<2{,}1$. Con las marcas apartadas en §3.3 el coste por fila del grupo, en media, es menor que $(2{,}1+19\cdot0{,}29)B=7{,}61B$ en grado al menos dos, y menor que $2{,}11B$ en una recta.

Estas cotas se aplican mediante el siguiente algoritmo finito.

1. Mientras el rango en grado $l_0$ sea completo en el plano, se extrae un grupo de $H(l_0)$ puntos independientes y se quita. Si quedan puntos hay un polinomio racional no nulo de grado a lo sumo $l_0$ que se anula en todos ellos. Se descompone en factores irreducibles primitivos sobre los racionales y se asigna cada punto a un factor que lo contiene. Se usan factores distintos, con $\sum d\le l_0$.
2. En cada factor se separan, si hay a lo sumo $32d^2$ puntos asignados, todos esos puntos. Para los demás factores no lineales se separan los puntos con $\mathcal K_G=0$. Se eliminan las marcas excepcionales de §3.3 en las filas restantes de cada factor, incluido el tratamiento propio de las rectas.
3. En cada uno se extraen grupos de rango completo $h_d(l_1)$ hasta que el rango sea menor. Entonces quedan a lo sumo $dl_1$ puntos por §3.1. Esta extracción no exige que los puntos restantes sigan superando el umbral de §3.2. La altura del factor ya está acotada con los puntos asignados inicialmente.

El número total de puntos que no entraron en un grupo es a lo sumo
$$
 \sum_d (35d^2+dl_1)\le35l_0^2+l_0l_1<33 B^2 ,
$$
con la suma extendida sobre los factores distintos. A cada fila suelta se le cargan como máximo $s$ marcas. Como $N\ge s^2/3$, su contribución a la media es a lo sumo $99B^2/s<0{,}01B$. En todos los grupos se ha contado un promedio inferior a $7{,}7B$ incluso incluyendo las retiradas. Esto prueba (4).

La prueba usa el argumento de menores de B-218. Al disponer de una altura con exponente lineal en el grado y un entero común para todas las malas rectas por punto, los factores de grado grande reciben directamente el recuento en la curva. En particular, no se invoca la estimación de puntos enteros por arcos del apéndice de B-218. Solo se afirma (4) con el recorte de grado especificado. Otras conclusiones de B-218 como la poda con presupuesto por término y la estimación mixta de puntos y rectas siguen requiriendo sus propias pruebas.

## 6. Del recuento al exponente y los huecos

En la notación de (2), $(s/K)\ge 0{,}02/(1{,}001LR)$. Para [B-240, (21)](../efectivo/informe.md) se puede tomar
$$
 \lambda=\frac{0{,}0175}{\sqrt{RL}},\qquad
 U=\lambda R=0{,}0175\sqrt{R/L}.
$$
En efecto $8\cdot0{,}0175=0{,}14$ y $0{,}14^2<0{,}02/1{,}001$, así que $8 B\le s/\lambda$. Además $1<\lambda$ por (2) y $U\le 10^{-9}/L^3$. Para esto último basta $0{,}0175 L^{5/2} e^{-0{,}04L}\le 10^{-9}$, decreciente desde $L=1000$ y ya cierta allí. Al añadir la marca de la segunda franja y el recorte inferior de grado en (4) solo se pierden sumandos no negativos. Para cada clase trasladada se tiene pues la cuenta sin peso de B-240, §7. Su peso puntual es a lo sumo $3{,}05/n$ por el §4 de ese informe. Se obtiene la cota requerida al promediar en las traslaciones.

Explicito la transferencia. Si el exceso en promedio ponderado de las dos franjas fuera a lo sumo $0{,}0313U$, [B-240, §§5 y 7](../efectivo/informe.md) conserva al menos $0{,}999m_S\beta$ en el cruce recortado, con $m_S$ la masa recíproca de $S$ y $\beta>0{,}17$ la de los primos en $(n^{0{,}37},n^{0{,}44}]$. El tercer momento allí está acotado por $3{,}051s^3/(n\lambda)$ al usar (4), incluidos los términos de grado menor en la identidad cúbica. El segundo momento del grado de apoyo cuesta como máximo $1{,}001\beta^2$, puesto que en el cruce la diagonal está pagada por el exceso. Hölder da para el exceso una cota inferior de
$$
 \frac{0{,}999^3\,\beta}{3{,}051\cdot1{,}001\cdot1{,}21^3}\,U>0{,}0313U .
$$
Es una contradicción. La prueba emplea que las dos franjas son disjuntas y que se trasladan todas las clases por el mismo entero, dejando fijos los precios.

La criba del §6 de B-240, con la observación final del §7, paga la incorporación de los nuevos primos al bajar el corte en $\kappa U$. La anchura que se usa allí es $\lceil(\kappa+10^{-6})L P U\rceil$, con el extremo $P$ incluido. La condición $1\le\lambda$ asegura la cota inferior del logaritmo de esta anchura. El tope de $U$ asegura que la anchura sigue siendo menor que $10^{-5}P$. Así tenemos
$$
 \begin{split}
 F-E&\ge(0{,}0312/8{,}3)U,\\
 g(c,a)&>(0{,}0312-8{,}3\kappa)nU/3{,}05
       \quad(0\le\kappa\le 0{,}0312/8{,}3,\ c\ge F-\kappa U).
 \end{split}                                                       \tag{10}
$$
La segunda desigualdad vale incluso en el extremo donde su lado derecho es cero. Se concluye la primera por la imposibilidad de cubrir a ese corte y por encima. Se contempla así que el supremo entero no se alcance.

Puesto que $U\ge0{,}0175(4/7)^{3/2}\sigma>0{,}00755\sigma$, son suficientes
$$
 \frac{0{,}0312\cdot0{,}00755}{8{,}3}>0{,}000028,\qquad
 \frac{0{,}0312\cdot0{,}00755-8{,}3\cdot0{,}000020}{3{,}05}
 >0{,}000020 .
$$
Para la segunda se elige $\kappa=0{,}000020\sigma/U$, dentro del intervalo permitido. Esto demuestra (1). En particular para cada $c\in[F-0{,}000020\sigma,F)$ se tiene $c>0$ por (2), y por definición del supremo y monotonía se cubre en la relajación.

**Potencias puras.** Para $\rho\ge0{,}067$ se cumple
$$
 \sqrt L \exp\left(-(\rho-(3\alpha-1)/2)L\right)<0{,}000020
 \qquad(L\ge1000).
$$
Basta $(3\alpha-1)/2<0{,}052$, $\sqrt{1000}<32$, $e^{15}>1\,600\,000$ y el decrecimiento de $\sqrt L e^{-0{,}015 L}$ en este rango. Así $n^{-\rho}<0{,}000020\sigma$, y (1) da $F-E>n^{-\rho}$ y más de $n^{1-\rho}$ huecos para todo $c\ge F-n^{-\rho}$. También da esta conclusión para todo $\rho>(3\alpha-1)/2$ con la condición explícita adicional
$$
 \big(\rho-(3\alpha-1)/2\big)L\ge\log(50000)+\tfrac12\log L .
$$
En el caso de igualdad en esta condición basta el signo estricto de (1).

## 7. Verificación y límites

Las cinco fuentes de la ficha tienen las huellas SHA-256 siguientes, comprobadas en la copia y coincidentes con la revisión de reserva.

| Fuente | SHA-256 |
|---|---|
| [B-240](../efectivo/informe.md) | 1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0 |
| [B-218](../incidencias_altas/informe.md) | f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d |
| [Revisión de B-218](../../reviews/lectura_incidencias/informe.md) | c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec |
| [B-228](../brecha_entera/informe.md) | 91e2fbe354de2eeeb636603f6eb55bef9356d1be7b249fd572a8a6d2a892a585 |
| [Alcance de B-228](../brecha_entera/alcance.md) | 9302eaba012ea6bde7c2f29eb5bf404c852864096bf27af34ea5897fbc45eea0 |

La comparación con B-228 usa su enunciado y escala. Su constante no es premisa de la prueba. Se usa de B-240 la localización, el tope de peso, las cuentas por traslado, el argumento de dos franjas y la criba del descenso con las hipótesis del §7. La demostración geométrica es independiente del teorema de los números primos y del método de arcos. B-218 acredita la idea de separar las pendientes en los menores e identifica los antecedentes de Xu. Aquí no se requiere la extensión de las estimaciones a las otras etiquetas de B-218.

El [programa](verificar.py), SHA-256 c74fc50bc15f528ee0d5b51ef43e0b6472a5f743c32a9d4cbe2c4ce83e54464e, usa aritmética exacta en Python. Desde la raíz se han ejecutado los siguientes comandos, además de repetir las dos primeras líneas con optimización de Python y los dos modos de los programas homólogos de B-218 y B-240.

~~~sh
python3 -B research/packets/curvatura/verificar.py
python3 -B research/packets/curvatura/verificar.py --self-test
python3 tools/verification/packet_gate.py check --packet-dir research/packets/curvatura --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

* El primer ejemplo tiene los primos 101, 103, 107, 109 y 113, con cuatro clases que coinciden en $31280=71+3\cdot101\cdot103$. Para la pareja inicial, la curva $(Y+3X-31280)(1+X)+107\cdot109(X-101\cdot103)^2$ admite la misma recta módulo 107 y 109. El numerador de (7) vale 2.524.881.256.416. Si se quita el factor dos en el término mixto aparece resto 56 módulo 107. Esa es la mutación. El control considera además 8.046 ejemplos de fórmulas en cuerpos finitos, con factores lineales, singularidades y descensos de grado.
* Se calculan exactamente 634 determinantes en el plano y en curvas. 310 tienen una ganancia positiva por la suma de suelos, con igualdad positiva en cuatro. Se verifican 143 perfiles enteros, 891 marcas retenidas y 1.782 ternas ordenadas. Los casos con centro común excluyen también un total de 1.320 ternas. Estos perfiles pequeños se usan para la identidad de conteo y el recorte, sin imponer los tamaños asintóticos ni la ventana relativa de primos de (2).
* Con y sin optimización se obtiene el mismo control positivo con código 0 y la violación prevista con código 10. En las versiones finales el análisis estático pasa sin errores ni avisos. Los ensayos iniciales revelaron que los ejemplos triangulares solos no alcanzaban la cota positiva de valoración con igualdad y que dos longitudes pequeñas no cumplían $K<P$. Se incorporaron grupos con cuatro filas en una recta módulo el primo y se cambiaron esas dos longitudes a 97 y 890. Se comprobaron los márgenes de los exponentes y de las comparaciones de coeficientes sin calcular un entero de logaritmo mil.

**Alcance.** Estos controles no son una formalización en Lean. La prueba escrita requiere revisión matemática independiente, al igual que el uso del paso condicional de B-240. El nuevo argumento permite obtener la escala de B-228 con un umbral efectivo. Para ganar una potencia haría falta mejorar (4) en el rango pertinente, no solo ajustar los 8 de esa cota. Una pregunta concreta es si en cada grupo de rango completo la masa de las marcas que comparten a la vez recta modular y primera coordenada reducida admite un ahorro adicional al conservar los dos sitios de [B-239](../listas_dobles/informe.md).
