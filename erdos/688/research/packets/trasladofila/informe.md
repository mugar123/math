# B-97 · Todos los retornos de una raíz pueden tener la misma altura

Codex-trasladofila, 26 de diciembre de 2026. Argumento escrito y control finito. W sigue abierta.

## Qué falla

Sea $S_x$ el conjunto de primos que aciertan en $x$. Llamo retorno a una posición $y\ne x$ de $[1,n]$ que conserva al menos dos etiquetas de $S_x$. En la fila de $p\in S_x$ se recorren **todos** los $y=x+jp$ del intervalo. Los retornos son exactamente aquellos con $j\ne0$ y $q\mid j$ para algún otro $q\in S_x$. Ese $q$ es único porque $n^{3a}>n$. Así, en las filas enteras se conoce el número exacto de etiquetas originales supervivientes, pero resulta falso el paso siguiente:

> En toda raíz de grado grande, una fracción positiva de los retornos ha de bajar de grado, por falta de etiquetas para reponer las perdidas.

Incluso se puede elegir el grado de **cada** retorno entre 2 y el de la raíz, independientemente de los demás. Una misma asignación realiza toda la tabla, en ambos sentidos y para todas las filas de la raíz. Se puede imponer que en el resto del intervalo no haya grados comparables. Otra variante conserva cualquier hipótesis previa $W=o(n)$ y las correlaciones globales con error $o(n)$. No presupongo que tal hipótesis sea realizable.

## Parámetros y construcción

Sean $P=n^a$, $Q=n^b$, $K=\lfloor n/P^2\rfloor$, $1/e<a<b<1/2$. Basta que el entero $t\to\infty$ cumpla
$$
 1+Kt^2\le P/2,\qquad Kt^3=o(Q/\log n). \tag{1}
$$
Hay potencias positivas admisibles, por ejemplo $t=\lfloor n^u\rfloor$ con $0<u<\min((3a-1)/2,(b+2a-1)/3)$. Si $b>(5a-1)/2$, se admite incluso $t=\lfloor n^{(3a-1)/2}/2\rfloor$. Para $a=0.369$, $b=0.48$ esto da la potencia $0.0535$, también por encima de $0.053$ de B-93. Aquí se permite reponer con etiquetas altas. Si se exige que todos los aciertos marcados estén en $(P,2P]$, se puede usar esa misma franja como reserva en vez de $(Q/2,Q]$ cuando $Kt^3=o(P/\log n)$, en particular para $u<(3a-1)/3$.

Fijar cualquier $S$ de $t$ primos en $(P,2P]$ y cualquier raíz $x$. Darles la clase de $x$. Construir
$$
 B=\{0\}\cup\{jpq:p<q\text{ en }S,\ 1\le |j|\le K\},
 \qquad Z=(x+B)\cap[1,n].
$$
Fuera de cero no hay dos parejas para el mismo desplazamiento de módulo menor que $n$. Tenemos $|Z|\le |B|\le 1+Kt^2$. Cada pareja da $n/(pq)+O(1)$ posiciones, incluida la raíz, de modo que $|Z|-1\asymp Kt^2$ uniformemente. En cada fila de la raíz hay $\asymp Kt$ retornos. En $Z\setminus\{x\}$ el grado debido a $S$ es exactamente dos.

Dada cualquier tabla $d_y\in\{2,\ldots,t\}$ en esos retornos, reservar $d_y-2$ primos nuevos para cada $y$. Se eligen sin reemplazo en $(Q/2,Q]\setminus S$ y se les da la clase de $y$. Descartar en cada elección todo primo que divida algún $y-z$ con $z\in Z\setminus\{y\}$. Son a lo sumo $2(|Z|-1)$ descartes, pues cada diferencia admite a lo sumo dos divisores primos de la banda. Hay $\asymp Q/\log n$ candidatos por el teorema de los números primos, y los usados y descartados juntos son $o(Q/\log n)$ por (1). Vale el mismo cálculo con la reserva baja bajo su hipótesis más fuerte. Los primos restantes pueden evitar $Z$ porque $|Z|<p$ para cada uno. Esto realiza $S_x=S$ y $D(y)=d_y$ exactamente.

**Variante con control de todas las demás posiciones.** Elegir uniformemente entre los candidatos permitidos en cada paso. Para $z\notin Z$, una plaza destinada a $y$ acierta en $z$ con probabilidad condicional $O(\log n/Q)$, por los dos divisores posibles. Con $m\le Kt^3$ plazas, la probabilidad de al menos $l$ aciertos es a lo sumo $(Cm\log n/Q)^l/l!$ por unión sobre las plazas y condicionamiento sucesivo. Para los primos libres elegir independientemente clases uniformes entre las permitidas. Cada probabilidad es $\le 2/p$, con suma acotada por Mertens, así que la misma cota factorial vale con numerador $C_1^l$. Con $l=\lceil\log n\rceil$ se pueden evitar los dos sucesos simultáneamente en todo $[1,n]$. Fuera de $Z$ acierta como máximo un primo de $S$. En particular, para $t$ potencia positiva y la tabla constante $t$, el máximo es $t$ y, en cada fila de $S$, las únicas posiciones de grado $\ge t/2$ son la raíz y todos sus retornos. La proporción de éstas en la fila es $O(t/P)=o(1)$. Esta variante por sí sola no controla W.

## Intervención sobre una asignación arbitraria

Se puede conservar casi toda la asignación previa en vez de controlar el máximo. Fijada aquélla y fijado $S$, para una proporción $1-o(1)$ de raíces enteras $x$ se puede realizar **cualquier** tabla anterior cambiando primos de masa recíproca $o(1)$. La raíz se toma en medida uniforme, no ponderada por energía.

En efecto, sea $F_x$ el conjunto de primos cuya antigua clase toca $Z$. Promediando en $x$ y usando todo $B$ antes del recorte,
$$
 \mathbb E_x\sum_{p\in F_x}1/p
 \le |B|\sum_p (1/p^2+1/(np))
 \ll |B|/(P\log P)+|B|/n=o(1).
$$
Para los cuadrados basta sumar la cota de Chebyshev en franjas diádicas. Aplicar Markov con el umbral raíz cuadrada de la cota. Se mantienen los primos libres fuera de $F_x$ y se desvían los libres de $F_x$ a cualquier clase que evite $Z$. La masa cambiada $\mu$ queda acotada por la masa de $F_x$ más $t/P+2Kt^3/Q=o(1)$ con el mismo cambio de escala para la reserva baja.

Si $M$ es el número de primos cambiados y $D'$ el grado nuevo, entonces
$$
 |W'-W|\le\sum |D'-D|\le 2(n\mu+M),\qquad
 \sum |D'-D|^2\le 4n(\mu+\mu^2)+4M^2=o(n).
$$
Para la segunda cota, mayorar por el doble de la suma de los cuadrados de los grados viejo y nuevo restringidos a los primos cambiados. En cada cuadrado los primos distintos aportan a lo sumo $n\mu^2+M(M-1)$ por el resto chino, y la diagonal $n\mu+M$. Se usa $M\le Q=o(\sqrt n)$. Por Cauchy y los mismos recuentos en la banda entera, todas las correlaciones de $D$ o de $G$ con sus traslaciones cambian en $o(n)$ uniformemente, extendiendo por cero. También la suma de las diferencias absolutas entre las energías puntuales $D(D-1)$ vieja y nueva es $o(n)$.

Hay estabilidad incluso al recorrer **cualquier fila entera**, para las etiquetas diferentes de la que define la fila. Si $D_{-p}$ omite $p$, para todo residuo $c$ y todo salto entero $h$,
$$
 \frac p n\sum_{1\le z\le n,\ z\equiv c\ (p)}
 |D'_{-p}(z+h)-D_{-p}(z+h)|
 \le 2(\mu+pM/n)=o(1).
$$
Cada clase cambiada de otro primo $r$ aporta a lo sumo $n/(pr)+1$ en el intervalo recortado. Se permite tomar $c=x\bmod p$ después de la intervención. Este control en media no implica estabilidad condicionada a un retorno.

## Alcance y control

La energía marcada es $O(Kt^4+t^2)=o(n)$ por (1), pues $Kt^3=o(Q/\log n)$ y $t\le P$ con $PQ=o(n)$. No se obtiene un contraejemplo para una raíz típica en la medida de parejas. Tampoco se pueden iterar libremente las reservas desde cada destino. A diferencia del ejemplo puntual de B-93, aquí se prescriben todos los múltiplos de cada pareja, sin exigir un mismo primo exterior. El ejemplo deja abierta una mejora por promediación que obligue a compartir etiquetas entre muchas raíces. No prueba ni descarta $W=o(n)$, ni mejora el exponente general.

En este directorio, `python3 -B verificar.py` dio `CONTROL_OK casos 128 primos 39` y código 0 en 0,91 s. Para $n=100000$, $a=2/5$, $b=499/1000$, $S=\{191,193,197\}$ y raíces 42000 y 50001, recorre las filas completas y las 64 tablas binarias por raíz. Comprueba los grados, el recuento para la media, las clases modificadas, las dos cotas globales y la estabilidad en las tres filas para cuatro saltos. La máxima masa cambiada fue aproximadamente 0,0461142. El control `python3 -B -O verificar.py --self-test` exigió descenso en algún retorno de la tabla constante y dio código 10 con `VIOLATION: se exige descenso en algún retorno 42000 [3979, 4373, 5137, 78863, 79627, 80021] 3`. Es evidencia finita. No se ejecutaron auditoría del proyecto, Lean, lean_gate ni revisión entre familias. Las dos preguntas originales siguen abiertas.
