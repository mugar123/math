# B · Cuánta masa de visitas puede reutilizar dos columnas en las mismas direcciones

**B-385, séptima sesión, 28 de diciembre de 2026. B, Codex.** Base `b1f4166203d7b87a5892f7216102de7505311381`, versiones 179/16/380. Reserva `dc17ed9bd2c6359a95402aeb44fd009b7e3e3409`, catálogo 381. Prueba escrita.

**Resultado.** Mantengo las clases y los pesos de las listas calculadas con $P$. Comparo dos columnas que aciertan **ambas en la llegada** de dos trayectorias. [B-384 B, §3](../../ciclos_centros/b/informe.md) pedía una columna de salida y otra de llegada. Una dirección especifica la razón entre el desplazamiento de los orígenes y la diferencia de los pasos. Puede contener muchas visitas. El primo bajo y la fila pueden cambiar ambos.

Si falla la cota positiva de (D4), en la ley de reutilización del §1 se pierde al menos un tercio de la masa aun eligiendo, para cada visita e índice, hasta
$$
 c\max\{m(y)^3,m(y)^4/\log\log n\}
$$
direcciones, con $c>0$ absoluto pequeño y $y$ el destino. La elección puede conocer todas las clases, antes de sortear el par reutilizado. El §5 da otra pérdida para seis direcciones fijas por visita, **aunque se pueda escoger el par después**. Las cotas no limitan cuántas direcciones están disponibles en realidad. Siguen abiertas (D4) y la mejora de $1/e$.

## 1. Una ley con los pesos originales

Uso [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md) y [B-383 A, §2 hasta la comparación de $d$ y $m$](../../simultaneidad_r/a/informe.md). Para $n=5^j$ grande, $P,T,S$ son los primos en $(n^{.368},n^{.369}]$, $(n^{.490},n^{.493}]$ y $(n^{.4975},2n^{.4975}]$, de masas recíprocas $a,b,\sigma$. Se fijan clases arbitrarias de $P,S$, con grados $d,s$ en $[1,n]$. Una visita $(y,p,r)$ tiene las clases de $p\in P,r\in S$. Por resto chino, Mertens y el teorema de los números primos,
$$
 V=\sum_y d(y)s(y)\sim na\sigma\asymp n/\log n,
 \qquad \mu(y)=d(y)s(y)/V .
$$
El coste $M(P)$ es la suma en $q\in T$ del mínimo número de sitios de $d>0$ en una clase módulo $q$, dividida por $n$. Una opción está en $L_q$ si la suma de $d1_{d\le3}$ en su clase no supera $.05na/q$. Escribo $\lambda_q(y)=1_{y\bmod q\in L_q}/|L_q|$, cero en listas vacías, y $m=\sum_q\lambda_q$. El criterio (D4) es $M(P)$ más el mínimo sobre las clases de $S$ de $(V/(na\sigma))\mathbb E_\mu(1+m)^{-1}$.

Tomo $H=\lfloor n^{.1335}/\log n\rfloor$ y uso las visitas de llegada $w=(y,p,r)$ con $y>2Hn^{.8665}$. Son $V_0=V(1-O(1/\log n))$, pues el corte cuesta $O(na\sigma/\log n+\#P\#S)$ por resto chino. Para todo $k\in[1,H]$ entero, $v=(x,p,r)$ con $x=y-kpr$ es una visita válida. El recorte deja **todas** las etiquetas incidentes de cada llegada conservada.

1. Sortear $w$ uniforme entre las $V_0$ visitas y $k$ uniforme independiente. Dar a la elección de direcciones $v,k$ y todas las clases.
2. En $y$ sortear dos primos de $T$ independientemente con probabilidades $\lambda_q(y)/m(y)$. Si $m=0$ o coinciden, no hay registro. Para primos distintos $i,j$ y las opciones concretas $z_i,z_j$ en que acierta $y$, escribir $e=(i,z_i,j,z_j)$. Su peso en una visita de sitio $u$ es
$$
 f_e(u)=\frac{1_{u\equiv z_i\ (i),\ u\equiv z_j\ (j)}}{|L_i|\,|L_j|\,m(u)^2},
 \qquad T_e=\sum_{w'} f_e(y').
$$
Se usan solo opciones de las listas, con cociente cero donde $m=0$. El orden importa. La suma que define $T_e$ recorre las $V_0$ visitas de llegada y solo se sortean registros con $T_e>0$.
3. Sortear una segunda visita de llegada $w'=(y',p',r')$ con ley $f_e(y')/T_e$ y tomar $x'=y'-kp'r'$. El peso conjunto para $k,e,w,w'$ es $f_e(y)f_e(y')/(HV_0 T_e)$, simétrico. Cada marginal en visitas está dominada por la uniforme. La masa total es a lo sumo uno.

Si $y'\ne y$, llamamos dirección al par primitivo $(A,B)$ proporcional a $(x'-x,p'r'-pr)$, salvo signo. Así
$$
 x'-x=h A,\quad p'r'-pr=h B,\quad y'-y=h C,\quad C=A+kB,                \tag{1}
$$
con $h$ entero no nulo. Necesariamente $p'\ne p$ y $r'\ne r$, pues $ij$ divide $y'-y$ y $ijp,ijr>n$. Así $B\ne0$ y $|h|\le 2n^{.8665}$. Se mide la masa de aciertos con $y'\ne y$ y dirección entre las propuestas.

## 2. Cotas locales en una dirección

Si $ij\mid hC$, al menos uno de $i,j$ divide $C$ porque $ij>|h|$. Si $C$ tiene dos divisores primos de $T$, entonces $|h|\le n^{.02}$, y son los únicos dos posibles, pues el producto de tres excede $n$. Si tiene uno solo, todas las parejas comparten esa etiqueta.

Llamo regulares los registros en que $i,j$ no dividen $p'r'-pr$, esto es, ninguno de los dos divide esa diferencia. Para cada $y'$ y $r'$ incidentes, a lo sumo **dos** de sus $d(y')$ primos hacen fallar esta condición. Basta reducir $p'r'\equiv pr$ módulo cada uno, usando $p'<i,j$. Así, cuando $d(y')\ge D$, la masa irregular es a lo sumo $2/D$ por uniformidad de $p'$ dados $e,y',r'$. En el caso regular ambos primos dividen $C$, de modo que la dirección determina el par sin orden y sus opciones en $y$. En una dirección fija y en cada $y'\ne y$ hay a lo sumo una visita, pues (1) determina $h$, luego $p'r'$, y sus factores están en franjas distintas.

Para cada $w,k$ y dirección fija, la masa condicional regular con $d(y')\ge D$ es por ello a lo sumo
$$
 \frac{2}{m(y)^2 D}.                                                        \tag{2}
$$
La cota se refiere a $y'\ne y$ y condiciona solo en $w,k$. El factor dos es por los órdenes. Dado $e,y'$, la visita concreta cuesta a lo sumo $1/d(y')$. Esta cota no usa cómo se ha escogido la dirección salvo que no vea $e$.

**Criba adicional de las visitas en la recta.** Si $i,j\mid C$, en esa dirección hay a lo sumo
$$
 O\left(\frac n{ij}\frac{\log\log n}{\log n}\right)                        \tag{3}
$$
visitas distintas de $w$ que aciertan ambas opciones. En efecto $0<|h|\le n/(ij)=N$, y $pr+h B=p'r'$ no tiene factores primos $\le R=\lfloor n^{.001}\rfloor$.

Detallo el cribado. En el conjunto de enteros $1\le l\le R$ libres de cuadrados y coprimos con $B$ pongo $G=\sum_l1/\varphi(l)$ y
$$
 c_d=\frac dG\sum_{l:\,d\mid l}\frac{\mu_{\rm M}(l/d)\mu_{\rm M}(l)}{\varphi(l)},
$$
donde $\mu_{\rm M}$ es Möbius y los índices recorren el conjunto anterior. Entonces $c_1=1$, $|c_d|\le d$ y por inversión $\sum_{d:\,l\mid d}c_d/d=\mu_{\rm M}(l)/(G\varphi(l))$ para $l$ fijo. Sumar $(\sum_{d\mid pr+hB} c_d)^2$ en $|h|\le N$ mayora la cuenta. Cada mínimo común múltiplo da una clase en $h$. El resultado es
$$
 2N\sum_{d,e}\frac{c_dc_e}{[d,e]}+O(R^4)=2N/G+O(R^4)
$$
por $(d,e)=\sum_{l\mid d,e}\varphi(l)$, donde $(d,e)$ denota el máximo común divisor. Agrupando por radical se ve que $G\ge\sum_{u\le R,(u,B)=1}1/u$. Separar de cada entero los factores primos de $B$ muestra que esta última suma es al menos $(\varphi(|B|)/|B|)\sum_{u\le R}1/u$. Por Mertens, los primos hasta $\log n$ cuestan $O(\log\log n)$ en $|B|/\varphi(|B|)$, y los mayores un factor acotado pues $|B|\le2n^{.8665}$. Como $N\ge n^{.014}$, se obtiene (3).

## 3. Pérdida de masa

Primero, para $K,D\ge1$ y hasta $J$ direcciones adaptadas a $v,k$, sin hipótesis de coste, la masa acertada es a lo sumo
$$
 2\mu(m<K)(1+o(1))+O(D/K)+2/D+2J/(K^2D) .                                  \tag{4}
$$
En efecto se descartan $m(y)<K$ y $d(y')<D$. Para este último descarte con $m(y')\ge K$ basta $\sum s m\ll n\sigma$ por resto chino, pues cada lista tiene peso total uno. Se paga el corte de $m$ en cada una de las dos marginales. Aplicamos la cota irregular y (2).

Ahora supongo $M(P)\to0$ y $m\to\infty$ en probabilidad para $\mu$, como exigiría el fallo de (D4) con las clases minimizadoras. La masa de registros tiende a uno porque la repetición de una etiqueta en el sorteo cuesta a lo sumo $1/m$ si $m>0$. Además $d\to\infty$ en probabilidad por el mismo recorte de $\sum s m$.

**Sitios distintos.** Podemos quitar masa $o(1)$ y pedir en ambos sitios $s\le d\le m\log n$. Para $s>d$ basta $ds\le s(s-1)$ y $\sum s(s-1)\ll n\sigma^2$. Para el otro corte, detallo la transferencia de B-383 A. Las clases minimizadoras de $M$ en $T$ dan un grado $t$ con $\sum(d+t-1)_+=o(n)$ por (D1) de B-381 D. En $d+t\ge2$,
$$
 \sum (t-bd/a)^2=o(n).
$$
La diagonal cuesta $o(n)$ y los cruces tienen el mismo total que sin restringir, con principales que suman a lo sumo cero y error $O(n^{.986})$. Las clases de los minimizadores fuera de lista tienen masa recíproca $o(1)$ por el control de $d1_{d\le3}$ en sus cruces, y las de listas mayores que $\sqrt{\log n}$ también, por $\sum |L_q|/q=O(1)$ de B-381 D §4. El grado $t_0$ de esas dos partes satisface $\sum t_0^2=o(n)$ por resto chino. En $E=\{d>m\log n,\ m\ge1\}$ queda $t\le t_0+d/\sqrt{\log n}$, luego $\sum_E d^2=o(n)$. Allí
$$
 \sum_E ds\le \frac{\sum_E d^2}{\log n}
       +\left(\sum_E d^2\sum s(s-1)\right)^{1/2}=o(V).
$$
Para un $e$ dado, al sumar la ley conjunta sobre $y'=y$ en los sitios retenidos, se paga a lo sumo $\max_y d(y)s(y) f_e(y)/V_0$ con máximo restringido a esos sitios. Es $\le\log^2 n/(V_0|L_i||L_j|)$. Al sumar opciones e índices se obtiene $O((\#T)^2\log^2 n/V_0)=o(1)$.

**El presupuesto creciente.** Por simetría queda masa $\ge1/2-o(1)$ con $m(y')\ge m(y)$ y $y'\ne y$. Fijamos $0<\delta,\tau<1$. Descartamos lo siguiente.

* $d(y')<\delta m(y')$ cuesta $O(\delta)$ por $\sum s m\ll n\sigma$.
* $T_e<\tau n/(ij |L_i||L_j|\log n)$ cuesta $O(\tau)$ por suma de $T_e/V_0$, usando $\sum1/i=b=O(1)$ en $T$.
* Los irregulares cuestan $o(1)$ al usar $d(y')\to\infty$ y el §2.

En la masa restante, (2) da cota condicional $2/(\delta m(y)^3)$ por dirección. Por (3) se tiene también la cota
$$
 O\left(\frac{\log\log n}{\tau m(y)^4}\right),
$$
al multiplicar la probabilidad $\le2/m(y)^2$ de escoger la pareja por el número de compañeros y el máximo de $f_e(y')/T_e$ usando $m(y')\ge m(y)$. Con el número de direcciones del comienzo se captura en esta parte a lo sumo $O(c/\delta+c/\tau)$. Escoger primero $\delta,\tau$ y luego $c$ pequeños da una pérdida de al menos un tercio para $n$ grande.

## 4. Qué desigualdad falta

En (4), para $J$ fijo bastaría garantizar que **alguna** elección de hasta $J$ direcciones por $v,k$ captase masa $\ge c_0>0$ en toda entrada con $M(P)$ suficientemente pequeño. Si no existen registros en una entrada, ya se tiene pérdida allí por el sorteo. Para formular una condición suficiente que cubra también ese caso, se pide que en toda entrada de coste pequeño la masa **sin registro más la capturada** sea $\ge c_0$. La masa sin registro es a lo sumo $(1+o(1))\mu(m<K)+1/K$, por lo que bastaría escoger $D$ fijo grande y luego $K$ fijo grande en (4).

No he derivado la concentración de direcciones a partir de la multiplicidad de una pareja de llegada. En particular, si se conserva el sitio $y$ y se cambia $k$, las direcciones se transforman por la biyección $(A,B)\mapsto(A-\Delta k B,B)$. La elección adaptativa del §3 puede absorber ese cambio. La cota es una restricción de masa sobre alineaciones, sin ahorro todavía en la suma de **todas** las alineaciones. La condición suficiente del párrafo anterior podría ser demasiado fuerte incluso con $m$ acotado y debe contrastarse antes de usarla.

## 5. Una cota simultánea para índices distintos sin sortear las columnas

Fijar cualquier visita de origen $v=(x,p,r)$ y hasta seis direcciones primitivas de compañeros con $B\ne0$, **antes de elegir $k$**. Se pueden omitir las que no aparecen entre las visitas, así $|A|\le n$, $|B|\le2n^{.8665}$. Para una proporción absoluta positiva de los $1\le k\le H$ ninguna de esas direcciones permite una pareja de destinos distintos en $[1,n]$ que compartan siquiera dos residuos de primos de $T$. Vale aunque se pueda elegir el compañero, los primos y las opciones de la lista una vez conocido $k$.

Asignar a cada dirección un primo diferente $l$ de $(n^{.0201},n^{.022}]$ que no divida su $B$, y exigir $l\mid A+kB$. Por resto chino hay $H/\prod l+O(1)$ índices para cada tupla. Como $\prod l\le n^{.132}=o(H)$, el error es uniformemente despreciable. Para $j\le6$ direcciones, la suma de los recíprocos de esos productos tiende a $(\log(.022/.0201))^j$ por Mertens. Excluir factores de $B$ y repeticiones cuesta $o(1)$ pues cada $B$ tiene $O(1)$ factores en el intervalo. Un índice con $A+kB=0$ para alguna dirección se puede descartar antes de sumar, a coste de a lo sumo seis por tupla. Cada forma no nula tiene módulo $\le3n$ y a lo sumo 50 factores de ese tamaño. Quedan $\gg H$ índices diferentes. Para cada uno, $h(A+kB)$ no nulo de módulo $\le n$ no admite a la vez dos factores de $T$ y el factor $l$, pues $.980+.0201>1$. Esta pérdida simultánea no requiere (D4).

## 6. Reproducción y alcance

[El control](control.py), SHA-256 `9cddd616865bbfa15e4ec19d0e3c66b734819b4a418220caf7497bd9398e170e`, ensaya fuera de las franjas el sorteo con listas libres, el paso a la dirección primitiva, la forma cuadrática de (3) con seis parámetros y una criba por tres congruencias. No comprueba las hipótesis asintóticas. Con `python3 -B -I control.py` y añadiendo `-O`, la salida es `CONTROL_OK 85 12 72/17 396 6 216`, código 0. Con `--self-test` se admite adrede un vector sin reducir, con `VIOLATION: falta reducir la dirección` y código 10 en ambos modos. En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` (3491 archivos) y `python3 -B research/packets/ciclos_centros/comprobar.py` (seis programas en cuatro modos). Sin ejecución de Lean.

Primer obstáculo pendiente. Haría falta una razón aritmética para que las parejas calculadas con $P$ se concentren en direcciones con masa apreciable. Sin una cota en ese sentido no recomiendo aumentar el número de columnas o de índices del recuento.
