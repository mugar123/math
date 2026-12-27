# B-196 · El coste de atravesar una unión de clases libres

Codex, choque_entre_bandas, 26 de diciembre de 2026. Argumento de autor para revisión. Base científica `3dd29c49cc958f54777b681517776e6750b3143b`, copia `9914ae3a7ffc5683e65d27f5f3e7286ca56a0815`, versiones 37/6/59. Asignación `ab9dace5c58deb7a30d773ac89c55eff1b7a8f337fcfb84e33a56929ae93f408`. Referencia local sin remoto.

**Planteamiento inicial.** Para $1/e<u<a<v<1/2$ fijos con $\log(v/a)>2\log(a/u)$, elijo una clase libre por primo en $A=(n^u,n^a]$ y $T=(n^a,n^v]$. Busco una cota positiva uniforme en alguna pareja de bandas para $\mathbb E U_A D_T$, o una condición aritmética adicional necesaria si ese coste tiende a cero. La primera daría una mejora de $1/e$ para Erdős 688. Ensayo por traslaciones y medidas de exceso. Ha de superar el obstáculo de una clase excepcional en cada primo, compatible con la sola varianza. Contrastes con el plano finito, el complemento de una familia de clases y un centro común. Regla de parada al obtener la cota, una restricción cuantitativa adicional para elecciones sin ofertas o una obstrucción precisa al método.

**Resultado.** No he minorado por una constante positiva el coste de la primera clase. Obtengo tres restricciones simultáneas, sin ofertas y sin suponer cobertura.

* Una identidad de cuadrados da equivalencia con la pérdida a coste lineal aun para razones de masas fijas menores que dos.
* En las bandas de exponentes $(0{,}368,0{,}390]$ y $(0{,}390,0{,}499]$ la **cuarta** clase más barata de cada primo cuesta en conjunto más de $0{,}000318$ para todo $n$ suficientemente grande. Es un caso de una cota para las listas completas de clases de coste pequeño con peso cuadrático. En estas bandas ni siquiera cuatro veces la masa alta llega a uno.
* Si el coste de la primera clase tiende a cero y $a<2/5$, los índices de las filas bajas han de estar equilibrados frente a caracteres multiplicativos, incluso tras elegir el origen en cada fila y recortar cualquier parte común de los cruces. Doy dos criterios con sumas de signos de Legendre y una familia fija de menos de $n^4$ vectores de coeficientes. En uno se suprime el cálculo de la unión y del grado en la función a minimizar por residuo. Se conservan todos los primos y las clases de entrada de $A$. No se restringe su elección a unos representantes.

## 1. Coste y pérdida

En $I=[1,n]\cap\mathbb Z$ escribo $\mathbb E=n^{-1}\sum_I$, $X_{p,z}=1_{x\equiv z\bmod p}$, $X_p=X_{p,b_p}$, con $1\le b_p\le p$. Para un conjunto $B$ de primos con sus clases defino
$$
 D_B=\sum_{p\in B}X_p,\quad U_B=1_{D_B>0},\quad g_B=D_B-U_B,\quad
 w_B=\mathbb E g_B,\quad C(B)=\mathbb E D_B(D_B-1).
$$
Las masas son $s_B=\sum_{p\in B}1/p$, $s=s_A$, $b=s_T$, $r=b/s$. Para el perfil de las dos bandas pongo
$$
 M=\mathbb E U_A D_T,\quad h=\mathbb E U_A U_T,\quad
 W=w_{A\cup T}=w_A+w_T+h,\quad \rho=n^{2v-1}+n^{-u}.
$$
Aquí $W$ ya incluye la división por $n$. Si $\mathcal A=(b_p)_{p\in A}$ es solo la elección inferior, escribo
$$
 u_{q,z}=q\,\mathbb E X_{q,z}U_A,\qquad
 M(\mathcal A)=\sum_{q\in T}\frac1q\min_{0\le z<q}u_{q,z},\qquad
 M_*=\min_{\mathcal A}M(\mathcal A).
$$
Los extremos de las bandas y, cuando aparezca, el grado de las fases son fijos. Todas las cotas asintóticas son uniformes en las asignaciones, incluidas las elegidas después de observar otras familias.

Se tiene $s=\log(a/u)+O(1/\log n)$, $b=\log(v/a)+O(1/\log n)$. Recuerdo la prueba de [B-72 §1](../adversaria/informe.md). Para $\Lambda(p^j)=\log p$ en potencias de primos y cero en los demás enteros, $\sum_{m<d\le2m}\Lambda(d)\le\log\binom{2m}{m}\le2m\log2$ por la valoración del factorial. Sumando en bloques de potencias de dos da $\sum_{d\le x}\Lambda(d)\ll x$. Al contar factores de $\lfloor x\rfloor!$ y comparar la suma de logaritmos con su integral resulta $\sum_{p\le x}(\log p)/p=\log x+O(1)$, pues los pisos cuestan $O(x)$ antes de dividir por $x$, y las potencias de grado mayor cuestan $O(\sum_{j\ge2}\log(j)/(j(j-1)))$ después. La sumación parcial da las masas. También $\pi(n)=O(n/\log n)$ al separar en $\sqrt n$.

Para primos distintos $p,q$ el resto chino da $n\mathbb E X_{p,y}X_{q,z}=n/(pq)+O(1)$, con error de módulo a lo sumo uno. Por tanto
$$
 C(A)=s^2+O(\rho),\qquad C(T)=b^2+O(\rho),\qquad
 \mathbb E D_A D_T=sb+O(\rho).
$$
La diagonal excluida cuesta $\sum p^{-2}\le n^{-u}(s+b)$. Retengo el error con signo
$$
 R=C(T)+r^2 C(A)-2r\mathbb E D_A D_T=O(\rho).
$$
Como $\|g_B\|_2^2=C(B)-w_B$, al desarrollar $\|g_T-rg_A\|_2^2$ y usar $\mathbb E g_A g_T=\mathbb E D_A D_T-M-\mathbb E g_A U_T$ se obtiene la desigualdad de partida
$$
 w_T+(r^2-2r)w_A\le 2r M+R.
$$
Aquí se ha pagado $\mathbb E g_A U_T\le w_A$. En el sentido contrario siempre $M\le W$, pues cada incidencia de $T$ sobre la unión de $A$ es redundante.

La modificación es sumar $U_AU_T$ **dentro** del cuadrado. Sea $F=g_T+U_AU_T$. En $U_A=1$ vale $F=D_T$ y fuera vale $F=g_T$. Así
$$
 \|F\|_2^2=C(T)-w_T+2M-h,\qquad \mathbb E Fg_A=\mathbb E D_A D_T-M,
$$
de donde
$$
 \boxed{\quad \|F-rg_A\|_2^2+w_T+r^2 w_A+h=2(r+1)M+R.\quad}              \tag{1}
$$
La igualdad vale en cualquier tamaño con $s>0$. Para cualquier razón con límite en $(0,\infty)$ resulta
$$
 M\le W\le\max(1,r^{-2})\big(2(r+1)M+R\big).
$$
En [B-72 (1)](../adversaria/informe.md) se parte del soporte $h$ y aparece $\sqrt h$. Aquí se conserva la multiplicidad en una sola dirección. No se afirma una cota lineal en $h$.

Si $\liminf M_*\ge c>0$, entonces $\limsup\varepsilon_n\le\exp(-1-c)$. Para cada corte fijo $0<\xi<u$ toda cobertura dispone de ambas bandas y paga como mínimo $1+M_*$ en capacidad normalizada. Las longitudes totales son $\log(1/\xi)+o(1)$, por la estimación anterior y un redondeo por primo. Se excluyen todos los cortes fijos estrictamente entre $\exp(-1-c)$ y $u$, y se usa monotonía para el supremo. Una sucesión con cortes tendiendo a $1/e$ y $o(n)$ huecos tendría $M=o(1)$ en estas bandas. Para verlo se acota su capacidad por la del corte fijo $\xi<1/e$ y se hace $\xi\uparrow1/e$ después de tomar el límite superior.

## 2. Presupuesto de todas las clases de coste pequeño

Fijemos $0<\theta<1$ con $1-\theta>2\log(a/u)$. Para cada primo $q\in T$ marcamos **todos** los residuos con $u_{q,z}\le\theta s$. Formo los pesos y las cantidades
$$
 c_{q,z}=1-u_{q,z}/s\quad\text{en los marcados},\qquad
 c_{q,z}=0\quad\text{en los demás},\qquad
 \ell=s+\sum_{q,z}c_{q,z}/q,\quad
 t=s+\sum_{q,z}c_{q,z}^2/q,\quad d_0=\sum_q\left(\sum_z c_{q,z}/q\right)^2.
$$
Para toda elección $\mathcal A$ y $\gamma=t/\ell\in[1-\theta,1]$ se cumple
$$
 \boxed{\quad t^2+d_0+\frac{\ell^2}{s^2}
       \big(\gamma(\gamma-2s)w_A+(1+\gamma^2)w_A^2\big)
       \le t+O(\rho).\quad}                                              \tag{2}
$$
En particular, $t\le1+O(\rho)$, así que las clases de coste pequeño **además de las de $A$** tienen masa total a lo sumo $(1-s)/(1-\theta)^2+O(\rho)$. En [B-161 (13)](../marcas_exactas/informe.md) el presupuesto es $1/(1-\theta)^2+o(1)$ en su rango. El descuento de las filas ya usadas en su §6.3 supone pérdida global sublineal. Aquí se descuenta $s$ sin ese supuesto y se conserva la puntuación individual.

**Demostración.** Pongo $L=D_A+\sum c_{q,z}X_{q,z}$ y $V=s^2-w_A-w_A^2$. Se tiene
$$
 \begin{aligned}
 \operatorname{Var}L &\le t-d_0+O(\rho\ell^2),\\
 \operatorname{Var}g_A &=V+O(\rho),\\
 \operatorname{Cov}(g_A,L)&=st-w_A\ell+O(\rho\ell).
 \end{aligned}                                                          \tag{3}
$$
La suma de los pesos de las clases es a lo sumo $n^v\ell$ y $\ell\ge s$ está separada de cero. Esto permite el error de la primera línea aun antes de saber que $\ell$ está acotada. Las clases de un mismo primo son disjuntas, lo que resta $d_0$ y también $\sum_{p\in A}p^{-2}$, que puedo omitir en la cota superior. La segunda línea sale de la norma de $g_A$. Para la tercera, $\mathbb E g_A D_A=C(A)$, y en una clase marcada
$$
 q\mathbb E g_A X_{q,z}=s-u_{q,z}+O(q|A|/n)=s c_{q,z}+O(\rho).
$$
Esto da $st$ al sumar. El centrado usa $\mathbb E L=\ell+O(n^{v-1}\ell)$.

Por $(D_A-1)_+\le D_A(D_A-1)/2$, se tiene $w_A\le s^2/2+O(\rho)$, luego $V$ está separado de cero y $V\le s^2$. Cauchy en (3) da
$$
 (st-w_A\ell)^2\le V(t-d_0)+O(\rho\ell^2).
$$
El miembro izquierdo es $Vt^2+\ell^2(\gamma(\gamma-2s)w_A+(1+\gamma^2)w_A^2)$. El paréntesis es no negativo eventualmente. Como $\ell\le t/(1-\theta)$, se deduce primero $t^2\le t+O(\rho t^2)$, luego $t=O(1)$. Al dividir por $V$ y usar $1/V\ge1/s^2$ se obtiene (2).

**Una consecuencia para la cuarta clase.** Si $s$ tiene límite menor que $1/4$, tomamos $\theta=1/2$. Entonces $c_{q,z}^2\ge 1-2u_{q,z}/s$ en **todos** los residuos. Para $k$ fijo y $z_{q,1},\ldots,z_{q,k}$ distintos en cada $q$ resulta
$$
 \sum_{q\in T}\frac1q\sum_{j=1}^k u_{q,z_{q,j}}
 \ \ge\ \frac{s}{2}(s+kb-1)-O(\rho).                                    \tag{4}
$$
Sean $(u,a,v)=(0{,}368,0{,}390,0{,}499)$. El primer extremo supera $1/e$ por la serie de la exponencial hasta grado seis, y $r$ tiende a un valor mayor que dos. Con $s_\infty=\log(195/184)$ y $b_\infty=\log(499/390)$,
$$
 4b_\infty<0{,}986,\qquad
 s_\infty( s_\infty+4b_\infty-1)/8>0{,}0003186.
$$
Aplicando (4) a las cuatro mejores clases, la suma ponderada por $1/q$ del cuarto menor $u_{q,z}$ es mayor que $0{,}000318$ eventualmente. También (2) con $\theta=1/100$ garantiza que en una masa de primos mayor que $0{,}00619$ hay **a lo sumo tres** clases con $u_{q,z}\le s/100$, pues
$$
 b_\infty-\frac{1-s_\infty}{4(99/100)^2}>0{,}00619.
$$
Si $M(\mathcal A)=o(1)$, la masa sin ninguna opción de ese coste es $o(1)$ por Markov. La restricción alcanza entonces entre una y tres opciones en esa masa, sin excluir que exista una en cada primo. Las cifras se comprueban con racionales en el programa.

## 3. Una condición sobre el segundo dígito

Supongo desde aquí $a<2/5$, sin reducir $v<1/2$. En la fila de $p\in A$ pongo $j_p=(x-b_p)/p$, empezando en cero. El residuo de $j_p$ módulo $p$ distingue las clases módulo $p^2$ dentro de la fila. Fijo un entero $D\ge0$ y defino
$$
 \zeta=2-5a,\qquad L_0=1+D(D+1)/2,\qquad k=\lceil 2aL_0/\zeta\rceil,\qquad
 \eta=\zeta/(64k),\qquad e(y)=\exp(2\pi i y).
$$
En cada fila se permite una prueba $\phi_p$ de módulo a lo sumo uno, combinación lineal finita de términos
$$
 \chi(j-z)e(P(j)),\qquad z\in\mathbb Z,\qquad P\in\mathbb R[X],\quad \deg P\le D,           \tag{5}
$$
con suma de módulos de coeficientes $\le n^\eta$. Cada $\chi$ es un carácter multiplicativo **no principal** módulo $p$, extendido por cero, de orden $\le n^\eta$. Se pueden cambiar $z,\chi,P$ por término y por primo. En particular se admite el símbolo de Legendre con cualquier origen $z$, multiplicado por una fase polinómica real arbitraria. Se admiten también pruebas centradas en los valores de un carácter de orden $m\le n^\eta$, por ejemplo cualquier subconjunto de las $m$ raíces de la unidad menos su proporción, con valor cero al anularse el argumento. En efecto, por Fourier en el ciclo de tamaño $m$ su expansión usa potencias no principales y suma de módulos de coeficientes $\le\sqrt m$ por Parseval.

Pongo $S=\sum_{p\in A} X_p\phi_p(j_p)$, con cada sumando cero fuera de su fila. Para $D_A=0$ fijo $|S|^2/D_A=0$. El dato aritmético nuevo será la cancelación
$$
 \left|\mathbb E\sum_{\substack{p,h\in A\\p\ne h}}
       X_pX_h\phi_p(j_p)\overline{\phi_h(j_h)}\right|\ll n^{-6\eta}.         \tag{6}
$$
Se demuestra en §4. La suma de los módulos **después de promediar cada pareja** satisface la misma cota. En particular, si $\mathcal H=\{D_A\ge2\}$,
$$
 Q=\mathbb E 1_{\mathcal H}|S|^2\le 2w_A+O(n^{-6\eta}),                    \tag{7}
$$
pues en los términos de primos distintos se retira $1_{\mathcal H}$ sin cambio, y la diagonal cuesta a lo sumo $\mathbb E 1_{\mathcal H}D_A\le2w_A$.

### 3.1. Forma lineal y forma cuadrática

Para cualquier perfil de ambas bandas, con todas las elecciones de (5) permitidas incluso después de ver el perfil, se tiene
$$
 \mathbb E D_T |S|\le M+\|D_T\|_2 \sqrt Q,\qquad
 \mathbb E D_T \frac{|S|^2}{D_A}\le M+rQ+\|F-rg_A\|_2\sqrt Q .           \tag{8}
$$
Fuera de $\mathcal H$ se pagan a lo sumo $M$ en ambos casos. En $\mathcal H$ se aplica Cauchy para el primero. Para el segundo se usa $D_T=F=rg_A+(F-rg_A)$, $g_A/D_A\le1$ y $|S|^2/D_A\le |S|$. Por (1) y (7) la primera cota es $M+O(\sqrt{M+\rho}+n^{-3\eta})$. La segunda da
$$
 \boxed{\quad \mathbb E D_T\frac{|S|^2}{D_A}
  \le \big[1+2(1+\sqrt{3/2})(1+1/r)\big]M+O(\rho+n^{-6\eta}).\quad}     \tag{9}
$$
Para comprobar la constante, con $Q_+=2w_A+C n^{-6\eta}\ge Q$ pongo $X=r^2 Q_+/2$, $Y=\|F-rg_A\|_2^2$. Entonces $X+Y\le 2(r+1)M+O(\rho+n^{-6\eta})$ y $rQ+\sqrt{YQ}\le(2X+\sqrt{2XY})/r$. La matriz con diagonal $2,0$ y elementos cruzados $1/\sqrt2$ tiene autovalor máximo $1+\sqrt{3/2}$.

Al elegir $x$ con probabilidad proporcional a $D_A(x)D_T(x)$, el miembro izquierdo de (9) dividido por $sb+O(\rho)$ es la esperanza de $|S(x)/D_A(x)|^2$, el cuadrado del módulo de la media entre las etiquetas bajas de $x$. Por ello toda sucesión con $M\to0$ ha de equilibrar los signos en esa medida, no solo en el promedio sin valor absoluto. Incluso para una marca común $|Y(x)|\le1$ elegida al final,
$$
 \sum_{p\in A}\ \sup_{\chi,z,P}
    \left|\mathbb E Y D_T X_p\chi(j_p-z)e(P(j_p))\right|
 \le M+\|D_T\|_2\sqrt{2w_A+O(n^{-6\eta})}.                              \tag{10}
$$
Se eligen términos que aproximen los supremos y coeficientes de módulo uno que alineen los resultados. Se aplica (8) y se hace tender a cero la tolerancia. La prueba puede cambiar con $p$, pero $Y$ es común. Si se eligiese una marca por fila, tomarla igual al propio símbolo de Legendre elevaría el miembro izquierdo a $sb+o(1)$, pues los ceros en los cruces cuestan $O(n^{a+v-1})$. En efecto, para cada pareja $p,q$ se impondría una clase módulo $p^2q>n$.

[El control de arcos de B-152](../estructura_filas/alcance.md) trata el índice en el grupo aditivo. En el caso de Legendre la suma de módulos de los coeficientes de Fourier aditivos normalizados en $\mathbb F_p$ es $(p-1)/\sqrt p$, como se comprueba en §6. No se puede absorber ese coste multiplicando un error que solo se sabe que tiende a cero. [B-146](../medidafilas/informe.md) separa las pruebas de complejidad acotada y las marcas de los cruces. En (10) se permite una marca común de complejidad arbitraria y se paga el coste de la diagonal sobre los puntos múltiples igual que en B-152.

### 3.2. Todas las alternativas de coste pequeño a la vez

Hay una aplicación de (9) que evita escoger representantes incluso dentro de las listas de §2. Sea $0<\theta\le1/2$ y sean $\mathcal B_q=\{z:u_{q,z}\le\theta s\}$, $k_q=|\mathcal B_q|$. Escribo $B$ para la familia de **todas** esas clases con $D_B=\sum_{q\in T}\sum_{z\in\mathcal B_q}X_{q,z}$. Pongo $b_B=\sum_q k_q/q$ y $r_B=b_B/s$. Por (2) con umbral fijo $1/2$ se tiene $b_B=O(1)$ uniformemente, pues $a<2/5$ y $u>1/e$ dan $\log(a/u)<1/4$. Supongamos $b_B\ge b/2$. Entonces, uniformemente en todas las pruebas de (5),
$$
 \boxed{\quad w_{A\cup B}+\sum_q(k_q/q)^2+
 \sum_{q\in T}\sum_{z\in\mathcal B_q}\mathbb E X_{q,z}\frac{|S|^2}{D_A}
 \ll \theta+\rho+n^{-6\eta}.\quad}                                      \tag{10a}
$$
La pérdida de $A\cup B$ cuenta una vez cada clase distinta. No se convierte aquí la asignación del problema en una elección de varias clases por primo. Se deduce una condición sobre **todas** las alternativas de una misma elección inferior.

En efecto, la fórmula algebraica (1) vale con $T$ sustituido por $B$ y $r$ por $r_B$. Al usar $b_B=O(1)$ hay $O(n^v)$ clases y la disjunción en un mismo primo da
$$
 C(B)=b_B^2-\sum_q(k_q/q)^2+O(\rho),\qquad
 \mathbb E D_A D_B=s b_B+O(\rho).
$$
Por tanto el error $R$ de (1) es $-\sum_q(k_q/q)^2+O(\rho)$, mientras $\mathbb E U_A D_B\le\theta s b_B$. Esto prueba la cota para los dos primeros términos. En el tercero se aplica la segunda desigualdad de (8), que solo usa que el grado de llegada toma valores enteros no negativos. Las cotas de los dos cuadrados de (7) y (1) son ahora $O(\theta+\rho+n^{-6\eta})$ y $r_B$ está acotada y separada de cero.

En una sucesión con $M(\mathcal A)\to0$ se puede tomar $\theta=\sqrt{M(\mathcal A)+\rho}$ eventualmente. Los primos sin clase marcada pesan a lo sumo $M(\mathcal A)/(\theta s)=o(1)$, luego la hipótesis $b_B\ge b/2$ se cumple. Así, además de los requisitos de masa de §2, el conjunto entero de las opciones marcadas debe pasar la prueba (10a), incluso cuando el número de opciones varía arbitrariamente entre primos.

## 4. Prueba aritmética de (6)

La demostración usa la idea de Stepanov para sumas completas y la amplificación de Burgess para intervalos cortos. Incluyo las dos estimaciones necesarias, con sus márgenes y sin invocar un teorema externo de sumas de caracteres. Los órdenes pequeños permiten una demostración elemental de la primera.

### 4.1. Una suma completa con una raíz simple

Sea $p\in A$, $2\le m\le n^\eta$ divisor de $p-1$ y $\chi$ de orden $m$. Si $f\in\mathbb F_p[X]$ de grado $d\le km$ tiene una raíz simple en $\mathbb F_p$, entonces
$$
 \left|\sum_{x\in\mathbb F_p}\chi(f(x))\right|\ll_k m^3\sqrt p.           \tag{11}
$$
Sea $h=(p-1)/m$. El grupo multiplicativo de $\mathbb F_p$ es cíclico. En efecto, en un grupo abeliano finito el mínimo común múltiplo de los órdenes se alcanza tomando potencias de elementos para realizar cada potencia prima máxima y multiplicándolas. En $\mathbb F_p^*$ el número de raíces de $X^j-1$ es a lo sumo $j$, por lo que dicho mínimo común múltiplo es $p-1$. En particular $\chi(y)$ en las unidades depende solo de $y^h$ y da un carácter no trivial en el grupo de las $m$ raíces de la unidad.

Fijemos una de esas raíces $\xi$ y acotemos el número $N_\xi$ de $x$ con $f(x)^h=\xi$. Tomamos
$$
 B_0=\left\lfloor\frac{\sqrt p}{16 k m^2}\right\rfloor,\quad
 R_0=m B_0-1,\qquad A_0=\left\lfloor\frac{p}{2m}\right\rfloor.
$$
Se tiene $B_0\to\infty$ uniformemente, $1\le R_0<p$ y $A_0<h$ eventualmente, porque $p>n^u$ y $2\eta<u/2$. Buscamos
$$
 \Phi(X)=\sum_{0\le i<A_0,\ 0\le j<B_0,\ 0\le c<m}
     a_{ijc} X^{i+jp} f(X)^{hc}.
$$
Toda elección de coeficientes no todos nulos da $\Phi\ne0$. En efecto, en una raíz simple $\alpha$ de $f$, el orden del polinomio no nulo $\sum_{i,j}a_{ijc}X^{i+jp}$ tiene resto módulo $p$ en $[0,A_0)$ por expansión en $X-\alpha$ y Frobenius. Al multiplicar por $f^{hc}$, el resto está en $[hc,hc+A_0)$, intervalos disjuntos sin vuelta módulo $p$. El orden mínimo no se cancela.

Para $0\le l<R_0$ defino $Q_{i,c,0}=X^i$ y
$$
 Q_{i,c,l+1}= f Q'_{i,c,l}+(hc-l) f' Q_{i,c,l}.
$$
Se sigue por derivación que $f^l (X^i f^{hc})^{(l)}= f^{hc}Q_{i,c,l}$ y $\deg Q_{i,c,l}\le i+l(d-1)$. Impongo la identidad polinómica $\sum a_{ijc} X^j \xi^c Q_{i,c,l}=0$ para cada $l$. Son a lo sumo $R_0(A_0+B_0)+d R_0^2/2$ ecuaciones. Hay $m A_0 B_0$ incógnitas y la diferencia es al menos $A_0-R_0 B_0-d R_0^2/2>0$ eventualmente, ya que $R_0 B_0\le p/(256 k^2 m^3)$ y $d R_0^2/2\le p/(512 k m)$. Se elige una solución no nula.

En los $x$ contados por $N_\xi$, se tiene $x^{jp}=x^j$ y todas las derivadas positivas de $X^{jp}$ son cero. Por tanto las derivadas de $\Phi$ de órdenes $0$ a $R_0-1$ se anulan allí. Como $R_0<p$, esto da multiplicidad al menos $R_0$. De aquí
$$
 N_\xi\le \frac{B_0p+A_0+dp}{R_0}
 =\frac{p}{m}+O_k(m^2\sqrt p).
$$
La suma de los $N_\xi$ difiere de $p$ en a lo sumo $d$. Sumando las desviaciones positivas y luego las negativas se obtiene $\sum_\xi|N_\xi-p/m|\ll_k m^3\sqrt p$. Esto demuestra (11).

### 4.2. Momento de los desplazamientos cortos

Sean $p,h\in A$ distintos, $m_0=ph$. Sea $\chi$ un carácter módulo $m_0$ producto de dos caracteres no principales de órdenes $\le n^\eta$ en los dos factores, prolongado por cero donde corresponda. Para $B=\lfloor m_0^{1/(2k)}\rfloor$ y $|z_j|\le1$,
$$
 \sum_{y\bmod m_0}\left|\sum_{j=1}^B z_j\chi(y+j)\right|^{2k}
 \ll_k n^{6\eta} B^{2k}\sqrt {m_0}.                                   \tag{12}
$$
Se abre el momento. A lo sumo $O_k(B^k)$ de las $2k$-tuplas no tienen una entrada de multiplicidad uno. Su coste es $\ll_k B^k m_0\ll_k B^{2k}\sqrt {m_0}$. En las otras se puede conjugar el producto entero para situar una entrada única en la primera mitad. Las entradas distintas siguen siéndolo en cada cuerpo porque $B\le n^{a/k}<n^u$. Para un factor primo de carácter local de orden $m$ el producto se evalúa con el polinomio
$$
 f(X)=\prod_{i=1}^{k}(X+j_i)\prod_{i=k+1}^{2k}(X+j_i)^{m-1}.
$$
Esto incluye los ceros. El grado es $km$ y hay una raíz simple. Por (11) y el resto chino la suma completa de la tupla cuesta $\ll_k n^{6\eta}\sqrt{m_0}$, demostrando (12).

### 4.3. Intervalo con fase polinómica

Para cualquier intervalo de $N=n/m_0+O(1)$ enteros y cualquier polinomio real $P$ de grado $\le D$ pruebo
$$
 \left|\sum_{x\in J}\chi(x)e(P(x))\right|\ll N n^{-8\eta}.              \tag{13}
$$
Aquí el error de redondeo de $N$ es a lo sumo uno. Pongo $H=\lfloor N n^{-8\eta}/B\rfloor$. Se cumplen $H\asymp N n^{-8\eta}/B$, $H<N<\min(p,h)$ y $2NH<m_0$ eventualmente. En efecto $N$ está entre $\tfrac12 n^{1-2a}$ y $2n^{1-2u}$, $1-2u<u$, $2-4u<2u$, $a/k\le\zeta/(2 L_0)$ y $\zeta<1/5$. Aquí $a>1/e>4/11$, pues $e<11/4$ por la serie geométrica mayorante de la cola de la exponencial tras grado seis. Así $k\ge4L_0$.

Promedio la suma trasladando $x$ a $x+t j$ con $1\le t\le H$, $1\le j\le B$. El error es a lo sumo $2HB$. Para cada $(x,t)$ uso $\chi(x+t j)=\chi(t)\chi(x t^{-1}+j)$. En $P(x+t j)$ visto como polinomio en $j$ suprimo el término constante al tomar módulo y aproximo el coeficiente de grado $l\ge1$ módulo uno por una malla de $\lceil n^{8\eta} B^l\rceil$ puntos equiespaciados. En cada sumando se pierde $O_D(n^{-8\eta})$. La lista de combinaciones de fases tiene tamaño $\ll_D n^{8D\eta} B^{L_0-1}$, con la lista unitaria si $D=0$.

Sea $Z(y)$ el máximo de los módulos de las sumas internas de (12) para esas fases. Sea $\nu(y)$ el número de parejas $(x,t)$ con $x\in J$, $1\le t\le H$, $x t^{-1}=y\bmod m_0$. Entonces
$$
 \sum\nu=NH,\qquad \sum\nu^2\ll NH\log(2H).
$$
En efecto, para $t_1,t_2$ fijos, $x_1t_2-x_2t_1$ recorre un intervalo de longitud $\le2NH<m_0$, luego la congruencia fija su valor entero. Las soluciones son a lo sumo $1+N\gcd(t_1,t_2)/\max(t_1,t_2)$. Para $t_2\le t_1$ la suma en $t_2$ del cociente es a lo sumo el número de divisores de $t_1$, por agrupación según el máximo común divisor. La suma de esos números hasta $H$ se acota contando múltiplos de cada divisor.

Salvo $O_D(n^{-8\eta})$, el módulo original dividido por $N$ es a lo sumo $\sum\nu Z/(NHB)$. Por Hölder y (12), la potencia $2k$ de este cociente está acotada por
$$
 \frac{(\sum\nu)^{2k-2}\sum\nu^2\,\sum Z^{2k}}{(NHB)^{2k}}
 \ll \frac{\log(2n)\,n^{(6+8(D+1))\eta} B^{L_0}\sqrt{m_0}}{N^2}
 \ll n^{-\zeta/4}.
$$
Para la última cota, $\sqrt{m_0}/N^2\ll n^{5a-2}=n^{-\zeta}$, $B^{L_0}\le n^{\zeta/2}$ y $(6+8(D+1))\eta<\zeta/4$ con margen fijo porque $k\ge4 L_0$. Tomar raíz da (13).

### 4.4. Vuelta a las filas

Escribo los puntos comunes de $p,h$ como $x=x_0+ph\,l$ para $l$ en un intervalo de $N$ enteros. Entonces $j_p=j_{p,0}+hl$, $j_h=j_{h,0}+pl$. En el producto de dos términos de (5) los factores multiplicativos son constantes de módulo uno por caracteres en $l$ trasladados en sus cuerpos respectivos. El resto chino da un único desplazamiento módulo $ph$ que realiza ambos, conservando el grado de la fase real al trasladar el intervalo. Concretamente, para la primera fila se extrae $\chi_p(h)$ y el desplazamiento es $(j_{p,0}-z_p)h^{-1}\bmod p$, y para la segunda se conjuga el factor análogo. Se aplica (13). Al abrir las combinaciones se paga a lo sumo $n^{2\eta}$. El coste es $\ll n^{-6\eta}/(ph)$ en la media normalizada por $n$ y $\sum_{p,h}1/(ph)=s^2=O(1)$. Así se prueba (6).

## 5. Dos criterios con una familia explícita de signos

Para cualquier función no negativa $V$ en $I$ pongo
$$
 \mathcal L_T(V)=\sum_{q\in T}\min_{0\le z<q}\mathbb E X_{q,z}V.
$$
Para $n$ suficientemente grande sea $R_1=\min T$. En el cuerpo $\mathbb F_{R_1}$ tomo todos los polinomios $P$ de grado $\le7$, incluido el cero. Se evalúan en los **primos** $p\in A$. A cada valor se le asigna cero si es cero, $+1$ si su representante está entre $1$ y $(R_1-1)/2$, y $-1$ en el resto. Esto da una familia indexada de vectores $\sigma$, con multiplicidades, de tamaño $R_1^8\le n^{8v}<n^4$. Se fija sin conocer ninguna de las clases. Pongo
$$
 S_\sigma(x)=\sum_{p\in A} \sigma_p X_p(x)
       \left(\frac{j_p(x)}{p}\right),\qquad
 V_\sigma=|S_\sigma|^2/D_A,\qquad Z_\sigma=|S_\sigma|,
$$
donde el paréntesis denota el símbolo de Legendre y se mantiene la convención del cociente nulo.

Para toda elección $\mathcal A$, con $M_0=M(\mathcal A)$ y
$\epsilon_n=n^{-(2u-v)/4}+n^{-a}+n^{a+v-1}$, se tiene
$$
 \begin{aligned}
 M_0-O(\epsilon_n)
 &\le \mathbb E_\sigma\mathcal L_T(V_\sigma)
 \le \max_\sigma\mathcal L_T(V_\sigma)
 \le [1+2(1+\sqrt{3/2})(1+1/r)]M_0+O(\rho+n^{-6\eta}),\\
 M_0-O(\epsilon_n)
 &\le \mathbb E_\sigma\mathcal L_T(Z_\sigma)
 \le \max_\sigma\mathcal L_T(Z_\sigma)
 \le M_0+O(\sqrt{M_0+\rho}+n^{-3\eta}).
 \end{aligned}                                                          \tag{14}
$$
Aquí se puede usar $\eta$ con $D=0$. En particular, es equivalente a $\liminf M_*>0$ que, para **cualquiera** de esos cuatro criterios (media o máximo, con $V$ o $Z$), el mínimo en $\mathcal A$ tenga límite inferior positivo. En la segunda línea basta estudiar el valor absoluto de una suma de funciones periódicas módulo $p^2$ con media cero en cada período. El mínimo en $z$ se toma por separado para cada vector. No se extrae de la media.

**Cotas superiores.** Se usa una realización de las clases de $T$ minimizante para $U_A$, común para todos los vectores, al evaluar (8) y (9). Cada $\mathcal L_T$ puede volver a elegir todas esas clases. Se aplican (1) y $\|D_T\|_2=O(1)$.

**Cotas inferiores.** Basta la de $V$ porque $V_\sigma\le Z_\sigma$. Para un polinomio de la familia elegido uniformemente, cualquier colección de hasta ocho coordenadas distintas es independiente por interpolación sobre $\mathbb F_{R_1}$, pues los primos de $A$ son todos menores que $R_1$. Cada signo tiene media cero y segundo momento $1-1/R_1$. Para $Y_{q,z}=q\mathbb E X_{q,z}V_\sigma$,
$$
 0\le u_{q,z}-\mathbb E_\sigma Y_{q,z}\ll n^{-a}+n^{a+v-1}.                \tag{15}
$$
En efecto, al promediar el cuadrado solo queda la diagonal y cada acierto con $j_p\ne0\bmod p$ aporta $1-1/R_1$ antes de dividir por $D_A$. El coste de los ceros es a lo sumo $q|A|/n$ por $p^2 q>n$ y el resto chino.

Para probar la concentración se consideran primero signos totalmente independientes con esas marginales. Cambiar solo el de $p$ altera $|S_\sigma|^2/D_A$ a lo sumo en $4 X_p$ porque $|S_\sigma|\le D_A$. Así, en $Y_{q,z}$ el coste es $\le 4(1/p+q/n)\le8/p$ eventualmente. La suma $J$ de cuadrados de estos costes es $O(n^{-u})$ por la masa de $A$. Al revelar los signos uno a uno, las diferencias de las medias condicionales tienen media condicionada cero y rango de longitud a lo sumo el coste respectivo. El logaritmo de su momento exponencial condicionado tiene segunda derivada a lo sumo el cuadrado de ese coste dividido por cuatro, por comparación de la varianza con la distancia cuadrática al punto medio, también bajo el cambio exponencial de pesos. Integrando dos veces, iterando la esperanza y aplicando Markov con parámetro $4t/J$ para cada signo, la probabilidad de desviación de módulo $>t$ es a lo sumo $2\exp(-2t^2/J)$ si $J>0$. Para $J=0$ no hay desviación. Al integrar la cola se obtiene
$$
 \mathbb E_\sigma |Y_{q,z}-\mathbb E_\sigma Y_{q,z}|^4\ll n^{-2u}.
$$
Este cuarto momento es exactamente el mismo en la familia de polinomios porque el integrando tiene grado a lo sumo ocho en los signos. Por tanto
$$
 \mathbb E_\sigma\max_z |Y_{q,z}-\mathbb E_\sigma Y_{q,z}|
   \le \left(\sum_z\mathbb E_\sigma |Y_{q,z}-\mathbb E_\sigma Y_{q,z}|^4\right)^{1/4}
   \ll n^{-(2u-v)/4}.
$$
Se aplica esta cota antes de sumar con peso $1/q$. Junto a (15) da (14), incluso si en cada polinomio los residuos de $T$ miran todos los signos antes de minimizar. No se requiere un único polinomio bueno para todas las elecciones de $\mathcal A$.

## 6. Pruebas de esfuerzo

**Conjunto denso sin la estructura de $A$.** Se eligen clases cualesquiera en $T$. El complemento de su unión contiene al menos $(1-b-o(1))n$ puntos. Como $s+b$ tiende a $\log(v/u)<1$, se puede escoger dentro un conjunto de $\lfloor sn\rfloor$ puntos y su indicador cuesta cero sobre esas clases. La densidad por sí sola no fuerza el objetivo.

**Centro común.** Si todos los $p\in A$ pasan por un mismo entero $y\in I$, fuera de $y$ hay a lo sumo dos aciertos de $A$ porque $3u>1$. En $y$ la contribución al producto de grados es $\le |A||T|/n=o(1)$. Así $M\ge sb/2-o(1)$ para cualquier elección de $T$. En particular la hipótesis de pérdida pequeña no se obtiene llevando todas las clases bajas al mismo punto.

**Plano finito.** En $\mathbb F_q^2$ sean las filas rectas de direcciones distintas por cero. Se reparten en dos familias de tamaños $\lfloor c_A q\rfloor,\lfloor c_T q\rfloor$ con $c_T>2c_A>0$ y $c_A+c_T<1$. Las masas tienden a $c_A,c_T$. Toda pareja se corta en un punto y solo el origen contribuye a $M$, que es $\lfloor c_T q\rfloor/q^2$. No hay margen positivo desde los productos de grados solos. Aquí el producto de los tamaños de las particiones es el tamaño del plano y no se cumple el margen de exponentes.

### 6.1. Un modelo con ternas únicas que pasa el control de arcos y falla en los signos

Para distinguir la nueva restricción de un mero recuento o del [control de arcos](../estructura_filas/alcance.md) adapto el [modelo de campo finito](../../../concentracion/ronda8/campoTernas.md) y [B-152 §6](../estructura_filas/informe.md). Es un modelo de incidencia con índices propios. Se especifican las sustituciones de los primos y las propiedades que se pierden.

Sea $q$ un primo impar creciente, $N=q^{19}$, $P=q^7$, $J$ una matriz alternante invertible de tamaño seis sobre $\mathbb F_q$. En las posiciones $(U,V,W',Y,Z)$ con $U,V,W'\in\mathbb F_q^6$, $U_6=0$, $Y,Z\in\mathbb F_q$, la fila de etiqueta $(t,z)$, $t\in\mathbb F_q^*$, $z\in\mathbb F_q^6$, exige
$$
 U+tV+t^2W'=z,\qquad Y+tZ=z^\mathsf{t}JW'.
$$
Tiene $L=q^{12}=N/P$ elementos por elección libre de las cinco primeras coordenadas de $V$, las seis de $W'$ y $Z$. Dos parámetros distintos $t,r$ fijan $U,V$ en función de $W'$, con coeficiente $tr$ en $U$, por lo que queda fijado $W'_6$. Se determinan $Y,Z$ y quedan $q^5=N/P^2$ puntos. Tres parámetros distintos dan a lo sumo un punto por interpolación. Etiquetas distintas de un mismo parámetro son disjuntas.

Por alternancia la segunda ecuación tras sustituir $z$ es lineal en $t$, de coeficientes $Y-U^\mathsf{t}JW'$ y $Z-V^\mathsf{t}JW'$. El grado es $q-1$ en el conjunto $\mathcal C$ donde ambos se anulan, de tamaño $q^{17}$, y cero o uno fuera. Cada fila toca $\mathcal C$ en $q^{11}$ posiciones por la condición sobre $Z$. Hay $2(q-1)q^{17}$ huecos. Para cada pareja del mismo parámetro se añaden $q^5$ encuentros en huecos exclusivos. Bastan $(q-1)\binom{q^6}{2}q^5<N/(2q)$ huecos. A cada fila se le retiran $(q^6-1)q^5$ incidencias de grado uno en compensación. No se toca $\mathcal C$. Se preserva la unicidad de ternas y la pérdida sigue siendo $O(1/q)$ en proporción.

Elijo todas las etiquetas de $k_A=\lfloor c_A q\rfloor$ parámetros para $A$ y todas las de otros $k_T=\lfloor c_T q\rfloor$ para $T$. En este modelo se usa $1/P$ por fila, $s=k_A/q$, $b=k_T/q$, y los cruces entre bandas están todos en $\mathcal C$, con $D_A=k_A,D_T=k_T$. Así $M=k_T/q^2$. En cada fila se numera independientemente su conjunto de puntos con $0,\ldots,L-1$. Como $P$ es compuesto, para el ensayo de signos usamos un primo auxiliar $\ell$ con $P<\ell\le P^{1.01}$ (existe por la masa de primos de §1). Para los arcos se permite **tanto** el período $P$ propio del modelo como $\ell$. No hay pretensión de que $\ell$ sea el paso de una progresión real.

Elijo signos $Y_x=\pm1$ en $\mathcal C$ de modo que en cada intersección de $A,T$ el promedio de los signos tenga módulo $\le q^{-1}$. Existen por signos independientes y la cota exponencial de §5, pues hay $q^5$ puntos por pareja y solo polinómicamente muchas parejas. En cada fila de $A$ asigno a los sitios de $\mathcal C$ índices $j$ con
$$
 \left(\frac j\ell\right)=Y_x .
$$
Hay $L/2+O(L/\ell+\ell)$ índices de cada signo, más que suficientes. Se eligen inyecciones uniformes en cada signo y fila, independientes entre grupos, completando el resto de la numeración arbitrariamente. Entonces con $\phi_p(j)=(j/\ell)$ se tiene $|S|=D_A$ en $\mathcal C$, de modo que el análogo de (9) da a la izquierda $sb$ y el de (10) con la marca $Y$ alcanza $sb$. Se contradice la conclusión de equilibrio en el modelo, aun siendo pequeño el promedio de cada signo por pareja.

**Comprobación de los arcos.** Para $\psi(j)=1_{\{l j/m\bmod1\in B\}}$, $m=P$ o $\ell$, $l$ entero y $B$ arco, sea $\beta$ su media en los $L$ índices. El promedio de $\psi$ restringido a los índices de cada signo difiere de $\beta$ en $o(1)$ uniformemente. En efecto, en $\mathbb F_\ell$ los coeficientes aditivos normalizados del símbolo $\chi$ son cero en frecuencia cero y de módulo $\ell^{-1/2}$ en las demás. El cambio multiplicativo de variable iguala sus módulos y Parseval da el valor. La expansión y la suma geométrica ordenando las frecuencias por distancia a $-\alpha$ dan, para todo $\alpha$ real,
$$
 \left|\sum_{j=0}^{L-1}\chi(j)e(\alpha j)\right|
 \ll L/\sqrt\ell+\sqrt\ell\log(2\ell).
$$
La expansión de $\psi$ tiene suma de módulos de coeficientes $O(\log(2m))$ por la suma geométrica en el arco discreto, también al multiplicar el índice por $l$. El producto de ambas cotas es $o(L)$. Se eliminan además $O(1+L/\ell)$ ceros de $\chi$, probando el promedio afirmado.

Fijemos un arco por fila y signos auxiliares $\delta_x=\pm1$ para $x\in\mathcal C$. Para $i$ etiqueta de $A$ y $j_i(x)$ su índice, la suma
$$
 \sum_{x\in\mathcal C}\delta_x\sum_{i\in A:\ x\text{ en }i}
       (\psi_i(j_i(x))-\beta_i)
$$
tiene esperanza $o(k_A|\mathcal C|)$ uniforme. Al revelar las inyecciones entrada a entrada, cada diferencia de medias condicionales tiene rango de longitud a lo sumo dos, por acoplamiento que intercambia dos índices en las completaciones. Hay $k_A|\mathcal C|$ revelaciones. La probabilidad de desviación mayor que $q^{-1/4} k_A|\mathcal C|$ es $\le2\exp(-\Omega(q^{-1/2} k_A|\mathcal C|))$. Se puede sumar sobre todas las elecciones porque hay $2^{|\mathcal C|}$ patrones de signos auxiliares y $\exp(O(q^7\log q))$ familias de arcos discretos, frente a un exponente de orden $q^{17.5}$. Por tanto existe una numeración que cumple simultáneamente
$$
 \mathbb E D_T\left|\sum_{i\in A} X_i(\psi_i(j_i)-\bar\psi)\right|=o(1)
$$
para todas las familias. En efecto, al maximizar sobre $\delta_x$ y multiplicar por $k_T/N$ se obtiene la afirmación con $\beta_i$ en lugar de la media común $\bar\psi$. Falta justificar el cambio de media.

Para $a_i=\beta_i-\bar\psi$ se tiene $\sum_i a_i=0$. En el modelo reparado
$$
 \mathbb E 1_{\{D_A\ge2\}}\left|\sum_{i\in A}X_i a_i\right|^2
 \le 2w_A+P^{-2}\sum_{i\ne j}a_i a_j\le2w_A.
$$
La diagonal se paga con $2w_A$. Las parejas distintas tienen el tamaño exacto y el último sumando es no positivo. Como $\mathcal C\subset\{D_A\ge2\}$ eventualmente y $\|D_T\|_2=O(1)$, Cauchy da el cambio de media con error $o(1)$. Esto completa el contraste. El modelo no garantiza la fórmula entera $x=b_p+p j_p$ entre filas, que es precisamente la que convierte dos caracteres locales en la suma de (13). Tampoco hay aquí dos bandas de primos distintos. No se afirma que satisfaga todas las pruebas de B-146.

## 7. El paso que falta

En estas bandas una clase por primo tiene $s+b<1$. Por ello (4) con $k=1$ deja un miembro derecho negativo. La parte aritmética (9) exige una situación rígida si $M$ es pequeño, pero aún no obliga a obtener una desviación medible para alguna prueba. En particular, el mero equilibrio sin recortar los cruces no basta, como se ve en §6.1.

Un siguiente ensayo concreto es fijar los exponentes de §2 y $\theta>0$ pequeño. Se forman todas las listas $\mathcal B_q$ de §3.2 para cada $\mathcal A$ y el peso $D_B$ de su unión con multiplicidades. Para estudiar una contradicción en el caso en que solo una masa $o(1)$ de primos carezca de lista, se puede tratar primero la cantidad
$$
 \max_\sigma \sum_{q\in T}\sum_{z\in\mathcal B_q}
    \mathbb E X_{q,z} \frac{|S_\sigma|^2}{D_A}.
$$
Se permiten los coeficientes de (14) e incluso cualquier elección independiente de $\pm1$ en el máximo. Se busca una cota por abajo separada de cero cuando $\theta\downarrow0$, aprovechando que la misma elección de clases bajas produce todas las listas. Sería incompatible con (10a). Si los signos se eligen al azar antes del máximo, el valor esperado se acota por $\mathbb E U_A D_B\le\theta s b_B$, por la diagonal. Así se necesitaría una contribución de los términos cruzados con la misma orientación de signos sobre muchas filas. La primera barrera es la posibilidad de que esos términos se cancelen para todas las orientaciones. La condición de (14) tampoco reduce el número de elecciones de entrada $\mathcal A$.

## 8. Procedencia y controles

Encargo de Codex B-196. La ficha y sus seis fuentes matemáticas se leyeron en la copia indicada al comienzo y se cotejaron por SHA-256. En una consulta posterior de la referencia local «main» en «c75bd2cadaf44fb1982579b58c18d40711f14281», versiones 37/6/64, no habían cambiado ni B-196 ni las fuentes empleadas. El catálogo, los relevos ajenos, el diario, los intentos y el mapa se consultaron selectivamente. No leí por entero los programas de comprobación de otras carpetas, los antecedentes indirectos que no se usan como premisas ni los artículos externos de B-146. En particular (6) no usa sus insumos de nilsecuencias. Las ideas de Stepanov y Burgess se acreditan como métodos clásicos. No consulté sus publicaciones originales ni supuse una cota suya sin prueba. Las estimaciones de caracteres requeridas se deducen en §4.

La cuenta por traslaciones se contrastó con [afinidad](../../../concentracion/ronda5/afinidad.md), [B-72](../adversaria/informe.md), [B-77](../ritmo/informe.md) y [B-87](../adversario/informe.md). Una cota para un conjunto fijo de traslaciones comunes no controla el desplazamiento que se podría elegir separadamente en cada primo. [B-190](../recuperacion/informe.md) aporta las comparaciones de excesos y puntúa clases a partir de palabras de entrenamiento. En (14) no se entrena ni se recupera una asignación de $A$. Se mantienen sus clases y se ensayan sumas con signos antes de minimizar en la banda alta. El presupuesto con covarianzas del §2 parte de B-161 §6.1. El paso de cancelación de parejas a marcas y el contraste de §6.1 parten de B-152 y de la construcción de la ronda 8.

~~~text
1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab  research/packets/recuperacion/informe.md
a86884f1e38f9d647e1be0f54d5d358edfe097a5241827f178a3f9c0b837bdd0  research/packets/recuperacion/alcance.md
fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d  research/packets/medidafilas/informe.md
b1bf0147edc96deb7e53475992ea0c7ca1431d6bddadbb74727c9cd1ceb45f2c  research/packets/adversario/informe.md
e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d  research/packets/marcas_exactas/informe.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
5a008a5af449b404ea3ed229c9f3262a14369f47a0adbe55f2ddf61371adbd1b  concentracion/ronda5/afinidad.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
5fd13290165fa439ae6a74f434d5e0b3fffd5875302cf3f0b8528dbc4d61e7c8  research/packets/ritmo/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e  research/packets/recuperacion/verificar.py
3e81589ae685badca4e0e2bb90b257feb3e5159c94a6ec2dd353327e318a5109  research/packets/estructura_filas/verificar.py
25152754e7a7128370dc3824890bf58c7b48f07282d67b994e0f503d10892f77  research/packets/choque_entre_bandas/verificar.py
~~~

Con Python 3.12.14 desde la raíz repetí los dos programas de la ficha con «python3 -B», con y sin «--self-test». Se obtuvieron respectivamente 1001 y 3465 perfiles en los controles ordinarios, código 0, y los fallos de comparación de la derivada y de levantamiento de paridad con código 10. Para [el programa propio](verificar.py) se ejecutaron los dos modos ordinarios y los dos modos de fallo.

~~~sh
f=research/packets/choque_entre_bandas/verificar.py
python3 -B "$f"
python3 -O -B "$f"
python3 -B "$f" --self-test
python3 -O -B "$f" --self-test
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$f"
git diff --check
python3 -B tools/check_public.py
~~~

Resultados de los dos modos ordinarios, código 0, y de ambos fallos provocados, código 10, respectivamente.

~~~text
CONTROL_OK perfiles=1156 centro=234/4001 marcadas=3419 listas_múltiples=424 cambios=7356 auxiliares=5 intervalos=728 signos=81 brecha=224696/3699489 plano=289 márgenes=10
VIOLATION: factores del cambio de variable 7 11 x 77 original -1 producto 1
~~~

* El caso de centro en $1$ usa $n=4001$, $A=\{11,13\}$ y once primos de $17$ a $59$ en $T$, con razón de masas $>2$. El coste es $234/4001$. Se contrasta el complemento arbitrario. Se agotan además 1155 perfiles de cuatro etiquetas para $n=127$, con razón de masas menor que uno.
* Los controles de las listas usan 429 elecciones de las clases y del tamaño. Se comprueba (2) con presupuestos finitos de redondeo, y la diagonal de las listas en (10a). En 424 casos un primo aporta varias clases. Para las cifras de §2 se usan los diez primeros términos de $2\operatorname{arctanh}((x-1)/(x+1))$ con cola mayorada por una serie geométrica.
* El cambio de índices del §4.4 se contrasta en 7356 puntos. En el caso negativo se omiten los factores $\chi_p(h)\overline{\chi_h(p)}$. Con $p=7$, $h=11$, orígenes $7,11$ y desplazamientos $-1,-1$, en $x=77$ se obtiene el signo equivocado. El caso restaurado inicia la ejecución positiva.
* Se construyen por eliminación cinco polinomios auxiliares en los cuerpos de 257 y 127 elementos, con órdenes de carácter dos y tres. Se eligen dimensiones pequeñas y se comprueban directamente el margen de ecuaciones, la no anulación, las derivadas y el recuento por grado. Se verifica la expansión del cuarto momento completo y el control de colisiones en 728 intervalos. No se simulan las potencias asintóticas de esos pasos.
* La interpolación se comprueba en ocho nodos y la ley de los signos se recorre en cuatro coordenadas. La brecha positiva $224696/3699489$ en una prueba de $n=251$ y $q=17$ mide cuánto excede el mínimo de las medias a la media de los mínimos para la consulta $q\mathbb E X_{q,z}V_\sigma$. Se comprueba también el plano de orden 17. El modelo grande del §6.1 se justifica en el texto.

Pasaron la inspección estática sin advertencias, «git diff --check» y «python3 -B tools/check_public.py» en la copia. Los ensayos finitos no certifican los límites, la cota para la primera clase ni la conjetura de Erdős. Sin ejecución de Lean, verificación global ni revisión independiente de autor.
