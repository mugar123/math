# Cuánto restringen los cierres simultáneos de una familia aislada

Esta nota construye una familia aritmética genuina. Los productos de primos, las posiciones y las clases satisfacen simultáneamente las identidades de ciclos, incluso con las clases de los extremos prescritas. La construcción aísla lo que falta aprovechar en [cierre](cierre.md), a saber, la reutilización global de los primos y las incidencias.

## 1. Resultado

Sean $L=\log n$, $h=\lceil L\rceil$, $P=n^a$, $Q=n^b$, $X=PQ$, con
$$
 .36<a<b<1/2,\qquad 0<\theta<\min(a/2,1-a-b).
$$
Fijamos $k\ge3$ y $T\ge1$. Elegimos arbitrariamente dos parejas $e_0,e_h$ de cuatro primos distintos, cada pareja con un primo en $(P,2P]$ y otro en $(Q,2Q]$. Para cada uno de estos cuatro primos fijamos **cualquier clase**. Para $n$ suficientemente grande y $2\le m\le n^\theta$ se pueden asignar clases a otros primos de esas mismas franjas de modo que se realicen las siguientes propiedades.

1. Hay $m$ caminos con extremos $e_0,e_h$, de longitud $h$ cada uno, con todos los contactos en $[1,n]$ distintos y todas las parejas distintas sin etiquetas comunes. Solo se repiten los estados extremos. Cada contacto es acertado por exactamente las cuatro etiquetas adyacentes entre todas las etiquetas de los caminos.
2. Todos los contactos de una misma pareja están en una ventana de $O_{k,T}(mh)$ índices de su clase conjunta. En el interior de cada camino, todos los saltos son $H p q$, con el **mismo** entero positivo fijo $H=H(k,T)$, y en los extremos los índices crecen estrictamente con el número del camino. Las identidades de ciclos y sus reducciones módulo cualquiera de las parejas valen simultáneamente, con coeficientes no nulos menores en módulo que $\lceil C m L^4\rceil$ para cualquier $C>0$ fijo y $n$ grande.
3. En cada contacto y para cada una de sus parejas adyacentes hay una cuadrícula de lado $k$, de la que el contacto es la esquina menor, con ambos pasos múltiplos de $pq$, uno igual a $pq$ y otro $>n/B$ y $>Tpq$, donde $B$ depende solo de $k$. Las cuadrículas de una misma pareja son traslaciones. Todas son disjuntas salvo el contacto común de las dos de un paso.
4. Podemos además dar a cada punto de las cuadrículas al menos ocho aciertos pequeños, permitiendo primos adicionales. Esto no afecta a la inducción de 1 entre las etiquetas de caminos.

Por ejemplo $a=.38,b=.39,\theta=.02$ sirven holgadamente y todos los productos son menores que $n^{.973}$. Los parámetros también se pueden escoger en franjas estrechas más altas siempre que se conserve la holgura indicada. El resultado solo concierne a una familia, no garantiza que las incidencias auxiliares tengan a su vez familias testigo ni masa lineal de incidencias.

## 2. Un recuento local de sumas

Sea $W=pq$ con los dos primos uniformes independientes de las franjas anteriores. Escribamos $N$ para la cantidad de productos, que son distintos por factorización única, y $\nu=\mathbb E W$. Por el teorema de los números primos, $N\asymp X/L^2$, $\nu/X\to9/4$ y $\operatorname{Var}(W/X)\to\sigma^2>0$, la varianza del producto de dos uniformes independientes en $[1,2]$.

Para $h/4\le s\le h$ y $W_i$ independientes de esa ley se cumple
$$
 \sup_{D\in\mathbb Z}\Pr\left(\sum_{i=1}^s W_i=D\right)\ll\frac1{X\sqrt s}.
 \tag{1}
$$
Si $D\equiv s\bmod 2$ y $|D-s\nu|\le C_0 X$ para $C_0$ fijo se tiene, uniformemente,
$$
 \Pr\left(\sum_{i=1}^s W_i=D\right)
 =\frac{2+o(1)}{X\sqrt{2\pi s}\,\sigma}.
 \tag{2}
$$

Aquí van los detalles. Sea $F(t)=\mathbb E e(tW)$ con $e(t)=\exp(2\pi i t)$. Para toda $\epsilon>0$ fija hay $\lambda<1$ fijo tal que
$$
 |F(t)|\le\lambda\qquad\text{si }\operatorname{dist}(t,\tfrac12\mathbb Z)\ge\epsilon/X.
 \tag{3}
$$
Tomamos una aproximación reducida $c/d$ por Dirichlet con $d\le D_0=\lfloor X/L^{20}\rfloor$, $|t-c/d|\le1/(dD_0)$. Si $d>L^{20}$, al aplicar Cauchy en $p$, extender la suma de cuadrados a todos los enteros de esa franja y abrir el cuadrado en $q$ obtenemos
$$
 N^2|F(t)|^2\ll P Q\left(P+\sum_{j=1}^{\lfloor Q\rfloor}\min(P,\|jt\|^{-1})\right)
 \ll P Q\left(P+(Q/d+1)(P+d\log(2d))\right).
$$
En cada bloque de $\lfloor d/2\rfloor$ índices las frecuencias están separadas por $1/(2d)$, pues $|t-c/d|\le d^{-2}$. La cota es $o(N^2)$.

Si $d\le L^{20}$, aplicamos el teorema clásico de Siegel–Walfisz en la forma
$\pi(z;d,r)=\operatorname{Li}(z)/\varphi(d)+O_{A,R}(z/\log^R z)$ para $d\le(\log z)^A$, $(r,d)=1$, con $A=22,R=150$. Basta usarlo en $[P,2P]$ y $[Q,2Q]$. En cada par de residuos, dos sumaciones parciales con la fase $e((t-c/d)pq)$ cuestan $O((1+X|t-c/d|)^2)=O(L^{40})$ por la variación de las dos primeras derivadas y la mixta en las variables reescaladas. Incluso sumando $O(L^{40})$ pares de residuos, el error dividido por $N$ es $o(1)$. Las densidades continuas normalizadas $1/\log(Pu)$ y $1/\log(Qv)$ se sustituyen por densidades uniformes con error $O(1/L)$ en variación total. Como el producto de dos unidades uniformes módulo $d$ es uniforme en las unidades,
$$
 F(t)=\frac{\mu(d)}{\varphi(d)}
 \int_1^2\!\int_1^2 e\big((t-c/d)Xuv\big)\,du\,dv+o(1).
$$
Para $d\ge3$ el factor aritmético tiene módulo $\le1/2$. Para $d=1,2$ la integral tiene módulo estrictamente menor que uno fuera del origen y tiende a cero al infinito, por integración en $u$. Esto demuestra (3).

En inversión de Fourier, la región de (3) cuesta $\le\lambda^{s-2}/N=o(1/(X\sqrt s))$ por Parseval. Cerca de cero la función centrada $F(t)e(-t\nu)$ es
$$
 1-2\pi^2\operatorname{Var}(W/X)(Xt)^2+O(|Xt|^3)
$$
por soporte acotado tras reescalar. Para $\epsilon$ pequeño su módulo está dominado por $\exp(-c_1(Xt)^2)$. El cambio $z=X\sqrt s\,t$ da (1) y, en las condiciones de (2), convergencia dominada a la integral gaussiana $1/(\sqrt{2\pi}\sigma)$ en esta región, tras extraer el jacobiano. Cerca de $1/2$ el resultado es el mismo por imparidad de $W$ y la condición de paridad de $D$. Quedan probadas ambas estimaciones.

Una consecuencia que se usará repetidamente es que al condicionar $r=h-1$ sumandos por su suma $D$ en (2), la ley de cualquier subconjunto que deje al menos $h/4$ sumandos libres está dominada por una constante veces su ley independiente original. Se divide (1) para los restantes por (2) para el total.

## 3. Incluso un multigrafo prescrito de extremos

Probamos una variante simultánea. Tomemos cualquier multigrafo sin lazos con $m$ aristas y sin vértices aislados. Cada vértice representa una pareja prescrita de las dos franjas, con clases arbitrarias, y las etiquetas de vértices distintos son disjuntas. Sustituimos cada arista por un camino de longitud $h$ con parejas interiores nuevas. Se admiten repeticiones de las parejas prescritas en todos los extremos correspondientes. Las otras conclusiones de §1 se mantienen, numerando las aristas en el orden espacial de sus contactos. El caso de dos vértices con aristas paralelas da exactamente §1.

Escribimos $P_e$ para el producto de la pareja $e$. Tomemos $B=10k$ y un entero $H>100 k(2+\lceil T\rceil B)$ fijo. Dividimos una parte de $[n/4,n/3]$ en $20m$ bloques consecutivos de longitud $\lceil 40HhX\rceil$, posible por $\theta+a+b<1$. Orientamos cada arista arbitrariamente. Para una arista de $e$ a $f$ y en cada bloque tomamos:

* $x$, el primer término de la clase conjunta de $e$ en el bloque congruente con cero módulo $2H$.
* $y$, el primer término de la clase conjunta de $f$ a partir de $x+H r\nu$ congruente con $Hr$ módulo $2H$, donde $r=h-1$.

Existen por CRT. Los errores en ambas elecciones son de a lo sumo $8HX$. En particular $D=(y-x)/H$ cumple (2) para $s=r$ y $C_0=8$. Ambos extremos están en la primera mitad del bloque para $n$ grande.

Para una arista fija y un primo prescrito ajeno a $e$, a lo sumo uno de sus candidatos $x$ puede estar en la clase de ese primo. En efecto la diferencia de dos candidatos distintos es múltiplo de $P_e$ y menor que $O_{k,T}(mhX)=o(P P_e)$. Análogamente para $y$ y los primos ajenos a $f$. Hay a lo sumo $4m$ primos prescritos, luego se descartan a lo sumo $8m$ bloques por arista. Elegimos un bloque distinto por arista de manera voraz. Esto previene todos los aciertos indebidos entre las etiquetas prescritas y los primeros y últimos contactos.

En cada bloque seleccionado generamos los $r$ productos interiores $W_1,\ldots,W_r$ de §2 condicionados a suma $D$, independientemente entre bloques. Los $h$ contactos de la arista son
$$
 z_i=x+H\sum_{j=1}^i W_j,\qquad 0\le i\le r.
$$
Así $z_0=x$, $z_r=y$, y $W_j$ se usa en los dos contactos $z_{j-1},z_j$. Los contactos en toda la construcción distan entre sí al menos $HX$. Para cualquier pareja prescrita todos sus contactos están en una ventana de $O_{k,T}(mh)$ índices por el diámetro total. En una pareja interior bastan $H+1$ índices.

## 4. Aciertos prohibidos al fijar las sumas

Probamos que la probabilidad de cualquier fallo de inducción o de disjunción de etiquetas es $O_{k,T}((mh)^2 L/P)=o(1)$. Todas las probabilidades siguientes se toman bajo la condición de sumas fijadas y se estiman usando la dominación de §2.

* Dos productos interiores repiten etiqueta con probabilidad $O(L/P)$, al igual que un producto interior y uno prescrito. Basta revelar dos términos y usar el teorema de los números primos.
* Un primo prescrito $p_*$ acierta indebidamente en un contacto interior $z_i$, $0<i<r$, con probabilidad $O(L/P)$. Calculamos $z_i$ desde el extremo más cercano usando a lo sumo $r/2$ sumandos, al menos uno. En la ley independiente un producto tiene probabilidad $O(L/P)$ en cualquier clase módulo $p_*$: se fija el primer factor, separando el caso en que sea el propio $p_*$, y se cuentan a lo sumo $Q/p_*+1$ posibilidades para el segundo. Como $p_*>P$ y $H$ es fijo, esto basta. Los contactos extremos ya fueron tratados en §3.
* Un primo de $W_j$ acierta en un contacto de **otro** bloque con probabilidad $O(L/P)$. Fijamos el otro bloque y calculamos su diferencia con $z_{j-1}$ si $j-1\le r-j$, o con $z_j$ en otro caso. Se revelan desde el extremo correspondiente a lo sumo $(r-1)/2$ productos, ninguno de ellos $W_j$. En la ley independiente la diferencia es no nula y de módulo $\le n$ por separación de bloques, incluso ignorando la restricción de suma, pues $W_i\le4X$. Tiene a lo sumo dos divisores primos mayores que $P$ porque $3a>1$. La probabilidad para el factor de $W_j$ es por tanto $O(L/P)$, y la dominación se aplica incluyendo $W_j$ entre los términos revelados.
* Para un contacto no adyacente del **mismo** bloque se requiere que un primo de $W_j$ divida una suma $S$ de uno o más productos de un segmento que no contiene $j$. Para $i<j-1$ usamos los índices $i+1,\ldots,j-1$, y para $i>j$ usamos $j+1,\ldots,i$. El factor $H$ es invertible. Si el segmento tiene longitud $\le r/2$, la cuenta anterior sirve con $S>0$. Si es más largo, escribimos $D=S+W_j+S'$ con los demás términos en $S'$. Bajo el condicionamiento $D-S'=S+W_j>0$, y la divisibilidad equivale a la de $D-S'$. Aplicamos la dominación al evento de que $D-S'$ sea **positivo y divisible**, revelando solo los términos de $S'$ y $W_j$. En la ley independiente se descartan primero los casos no positivos, de forma que el argumento de divisores sigue siendo válido. Esta precaución evita aplicar la cuenta de divisores a cero.

Sumando sobre los $O((mh)^2)$ pares posibles obtenemos lo afirmado. En particular para cada arista la familia conjunta conserva, en producto sobre aristas, al menos
$$
 (1-o(1))\left(\frac{c_2 N^{h-1}}{X\sqrt h}\right)^m
$$
elecciones ordenadas de productos, por (2) y uniformidad condicional, para una constante $c_2>0$. A cada etiqueta interior se asigna la clase de cualquiera de sus dos contactos. La exclusión de repeticiones hace todas las asignaciones compatibles. Las identidades de ciclos se obtienen restando dos sumas telescópicas entre los mismos estados extremos y añadiendo las diferencias entre los primeros y últimos contactos. Estas dos diferencias no son nulas y son múltiplos de los productos prescritos respectivos. El mismo telescopado funciona alrededor de cada ciclo simple del multigrafo.

## 5. Cuadrículas y grados en los puntos seleccionados

Para cada contacto $z$ y cada una de sus parejas $e$ tomamos
$$
 z+iP_e+jG_e,\quad 0\le i,j<k,\qquad
 G_e=P_e\left(\left\lfloor n/(B P_e)\right\rfloor+1+\lceil T\rceil B\right).
$$
Se cumplen $G_e>n/B$, $G_e>TP_e$. Todo punto con índice $j$ está en $[1,n]$ y dista menos de $HX/4$ de $z+jn/B$ por elección de $H$. Índices $j$ distintos no se solapan por el diámetro $o(n)$ de los contactos. Para igual índice y distintos contactos la separación $HX$ basta. En el mismo contacto las cuadrículas de sus dos parejas no pueden compartir otro término por CRT, pues el producto de sus cuatro primos supera $n$. El mismo argumento con tres primos muestra que cada punto auxiliar solo comparte con la pareja contraria las incidencias obligadas en el contacto.

Hay $O_k(mh)$ puntos en total. Para cada uno se eligen ocho nuevos primos en $(P,2P]$ sin repetición, con clase la de ese punto. Se puede incluso impedir que esos nuevos primos acierten en cualquier otro de los puntos: por cada diferencia no nula se descartan a lo sumo dos divisores, y $mh=o(P/L)$. Las etiquetas aún libres de todo el problema pueden recibir clases que eviten esas posiciones, pues cada primo admisible tiene más clases que posiciones seleccionadas. No se afirma que todas las etiquetas interiores eviten cada posición auxiliar de las demás cuadrículas.

## 6. Alcance

Se puede por tanto imponer de antemano toda la numeración prima y las clases de los extremos de una colección de caminos de tamaño polinómico. Las reducciones simultáneas de las relaciones módulo las parejas de cierre, incluso con los signos, la paridad y la no reutilización de etiquetas interiores, son compatibles con muchas soluciones. El factor $1/(X\sqrt h)$ por camino en (2) mide concretamente lo que exige la ecuación entera fijada.

Aquí se gastan primos nuevos en cada paso interior y en cada punto auxiliar. Esta posibilidad no existe para una relación global de $\gg n$ incidencias con primos bajo la raíz, ni garantiza la repetición de la operación en los nuevos puntos. El argumento no proporciona una cobertura ni descarta que un recuento de ciclos que siga esa reutilización global llegue a una contradicción.
