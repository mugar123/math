# C-23 · Una criba de orden correcto para clases con un centro exterior lejano

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Resultado

Sea $\theta=21/40$, $n$ entero grande y $L=\log n$. Para un conjunto arbitrario $\mathcal P$ de primos hasta $n$ y una clase $a_p$ por cada $p\in\mathcal P$, llamemos $h$ al número de enteros en $[1,n]$ que no pertenecen a ninguna clase. Pongamos
$$
 V=\prod_{p\in\mathcal P}(1-1/p).
$$
Sea $b$ un entero exterior a $[0,n]$. Al recorrer $[1,n]$, las distancias a $b$ recorren una sola vez $(a,a+n]$, donde $a=-b$ si $b<0$ y $a=b-n-1$ si $b>n$. En la coordenada distancia las clases de $b$ son las clases cero y las demás pasan a ser clases no nulas.

**Teorema.** Hay constantes absolutas $\sigma>0$, $c,C>0$ con las siguientes propiedades. Para $Z=n^\sigma$ dejamos libres las clases de todos los primos hasta $Z$. Designamos por $\mathcal E$ los primos de $\mathcal P$ mayores que $Z$ cuya clase no es la de $b$, y por $\tau=\sum_{p\in\mathcal E}1/p$ su masa recíproca. Para cualquier $B\ge0$ fijo y $n$ suficientemente grande en función de $B$, si
$$
 2\le K\le Z,\qquad a\ge nK,\qquad
 K^{1-\theta}(a+n)^\theta\le n L^B, \tag{1}
$$
entonces, uniformemente en todas las elecciones,
$$
 \boxed{c\, n V\,\frac{\log K}{L}-2n\tau\ \le\ h\ \le\ C n V.} \tag{2}
$$
En particular, dado $0<\eta<(1/\theta-1)/2$, para
$$
 n^{1+\eta}\le a\le n^{40/21-\eta}
$$
se cumple $h\asymp_\eta n V$ siempre que $\tau\le c_\eta V$ con $c_\eta>0$ suficientemente pequeña. En efecto basta tomar $K=n^{\min(\sigma,\eta/2)}$ en (1). El margen en el segundo exponente es positivo por $\theta>(1-\theta)/2$.

La cota superior vale sin condiciones sobre el centro ni sobre las clases. El interés es la cota inferior. Ni el tamaño de $\mathcal P$ ni su distribución por franjas se fijan de antemano. La clase de cada primo hasta $Z$ se puede elegir después de conocer las demás clases. La constante $\sigma$ es de existencia y no se la compara numéricamente con $0{,}251$.

**Insumo principal.** Usamos el teorema 2.3 de Ryan Alweiss y Sammy Luo, [*Bounded gaps between primes in short intervals*](https://arxiv.org/abs/1707.05437v1), p. 8 del manuscrito, publicado en *Research in Number Theory* 4, 15 (2018), [DOI](https://doi.org/10.1007/s40993-018-0109-y). Especificamos la parte que se usa en el apartado 3. También empleamos las estimaciones clásicas de Mertens para los primos, su producto y la suma $\sum_{p\le x}(\log p)/p$. No hace falta suponer que el minorante de primos del teorema 2.3 es no negativo. La prueba no depende de la construcción de cobertura del modelo interior.

## 2. Una criba superior elemental

Sea $Z\ge3$. En cualquier intervalo real de longitud $H$ se quiere contar los enteros que evitan, por cada primo $p\le Z$, $h_p$ clases distintas, con $0\le h_p\le2$ y $h_p\le 2p/3$. Entonces la cantidad es
$$
 \ll H\prod_{p\le Z}(1-h_p/p)+O(Z^{16}). \tag{3}
$$
Las constantes son absolutas. Se admite $h_p=0$.

Para verlo, agrupamos los primos en
$$
 \mathcal B_j=(Z^{2^{-j-1}},Z^{2^{-j}}],\qquad j=0,1,\ldots,
$$
hasta que ya no quede ninguno. Por Mertens $\sum_{p\in\mathcal B_j}2/p$ está acotada por una constante absoluta $C_0$ independiente de $Z,j$, también en los tramos inferiores. Para $\nu$ aciertos y $l$ par no negativo ponemos
$$
 U_l(\nu)=\sum_{i=0}^l(-1)^i\binom{\nu}{i},\qquad I(\nu)=1_{\nu=0}.
$$
Si $\nu>0$, $U_l(\nu)=\binom{\nu-1}{l}$ por Pascal. En consecuencia
$$
 0\le I\le U_l,\qquad 0\le U_l-I\le \binom{\nu}{l+1}. \tag{4}
$$
Mayoramos la evitación por el producto de $U_{2+2j}$ sobre las bandas, con $\nu$ el número de primos acertados de la banda. En la expansión cada subconjunto aparece una vez, con signo de módulo uno. El producto de los primos de un término es a lo sumo $Z^8$ ya que $\sum_{j\ge0}(2+2j)2^{-j}=8$. Por el teorema chino de los restos, para cada módulo $d$ el error al sustituir el recuento por su media independiente por $H$ es a lo sumo $\prod_{p\mid d}h_p\le d$. La suma de errores es $O(Z^{16})$.

En el modelo independiente la probabilidad por primo es $h_p/p$. Si $V_j$ es la probabilidad de evitar la banda, $V_j\ge\exp(-3C_0)$ por $\log(1-v)\ge-3v$ para $0\le v\le2/3$. La esperanza del binomial de orden $l+1$ es a lo sumo $C_0^{l+1}/(l+1)!$ al expandir y ordenar. Por (4) el producto de las esperanzas de $U_{2+2j}$ es a lo sumo
$$
 \prod_j V_j\cdot\exp\left(e^{3C_0}\sum_{j\ge0} C_0^{3+2j}/(3+2j)!\right).
$$
Esto prueba (3). La misma demostración se aplica en los índices de cualquier progresión de paso coprimo a los módulos que intervienen.

## 3. Primos que evitan una clase no nula en cada uno de varios módulos

Para $X$ suficientemente grande se dispone de una función real $Y$ con $Y(l)\le 1_{\{l\ {\rm primo}\}}$ para $2\le l<X$. Sean $X/2\le v<X$, $Z_0=X\exp(-3(\log X)^{1/3})$ y
$$
 \lambda=\frac{1}{Z_0}\sum_{v-Z_0<l\le v}Y(l)\gg\frac{1}{\log X}.
$$
Para cierto $\epsilon>0$ absoluto, $X^\theta\le z\le X$, $Q\le z X^{-\theta+\epsilon}$ y cada $A>0$ fijo, la estimación que utilizamos del teorema 2.3 es
$$
 \sum_{d\le Q}\max_{(r,d)=1}
 \left|\sum_{\substack{v-H<l\le v\\l\equiv r\bmod d}}Y(l)
       -\frac{\lambda H}{\varphi(d)}\right|
 \ll_A z(\log X)^{-A},\qquad 0<H\le z . \tag{5}
$$
El enunciado citado permite máximos adicionales sobre $v,H$. Incluye $d=1$.

Fijamos $0<\epsilon_0<\min(\epsilon,1/100)$, un entero par grande $m$ que se fijará al final del apartado 4, y
$$
 \sigma=\epsilon_0/(4m+40),\qquad Z=n^\sigma.
$$
Suponemos $n\le X\le n^2$, $H\ge n/Z$, $z=\max(H,X^\theta)\le X$, $z/H\ll L^B$ para algún $B$ fijo y $v-H\ge n$. Sea $\mathcal Q$ cualquier subconjunto de los primos impares hasta $Z$. Por cada $p\in\mathcal Q$ se prohíbe un residuo **no nulo** al entero $l$. Afirmamos que el número de primos $l\in(v-H,v]$ que los evitan cumple
$$
 \#\{l\}\gg \frac H L V_{\mathcal Q},\qquad
 V_{\mathcal Q}=\prod_{p\in\mathcal Q}(1-g(p)),\quad g(p)=\frac{1}{p-1}. \tag{6}
$$
El umbral de validez puede depender de $B$ y de la constante en $z/H$. La constante inferior será absoluta.

Sea $\nu_j(l)$ el número de aciertos en $\mathcal Q\cap\mathcal B_j$. Con la notación de (4) definimos $l_j=m+2j$, $U_j=U_{l_j}(\nu_j)$, $I_j=I(\nu_j)$ y los productos $U=\prod_j U_j$, $I=\prod_j I_j$. Es crucial usar el **mayorante** en la comparación
$$
 1_{\{l\ {\rm primo}\}} I(l)
 \ \ge\ Y(l)U(l)-1_{\{l\ {\rm primo}\}}\big(U(l)-I(l)\big). \tag{7}
$$
Es una consecuencia puntual de $U\ge0$, independientemente del signo de $Y$. La segunda suma del lado derecho solo necesitará una criba superior de primos ordinarios.

Expandimos $U$. Cada módulo es libre de cuadrados, no mayor que $Z^{2m+4}$, aparece una sola vez y determina un residuo reducido. Es admisible en (5) pues $Z^{2m+4}\le n^{\epsilon_0}\le X^\epsilon\le z X^{-\theta+\epsilon}$. Se obtiene para la primera suma sobre el intervalo
$$
 \sum_l Y(l)U(l)
 \ \ge\ \lambda H V_{\mathcal Q}-O_A(zL^{-A})
 \ \ge\ c_1 H V_{\mathcal Q}/L . \tag{8}
$$
En efecto la media del polinomio en el modelo independiente con probabilidades $g(p)$ domina $V_{\mathcal Q}$ por (4), y $\lambda>0$. Además
$$
 1-g(p)=(1-1/p)(1-1/(p-1)^2),\qquad
 V_{\mathcal Q}\gg \prod_{p\in\mathcal Q}(1-1/p)\gg 1/\log Z .
$$
Se usa la convergencia del producto corrector sobre impares y Mertens. Por ello basta $A>B+3$. El $c_1>0$ se toma absoluto, antes de elegir $m$.


## 4. El precio del mayorante

Sea $E_j=\binom{\nu_j}{l_j+1}$. Por (4),
$$
 0\le U-I\le \sum_{\varnothing\ne J}
       \prod_{j\in J}E_j\prod_{j\notin J}I_j. \tag{9}
$$
Se expande $\prod_j(I_j+(U_j-I_j))$. La suma se extiende a subconjuntos de las bandas no vacías. Para cada $J$ fijamos $l_j+1$ primos acertados distintos en cada banda $j\in J$. Si no existen tales subconjuntos ese término es cero. El producto $d$ de los seleccionados es $\le Z^{2m+6}$ y determina un único residuo reducido. Al contar todos los $J$ y selecciones, ningún $d$ se repite pues sus factores determinan también $J$.

En esa progresión se buscan primos que eviten las clases de las bandas no seleccionadas. Al ser mayores que $Z$, evitan también cero para todos los primos hasta $Z$. Aplicamos (3) en los índices de la progresión, de longitud $H/d$, omitiendo los primos que dividen $d$ y prohibiendo la clase cero en todos los restantes y una segunda clase en
$$
 \mathcal T=\mathcal Q\setminus\bigcup_{j\in J}\mathcal B_j.
$$
La segunda clase es distinta de cero y el primo 2 nunca pertenece a $\mathcal T$. Para el 3 se permiten dos clases. El producto de (3) vale
$$
 \prod_{\substack{p\le Z\\p\nmid d}}(1-1/p)\prod_{p\in\mathcal T}(1-g(p))
 \ll \frac d{\varphi(d)\log Z}\prod_{p\in\mathcal T}(1-g(p)).
$$
Con $V_j'=\prod_{p\in\mathcal Q\cap\mathcal B_j}(1-g(p))$ la cuenta se acota por
$$
 C_2\frac{H V_{\mathcal Q}}{\log Z}
       \frac1{\varphi(d)}\prod_{j\in J}\frac1{V_j'}+O(Z^{16}). \tag{10}
$$
Como $g(p)\le2/p$ y $g(p)\le1/2$, tenemos $V_j'\ge \exp(-3C_0)$. Sumando (10) sobre las selecciones de cada banda, con los pesos $1/(p-1)$, y luego sobre $J\ne\varnothing$, se obtiene
$$
 \sum_{l\ {\rm primo}}(U(l)-I(l))
 \le C_2\frac{H V_{\mathcal Q}}{\sigma L}
       \left[\exp\left(e^{3C_0}\sum_{j\ge0}\frac{C_0^{m+2j+1}}{(m+2j+1)!}\right)-1\right]
       +O(Z^{2m+22}). \tag{11}
$$
El corchete por $1/\sigma=(4m+40)/\epsilon_0$ tiende a cero al crecer $m$. Fijamos $m$ par de modo que el coeficiente en (11) de $H V_{\mathcal Q}/L$ sea menor que $c_1/4$. La constante $C_2$ es absoluta, por la criba del apartado 2 que usa órdenes $2+2j$ independientes de $m$. También $Z^{2m+22}\le n^{\epsilon_0}$ y $H\ge n/Z$. Este error es $o(H V_{\mathcal Q}/L)$. Sumando (7) y aplicando (8) y (11) queda demostrada (6).

## 5. Cómo recuperar la masa de los primos que cambian de clase

Supongamos primero que $\mathcal E$ es vacío. En los primos impares hasta $Z$ separamos los de $\mathcal P$ en $\mathcal D$, con clase cero en distancias, y $\mathcal S$, con clase no nula. Sea $\mathcal G$ el conjunto de todos los primos impares hasta $Z$ que no están en $\mathcal D$. Incluye a $\mathcal S$ y a los primos impares sin clase. Si $2\in\mathcal P$ y se prohíbe la clase impar, ponemos $e=2$. En los demás casos $e=1$.

Tomamos distancias
$$
 k l,\qquad k=e j\le K,\qquad
 p\mid j,\ p\ {\rm primo}\ \Longrightarrow\ p\in\mathcal G,\qquad
 a/k<l\le(a+n)/k,\quad l\ {\rm primo}. \tag{12}
$$
Por (1) tenemos $l>n$ y por ello cada distancia identifica $l$ de manera única, ya que $k\le Z<n$. Se evita la clase prohibida para el 2 si existe. Ningún primo de $\mathcal D$ ni ningún primo de $\mathcal P$ por encima de $Z$ divide esa distancia. Tampoco se acierta en un primo de $\mathcal S$ que divide $k$, pues allí la clase prohibida es no nula. Cada primo restante de $\mathcal S$ excluye exactamente un residuo reducido de $l$.

Para cada $k$ usamos (6) con
$$
 v=(a+n)/k,\qquad X=3v/2,\qquad H=n/k,\qquad z=\max(H,X^\theta).
$$
La condición (1) implica $n\le X\le n^2$ para $n$ grande en función de $B$, al ser $1/\theta<2$. Se tiene $H\ge n/Z$, $v-H\ge n$, $X/2\le v<X$, $z\le X$ y
$$
 z/H\le 1+(3/2)^\theta K^{1-\theta}(a+n)^\theta/n\ll L^B.
$$
La estimación es uniforme en $k$. El producto de (6) al omitir los primos de $\mathcal S$ que dividen $k$ es al menos el de todo $\mathcal S$. Sumando las cotas inferiores, con conjuntos de productos admisibles disjuntos por la unicidad anterior, se obtiene
$$
 h\gg\frac nL \prod_{p\in\mathcal S}(1-1/p)
       \sum_{\substack{j\le K/e\\p\mid j\Rightarrow p\in\mathcal G}}\frac1j . \tag{13}
$$
Aquí y en las sumas sobre divisores la letra $p$ significa primo. Se ha absorbido $1/e\ge1/2$ en la constante.

La suma de la derecha admite uniformemente la cota inferior
$$
 \sum_{\substack{j\le K/e\\p\mid j\Rightarrow p\in\mathcal G}}\frac1j
 \gg \frac{\log K}{\log Z}\prod_{p\in\mathcal G}(1-1/p)^{-1}. \tag{14}
$$
En efecto, restrinjamos primero los factores a $\mathcal G\cap[2,K^{1/4}]$. En todos los enteros así formados demos a $j$ masa proporcional a $1/j$. La esperanza de $\log j$ es
$$
 \sum_{\substack{p\in\mathcal G\\ p\le K^{1/4}}}
        \frac{\log p}{p-1}\le\frac14\log K+O(1).
$$
Esto se sigue sumando las progresiones geométricas de las potencias primas, por Mertens y la convergencia de $\sum_p(\log p)/(p(p-1))$. Si $K$ supera una constante absoluta, al menos la mitad de la masa tiene $j\le K/2$ por Markov. El cociente entre el producto recortado y el completo es al menos $\prod_{K^{1/4}<p\le Z}(1-1/p)\gg\log K/\log Z$. Para $2\le K$ acotado basta el término $j=1$ y Mertens.

Finalmente
$$
 \prod_{p\in\mathcal S}(1-1/p)
 \prod_{p\in\mathcal G}(1-1/p)^{-1}
 =\frac{\prod_{p\in\mathcal P,\ 2<p\le Z}(1-1/p)}
         {\prod_{2<p\le Z}(1-1/p)}
 \gg V\log Z.
$$
Esta identidad es el motivo para permitir en $j$ los factores primos desplazados, incluso repetidos. Usando únicamente los primos inferiores al menor primo de $\mathcal P$ se perdería hasta un factor no acotado. Juntando (13) y (14) obtenemos la cota inferior buscada sin excepciones grandes.

Si $\mathcal E$ no es vacío fijamos provisionalmente su clase cero. Al devolver a cada uno su clase real se pierden a lo sumo $\lceil n/p\rceil\le 2n/p$ de los huecos obtenidos. La suma da $2n\tau$. Para la cota superior basta aplicar (3) a las clases elegidas de $\mathcal P$ hasta $Z$, sin hipótesis alguna sobre ellas. El producto es $O_\sigma(V)$ pues $\prod_{Z<p\le n}(1-1/p)\gg\sigma$. El error $Z^{16}$ es despreciable frente a $nV\gg n/L$. Esto termina la prueba.

## 6. Consecuencias para el modelo de centros de Erdős 688

En el caso $\mathcal P=\{p:y<p\le n\}$ con $2\le y\le n$ se tiene $V\asymp \log y/L$ uniformemente, de nuevo por Mertens. En particular para $\rho(u)=1/L$ e $y=n^{1/u}$ se tiene $V\sim 1/u$ con $u\sim(\log L)/\log\log L$.

* En el interior de la franja de alturas $n^{1+\eta}\le a\le n^{40/21-\eta}$, basta imponer el centro en $n^\sigma<p\le n/y^{\lambda_\eta}$, con $\lambda_\eta>0$ suficientemente pequeño, para que $h\asymp_\eta n/u$ en la escala de Dickman. En efecto la masa de los primos por encima de $n/y^{\lambda_\eta}$ es $-\log(1-\lambda_\eta/u)+O(1/L)$ por Mertens y se puede hacer menor que $c_\eta V$. La conclusión se refiere a **cada** elección de las clases libres en los dos extremos.
* Si $n L\le a\le n^{40/21}L^{B_0}$ con $B_0\ge0$ fijo, se permite $K=L$ en (1) aumentando $B$. En la misma escala de Dickman basta imponer el centro en $n^\sigma<p\le n/4$. En efecto $\tau=O(1/L)$ y $\log L/u\to\infty$, luego
$$
 h\gg \frac nL\frac{\log L}{u},\qquad h/(n/L)\longrightarrow\infty .
$$
No se incurre en un salto de extremo al tomar $a=n^{40/21}$. Se usa (5) con $z$ mayor que $H$ por un factor que puede crecer como potencia fija del logaritmo.
* No hay conclusión para centros de altura arbitraria. El entero que da todas las clases por el teorema chino de los restos puede exceder cualquier potencia fija de $n$. Quedan fuera las dos preguntas originales de Erdős y la mejora general a $0{,}36$.


## 7. Control finito

En el programa adjunto se prueban los dos signos de (7) con minorantes que pueden ser negativos, el desarrollo (9), la separación de los módulos del recuento, el producto en (10) y la cancelación tras (14). Se recorre una familia de centros en las dos orientaciones y se comprueba la asignación de productos con factores repetidos a huecos reales. Se dispone de cuatro controles negativos, mediante `--self-test`, `--nivel`, `--sin-movidos` y `--paridad`. Los ejemplos corresponden al recuento finito sin pretender cumplir relaciones asintóticas con $\sigma$. La prueba asintótica de (6) depende del teorema externo (5).
