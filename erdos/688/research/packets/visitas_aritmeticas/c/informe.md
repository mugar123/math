# C · Rigidez de valores enteros que conservan las congruencias

**B-380, sesión 2, 28 de diciembre de 2026.** Base `c1621ccf0ad643e8bd4fd43069f14e6a1e86197a`, versiones 179/16/370. Ficha en `f3bd24f376a167c43ddcf30b71b60054d5637a16`, catálogo 371. Prueba escrita. El fallo de (L) impondría la siguiente restricción. **(L) sigue abierta.**

## 1. Resultado

Usamos [B-379 D §1](../../contactos_consecutivos/d/informe.md) y [B-379 C (C2)](../../contactos_consecutivos/c/informe.md). Para $n=5^j$ elegimos una clase auténtica por primo en

$$
P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad
S=(R,2R],\quad R=n^{.4975}.
$$

Sean $D_A(x)$ los aciertos de $A$ en $x\in[1,n]$ y $s_A=\sum_{v\in A}1/v$. Una visita $(p,r,x)$ exige aciertos auténticos de $p\in P$ y $r\in S$. La masa es la proporción respecto de **todas** las visitas. Sean $V=\sum_x D_PD_S$ y $F=\sum_{D_T\le K}D_PD_S$, donde $K\ge 2$ es entero. Si (L) falla hay una sucesión con $K\to\infty$, $F=o(n/\log n)$ y $\sum_x(D_P+D_T-1)_+=o(n)$, tomando $K=i+2$, $\tau=c_0=1/i$ y $j$ creciente. La desigualdad siguiente se aplica a todas las elecciones, sin exigir la última condición.

Damos a cada primo $v$ una segunda clase $c_v\bmod v$ arbitraria, fija. Para cada $(r,x)$ elegimos libremente un entero $y=f_r(x)$ en un intervalo común de diámetro $H$. Retenemos cualquier parte de las visitas con

$$
 y\equiv c_p\bmod p,\qquad y\equiv c_r\bmod r .
$$

Se admite uno de estos dos regímenes.

* $H\le n^{.751}$ sin más condiciones.
* $H\le n^{.868}$ si por cada visita retenida hay **al menos un** $q\in T$ que acierta auténticamente en $x$ y cumple $y\equiv c_q\bmod q$.

Si $\rho$ es la masa retenida y $\rho_y$ la masa retenida en cada valor, entonces, uniformemente,

$$
 \frac F V\ \ge\ \rho-\sqrt{\max_y \rho_y}
     -\frac{s_T}{(K+1)s_P}-O(n^{-.00005}). \tag{C1}
$$

Por tanto, bajo el supuesto de fallo, $\max_y\rho_y\ge \rho^2-o(1)$. Retener $1-o(1)$ obliga a un solo valor salvo masa $o(1)$. Se permite cambiar $f_r(x)$ al variar $x$ en una misma pareja $(p,r)$. En el segundo régimen caben hasta $1+n^{.0025}$ valores por pareja. Lo que se exige es un valor común a los $p$ del mismo $(r,x)$.

## 2. Muchas etiquetas en cada valor útil

Por el teorema chino del resto, una pareja tiene $N_{pr}=n/(pr)+O(1)\gg n^{.1335}$ visitas. Por Mertens para $P,T$ y el teorema de los números primos para $S$, como en B-379 D §1, el total es $V\sim n s_Ps_S\asymp n/\log n$. Quitamos primero las visitas retenidas con $D_T\le K$, a coste a lo sumo $F$. Por la misma cuenta que en B-379 C (C2), el número $M$ de pares $(r,x)$ con acierto de $r$ y $D_T>K$ cumple

$$
 M\le\frac{\sum_x D_T D_S}{K+1}
 = \frac{n s_Ts_S+O(\#T\,\#S)}{K+1}
 \le V\left(\frac{s_T}{(K+1)s_P}+O(n^{-\epsilon})\right),
$$

donde $\epsilon=.00005$ y $.493+.4975=.9905$. En cada pareja llamamos fila al conjunto de sitios retenidos con un mismo valor $y$. Quitamos las filas de longitud menor que

$$
 m_p=\begin{cases}
 n^{.5025-\epsilon}/p & \text{en el primer régimen},\\
 n^{.132-\epsilon} & \text{en el segundo}.
 \end{cases}
$$

Se pierde masa $O(n^{-\epsilon})$, pues hay a lo sumo $1+H/(pr)$ valores posibles y $(pr+H)m_p\ll n^{1-\epsilon}$ en ambos casos.

Fijados $r,y$, sean $l$ las filas supervivientes. Descartamos a la vez las que satisfacen $l<m_p n^{-\epsilon}$. Sea $B(r,x)$ el número de estas últimas en $(r,x)$. Comparten un mismo $y=f_r(x)$ y dos filas distintas del grupo tienen a lo sumo un sitio común porque $pp'r>n$. Para cada fila descartada,

$$
 \sum_{x\ \mathrm{en\ la\ fila}}(B(r,x)-1)\le l-1<m_p n^{-\epsilon}.
$$

Como su longitud es al menos $m_p$, al sumar resulta $\sum B^2\le(1+n^{-\epsilon})\sum B$. Por Cauchy, $\sum B\le (1+n^{-\epsilon})M$. En las cuentas siguientes $l$ y las longitudes se miden antes de este último descarte.

Para cada $p$ sea $Y_p$ el conjunto de valores que quedan tras descartar las filas cortas y los grupos pequeños, reuniendo todos los $r$. Afirmamos que

$$
 \#Y_p\ll n^{.24865}. \tag{C2}
$$

En el primer régimen, cada $y\in Y_p$ lleva al menos $m_p n^{-\epsilon}-1$ primos distintos de $p$ en $P$ con $c_{p'}\equiv y\bmod p'$. Para cada $p'$ hay a lo sumo $1+H/(pp')$ valores compatibles con los dos primos. Así

$$
 \#Y_p\le\frac{\#P+Hs_P/p}{m_p n^{-\epsilon}-1}
 \ll (n^{.738}+n^{.751})n^{-.5025+2\epsilon}
 \ll n^{.2486}.
$$

En el segundo régimen escribimos $m=n^{.132-\epsilon}$. Para $y\in Y_p$ tomamos un $r$ testigo, de modo que $l\ge m n^{-\epsilon}$. Sea $U$ la unión de los sitios de sus $l$ filas y $N\ge lm$ su longitud total. La suma de los cuadrados de sus grados en $U$ es a lo sumo $N+l(l-1)$. Por Cauchy,

$$
 |U|\ \ge\ \frac{N^2}{N+l(l-1)}\ \ge\ \tfrac12 m^2 n^{-\epsilon} .
$$

Cada sitio de $U$ tiene un testigo entre los $q\in T$ con $c_q\equiv y\bmod q$. Uno de estos $q$ cubre a lo sumo $1+n/(qr)\ll n/(qR)$ sitios, pues $qr\ll n^{.9905}$. Luego

$$
 \sum_{q\in T,\ q\mid y-c_q}1/q
 \ \gg\ m^2 n^{-\epsilon}R/n=n^{-.2385-3\epsilon}.
$$

Al sumar en $y\in Y_p$, un mismo $q$ se cuenta a lo sumo $1+H/(pq)\le 1+n^{.010}$ veces por las segundas clases de $p,q$. Por tanto $\#Y_p\ll s_T n^{.2485+3\epsilon}$, como se quería. Aquí se usa la suma de pesos $1/q$, sin exigir una proporción mínima de las visitas auténticas de $T,S$.

## 3. De pocas posibilidades a un valor repetido

Elegir una visita al azar equivale, con error $O(n^{-.1335})$ en variación total, a elegir de forma independiente $p,r$ con leyes $\mu_p=(p s_P)^{-1}$ y $\nu_r=(r s_S)^{-1}$ y luego $x$ uniforme en la pareja. Usamos esta última ley. Fijado $r$, sean $a_{r,y}$ las probabilidades de quedar retenido tras los descartes y tomar valor $y$.

Para $p,p'$ dados, incluso iguales, hay a lo sumo $\#Y_p\#Y_{p'}$ primos $r$ que permitan dos valores distintos $y,y'$ en las respectivas filas. En efecto $r\mid y-y'$ y $0<|y-y'|\le H<R^2$. Tomamos dos visitas independientes con la ley condicional para $r$ fijo. Al promediar en $r$, por (C2) obtenemos

$$
 \sum_r\nu_r \sum_{y\ne y'} a_{r,y}a_{r,y'}
 \ll n^{.4973}\max_r\nu_r
 \ll n^{-.0002}\log n .
$$

En cada $r$ conservamos solo un $y_r$ de masa máxima. Si $A_r=\sum_y a_{r,y}$, la suma interior es al menos $A_r(A_r-\max_y a_{r,y})\ge(A_r-\max_y a_{r,y})^2$. El coste es $O(n^{-\epsilon})$ por Cauchy.

Sea $b_y=\sum_{r:y_r=y}\nu_r$, $u_y=\sum_{p:p\mid y-c_p}\mu_p$ y $m_y$ la masa final en $y$. Por independencia $m_y\le b_y u_y$. Tirar los $y$ con $u_y<n^{-.01}$ cuesta a lo sumo $n^{-.01}$. Dos valores distintos comparten como máximo dos $p$, pues tres darían producto mayor que $H$. La masa común es $O(n^{-.368})$. Hay menos de $\lceil 2n^{.01}\rceil$ valores restantes, ya que de otra forma la unión para esa cantidad de valores tendría masa al menos $2-O(n^{.02-.368})$. La misma desigualdad de inclusión y exclusión da $\sum u_y\le1+O(n^{-.348})$ sobre los restantes. En ellos,

$$
 \rho-F/V-\frac{s_T}{(K+1)s_P}-O(n^{-\epsilon})\le \sum m_y
 \le \sqrt{\max m_y}\sum\sqrt{b_y u_y}
 \le (1+O(n^{-.348}))\sqrt{\max m_y}.
$$

Por la variación total, $\max_y m_y\le\max_y\rho_y+O(n^{-.1335})$. Tras la raíz el error es $O(n^{-.06675})$, lo que prueba (C1).

## 4. Controles de alcance

* El cuadrado es ajustado en $\rho=1/2$. Repartir por separado $P,S$ en dos colores $0,1$ de masa recíproca normalizada $1/2+o(1)$, posible porque el átomo máximo tiende a cero. Usar cada color como segunda clase y tomar $f_r(x)$ igual al color de $r$. Retener cuando los colores coinciden da dos masas $1/4+o(1)$. Si se exige el testigo, bajo el supuesto de fallo basta colorear $T$ independientemente a cara o cruz. Para cada visita con $D_T>K$ la probabilidad de perderla por el testigo es a lo sumo $2^{-K}$. Por promedio alguna coloración cuesta $o(1)$ en total.
* El intervalo importa. Con $H=n$, segundas clases iguales a las auténticas y $f_r(x)=x$, se retiene todo en el primer modelo y $1-o(1)$ bajo el supuesto de fallo si se pide testigo. Cada valor lleva a lo sumo $\#P\,\#S/V=o(1)$.
* Para deducir (L) aún haría falta construir, desde una supuesta concentración, valores y clases admisibles con $\rho^2-\max\rho_y$ positivo y separado de cero. Dividir $x$ por un entero $h$ coprimo con $pr$ después de restar un único resto módulo $h$ solo representa una fracción $\le 1/h+1/N_{pr}$ de cada pareja. El primer paso pendiente es evitar esa pérdida manteniendo una sola segunda clase por etiqueta. No se obtiene un margen sobre $1/e$.

[El control](control.py) contrasta exponentes con enteros, filas con testigos efectivos, las 256 coloraciones binarias de un ejemplo y los divisores de cada diferencia del intervalo. Con `python3 -B control.py` y `python3 -B -O control.py` se obtuvo `CONTROL_OK` y código 0. Al añadir `--self-test` se amplía deliberadamente el diámetro hasta $37\cdot41=1517$. Ambos modos devuelven `VIOLATION:` y código 10. Se reprodujeron los siete controles de [B-379](../../contactos_consecutivos/comprobar.py), incluidas las alteraciones. Las pruebas finitas no deciden (L).
