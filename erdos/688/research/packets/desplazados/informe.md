# C-17 · El coste de liberar los primos pequeños en la frontera

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Dos resultados

Sea $\rho$ la función de Dickman, $L=\log n$, $t=\log L$, $\rho(u)=\kappa/L$, $y=n^{1/u}$ y
$$
 D=\rho(u-1)/\rho(u),\qquad Z=n^{1/4}y^{3/4}.
$$
Fijamos $0<\kappa_0<\kappa_1<\infty$ y $\kappa\in[\kappa_0,\kappa_1]$. Hay una clase por cada primo $y<p\le n$. Exigimos un centro entero $0\le b\le n$ solo para las clases de
$$
 \boxed{Z<p\le n/4.}
$$
Todos los demás primos admisibles eligen libremente. Llamamos $S$ al conjunto de los primos de $(y,Z]$ que **no** eligen la clase de $b$, $M=\sum_{p\in S}1/p$, $h$ al número de huecos en $[1,n]$ y $w=Lh/n$. Uniformemente para cualquier cota fija $w\le C$ probaremos
$$
 DM=O(1),\qquad
 2w\ \ge\ \kappa e^{D M}-1-o(1). \tag{1}
$$
En particular, si $h=o(n/L)$ es necesario $DM\le-\log\kappa+o(1)$. Así se excluye cualquier $\kappa>1$ fijo bajo la restricción indicada.

Para $|\kappa-1|\le Kt/L$ con $K$ fijo se conserva el siguiente orden. Sea
$$
 H(z)=-z\log z-(1-z)\log(1-z),\quad A(z)=1-\gamma+H(z)-\log2,\quad
 B(z)=2H(z)-1-\log2,\qquad a_*=(5-\sqrt 2)/12.
$$
Con $\gamma$ la constante de Euler, $F_*=\kappa-1+\kappa A(a_*)D/L+B(a_*)/L$, se cumple
$$
 2w\ \ge\ F_*+(1-o(1))\kappa(e^{D M}-1)-o(1/L) \qquad(w\le C). \tag{2}
$$
Para $b=\lceil n/2\rceil$ se puede reemplazar $a_*$ por $1/2$. Se distingue el error multiplicativo del término de desplazamientos del error aditivo. En particular, para $\kappa=1$ y cualquier elección de las clases, incluso sin suponer $w\le C$,
$$
 h\ge (0,16974726\ldots-o(1))\,\frac{n\log\log n}{\log^2 n}.
$$
Si además $h=O(nt/L^2)$, se requiere $M=O(1/L)$. Las conclusiones también son válidas si se impone el centro ya a partir de $n^{1/4}$, pues las clases adicionales fijadas no entran en $S$.

Se usan dos lemas escritos del proyecto. El primero es (1) y (2) de [C-19](../nivel/informe.md) sobre distribución y supervivencia. El segundo es la cuenta para $S=\varnothing$ de [C-14](../frontera_centro/informe.md) con [las precisiones de su revisión](../frontera_centro/alcance.md). Se explicitan las partes que deben modificarse con $S\ne\varnothing$. No se supone la construcción para $\kappa<1$. Esta restricción sobre las clases no permite concluir que el exponente general de Erdős 688 tienda a cero.

## 2. Herramientas y reducción a pocos cambios

Por el §2 de C-14, $u\sim t/\log t$ y $D=t+u+o(u)$, uniformemente en un compacto de valores de $\kappa$. El mismo cálculo da para $n^{7/10}\le X\le n$ y $v=\log X/\log y$
$$
 \Psi(X,y)=(1+o(1))X\rho(v),\qquad
 \rho(u-j)/\rho(u)=(1+o(1))D^j\quad(j\ge1\text{ entero fijo}). \tag{3}
$$
En la primera estimación se aplica (1.6) y la proposición A.5 de [Gorodetsky](https://doi.org/10.1017/prm.2023.115) directamente en $0{,}7u\le v\le u$, donde $-\rho'(v)/\rho(v)=O(\log u)$. La segunda se obtiene multiplicando los cocientes consecutivos $(u-i)(-\rho'(u-i)/\rho(u-i))$, asintóticos a $u\log u$. Si $X$ es un múltiplo fijo positivo de $n/d$ para $d\le n^{3/10}$, $X\le n$, el mismo argumento vale con $v\ge0{,}69u$. Además $\rho(v)=(1+o(1))\rho(v_d)$ en ese caso, con $v_d=u-\log_y d$. Esto último es uniforme para el múltiplo en un compacto de $(0,1]$.

Sea $M_{>}=\sum_{p\in S,\ p>y^2}1/p$. En una dirección desde $b$ hay sitio para todas las distancias hasta $n/3$. Usamos los números $pm\le n/3$ con $p\in S$, $p>y^2$ y $m$ liso hasta $y$, **sin** imponer paridad por ahora. El único factor mayor que $y$ es $p$, cuya clase se ha movido. Las clases fijas no alcanzan estas posiciones. Para cada $q\in S$ la prohibición en distancias es una clase no nula módulo $q$. Por (3) hay en total $\gg nt^2 M_{>}/L$ candidatos. La criba inferior (2) de C-19 deja por lo menos
$$
 c\frac nL \frac{t^2}{u^2}M_{>} -O(n/L^4)\qquad (c>0)
$$
que deben ser huecos o cubiertos por primos mayores que $n/4$. Incluso sin paridad, estos últimos tienen capacidad $\le4\pi(n)=O(n/L)$. Al suponer $w\le C$ se sigue que
$$
 M_{>}=O(u^2/t^2)=o(1),\qquad
 M\le\log 2+o(1)<1.
$$
Aquí usamos Mertens entre $y$ y $y^2$. Esta desigualdad estricta permite dejar la criba inferior y pasar a una cota por la suma individual de las pérdidas.

## 3. Obligaciones adicionales y término exponencial

Consideremos todos los $d$ con $1<d\le n^{3/10}$ y todos los factores en $S$, permitiendo repeticiones. Escribamos $\mathcal D$ para ese conjunto y
$$
 \Omega=\sum_{d\in\mathcal D}\frac{L\rho(v_d)}d.
$$
Para cada $d$ tomamos en las dos direcciones las distancias $dm$ con $m$ liso **impar** hasta $y$. Son impares, no las cubre una clase fija y no se repiten ni entre sí ni con las distancias lisas o primas mayores que $n/4$. En efecto $d$ recoge toda la parte de la distancia con factores mayores que $y$. El borde izquierdo puede perder la posición 0 una vez en total.

Afirmamos que el número $T_+$ de estas posiciones que sobreviven a los aciertos de $S$ satisface
$$
 \frac{2L}n T_+\ \ge\ (1-M-o(1))\,\Omega-O(L^{-3}). \tag{4}
$$
Para la cuenta sin exclusiones y una longitud $zn$, $0\le z\le1$, se usa $\Psi(zn/d,y)-\Psi(zn/(2d),y)=(z/2+o(1))(n/d)\rho(v_d)$. Para $z\ge\epsilon$ con $\epsilon>0$ fijo esto es (3), y por monotonía en $z$ y luego $\epsilon\downarrow0$ es uniforme hasta cero, incluso para el parámetro $d$ variable. Se suman $z=b/n,1-b/n$.

Para un $q\in S$ que divide a $d$ no hay pérdida. Para los demás se excluye una clase reducida de $m$ por cada dirección. En la resta de lisos totales menos pares se aplica (1) de C-19 dos veces, la segunda a la clase dividida por 2. Para evitar intervalos cortos y el extremo $X<n^{7/10}$ se puede **ampliar** el prefijo en cada dirección reemplazando $z$ por $\max(z,\epsilon)$ y tomando $d\le n^{3/10}$. Si aun así $X<n^{7/10}$, el argumento del §2 de C-19 sirve literalmente para $X\ge n^{0{,}69}$, pues solo usa $X$ de tamaño potencia fija y, en la variante sin $p$, no hay condición de tamaño sobre ese factor. En concreto, para $B=4$ los módulos requeridos satisfacen
$$
 Z=n^{1/4+o(1)}\le \sqrt X/L^{C(4)}
$$
en ambas evaluaciones, también al dividir por dos. El error agregado para cada $d$ es $O_\epsilon((n/d)L^{-4})$ con constante que se puede tomar absoluta, pues se usa $X\le n/d$ y el umbral en la desigualdad anterior rige una vez fijado $\epsilon$. El principal se acota multiplicando el recuento en los prefijos ampliados por $\sum_{q\in S}1/(q-1)\le M(1+O(1/y))$. Como
$$
 \sum_{d\in\mathcal D}1/d\le\prod_{p\in S}(1-1/p)^{-1}=O(1),
$$
al sumar y dejar $\epsilon\downarrow0$ se obtiene (4). De forma equivalente se puede usar $\epsilon=1/L$ desde el inicio. En ese caso $X\ge n^{7/10}/(2L)$, la extensión de (3) es uniforme pues $|\log z|\le t+\log2$ y $t\log u/\log y=o(1)$.

La capacidad de toda la banda final implica $T_+\le h+4\pi(n)$. Como $1-M$ está separado de cero, se tiene $\Omega=O(1)$. Los términos $d=p$ dan
$$
 \Omega\ge \kappa D M,\qquad
 \Omega\ge(1+o(1))\kappa D^2 M_{>}.
$$
En particular $DM=O(1)$ y $M=o(1)$, así que el factor de (4) se vuelve $1-o(1)$.

Sea $M_0=M-M_{>}$. Para cada $j\ge1$ fijo se pueden tomar **todos** los productos de $j$ factores en $S\cap(y,y^2]$, pues son $\le y^{2j}\le n^{3/10}$ eventualmente. Cada uno tiene como máximo $j!$ ordenaciones. Por monotonía de $\rho$ y (3), este nivel aporta al menos $(1-o(1))\kappa (D M_0)^j/j!$ a $\Omega$. Los conjuntos de productos de distinto orden son disjuntos. Para $0\le x\le C'$ fijo, el resto de la serie de $e^x-1$ tras el término de orden $J$ es $\le x\sum_{j>J}(C')^{j-1}/j!$. Por ello el paso al límite conserva una estimación relativa aunque $DM_0$ sea muy pequeño. A esto se añaden los términos $d=p>y^2$, que por sí solos aportan $\gg D^2 M_{>}$. Como $e^{D M}-e^{D M_0}\ll D M_{>}$, resulta
$$
 \Omega\ge(1-o(1))\kappa(e^{D M}-1). \tag{5}
$$


## 4. Paridad de la lista original

Sea $T_0$ el número de posiciones de distancia lisa impar o prima mayor que $n/4$, contado **antes** de las exclusiones de $S$. Sea $R$ el número de esas posiciones cubiertas por $S$. Afirmamos que
$$
 \frac{L}n R\ll M+L^{-3}. \tag{6}
$$
Para los lisos se puede mayorar por el total hasta $n$, sin paridad, en ambos sentidos, y aplicar (1) de C-19 como en (4) con $d=1$. Para los primos en cada sentido se excluye una clase reducida por cada $p\in S$. Por Brun–Titchmarsh en su forma usual, $\pi(n;p,a)\le2n/((p-1)\log(n/p))$ para $(p,a)=1$ y $n>p$. Aquí $\log(n/p)\gg L$ pues $Z\le n^{3/10}$. Basta, por tanto, la cota de unión. También bastaría la versión con una constante absoluta en vez de 2.

Pongamos $a=\min(b/n,1-b/n)$ y $C_0=\pi(n)+\pi(n/2)-2\pi(n/4)$, la capacidad en una paridad de la banda $p>n/4$. Aplicando (5) de C-14 a la lista original y añadiendo las obligaciones disjuntas de (4) queda
$$
 h\ge T_0-C_0+T_+-R,\qquad
 2w\ge \frac{2L}n(T_0-C_0)+(1-o(1))\Omega-O(L^{-3}). \tag{7}
$$
Aquí (6) se absorbe usando $\Omega\ge\kappa D M$ y $D\to\infty$. La estimación elemental del término original, uniforme en $b$, es
$$
 \frac{2L}n(T_0-C_0)=\kappa-1+2(1/4-a)_++o(1).
$$
En efecto, la lista lisa impar aporta $(\kappa/2+o(1))n/L$ por (3) y la diferencia entre las distancias primas y la capacidad se calcula por el teorema de los números primos como en C-14. Con (5) ya queda probado (1).

## 5. Conservación de la constante de segundo orden

Supongamos $|\kappa-1|\le K e$ con $e=t/L$. Ahora los restos en la última estimación son $O(e)$ por el §2 de C-14. En particular $|F_*|\le C_1 e$, y (7) da para cierta constante $C_2>0$
$$
 2w\ge -C_2 e+(1-o(1))\Omega.
$$
Para evitar problemas de uniformidad cuando $w/e$ está sin acotar, separamos dos casos.

**Si $w\le\sqrt e$**, la estimación anterior y la versión con $(1/4-a)_+$ dan
$$
 \Omega=O(w+e),\quad M\ll(w+e)/D,\quad a\ge1/4-O(w+e).
$$
Asignamos una sola clase final a cada posición original que cubra alguna de ellas. Se asignan al menos $T_0-R-h$ posiciones. El número de plazas sin usar **para la lista original** es a lo sumo $C_0-T_0+R+h=O((w+e)n/L)$, por (6) y la cota para $T_0-C_0$. Puede haber otras posiciones cubiertas por las mismas clases. La cuenta de plazas no necesita sumarlas.

Así, para los primos en $(n/4,n/2]$ todos salvo $O((w+e)n/L)$ reciben dos posiciones de la lista original, a distancia $2p$. Repetimos la cuenta de extremos del §4 de C-14, con los errores de capacidad $O(w+e)$. Detallamos las cotas para no presuponer la estabilidad del paso geométrico. Normalizamos el intervalo a longitud uno y reflejamos si es preciso para situar el centro en $a$. Damos a cada pareja peso $L/n$. La masa de parejas es $1/4+O(w+e)$ y la suma ponderada del coste $x+1-z$ para extremos $x<z$ es $1/16+O(w+e)$, por sumación parcial del teorema de los primos. Esos extremos están en mitades distintas. La densidad de la lista inicial se puede integrar sobre cualquier intervalo con error $O(w+e)$ usando
$$
 g_d(s)=1/2+1_{\{s<d\}}+1_{\{s>1/2+d\}},\qquad d=(a-1/4)_+.
$$
Esto se sigue de las estimaciones uniformes de prefijos de lisos impares y de primos de C-14. Al reemplazar $a$ por $\max(1/4,a)$ se cambian longitudes por $O(w+e)$.

Por integración de las colas del coste, el extremo derecho aporta al menos $\int_0^{1/6}(1/4-3r/2)\,dr-O(w+e)=1/48-O(w+e)$. Si $d<1/6$ el izquierdo aporta al menos
$$
 \int_0^{1/2-2d} (1/4-r/2-\min(r,d))\,dr-O(w+e)
 =1/16-d/2+3d^2/2-O(w+e).
$$
La comparación da $72d^2-24d+1\le O(w+e)$ y $a\ge a_*-O(w+e)$, también inmediato para $d\ge1/6$. La lista original se ha usado como **cota superior** de las posiciones disponibles en cada prefijo, de modo que restar algunas de ellas no invalida el cálculo.

En (7) podemos ahora usar la estimación de dos términos para $T_0-C_0$ del §3 de C-14, válida al estar $a$ separado de cero. La función $H$ crece hasta $1/2$ y tiene derivada acotada en un entorno de $a_*$. Resulta
$$
 (2+O(e))w\ge F_*+(1-o(1))\Omega-o(1/L)-O(e^2).
$$
Se puede tomar la constante del término que multiplica $w$ positiva. Dividir por $1+O(e)$ mantiene el término $F_*$ salvo $O(e^2)=o(1/L)$, y mantiene el factor $1-o(1)$ de $\Omega$.

**Si $w>\sqrt e$**, la cota $2w\ge-C_2 e+(1-o(1))\Omega$ da
$$
 (2+(C_1+C_2)\sqrt e)w \ \ge\ F_*+(1-o(1))\Omega.
$$
Al dividir se cambia $F_*$ en $O(e^{3/2})=o(1/L)$. Esto completa ambos casos. Sustituyendo (5) obtenemos (2). En el centro medio, $a=1/2+O(1/n)$ directamente, sin necesidad de la comparación de costes.

Por último, cuando $w>C$ con, por ejemplo, $C=1$, la cota global de huecos indicada para $\kappa=1$ es automática. Con $w\ll e$, (2) da $DM=O(e)$ y $D\sim t$. Todas estas deducciones son asintóticas. No dan un umbral numérico en $n$.

## 6. Controles

El verificador construye la lista original y la lista adicional por productos en instancias finitas. Comprueba inclusión, no repetición y las exclusiones de los dos tipos de clases antes de usar la capacidad global. Repite con clases elegidas por el centro, aleatorias y con una selección por número de posiciones pendientes. El ensayo adversario borra del recuento las posiciones originales rescatadas por las clases cambiadas y exige una desigualdad de listas que en general es falsa. Las pruebas sobre $\rho$, los módulos grandes y los errores analíticos corresponden al argumento escrito.

