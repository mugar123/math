# Techo del argumento de capacidad de D

**B-379. Cotejo independiente de A, Codex, 28 de diciembre de 2026.** Fuente `d/informe.md`, SHA-256 `e1e412fb6357d9a83583c7448d4a6bb4153613a64af1f76cab9c9acee82764af`. Base de sesión `0d26ba1b93d78bc366e59849f1e552ef3e2fff73`, versiones 179/16/369. Dictamen favorable con la distinción de vacuidad que sigue.

## Capacidad en las tres familias

Con $u=\beta_-=.9998$ y $\mathcal A=P^+\cup\mathcal T\cup Q$ de D, sea

$$
 \sigma=\log\frac{.369}{.368u}+\log\frac{.493}{.490u}+\log\frac{.499}{.496}.
$$

Para todo entero $D\ge0$, $(D-1)_+\le\binom D2$. Cada pareja de primos distintos de $\mathcal A$ coincide en a lo sumo $N/(pq)+1$ enteros por el resto chino. Uniformemente en todas las clases,

$$
 \frac WN\le \frac12\left(s_{\mathcal A}^2-\sum_{p\in\mathcal A}p^{-2}\right)
       +\frac{\binom{\#\mathcal A}{2}}N
 \le\frac{\sigma^2}2+o(1).
$$

El error de contar las parejas es $O(N^{-.002})$ y Mertens da $s_{\mathcal A}\to\sigma$. Se obtiene $.01524769<\sigma<.01524770$ y

$$
 .0001162461<\sigma^2/2<.0001162462,\qquad
 .02165124<-\log(.36)-1<.02165125.
$$

Para un corte fijo $v$ próximo a $.36$ están disponibles las tres familias. Por Mertens y $\pi(N)=o(N)$, el número total de incidencias de los primos en $(N^v,N]$ es $(-\log v+o(1))N$ uniformemente en clases. La incompatibilidad por (D6) exige que la pérdida disponible alcance al menos el exceso de capacidad $(-\log v-1)N$ en el término principal. Así, si la única corrección a la capacidad de todas las clases es restar este $W$, ningún ahorro certificado por esa corrección alcanza el necesario para $.36$. Incluso el extremo $\exp(-1-\sigma^2/2)$ supera $.36783$. El margen es estricto, de modo que subsiste para cortes en un entorno de $.36$. Esta limitación corresponde al método de (D6). No da una cota inferior para el exponente real del problema.

## Qué permite (D5)

Fijadas constantes que satisfagan (L), hay dos casos.

**Antecedente realizable.** Si para infinitos $j$ existe una elección de $P(n),T(n)$ con $W_0\le\tau n$, la extendemos a $S(n)$ de cualquier modo. Por (L) y el resto chino,

$$
 c_0\frac n{\log n}\le F_n\le n s_{P(n)}s_{S(n)}+\#P(n)\,\#S(n).
$$

El último error es $O(n^{.8665})$. Mertens y el teorema de los números primos en el bloque dan $c_0\le a\log 2/t<.003780900$, donde $a=\log(369/368)$ y $t=199/400$. Se usa en $\mu_*$ la masa de $T_*$, con denominador $\log(.493u/.490)$. Así $\mu_*>1.5149481$, y por $K\ge2$,

$$
 \eta<\frac{4c_0}{10000\log 5\,(3+4\mu_*)}<1.038\cdot10^{-7}.
$$

En particular, el lado derecho de (D6) supera $.3678794$.

**Antecedente eventualmente vacío.** Si el antecedente de (L) es imposible para todo $j$ suficientemente grande, (L) permite cualquier $c_0>0$. En cambio, aplicar la cota por parejas a $P(n)\cup T(n)$ y usar $W_0>\tau n$ para todas las elecciones da

$$
 \eta<\tau\le \tfrac12\big(a+\log(493/490)\big)^2<.000039.
$$

La primera desigualdad sale del sumando $4b/\tau$ del denominador de (D5). No se puede imponer en este caso la restricción anterior sobre $c_0$.

## Comprobación racional

Para $z=(x-1)/(x+1)$ en $(0,1)$, la serie de $\log x$ después de la potencia 79 tiene resto positivo a lo sumo $2z^{81}/(81(1-z^2))$ por comparación con una serie geométrica. Este bloque autocontenido se ejecutó en Python 3.12.14, con y sin `-O`. Dio `CONTROL_OK 8` en los dos casos. Las comparaciones exponenciales se hacen tomando logaritmos.

```python
from fractions import Fraction as F

def logbounds(x):
    z = (x-1)/(x+1)
    if not 0 < z < 1:
        raise ValueError(x)
    s = 2*sum(z**h/h for h in range(1,80,2))
    return s, s+2*z**81/(81*(1-z*z))

u = F(4999,5000)
A, T, Q, D, a, d, l2, l5, g, h, k = map(logbounds, (
    F(369,368)/u, F(493,490)/u, F(499,496), F(493,490)*u,
    F(369,368), F(493,490), F(2), F(5), F(25,9),
    F(100000,36783), F(10000000,3678794)))
s = [(A[i]+T[i]+Q[i]) for i in (0,1)]
M = (A[0]+Q[0])/D[1]
c = a[1]*l2[1]*400/199
e = 4*c/(10000*l5[0]*(3+4*M))

tests = [
    F('.01524769') < s[0] < s[1] < F('.01524770'),
    F('.0001162461') < s[0]**2/2 < s[1]**2/2 < F('.0001162462'),
    F('.02165124') < g[0]-1 < g[1]-1 < F('.02165125'),
    s[1]**2/2 < h[0]-1,
    F('1.5149481') < M,
    c < F('.003780900'),
    e < F('.0000001038') < k[0]-1,
    (a[1]+d[1])**2/2 < F('.000039')
]
if not all(tests):
    raise SystemExit('VIOLATION')
print('CONTROL_OK', len(tests))
```
