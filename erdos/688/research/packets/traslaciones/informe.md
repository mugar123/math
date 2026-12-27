# B-68 · Traslaciones y clases compatibles

Codex-traslaciones, 26 de diciembre de 2026. Argumento escrito y control finito. Queda abierta la densidad positiva de la unión de filas enteras.

## Resultado

Tomo las franjas de primos
\[
 A=(n^{0.369},n^{0.3695}],\qquad B=(n^{0.3695},n^{0.370}].
\]
Escribo \(N=|A||B|\asymp n^{0.7395}/\log^2 n\) por el teorema de los números primos. Una fila de paso \(d=pq\) es una clase completa módulo \(d\) en \([1,n]\). Un bloque de longitud \(2m\) y salto \(t\) consta de los puntos \(z+jtd\), \(0\le j<2m\), dentro de la fila. Para \(t=1\) son términos consecutivos.

Para todo \(n\) suficientemente grande hay \(m\asymp\log n/\log\log n\) y un conjunto \(E\subset[1,n]\) de tamaño \(O(n^{0.7395}/\log^5 n)=o(N)\) tales que

* Con clases libres por producto, **las N filas** pueden tener cada una un bloque de longitud \(2m\) dentro de E.
* Con una clase fijada por cada \(p\in A\), **a lo sumo \(O(n^{0.4085})\) filas** pueden tener tal bloque dentro de E. Se permite todavía elegir la clase de \(q\) según \(p\). La cota es uniforme en las clases, incluso elegidas tras ver E.

Esto vale para \(t=1\) y también, cambiando E, para cualquier entero impar \(1\le t\le n/(4mD)\), donde \(D\asymp n^{0.7395}\) se fija abajo. El mayor salto admisible hace que el bloque de los productos \(pq\asymp D\) recorra una distancia comparable a n.

En particular falla el siguiente paso de tipo maximal. Si \(M_{d,t}(E)\) es el máximo, sobre el origen entero, de la fracción de los \(2m\) puntos del bloque que caen en E, **no** hay una cota uniforme
\[
 \#\{(p,q): M_{pq,t}(E)=1\}\le C |E|.
\]
Hasta exigir todos los puntos y hacer crecer la longitud como arriba deja un cociente que tiende a infinito. El mismo ejemplo refuta la versión ponderada por la longitud de fila, con lado izquierdo \(\sum_{M=1}\lfloor n/(pq)\rfloor\), que aquí es \(\asymp n\) por Mertens. Esta última desigualdad, de ser cierta, habría resuelto el problema por aplicación a la unión S. La separación cuantifica qué se pierde al maximizar el origen por producto.

## Un test necesario que conserva las clases

Sea \(F\subset[1,n]\) cualquiera. Para cada p se puede seleccionar una clase \(c_p\bmod m\) diferente. Si \((t,m)=1\) y m es potencia de dos, los \(2m\) términos de todo bloque visitan exactamente dos veces esa clase, a distancia \(mtpq\). Para una clase fijada \(a_p\bmod p\) pongamos
\[
 H_p=\{x\in F:x\equiv a_p\pmod p,\ x\equiv c_p\pmod m\}.
\]
Para p fijo, cada q con bloque en F da un par distinto de \(H_p\), pues la diferencia recupera q. Así el número de productos con bloque en F está acotado por
\[
 \sum_{p\in A}\binom{|H_p|}{2}.
\]
Se puede minimizar en \(c_p\) después de fijar \(a_p\). Incluso se pueden contar solo diferencias de la forma indicada. En particular, si F contiene todas las filas acopladas y cada fila tiene al menos \(2mt\) términos, para cada p cada uno de los m subconjuntos debe tener al menos \(\sqrt{2|B|}\) puntos. Este test por sí solo resulta débil para el soporte completo.

## Construcción por cifras

Sean \(b=\lfloor0.7395\log_2 n\rfloor+1\), \(D=2^b\), \(a=\lfloor0.36\log_2 n\rfloor\), \(U=2^a\), \(h=b-2a\) y \(T=2^h=D/U^2\). Elegimos m como la mayor potencia de dos que no exceda \(h/(12\lceil\log_2 b\rceil)\). Para n suficientemente grande, \(m\ge2\), \(m\mid U\), \(U<\min A\) y \(T\ll n^{0.0195}\).

Descomponemos cada entero impar \(1\le d<D\) en base mixta. Las cifras llevan índices en el orden \(0,m,1,2,\ldots,m-1,m+1,\ldots,2m-1\). Las dos primeras tienen base U. Repartimos los h bits restantes lo más equitativamente posible entre las demás, cada una de base potencia de dos. Cada base \(B_i\) es al menos \(b^6\) para n grande por la elección de m. Si \(w_i\) es el producto de bases anteriores y \(0\le e_i<B_i\) es la cifra, se tiene
\[
 d=\sum_i w_i e_i,\qquad w_0=1,\quad w_m=U.
\]
Para cada \(j\in[0,2m-1]\) entero formamos
\[
 x_j(d)=t\left(2mD+\sum_i(j-i)w_i e_i\right).
\]
Todos los puntos están en \([1,4mtD]\) por \(\sum w_i e_i=d<D\). Las diferencias sucesivas son \(td\). Sea E la unión de estos puntos para todos los j y d considerados. El valor de \(x_j\) ignora la cifra j, luego
\[
 |E|\le\sum_j D/B_j\le 2mD/b^6.
\]
Cada producto solicitado es uno de esos d. Basta elegir su clase libre como \(x_0(d)\bmod d\) y prolongar la fila en ambas direcciones dentro del intervalo.

Para aplicar el test tomamos \(c_p=0\). Se tiene \(x_j(d)\equiv tjd\pmod m\), pues los pesos salvo el primero son múltiplos de U. Por tanto solo contribuyen \(j=0,m\). Fijadas las cifras de índices distintos de \(0,m\), hay T posibilidades conjuntas para esas cifras. En la capa 0 solo varía el término \(-tmU e_m\), y en la capa m solo \(tm e_0\). Ambos coeficientes son unidades módulo p ya que \(t<p\) para n grande. Cada una de esas dos cifras recorre menos de p valores. Así **cualquier** clase módulo p recibe como máximo \(2T\) puntos múltiplos de m. El test da
\[
 |A|\binom{2T}{2}\ll n^{0.3695+2(0.0195)}=n^{0.4085}.
\]
La cota acoplada sigue valiendo si se permite buscar en el mismo E un salto impar distinto por producto, escogido después de ver E. En efecto todo bloque que quepa en el intervalo tiene salto \(t'\le n/(pq)<n^{0.262}<\min B\). Para p fijo la diferencia entre las dos anclas, dividida por \(mp\), es \(t'q\) y determina q como su mayor factor primo. De nuevo cada par de anclas sirve a lo sumo a un q.

Se han contado también los bloques accidentales que mezclan puntos procedentes de distintos productos. El mismo argumento funciona si se fija únicamente el lado B, con exponente 0.409.

## Límite del argumento

La construcción conserva los desplazamientos exactos de cada bloque. Se distingue así del relajamiento geométrico M3. Un bloque utiliza solo \(2m=o(n/(pq))\) puntos por fila. Aun cuando el salto sea grande, no hay garantía de que sus puntos intermedios caigan en E. Por ello no se refuta ninguna de las dos cotas de densidad para filas enteras. La estimación acoplada usa las fibras pequeñas de este E particular. Para el soporte general faltaría controlar las diferencias en esas fibras a muchas escalas o usar simultáneamente bloques que llenen la fila. No se mejora la potencia de soporte de [momentobanda](../../../concentracion/ronda6/momentobanda.md), ni se deducen W, un descenso de \(1/e\) o la cota \(9/25\).

## Control reproducible

Desde este directorio se ejecuta `python3 verificar.py`. Se recorren todos los d impares menores que D en dos modelos finitos. Se enumeran todas las clases de p y todos los pares de anclas en cada clase. Para cada distancia válida se prueban los m posibles lugares de la primera ancla dentro del bloque. Esto calcula el máximo unilateral exacto, con la clase de q libre por producto.

| m | U | bases restantes | t | primos A | primos B | libres | máximo unilateral | cota |
|---|---|---|---|---|---|---:|---:|---:|
| 2 | 256 | 2, 2 | 3 | 257 a 317 | 331 a 823 | 924 | 24 | 336 |
| 4 | 8 | seis bases 2 | 1 | 11 a 23 | 29 a 173 | 155 | 25 | 40640 |

El segundo control muestra una cota vacua. Son modelos de la construcción con bases pequeñas. Se comprueba aparte la distribución de bits para \(n=2^k\) con \(k\in\{20000,20001,99999,100000,1000000\}\). El modo normal termina en `CONTROL_OK` con código 0. Con `--self-test` se sustituye la cota de la fibra por cero y se obtiene `VIOLATION: fibra p=257 clase=48 tamaño=6` con código 10. Estos cálculos son evidencia finita. No se ha ejecutado Lean ni una revisión independiente.
