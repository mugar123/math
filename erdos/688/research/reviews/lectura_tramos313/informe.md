# B-313 · Dictamen sobre los cortes 11 y 13

**Favorable** a la prueba escrita y a los datos del [informe de B-313](../../packets/once_trece/informe.md), §§1–5. Para toda elección de **una clase por primo** de $[q,n]$, la unión deja algún sitio de $[1,n]$ sin cubrir cuando $q=11$ y $11\le n\le1290$, o cuando $q=13$ y $13\le n\le2410$. Si $1\le n<q$ la familia es vacía. Los límites inferiores para el primer tamaño admisible son 1291 y 2411. La prueba no decide si se alcanza alguno de esos límites.

En 1321 y 2477 los dos prefijos centrales del §4 admiten continuación fraccionaria. Esto descarta la desigualdad estricta de precios para esos prefijos incluso sobre una subventana, manteniendo los primos libres del tamaño original. La mezcla por sí sola deja abierta la cobertura entera.

Revisión independiente por el agente de IA de OpenAI Codex `lectura_tramos313`, lote 199, 27 de diciembre de 2026 UTC. Autor de B-313, el orquestador de Codex como `once_trece`, lote 190. El [control propio](control.py) usa la biblioteca estándar de Python y los certificados de la copia local. No invoca verificadores ni buscadores ajenos.

## 1. Empalmes y descuento

Mi criterio de refutación fue detectar un tamaño sin tratar, una tupla de clases ausente, un máximo de clase incorrecto, un margen nulo o un déficit tras gastar toda una mezcla. Empecé por recalcular las sumas sobre progresiones y representar los prefijos por tuplas. Cerré la comprobación al cubrir todos los bloques y construir las dos asignaciones fraccionarias completas.

En el primer tramo tomo $b$ igual al último primo hasta $n$. El conjunto de primos de $[q,n]$ coincide con el de $[q,b]$. Si una elección cubriese $[1,n]$ cubriría $[1,b]$. Con $h=\lfloor b/3\rfloor$ y $w_x=\min(x,b+1-x,h)$, la suma $T=h(b+1-h)$ resulta de sumar las longitudes $b+2-2j$ de las capas $w_x\ge j$, para $1\le j\le h$.

Sea $A_d(i)$ el peso de los $x$ con $x-1\equiv i\pmod d$. Si $R_p$ es la clase elegida, la unión se descompone en $R_q$ y la unión de los $R_p\setminus R_q$ para $p>q$, restringiendo todo a $[1,b]$. Cada diferencia tiene peso a lo sumo $\max_i A_p(i)-\min_i A_{pq}(i)$ porque la intersección es una clase módulo $pq$ por coprimalidad. Aunque varias clases concurran en un sitio de $R_q$, se descuenta una incidencia distinta de cada $p>q$ y queda la de $q$. El margen es

$$
T-C+D,\qquad C=\sum_{q\le p\le b}\max_i A_p(i),\qquad
D=\sum_{q<p\le b}\min_i A_{pq}(i),
$$

con sumas sobre primos. Su positividad impide cubrir.

**Otro cálculo de los extremos.** Escribo $v=b\bmod d$. Divido los residuos en $[0,v-1]$ y $[v,d-1]$ y omito el primer intervalo si está vacío. El número de términos de $A_d(i)$ es constante en cada intervalo. Cada término es cóncavo en $i$, por ser mínimo de tres funciones afines. La reflexión $x\mapsto b+1-x$ invierte cada intervalo de índices. Así basta evaluar el extremo izquierdo para el mínimo y el centro redondeado hacia abajo para el máximo, y comparar entre intervalos. Si $d>b$, el segundo intervalo da clases vacías. La opción `--completo` contrasta también cada extremo con el recorrido de todos los residuos para $d\le b$. Esto verifica las cuentas sin usar la fórmula de arcos del autor. Con la notación del §2 del autor, la parte constante $puv+ut+vs$ cuenta los productos con algún factor constante y la intersección restante tiene tamaño entre $\max(0,s+t-p)$ y $\min(s,t)$, también si algún arco es vacío.

| $q$ | Tamaños | Inicios primos | Menor margen | Último $b$ | $T$ | $C$ | $D$ | Margen en ese $b$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 11 | 11 a 952 | 157 | 24 | 947 | 199395 | 207627 | 8296 | 64 |
| 13 | 13 a 1788 | 272 | 36 | 1787 | 709835 | 735518 | 26192 | 509 |

En 953 y 1789 los mismos cálculos dan $-124$ y $-14$. Ahí falla esta cota y se necesitan otros certificados. La idea de descontar la primera intersección procede de [B-306](../../packets/testigos_siete/informe.md).

## 2. Ventanas y tuplas

Cada bloque $[b,r]$ fija los primos consecutivos $P$ desde $q$ hasta $k\le b$. Para la cola tomo **todos** los primos $k<p\le r$. Los que superan $n$ solo incrementan la cota superior. El programa comprueba que la lista ordenada de tamaños de todos los bloques coincide, sin repeticiones, con cada intervalo indicado. Esto trata los saltos de la lista de primos dentro de los bloques.

En una fila $(a,w,C)$ verifico $0\le a<\prod P$, $k\le m=|w|\le b$ y pesos enteros no negativos. Para cada $w_x>0$ exijo $\gcd(x-a,\prod P)=1$. Ningún primo del prefijo en las clases de $a$ alcanza ese sitio. Para cada primo libre $p$ compruebo que $C_p$ es el máximo exacto de las sumas de clase. Si hubiese cobertura, cada peso positivo se cobraría al menos una vez por esos primos. Se contradice $\sum_x w_x>\sum_p C_p$. Es el criterio de David Balsa y Juan Beltran, con las ventanas de [B-307, §3](../../packets/tabla_fija/informe.md) y el antecedente fraccionario de su §5.

Enumeré el producto cartesiano $\prod_{f\in P}\{0,\ldots,f-1\}$. Para cada fila marqué las tuplas $((a+t)\bmod f)_{f\in P}$ con $0\le t\le b-m$. En ellas una hipotética cobertura se restringe a $[t+1,t+m]$ y se transporta por $x\mapsto t+x$. Para cada tupla $u$ sin marca exigí que $((b+1-u_f)\bmod f)_{f\in P}$ tuviera marca. En ese caso se refleja primero **todo** $[1,b]$, conservando exactamente una clase por primo. La ventana original se obtiene por $x\mapsto b+1-t-x$, con desplazamiento $b-m-t$ en la fórmula del autor. El procedimiento evita presuponer la simetría de las elecciones y no precisa reducir las tuplas a un solo resto.

| $q$ | Tamaños | Bloques | Filas | Máximos | Tuplas | Solo por reflexión | Filas de margen 1 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 11 | 953 a 1290 | 9 | 416 | 82212 | 17303 | 8526 | 56 |
| 13 | 1789 a 2410 | 13 | 782 | 264800 | 42653 | 20740 | 95 |

Las tuplas se suman por bloque. Para el 11 hay dos bloques de $11\cdot13$ y siete de $11\cdot13\cdot17$. Para el 13 hay tres de $13\cdot17$ y diez de $13\cdot17\cdot19$. Los 29 266 casos que precisan reflexión muestran qué se perdería al omitirla con las filas dadas. En $[1063,1116]$ la fila $a=871$, $m=991$ pesa 65 340 y sus máximos suman 65 339. Al bajar $w_6$ de 14 a 13, todos los máximos permanecen iguales. La desigualdad deja de ser estricta y el control rechaza la fila.

### Comprobación aritmética independiente

En `--completo` dividí los pesos en filas de longitud $p$, completé con ceros la última fila y sumé por columnas con `zip_longest`. Si $p>m$ se omiten solo columnas de suma cero. El máximo no cambia porque hay pesos no negativos. Se recorrieron de esta manera los **347 012 máximos**. El índice de columna corresponde a $x-1$ y es una permutación de las clases de $x$.

El modo ordinario también comprueba cada máximo. Usa cifras de base $B=2^e$ con $e$ múltiplo de ocho y $H=B/2$ mayor que $\max(w)\lceil m/\min R\rceil$ y que toda cota suministrada. Aquí $R$ es la cola. En el entero $Z=\sum_{i=0}^{m-1} w_{i+1}B^i$, formo grupos de $k'$ filas de longitud $p$. Tomo $k'=N$ si $N=\lceil m/p\rceil\le5$ y $k'=\lceil\sqrt N\rceil$ en otro caso. Sumo las copias de $Z$ desplazadas hacia abajo $jk'p$ cifras para $0\le jk'<N$, y retengo las $k'p$ cifras bajas. Sumo las copias del resultado desplazadas $ip$ cifras para $0\le i<k'$ y retengo las $p$ cifras bajas. Cada fila $jk'+i$ aparece una vez, con ceros fuera de rango. Las sumas parciales en cada cifra se refieren a subconjuntos de una misma clase y caben sin acarreos.

Si $S_i$ son las cifras finales y $U_p=\sum_{i=0}^{p-1}B^i$, sumo $(H-C_p)U_p$. Las nuevas cifras $H+S_i-C_p$ pertenecen a $[1,B-1]$. Alguna debe tener el bit de $H$ activo y ninguna debe conservarlo al restar $U_p$, sin préstamos. Ambas condiciones equivalen a $\max_i S_i=C_p$. El autor usa otros pliegues, por potencias de dos, y su modo rápido solo necesita cotejar la cota superior. El modo directo de autor y ambas vías de mi control confirman la igualdad.

## 3. Mezclas completas y alcance de los precios

Para $n=1321$ tomo $P=(11,13,17)$ en el sitio 661. Para $n=2477$ tomo $P=(13,17,19)$ en el sitio 1239. Construí una matriz de fichas $M_{p,j}$ con una fila por cada primo libre hasta $n$ y una columna por cada residuo de ese primo. Acumulé cada terna comprobando el módulo, el resto, la integridad y la positividad de su masa. Cada fila tiene presupuesto $d=10000$. Para cada sitio $x$ que deja libre el prefijo, calculé $I_x=\sum_p M_{p,x\bmod p}$. Con $U$ el conjunto de esos sitios, sean $F=\sum_{x\in U}(d-I_x)_+$ y $L=\sum_p(d-\sum_j M_{p,j})$.

| $n$ | Sitios libres | Primos libres | Ternas | $F$ | $L$ | $L-F$ | Carga mínima final en fichas |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1321 | 1042 | 209 | 1172 | 480434 | 499810 | 19376 | 10018 |
| 2477 | 2038 | 359 | 2286 | 852074 | 870224 | 18150 | 10008 |

Como contraste adicional, fijé $z=d+\lfloor(L-F)/|U|\rfloor$. La demanda $\sum_x(z-I_x)_+$ es a lo sumo $F+(z-d)|U|\le L$. Recorrí los sitios y los primos en orden creciente y asigné a cada sitio las fichas que faltaban según su crédito **inicial**, eligiendo en cada primo el residuo del sitio. Los beneficios indirectos solo aumentan la carga. Completé las filas con el residuo cero y volví a sumar cada fila y cada sitio desde la matriz final. Los mínimos de la última columna son de esta construcción de control. Para la afirmación de B-313 basta alcanzar 10 000.

Al dividir por $d$, cada fila es una distribución. Para cualesquiera pesos reales $w_x\ge0$ sobre $U$, el precio máximo de cada primo domina la media de sus precios de clase según esa distribución. Por tanto

$$
\sum_{p\in R}\max_j\sum_{\substack{x\in U\\ x\equiv j\ (p)}} w_x
\ \ge\ \sum_{x\in U}w_x\sum_{p\in R}M_{p,x\bmod p}/d
\ \ge\ (z/d)\sum_{x\in U}w_x.
$$

Basta extender por cero cualquier precio sobre un subconjunto de $U$. Esto cubre las subventanas, aun trasladadas o reflejadas junto con las clases. Si se cobran también sitios ya alcanzados por el prefijo, las clases fijas pagan al menos esos pesos. Se conserva la lista de primos libres del tamaño original. Reducir esa lista al recortar una ventana o fijar una clase entera adicional cambia el problema. Estas dos mezclas reparten la masa de algunos primos entre varias clases.

## 4. Conexión con el #688 y límites

Comprobé por restos la [lista de B-310 en 1879](../../packets/mascara_primos/ejemplos.json), procedente de la búsqueda de `testigos_once`. Hay 285 primos desde el 11, 2142 incidencias, máximo 47 y ningún hueco. Con esta entrada adicional y la exclusión desde 13 resulta $L(1879)=11$. Si se usa la existencia de B-308 en cada tamaño de 1871 a 2410, se obtiene la misma igualdad en **540 tamaños**. Para extenderla de 2411 a 2477 hacen falta tanto las coberturas correspondientes como la exclusión adicional de B-314. Este dictamen no evalúa B-308 ni B-314.

Para cada una de esas igualdades, todo $0<c<\log(11)/\log n$ permite los primos desde 11 y se pueden completar los restantes arbitrariamente. Si $c\ge\log(11)/\log n$, la condición estricta $n^c<p$ solo admite un subconjunto de los primos desde 13. Podrían añadirse los omitidos sin perder la cobertura, contradicción. El supremo es $\varepsilon_n=\log(11)/\log n$ y no se alcanza. La prueba es finita, sin consecuencia sobre el límite ni sobre la cota de primer orden.

**Siguiente ensayo.** Para el corte 11 conviene probar en 1291 los precios con los tres primeros primos, conservar las tuplas que falte excluir y levantar cada una a los 19 residuos del siguiente primo como en [B-309](../../packets/ramas_cortas/informe.md). Una mezcla central en 1321 impide llegar a ese tamaño solo con el criterio de tres primos.

## 5. Trazabilidad y reproducción

Base `b636fdb6d188fcf1fe118f0cb880b6c8b46f4f28`, copia `057c39cf315046b02c57c69f7fd3417adda7441b`, rama `r20/lectura_tramos313`, versiones 119/14/250. Sin remoto configurado. Contrasté las nueve fuentes de la tarjeta y las nueve evidencias del relevo con los SHA-256 del [catálogo](../../../docs/research/priority-state.json). La integración de autor `879bad8e85d3bf060de3c11c6b87f60b88f9a4e7` conserva los mismos nueve ficheros. Solo se añadió el recibo al paquete. En `main` hasta `bdccb00a2a0b78f127796415430c4c0e7f341102`, versiones 120/14/252, no cambiaron estas fuentes. La decisión v120 sobre B-308 es externa a esta lectura.

Leí íntegros el informe, el control, los programas de búsqueda y las fuentes de la tarjeta. El diario, los intentos y los relevos ajenos se consultaron en lo pertinente. La [nota del 27](../../prior_work/parciales-27.md) da la procedencia de los criterios previos. No repetí la búsqueda numérica ni la revisión de las fuentes web. No ejecuté Lean. El dictamen cubre la matemática y los certificados enteros de B-313. La convergencia del buscador, la reproducción de sus propuestas y la formalización son cuestiones separadas.

Con Python 3.12.14 desde la raíz, los dos modos positivos devolvieron 0 con y sin `-O`. Los tiempos de CPU del modo ordinario fueron 5,40 y 5,84 segundos, y los del completo 45,07 y 45,86 segundos. La prueba adversaria devolvió 10 en ambas ejecuciones. Entre sus 25 alteraciones se incluyen los dos inicios donde falla el descuento, una hoja omitida, máximos aumentados y disminuidos, el margen nulo, el desbordamiento de una fila de la mezcla y el cambio de la clase del primo 1879. El verificador original dio ambos resultados positivos y rechazó sus siete alteraciones en los dos modos de Python. Reproduje además los controles anteriores B-306, B-307, B-309 y el ejemplo 43 de `experiment.py`. Pasaron el análisis estático sin avisos, el control de espacios de Git y el de archivos públicos. Para los dos ficheros nuevos se comprobó también que `git diff --no-index --check` frente a `/dev/null` no emitiera diagnósticos.

~~~sh
export PYTHONDONTWRITEBYTECODE=1
a=research/packets/once_trece/verificar.py
v=research/reviews/lectura_tramos313/control.py
python3 "$a" --detalle
python3 -O "$a" --directo --detalle
python3 "$a" --self-test
python3 -O "$a" --self-test
python3 "$v"
python3 -O "$v"
python3 "$v" --completo
python3 -O "$v" --completo
python3 "$v" --self-test
python3 -O "$v" --self-test
python3 experiment.py
python3 -O research/packets/tabla_fija/verificar.py
python3 -O research/packets/testigos_siete/verificar.py
python3 -O research/packets/ramas_cortas/verificar.py
python3 tools/verification/packet_gate.py lint-verifier "$v" --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

~~~text
CORTE 11 157 9 416 82212 17303 8526 56
CORTE 13 272 13 782 264800 42653 20740 95
MEZCLA 1321 1042 209 1172 480434 499810 10018
MEZCLA 2477 2038 359 2286 852074 870224 10008
CONTROL_OK B-313 11..1290 13..2410 1879 completo
VIOLATION: 25 alteraciones rechazadas por su causa
~~~

SHA-256 de las entradas principales y del control independiente.

~~~text
62de3c8ad64a744f1ad3b3c5691aff1e5d5c3b5b3507fb030f2df550a2e70979  once_trece/informe.md
0410aa360ff08c2eb73aa57345d0141dfe1858420f3e3fef3d46fce4071ffad5  once_trece/verificar.py
5b9f25db7ed0d0aae0d113fa67bee63352957e387e9ba79cd122589dc98341cb  once_trece/datos.json.xz
52aaa9e2214b70d10616cdc2bbc84111b33e90510de6f400f33f1a7b137f68e0  JSON descomprimido
0ad28fb38d8b2825445224235384aa98f3d9c9938c714619d6ca5063d14eb726  mascara_primos/ejemplos.json
1911df9eeb2e7d6340996c17aeac674b9fdb55e932ebda2e0cf081cc8613f5f9  lectura_tramos313/control.py
~~~
