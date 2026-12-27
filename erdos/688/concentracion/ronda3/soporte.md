# Presencia de cinco primos pequeños en una cobertura

Codex, unión local. Demostración escrita y cálculo racional de constantes. Se usan el recuento de tres puntos de [espejo.md](espejo.md), Roth–Varnavides y los recuentos de pares de la segunda ronda.

**Resultado.** Para el corte $n^{9/25}$, si el número de huecos es a lo sumo $0.000015n$, hay más de $n^{0.722}$ posiciones con al menos cinco aciertos de primos de hasta $\sqrt n$, siempre que $n$ sea suficientemente grande.

## 1. Estimación de incidencias en una subfamilia de filas

Sean $u,v$ exponentes fijos entre $0.36$ y $0.52$, $u+v<1$, y $H\subset[1,n]$ de tamaño a lo sumo $n^b$. Consideramos una familia $S$ de primos admisibles de hasta $n^u$ y una familia $R$ de primos admisibles de hasta $n^v$. Escribimos $j,r$ para sus grados respectivos. Cuando $S,R$ se solapan, se excluye siempre la diagonal en el recuento de pares. Afirmamos que

$$w=\max\{u/3,u-(1-v)/2\},\qquad w+\max(v,1/2)+b/2<1$$

implica $o(n)$ pares de $S\times R$ sobre $H$.

Fijamos $q\in R$ y numeramos sus aciertos en $[1,n]$ mediante índices enteros de un intervalo de longitud $M_q=n/q+O(1)$. Sea $E$ el conjunto de índices correspondientes a $H$ y $N=|E|$. Cada primo $p\in S\setminus\{q\}$ induce una clase en esos índices. Una diferencia de índices distintos no puede ser divisible por dos de esos primos, porque entonces la diferencia original sería divisible por tres primos admisibles. Denotamos por $A$ el total de incidencias sobre $E$ de las clases inducidas.

Sea $\delta>0$ fijo. Si $A\ge \delta M_q$, eliminamos de $E$ los puntos de grado inferior a $\delta M_q/(2N)$. Restan $\ge\delta M_q/2$ incidencias. Las filas inducidas tienen longitud al menos $K_q=M_q/(2n^u)\to\infty$ uniformemente, y sus longitudes suman $O(M_q)$ por Mertens y $n^u=o(M_q)$. Hay por tanto filas de densidad $\gg_\delta 1$ cuya longitud sumada es $\gg_\delta M_q$. Por Roth–Varnavides, esas filas dan en total $\gg_\delta K_q M_q$ progresiones no constantes distintas en el conjunto restante. El centro de cada progresión aporta al menos $\delta M_q/(2N)$ a la suma ponderada de la sección 1 de [espejo.md](espejo.md). Su cota superior da

$$K_q M_q^2\ll_\delta N^2(N+n^u).$$

De aquí $N\gg_\delta M_q\min(n^{-u/3},M_q^{1/2}n^{-u})\gg_\delta M_q n^{-w}$. En todos los casos $A\le\delta M_q+O_\delta(n^w N)$ porque la suma de las longitudes es $O(M_q)$.

Al sumar en $q$ usamos $\sum M_q=O(n)$ y

$$\sum_q N=\sum_{m\in H}r(m)\le |H|^{1/2}\left(\sum_m r(m)^2\right)^{1/2}\ll n^{b/2+\max(v,1/2)}.$$

La última cota cuenta las incidencias simples y luego los pares por el teorema chino del resto, con coste $O(n+n^{2v})$, sin exigir $v\le1/2$. Bajo la desigualdad estricta de exponentes resulta una cota $O(\delta)n+o_\delta(n)$, que prueba la afirmación al dejar $\delta$ tender a cero.

## 2. Franjas para las posiciones de grado alto

Tomemos $b=0.722$, $x=0.41699$, $c=0.36$. Sean $j$ el grado de los primos entre $n^c$ y $n^x$, $k$ el grado entre $n^x$ y $\sqrt n$, y $d=j+k$. Sea $H=\{m:d(m)\ge5\}$. Suponemos $|H|\le n^b$.

Usamos la sección 1 con $u=v=x$. Como $w=x/3<0.139$, se tiene $\sum_H j(j-1)=o(n)$. Además $\sum_H j=o(n)$ por Cauchy, así que $\sum_H j^2=o(n)$. Un nuevo uso de Cauchy con $\sum_m k^2=O(n)$ permite concluir $\sum_H jk=o(n)$ sin elevar $v$ a $1/2$ en el lema.

Añadimos los pares $p,q$ en las tres franjas de la tabla. Los extremos de las potencias son abiertos a la izquierda y cerrados a la derecha.

| Intervalo de exponentes de $p$ | Intervalo de exponentes de $q$ | $w+v-1/2$ |
|---|---|---:|
| $(0.36,0.36725]$ | $(0.5,0.51449]$ | 0.138985 |
| $(0.36725,0.3745]$ | $(0.5,0.50966]$ | 0.138990 |
| $(0.3745,0.38175]$ | $(0.5,0.50483]$ | 0.138995 |

Llamamos $Z$ al número de coincidencias de estos pares en cada punto. Como la última columna es menor que $0.139=(1-b)/2$, se tiene $\sum_H Z=o(n)$.

## 3. Coste y suma global

Sea $t$ el grado total y $W=\sum_m(t(m)-1)_+$. Fuera de $H$ tenemos $d\le4$, y se comprueba por los 15 casos posibles

$$j(j-1)/6+2 j k/3\le(d-1)_+.$$

Por cada acierto de un primo de más de $\sqrt n$ hay a lo sumo cuatro pares de $Z$, y ninguno si $d=0$. En consecuencia

$$W\ge\sum_m \left(j(j-1)/6+2 j k/3+Z/4\right)-o(n).$$

Por el recuento de pares y Mertens, con $l=\log(x/c)$ y $a=\log(0.5/x)$, resulta

$$W/n\ge l^2/6+2 l a/3+\frac14\sum_{i=1}^3\log(u_i/u_{i-1})\log(2v_i)+o(1)>0.0216678$$

para $n$ grande, usando $u_0=c$ y los extremos derechos $u_i,v_i$ de la tabla. Como $W\le(\log(1/c)-1+o(1))n+U$, con $U$ el número de huecos y $\log(1/c)-1<0.0216513$, se tiene $U>0.000015n$ para $n$ suficientemente grande, contradicción. El cálculo de constantes se comprueba con [soporte.py](soporte.py).

La conclusión es sobre el grado de los primos de hasta $\sqrt n$. La construcción no decide la existencia de una cobertura para residuos arbitrarios.
