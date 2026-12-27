# Relaciones aditivas en los puntos de gran multiplicidad

Prueba escrita, ronda 5. En una cobertura que agote la capacidad, los puntos de acuerdo de todas las franjas pequeñas tienen que producir la cantidad esperada de progresiones de tres términos y, más generalmente, de soluciones de cualquier relación lineal fija entre tres posiciones. El resultado es ponderado por el número de pares de impactos en cada posición. Permite eliminar conjuntos excepcionales muy diferentes para cada variable. No presupone uniformidad de Fourier de los residuos elegidos.

## 1. Enunciado

Fijemos $1/e<x<10/27$. Para cada $n$ tomamos una familia cualquiera $S$ de primos entre $n^{1/3}$ (extremo abierto) y $P=n^x$, con $s=\sum_{p\in S}1/p$ separada de cero. Las clases elegidas son arbitrarias. Sean $d(m)$ el grado en $[1,n]$ e
$$Y(m)=d(m)(d(m)-1)/s^2.$$
Extendemos por cero fuera de $[1,n]$. Con $\eta>0$ suficientemente pequeño en función de $x$, ponemos
$$Y_0=Y1_{d\le n^{3x-1+\eta}}.$$
Para cada una de tres variables se permiten datos distintos con el mismo $x,\eta$. Sea $0\le Z_i\le Y_{0,i}$ con $\sum_m(Y_{0,i}-Z_i)=o(n)$. Para cualesquiera enteros no nulos $a,b,c$ y cualquier entero $h$,
$$
\boxed{\sum_{a u+b v+c w=h} Z_1(u)Z_2(v)Z_3(w)
=\#\{u,v,w\in[1,n]: a u+b v+c w=h\}+o(n^2).}\tag{1}
$$
La estimación es uniforme incluso si $a,b,c,h$ varían con $n$. El número de soluciones con dos variables iguales es despreciable en la suma ponderada. Para $(a,b,c,h)=(1,-2,1,0)$ el término principal es $n^2/2+O(1)$.

Supongamos ahora cortes $c_n\to1/e$ y una cobertura salvo $o(n)$ posiciones. Tomamos cada $S$ entre los primos admisibles hasta $P$. Fijamos cualquier número finito de familias $T$ de primos admisibles hasta $\sqrt n$, de masas $t$ separadas de cero. Podemos exigir en cada posición de (1) simultáneamente
$$d(m)\ge J_n\to\infty,\qquad d_T(m)=(t/s+o(1))d(m)$$
para todas esas familias, con $J_n$ creciendo suficientemente despacio. En efecto por capacidad la redundancia global es $W=o(n)$, y sobre $d<J_n$ la suma de $Y$ es $O(J_nW)=o(n)$. Para la concordancia aplicamos [listas §6](../ronda3/listas.md) a cada familia. La media del cuadrado de $(d-1)_+/s-(d_T-1)_+/t$ es $o(1)$, luego en $d\ge J_n$ la suma de $Y$ en las excepciones relativas es $o(n)$ al elegir suficientemente despacio la convergencia del error relativo a cero. Las condiciones se imponen como recortes adicionales al definir $Z_i$.

## 2. Cotas para la medida de pares

Escribimos $e(z)=\exp(2\pi i z)$, $\widehat F(\alpha)=n^{-1}\sum_{m=1}^n F(m)e(\alpha m)$ para $\alpha\in\mathbb R/\mathbb Z$, y $\|F\|_j^j=n^{-1}\sum |F|^j$. Denotamos por $I$ el indicador de $[1,n]$. Se tiene
$$
\|\widehat Y-\widehat I\|_\infty\ll n^{2x-1+o(1)},\qquad
\|Y\|_1=1+o(1),\qquad \mathbb E d^3\ll n^{3x-1}. \tag{2}
$$

Para la primera cota fijamos un primo $p$ y recorremos su fila de longitud $R=n/p+O(1)$ en índices consecutivos $k$. En esta fila cada $q\ne p$ induce una clase módulo $q$. Al restarle su media $1/q$ sus frecuencias son $j/q$ con $0<j<q$, de peso en módulo $1/q$. En una franja $Q<q\le2Q$ sus frecuencias son distintas y están separadas por $1/(4Q^2)$. Tras modular por $e(\alpha pk)$, la suma sobre $k$ se acota por suma geométrica, con coste conjunto
$$\ll (R/Q+Q)\log(2n)$$
por contar frecuencias en coronas de anchura $1/R$. Sumamos en $Q$ y $p$ y dividimos por $n$. La parte de $R/Q$ aporta $O(n^{-1/3}\log^2 n)$ y la de $Q$ aporta $O(n^{2x-1}\log^2 n)$. La media retirada deja $\sum_p(s-1/p)1_{R_p}$ donde $R_p$ indica la clase elegida en la fila original. El mismo argumento en el intervalo entero con $R=n$ sustituye esta suma por su media teórica $s^2-\sum_p1/p^2$ con error normalizado $O((n^{-1/3}+n^{x-1})\log^2 n)$. La diagonal de recíprocos cuadrados cuesta $O(n^{-1/3})$. Esto da la cota uniforme en (2). La segunda cota se sigue en frecuencia cero. La tercera resulta de contar ternas de primos distintos, cada una con a lo sumo un impacto por exceder $n$ su producto, y usar los dos primeros momentos para las repeticiones.

## 3. Dos recortes de grados

El primer recorte mantiene el ahorro de Fourier. Sea $Y_1=Y1_{d\le n^{x/2+\eta}}$. En todo nivel $D<d\le 2D$ por encima de ese umbral, si hay $M$ puntos y $u_p$ de ellos pertenecen a la clase de $p$, entonces
$$M^2D^2/P\le\sum_p u_p^2\le2MD+2M^2.$$
En efecto dos puntos distintos comparten a lo sumo dos primos, por divisibilidad de su diferencia. Por tanto $M\ll P/D$. La masa no normalizada perdida por nivel es $O(PD)$ y la pérdida total es $O(P^2)$ al sumar geométricamente. En consecuencia
$$\|\widehat{Y_1}-\widehat I\|_\infty\ll n^{2x-1+o(1)}.$$
Por (2) y la cota de grado de cada recorte,
$$
\|Y_1\|_2\ll n^{7x/4-1/2+\eta/2},\qquad
\|Y_0\|_2\ll n^{3x-1+\eta},\qquad
\|Y-Y_0\|_1\ll n^{-\eta}. \tag{3}
$$
En particular $Y_0\le Y_1$ pues $x<2/5$.

## 4. Sustitución de los tres factores

Sea $\mathcal T(F,G,H)$ la suma bajo la ecuación de (1), dividida por $n^2$. Se expresa por ortogonalidad como $n\int \widehat F(a\alpha)\widehat G(b\alpha)\widehat H(c\alpha)e(-h\alpha)\,d\alpha$. Los coeficientes no nulos preservan la medida de Haar. De ahí que si dos factores tienen normas cuadráticas acotadas respectivamente por las cotas de $Y_0,Y_1$ de (3), cambiar el tercero de $Y_1$ a $I$ cuesta, por Cauchy y Parseval,
$$
O\left(n^{2x-1+3x-1+7x/4-1/2+3\eta/2+o(1)}\right)
=O\left(n^{(27x-10)/4+3\eta/2+o(1)}\right)=o(1)
$$
para $6\eta<10-27x$.

Primero comparamos $\mathcal T(Z_1,Z_2,Z_3)$ con $\mathcal T(Z_1,Y_{1,2},Y_{1,3})$. Para el error al cambiar el segundo factor, la positividad da como cota
$$\mathcal T(Z_1,Y_{1,2}-Z_2,Y_{1,3}).$$
Se cambia el tercer factor a $I$ con coste $o(1)$ por el argumento anterior. El resultado es a lo sumo $\|Z_1\|_1\|Y_{1,2}-Z_2\|_1=o(1)$, ya que cada par de valores determina a lo sumo un tercero. Al cambiar el tercer factor el mismo argumento usa la cota por $Y_{1,2}$ en la segunda coordenada. Hechos estos cambios, se sustituyen ambos factores $Y_1$ por $I$ con coste $o(1)$.

Finalmente $\mathcal T(Z_1,I,I)=\mathcal T(Y_{1,1},I,I)+o(1)$ por la pérdida de masa de (3), y el mismo argumento de Fourier da $\mathcal T(I,I,I)+o(1)$. Así se prueba (1). Si dos variables coinciden solo hay $O(n)$ ternas, y el peso por terna es $O(n^{6(3x-1+\eta)})=o(n)$ disminuyendo $\eta$ si es preciso.

**Límite.** Las relaciones fijas no fuerzan por sí solas que exista un primo común a dos de las tres posiciones. Los recuentos se refieren a los pesos indicados y no establecen que los puntos de gran grado ocupen densidad positiva.

## 5. Distribución de los centros en clases arbitrarias

Volvemos al régimen de saturación, $f=(d_P-1)_+/\sigma$ en la notación de [afinidad](afinidad.md), donde aquí $P$ designa el conjunto de primos pequeños hasta $\sqrt n$ y $\sigma$ su masa. Para no confundirlo con las secciones anteriores, en esta sección escribimos $n^x$ explícitamente para la cota superior de la semilla. Dada cualquier familia $T$ de primos admisibles pequeños, sin cota inferior sobre su masa $t$, la medida con peso $(d_T-1)_+^2$ satisface
$$\left\|(d_T-1)_+^2-t^2f^2\right\|_1=o(1),\qquad \|Y-f^2\|_1=o(1). \tag{4}$$
En efecto (3) de afinidad y Cauchy dan la primera cota. Para la segunda se aplica la primera a una semilla $S$ de masa positiva separada de cero hasta $n^x$ y se usa $(d-1)_+^2=d(d-1)-(d-1)_+$, siendo el último término de media $o(1)$. Así (4) también permite contar pares de dos familias cualesquiera disjuntas $T,T'$ con peso $d_Td_{T'}$, pues su diferencia con el producto de redundancias es de media $o(1)$ por el presupuesto global.

Para un entero $r\ge1$ sea
$$\Delta_r=\sum_{a\bmod r}\left|\frac1n\sum_{m\equiv a\ (r)} f(m)^2-\frac1r\right|.$$
Para cada $\gamma>0$ tenemos
$$\boxed{\sup_{r\le n^{2-4/e-\gamma}}\Delta_r=o(1),\qquad
\sup_{1\le R\le n^{3-6/e-\gamma}}\frac1R\sum_{R<r\le2R}\Delta_r=o(1).} \tag{5}$$
Se puede promediar también solo sobre los primos en cada intervalo de la segunda cota que tenga alguno, con el divisor de la media ajustado a su número. En ambas fórmulas se admite cualquier recorte del peso de pérdida total $o(n)$. El conjunto de posiciones de prueba puede depender de $r$ y del perfil entero de clases.

Para la primera cota sustituimos $f^2$ por $Y$ mediante (4) y escogemos $x>1/e$ suficientemente próximo a $1/e$. La dualidad con funciones módulo $r$ de módulo a lo sumo uno y la expansión en fases con coste $\le\sqrt r$ por Parseval, junto con (2), dan el error $O(\sqrt r\, n^{2x-1+o(1)}+r/n)+o(1)$. Más generalmente la misma discrepancia respecto a la media ordinaria es $o(1)$ para cualquier función acotada por uno con coste de Fourier $\le n^{1-2/e-\gamma}$ en frecuencias reales arbitrarias.

Para la segunda cota sustituimos $f^2$ por $Y_0$ mediante (3) y (4), con $x-1/e,\eta$ suficientemente pequeños respecto de $\gamma$. Sea $F=Y_0-I$. Por ortogonalidad y Cauchy, el cuadrado de la discrepancia en módulo $r$ respecto a la distribución de $I$ es a lo sumo
$$\sum_{j=0}^{r-1}|\widehat F(j/r)|^2.$$
En la media sobre $R<r\le2R$ toda fracción reducida de denominador $d$ aparece con coeficiente $\le2/d$. Para cada bloque $D\le d<2D$ la suma ponderada es
$$\ll (D^{-1}+D\log(2D)/n)\|F\|_2^2$$
por la gran criba en frecuencias separadas por $1/(4D^2)$, con la demostración elemental de [listas §3](../ronda3/listas.md). En los bloques con $d\ge n^{1/3}$, hasta $2R$, esto ahorra una potencia de $n$ por $\|F\|_2^2\ll n^{6x-2+2\eta}$ y el límite de $R$. Para los denominadores menores no se puede invocar directamente (2) sobre $F$ por el recorte. En cambio para cada $r$ controlamos todas las frecuencias cuyo denominador reducido $d<n^{1/3}$ divida a $r$, usando para cada $d$ la norma de las discrepancias en clases. Por (2) y (3), esa norma es
$$\sum_{a\bmod d}\left|\frac1n\sum_{m\equiv a\ (d)} F(m)\right|
\ll n^{1/6+2x-1+o(1)}+n^{-\eta}.$$
Para pasar a la norma cuadrática de las frecuencias reducidas no basta en general esta estimación de variación total. Procedemos directamente en variación total, separando la proyección sobre esos caracteres. En el ciclo módulo $r$, la proyección sobre todas las frecuencias de denominador divisor de $d$ es el promedio en las fibras módulo $d$ y tiene norma uno en $L^1$. La proyección sobre las de denominador exactamente $d$ es su combinación de Möbius sobre los divisores de $d$. Por tanto la suma de las proyecciones pequeñas tiene norma de discrepancia $\ll \tau(r)^2(n^{1/6+2x-1+o(1)}+n^{-\eta})=o(1)$ con ahorro de potencia. A la proyección restante sí se le aplica la cota cuadrática anterior. Concretamente se proyecta el vector de masas $n^{-1}\sum_{m\equiv a\ (r)}F(m)$ en norma $\ell^1$ no normalizada. Su proyección sobre denominadores divisores de $d$ tiene norma exactamente igual a la suma de discrepancias en módulo $d$.

Finalmente $I$ difiere de la distribución uniforme en $O(r/n)$ en variación total. Todas las cotas salvo la sustitución inicial de $f^2$ tienen ahorro de potencia y esta sustitución vale uniformemente para cada $r$. Para la media en primos se puede por tanto pagar el factor $O(\log(2R))$ por el teorema de los números primos si $R$ crece. Para $R$ acotado basta la primera cota de (5).
