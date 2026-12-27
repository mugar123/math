# C-29 · Una cota de orden por distribución condicionada en los módulos grandes

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Enunciado

Para cualquier familia $\mathcal P$ de primos hasta $n$, se da una clase por primo. Sean $h$ el número de huecos de $[1,n]$, $V=\prod_{p\in\mathcal P}(1-1/p)$, $L=\log n$ y $b$ un entero fuera de $[0,n]$. Las distancias a $b$ de las posiciones del intervalo son exactamente los enteros de $(a,a+n]$. Para
$$
 \frac{12}{7}\le A<\frac{20}{11},\qquad 0<s<\frac12-\frac{11A}{40},\qquad Z=n^s
$$
ponemos $\tau=\sum 1/p$ sobre los primos de $\mathcal P$ mayores que $Z$ cuya clase elegida no es la de $b$.

**Propuesta.** Para $2n\le a\le n^A$, uniformemente en todas las familias, centros y elecciones, para $n$ suficientemente grande en función de $A,s$,
$$
 c_{A,s}nV\frac{\log(a/n)}{L}-2n\tau\ \le h\le C nV,\qquad c_{A,s}>0. \tag{1}
$$
La cota superior es la de [C‑23](../cribasigno/alcance.md), que no requiere centro. En particular para cada $\eta>0$ fijo y $n^{1+\eta}\le a\le n^A$, $h\asymp_{A,s,\eta}nV$ si $\tau/V$ es suficientemente pequeña. En $A=7/4$ se admite todo $0<s<3/160$. El interés es dar un exponente explícito en una región en la cual [C‑28](../ordenexterior/alcance.md) no se aplicaba. C-23 cubre alturas mayores con un exponente positivo no especificado. Ninguno de estos enunciados se refiere a todas las clases sin la condición de masa excepcional.

La prueba usa el teorema 2 de Timoféev con la lectura especificada en el [cotejo del original](../../prior_work/timofeev.md), el lema de recuento en [C‑23, §§2–4](../cribasigno/informe.md) en su versión con exponente $53/100$ y el polinomio de la criba elemental de [C‑19, §§3–5](../nivel/informe.md) con [sus precisiones](../nivel/alcance.md). La versión de C‑23 indicada usa el teorema 2.2 (Kumchev) de [Alweiss y Luo](https://arxiv.org/abs/1707.05437v1), pp. 7–8. Se explicita al final cómo prescindir de ese peso de primos para la familia de Dickman.

## 2. Distribución respecto de una población real

Fijamos $2s<H_0<H<T=1-11A/20$, $0<\epsilon<(T-H)/8$ y $0<\xi<\min(\epsilon,s,\sigma)$ donde $\sigma>0$ es el del lema (6) de C‑23 con exponente $53/100$. Para $1\le k\le K=\min(n^\xi,a/n)$, sea
$$
 x=a/k,\quad Y=n/k,\quad u_0=(\log L)/\log\log L,\quad r=1/u_0,\quad z=n^r.
$$
Se tiene $n\le x\le n^A$ y $n^{1-\xi}\le Y\le x/2$. Se puede sustituir $u_0$ por otro parámetro asintóticamente equivalente.

Sean $d_0,d_1$ enteros positivos con $d_0d_1\le n^H$, cuyos factores primos sean respectivamente $\le z$ y $>z$. Permitimos 1. Para $d=d_0d_1$ y cualquier clase reducida $v$ ponemos
$$
 P_d(v)=\sum_{\substack{x<l\le x+Y,\ l\ {\rm primo}\\l\equiv v\bmod d}}\log l .
$$
En particular $P_1$ es el peso real de los primos en el intervalo. La afirmación necesaria es que para todo $D>0$ fijo,
$$
 \sum_{d_0d_1\le n^H}\max_{(v,d_0d_1)=1}
 \left|P_{d_0d_1}(v)-\frac{P_{d_0}(v)}{\varphi(d_1)}\right|
 \ll_{D,A,s} Y L^{-D}, \tag{2}
$$
donde los factores obedecen a la separación anterior. Cada $d$ tiene una única separación.

Se aplica el teorema 2 de [Timoféev](https://www.mathnet.ru/eng/im1297), pp. 318–319, con $f=\Lambda$, $Q=n^H$, corte $\lfloor z\rfloor+1$, $N=x$ y $h=y=Y$ en la notación de la fuente. En la definición impresa de $\Delta$ interpretamos que el máximo es para $h\le y$ como se indica al comienzo de la demostración del lema 1 en la p. 345 original. Usamos únicamente el caso de la longitud completa. La condición $Y\ge x^{11/20}(\log x)^{2(D+64)}$ vale con margen de potencia. En efecto
$$
 H+A(11/20+\epsilon)\le 1-(T-H)+2\epsilon < 1-\xi.
$$
Por tanto $Qx^{11/20+\epsilon}=o(YL^{-D})$, y $(\log x)^{B(\Lambda)}Y/z=o(YL^{-D})$. En la cuenta no se han supuesto equidistribución absoluta de los primos en clases de módulo pequeño ni una fórmula asintótica en el intervalo sin progresión. La contribución total de las potencias propias de primos en los dos términos está acotada por $O(n^{H+A/2}L^2)$, contando todas ellas para cada módulo. Los primos $l$ son mayores que $n$ y coprimos con $d_1$, por lo que la condición extra de coprimalidad desaparece. Esto prueba (2).

## 3. Separación de los dos polinomios

En este apartado se prohíbe un residuo **no nulo** para $l$ por cada primo impar hasta $Z$. Llamemos $I_0,I_1$ a las indicadoras de evitar todo en $[3,z]$ y $(z,Z]$, respectivamente. Para cada factor se considera el modelo de Bernoulli independiente con probabilidad de acierto $g(p)=1/(p-1)$. Esta independencia sirve solo para calcular polinomios. Escribamos $V_0=\prod_{3\le p\le z}(1-g(p))\asymp1/\log z$.

En el tramo alto usamos el polinomio inferior $F_1$ de [C‑28, §3](../ordenexterior/informe.md) de nivel $H_0>2s$. De la recursión de C‑19 se toman exactamente
$$
 F_1\le I_1,\qquad \mathbb E F_1\gg_{A,s} 1/u_0,\qquad
 d_1\le n^{H_0},\quad |\beta_{d_1}|\le L^{o(1)}, \tag{3}
$$
donde $\beta$ son los coeficientes recogidos por módulo. Es el caso de $r/s$ multiplicado por el valor de la función inferior normalizada en $(H_0+301r/200)/s>2$, salvo $O_s(u_0^3/L)$. Los monomios son indicadores de acierto simultáneo en todos los primos de un divisor sin cuadrados. En particular $\mathbb E F_1=\sum\beta_{d_1}/\varphi(d_1)$.

En el grupo bajo ponemos $m=2\lceil\sqrt{u_0}\rceil$ y tomamos $U=\prod_j U_{m+2j}(\nu_j)$ con las bandas y los mayorantes de C‑23, §2, hasta $z$. Se tiene $U\ge I_0\ge0$. Los coeficientes $\alpha_{d_0}$ están acotados por 1 en valor absoluto y $d_0\le z^{2m+4}=n^{o(1)}$. Las funciones se evalúan en los indicadores de acierto reales. En lo sucesivo $\Sigma(G)=\sum_{x<l\le x+Y,\ l\ {\rm primo}}(\log l)G(l)$.

Cada par de monomios proporciona una clase reducida cuyo residuo módulo $d_0$ es el del primer monomio, independientemente de $d_1$. La expansión y (2) dan
$$
 \Sigma(U F_1)
 =\sum_{d_0}\alpha_{d_0} P_{d_0}(v_{d_0})
   \sum_{d_1}\frac{\beta_{d_1}}{\varphi(d_1)}
   +O(Y L^{-4})
 =\Sigma(U)\,\mathbb E F_1+O(Y L^{-4}). \tag{4}
$$
Se usa $D=6$ en (2), pues el producto de los módulos es $\le n^{H_0+o(1)}$ y la pérdida por coeficientes es $L^{o(1)}$. No hay un multiplicador por el número de pares. La restricción de un producto a $d\le n^H$ no corta ninguna de las dos sumas.

## 4. Peso inferior y error del grupo bajo

Con $v=x+Y,\ X=3v/2$ tenemos $n\le X\le n^2$, $Y\ge n^{1-\sigma}$ y $Y\ge X^{53/100}$. Las clases de $[3,z]$ son admisibles para (6) de C‑23 por $r\to0$. Como $\log l\ge L$,
$$
 \Sigma(U)\ge\Sigma(I_0)\gg YV_0. \tag{5}
$$
El error del mayorante se paga **en primos reales** por la cota superior elemental. En (9)–(11) de C‑23 se toma el límite de bandas $z$ en lugar de $n^\sigma$, y el entero par $m$ de arriba. Antes de sustituir el valor de $\sigma$, la cuenta (10) tiene como denominador $\log z$. Se conserva una constante absoluta en la criba superior de los índices, que usa órdenes $2+2j$ independientes de $m$. Al multiplicar por $\log(2n^A)\le 3L$ se obtiene
$$
 0\le\Sigma(U-I_0)\ll
 \frac{L Y V_0}{\log z}
 \left[\exp\left(e^{3C_0}\sum_{j\ge0}
       \frac{C_0^{m+2j+1}}{(m+2j+1)!}\right)-1\right]+L z^{2m+22}
 =o(YV_0/u_0). \tag{6}
$$
En efecto $L/\log z=u_0$, el corchete es $o(u_0^{-2})$ por la serie exponencial y el último sumando es $n^{o(1)}$.

Puntualmente $U F_1-(U-I_0)\le I_0 I_1$ porque $U\ge0$ y $0\le I_1\le1$. Por (3)–(6) queda $\Sigma(I_0 I_1)\gg_{A,s}YV_0/u_0\gg_{A,s} Y/L$. El número de primos que evitan todo es al menos una constante por $Y/L^2$. Esto coincide en orden con $(Y/L)\prod_{3\le p\le Z}(1-1/p)$ para $s$ fijo.

## 5. Familias y caso de Dickman

Para cualquier subconjunto de las prohibiciones, completar las restantes por residuos no nulos elegidos independientemente y promediar, como en C‑28, da la cota $(Y/L)\prod(1-1/p)$ salvo un factor constante inferior para el producto sobre el subconjunto. Todos los candidatos son coprimos con todos los módulos de la compleción. El paso de [C‑23, §5](../cribasigno/informe.md) sobre los cofactores, con $K=\min(n^\xi,a/n)$, exige justo esta cota, $2\le K\le Z$ y $a\ge nK$. Se conserva la selección del factor 2 para la paridad. Al sumar da $h\gg nV\log K/L$ antes de recuperar las excepciones. El coste de las excepciones es a lo sumo $2n\tau$ y $\log K\ge\min(1,\xi/(A-1))\log(a/n)$. Esto prueba (1).

En particular, sea $\rho(u)=1/L$ e $y=n^{1/u}$. Para $\mathcal P$ todos los primos de $(y,n]$, $V\sim1/u$. Cuando $nL\le a\le n^A$ e imponemos solo el centro en $(n^s,n/4]$, (1) da $h\gg_{A,s}n(\log L)/(Lu)$ porque $(\log L)/u\to\infty$ y $\tau\ll1/L$. Si $a\ge n^{1+\eta}$ con $\eta>0$ fijo queda el orden $n/u$ incluso liberando las clases superiores a $n/y^\lambda$ para algún $\lambda>0$ suficientemente pequeño.

**Variante para esta familia sin el peso de Kumchev.** Usar $u_0=u$ y $z=y$. No se prohíben clases en el tramo bajo. Tomar $U=I_0=1$, completar solo en $(y,Z]$ y usar (2) únicamente con $d_0=1$. Se requiere $\Sigma(1)\gg Y$. Basta el teorema de Baker, Harman y Pintz en la [forma empleada en C-18](../exterior/alcance.md), para intervalos hacia atrás de longitud $v^{21/40}$. Se empaquetan intervalos sucesivos desde $x+Y$ y se pierde al final longitud a lo sumo $(x+Y)^{21/40}=o(Y)$. Esto proporciona la cota sin (5) ni (6) en su versión para módulos pequeños. Todos los demás pasos se hacen solo para los primos de $(y,Z]$, con producto del orden de $1/u$ para ese conjunto completo.

## 6. Qué se comprueba de modo finito

El programa comprueba con enteros y racionales una malla del margen de nivel, una expansión con coeficientes de ambos signos y el coste de sustituir la distribución real de las clases pequeñas. Distingue la población real de una hipótesis de densidad absoluta falsa en un ejemplo construido. El control de parámetros no verifica la distribución de Timoféev ni las restantes estimaciones asintóticas.

