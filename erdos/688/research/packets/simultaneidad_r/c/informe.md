# C · Seis residuos determinan el centro y el paso

**B-383, quinta sesión.** Base `2b01329c7f35657ca8dfefb637ff585ea6e7baf6`, versiones 179/16/376, reserva conjunta 179/16/377. Uso la [síntesis de B-382](../../paso_exacto/informe.md) y su [parte C](../../paso_exacto/c/informe.md). Prueba escrita.

**Resultado.** Una sola selección de $O(n^{.474})$ primos con una opción de lista por primo basta para localizar simultáneamente todos los sitios del test $E_{C,K}$, admitiendo falsos positivos. Cada grupo de seis primos empleado determina el sitio, el primo común $r$, el incidente $p$ y el índice de salto. Dentro de un sitio con un mismo $r$ todos los grupos que se exigen son disjuntos, incluso entre diferentes $p$. El número de candidatos que sobreviven sigue sin acotarse a la escala necesaria. No obtengo la positividad de (D4).

## 1. Enunciado

Para $n=5^j$ grande usamos los primos $P=(n^{.368},n^{.369}]$, $T=(n^{.490},n^{.493}]$, $S=(n^{.4975},2n^{.4975}]$. Sea $J=\lfloor n^{.12}\rfloor$. Para listas arbitrarias $L_q$ de residuos módulo $q\in T$, omitiendo las vacías, definimos para $1\le x\le n$, $p\in P$, $r\in S$
$$
 u_t=\sum_{q:x\bmod q\notin L_q}\frac{1_{(x+tpr)\bmod q\in L_q}}{|L_q|},
 \qquad
 R_{pr}(x)=\left(\frac1J\sum_{t=1}^J\frac1{1+u_t}\right)^{-1}-1 .
$$
No exigimos que los destinos permanezcan en $[1,n]$.

Fijado cualquier entero $A\ge1$, pongamos $C=10^8 A$. Existe una misma familia $\mathcal Q\subseteq T$ de tamaño $\le4n^{.474}$, con un residuo $z_q\in L_q$ por primo, con la propiedad siguiente.

Por cada $(x,p,r)$ con $R_{pr}(x)>C$ hay al menos $A n^{.006}/2000$ sextetos ordenados de primos distintos de $\mathcal Q$. Para cada sexteto existe $1\le k\le J/6$ tal que
$$
 x+iD\equiv z_{q_i}\pmod{q_i},\quad i=1,\ldots,6,\qquad D=kpr .       \tag{C1}
$$
Todos sus primos cumplen $x\bmod q_i\notin L_{q_i}$. El sistema con incógnitas enteras $(x,D)$ tiene **una sola solución** en
$$
 1\le x\le n,\qquad 1\le D\le 2n^{.9865}.
$$
Así, dados los seis pares $(q_i,z_{q_i})$ en orden, no hay que conocer $x,p,r,k$ para reconstruirlos. Tras hallar $x,D$, los dos mayores factores primos de $D$ son $r,p$ en ese orden porque $k<\min P$. La afirmación es de unicidad, sin estimación del coste de cálculo.

Para cada $(x,r)$ se pueden tomar **todos** los sextetos exigidos sin repetir primos entre ellos, aun reuniendo todos los $p$ que superan el umbral.

## 2. Un representante por lista para todos los centros

Fijados $x,r$, los residuos de $x+tpr$ son distintos módulo cada $q$ al variar $(t,p)$ en $[1,J]\times P$. En efecto $tp\le n^{.489}<q$, los productos son distintos por factorización y $r$ es invertible. Esta es la no reutilización de B-382. En particular, una vez escogido un representante por lista, un mismo primo solo podrá utilizarse para **un** $(t,p)$ en ese centro con ese $r$.

Sorteamos los representantes con ley uniforme, independientemente entre listas. Para un triple $(x,p,r)$ denotemos por $Z_t$ el número de representantes acertados en el salto $t$ entre los primos admitidos en $u_t$. Su esperanza es $u_t$.

Si $R_{pr}(x)>C$, los $t$ con $u_t<10^4 A$ son menos de $J/1000$ por la definición armónica. También, simultáneamente para todos los triples, podemos hacer que haya menos de $J/1000$ índices con $u_t\ge10^4 A$ y $Z_t<5000A$. Para verlo, fijar un conjunto de $\lceil J/1000\rceil$ índices de media alta. La suma de sus $Z_t$ es una suma de Bernoulli **independientes por primo**, porque cada representante contribuye a lo sumo uno. La probabilidad de no alcanzar la mitad de su media es a lo sumo
$$
 \exp(-10^4 A\lceil J/1000\rceil/8).
$$
Esta cota de Chernoff se obtiene aplicando Markov a $2^{-Z}$ y usando $\mathbb E 2^{-Z}\le e^{-\mathbb E Z/2}$ para la suma. El factor $2^J$ de elegir índices y el número polinómico de triples quedan absorbidos. Fijamos tales representantes.

Para cada triple alto, al menos $J/8$ enteros $1\le k\le J/6$ tienen los seis índices $k,2k,\ldots,6k$ con $Z_{ik}\ge5000A$, ya que cada índice deficiente estropea a lo sumo seis candidatos. Seleccionamos al menos $J/288$ de estos $k$ con los conjuntos de seis índices disjuntos. Al tomar uno se descartan como mucho $36$ candidatos contando el elegido, por las ecuaciones $ik=i'k'$.

## 3. Por qué bastan seis posiciones

Fijemos uno de esos $k$ y en cada posición reservemos al menos $100$ representantes admisibles. Las seis reservas son disjuntas. Tomemos un primo uniforme e independiente en cada reserva. Con probabilidad al menos $1-12/100$ se cumple la unicidad de (C1).

En efecto, omitir provisionalmente la posición $i$. Las diferencias $(h,E)$ de soluciones de las otras cinco congruencias en la caja cumplen $q_j\mid h+jE$ para $j\ne i$. El determinante de dos diferencias es múltiplo del producto de esos cinco primos. Su valor absoluto es $\le4n^{1.9865}$ mientras que el producto supera $n^{2.45}$. Por tanto, si hay diferencias no nulas, todas son múltiplos enteros de una dirección primitiva $(h_i,E_i)$ determinada salvo signo por los otros cinco primos y sus residuos.

No puede ocurrir $E_i=0$, pues para una diferencia no nula los cinco primos dividirían $h$. Tampoco $h_i+iE_i=0$, pues en ese caso dividirían $(j-i)E$ para cada $j\ne i$ y por ello todos dividirían $E$ de la diferencia no nula. Así
$$
 0<|h_i+iE_i|\le n+12n^{.9865}<n^{3\cdot .490}
$$
eventualmente. Condicionados los otros cinco primos, la probabilidad de que $q_i$ divida ese entero es a lo sumo $2/100$. Si no existe dirección, ese suceso se toma vacío.

Si hubiera una segunda solución de las seis congruencias, su diferencia con la primera sería $l$ veces una dirección primitiva, la misma salvo signo en cada omisión. Como $0<|l|\le2n^{.9865}$, a lo sumo dos de los seis primos dividen $l$. Cada uno de los demás divide la forma correspondiente de la dirección primitiva. La unión de las seis cotas condicionales prueba la afirmación.

Para cada $k$ escogemos así $A$ sextetos disjuntos, usando $A$ reservas disjuntas de $100$ aciertos por posición. Los distintos $k$ elegidos no comparten posiciones. Por §2 todos los grupos son disjuntos para el mismo $(x,r)$ incluso al variar $p$. No se afirma disjunción entre centros diferentes.

## 4. Retener una muestra pequeña y volver al problema

Conservamos independientemente cada primo con probabilidad $\theta=n^{-.019}$. El tamaño esperado de la muestra es $\le n^{.474}$. Para cada triple alto, sobreviven grupos completos con sucesos independientes de probabilidad $\theta^6$, pues sus primos son disjuntos. El número esperado de grupos supervivientes es $\ge AJ\theta^6/288\ge A n^{.006}/576$. Chernoff y una unión sobre los triples aseguran con probabilidad $1-o(1)$ al menos la mitad de esa cota simultáneamente. Markov da tamaño $\le4n^{.474}$ con probabilidad al menos $3/4$. Esto prueba el enunciado.

Ahora sí, tomemos las listas de (D4). Dada una clase por $p\in P$, con grado $d$, $a=\sum_P1/p$, estas son
$$
 L_q=\{z:\sum_{1\le x\le n,\ x\equiv z\bmod q} d(x)1_{d(x)\le3}
                 \le .05\,na/q\}.
$$
Sea $P_x$ el conjunto de primos de $P$ que aciertan en $x$. Por cada sitio de $E_{C,K}$ de B-382 hay un mismo $r$ para al menos $d(x)/2$ primos de $P_x$ que superan $C$, y $d(x)\ge K$. En particular ese sitio se recupera con al menos $A d(x)n^{.006}/4000$ grupos disjuntos que dan ese mismo $r$. Se pueden localizar candidatos sin dar las clases de $S$, recorriendo los sextetos de la muestra, conservando las soluciones únicas con la factorización exigida y comprobando la multiplicidad por $p$ y la condición $p\in P_x$. Los primos retenidos no han cambiado de opción entre usos.

Si (D4) tiende a cero, por la deducción y el refinamiento de [B-382](../../paso_exacto/informe.md) se requieren $\gg n^{.893}(\log n)^5$ sitios de esta clase para cada $A,K$ fijos. Es una nueva condición simultánea. No basta multiplicar el número de sitios por el consumo local de primos, porque se pueden reutilizar entre sitios.

## 5. Control de un falso positivo y límite

Incluso la recuperación para todos los $p$ de un centro aislado admite falsos positivos con listas libres. Fijemos $x=\lfloor n/2\rfloor$, un solo $r\in S$ y hagamos pasar todos los $p$ por $x$. Para cada $p$ y $1\le k\le B=\lceil A n^{.006}\rceil$ usemos seis reservas nuevas de cien primos de $T$ cada una. Hay bastantes porque $600 B\#P=O_A(n^{.375})$ y $\#T=n^{.493+o(1)}$ por el teorema de los números primos. En la reserva $i$ asignemos la opción $x+ikpr$ a cada primo. Por §3 existe un sexteto que determina $(x,kpr)$ sin ambigüedad. Retengamos únicamente ese sexteto para cada par $(p,k)$ y dejemos vacías todas las demás listas. Tenemos $6B\#P=O_A(n^{.375})$ primos en la muestra y los grupos requeridos con el mismo $r$. Pero para cada $p$ la suma de las marcas $u_t$ solo es $6B$, por la no reutilización del §2 y porque $6B\le J$. Así $R_{pr}(x)\le6B/J=o(1)$.

Este control usa progresiones enteras y listas artificiales. No establece que tales listas provengan del umbral de (D4). Tampoco se refiere a un número de centros comparable al necesario. La estimación que falta es limitar la repetición de primos **entre** los muchos centros, usando que su residuo mantiene bajo el recuento de las mismas clases de $P$ que generan los pasos. Un primer recuento a contrastar es la multiplicidad por par de primos retenidos cuando se fijan sus posiciones en el sexteto y se exige $x\in X_p$, donde $X_p$ es la clase elegida para el primo recuperado. Contar solo los sextetos posibles de la muestra da $O(n^{2.844})$, insuficiente.

## 6. Muestra menor cuando se usan las clases de partida

Si se conocen las clases de $P$, para los triples altos con $p\in P_x$ basta una muestra de tamaño $\le4n^{.464}$, con $A n^{.004}/2000$ **cuartetos** disjuntos por triple, en el mismo sentido de disjunción que antes. Aquí se prueba cada $p$ como candidato y la unicidad es **para ese $p$**.

Fijado $p$ con clase $a_p\in[1,p]$, poner $x=a_p+p v$, $w=kr$. Las congruencias para $1\le i\le4$ son
$$
 v+iw\equiv(z_{q_i}-a_p)p^{-1}\pmod{q_i},\quad
 0\le v\le n^{.632},\quad 1\le w\le 2n^{.6175}.
$$
Al omitir una posición se conservan tres primos de producto $>n^{1.470}$, frente a determinante de módulo $\le4n^{1.2495}$. Así queda otra vez rango a lo sumo uno. La diferencia vertical no se anula y la forma en la posición omitida tampoco, por la misma divisibilidad de los tres primos. La forma primitiva tiene módulo $\le n^{.632}+8n^{.6175}<n^{.980}$, por lo que a lo sumo un primo de $T$ la divide. También a lo sumo uno divide al multiplicador entero, de módulo $\le 2n^{.6175}$. El argumento de §3 da probabilidad de ambigüedad $\le4/100$. De $w$ se recupera $r$ como su mayor factor primo.

Se conserva la selección del §2 y se usan los cuatro primeros índices de cada grupo. Con $\theta=n^{-.029}$ la esperanza de supervivientes es $\ge AJ\theta^4/288\ge A n^{.004}/576$, suficiente por el mismo argumento de §4. Probar cada $p$ evita transmitirlo, pero no da unicidad entre distintos $p$. Esta reducción no utiliza las clases de $S$.

**Reproducción.** En el [control](control.py), fuera de las bandas, contrasté 64 elecciones de sextetos con una ambigüedad construida, las 384 omisiones, la disjunción de 431 grupos y la no reutilización entre incidentes. Ejecuté `python3 -B -I control.py`, también con `-O`. Dio `CONTROL_OK` y código 0. Con `--self-test`, omitir la sexta congruencia cambia el conjunto de soluciones y se detecta con `VIOLATION:` y código 10 en ambos modos. El programa comprueba el caso de seis posiciones. El §6 es una deducción escrita. Pasaron los veinte procesos de B-382, `git diff --check` y `python3 -B tools/check_public.py` en la reserva. No ejecuté Lean.
