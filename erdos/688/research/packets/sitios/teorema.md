# B-164 · Dónde aparecen los grupos de once primos

Orquestador de Codex, 26 de diciembre de 2026. Prueba escrita de autor. La mejora del número de posiciones usa el teorema de Szemerédi y las proyecciones aritméticas de Katz y Tao. El recuento de parejas de máximos es elemental. [Segunda parte con las proyecciones y los controles](informe.md).

## 1. Resultado

Sea $c=9/25$. Para cada primo $n^c<p\le n$ se elige una clase módulo $p$. Sean $D_x$ sus aciertos en $x\in I=[1,n]\cap\mathbb Z$, $w_x=(D_x-1)_+$ y $h$ el número de puntos de $I$ sin aciertos. Para cada fila de la tabla y todo $n$ suficientemente grande, si $h\le n/50000$ existe un **corte común** $b_i$ en las tres conclusiones siguientes. Puede haber más de un valor que funcione. Se elige después de ver las clases entre los $N$ valores prefijados
$$
 b_i=c(b/c)^{i/N},\qquad 1\le i\le N.
$$

Un grupo válido tiene exactamente $r$ primos en $(n^c,n^{b_i}]$ y $t$ en $(n^{b_i},n]$. Todas sus clases aciertan en un mismo entero de $I$. Todos los productos entre los dos lados son $\le n^z$. Sea $E$ el conjunto de posiciones en que se da alguna de estas coincidencias. Entonces

* hay más de $n/D$ conjuntos distintos de $m=r+t$ primos de este tipo,
* el número de posiciones satisface $|E|>n^\gamma$,
* la pérdida solo en esas posiciones satisface $\sum_{x\in E}w_x>n^\omega$.

| $r+t$ | $b$ | $z$ | $N$ | $D$ | $\gamma$ | $\omega$ |
|---|---:|---:|---:|---:|---:|---:|
| $4+7$ | 0,45153 | 0,9928 | 50000 | $10^{11}$ | 0,59987 | 0,81801 |
| $3+8$ | 0,43595 | 0,98976 | 100000 | $4\cdot10^{11}$ | 0,60109 | 0,82429 |
| $5+5$ | 0,48517 | 0,99148 | 120000 | $5\cdot10^{11}$ | 0,60040 | 0,80446 |
| $4+6$ | 0,45527 | 0,97942 | 65536 | $2\cdot10^{11}$ | 0,60526 | 0,81651 |
| $4+7$ | 0,4538 | 1 | 128 | 700000 | 0,59696 | 0,81710 |

Las filas son afirmaciones separadas. [B-160](../cuatro_once/alcance.md) ofrece una constante mucho mejor para el número de grupos de once con al menos cuatro a cada lado y solo tres cortes. La primera fila exige exactamente cuatro y siete, baja el máximo de los productos y mejora el exponente de posiciones frente al $0{,}50125$ de la variante más dispersa de B-160. Parte de la ganancia viene de aplicar las proyecciones. Incluso aplicándolas directamente a $z=399/400$ de B-160 darían el exponente $1-(399/400)(1-\beta)\simeq0{,}597976$, con el $\beta$ del §4. La mejora adicional usa el recuento por el **rango global** del primo mayor.

La pérdida tiene aquí un soporte prescrito. Para la pérdida sin restricción ya hay una [cota mayor](../../../concentracion/ronda6/redundancia.md) de orden al menos $n^{0{,}96}/\sqrt{\log n}$. Todas estas potencias siguen siendo menores que uno.

## 2. Diez primeras incidencias y las restantes

En una posición ordenamos todos los primos que aciertan como $p_1<\cdots<p_{D_x}$. Hay $j$ en $(n^c,n^b]$ y $k$ en $(n^b,n]$. Sea $X$ el número de parejas incidentes entre ambos lados de esta frontera auxiliar con producto $\le n^z$. Como $2b\le z$, las $\binom j2$ parejas inferiores tienen también producto permitido.

Tomemos pesos $a,H$ de la tabla. Pueden tener signo distinto.

| $r+t$ | $a$ | $H$ | Igualdad con $uv>0$ en (1) |
|---|---:|---:|---|
| $4+7$ | $1/15$ | $1/3$ | $(5,5),(6,4)$ |
| $3+8$ | $-1/10$ | $2/5$ | $(4,6),(5,5)$ |
| $5+5$ | $3/14$ | $1/4$ | $(7,2),(8,1)$ |
| $4+6$ | $2/15$ | $1/3$ | $(5,4),(6,3)$ |

Todos tienen $H>0$, $H(r-1)\le1$ y, para enteros $u,v\ge0$ con $u+v\le m-1$,
$$
 a\binom u2+Huv\le(u+v-1)_+.                                      \tag{1}
$$
El [certificado](verificar.py) comprueba los 66 o 55 casos por fila. A las primeras $\min(D_x,m-1)$ incidencias se aplica (1), con $u$ las bajas y $v$ las altas de ese prefijo. Si $D_x\ge m$ cada incidencia adicional cuesta una unidad de pérdida.

Para una columna $\ell\ge m$ sea $C_\ell$ el número de índices $s$ con $r\le s<\ell$, $s\le j$ y $p_s p_\ell\le n^z$. Sea $C=\sum_{\ell\ge m} C_\ell$. Con $B=\max\{tH,(m-1)a\}$ se tiene
$$
 a\binom j2+HX\ \le\ w_x+(B/t)C.                                   \tag{2}
$$

* Si $\ell>j$, las primeras $r-1$ filas contribuyen a lo sumo $H(r-1)\le1$. Las restantes aportan $H C_\ell$.
* Si $\ell\le j$, entonces $C_\ell=\ell-r$. Si $a>0$, la contribución $a(\ell-1)$ es a lo sumo $(B/t)(\ell-r)$ porque $(\ell-1)/(\ell-r)\le(m-1)/t$. Si $a\le0$, se puede desechar la contribución adicional para una cota superior. Los pesos negativos del prefijo sí se conservan.

Cuando $m=11$ y $r=4$, la primera pareja que puede contar en $C$ es la del cuarto primo con el undécimo. Si alguna pareja cuenta, esa primera también lo hace por monotonía. El recuento de **todas** las parejas es lo que permite pasar de una presión global a una cota de posiciones.

## 3. Elegir un corte de una lista finita

En cada columna, las filas que cuentan para $C_\ell$ forman un segmento inicial desde $r$. Restringimos a $\ell-s\ge t$. Si $C_\ell>0$ sobrevive al menos la fila $r$, pues $\ell\ge r+t$. Se pierden a lo sumo $t-1$ filas. Sobrevive por tanto al menos $C_\ell/t$.

Asignamos cada fila $s$ al primer corte $b_i$ con $p_s\le n^{b_i}$. Sea $e_s$ el último rango hasta ese corte. Para conservar una pareja exigimos $\ell-e_s\ge t$. Se pierden a lo sumo $e_s-s$ columnas por fila. Si $j_i$ es el número de aciertos en la franja $(n^{b_{i-1}},n^{b_i}]$, con $b_0=c$, el coste de todas estas eliminaciones es a lo sumo $\sum_i\binom{j_i}2$, por parejas de la misma franja. Sean $G_i(x)$ los números de parejas conservadas en cada corte. Por (2),
$$
 a\binom j2+HX\le w_x+B\left(\sum_iG_i(x)+\sum_i\binom{j_i}2\right).    \tag{3}
$$

Para cada pareja conservada tomamos los rangos consecutivos $s-r+1,\ldots,s$ y $\ell-t+1,\ldots,\ell$. El primer bloque queda hasta el corte asignado y el segundo por encima, y basta mirar el producto de los dos máximos. Con un corte fijo se recuperan los máximos a partir del conjunto. Además, tres primos admisibles distintos ya tienen producto mayor que $n$, por lo que ninguna terna puede acertar a la vez en dos enteros distintos de $I$. De ahí la inyectividad al sumar para un mismo corte.

Escribamos
$$
 S=\log(b/c),\quad J=\int_c^b\log((z-u)/b)\frac{du}{u},
 \qquad W_0=\log(1/c)-1+1/50000.
$$
Por Mertens y el resto chino, las sumas de $\binom j2$, $X$ y $\sum_i\binom{j_i}2$ sobre $I$ divididas por $n$ tienden a $S^2/2$, $J$ y $S^2/(2N)$, respectivamente. En la tercera expresión se usa una partición de masa logarítmica constante. Para $X$ las masas altas van desde $b$ hasta $z-u\ge b$. Se obtiene la integral acotando en cada tramo de una partición fija por sus dos extremos y refinando. El redondeo por pareja tiene coste total $O(n^z/\log n)$ al sumar $\pi(n^z/p)\ll n^z/(p\log n)$ sobre los primos menores de las parejas posibles. La diagonal de la cuenta de parejas bajas es $O(\sum_{p>n^c}p^{-2})=o(1)$ en unidades de $n$. El mismo argumento se expone en [B-160, §3](../cuatro_once/informe.md#3-suma-uniforme-y-constantes). El número de cortes es fijo y todos los errores son uniformes en las clases.

Por el recuento individual de incidencias, $\sum w_x\le(W_0+o(1))n$. Entonces (3) da una cota inferior para $\sum_{i,x}G_i(x)/n$ igual a
$$
 \frac{aS^2/2+HJ-W_0}{B}-\frac{S^2}{2N}+o(1)
 >\frac ND+10^{-9}                                                   \tag{4}
$$
para $n$ suficientemente grande. El control racional demuestra una desigualdad estricta para la constante límite. Usamos $\log y=2\sum_{d\text{ impar}>0}q^d/d$, $q=(y-1)/(y+1)$, y
$$
 J=S\log(z/b)-\operatorname{Li}_2(b/z)+\operatorname{Li}_2(c/z).
$$
Después de $d=39$ se acota la cola del logaritmo por $2q^{41}/(41(1-q^2))$ y después del término 48 del dilogaritmo por $x^{49}/(49^2(1-x))$. En la fila con $a<0$ se usa el extremo superior para $S^2$ en el numerador. Por (4) algún corte tiene más de $n/D$ parejas con posición. En lo sucesivo fijamos ese corte. No se reúnen los resultados de cortes distintos.

[Continuar en el §4 con el paso a posiciones y a pérdida](informe.md).
