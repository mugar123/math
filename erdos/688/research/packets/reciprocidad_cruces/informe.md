# B-332 · Cruces simultáneos en dos tramos separados

Orquestador, producción de Codex en la rama `r20/reciprocidad_cruces`, lote 222 del 27 de diciembre de 2026 UTC. Base de reserva d4dc5a80d2f45ecf070f407a758600a3d29ea0e2, copia 7c8e2d5c3f035fb7072c89c251b244f12fa906dc, catálogo 134/15/272. Prueba escrita de autor.

**Pregunta.** ¿Se puede mejorar $1/e$, e idealmente alcanzar $0{,}36$, con una desigualdad de dispersión para las tres fases de un cruce? El primer intento fue aplicar Cauchy en el tercer primo después de desarrollar la fase del representante de dos clases. Un origen común puede contribuir un número enorme de ternas y arruina ese argumento sin recorte. Para falsar las variantes hay que comprobar qué cuenta realmente la suma, si sus tres fases son independientes y qué ocurre si se paga el mismo centro más de una vez. El criterio de parada parcial exige retirar una hipótesis esencial, manteniendo el efecto de primer orden.

**Resultado.** La cuenta de §1 explica el objetivo numérico. Para la **mejora estricta** doy una condición sobre solo $n^{0{,}052}$ primos de una de las franjas. Se conservan a la vez los restos cortos distintos, las separaciones de fases y un emparejamiento por primo de la otra franja. Un mismo color, con una sola clase, debe funcionar en dos intervalos disjuntos, y en realidad en cualquier lista fija de intervalos. Además cada punto conservado lleva exactamente el mismo número creciente de colores y cada color tiene que recibir la cuota de (4) en media absoluta. La estimación nueva de las dependencias en el traslado común está en §4. Se basa en el resto chino y en la unicidad del producto de dos primos. Permite conservar las cuotas sin postular independencia de cuatro elecciones.

No se demuestra que las configuraciones que se describen sean imposibles. No se ha reducido la cota general.

## 1. La cuenta corta a corte $9/25$

Tomemos $I=\{1,\ldots,n\}$, una clase por primo $n^c<p\le n$, $1/3<c<1/2$ fijo, y sus indicadores $X_p$ en los enteros. Escribimos $D=\sum X_p$, $W=\sum_I(D-1)_+$, $H_c=-1-\log c$. Si se cubre todo, $W/n=H_c+o(1)$ por recuento de clases. El peso de un sitio para la prueba siguiente es
$$
 J(x)=\sum_{p\le\sqrt n}X_p(x)\sum_{\substack{q\ne p\\q\le n/p}}X_q(x),
 \qquad r_0(x)=\sum_{p\le\sqrt n}X_p(x).
$$
Los dos sumatorios usan solo primos admitidos. Cada pareja baja se orienta en ambos sentidos, cada pareja que atraviesa la raíz en un sentido. Por el resto chino, uniformemente en todas las clases,
$$
 \frac1n\sum_I J=J_c+o(1),\qquad
 J_c=\int_c^{1/2}\log\frac{1-t}{c}\,\frac{dt}{t}.
$$
En efecto, el número de parejas a redondear es $\ll\sum_{n^c<p\le\sqrt n} n/(p\log n)\ll_c n/\log n$. La diagonal que se excluye cuesta como máximo $\sum_{p>n^c}p^{-2}=o(1)$ en el principal. Para las entradas de primos, el producto en $(m,2m]$ divide $\binom{2m}m\le4^m$. Sumando en potencias de dos se tiene $\sum_{p\le x}\log p\ll x$ y separando en $\sqrt x$ sale $\pi(x)\ll x/\log x$. En la factorización de $\lfloor x\rfloor!$, las potencias de exponente al menos dos contribuyen $O(x)$ al logaritmo, por convergencia de $\sum_{j\ge2}\log j/(j(j-1))$. El redondeo en la primera potencia cuesta $O(x)$. Comparando con la integral de $\log t$ sale $\sum_{p\le x}\log p/p=\log x+O(1)$. Por partes se obtiene $\sum_{n^u<p\le n^v}1/p=\log(v/u)+O_c(1/\log n)$ uniformemente para $c\le u\le v\le1$. Esto evalúa la suma interna y después la externa por sumas de Riemann. La capacidad sigue de la misma fórmula y un error de a lo sumo un sitio por primo.

Para $r_0(x)=0$ ponemos $J/r_0=0$. En cada sitio $J\le r_0(D-1)_+$. Por tanto
$$
 \boxed{\quad \frac Wn\ge \frac1n\sum_I \frac J{r_0}
 \ \ge\ \frac{J_c}{7}-\frac1{7n}\sum_{r_0\ge8}J(1-7/r_0)+o(1).\quad}     \tag{1}
$$
También se puede cobrar cada cruce con $q>\sqrt n$ usando el denominador $\sum_{p\le n/q}X_p(x)$ al que corresponde, pues cada uno de esos $q$ cuesta a lo sumo una unidad adicional.

Para $c=9/25$ los intervalos racionales del [verificador](verificar.py) dan
$$
 0.15233433071<J_c<0.15233433073,\quad
 0.02165124753<H_c<0.02165124754,\quad
 0.00077559799<J_c-7H_c<0.00077559801 .
$$
En (1) bastaría un límite superior de $0.00077559$ para la suma de la derecha dividida por $n$. Si se pondera por $J$ basta una media de $1/r_0$ superior con margen fijo a $H_c/J_c=0.142129\ldots$ (el valor exacto es el cociente). Usando solo parejas bajas el denominador de ese cociente sería $\log^2(25/18)$ y el umbral $0.20063256\ldots$. Es una cuenta de promedios, no una cota sobre el máximo de los grados. El argumento de presión ya aparece en la [ronda 7](../../../concentracion/ronda7/combinado.md) y el valor de los cruces a través de la raíz en [B-238](../opus_superior/alcance.md).

**Por qué hay que tener cuidado con tres primos.** Con el origen común $x_0=\lfloor n/2\rfloor$ todas las clases de los primos bajos pasan por él. Fuera de ese punto se tiene $r_0\le2$, pues tres primos admitidos no dividen una diferencia no nula de dos sitios. El único punto retirado cuesta $o(n)$ parejas y puede costar $\gg n^{3/2}/\log^3 n$ ternas. Para la última afirmación basta la cota inferior $\pi(y)\gg y/\log y$ que se obtiene de $\binom{2m}m\ge 4^m/(2m+1)$, pues la potencia de cada primo en el binomial es a lo sumo $2m$ por la fórmula de los suelos. No es lícito acotar por una constante el tercer momento normalizado sin atender a esto. La técnica que sigue mide dos tramos, con las mismas clases en ambos.

## 2. Un sistema necesario en el caso crítico

Para el resto del trabajo uso las franjas fijas
$$
 u=0.36790,\qquad v=0.36795,\qquad b=0.36800,\qquad
 R=(n^u,n^v]\cap\mathbb P,\qquad Q=(n^v,n^b]\cap\mathbb P.
$$
Los decimales son racionales. Se tiene $1/e<u$, por la suma de la serie de $e$ hasta $1/8!$. Sean
$$
 L=n^b,\quad \beta=\sqrt{L/n}=n^{-0.316},\quad
 B=\lfloor n^{0.296}\rfloor,\quad H=\lfloor n^{0.999}\rfloor,\quad
 K=\lfloor n^{0.105}\rfloor,\quad D_0=n^{0.260}.
$$
Se permiten todas las clases, sin condición de cobertura. Escribo $s_A=\sum_{p\in A}1/p$, $r=D_R=\sum_{p\in R}X_p$, $d=D_Q$, $w=n^{-1}\sum_I(r+d-1)_+$. Supongamos $w\to0$ a lo largo de una sucesión. Tomemos cualquier entero $k=k_n\to\infty$ con $kw\to0$ y $k\le n^{0.001}$. Es posible tomando la parte entera de $\min(w^{-1/2},n^{0.001})$ con la convención del infinito. Sea $\mathcal J$ una lista fija finita de intervalos de $(0,1)$, con extremos interiores y longitudes positivas. Los extremos pueden incluirse o no.

**Teorema.** En esa sucesión hay una sola traslación de todas las clases, de módulo a lo sumo $H$, un conjunto $S\subset Q$, una familia $\mathcal E\subset\binom S2$ y una asignación de colores de $R$ con estas propiedades.

1. Los restos trasladados $b_q$ de $q\in S$ son distintos, $1\le b_q\le 2B-1$, y
$$
 |S|\le n^{0.052},\qquad s_S=(1+o(1))\beta s_Q,\qquad
 \left|\binom S2\setminus\mathcal E\right|\le n^{0.1035}.              \tag{2}
$$
Para cada $q\in S$ los residuos
$$
 c_{q,l,h}=[h(b_q-b_l)l^{-1}]_q,\qquad \{q,l\}\in\mathcal E,\quad 0<|h|\le K
                                                                            \tag{3}
$$
son **todos distintos** y están en $[D_0,q-D_0]$. El corchete es el resto no negativo.

2. Considérense en $I$ todos los sitios que pertenecen a dos clases de $S$ de una pareja de $\mathcal E$. Se descartan $o(L)$ incidencias de sitio y pareja. En lo que queda cada sitio pertenece exactamente a dos clases de $S$ y lleva **exactamente $k$ colores distintos**. Cada color $p$ tiene una sola clase trasladada $z_p$ y solo puede usarse en sitios de esa clase. Fijado $p$, las parejas que colorea son un emparejamiento, es decir, no repiten ningún primo de $S$.

3. Escribamos $C_p(J)$ para el número de sitios de color $p$ en $nJ$ y $c_n=s_Q^2/(2s_R)$. Para todos los intervalos de la lista,
$$
     \boxed{\quad \sum_{p\in R}\left|C_p(J)-c_n |J|\,k L/p\right|
                     =o(k L).\quad}                                    \tag{4}
$$
Se puede exigir (4) también para todo $I$.

En particular, en masa recíproca $1-o(1)$ **relativa a $R$**, cada uno de los colores debe alcanzar una cantidad de orden $k L/p$ en dos tramos separados, usando parejas disjuntas incluso entre los dos tramos. Hay $(s_Q^2/2+o(1))L$ sitios conservados, como también se deduce sumando (4) para $I$. Todos los términos $o$ pueden depender de la sucesión. No se asigna una tasa al decrecimiento de $w$.

La traslación y la separación de modos proceden de B-328. Los emparejamientos y el peso inverso proceden de B-331. La traslación común hace que las monedas de distintos primos dejen de ser independientes. Los §§3–5 demuestran que se pueden mantener simultáneamente estas condiciones con las cuotas de (4). Los intervalos para los restos en (2) son más anchos que en B-328 y siguen siendo una parte decreciente como potencia del módulo. En B-331 el recorte de sitios y de primos puede elegirse al final con las condiciones de ese informe. Aquí se fija la lista de intervalos al principio. No uso ninguno de esos dos manuscritos como premisa.

## 3. Repartir antes de muestrear

Todas las variables hasta nuevo aviso están en el intervalo y las clases originales. Escribo $E=n^{-1}\sum_I$, $A=\{r+d\ge2\}$, $\lambda=s_Q/s_R$. El recuento en parejas da
$$
 E(r+d)^2=O(1),\qquad E1_A(d-\lambda r)^2\le C(w+n^{2b-1}).
$$
Para la segunda afirmación, al desarrollar el cuadrado todos los productos de etiquetas distintas tienen soporte en $A$. Con coeficientes $1$ en $Q$ y $-\lambda$ en $R$ su principal es no positivo, al quitar la diagonal del cuadrado de la suma recíproca nula. El error conjunto es $O(n^{2b-1})$. La diagonal en $A$ cuesta $O(w)$ por $1_A(r+d)\le 2(r+d-1)_+$. Las dos masas recíprocas tienden a constantes estrictamente positivas por §1.

Conservamos inicialmente los sitios
$$
       G=\{r\ge k,\ d\le 2\lambda r\}.
$$
Para $n$ grande, $G\subset A$. Fuera de $G$ en $A$ se tiene $E1_{A\setminus G}(r^2+d^2)=o(1)$. Si $d>2\lambda r$, se usa el cuadrado anterior. En el resto $r<k$ y se usa $E1_A(r+d)\le2w$. Por Cauchy aplicado a $(d-\lambda r)(d+\lambda r)$ sobre $A$ y por los términos lineales,
$$
 \sum_I\left|1_G\binom d2-\frac{\lambda^2}2r(r-1)\right|=o(n),
 \qquad
 \sum_{I\setminus G}\binom d2=o(n).                                    \tag{5}
$$
Para $J\in\mathcal J$ o el intervalo completo $J=(0,1]$, $p\in R$ y $e=\{q,l\}\subset Q$, pongo
$$
 a_{pe}=\sum_{x\in nJ\cap G}\frac{X_p(x)X_q(x)X_l(x)}{r(x)},
 \qquad A_p=\sum_e a_{pe}.
$$
Hay a lo sumo un sitio en esta suma para cada terna porque $pql>n$. Así $0\le a_{pe}\le1/k$. Además
$$
 \sum_{e\ni q}a_{pe}\ll n^{1-u-v}\le n^{0.2642},\qquad A_p\ll n/p,
 \quad
 \sum_p|A_p-c_n |J|n/p|=o(n).                                          \tag{6}
$$
En la primera suma se paga a lo sumo $d/r\le2\lambda$ por sitio de la pareja $p,q$. En la segunda se paga a lo sumo $2\lambda^2 r$ en la clase de $p$. La suma de $r$ en esa clase es $O(n/p)$ por el resto chino. Para la tercera, se reparte el error absoluto de (5) entre los $r$ colores presentes, con peso $1/r$ y valor cero si $r=0$. El término de referencia es
$$
 \frac{\lambda^2}2\sum_{x\in nJ}X_p(x)(r(x)-1)
 =\frac{\lambda^2}2\left(\frac{n|J|}{p}(s_R-1/p)+O(|R|)\right).
$$
Sumar los errores da $o(n)$. El principal es el de (6).

## 4. Una estimación de dispersión para la traslación común

La letra $e$ en subíndices representa una pareja. En exponenciales uso $\mathrm e(t)=\exp(2\pi i t)$. Sea $T$ la diferencia de dos enteros independientes uniformes en $\{0,\ldots,H-1\}$. Se trasladan todos los sitios y todas las clases por $T$. Condicionalmente en $T$, se conservan los primos $q\in Q$ con monedas independientes $\xi_q$ de probabilidades
$$
 \Pr(\xi_q=1\mid T)=\beta F_q(b_q),\quad b_q=[a_q+T]_q,\qquad
 F_q(b)=\frac q{B^2}\#\{1\le i,j\le B:i+j-1=b\}.
$$
Aquí $a_q$ es el resto inicial, sin relación con el peso $a_{pe}$. Se tiene $2B<q$ y $\beta F_q\le\beta q/B<1$ eventualmente. La suma de $F_q$ vale $q$. Sus coeficientes de Fourier normalizados tienen valor uno en cero, módulo a lo sumo uno y
$$
 \sum_{h\bmod q}|\widehat F_q(h)|=q/B.
$$
En efecto, el módulo es $|B^{-1}\sum_{i=1}^B\mathrm e(hi/q)|^2$. Basta la ortogonalidad. La distribución del traslado da
$$
 |\mathbf E\,\mathrm e(Tt)|\le \min(1,(2H\|t\|)^{-2}),                  \tag{7}
$$
por la serie geométrica y $|\sin(\pi t)|\ge2\|t\|$, con el valor uno en los enteros. En uno o dos módulos distintos el traslado es uniforme con error relativo $O(n^{2b}/H)$ en cada clase, condicionando en uno de los sumandos y contando períodos del otro. Por tanto
$$
 \mathbf E\,\xi_q=\beta(1+O(n^{2b}/H)),\qquad
 \mathbf E\,\xi_e=\beta^2(1+O(n^{2b}/H)),\qquad \xi_e=\xi_q\xi_l .
$$

### 4.1. Tres y cuatro módulos

Para $A$ de tres o cuatro primos distintos de $Q$ pongo
$$
 \Delta(A)=\left|\beta^{-|A|}\mathbf E\prod_{q\in A}\xi_q-1\right|.
$$
Para cada $e=\{q,l\}$ fijo las siguientes cotas son uniformes en las clases iniciales,
$$
 \begin{split}
 \sum_{m\in Q\setminus e}\Delta(e\cup\{m\})&\ll n^{0.177},\\
 \sum_{f\in\binom{Q\setminus e}2}\Delta(e\cup f)&\ll n^{0.618}.
 \end{split}                                                           \tag{8}
$$

Desarrollamos cada $\prod F_i$ en Fourier. Para un conjunto de módulos $A$ con producto $P_A$, las frecuencias se identifican con el resto centrado $j$ de $\sum_{i\in A}h_i P_A/i$ módulo $P_A$. El caso $j=0$ solo tiene todos los $h_i=0$. En los otros, (7) acota el factor de la frecuencia por
$$
      v_s(j)=\min(1,(n^{sb}/(2H|j|))^2),\qquad s=|A|.
$$
La suma de $v_s$ sobre todos los enteros no nulos es $O(n^{sb}/H)$ para $s=3,4$, por comparación con la integral de la cola.

Para tres módulos hay una forma de contar que evita perder dos sumas largas. Parametrizamos $h_m/m$ por su representante fraccionario con signo y recortamos la serie mediante la estimación
$$
 |\widehat F_m(h_m)|\le\min(1,(n^b/(2B |h_m|))^2)
$$
para $0<|h_m|\le m/2$, con uno en cero. La suma de esta mayorante sobre todos los enteros es $O(n^b/B)$. Fijados $h_m,j$, necesariamente
$$
                         m\mid h_m ql-j.
$$
Si el entero de la derecha no es nulo, tiene tamaño $O(n^{3b})$ y por ello $O(1)$ divisores primos mayores que $n^v$. Dado $m$, los otros dos modos se determinan por reducción de $j$ módulo $q,l$. Si $j=h_m ql$, ambos modos son cero. El coste de estos últimos términos en todos los $m$ es $\ll n^{3b}/H^2$, usando directamente (7) con $t=h_m/m$ y sumando $|h_m|^{-2}$ para $h_m\ne0$. El total es
$$
              \ll n^{4b}/(BH)+ n^{3b}/H^2 \ll n^{0.177}.
$$

Para cuatro módulos escribimos $f=\{m,m'\}$. Si $h_q,h_l$ son ambos no nulos, al fijarlos y fijar $j$ se determina el **producto** $mm'$ módulo $ql$ por
$$
             j\equiv h_q l\,mm'\pmod q,\qquad
             j\equiv h_l q\,mm'\pmod l .
$$
Hay $O(1+n^{2b-2v})$ valores enteros de ese producto y cada uno determina una sola pareja. Los dos modos de la pareja se recuperan también por reducción de $j$. Sumando primero $v_4$ y luego los módulos de los coeficientes fijos sale
$$
 \ll (1+n^{2b-2v})(n^b/B)^2 n^{4b}/H\ll n^{0.6171}.
$$
Si uno de $h_q,h_l$ es cero, fijamos uno de $m,m'$ y aplicamos la prueba de tres módulos a los restantes, incluido ese primo fijado. Se calcula $j$ con el producto de esos tres módulos. La cota es válida para toda subsuma en valor absoluto de coeficientes no constantes, como muestra su demostración. Así, incluso si ambos modos fijos son cero, basta $O(n^{b+0.177})$. Se obtiene (8). No se ha supuesto independencia incondicional.

### 4.2. Concentración por color y coste de los conflictos

Pongamos $V_p=\sum_e a_{pe}\xi_e$. Para cada $p$ la primera ecuación de (8), la primera de (6) y $a_{pe}\le1$ dan
$$
 \sum_{f:\,|e\cap f|=1} a_{pf}\mathbf E(\xi_e\xi_f)
       \ll \beta^3(n^{0.2642}+n^{0.177})
       \ll \beta^2 n^{-0.0518}.                                         \tag{9}
$$
Para parejas disjuntas, la segunda ecuación de (8) da
$$
 \sum_{f:\,e\cap f=\varnothing}a_{pf}
   \left|\mathbf E(\xi_e\xi_f)-\beta^4\right|
       \ll\beta^4 n^{0.618}.
$$
En la diagonal $\mathbf E\xi_e^2\ll\beta^2$. Expandiendo el cuadrado y usando $\mathbf E V_p=\beta^2 A_p(1+O(n^{2b}/H))$ obtenemos
$$
 \mathbf E(V_p-\beta^2 A_p)^2
 \ll \beta^2 A_p+\beta^4 n^{0.618} A_p+\beta^4 (n^{2b}/H) A_p^2
       =o((L/p)^2).                                                     \tag{10}
$$
Aquí los términos de la diagonal y de parejas con un vértice común se pueden mayorar sin restar su parte negativa. La última igualdad es uniforme por $A_p\ll n/p$, $L/p\ge n^{b-v}$ y $n/p\ge n^{1-v}$. Cauchy, (6) y $s_R=O(1)$ dan
$$
     \mathbf E\sum_{p\in R}|V_p-c_n |J|L/p|=o(L).                        \tag{11}
$$
Para el intervalo entero, sumando (9) con el peso $a_{pe}$ en $e,p$ se obtiene además
$$
 \mathbf E\sum_p\sum_{e,f:\,|e\cap f|=1} a_{pe}a_{pf}\xi_e\xi_f
                       \ll L n^{-0.0518}.                              \tag{12}
$$
Este es el precio de los conflictos antes de elegir colores. Se usa $A_p=O(n/p)$, sin necesitar controlar por separado el máximo grado de los sitios.

## 5. Conservar los filtros y construir los colores

Tomemos $S=\{q:\xi_q=1\}$. Se cumplen las dos primeras propiedades de (2) con probabilidad tendente a uno, en el sentido de convergencia en probabilidad para el cociente. En efecto $\mathbf E |S|\ll \beta n^b/\log n$. El segundo momento de $s_S$ tiene diagonal $O(\beta n^{-v})=o(\beta^2)$ y el resto es $(1+o(1))\beta^2 s_Q^2$ por la ley de dos módulos. Para dos restos prescritos distintos o iguales, la probabilidad de conservar ambos primos **con esos dos restos** es $\ll\beta^2/B^2$. Para tres prescritos es $\ll(\beta n^b/B)^3/H$, pues el traslado está en una ventana más corta que el producto de los tres y cada valor tiene probabilidad a lo sumo $1/H$. La probabilidad de repetir algún resto es $\ll n^{2b}\beta^2/B=o(1)$.

### 5.1. Los modos en las dos etiquetas de la pareja

Con restos distintos, una colisión de (3) entre $l\ne m$ obliga a
$$
          q\mid h(b_q-b_l)m-h'(b_q-b_m)l.
$$
El entero es no nulo al reducir módulo $l$, pues $l$ es primo, $|h|<l$ y $0<|b_q-b_l|<l$. Fijando $l,m$, los tres restos y los dos modos, hay $O(1)$ posibilidades para $q$ por la altura polinómica. Para $m=l$ no hay colisión entre dos modos distintos. Si $c_{q,l,h}$ está demasiado cerca de cero módulo $q$, se tiene
$$
               q\mid h(b_q-b_l)-j l,\qquad |j|\le D_0.
$$
De nuevo el entero es no nulo al reducir módulo $l$. Fijados $l$, los dos restos, $h$ y $j$, quedan $O(1)$ posibilidades para $q$. Por tanto la esperanza del número de incidencias a borrar entre las parejas de restos distintos está acotada por
$$
 \ll n^{2b} B^3 K^2 (\beta n^b/B)^3/H
       + n^b B^2 K D_0 \beta^2/B^2
 \ll n^{0.103}+n^{0.101}.
$$
Borramos todas las parejas implicadas en un fallo. Por Markov se obtiene el tercer requisito de (2) con probabilidad tendente a uno. La eliminación cuesta a lo sumo $O(n^{0.1035+1-2v})=o(L)$ incidencias de sitio y pareja, pues cada pareja da a lo sumo $1+n^{1-2v}$ sitios. Este cálculo explica por qué podemos alargar el intervalo de los restos hasta $2B-1$ sin perder la separación.

### 5.2. Sitios, colores y emparejamientos

En los sitios originales fuera de $G$, por (5) el número esperado de incidencias de pareja conservada es $o(L)$. Fuera de $I$ la traslación puede traer sitios a lo sumo de dos tramos de longitud $H$. Para cualquier tramo de esa longitud fijado antes del traslado la esperanza es
$$
 \ll \beta^2\sum_{\{q,l\}\subset Q}(1+H/(ql))
 \ll \beta^2(n^{2b}+H)=o(L).
$$
Vale lo mismo para los tramos alrededor de los extremos de los intervalos de la lista. Se pueden descartar esas incidencias antes de trasladar. Para sitios con tres o más etiquetas de $S$, el número total de incidencias de pareja en $I$ es a lo sumo $3\binom{|S|}3$ porque una terna se reúne a lo sumo una vez y $\binom{j}2\le3\binom{j}3$ para $j\ge3$. Es $o(L)$ cuando $|S|\le n^{0.052}$. Para todo borrado el coste total en los $V_p$ es a lo sumo el número de incidencias retiradas, pues cada incidencia de $G$ distribuye una unidad.

Elegimos una realización que cumpla lo anterior, (11) con error $o(L)$ en todos los intervalos y (12) con suma a lo sumo $L n^{-0.04}$. Existe por Markov y por ser finita la lista. Cada sitio restante tenía originalmente $r\ge k$. Independientemente por sitio elegimos uniformemente $k$ de esos $r$ colores, y trasladamos también sus clases. Antes de retirar conflictos la esperanza de cada cuenta es $k$ veces el $V_p$ correspondiente después de las eliminaciones. La varianza de cada cuenta es a lo sumo su esperanza. La suma de los errores absolutos respecto de esas esperanzas es, en esperanza,
$$
                       O(\sqrt{|R|k L})=o(kL).
$$
En particular se conserva (4). Si un color se repite en dos parejas distintas con vértice común, los sitios que las sostienen son distintos porque ya se quitaron los de tres o más aciertos de $S$. La probabilidad conjunta de usar el color en ambos sitios es el producto de los dos pesos multiplicado por $k^2$. La esperanza del número de conflictos ordenados es a lo sumo $k^2 L n^{-0.04}=o(L)$ por (12) y la elección de realización. La misma pareja no puede aparecer dos veces con un mismo color, pues tres primos de estas franjas tienen producto mayor que $n$. Podemos realizar los colores con los errores absolutos indicados y $o(L)$ conflictos a la vez. Borramos **todos los sitios** implicados en ellos. Se pierden $o(kL)$ usos de colores y quedan exactamente $k$ por sitio en los demás. Esto prueba (2)–(4).

## 6. Una prueba suficiente con dos tramos, sin descontar el peor centro

En este apartado se puede partir de **cualesquiera** datos $S,\mathcal E,b_q$ con (2)–(3) y restos distintos en $[1,2B-1]$. Para un criterio uniforme basta pedir en (2) $\beta s_Q/2\le s_S\le2\beta s_Q$. No se pide que los datos provengan de una cobertura.

Fijemos funciones $\phi_1,\phi_2$ con soportes $[1/8,3/8]$, $[5/8,7/8]$ respectivamente, obtenidas de $(4t(1-t))^{200}1_{[0,1]}(t)$ por cambio afín de escala. En $J_1=[3/16,5/16]$, $J_2=[11/16,13/16]$ son respectivamente $\ge (3/4)^{200}>0$. Es irrelevante que la constante sea pequeña. Con $\mathcal M\subset\mathcal E$ un emparejamiento, $z\bmod p$ y $i=1,2$, sea
$$
 A_{p,i}(z,\mathcal M)=
 \sum_{e=\{q,l\}\in\mathcal M}
 \sum_{\substack{x\in I,\ x\equiv z\bmod p\\ x\equiv b_q\bmod q,\ x\equiv b_l\bmod l}}\phi_i(x/n).
$$
No exigimos conocer qué sitios borró el teorema, ni qué otros primos aciertan. Sea
$$
       M_p=\max_{z,\mathcal M}\min_{i=1,2} A_{p,i}(z,\mathcal M).
$$
Si $w\to0$, para los datos de §2 y **todo $C>0$ fijo** se tiene
$$
                 \sum_{p\in R\,:\,M_p\le C L/p}\frac1p=o(1).          \tag{13}
$$
En efecto, para cada $p$ sirven las parejas de sus sitios coloreados y la clase $z_p$ del teorema. Por (4), salvo en masa recíproca $o(1)$ ambos tramos reciben al menos $c_n |J_1|kL/(2p)$ sitios de color $p$. El factor $k$ tiende a infinito. Importa que el máximo se toma **después** del mínimo, con idéntica clase e idéntico emparejamiento.

Por tanto para mejorar $1/e$ bastaría obtener constantes $C,\eta>0$ con la suma de (13) al menos $\eta$ para todos los datos y todo $n$ suficientemente grande. Es suficiente incluso poder escoger una sola pareja de intervalos de una lista fija finita de parejas de intervalos separados, si se cambia la definición de los pesos de acuerdo con esa elección. Si se llegara a una contradicción se tendría $w\ge\delta>0$ uniformemente, pues en otro caso se extraería una sucesión con $w\to0$. En el corte $\exp(-1-\delta/2)$ están presentes ambas franjas y añadir clases no disminuye el exceso. La capacidad del §1 con esa suma de recíprocos deja al menos $(\delta/2-o(1))n$ huecos. La fórmula de la capacidad vale igualmente para todo corte fijo positivo menor que uno. Por monotonía $\limsup\varepsilon_n\le\exp(-1-\delta/2)$. No haría falta que el supremo se alcanzara.

### 6.1. Forma con tres frecuencias separadas

Podemos sustituir $A_{p,i}$ en (13) por una suma con signo y sin modo constante. Para $e=\{q,l\}$ escribamos $m_e=ql$, $a=n/(pm_e)$ y
$$
       N_{e,h}=c_{q,l,h}l+h b_l=c_{l,q,h}q+h b_q.
$$
Para $0<|h|\le K$ la igualdad es exacta. Cada expresión tiene los dos restos correctos módulo $ql$ y está en $[0,ql)$, porque $|h b_l|,|h b_q|\le 2n^{0.401}<D_0\min(q,l)$ para $n$ suficientemente grande. En particular $N_{e,h}$ es el resto de $h$ veces el representante de la pareja. Sea $\mathcal H_p$ la colección de $(e,h)$ con $e\in\mathcal E$, $0<|h|\le K$ para los que la frecuencia $[h m_e^{-1}]_p$ aparece una sola vez en la colección sin filtrar. Se exige unicidad **antes** de elegir $\mathcal M$.

Sea $\widehat\phi_i(\xi)=\int\phi_i(t)\mathrm e(-\xi t)\,dt$. Póngase
$$
 P_{p,i}(z,\mathcal M)=
 \sum_{\substack{(e,h)\in\mathcal H_p\\e\in\mathcal M}}
 a\,\widehat\phi_i(ha)
 \mathrm e\left(\frac{N_{e,h}}{pm_e}\right)
 \mathrm e\left(\frac{(h z-N_{e,h})\overline{m_e}}p\right),             \tag{14}
$$
donde la barra indica un inverso módulo $p$. La suma es real por conjugación. Por reciprocidad, la fase se puede escribir también como
$$
 \mathrm e\left(\frac{c_{q,l,h}\overline p}{q}\right)
 \mathrm e\left(\frac{h(z-b_l)\overline{ql}}p\right)
 \mathrm e\left(\frac{h b_l}{pql}\right).                               \tag{15}
$$
Cada inverso se toma en el denominador de su carácter. Basta sustituir $N_{e,h}=c_{q,l,h}l+h b_l$ y usar $\overline p/q+\overline q/p\equiv1/(pq)\pmod1$. Permutar $q,l$ da la otra expresión. Aunque varíe $p$, no se puede tratar la segunda fase de (15) como un coeficiente fijo de la primera.

Afirmo que, **simultáneamente para todas las elecciones**,
$$
    \sum_{p\in R}\max_{z,\mathcal M,i}
       |A_{p,i}(z,\mathcal M)-P_{p,i}(z,\mathcal M)|=o(L).              \tag{16}
$$
Si $y$ es el representante de la terna, al periodizar $\phi_i$ con paso $pm_e/n$ se obtiene
$$
 \sum_{j\in\mathbb Z}\phi_i\left(\frac{y+jpm_e}n\right)
   =a\sum_{h\in\mathbb Z}\widehat\phi_i(ha)\,\mathrm e(hy/(pm_e)).
$$
La identidad se sigue calculando los coeficientes de Fourier. La función periodizada es periódica de clase $C^2$ y su serie converge absolutamente a ella. Para (14) se usa que $hy\equiv N_{e,h}\bmod m_e$ y $hy\equiv hz\bmod p$. Una integración por partes repetida da $|\widehat\phi_i(t)|\ll(1+|t|)^{-200}$, pues las primeras 199 derivadas se pegan a cero en los extremos y la derivada de orden 200 es integrable por tramos. Como $a^{-1}\in[n^{0.1038},n^{0.104}]$, la suma de las colas por primo es
$$
     \ll n^{0.104}(n^{0.104}/K)^{199}=O(n^{-0.095}).
$$
La parte constante cuesta por primo $O(|S|n^{-0.1038})=O(n^{-0.0518})$ porque se trata de un emparejamiento. Para modos repetidos de parejas distintas $p\mid h m_f-h' m_e$. El entero es no nulo al reducir módulo un primo de $e\setminus f$, pues los modos son menores que todos los primos, y tiene $O(1)$ divisores primos en $R$. Dentro de una pareja no se repite la frecuencia pues $2K<p$. Así se retiran $O(n^{0.208+0.210})$ modos en todos los $p$ juntos, con coste absoluto $O(n^{0.418-0.1038})=o(L)$. Esto prueba (16), sumando los dos primeros errores en a lo sumo $L$ primos. La escala de (13) queda intacta, ya que el coste mayor que $L/p$ solo se puede dar en masa recíproca $o(1)$ y se puede aumentar $C$ en una unidad.

### 6.2. Qué descarta la prueba

Si las clases de todo $S$ pasan por un único $x_0\in I$, considerar únicamente el sitio del centro permite contar tantas parejas disjuntas como admita $\mathcal E$. Con los dos soportes separados, como máximo **uno** de los dos sumandos mínimos puede recibir el centro. Fuera de él cualquier diferencia $x-x_0$ admite a lo sumo dos primos de $S$. Tampoco un mismo par puede contribuir a los dos tramos para un mismo $p,z$. Esto elimina el atajo de contabilizar repetidamente el mismo sitio. No demuestra una cota para los otros puntos, ni que cada $S$ con centro cumpla los filtros. En particular los sitios de cruces de una sola clase por primo podrían ser muchos incluso si se prohíbe usar un centro dos veces.

El primer intento posterior es acotar (13) o su versión (14) usando el **mismo** $z$ en dos tramos. Si un emparejamiento da mucha masa en ambos, se obtienen muchas parejas de productos $m_e,m_f$ coprimos. Las dos visitas $x,y$ correspondientes satisfacen $p\mid y-x$ y $n/4\le |y-x|\le 3n/4$. Al sumar primero en $p$ cada diferencia admite a lo sumo dos primos de $R$, pero esta cuenta por sí sola da orden $L^2$ para las parejas de visitas del conjunto. Sigue siendo demasiado grande. El paso que falta es controlar la concentración en una sola clase de cada $p$ aprovechando conjuntamente las dos fases de (15).

Este resultado solo trata una mejora estricta en torno a $1/e$. La masa total de $R\cup Q$ es menor que $0.001$ para $n$ grande, insuficiente para pagar por sí sola $H_{9/25}$. Llegar al objetivo numérico de §1 exigiría un argumento de alcance mayor.

## 7. Créditos y controles de autor

El planteamiento del tercer momento recortado y el ejemplo de un centro se contrastaron con B-281, §§1–3 y 8. Para los primos y las parejas se han dado aquí todos los pasos empleados. También consulté el dictamen de B-325 y el descuento de B-324. En el curso del trabajo entraron dos aportaciones simultáneas, posteriores a mi base de reserva.

* B-328, producción de Codex en la tarea de energía recortada. Usé el manuscrito de huella SHA-256 `d442ec37171b3430645335e6fba8d23b5049ec90d9f9ea7d51986d104a95df59`, en particular §§3–5. De allí salen la idea de trasladar una vez, los dos filtros, la separación de modos repetidos en el primo de consulta y la factorización de la fase. El argumento de los filtros de §5.1 de esta nota usa también el criterio de divisibilidad para restos más largos.
* B-331, producción de Codex en la tarea de dos aciertos. Consulté los §§1–4 de la versión de trabajo en la rama del agente, huella `3d3daf093151f3092e5ecb97325f0097f1ebd5d2d6260856c85ffc3bf749a353` al registrar el antecedente. Es una lectura parcial, no un dictamen de ese manuscrito. De allí salen la noción de conflicto en un color y el reparto de la unidad entre los primos bajos presentes. Aquí se usa el reparto para escoger $k$ colores distintos en cada sitio y medir la norma de las diferencias de sus cuotas. Las probabilidades de §4 son distintas de las de esa propuesta.

La ficha B-332 conserva las huellas de las demás fuentes de la reserva. Se comprobaron las instrucciones de entrada, el procedimiento y los relevos pertinentes. En la referencia de integración consultada durante los controles, d141fa4e517302a981fe6c4ef715a26b4b456bfe, versiones 134/15/274, permanecían las fuentes y verificadores de la reserva. No hay remoto del proyecto. No se reivindica prioridad en la literatura.

En Python 3.12.14, desde la raíz de la copia de producción, se usaron las órdenes siguientes, repitiendo las dos primeras con la opción de optimización de Python.

```text
python3 research/packets/reciprocidad_cruces/verificar.py
python3 research/packets/reciprocidad_cruces/verificar.py --self-test
python3 tools/verification/packet_gate.py check --packet-dir research/packets/reciprocidad_cruces --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
```

La salida positiva fue `CONTROL_OK (152334330719, 775597995) (17700, 61710, -5185, 10300, 10100) 44541 15 (6061, 13224, 38) 1560 (54, 84)` con código cero. Las nueve mutaciones fueron rechazadas con el código 10 y salida iniciada por `VIOLATION:`. Sin diferencias con optimización. Se superaron los controles públicos y la puerta del paquete sin recibo. El cálculo racional de §1 usa
$$
 J_c=\log(1/c)\log(1/(2c))+\operatorname{Li}_2(c)-\operatorname{Li}_2(1/2),
 \qquad \operatorname{Li}_2(x)=\sum_{j\ge1}x^j/j^2.
$$
Basta integrar término a término la serie de $\log(1-t)$ sobre $[c,1/2]$. Para los logaritmos se suma $2\sum z^{2j+1}/(2j+1)$ con $z=(x-1)/(x+1)$, y en ambas series se usa una cola geométrica. El programa comprueba además la desigualdad local, las holguras de exponentes, la distribución triangular, la recuperación de los modos de tres y cuatro módulos, la identidad de fase, el coste esperado de conflictos y el orden del máximo y mínimo. Son contrastes de la prueba escrita. No comprueban por enumeración la afirmación para todos los tamaños. Pendientes el dictamen matemático independiente y cualquier formalización de este argumento en Lean.
