# C-28 · Una versión cuantitativa del orden en centros exteriores

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Resultado

Usamos la notación de [C-23](../cribasigno/informe.md). Para cualquier conjunto $\mathcal P$ de primos hasta $n$ y una clase por cada uno, $h$ cuenta las posiciones sin cubrir en $[1,n]$ y $V=\prod_{p\in\mathcal P}(1-1/p)$. Un centro exterior entero $b$ determina el intervalo de distancias $(a,a+n]$. Sea $L=\log n$.

Fijamos $1<A<12/7$ y
$$
 0<s<S(A),\qquad S(A)=
 \begin{cases}
 1/2-A/4& 1<A<5/3,\\
 1/2-11A/40&5/3\le A<12/7.
 \end{cases}
$$
Ponemos $Z=n^s$ y $\tau=\sum_{p\in\mathcal P,\ p>Z,\ a_p\not\equiv b\bmod p}1/p$.

**Teorema.** Siempre que $2n\le a\le n^A$, para ciertas constantes $c_{A,s},C_{A,s}>0$ y $n$ suficientemente grande en función de $A,s$,
$$
 c_{A,s}\, nV\frac{\log(a/n)}{L}-2n\tau\le h\le C_{A,s}\,nV. \tag{1}
$$
En particular, para cualquier $\eta>0$ fijo y $n^{1+\eta}\le a\le n^A$, se tiene $h\asymp_{A,s,\eta}nV$ si $\tau/V$ es suficientemente pequeña. Para $\mathcal P=(y,n]\cap\{\text{primos}\}$ con $\rho(u)=1/L$ e $y=n^{1/u}$ basta imponer el centro en $(n^s,n/y^\lambda]$ para cierto $\lambda=\lambda(A,s,\eta)>0$ y se obtiene $h\asymp n/u$. En el ejemplo $A=3/2$ se admite todo $s<1/8$ positivo fijo. No se incluyen los extremos $s=S(A)$ ni $A=12/7$. La condición de altura exterior es esencial para el argumento.

La [propuesta C-25](../extaltura/informe.md) trata la familia que comienza en $y$ y los cofactores hasta $L$. Aquí se extiende la distribución a cofactores de tamaño potencia, se cubren todos los conjuntos de primos, incluido el 2, y se compara con el producto esperado en vez de con una capacidad de paridad. Se usa la parte elemental de C-23 sobre los cofactores, sin usar el minorante de primos con signo. Para la criba se da una deducción por polinomios del proyecto y se precisan los resultados necesarios.

## 2. Distribución positiva para cofactores hasta una potencia

Seguimos la reducción de C-25 con margen explícito. Usamos el teorema de Timofeev en la formulación de J. Thorner, [arXiv:1405.5486v6](https://arxiv.org/abs/1405.5486v6), p. 2, (1.4) y párrafo posterior. Para $0\le\delta<5/12$, $Y\ge x^{1-\delta}$ y $0<\theta<c-\delta$ vale para cada $D>0$ fijo
$$
 \sum_{d\le x^\theta}\max_{(v,d)=1}
 \left|\sum_{\substack{x<l\le x+Y\\l\equiv v\bmod d}}\Lambda(l)
     -\frac Y{\varphi(d)}\right|\ll_{\delta,\theta,D}Y(\log x)^{-D}.
$$
Aquí $c=1/2$ si $\delta<2/5$ y $c=9/20$ si $2/5\le\delta<5/12$. Solo se usa una elección de los extremos de los intervalos permitidos por (1.4). La referencia es a la cota incondicional citada en ese artículo.

En lo sucesivo fijamos $c=1/2,\delta_*=2/5$ si $A<5/3$ y $c=9/20,\delta_*=5/12$ en caso contrario. Este último $c$ sirve como debilitamiento también en la primera zona. Ponemos
$$
 T=1-(1-c)A=2S(A),\quad 2s<H_0<H<T,\qquad
 0<d_0<\min\left(\frac{\delta_*-1+1/A}{2},\frac{T-H}{6}\right).
$$
Tomamos $0<\xi<\min(s,d_0/2)$ fijo y
$$
 K=\min(n^\xi,a/n).
$$
Para todo entero $1\le k\le K$ escribimos $x=a/k$, $Y=n/k$, $\alpha=\log_n x\in[1,A]$. Subdividimos $[1,A]$ desde arriba en tramos $[B-d_0,B]$ de anchura $d_0$, truncando el último. Si $\alpha$ cae en uno de ellos elegimos
$$
 \delta=1-1/B+d_0,\qquad \theta=c-\delta-d_0 .
$$
Se usan solo un número finito de parámetros fijos. En particular $0<\delta<\delta_*$ y $B\theta=1-(1-c)B-2Bd_0\ge T-2Ad_0>0$. Como $\theta<1/2$,
$$
 \alpha\theta\ge T-(2A+1/2)d_0>H,\qquad
 x^{1-\delta}\le n^{1-Bd_0}\le n^{1-\xi}\le Y .
$$
Sustituir $\Lambda$ por $1_{\rm primo}\log l$ cuesta a lo sumo $O_A(n^{H+A/2}L^2)$ en la suma de máximos para $d\le n^H$, contando en cada módulo todas las potencias propias hasta $2n^A$. Como $H+A/2\le1-(T-H)<1-\xi$, esta cantidad es $O_{A,s,D}(Y L^{-D})$ para todo $D$ fijo. Nos queda, uniformemente en $k$,
$$
 \sum_{d\le n^H}\max_{(v,d)=1}
 \left|\sum_{\substack{x<l\le x+Y,\ l\ {\rm primo}\\l\equiv v\bmod d}}\log l
     -\frac Y{\varphi(d)}\right|\ll_{A,s,D}Y L^{-D}. \tag{2}
$$

## 3. Criba de un subconjunto cualquiera de primos impares

Para cada $p$ de un subconjunto $\mathcal Q$ de los impares primos hasta $Z$ se prohíbe un residuo reducido al primo $l$. Afirmamos que quedan en $(x,x+Y]$ al menos
$$
 \gg_{A,s}\frac{Y}{L}\prod_{p\in\mathcal Q}(1-1/p) \tag{3}
$$
primos. La multiplicación por $\log l$ en (2) es no negativa. La demostración siguiente explicita cómo aplicar la criba lineal aun cuando se prohíba una clase ya desde el 3.

**Todas las prohibiciones.** Empecemos con $\mathcal Q$ igual al conjunto completo de primos impares hasta $Z$. Elegimos un parámetro auxiliar $u=(\log L)/\log\log L$, $r=1/u$, $y_0=n^r$. Este $u$ no depende de la familia $\mathcal P$. Distinguimos los prefijos $3\le p\le y_0$ y $y_0<p\le Z$, con sus indicadores de evitación $I_0,I_1$. La probabilidad de acierto independiente se toma igual a $g(p)=1/(p-1)$ y se denota la esperanza por $\mathbb E$.

En el segundo intervalo utilizamos el polinomio inferior $F_1$ de [C-19, apartados 3–5](../nivel/informe.md) con [las precisiones de su revisión](../nivel/alcance.md), para nivel $H_0$ y prefijo de exponente $s$. La adaptación de la recursión se describe en C-25, apartado «Criba y coste agregado». Precisamos los parámetros. Se comienza en nivel $H_0>2s$. Una rama inferior activa con nivel $j$ y extremo $v$ necesita $j\ge v$ y $j+301r/200>2v$. Al extraer el mayor primo de exponente $w\le v$ se pasa a una rama superior de nivel $j-w\ge0$. En una superior con $j>2v$ se pasa a una inferior de nivel $j-w\ge w$. Una superior con $j\le2v$ usa el cuadrado de Selberg con divisores hasta $n^{j/2}$. La recursión preserva los niveles y los prefijos abiertos, con $v\le s<1/4$. Así $F_1\le I_1$ puntualmente, los módulos son a lo sumo $n^{H_0}$ y los coeficientes recogidos por módulo quedan acotados por $O((u+1)3^u)=L^{o(1)}$. La estimación de la media del apartado 5 de C-19 da
$$
 \mathbb E F_1\ge \frac{r}{s}f\left(\frac{H_0+301r/200}{s}\right)-O_s(u^3/L)
 \gg_{A,s}1/u,
$$
pues $H_0/s>2$ es fijo y la función inferior normalizada $f$ es continua y estrictamente positiva después de 2. Se utiliza únicamente la parte polinómica de C-19.

En el primer intervalo usamos las bandas del apartado 2 de C-23 con extremo $y_0$ y sus polinomios $U_j$ de orden $m+2j$ con $m=2\lceil\sqrt u\rceil$. Definimos $U_0^*=\prod_j U_j$ y
$$
 E_0^*=\sum_j \binom{\nu_j}{m+2j+1}\prod_{i\ne j}U_i .
$$
Aquí $\nu_j$ es el número de aciertos en la banda. Se tiene $0\le U_0^*-I_0\le E_0^*$ por sustitución de un factor cada vez y (4) de C-23. Ambos polinomios tienen módulos $\le y_0^{2m+6}=n^{o(1)}$ y coeficientes de módulo a lo sumo uno. En $E_0^*$ el módulo de un término identifica la única banda en que el número de factores excede el orden de truncación. Si $V_0=\mathbb E I_0$, entonces
$$
 \mathbb E U_0^*\ge V_0\asymp1/\log y_0,\qquad
 \mathbb E E_0^*=o(V_0/u).
$$
En efecto la suma de los $g(p)$ por banda es acotada por una constante absoluta $C_0$ y el producto de los $(1-g(p))$ en cada banda es $\ge e^{-3C_0}$. Como en C-23, cada $\mathbb E U_i$ se acota superiormente por el producto local por $1+e^{3C_0}C_0^{m+2i+1}/(m+2i+1)!$. La suma de los segundos términos es $o(1/u)$ por el crecimiento de $m$. Aplicando la misma estimación a cada binomial queda la segunda afirmación.

El polinomio completo que se usa es
$$
 U_0^* F_1 - E_0^*\ \le\ I_0 I_1.
$$
En efecto $U_0^*\ge0$, $F_1\le I_1$ y $(U_0^*-I_0)I_1\le E_0^*$. Por independencia de ambos grupos de primos, su media es $\gg_{A,s}V_0/u\gg_{A,s}1/L$. Sus módulos son a lo sumo $n^{H_0+o(1)}\le n^H$ y los coeficientes son $L^{o(1)}$, pues la parte de cada uno de los dos intervalos queda determinada por el módulo. Tras usar (2) con $D=4$ la suma de $\log l$ sobre los primos que evitan todo es $\gg_{A,s}Y/L$. Al dividir por $\log(2n^A)$ obtenemos (3) para el conjunto completo por Mertens.

**Subconjuntos.** Completamos las prohibiciones eligiendo en cada primo impar que falta un residuo uniforme entre los no nulos, independientemente. Como todo primo contado es $>n$, sobrevive a las prohibiciones extra con probabilidad exactamente $\prod_{p\ {\rm añadido}}(1-g(p))$. La cota completa vale para toda elección. Al promediar y dividir por esa probabilidad, usando $1-g(p)\le1-1/p$, resulta (3) para la familia dada. El argumento solo utiliza residuo no nulo al imponer una prohibición.

## 4. Aplicación al recuento de huecos

Con $K$ fijado en el apartado 2, retomamos exactamente los $k$ del apartado 5 de C-23. Las distancias $kl$ admisibles con $l$ primo en $(a/k,(a+n)/k]$ no se repiten y $l>n$. Para cada $p\le Z$ que divide $k$ y pertenece a $\mathcal P$ se ha garantizado la evitación de su clase al escoger $k$. Para los demás primos impares que no están centrados se impone el residuo reducido correspondiente a $l$. Aplicamos (3) y sumamos sobre $k$. Las identidades (13) y (14) de C-23, que solo usan $2\le K\le Z$ y $a\ge nK$ una vez disponible la estimación de primos, dan
$$
 h\gg_{A,s} nV\log K/L
$$
antes de liberar las excepciones grandes. El 2 se trata por la paridad de $k$ como en aquella prueba. Como $\log K\ge\min(1,\xi/(A-1))\log(a/n)$, basta restar $2n\tau$.

Para la cota superior no usamos el término $Z^{16}$ con el exponente grande. Aplicamos (3) de C-23 al subconjunto de $\mathcal P$ hasta $n^{1/100}$, independientemente de $s$ y del centro. El error $O(n^{16/100})$ es despreciable y por Mertens el producto se compara con $V$ dentro de un factor absoluto. Esto prueba (1).

En el caso $\rho(u)=1/L$, que vuelve a utilizar el valor de Dickman de $u$, el producto es $\sim1/u$ y la masa de los primos finales por encima de $n/y^\lambda$ es $\sim\lambda/u$ para $\lambda>0$ fijo. La aplicación anunciada sigue tomando $\lambda$ pequeña en función de los márgenes de (1). Todo este argumento conserva las restricciones de centro y altura. No es una cota general para las dos preguntas de Erdős 688.


## 5. Control finito

El programa comprueba en racionales el presupuesto de 21 pares de parámetros, la desigualdad por bandas ante 5832 elecciones con signos distintos, la identidad de compleción en todas las subfamilias de tres primos impares y la recuperación de la banda del error para 270 módulos. Un exponente de cofactor demasiado grande, omitir el coste del primer intervalo o usar $1/p$ en la compleción en lugar de $1/(p-1)$ provoca fallos en los modos `--self-test`, `--sin-coste` y `--probabilidad`. Las relaciones asintóticas no se verifican numéricamente.
