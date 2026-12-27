# Dispersión por sumas de inversos de los pasos

Prueba escrita elemental. Para $c=1/e$, el umbral de dispersión de la energía de las colisiones mejora de $3-6c=0.79272335\ldots$ a
$$
\boxed{\gamma_*=(46-85c)/18=0.81834708\ldots .}
$$
La versión sin coeficientes ya da $(13-22c)/6=0.81777538\ldots$. La conclusión se refiere al tamaño de una excepción que puede recortarse en el segundo momento. En la frontera de capacidad da más de $n^\gamma$ puntos de multiplicidad creciente para cualquier $\gamma<\gamma_*$. No excluye por sí misma la cobertura casi perfecta.

## 1. Lema de una fila local

Sean $L,R,P$ enteros, $2\le R\le P$, $R^2>L$. Sea $\mathcal P$ un conjunto de $B$ primos distintos de $[R,P]$. Para cada uno se elige arbitrariamente una sola clase $b_p\bmod p$ y se denota
$$
X_p=\{1\le x\le L:x\equiv b_p\pmod p\},\qquad d(x)=\#\{p:x\in X_p\}.
$$
Fijamos $K=\lceil L/R\rceil$, $t\ge2$ entero, $1\le U<R$ entero, $T\ge2$. Para $E\subset[1,L]$ con $d(x)\ge T$ en $E$, ponemos $A=\sum_{x\in E}d(x)$. Definamos
$$
C=\left\lfloor\frac{\log(2t U P^{2t-1})}{\log R}\right\rfloor.
$$
Para $B>0$ vale
$$
\boxed{
 A\le B+\frac{B^2}{T-1}\left(\frac{2t}{T}+
 2\left[(2tUK+1)\left(\frac C B+\frac{t!}{(TU)^t}\right)\right]^{1/(2t)}\right).
}\tag{1}
$$
El caso $B=0$ da $A=0$. En particular, si $P\le R^{O(1)}$, se puede usar
$$
A\ll_t P+\frac{P^2}{T}\left[
\frac1T+\left(\frac{UK}P\right)^{1/(2t)}
+\left(\frac{K}{T^t U^{t-1}}\right)^{1/(2t)}
\right],\tag{2}
$$
con dependencia adicional en la constante de comparación entre logaritmos. El primer término del corchete se puede omitir si $U=1$, al estar absorbido por el último.

### Prueba y multiplicidades

Fijamos $x\in E$, $S_x=\{p\in\mathcal P:x\in X_p\}$ y $D=d(x)$. Para cada $r\in\mathcal P\setminus S_x$ sea $Y_r$ el conjunto de $p\in S_x$ tales que $X_p\cap X_r\cap E$ no sea vacío. Escribamos $m_r=|Y_r|$. Para cada $p\in Y_r$ hay un único $y$ de esa intersección, porque dos soluciones diferentes tendrían diferencia múltiplo de $pr>L$. Además $y\ne x$, luego
$$
 y=x+j p,\qquad 0<|j|\le K,\qquad
 (b_r-x)p^{-1}\equiv j\pmod r.\tag{3}
$$
El múltiplo $b_r-x$ es invertible módulo $r$. Si $r\in S_x$ y $r\ne p$, no es posible otra intersección entre $p,r$ que $x$. Estas observaciones dan la identidad exacta
$$
\sum_{x\in E}\sum_{r\notin S_x}m_r(x)
=\sum_{p\in\mathcal P} (|X_p\cap E|-1)\sum_{y\in X_p\cap E}(d(y)-1)
\ge (T-1)(A^2/B-A). \tag{4}
$$
En efecto, a la derecha se cuentan $p$, dos puntos distintos $x,y$ de su clase en $E$ y un $r\ne p$ que acierta en $y$. Fijados $x,r,p$, el punto $y$ queda determinado. El último paso usa Cauchy, con contribución cero cuando $X_p\cap E$ es vacío.

Para cada $r\notin S_x$, formamos las sumas
$$
\sum_{i=1}^t a_i p_i^{-1}\pmod r,
\quad p_1,\ldots,p_t\in Y_r\text{ distintos en orden},\quad 1\le a_i\le U.
$$
Multiplicadas por $b_r-x$ caen por (3) en un intervalo de $2tUK+1$ enteros. Si $m_r\ge2t$ hay al menos $(m_r U/2)^t$ tuplas. Por Cauchy, contando parejas ordenadas de tuplas con la misma suma, hay al menos $(m_r U/2)^{2t}/(2tUK+1)$ coincidencias.

Sumemos las coincidencias sobre $r$. Fijar primero las dos tuplas con primos en $S_x$ da la siguiente cota superior.
* Si las dos sumas **racionales** coinciden, los primos y coeficientes coinciden hasta una permutación. En efecto, se multiplica por el producto de los primos distintos de la unión y se reduce módulo cada primo. Como los coeficientes son positivos menores que $R$, no puede faltar un primo en la otra tupla ni variar su coeficiente. Hay a lo sumo $t!(DU)^t$ parejas y a lo sumo $B$ posibilidades para $r$.
* En otro caso, al multiplicar la diferencia por el producto de los $2t$ denominadores, con repeticiones, obtenemos un entero no nulo de módulo a lo sumo $2t U P^{2t-1}$. Para una coincidencia modular $r$ debe dividirlo, pues los denominadores son invertibles. El número de primos distintos así posibles es a lo sumo $C$. Para cada $r$ las dos tuplas ya estaban fijadas, y cada primo que interviene determina su único punto $y$ de (3). No se multiplica por $K$ ni por el número de representantes del residuo. Se obtienen a lo sumo $C(DU)^{2t}$ coincidencias.

Por Hölder en los $r$ con $m_r\ge2t$ y la cota trivial para los restantes,
$$
\sum_{r\notin S_x}m_r
\le 2t B+
 2 B D \left[(2tUK+1)\left(\frac C B+\frac{t!}{(DU)^t}\right)\right]^{1/(2t)}.
$$
Se suma en $x$, usando $D\ge T$ y $|E|\le A/T$. Comparar con (4) y dividir por $A>0$ da (1). Si $A=0$ no se requiere la división. El paso a (2) usa $B\le P$ en cada potencia positiva tras desarrollar la suma. No se pierde ningún logaritmo en (1).

## 2. Franjas variables en la longitud local

Supongamos $1/2<\mu\le\nu<1$ fijos y $L^\mu\le p\le L^\nu$ en la familia. Tomemos $0\le\eta<\mu$, $U=\lfloor L^\eta\rfloor$ y escribamos
$$
a=2\nu-1,\qquad b=1-\mu,\qquad
w_t(\mu,\nu;\eta)=
\max\left\{\frac a2,\ a+\frac{b-\nu+\eta}{2t},\ \frac23\left(a+\frac{b-(t-1)\eta}{2t}\right)\right\}.\tag{5}
$$
Para todo $w>w_t$, la masa de incidencias de grado $\ge L^w$ es $O(L^{1-\sigma})$ para algún $\sigma>0$ por (2), pues las tres desigualdades estrictas hacen menores que uno los exponentes respectivos de los tres sumandos con $P^2$. El término $P$ cuesta $O(L^\nu)$. Así, si $F$ contiene al menos $L^{1-o(1)}$ incidencias, se obtiene
$$
|F|\ge L^{1-w_t-o(1)}.
$$
Se pueden admitir pérdidas logarítmicas en la masa de partida porque el ahorro para cada $w>w_t$ fijo es de potencia. No hay hipótesis de cobertura global en este lema.

Para minimizar el máximo de los dos últimos términos a $t$ fijo, la intersección es $\eta=(3\nu-b-2t a)/(2t+1)$. Si es negativa se toma cero. Si es mayor o igual que $\mu$ se puede aproximar el extremo izquierdo de $[\mu,\infty)$ desde abajo. La elección $\eta=0$ siempre es válida. El lema es útil incluso cuando las franjas son diádicas, interpretando los exponentes extremos con una holgura arbitraria o trabajando directamente con (2).

## 3. Segundo momento en el intervalo global

Con $1/3<u\le v<1/2$ fijos, sea $S$ cualquier subfamilia de los primos $n^u\le p\le n^v$, con una clase por primo. Sea $d_S$ su grado en $[1,n]$. Para $0\le\eta<u$ escribamos
$$
a=3v-1,\qquad b=1-2u,\qquad
w=\max\left\{\frac a2,\ a+\frac{b-v+\eta}{2t},\
\frac23\left(a+\frac{b-(t-1)\eta}{2t}\right)\right\}.\tag{6}
$$
Para todo $\gamma<1-2w$, uniformemente en todas las clases, familias y conjuntos $H\subset[1,n]$ de tamaño $\le n^\gamma$, existe $\sigma>0$ con
$$
\boxed{\sum_{x\in H}d_S(x)^2\ll n^{1-\sigma}.}\tag{7}
$$

En efecto, sea $T=n^\tau$ con $w<\tau<(1-\gamma)/2$. Los puntos de grado $<T+1$ en $H$ cuestan $O(n^{\gamma+2\tau})$. Para el resto, fijamos $q\in S$ y renumeramos su clase en orden creciente por $[1,L_q]$, con $L_q\le n^{1-u}+1$. Cada otro $p$ induce una única clase en los índices por invertibilidad de $q$. El grado local es $d_S(x)-1$ y es $\ge T$ en los puntos retenidos. Se puede usar $R=\lceil n^u\rceil$, $P=\lfloor n^v\rfloor$, $U=\lfloor n^\eta\rfloor$, pues $R^2>L_q$ por $3u>1$ para $n$ grande, y $K_q=\lceil L_q/R\rceil\ll n^b$ uniformemente. La constante $C$ de (1) es acotada en función de $u,v,t$. Las longitudes totales son $\sum_{q\in S}L_q\le n\sum_{q\in S}1/q+|S|=O(n)$ por Mertens. Para sumar (2) basta incluso la cota $|S|\le n^v$. La suma de grados locales retenidos sobre todas las filas es exactamente la suma de $d_S(d_S-1)$ sobre esos puntos. Queda acotada por una constante por
$$
n^{2v}+n^{3v-2\tau}
+n^{3v-\tau+(b-v+\eta)/(2t)}
+n^{3v-3\tau/2+(b-(t-1)\eta)/(2t)}.
$$
Los cuatro exponentes son estrictamente menores que uno. Puesto que $d_S^2\le2d_S(d_S-1)$ donde $d_S\ge2$, se concluye (7). No se requiere uniformidad adicional al variar $L_q$.

Para $u=v=c=1/e$, como cálculo de frontera, $a=3c-1$ y $b-v=-a$. En (6) con $t=4$ y $\eta=0$ domina $(22c-7)/12$. Con
$$
\eta=(7-19c)/9=0.00114340\ldots
$$
se igualan los dos últimos términos, que valen $(85c-28)/36=0.09082645\ldots$. Esto da el umbral anunciado por continuidad. Para $\gamma<\gamma_*$ elegimos $c<u<v$ suficientemente próximos a $c$ para que todavía $\gamma<1-2w$. La franja completa tiene masa recíproca $s=\sum_{p\in S}1/p\to\log(v/u)>0$. Por ejemplo $u=0.36788$, $v=0.36790$, $\eta=0.00114$, $t=4$ permiten $\gamma=0.8182$ por (6).

## 4. Consecuencia bajo cobertura casi perfecta

Si el corte $c_n\to c$ permite cubrir salvo $o(n)$ puntos, el exceso global $W=\sum_x(d_{\rm total}(x)-1)_+$ es $o(n)$ por capacidad. La franja de §3 está contenida en los admisibles para $n$ grande y
$$
\sum_x d_S(x)(d_S(x)-1)=n\left(s^2-\sum_{p\in S}p^{-2}\right)+O(n^{2v})=(s^2+o(1))n
$$
por el resto chino. Para $J_n\to\infty$ con $J_n W=o(n)$, los puntos de grado $d_S<J_n$ contribuyen $o(n)$ a esta suma por la desigualdad $d_S(d_S-1)\le J_n(d_S-1)_+$ en ellos. Por (7), los de grado $\ge J_n$ son más de $n^\gamma$. El mismo argumento funciona para cualquier subfamilia de esa franja de masa separada de cero.

Por Cauchy, (7) controla además $\sum_H d_S d_T=o(n)$ para cualquier familia $T$ con $\sum d_T^2=O(n)$, en particular para todos los admisibles hasta $\sqrt n$. Bajo la misma hipótesis de capacidad, la [concordancia de redundancias](../../OverlapAgreement.lean) permite trasladar la conclusión incluso a $\sum_H d_T^2=o(n)$ para $T$ entre los admisibles hasta $\sqrt n$ de masa separada de cero. En efecto $g_T=(d_T-1)_+$ y $g_S$ son asintóticamente proporcionales en norma cuadrática normalizada, y $d_T^2\le2g_T^2+2$. Tras omitir errores relativos grandes, de coste $o(n)$ en la suma de cuadrados, se pueden exigir simultáneamente grados crecientes en cualquier lista fija de tales familias.
