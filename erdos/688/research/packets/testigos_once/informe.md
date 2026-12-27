# B-308 · Coberturas con el primo 11 desde 1871 hasta 2477

Los [82 testigos](testigos.json) cubren **todos los 607 tamaños** de ese intervalo con los primos de $[11,n]$. Frente al tamaño 2477 del dictamen de [Iban Ameztoy](https://erdosproblemaday.com/submission/0wue9a), se baja en **606** y se aporta una lista propia de residuos también en 2477. La primera lista, la de 1872, sirve sin cambios en 1871.

Hay además una obstrucción por pesos. Si $N_{11}$ es el primer tamaño que admite el corte inclusivo 11, el resultado de este paquete es

$$
1223\le N_{11}\le1871,\qquad
L(n)=11\quad(1871\le n\le2236),\qquad
11\le L(n)\le13\quad(2237\le n\le2477).
$$

La igualdad abarca 366 tamaños. Las cotas superiores se comprueban aquí sin usar los trabajos paralelos sobre el 13. El avance principal de esta entrega es constructivo. Determinar $N_{11}$ y controlar el crecimiento asintótico siguen siendo preguntas abiertas.

## 1. Qué comprueban las listas

Para un entero $n\ge2$ y un primo $q\le n$ se elige exactamente un residuo $a_p$ por cada primo $q\le p\le n$. Una cobertura exige

$$
D(x)=\sum_{q\le p\le n,\ p\ {\rm primo}}[x\bmod p=a_p]\ \ge1
\quad(1\le x\le n).
$$

El mayor $q$ posible, cuando existe, es $L(n)$. El corte estricto de [experiment.py](../../../experiment.py) se configura con `cutoff=10` para incluir el 11. En la formulación con $n^c<p\le n$ se obtiene $\varepsilon_n=\log L(n)/\log n$ como supremo. Para un exponente estrictamente menor se pueden completar las clases de los primos adicionales. En el extremo se pierde el primo $L(n)$ y una cobertura con los primos restantes contradiría su maximalidad. En particular $\varepsilon_{1871}>0{,}31826$, pues $11^{50000}>1871^{15913}$.

Como en el argumento por tramos de Beltran recogido en [parciales-27](../../prior_work/parciales-27.md), entre primos consecutivos $b,b'$ la lista de primos permanece fija en $[b,b'-1]$. Para cada primo $1871\le b\le2477$ se entrega el testigo de $e=\min(b'-1,2477)$, válido por restricción en todo $[b,e]$. El objeto guarda `n` igual a $e$, `q` igual a 11 y `residuos`, en orden creciente de primos, con $0\le a_p<p$. [verificar.py](verificar.py) reconstruye las listas por división de prueba, exige todos los extremos en orden, comprueba los representantes y marca los sitios de cada clase en cada uno de los 607 tamaños. En 1871 contrasta también cada sitio por congruencias directas.

Sea $H$ el número de huecos, $W=\sum_x(D(x)-1)_+$ el exceso de incidencias y $J=\sum_x\binom{D(x)}2$ el número de cruces sin ordenar. En las coberturas $W=\sum D(x)-n$.

| $n$ | primos | $H$ | $W$ | $J$ | máximo de $D$ |
|---:|---:|---:|---:|---:|---:|
| 1871 | 282 | 0 | 257 | 1255 | 46 |
| 1872 | 282 | 0 | 257 | 1255 | 46 |
| 1873 | 283 | 0 | 261 | 1356 | 48 |
| 2477 | 363 | 0 | 414 | 2207 | 61 |

En 1871 hay 1666 sitios de grado uno, 196 de grado dos, ocho de grado tres y el sitio 906 de grado 46. Este último aporta 1035 cruces y solo 45 unidades de exceso.

## 2. Búsqueda y obstáculo en 1867

[buscar.cpp](buscar.cpp) numera internamente los sitios de 0 a $n-1$ y al emitir suma uno a cada residuo módulo su primo. Concentra las clases iniciales en un centro. Para 74 extremos bastan prefijos hasta 173 o 199 y un remate por pesos y votos, adaptado del prototipo de B-306. Cada primo libre vota por una clase de peso máximo si supera el valor reservado a un solo acierto. Los pesos de los sitios disputados bajan, los de los sitios sin demanda suben. Se fijan en lotes las clases que reciben más votos. Cuando quedan al menos tantos primos como huecos, se dedica uno a cada hueco y se completan los sobrantes.

Los ocho extremos 1872, 1876, 1878, 1888, 1900, 1906, 1912 y 1972 usan también una etapa que prepara parejas. Los parámetros reproducibles de `ensayos` son el tamaño, el centro en base cero y la semilla. Los primos hasta 211 pasan por ese centro. Para entender la selección posterior, sean $U$ los huecos y $F$ los primos libres. Si $m=|U|-|F|>0$ y cada primo solo puede recibir dos sitios como máximo, asignar una vez cada hueco a algún primo que lo cubra exige al menos $m$ parejas disjuntas con primos distintos. Suponiendo $m\le|F|$, se sigue la condición necesaria

$$
S=\sum_{\text{mayores }m\text{ de } U} x -
  \sum_{\text{menores }m\text{ de } U} x -
  \sum_{\text{menores }m\text{ de } F} p\ \ge0.
$$

En efecto, la diferencia en cada pareja es un múltiplo positivo de su primo. La suma de diferencias no supera la obtenida con los dos extremos de $U$.

Para $a\le b$ y $L$ auxiliares, al acotar por separado las tres sumas, se obtiene

$$
S\le \sum_{x\in U}((a-x)_++(x-b)_+)
       +(b-a-L)m+\sum_{p\in F}(L-p)_+.
$$

Al retirar un primo $p\le L$ y cubrir los sitios nuevos $A$, el cambio en el lado derecho es

$$
\sum_{x\in A}\big(L-b+a-(a-x)_+-(x-b)_+\big)-(2L-b+a-p).
$$

El programa usa esta expresión como puntuación para clases de tres o más sitios. Ajusta precios según la demanda y actualiza mensajes que estiman cuánto se perdería al dejar cada sitio a otro primo. Fija primero alternativas muy separadas de su segunda opción y deja una reserva para el remate. Mientras haya primos capaces de recibir más de dos sitios, $S$ solo orienta esta búsqueda. La prueba positiva depende exclusivamente de las listas.

**Límite de la reutilización.** El primo anterior a 1871 es 1867. Dentro de la primera lista se puede tomar cualquiera de las seis ventanas $[1+j,1867+j]$, $0\le j\le5$. Conservemos en ella las clases de los primos hasta $\lfloor1867/2\rfloor$, trasladándolas junto con la ventana, y dejemos libres los 127 primos mayores hasta 1867. Ahora sí cada primo libre admite a lo sumo dos sitios. Para $j=0,1,2$ quedan 205 huecos, $m=78$ y $S=-332$. Para $j=3,4,5$ quedan 206, $m=79$ y $S=-577$. `probar_ventanas` descarta las seis reparaciones, incluso permitiendo cambiar todas las clases de los primos altos. Una nueva búsqueda en 1867 con centro 895 en base cero y semilla 23153 dejó un déficit mínimo de un sitio en 200 remates. Queda abierta la posibilidad de otras elecciones. El próximo ensayo debe cambiar también clases por debajo de la mitad y contrastar la holgura de parejas antes de intentar el remate.

## 3. Cotas superiores con asignación al primer primo

Se amplía el descuento de los cruces con un solo primo de B-306. Para cualquier primo base $b\ge q$, en $[1,b]$ usamos

$$
h=\lfloor b/3\rfloor,\quad d=\lfloor b/16\rfloor,\quad
w_x=d+\min(x,b+1-x,h),\quad M=h+d,\quad
T=\sum_xw_x=bd+h(b+1-h).
$$

La parte variable de $T$ se cuenta por las $h$ capas de longitudes $b+2-2j$, $1\le j\le h$. Si $n\ge b$, restrinjamos a este intervalo cualquier elección de clases para $[1,n]$ y asignemos cada sitio cubierto al **menor** primo que lo cubre. Las contribuciones quedan disjuntas.

Para $q\le p\le b$ una clase forma una fila $x=r+ip\le b$, $1\le r\le p$, $i\ge0$. La clase elegida para un primo anterior $t$ elimina de la contribución de $p$ todos los índices de una clase módulo $t$, porque $p$ es invertible módulo $t$. Tomamos solo los primeros $s$ primos anteriores, o todos si hay menos. Definimos $C_p$ como el máximo peso restante sobre $r$ y sobre **todas** las elecciones de esas clases de índices, permitiendo que varíen de una fila a otra. Se borra su unión. Se obtiene una cota superior válida para cualquier asignación común.

Cada primo adicional $b<p\le n$ alcanza como máximo un sitio de $[1,b]$. Con $e=\pi(n)-\pi(b)$ y $\Delta=T-\sum C_p$ se tiene

$$
M H\ge\Delta-eM.
$$

Por tanto, si $\Delta>0$ se excluyen el tamaño $b$ y todos los tamaños hasta justo antes del $\lceil\Delta/M\rceil$-ésimo primo siguiente. `excluir` repite la prueba en el primer primo que queda. No se presupone monotonía al entrar un primo nuevo.

**Cálculo de $C_p$.** Si $v=b\bmod p$, las filas tienen longitud constante en cada uno de $[1,v]$ y $[v+1,p]$ cuando son no vacíos. Con las clases de índices fijadas, el peso restante es afín por tramos en $r$. Los únicos quiebres internos posibles son $r\equiv h$ y $r\equiv b+1-h$ módulo $p$. Basta evaluar los extremos de ambos intervalos y esos dos representantes en $[1,p]$. El reflejo $x\mapsto b+1-x$ conserva pesos e invierte los índices, llevando clases de índices a clases. Permite conservar solo el menor entre $r$ y $1+((b-r)\bmod p)$.

`mejorar` maximiza sobre las clases de índices recursivamente. Para una fila y una marca ya alcanzada se busca la parte positiva del margen restante sobre la marca. Se prueban las pérdidas en orden creciente, poniendo temporalmente a cero las entradas eliminadas. Si una clase tiene pérdida cero, elegirla domina todas las demás porque deja disponibles todos los pesos positivos. Si un primo es mayor que la longitud, él y los posteriores pueden elegir una clase vacía. Una rama cuyo margen ya no supera la mejor ganancia conocida no puede mejorarla, pues las pérdidas siguientes son no negativas. En la recursión se resta esa mejor ganancia del margen y se suma solo la mejora devuelta.

| $q$ | intervalo de $b$ con $s=0$ | intervalo de $b$ con $s=3$ | $s=5$ desde | último $n$ excluido |
|---:|---:|---:|---:|---:|
| 11 | 11–718 | 719–1096 | 1097 | 1222 con el refuerzo siguiente |
| 13 | 13–1408 | 1409–2110 | 2111 | 2236 |
| 17 | 17–2399 | 2400–2477 | — | 2477 |

Por ejemplo, para $q=13$ los últimos siete pares $(b,\Delta)$ son $(2111,4265)$, $(2143,961)$, $(2161,119)$, $(2179,697)$, $(2203,1283)$, $(2213,262)$ y $(2221,149)$. El siguiente primo tras 2221 es 2237. Para $q=17$ se llega a $b=2417$ con $\Delta=68285$ y $M=956$, suficiente para alcanzar 2477. Si se excluye $q$ se excluye todo corte superior, porque se podrían completar las clases omitidas. Así se obtienen las afirmaciones sobre $L$ al combinar las exclusiones con los testigos.

## 4. Refuerzo de la exclusión del 11

En $b=1103$ aún se tiene $\Delta=48>0$, lo que cubre hasta 1108. En los cuatro bloques finales se fijan en común las clases de 11, 13 y 17 y, cuando hace falta, la del 19. Para un prefijo fijado, se sustituye la suma de sus $C_p$ por el peso exacto de la unión. Se ponen a cero en $w$ los sitios de dicha unión, obteniendo $z$. Para cada primo posterior con $8p\le b$ podemos sustituir $C_p$ por

$$
\min\left(C_p,\ \max_{r\bmod p}\sum_{x\equiv r\ (p)}z_x\right).
$$

Las dos cantidades acotan la misma contribución asignada a $p$. Todos estos ahorros son no negativos. Para admitir $e$ primos nuevos basta obtener un ahorro total de al menos $1+eM-\Delta$ en **cada** elección del prefijo.

| $b$ | $\Delta$ | $M$ | $e$ | ahorro exigido | ternas que requieren el 19 | último $n$ |
|---:|---:|---:|---:|---:|---:|---:|
| 1109 | −184 | 438 | 5 | 2375 | 140 | 1162 |
| 1163 | −1329 | 459 | 3 | 2707 | 149 | 1192 |
| 1193 | −2383 | 471 | 1 | 2855 | 147 | 1212 |
| 1213 | −2828 | 479 | 1 | 3308 | 162 | 1222 |

`fijar_clases` elimina por reflexión una de dos elecciones simétricas de la primera clase. Para cada prefijo examina simultáneamente los residuos $u$ del primo siguiente $t$. En una fila de paso $p$ con primer sitio $r$, resta la masa de los índices $i\equiv(u-r)p^{-1}\pmod t$ usando los pesos ya reducidos por el prefijo. Recorre las filas por masa inicial decreciente. Puede parar para ese primo si cada máximo acumulado alcanza el menor entre $C_p$ y la mayor masa inicial pendiente. Puede dejar de examinar un residuo en cuanto logra el ahorro exigido. Al pasar de tres a cuatro clases recalcula las cotas posteriores, conservando solo la contribución exacta del prefijo. Esto impide contar dos veces un ahorro.

Como contraste se ensayó también una enumeración directa auxiliar en C++ de las $11\cdot13\cdot17\cdot19$ cuádruplas por bloque, recorriendo todos los primeros sitios de fila. Coincidió en la exclusión de los cuatro bloques. El verificador autónomo reproduce la prueba mediante las podas anteriores.

En 1223 el prefijo de residuos $(6,10,12,5)$ para $(11,13,17,19)$ sobrevive. `limite_cuatro` comprueba que tanto la terna inicial como la cuádrupla dejan el criterio sin concluir, con margen final $-91$. Es una limitación de estos parámetros. Se puede ramificar en 23 solo para las cuádruplas supervivientes y modificar la ventana del peso.

## 5. Reproducción y relevo

Desde la raíz, con Python 3.12.14 y GNU C++ 14.2.0, en Linux x86-64, basta la biblioteca estándar. La búsqueda usa un hilo. Su salida coincide byte por byte con los datos, incluso al recompilar con `-O2 -fsanitize=undefined -fno-sanitize-recover=all`. El verificador no compila ni ejecuta el buscador.

~~~sh
set -eu
p=research/packets/testigos_once
w=$(mktemp -d)
g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$p/buscar.cpp" -o "$w/buscar"
"$w/buscar" > "$w/testigos.json"
cmp "$w/testigos.json" "$p/testigos.json"
python3 "$p/verificar.py"
python3 -O "$p/verificar.py"
rc=0
python3 "$p/verificar.py" --self-test || rc=$?
test "$rc" -eq 10
rc=0
python3 -O "$p/verificar.py" --self-test || rc=$?
test "$rc" -eq 10
rc=0
"$w/buscar" 1867 895 23153 || rc=$?
test "$rc" -eq 1
python3 experiment.py
python3 tools/verification/packet_gate.py check --packet-dir "$p" --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

El control afirmativo devuelve 0 y la mutación devuelve 10. En ambos modos de Python se observaron las mismas salidas respectivas.

~~~text
CONTROL_OK q=11 testigos=82 tamaños=607 huecos=0 L=11 en 1871..2236, L<=13 hasta 2477, primer_11=1223..1871
VIOLATION: n=1871, primer hueco en 1217
~~~

La mutación cambia de 1217 a 1218 el residuo del primo 1871. Se ensayaron también en una copia un corte erróneo, un extremo alterado, representantes negativos, booleanos o iguales al primo, datos ausentes o adicionales y claves repetidas. Fueron rechazados. Una criba de Eratóstenes y `experiment.measure(n,10,...)` confirmaron cero huecos en los 607 tamaños. El control de 43 del proyecto da redundancia 7 y capacidad 41 al retirar el 3. El control estático del paquete pasó sin avisos, el control público local pasó y la comprobación de espacios en blanco fue limpia. La ficha no traía controles específicos. Quedan fuera de esta entrega la revisión independiente por otro agente, Lean y la promoción al estado global.

**Procedencia.** Autor `testigos_once`, B-308, lote 185, base de reserva `2acbc4550e5f7d7c2c9a875e382629886ec01412`, copia `80edd975a2a33abcc9a04fb9e4014f1a7606ffbe`, versiones 115/14/236. Al cotejar con `main` local `39215dda5d4f542c13a1020820b52fcc5281e30b` (117/14/246), las dos fuentes de la ficha seguían sin cambios. No había remoto. La referencia de [teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml#L13053-L13066) se consultó a través de la nota local. El dictamen de Ameztoy se leyó también en la copia pública local, sin acceso a las listas privadas ni a sus fuentes Lean. Se acredita a `testigos_siete` el prototipo `para_once.cpp` y la idea de descontar cruces con el primer primo en B-306. Los cálculos de aquí se reconstruyen íntegramente en los archivos entregados.

Huellas SHA-256 de las fuentes, del antecedente B-306 leído en `2fa8a2ab57e01b97d38c1eed94585c835c62074f` y de los tres archivos de cálculo.

~~~text
1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8  research/prior_work/parciales-27.md
525f6f202cc8299a584f85dad5120efc3284fc82ceeefcbc63c7e93ccd9eb4df  experiment.py
c84c42c5e913ac133b13bb3c0bacf48bee3ca6ea89f18b40f16566abd60546da  ad_0wue9a.txt
da1616ba9c22f40bd993eb61c105687c31386215d45f1b7ed31f48d3a18f33fd  para_once.cpp
1e56b05f8e5fcb01e8c52c48b8a42e0351e3f7b28863422bc5503413392ce46b  research/packets/testigos_siete/informe.md
897bff3cc69107fcea82f41e1e6f4dc0c55e89e0fae524877d4ee9b33b6daba9  buscar.cpp
dc9ac4806209e5f6d13478da0b17626040dfb940bd2c91340bfcd9bc6794db4d  testigos.json
7b4ca0d7fba61d6a8e842b5f8c89ae1da4a7b459f087a53eb014d4c53734ea19  verificar.py
~~~
