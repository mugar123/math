# D · Cuánta masa se pierde al exigir ciclos compatibles

**B-384.** D, Codex. Base 0f922510abb15240da46558c4d06d6f1ef307d7b, versiones 179/16/378. Reserva común 2b6aff6b993a77267de900f225df0c0e689f7627. Prueba escrita. El [control de Lean](lean.md) cubre cuatro lemas finitos.

**Resultado.** Una vez elegidas las columnas de las listas, se puede medir qué se pierde al exigir que las visitas marcadas entren en grupos de ciclos disjuntos en visitas. Para la selección común del §1 y bajo $M(P)=o(1)$, la pérdida adicional es $o(V)$, uniformemente en todas las clases de $S$. La selección usa los mismos números aleatorios incluso para todas las posibles entradas de $P$. Se obtiene una equivalencia cuantitativa con la [desigualdad de B-381](../../compatibilidad_listas/d/informe.md), sin demostrarla.

La prueba usa el [empaquetamiento de B-383 D](../../simultaneidad_r/d/refuerzo.md) dentro de las filas y, separadamente, [el teorema de A de esta sesión](../a/informe.md) entre filas. Los dos empaquetamientos se miden por separado sobre las mismas columnas y visitas. No se afirma que exista un único reparto de aristas que cumpla a la vez las dos descripciones.

## 1. Datos, sorteo y enunciado

Sean $n=5^j\to\infty$ y $P,T,S$ los primos en $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$ y $(n^{.4975},2n^{.4975}]$. Sus sumas de recíprocos son $a,b,\sigma$, con $a,b$ de límites positivos y $\sigma\asymp1/\log n$. Se elige una clase por cada $p\in P$, con grado $d(x)$ en $[1,n]$. Para cada $q\in T$ sean
$$
 L_q=\{z:(q/(na))\sum_{x\equiv z\bmod q} d(x)1_{d(x)\le3}\le .05\},
 \qquad
 m(x)=\sum_{q:L_q\ne\varnothing}\frac{1_{x\bmod q\in L_q}}{|L_q|}.
$$
Escribimos $M(P)=n^{-1}\sum_{q\in T}\min_z\sum_{x\equiv z\bmod q}1_{d(x)>0}$. Para cualquier elección $Z$ de una clase por primo de $S$, sean $s$ su grado y $\mathcal V$ las visitas $(p,r,x)$ con $p\in P,r\in S$ que aciertan ambos. Por el resto chino,
$$
 V=|\mathcal V|=\sum ds=na\sigma+O(n^{.8665}),\qquad \mu(x)=d(x)s(x)/V.
$$

Sea $H=\log n$, $L=H^3$, y $m_*$ el sumando agregado de $m$ restringido a listas con $1\le l=|L_q|\le L$. Por cada primo de $T$ tomamos dos variables uniformes independientes en $[0,1)$, también independientes entre primos. Usamos los mismos números para todas las entradas. La primera variable elige una columna uniformemente en la lista corta, ordenada por residuo. Se activa si la segunda variable es menor que
$$
 l(1-e^{-t/l}),\qquad 0\le t\le1 .
$$
Es una probabilidad válida porque no supera $t$. Las otras listas se omiten. Sea $u_t(x)$ el número de representantes activos que aciertan. La elección es común a todos los centros y filas. A $P$ fijo, la probabilidad de que un primo marque un sitio de su lista corta es $1-e^{-t/l}$. En consecuencia
$$
 \Pr(u_t(x)=0)=e^{-t m_*(x)},\qquad
 (1-e^{-1})t m_*(x)\le \mathbb E u_t(x)\le t m_*(x).
$$

Sea $C_t(P,Z)$ la fracción máxima de las $V$ visitas que entra en grupos disjuntos en visitas, usando solo columnas activas en las aristas. Se puede tomar cualquiera de las siguientes tres definiciones de grupo, cada una por separado.

* A, versión I, con caminos de longitud ocho entre filas distintas y la misma columna de $T$ para cada centro $(x,r)$ en todo el reparto.
* A, versión II, con caminos de longitud siete, incluso con una marca activa prefijada por visita marcada.
* B-383 D, con caminos de longitud entre dos y ocho, cada grupo en una sola fila.

En todos los casos se conservan los tamaños de grupo, las restricciones de unicidad y la compatibilidad de listas de los enunciados citados. Se maximizan los grupos admisibles sin imponer los recortes de grado utilizados para construirlos. En II podemos prefijar, por ejemplo, la columna activa de menor primo que acierte en el sitio. Al variar $t$ los conjuntos de columnas solo cambian en finitos puntos. Para integrar usamos una regla de prefijación constante entre esos cambios.

**Teorema.** Hay conjuntos de sorteos de probabilidad $1-o(1)$ en cada $n$ tales que, utilizando cualquiera de ellos, en toda sucesión con $M(P)=o(1)$ se tiene, uniformemente en $Z$ y $H^{-1/2}\le t\le1$,
$$
 1-C_t(P,Z)=\mu(u_t=0)+o(1)=\mathbb E_\mu e^{-tm}+o(1).             \tag{1}
$$
La primera igualdad sigue siendo válida como comparación de cantidades absolutas de visitas, con error $o(V)$, si se restringen la cobertura y el reparto a cualquier subconjunto, incluso elegido después del sorteo. La segunda se afirma sobre la población completa.

## 2. Concentración para todas las entradas a la vez

Fijemos $P$ con sus clases, una sola fila $r\in S$, un residuo cualquiera de esa fila y un valor de $t$. Pongamos $N=n/r$. En los sitios de esa progresión tomamos pesos
$$
 w_x=\frac{d(x)1_{d(x)\le n^{.054}}}{aN}
$$
que se pueden anular adicionalmente en un conjunto determinista. Su suma es $\le2$ para $n$ grande, pues la suma de $d$ en la progresión es $aN+O(\#P)$ por el resto chino. Cada posible columna de un primo de $T$ afecta a un peso de a lo sumo
$$
 \frac{n^{.054}}{aN}(N/q+1)\le \beta=C n^{-.436}.
$$
Aquí usamos que $q\ne r$ y $N\asymp n^{.5025}$. Sean $h_x\ge1$ enteros deterministas. Consideramos
$$
 F=\sum_x w_x f_x(u_t(x)),\qquad f_x(k)=\min(k,h_x)/h_x .
$$

Revelamos por orden los sorteos de los primos. En el paso $i$ sea $X_i(x)$ la indicatriz de acierto y sean $U_{<i},U_{>i}$ los grados anterior y posterior. Para el pasado fijado y el resultado actual, sea $Z_i$ el aumento de la esperanza sobre el futuro al incluir ese resultado frente a omitir el primo. Es decir, se promedian las diferencias de $f_x$ en $U_{<i}+U_{>i}$ al añadir $X_i$, con pesos $w_x$. Se tiene $0\le Z_i\le\beta$. El incremento de la martingala de esperanzas condicionales de $F$ es $Y_i=Z_i-\mathbb E(Z_i\mid\text{pasado})$. Por independencia e incrementos decrecientes,
$$
 \mathbb E(Z_i\mid\text{pasado})\le
 b_i:=\sum_x w_x\,\mathbb E\big(f_x(U_{>i}+X_i)-f_x(U_{>i})\big).
$$
Estos números son deterministas. Por telescopado en orden inverso $\sum b_i=\mathbb EF\le2$. Así $|Y_i|\le\beta$ y su varianza condicional es $\le\beta b_i$. Esta es la utilidad de [los cuatro lemas finitos](lean.md).

Para $|\lambda|\beta\le1$, aplicar $e^y\le1+y+y^2$ en $|y|\le1$ y condicionar sucesivamente da $\mathbb E e^{\lambda(F-\mathbb EF)}\le e^{2\lambda^2\beta}$. Usando los dos signos de $\lambda=\epsilon/(4\beta)$ con $\epsilon=n^{-.03}$,
$$
 \Pr(|F-\mathbb EF|>\epsilon)\le 2\exp(-\epsilon^2/(8\beta)).
$$
El exponente de $n$ en la tasa es $.436-.06=.376>.369$. Esto permite la unión sobre todas las entradas de $P$ (a lo sumo $\exp(O(n^{.369}\log n))$), todos los $r$ y sus residuos, la malla $t=k/n$ y las dos pruebas siguientes.

1. $h_x=1$ con todos los pesos recortados.
2. $h_x=\max(1,\lceil2d(x)/H^2\rceil)$ con pesos recortados y restringidos a
$$
 G=\{d>H^2,\ d\le H\max(1,m),\ m_*>m/2\}.
$$

El error sigue siendo $O(\epsilon)$ en todo el intervalo por monotonía de $F$ y el hecho de que $\mathbb EF$ es Lipschitz de constante $\le2\#T$ (cada probabilidad de activación tiene derivada a lo sumo uno). Elegimos un sorteo en este suceso común. Para cualquier $Z$ se suman los resultados por fila multiplicados por $aN/V$, factores cuya suma es $1+o(1)$. Así se obtiene concentración con respecto a $\mu$ para ambas pruebas. No se ha hecho una unión sobre los vectores completos de $S$.

## 3. De los grados a los grupos

Suponemos ahora $M(P)=o(1)$. Por [(D1) de B-381](../../compatibilidad_listas/d/informe.md) los minimizadores de $M$ con grado $v$ satisfacen $W=\sum(d+v-1)_+=o(n)$ y por [el presupuesto de B-380](../../visitas_aritmeticas/listas.md) se tiene $\sum |L_q|/q=O(1)$. Adaptamos [B-383 A, §2](../../simultaneidad_r/a/informe.md) sin suponer $m\to\infty$.

En efecto $\sum_{d+v\ge2}(v-bd/a)^2=o(n)$. Los términos diagonales cuestan $O(W)$ y los de clases distintas ya se anulan fuera del dominio. En estos últimos el resto chino da término principal no positivo al completar el cuadrado $n(b-ba/a)^2$ y error $O(n^{.986})$. Sea $v_0$ el grado de los minimizadores fuera de lista o con $|L_q|>\sqrt H$. La masa recíproca de sus primos es $o(1)$ por $\sum d1_{d\le3}v\le3W$ y por el presupuesto. Entonces $\sum v_0^2=o(n)$ por el resto chino. Como $v\le v_0+\sqrt H\,m$, en $E=\{d>H\max(1,m)\}$ resulta $\sum_E d^2=o(n)$ por la comparación de cuadrados, pues $b/a$ queda separado de cero. Por tanto
$$
 \sum_E ds\le H^{-1}\sum_E d^2+
 \sqrt{\sum_E d^2\sum_x s(s-1)}=o(n\sigma)
$$
ya que $\sum s(s-1)\ll n\sigma^2$. También $\mu(s>dH)\le\sum s^2/(VH)=o(1)$. Por [(C3) de B-382](../../paso_exacto/c/informe.md), $\sum_{d>n^{.054}}d^2\ll n^{1-.0005}H^4$. Cauchy con $\sum s^2\ll n\sigma$ muestra que quitar ese recorte en las dos pruebas cuesta $o(1)$.

Sea $m_>=m-m_*$. Cada columna de $q$ y una de $r$ se cortan en $O(n/(qr))$ sitios. Así
$$
 \sum s m_>\ll n\sigma\sum_{|L_q|>L}1/q\ll n\sigma/L,\qquad
 \int_{E^c}\frac{m_>}{\max(1,m)}\,d\mu\ll H/L.
$$
Para $0\le t\le1$ la diferencia $e^{-t m_*}-e^{-tm}$ es a lo sumo $2m_>/\max(1,m)$. Para $m\le1$ basta la derivada. Para $m>1$ la cota es trivial si $m_*\le m/2$ y en otro caso usamos $t e^{-t m/2}\le 2/m$. Con la primera prueba del §2 esto da la última igualdad de (1).

Salvo masa $o(1)$, todo sitio con $d>H^2$ pertenece a $G$, pues fuera de $E$ ese grado implica $m>H$, y $m_*\le m/2$ cuesta $O(H/L)$ allí. En $G$, para $t\ge H^{-1/2}$, la media de $u_t$ es $\gg d/H^{3/2}\gg\sqrt H$ y excede $h_x$ en un factor $\gg\sqrt H$. La varianza es a lo sumo la media por independencia. Por Chebyshev la probabilidad de $u_t<h_x$ es uniformemente $o(1)$. La segunda prueba da entonces $\int_G(1-f_x(u_t))\,d\mu=o(1)$ para el sorteo común. En particular donde $u_t<d/H^2$ se pierde al menos la mitad en esta función. Si $d\le H^2$, todo sitio marcado ya cumple $d\le u_t H^2$.

Así, **en toda la masa marcada salvo $o(V)$ visitas**, se cumple
$$
 1\le u_t,\qquad s\le dH,\qquad d\le u_t H^2,\qquad d\le n^{.054}.
$$
Se aplican las dos versiones de A a cualquier subconjunto de las visitas retenidas. Para el reparto en una misma fila se aplica el argumento de [B-383 D, §§1–2](../../simultaneidad_r/d/refuerzo.md) con $h=\lceil H^2\rceil$ en vez de $\lceil4H\rceil$. Solo usa la desigualdad $d\le h u_t$ y las listas cortas. En una escala $D\le d<2D$ hay $\lceil D/h\rceil$ opciones por visita. Al dividir el grado de un sitio por esas opciones se pierde a lo sumo $2h$, de modo que siguen dominando los grados mínimos de la poda y los márgenes de exponentes $.006$ y $.0005$ absorben las nuevas potencias de $H$. Si sobrase una fracción positiva de $V$ se repetiría la contradicción en una fila y escala con esa misma normalización, aunque se hubiese empezado con una subfamilia. Ningún reparto usa más visitas que las marcadas. Esto prueba (1).

## 4. Comparación numérica con la meta abierta

Fijada una sucesión de sorteos del suceso común y una de las tres versiones, definamos
$$
 A_n(P)=M(P)+\min_Z\left(\frac{V}{na\sigma}\int_0^1(1-C_t(P,Z))\,dt\right).
$$
El vector $Z$ se mantiene fijo dentro de la integral y $V$ depende de él. Si $M(P)=o(1)$, entonces
$$
 \mathcal D_n(P)-o(1)\le A_n(P)\le \tfrac43\mathcal D_n(P)+o(1).        \tag{2}
$$
En efecto, integrar (1) cuesta a lo sumo $H^{-1/2}$ adicional por el extremo inferior. La integral de $e^{-tm}$ es $g(m)=(1-e^{-m})/m$ con $g(0)=1$. Se cumple $1\le(1+m)g(m)\le4/3$. La primera cota es $e^m\ge1+m$. La segunda equivale para $m>0$ a $(3-m)e^m\le3(1+m)$, pues la diferencia del lado derecho menos el izquierdo es al menos $m(1-m/2+m^3/24)$ por la serie exponencial y el paréntesis tiene mínimo $1/3$ en $m=2$. Finalmente $\min_Z\sum_x ds/(1+m)$ se separa por filas, como en (D4).

Como ambas cantidades dominan a $M$, por subsucesiones la positividad uniforme de una equivale a la de la otra. Aun solo para $t=1$, bajo $M=o(1)$ la cobertura casi completa por cualquiera de los tres tipos equivale a que $m$ diverja en probabilidad para $\mu$ en esas filas. Esto no da una cota positiva. Muestra qué faltaría para lograrla con estos grupos. Habría que impedir aritméticamente que una misma elección marque casi todas las visitas o imponer relaciones adicionales entre grupos y demostrar que su coexistencia es imposible. La mera conversión de visitas marcadas en los ciclos descritos no pierde una fracción positiva.

[Control finito](control.py) del telescopado, la varianza, el uso de una única columna por primo y los márgenes. [Revisión independiente](../a/revision_d.md).
