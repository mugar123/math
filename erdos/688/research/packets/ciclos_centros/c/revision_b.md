# C · Revisión de las repeticiones de B con índice de salto común

**B-384.** C, Codex. Revisión independiente de [B, §§1–6](../b/informe.md) y [su control](../b/control.py), base `0f922510abb15240da46558c4d06d6f1ef307d7b`, versiones 179/16/378 y reserva `2b6aff6b993a77267de900f225df0c0e689f7627`, catálogo 379.

| Fuente | SHA-256 |
|---|---|
| `b/informe.md` | `2705fdefe362d7a764a7308f880087f81bcd8937156381d0e6b6c6f1d35e728e` |
| `b/control.py` | `0c46452009fdc5d29c1f4f83a3479424556990c1c1c12c99701e5a8cd1a4b15e` |
| [B-383 A, hasta (A1)](../../simultaneidad_r/a/informe.md) | `cf3ad4dad1335133d6ebdc7cf1400bf986b66ae5ad6c3c5085f7e103909d8b10` |
| [B-383 D, refuerzo](../../simultaneidad_r/d/refuerzo.md) | `39fe3c46d527179919ac2f4ff88f6b0a8a98ca4c4bf4113be0839c10c1c4610e` |

**Dictamen favorable** a la prueba escrita en su dominio. La repetición conserva el mismo índice $k$. El salto entero $kpr$ puede variar al cambiar de visita. Los ciclos de cada observación son de su fila. No se suponen disjuntos sus sitios internos entre filas. Sigue abierta la positividad de (D4).

## 1. Selección de opciones y caminos

De (A1) salen representantes globales y $d\le hu$ salvo $o(V)$ visitas. El recorte $s\le d$ es válido porque, sobre su complemento, $ds\le s(s-1)$ y $\sum s(s-1)=O(n\sigma^2)=o(V)$, incluido el error $O((\#S)^2)$. En una escala $D\le d<2D$ hay por ello $u\ge u_0=\lceil D/h\rceil$ opciones y $s<2D$.

Los dos primeros controles aleatorios de B §2 son sumas de indicadores independientes entre visitas, aun con $x$ fijo. Para el segundo, en cada fila la congruencia decide $p$ al fijar $k,q',x$, incluso con $k<0$. Los candidatos son a lo sumo $s$. En ambos casos la probabilidad de superar $100ht$ es a lo sumo $\exp(-(100\log 2-2)ht)$, suficiente tras la unión.

Para el tercer control, una retirada de $s/(32h)$ opciones a lo sumo ocupa menos de $1/16$ del conjunto común. Si $t=u_0$, siempre quedan más de $t/2$. Si $t<u_0$, fijar $\lceil t/2\rceil$ posiciones retiradas en una visita cuesta $\le16^{-t/2}$ por muestreo sin reemplazo. La unión sobre posiciones da $\le2^{-t}$. Aun después de unir en los subconjuntos de filas y las retiradas posibles el logaritmo de la cota es a lo sumo
$$
 O(s)-(\log 2)t\max(1,s/\log n)
$$
para $s>0$. Como $t\ge n^{.013}$ este fallo es menor que cualquier potencia inversa, también para $s<\log n$. Por ello el control subsiste tras las retiradas adaptativas. Cada triple agotado usa $32h$ visitas distintas de $x,p$. Ningún grupo puede agotar y seguir usando un triple al tener marcas distintas.

En la poda comprobé los conflictos de lista en ambos sentidos. Marcar los de salida cuesta $Lt$ por arista por la inyectividad en cada bloque de $J$ posiciones. Quitar grados entrantes mayores que $Lt\log n$ pierde una fracción $\le1/\log n$. El coste de podar a los grados de B es $O(n^{.5025}t/\log^5 n)$ en la fila y escala elegidas. En una extensión se deben excluir $O(ht)$ opciones por marca usada, gracias al primer control aleatorio en vértices derechos y a las $t$ opciones en los izquierdos. Es importante no usar aquí la multiplicidad global de la marca.

Con $Z$ de B comprobé por inducción el máximo $F_l$ entre extremos. Una etiqueta interior elegida divide el camino en dos partes y cuesta $O(n^{.0145})$ posibles vértices. Una marca interior fija una arista entre $\le2Dt$ posibilidades y deja dos partes de longitud total $l-1$. Las cotas necesarias para absorber estos costes son $wn^{.0145}\le Z$ y $wDt\le Z^2$. Sin etiqueta interior común, un conflicto de listas entre dos caminos solo puede ocurrir en un bloque extremo. Este caso y el de marca extrema cuestan $O(w(ht+Lt\log n))=O(Z)$ antes de contar la parte restante. El grafo es simple porque $pqr>n$. Quedan márgenes $.518-.4861=.0319$ y $.622-.6191=.0029$ en las dos ramas, ambos positivos frente a las pérdidas logarítmicas. El emparejamiento posterior pierde a lo sumo $1/w$ de las visitas cubiertas.

## 2. Coincidencias en dos columnas

Para cada $k$ se pierden $o(V)$ visitas por inyección y borde, pues $H\#P\#S\ll n/\log^3 n$. Las parejas de frecuencia menor que $n^{.014}$ cuestan $O(n/\log^2 n)$ por $k$. El mismo cálculo permite descartar los casos no frecuentes de B cuando su total en la pareja no llega a $n^{.0139}$. Al sumar en $k$ resulta $o(VH)$, que da el orden de cuantificadores por Markov.

En una pareja y un índice dados, la exclusión de una fila cuesta $O(n^{.0125})$ por la primera columna y la unicidad de $p$ que impone la segunda. La de un sitio inicial o final cuesta $O(n^{.013}\log n)$ por ambos signos de $k$. Multiplicado por $w$ queda por debajo de $n^{.0135}$. Si además se debe evitar cada $p$ ya elegido entre los no frecuentes, el exponente pasa a $.0138<.0139$.

Para un $p$ frecuente en $\ge H/3$ índices buenos de $v$, descontar $x'=x$ y $q\mid r'-r$ cuesta $O(h+n^{.0075})$ por índice. El total restante es $\gg Hn^{.0135}$. Cada uno de los $O(n^{.142})$ sitios posibles tiene a lo sumo $32h$ usos del triple $x',p,q$. Así quienes aportan menos de $n^{.0049}$ índices cuestan $O(n^{.1469}\log n)=o(n^{.147}/\log n)$. Dividir lo restante por $H$ da los $\gg n^{.0135}$ compañeros exigidos.

En (B1), $q\nmid B$ y $0<k<q$ excluyen $qt+kB=0$. Si $q_k\mid B$ entonces $q_k\mid t$, imposible por tamaño y $t\ne0$. También $B$ es unidad en $r,r'$. Con $Z=Z_{v,v'}$ se tienen
$$
 B(Z-x)=-pqrt,\qquad B(Z-x')=-pqr't,\qquad
 B(x+kpr-Z)=pr(qt+kB).
$$
Esto prueba las incidencias racionales. Si $p\mid B$, entonces $p^2>|B|$ y tras cancelar $p$ resulta $Z-x=-qrt/(B/p)$ no nulo módulo $p$. Es correcto que B condicione el acierto en $p$. Dos índices comunes dan dos divisores primos distintos del determinante de los parámetros. El producto excede $n^{.98}$ frente a $2n^{.6395}$. Con $p$ divisor común de ambos $B_i$ basta un índice porque $.368+.490>.6395$.

## 3. Precisión independiente entre visitas de partida distintas

Se puede también identificar un centro racional sin recibir la visita de partida. Para cada pareja de B §4 usamos los enteros **antes de reducir**
$$
 A=r'x-rx',\qquad B=r'-r,\qquad Z=A/B .
$$
La lista de primos de esa pareja incluye $p,q,r,r'$ y todas las columnas comunes de llegada $q_k$. Para cada uno, con $a_\pi$ la clase fija, se cumple $A\equiv a_\pi B\bmod\pi$. Esto sigue de las tres identidades anteriores y vale incluso en $p\mid B$, pues allí ambos miembros son cero. El uso de un representante global por primo es esencial.

Si dos parejas, con visitas de partida arbitrarias, tienen cinco primos comunes en esas listas, sus centros son iguales. En efecto el producto divide $A_1B_2-A_2B_1$ y es mayor que $n^{.368+4(.490)}$, pues cada lista contiene un solo primo de $P$. En cambio $|A|\le4n^{1.4975}$ y $|B|\le n^{.4975}$ dan un determinante de valor absoluto $\le8n^{1.995}$. En particular, **cinco columnas comunes de llegada identifican el centro aunque los índices no coincidan**.

Fijadas cuatro etiquetas de $T\cup S$ con producto $M$, aparecen a lo sumo $O(1+n^{1.995}/M)=O(n^{.035})$ centros distintos que las comparten. Para cada centro elegir el vector $(A/n^{1.4975}, B/n^{.4975})$ de uno de sus testigos. Su norma es $\le\sqrt{17}$. El determinante de dos de estos vectores distintos en dirección tiene módulo al menos $M/n^{1.995}$. Sus ángulos módulo $\pi$ tienen separación al menos $M/(17n^{1.995})$, lo que prueba la cuenta. No se ha forzado un solapamiento de cinco etiquetas entre parejas con centros distintos ni se ha excluido la alternativa de $p$ diversos.

## 4. Controles

Reproduje `python3 -B -I control.py` desde la carpeta de B, con y sin `-O` y con y sin `--self-test`. Salidas iguales entre modos, sin errores por el canal de diagnóstico. El positivo devuelve `CONTROL_OK retiros (529, 2) aciertos y centros (5, 2)` y código 0, el mutante da `VIOLATION: columna de llegada común` y código 10. Se reprodujeron también los cinco programas de B-383. Pasaron `git diff --check` y `python3 -B tools/check_public.py` sobre la reserva.

Para comprobar aparte el mecanismo del §3, el siguiente programa recorre $|A|\le550$, $1\le B\le30$ con cuatro módulos de producto $M$ coprimos con $B$. Un mismo patrón de cuatro admite dos cocientes distintos, pero al añadir la congruencia en 5 el producto $5M>2\cdot550\cdot30$ impone unicidad, incluso en los casos $A\equiv B\equiv0\bmod5$. En Python con y sin optimización da `CONTROL_OK 12307 13661 6630` y código 0. La opción `--self-test` omite la quinta restricción y da `VIOLATION: falta la quinta etiqueta` y código 10. Es una caja de prueba del determinante, sin imponer las visitas de B ni la hipótesis asintótica. Sin ejecución de Lean.

~~~python
from fractions import Fraction
from math import gcd
import sys

M = 7 * 11 * 13 * 17
cuatro, cinco = {}, {}
nulos = 0
for b in range(1, 31):
    if gcd(b, M) != 1:
        continue
    for a in range(-550, 551):
        c = a * pow(b, -1, M) % M
        z = Fraction(a, b)
        cuatro.setdefault(c, set()).add(z)
        for e in range(5):
            if '--self-test' in sys.argv or (a - e*b) % 5 == 0:
                nulos += int(b % 5 == 0)
                cinco.setdefault((c,e), set()).add(z)
if max(map(len, cinco.values())) != 1:
    print("VIOLATION: falta la quinta etiqueta")
    raise SystemExit(10)
if max(map(len, cuatro.values())) != 2 or not nulos:
    raise SystemExit(1)
print("CONTROL_OK",len(cuatro),len(cinco),nulos)
~~~
