# B-340 · Revisión de los ciclos de ocho primos y las ternas dirigidas

**Dictamen favorable como prueba escrita de (1)–(11) y de la implicación condicional de §6.3.** En los cubos, un fallo con margen fijo obliga a más de $0.0024665 M$ ciclos disjuntos en incidencias, cada uno de ocho primos distintos, con $0<|h|<M^{1/5-\eta/32}$. En la otra banda la unión $o(M)$ obliga a los pasos alternos y a la recuperación desde las ternas dirigidas de ambos sentidos, tomadas antes del recorte de caminos. No encontré un error que exija cambiar la prueba de autor.

**Límite.** Queda abierta la exclusión aritmética para clases libres. La séptima parte y la mejora de $1/e$ para el #688 siguen sin probarse. La observación de §2.3 con parámetro fijo y los ejemplos discriminantes de esta revisión se presentan aparte del dictamen sobre el original.

Lectura independiente de Codex, `lectura_ciclos340`, lote 235 del 28 de diciembre de 2026 UTC. Revisé el trabajo de `ciclos_cubos`, lote 231, en la revisión `adb6fa2b2c6dbe8a434ded421e9940ceaf30c7fc`.

| Fichero | SHA-256 |
|---|---|
| [Informe de B-340](../../packets/ciclos_cubos/informe.md) | `00f7143f57e5bd7be66e976d932cc5b372717268340cd2debc487a95b4993967` |
| [Control de autor](../../packets/ciclos_cubos/verificar.py) | `d8d0bf170906191395a8f275c1b39ebd8f5f11ce09a9b4f2cc6fce9a9e7b8970` |

Parto de $I=[1,M]\cap\mathbb Z$ y de una única clase $X_q$ en $I$ por primo de la franja indicada en cada caso. Represento su primer sitio por $c_q\in[1,q]$ y cuento los índices desde cero. Denoto por $U$ la unión, $D(x)$ el grado y $E=\sum_q|X_q|$. Una incidencia es $(q,x)$ con $x\in X_q$. El objetivo de la revisión es decidir si las dos hipótesis de unión pequeña de B-340 fuerzan, con los mismos residuos, las cuotas de ciclos y la recuperación declaradas, y qué daría su exclusión para el #688.

Intenté primero refutar la extracción en grafos irregulares con etiquetas y marcas repetidas. También examiné si una colisión de sitios puede sobrevivir a la elección de las ternas, si se pierde la disjunción al cambiar el sentido y qué información hace falta para reconstruir una clase. El criterio de cierre era justificar las implicaciones (1)–(11) y su aplicación condicional o aislar el primer fallo con su alcance.

## 1. Escalas, hipótesis y aplicación

En una franja fija $M^a<q\le M^b$, $0<a<b\le1$, escribo $s=\log(b/a)$. Para (1) basta que $A(y)=\sum_{q\le y}(\log q)/q=\log y+O(1)$. En efecto, por sumación parcial contra $1/\log y$ el error en los recíprocos es $O(1/\log X)$ desde cualquier extremo inferior $X\ge2$. Para obtener $A$, los primos en $(m,2m]$ dividen en producto a $\binom{2m}m$, así que por escalas diádicas $\sum_{q\le y}\log q=O(y)$ y por separación en $\sqrt y$ se tiene $\pi(y)\ll y/\log y$. En $\log(\lfloor y\rfloor!)$ retirar los pisos del primer sumando cuesta $O(y)$, y suprimir las potencias superiores cuesta a lo sumo $y\sum_{j\ge2}\log(j)/(j(j-1))=O(y)$. La estimación de la integral de $\log$ da $A$. En **cualquier** subintervalo de $I$ de $H$ enteros la masa de incidencias es
$$
 H\sum_{M^a<q\le M^b}\frac1q+O(\pi(M^b)).
$$
Esto justifica tanto $E=(s+o(1))M$ como las cotas locales de ventanas. Para $a>1/2$ dos etiquetas distintas fijan a lo sumo un cruce en $I$, pues $q q'>M$.

Uso $f_M(a)$ para el mínimo de la fracción ocupada en la franja **completa** $(M^a,M]$ y $f(a)=\liminf_M f_M(a)$. Dado $L$, tomo el último $M=8^j\le L/\log L$. Se tiene $M=o(L)$ y $\log M\sim\log L$. Al trasladar las clases disponibles a cada bloque completo de longitud $M$, faltan los primos de $(M^a,L^a]$ para medir el mínimo local. Completarlos cuesta a lo sumo $\log(\log L/\log M)+o(1)$ de fracción, incluyendo los redondeos. Tras perder menos de $M$ sitios al final queda $f_L(a)\ge f_M(a)-o(1)$. La otra desigualdad de límites inferiores es por subsucesión. Así $f(2/3)<1/7$ da **un mismo** $0<\eta<1/7$ y cubos $M=N^3$ con $N=2^j\to\infty$ y $|U|\le (1/7-\eta)M$ en $N^2<q\le N^3$. La mera desigualdad estricta en infinitos tamaños con margen tendente a cero no da esta hipótesis.

El enlace con el #688 usa los primos $n^c<p\le n$ en orden decreciente. Cada acierto tras el primero cuesta una unidad de $W=\sum_x(D_{\rm total}(x)-1)_+$. Una fila de $p=n^t$ con primer sitio $r_p$ tiene $M_p=1+\lfloor(n-r_p)/p\rfloor$ términos. En sus índices desde cero, la clase de $q\ne p$ induce $i\equiv(c_q-r_p)p^{-1}\pmod q$. Para $0<c<1$ fijo los huecos satisfacen $h/n=1+\log c+W/n+o(1)$ uniformemente.

* Rehice [B-336 §§1 y 5.1](../../packets/umbral_filas/informe.md). Con $f(2/3)\ge1/7$, en $9/25<t\le7/16$ se completan con clases uniformes independientes, solo en el intervalo auxiliar, los primos faltantes de $(M_p^{2/3},M_p]$ hasta $p$, incluido él mismo si procede. La fracción $u$ cubierta por los disponibles cumple $(1-u)\min(1,2(1-t)/(3t))\le6/7+o(1)$. En efecto, la fracción media sin cubrir tras completar es a lo sumo $1-f_{M_p}(2/3)$. El factor es el producto de los complementos de las probabilidades de acierto con error uniforme $o(1)$ por (1) y $\sum_{k>M_p^{2/3}}k^{-2}=o(1)$. El mínimo absorbe el redondeo en $t=2/5$. Integrando en $dt/t$ a cada lado de $2/5$, la contribución a $W/n$ es al menos
$$
 B-o(1),\qquad B=\tfrac17\log(10/9)+\log(35/32)+\tfrac97\log(15/16).
$$
  La convergencia es uniforme al tender $\min M_p$ a infinito, por escalones en (1). En el corte $0.35999$, se pueden cobrar las mismas filas y $1+\log(0.35999)+B>0.000006536$. Por monotonía de la posibilidad de cubrir, $\limsup\varepsilon_n\le0.35999$ aunque el supremo finito no se alcance.
* En $(M^{0.583},M^{0.590}]$ bastaría una densidad inferior fija $d>0$, pues implica $f(0.583)\ge d$. Con $u=0.3679$, $v=0.3682$ se tiene $1/e<u<v<583/1583$. Para $u<t\le v$ se cumple $M_p^{0.583}>n^v$ eventualmente y todos los primos auxiliares son anteriores. Queda $W/n\ge d\log(v/u)-o(1)$, válido en el corte $\exp(-1-d\log(v/u)/2)$, con margen positivo en los huecos. La consecuencia es una mejora estricta en $1/e$. La banda corta por sí sola tiene capacidad $\log(590/583)+o(1)<1/7$.

## 2. Reconstrucción del apéndice B y de la extracción de ocho primos

### 2.1. Dos familias en el argumento previo

En el [apéndice B del dictamen de B-336](../lectura_septima/informe.md) se restringe a $M^{2/3}<q\le M^{4/5}$ con $s_0=\log(6/5)$. En el grafo bipartito de filas y sitios, con $B'$ filas, $v'$ sitios y $e'$ aristas, el potencial $e'-v'-d B'$ con $d=M^{1/5}/2$ no baja al retirar un sitio de grado $\le1$ o una fila de grado $<d$. Si cada fila se divide en bloques de $K=\lceil5 M^{1/5}\rceil$, $B'\le\pi(M^{4/5})+E/K$ y el coste por bloques es a lo sumo $(s_0/10+o(1))M$. Sin división ese coste es $o(M)$. Los márgenes por unidad de $M$ son al menos $0.9s_0-1/7-o(1)>16\cdot0.00132$ y $s_0-1/7-o(1)>16\cdot0.00246$, respectivamente.

Mientras el potencial es positivo, tras podar quedan al menos $d(d-1)^3$ recorridos de ocho aristas sin retorno inmediato desde una fila. Superan $B'$ porque $s_0/5<1/16$. Una repetición en un recorrido o una coincidencia de extremos entre recorridos distintos da un ciclo simple de longitud a lo sumo 16. Al retirarle las aristas se pierden a lo sumo 16 unidades. Un ciclo de cuatro aristas exigiría repetir el cruce de una pareja de primos o unir bloques disjuntos de la misma fila. De ahí los tres a ocho pasos. Una pareja vecina no se reutiliza porque el sitio y sus dos incidencias quedan fijados. Si se repitiesen todas las $r$ etiquetas, $2r\le k\le\min(8,\binom r2)$, imposible. El ejemplo del apéndice con $N=101$ y $K=80$ permite el 11003 en los bloques 0 y 1. Los seis bloques distintos no prueban seis primos distintos.

### 2.2. Trazas, marcas y condicionamiento

Rehice el lema de §3.1 para el grafo simple no vacío, sin regularidad. Se necesitan etiquetas diferentes en los dos extremos de cada arista, inyectividad de etiquetas entre los vecinos de cada vértice y marcas distintas en las aristas incidentes a cada vértice. Con grados $d_v\ge d\ge1$, sea $P_{uv}=1_{u\sim v}/\sqrt{d_ud_v}$ y $W_j=\operatorname{tr}(P^j)$. Como $P\sqrt{\boldsymbol d}=\sqrt{\boldsymbol d}$, $W_8\ge1$. Además $(P^2)_{vv}\le1/d$, así que $W_2\le B'/d$ para $B'$ vértices.

Para $T$ simétrica, en la base propia de $P$ el término de $\operatorname{tr}(TP^jTP^{l-j})$ asociado a $i,k$ es $|T'_{ik}|^2\lambda_i^j\lambda_k^{l-j}$. Para $l$ par y $j$ entre dos exponentes pares simétricos $r,l-r$, al tomar módulos y aplicar media aritmética y geométrica ponderadas queda la interpolación de los dos extremos. Estos suman el mismo valor por simetría. Esto incluye los autovalores negativos y los nulos, interpretando $P^0$ como la identidad.

* Para dos posiciones de vértice se suma sobre los proyectores diagonales de etiqueta con $l=8$. Las distancias 1 y 7 no aportan nada. Entre 2 y 6 se usa $r=2$. A distancia dos, igualdad de etiquetas en los dos vecinos del vértice intermedio fuerza identidad de vértices. Queda $\sum_v(P^2)_{vv}(P^6)_{vv}\le W_6/d$.
* Para dos posiciones de arista separadas $j$ pasos se suman los términos con $T$ igual a $P$ restringida a una marca, exponente $j-1$ y $l=6$. Aquí $r=0$. Cada marca es un emparejamiento, luego $\sum_T T^2$ es la diagonal de $P^2$. Vuelve a servir $W_6/d$. No hace falta que la marca sea única en el grafo.

Con $2\binom82=56$ parejas y $W_6^3\le W_2W_8^2$ por Hölder, la fracción ponderada defectuosa se acota por $56(B'/d^4)^{1/3}$, que da (3). Los extremos opuestos $u,v$ reciben masa $(P^4)_{uv}^2/W_8$. Condicionados a ellos, las dos mitades de $u$ a $v$, tras invertir la vuelta, son independientes de ley proporcional a sus pesos. Para algunos extremos con masa positiva, el fallo condicional es a lo sumo (3). Con (2) es menor que $1/(2t)$, por lo que entre $2t$ mitades independientes hay en media menos de $t$ parejas malas. Se puede suprimir un elemento por pareja mala y conservar al menos $t$ caminos. Como $t\ge2$, cualquier defecto dentro de un camino también habría dado una pareja mala. Esto fuerza etiquetas distintas incluso entre los extremos comunes y evita toda repetición de marca en el grupo.

### 2.3. Usar ambos extremos y contar incidencias

Con $\delta=\eta/4$, $\beta=4/5-\delta$, $\gamma=1/5-\delta/8$, $t=\lfloor M^{\delta/8}\rfloor$, se conserva $M^{2/3}<q\le M^\beta$. Emparejar en cada sitio da al menos $(E-|U|)/2$ aristas. La arista de una pareja determina el sitio único y sus bloques. Esto prueba la simplicidad y la condición de etiquetas vecinas, y la disjunción de las incidencias emparejadas da la condición de marcas. Una ventana de $\lceil M^{\beta+\gamma}\rceil$ enteros tiene $O(M^\beta)$ bloques de $\lceil M^\gamma\rceil$ índices por la cuenta local de §1, incluso en los restos. En todas las ventanas hay $O(M^{1-\gamma})$ bloques.

Al podar repetidamente con $d=M^{\gamma-\delta/100}$ cada vértice se cobra una vez y se pierden $O(M^{1-\delta/100})$ aristas. Incluso después de extraer grupos, en el resto no vacío podado se cumple
$$
 t(B'/d^4)^{1/3}\ll M^{\delta/8-(0.46\delta)/3}=M^{-17\delta/600}.
$$
Por eso se puede repetir la extracción hasta agotar el grafo. En cada grupo se retiran $4t$ aristas. Emparejar caminos pierde a lo sumo $1/t$ de ellas. Un ciclo tiene ocho aristas y consume 16 incidencias distintas. El número de ciclos por unidad de $M$ es al menos
$$
 \frac{\log(\beta/(2/3))-1/7+\eta-o(1)}{16}
 \ge\frac{s_0-1/7+5\eta/8-o(1)}{16}>0.0024665.
$$
En efecto $\delta<1/28$, por lo que $-\log(1-5\delta/4)<3\delta/2$, y $(s_0-1/7)/16>0.00246652587$. La uniformidad aquí es para $\eta$ fijo.

Por tanto, si en todos los cubos diádicos suficientemente grandes y para **toda** elección de clases en $(M^{2/3},M^{4/5}]$ hubiera a lo sumo $0.0024665 M$ ciclos de ocho primos en cualquier familia disjunta en incidencias, se excluiría el fallo de la séptima parte y se aplicaría la cota $0.35999$ de §1. Bastaría también excluir las familias de (4) con todas sus restricciones para cada $\eta>0$ fijo en su dominio. Ninguna de estas exclusiones está demostrada.

Cada salto se da en un solo bloque, incluidos los dos cierres, y por tanto $0<|h|\le\lceil M^\gamma\rceil-1<M^\gamma$. Al comparar un camino fijo con cada otro, una coordenada interior exclusiva con coeficiente no nulo prueba independencia de las $t-1$ relaciones en variables formales por primo dentro del grupo. La disjunción global en incidencias corresponde al emparejamiento elegido de caminos. Las $\binom t2$ parejas disponibles antes de emparejar no se pueden cobrar todas como ciclos disjuntos.

**Observación de alcance de esta revisión.** También se puede fijar $\delta=\frac{1}{4\,000\,000}$ y suponer solo $|U|\le(1/7+o(1))M$. En efecto $s_0-1/7-3/(8\,000\,000)>16\cdot0.0024665$. Las cuentas anteriores con este $\delta$ siguen dando la misma cuota numérica y $t=\lfloor M^{1/(32\,000\,000)}\rfloor$. Esta variante separa la dependencia de la longitud del grupo respecto del margen. No implica una exclusión de los ciclos ni cambia la cota del #688.

## 3. La otra franja y los pasos alternos

Ahora $a=0.583$, $b=0.590$, $s=\log(590/583)$ y se supone $|U|=o(M)$ para **esta** franja. Aquí $t=\lfloor M^{0.010}\rfloor$ y cada $1\le d_q\le t$ es entero. Si $f(0.583)=0$, una sucesión de mínimos de la franja completa, restringida a esta banda, sí da la hipótesis. El fallo de la séptima parte en la franja de los cubos no la proporciona.

### 3.1. De la unión pequeña a las ternas

El borrado usado de [B-330 §2.1](../../packets/vecinos_fijos/informe.md) se comprueba directamente. Tómese $T\to\infty$ entero con $\rho=(T+1)|U|/M\to0$. Se elimina una fila si la fracción de sus sitios de grado actual $\le T$ supera $\sqrt\rho$. Cada sitio solo puede justificar $T$ eliminaciones porque su grado decrece en cada una. Así se pierden a lo sumo $T|U|/\sqrt\rho\le\sqrt\rho M$ incidencias.

Después de podar, se sortean independientemente los lados de las etiquetas y se empareja en cada sitio uniformemente entre los dos lados hasta saturar el menor. Para una fila $q$ y un sitio de grado $m$, la probabilidad de quedar suelta, incluso dado su propio lado, es $\mathbb E|\sum_{j=1}^m\sigma_j|/m\le m^{-1/2}$ para signos independientes simétricos. Se usa la simetría por permutación y por inversión de todos los signos. Condicionado el lado de $q$, las demás etiquetas de sus sitios son conjuntos disjuntos por la unicidad de la intersección. Esto da independencia de los fallos en esa fila, usando sorteos independientes por sitio. Si $L_q=|X_q|$, el momento exponencial a parámetro uno de los fallos de grado alto se acota por $\exp((e-1)L_q/\sqrt T)$. Al superar $(2/\sqrt T+M^{-0.1})L_q$ la probabilidad es a lo sumo $\exp(-M^{-0.1}L_q)$ pues $e<3$. Se puede sumar sobre todas las filas ya que $L_q\ge M^{0.41}-1$. Se obtiene una partición fija $P,Q$ con una fracción suelta $o(1)$ uniforme por fila.

Cada lado tiene $(s/2+o(1))M$ incidencias al contar las emparejadas y reponer las sueltas. En $q\in Q$ se agrupan pares consecutivos por resto del índice módulo $d_q$. Cada comienzo deja a lo sumo $2d_q$ sitios fuera por fila y cada incidencia suelta rompe a lo sumo un par. Quedan $(1/2-o(1))L_q$ ternas en cada centro, dirigidas según el incremento $d_q q$. Cada una usa cuatro incidencias, dos del centro y dos de sus compañeros en $P$. Una misma etiqueta de $P$ no puede reaparecer en dos sitios de $X_q$. Esto prueba la disjunción de las parejas de recuperación por centro y el recuento $(s/4+o(1))M$ de (5). Los lados y los emparejamientos de sitios sirven antes de elegir los $d_q$.

### 3.2. Reconstrucción de (6) y (7)

Se divide en ventanas de $\lceil M^{0.910}\rceil$ enteros y en bloques de $\lceil M^{0.320}\rceil$ índices de las filas de $P$ en cada ventana. En el cruce de cada borde se pierden a lo sumo $d_q$ ternas por centro, en total $O(M^{0.090+0.590+0.010})$. En una ventana hay $V=O(M^{0.590})$ bloques, y $O(M^{0.007})$ por fila porque $0.910-a-0.320=0.007$.

En el multigrafo no orientado de bloques una arista representa una terna con sus dos posiciones y su sentido originales. En un bloque cada sitio y cada centro están a lo sumo una vez. Si la multiplicidad entre dos bloques es $\ge t+2$, se pueden tomar $t$ aristas con todos sus sitios distintos al excluir las que toquen el posible encuentro de las filas extremas, a lo sumo dos. Esta extracción repetida deja multiplicidad $\le t+1$. Se retiran luego tantos grupos admisibles de $t$ caminos de dos aristas como se pueda.

Para un bloque medio $v$, sea $m_{vp}$ el número de aristas restantes desde él hacia la etiqueta $p$, sumando sus bloques. Vale $m_{vp}\ll M^{0.007}(t+1)\ll M^{0.017}$. Si quedan $e'$ aristas y $V>0$, el número de caminos de dos aristas sin orientar con etiquetas extremas distintas es exactamente
$$
 \frac12\sum_v\left(\deg(v)^2-\sum_p m_{vp}^2\right)
 \ge 2(e')^2/V-O(e'M^{0.017}).
$$
Esto incluye los caminos todavía defectuosos.

Fijo los bloques extremos y oriento de $p$ a $r$. En el orden $p,u,s',v,r$ de (7) no se repiten primos por la partición, la distinción de extremos y la unicidad de un centro en el bloque medio. Los sitios consecutivos son distintos por la terna o por disjunción de incidencias en $s'$. Si $x_1=x_3$, $u$ y $s'$ tendrían dos cruces. Si $x_2=x_4$, los tendrían $v$ y $s'$. Si $x_1=x_4$, el cruce único de $p,r$ determina la primera arista y quedan a lo sumo $t+1$ continuaciones. Esta colisión sí es posible.

Entre los caminos válidos con esos extremos, una familia maximal compatible tiene menos de $t$ elementos. Respecto a cada camino de la familia, las prohibiciones se acotan así.

| Coincidencia | Número de caminos que puede excluir |
|---|---|
| Etiqueta media | $O(M^{0.007}(t+1)^2)$ por los bloques de esa etiqueta y las dos multiplicidades. |
| Centro | $O(t+1)$ por unicidad en cada extremo y multiplicidad al continuar. |
| Sitio | $O((1+tM^{b-a})(t+1))$. Si el sitio está en la otra punta de la terna, el extremo está a distancia $\le tM^b$ en una progresión de paso $>M^a$. Cada posibilidad fija la arista. Se cuenta desde ambos extremos. |

El peor exponente por miembro es $0.027$, luego por pareja extrema hay $O(M^{0.037})$ caminos incluyendo los defectuosos. Al comparar con la cota inferior,
$$
 e'\ll V M^{0.017}+V^{3/2}M^{0.0185}\ll M^{0.9035}.
$$
En total se pierden $O(M^{0.9935})$ ternas más las de borde. Si $V=0$ no hay aristas. La prueba es uniforme para listas disjuntas de (5) aunque se comience con menos ternas.

En un grupo de aristas paralelas dos caminos forman un ciclo de cuatro primos. En uno de caminos dobles forman un ciclo de ocho. Los cierres y los demás pasos en $P$ quedan en un bloque, de coeficiente no nulo y módulo $<M^{0.320}$. En $Q$ los coeficientes son $\pm d_q$. Perder un camino si $t$ es impar cuesta en total $O(M/t)=o(M)$. Una selección usa así $(s-o(1))M$ incidencias. Cada salto prescrito retenido en una fila del lado de los centros tenía $t-1$ alternativas de cierre **en su grupo original**. Los dos comienzos de cada progresión de índices cubren todos sus pares consecutivos, y cambiar los lados permite usar cada fila como centro. Cada una de las cuatro selecciones es disjunta por incidencias. Entre distintas selecciones hay reutilización y los $o(M)$ pares ausentes se estiman globalmente.

### 3.3. Comprobaciones que distinguen las hipótesis

En $M=65536$ tomé las etiquetas $(643,647,653,659,661)$ y sitios $(1295,1942,636,1295)$. Los pasos interiores son $647,-2\cdot653,659$. Las ocho incidencias son distintas y los pares de los centros empiezan en índices pares. Los cuatro emparejamientos admiten una clase por primo. Por tanto $x_1=x_4$ no se debe eliminar por mera disjunción.

En $M=262144$ tomé extremos $p=1447$, $r=1451$ con orígenes $1,3$, una ventana de 85285 y bloques de 55. En cada fila de la tabla se parte de $x$ y se suman los primos interiores de izquierda a derecha.

| $x$ | Primos interiores |
|---:|---|
| 1 | 1453 |
| 10130 | 1481 |
| 13024 | 1489 |
| 56434 | 1459, 1499, 1553 |
| 68010 | 1471, 1549, 1523 |
| 39070 | 1483, 1487, 1493 |

Las seis trayectorias usan 14 etiquetas en la franja y 18 sitios distintos. Las nueve ternas son de primer comienzo. Las tres primeras trayectorias dan tres ciclos de cuatro y las tres últimas dan tres de ocho, siempre con las mismas clases. Mezclando tipos aparecen también nueve de seis. Es esencial agrupar por longitud para la elección de §4.3. Estos ejemplos prueban propiedades locales. En estos tamaños $\lfloor M^{0.010}\rfloor=1$, así que no prueban una cuota asintótica de grupos.

## 4. Qué determina una lista

### 4.1. Traslaciones y extremos

Si se conocen los primos y las diferencias interiores con signo de cada camino, su suma $D_i$ da el último sitio $x_i+D_i$ desde el primero $x_i$. El desplazamiento $z_i=x_i-x_0$ debe satisfacer $z_i\equiv0\pmod p$ y $z_i\equiv D_0-D_i\pmod r$. En $|z_i|<M$ hay a lo sumo una solución porque $pr>2M$ eventualmente. Esto recupera las posiciones relativas de (8), incluidos los cierres. Para dos grupos y posiciones internas $w_{A,q},w_{B,q}$ medidas desde sus orígenes, igualdad de clases equivale a
$$
 x_{0,B}-x_{0,A}\equiv w_{A,q}-w_{B,q}\pmod q.
$$
Con dos etiquetas compartidas $q,q'$ el producto supera $4M$ eventualmente y determina una única diferencia posible. Todavía se requiere una elección común de traslaciones en sus intervalos, todas las congruencias y la disjunción de los índices exigidos. Con esa elección y la coherencia interna, las clases usadas quedan fijadas. Las etiquetas libres pueden completarse arbitrariamente para realizar las incidencias indicadas.

En el ejemplo de autor con $M=32^3$, los residuos de partida de los extremos son $(1,1)$ y $(1,201)$. Las traslaciones de los grupos tienen intervalos $[-3093,22437]$ y $[-8248,17072]$. Enumeré todas las 25531 y 25321 parejas de residuos alcanzables respectivamente. La intersección es vacía. La diferencia debe ser múltiplo de $1031$ y congruente con $-200$ módulo $1033$, esto es $103100\bmod(1031\cdot1033)$. Ningún representante entra en $[-30685,20165]$.

**Precisión para reutilizar (9).** Realizar las incidencias y preservar una partición prefijada son verificaciones distintas. En la tabla de §3.3 se pueden trasladar todos los sitios en $8p=11576$, conservando las diferencias, las clases trasladadas y la disjunción. Siguen en la primera ventana. Sin embargo, los índices iniciales de $p$ del segundo grupo eran $39,47,27$ y pasan a $47,55,35$, en dos bloques. El sitio 1 de 1453 pasa del índice 0 al 7. Para asegurar también los bloques o los comienzos dados hay que comprobarlos en las clases finales. La extracción de B-340 parte de los sitios verdaderos y evita este problema.

### 4.2. Ternas dirigidas y cierre

Para (5) se conocen las etiquetas ordenadas $(p,q,r)$ y el salto $d_q q$. El dato de $c_p,c_r$ fija $x$ en $[1,M-d_q q]$ por las congruencias $c_p\bmod p$ y $c_r-d_q q\bmod r$. Con $c_p,c_q$ se fija el cruce inicial y con $c_q,c_r$ el final. En los tres casos el producto de los módulos supera $M$, por lo que queda una única posibilidad en una realización válida. Una lista arbitraria puede ser incompatible y hay que rechazarla en tal caso.

Probé la pérdida de dirección con $M=8192$, $p=197$, $q=193$, $r=199$, $c_p=170$, $c_r=164$, $d_q=1$. En el sentido $p\to r$ se da el par $(170,363)$ con $c_q=170$. En el sentido $r\to p$ se da $(1159,1352)$ con $c_q=1$. Ambos comienzan en índice par de $q$, respectivamente 0 y 6. El control adverso suprime el sentido y exige indebidamente unicidad.

Para (10), cierro el conjunto conocido por todas las reglas de dos entradas. El grafo de las incógnitas conecta dos si la tercera ya es conocida. Al ampliar la información una componente antigua se recupera entera o queda dentro de una nueva, pues conocer el valor de un vértice propaga el de toda la componente. Con $n'$ etiquetas y $k$ parejas disjuntas por etiqueta, si hay $m>4n'/k$ componentes, al menos $m/2$ tienen tamaño $\le k/2$. En un representante de cada una, a lo sumo $k/2$ parejas pueden tocar su propia componente. En cada pareja exterior las dos entradas son desconocidas. Si una fuese conocida, la otra pertenecería a la componente o ya se habría recuperado el representante.

Una semilla uniforme sobre las $n'$ etiquetas toca alguna pareja exterior del representante con probabilidad al menos $k/n'$. En ese caso la componente se recupera o se fusiona con otra. Una fusión de $j\ge2$ elimina $j-1\ge j/2$ componentes. Por tanto hay una semilla que reduce $m$ en al menos $mk/(4n')$. Solo se necesita la lista de reglas para escogerla. Tras $O((n'/k)\log(2n'))$ semillas bastan a lo sumo $4n'/k$ más. Reteniendo las ternas de ambas orientaciones **antes** del recorte de caminos hay $k=\lfloor M^{0.41}/3\rfloor$ por centro y $n'\ll M^{0.590}/\log M$. Se recuperan con $O(M^{0.180})$ clases las supervivientes, de masa recíproca $s-o(1)$ por (1). El coste de especificar la lista sigue fuera de esta cota.

**Prueba de la disjunción.** Si se quita la disjunción en (10), tómense $j$ parejas de hermanos y $j$ anclas. Las reglas son las ternas formadas por una pareja y un ancla cualquiera, con suma de los tres bits nula módulo dos. Cada etiqueta tiene $j$ reglas. Cada pareja de hermanos necesita una semilla propia, pues se pueden invertir sus dos bits conservando las demás etiquetas. Una semilla en cada pareja todavía deja libre el bit común de las anclas. Una más basta. Así se necesitan $j+1$ para $n'=3j$, lo que impide una cota $O(\log(2n'))$ en esa lectura. Las parejas de B-340 sí tienen la disjunción requerida.

## 5. Contraste aleatorio y punto aritmético abierto

### 5.1. Separación de las cuotas

En la subfranja del cubo con extremo $4/5$, toda lista disjunta de ciclos usa a lo sumo $\sum_x 2\lfloor D(x)/2\rfloor$ incidencias. Para clases uniformes independientes, la paridad en un sitio tiene esperanza $\mathbb E(-1)^{D(x)}=\prod_q(1-2/q)=e^{-2s_0}+o(1)$. Así la cuenta media por sitio es $s_0-11/72+o(1)<0.02955+o(1)$. Cambiar una clase cuesta $O(M/q)$ en la cuenta y por diferencias de esperanzas condicionales ortogonales la varianza es $O(M^2\sum_{q>M^{2/3}}q^{-2})=O(M^{4/3})$. Con probabilidad tendente a uno se queda por debajo de $16\cdot0.0024665 M$ incluso antes de la restricción a $\beta$. Esto no acota el máximo sobre todas las clases.

En la banda de §3, con clases uniformes y lados equiprobables, todo independiente, fijo la clase y el lado de un centro $q$ y pongo $L=|X_q|$. Cada visitante potencial $p\ne q$ ve $L$ residuos distintos de $X_q$ módulo $p$, tiene probabilidad $L/p$ de visitarla y, condicionada la visita, sitio uniforme. El número de visitantes $H$ tiene media $(s+o(1))L$. Su momento exponencial a parámetro $\lambda$ se acota por $\exp((e^\lambda-1)\mathbb E H)$ para ambos signos, de donde cada desviación fija de $H/L$ respecto de $s$ tiene probabilidad $O(e^{-cL})$ para algún $c>0$.

Dados los visitantes, un par de sitios de la primera partición tiene exactamente un visitante del lado contrario y ningún otro en cada sitio con probabilidad
$$
 \frac{H(H-1)}{4L^2}(1-2/L)^{H-2}
$$
si $H\ge2$, y cero en otro caso. Hay $\lfloor L/2\rfloor$ pares. Cambiar una visita altera a lo sumo dos pares. Las diferencias de la martingala de revelación están en $[-2,2]$ y son condicionalmente centradas, por lo que cada momento condicional se acota por $\cosh(2\lambda)\le e^{2\lambda^2}$. Se obtiene $2\exp(-z^2/(8H))$ para la desviación $z$ con $H>0$. Como $L\ge M^{0.41}-1$, se puede exigir simultáneamente en todas las filas el error de (11) para cada tolerancia fija. Se recupera el factor $s^2 e^{-2s}/8$ por fila.

En el lado elegido, la masa de incidencias se concentra en $(s/2+o(1))M$ por la misma cota de varianza con exponente $a$. La constante por $M$ de las ternas en ese lado es $s^3(583/590)^2/16>10^{-7}$. Aplicar la extracción uniforme y usar ambos sentidos para la recuperación da ciclos en cantidad lineal y el exponente $0.18$ en (10), ahora con una constante de $k/M^{0.41}$ mucho menor. La unión en cambio tiene densidad $1-e^{-s}+o(1)$ en probabilidad por el producto de complementos y la varianza. En sitios múltiples hay a lo sumo $2(E-|U|)$ incidencias, por lo que los ciclos disjuntos solo pueden usar $(2(s-1+e^{-s})+o(1))M\le(s^2+o(1))M$. Falta la cuota de casi toda la masa. No se pueden sumar incidencias de familias que se solapan para compensarla.

### 5.2. Criterio suficiente de §6.3

Bastaría que existiera un $0<\xi<s/4$ fijo tal que para todo $M$ grande, toda subfamilia admisible, todas las clases, listas y semillas válidas en los dos sentidos, al menos uno de ellos tenga a lo sumo $(s/4-\xi)M$ **ternas agrupadas**. Aquí $d_q=1$ y se exige disjunción por sentido, los dos sentidos sobre las mismas clases y $\lfloor M^{0.41}/3\rfloor$ pares por centro en la lista completa de su sentido. La hipótesis de tal máximo permanece abierta.

Rehice la deducción por contradicción bajo ese supuesto. Con $T=\lceil16/\xi^2\rceil$, una unión de tamaño $\le(\xi^2/T)M$ permite podar a coste $\le T|U|/\xi\le\xi M$. Queda masa $E'\ge(s-\xi-o(1))M$. El emparejamiento deja a lo sumo $\xi+2/\sqrt T+M^{-0.1}\le2\xi$ de fracción suelta en cada fila. Por $(1/2-2\xi)>1/3$ subsiste el mínimo por centro. Si $A_P,A_Q$ cuentan incidencias sueltas, el lado $Q$ tiene $(E'-A_P+A_Q)/2$ incidencias. Dividir por dos y descontar restos y $A_Q$ da al menos
$$
 E'/4-A_P/4-A_Q-o(M)\ge (s/4-\xi/4-2\xi s-o(1))M
$$
ternas. El mismo cálculo vale para $P$, y el recorte cuesta $o(M)$ uniformemente. Como $1/4+2s<1$, ambos sentidos superan el tope. Bajo la hipótesis se tendría por ello $f(0.583)\ge\xi^2/T$ y la mejora estricta de §1.

**Siguiente ensayo.** En el máximo de §6.3, fijar los dos bloques de una pareja de extremos de (7) y contar las elecciones compatibles con los mismos residuos de esos dos extremos, los comienzos y el mismo emparejamiento en los sitios de ambas listas. El primer control debe distinguir las seis trayectorias realizables de §3.3 y su traslación de §4.1. Haría falta un déficit fijo al sumar las cuotas, uniforme en la elección de las listas. El mero coste en semillas para una lista dada no proporciona esa desigualdad.

## 6. Fuentes y reproducción

La base de reserva es `268a1573338e292fb77de18b86e472a79a82e7fe`. La copia en `r20/lectura_ciclos340` es `53aec9c1b36b4d59e8e65d8d00c462387b25b02f`. Entre ambas solo cambia la reserva en el catálogo, con versiones de estado, prioridad y catálogo 138/15/294. En la producción eran 138/15/289. La referencia local `main` coincidía inicialmente con la copia, sin remoto configurado. En el cotejo con `eef13a270c75eb5921e1555cdbc53f9336654cd4` (141/15/296), permanecían idénticos la ficha, el relevo de autor, la reserva de lectura y todos los ficheros examinados de la ficha. Las nuevas decisiones de B-337 a B-339 no intervienen en esta prueba.

Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo, la ficha y su relevo. Contrasté el diario y los intentos previos en los temas pertinentes. Leí íntegros el informe y el programa de B-340, el informe de B-336 y el dictamen de `lectura_septima`. Reconstruí las premisas usadas en §§1 y 2, incluido el apéndice B del dictamen. No emito dictamen sobre su apéndice A. La lectura de B-330 fue parcial, con prueba completa del borrado de §2.1, y en B-333 usé solo la nota de alcance como contexto.

Comparé con SHA-256 los bytes de la copia y los obtenidos con `git show REV:RUTA` en la producción, la reserva, la copia y la referencia posterior. Las huellas de autor coinciden con el relevo y las seis siguientes con la ficha.

| Fuente | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/reviews/lectura_septima/informe.md` | `3f6a753e355caf52d77edd5fd763ef8a8e8b134e045fb27b66b0f7219fc98314` |
| `research/packets/umbral_filas/alcance.md` | `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |
| `research/packets/umbral_filas/informe.md` | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |

### 6.1. Alcance de los cálculos

El programa de autor encierra los logaritmos por la serie alternada y compara techos por potencias enteras. La transición por grado es semejante a $P$ y pesa igual en recorridos cerrados. Su grafo de diez vértices permite observar etiquetas repetidas en distintos bloques. Revisé también el ejemplo de 11003, las clases de las dos plantillas, los representantes de las traslaciones, las tres parejas de cada terna, el ensayo de propagación binario y las probabilidades en dos sitios.

El [control independiente](control.py) usa solo la biblioteca estándar y condiciones explícitas también en modo optimizado.

* Para $r=(x-1)/(x+1)$, $x\ge1$, toma $2\sum_{j=1,3,\ldots,63}r^j/j$ con cola a lo sumo $2r^{65}/(65(1-r^2))$. En la salida figuran las partes enteras de $10^{12}(s_0-1/7)/16$, $10^{14}s^3 e^{-2s}/16$ y $10^{12}(B+1+\log(0.35999))$.
* En un grafo irregular de 17 vértices enumera pares de mitades con pesos enteros tras multiplicar por la octava potencia del mínimo común múltiplo de los grados. Coteja la traza por propagación. Hay 16 recorridos con ocho vértices distintos y defecto solo de etiqueta, otros 16 con defecto solo de marca y fracción de peso limpia $16038000/601118201$. El ensayo no presupone (2) en ese grafo. En un cuadrado, alternar dos etiquetas o dar a todas las aristas una sola marca viola respectivamente las dos cotas $W_6/d$. Para (2) usa además $K_{425,425}$ sin la diagonal, con etiqueta del índice en ambos lados y marca $i+j\bmod425$. Comprueba la desigualdad estricta para $t=3$, su fallo en 424 y un grupo explícito en 425.
* Verifica las trayectorias y los casos de frontera de §§3.3 y 4.1 por aritmética entera. Enumera las soluciones locales desde las tres elecciones de pareja de cada terna de la tabla. Para el emparejamiento compara la ley condicionada y la incondicional hasta grado 44. Para los dos comienzos de fila prueba 2200 parejas de longitud y paso.
* Para (10) usa las rectas de $\mathbb F_3^3$ salvo una, con 12 o 13 reglas disjuntas por etiqueta. Recorre los 188 conjuntos cerrados añadiendo una semilla y cerrando, comprueba la conservación o recuperación de componentes y el descenso medio, con 28 estados sobre el umbral. En el ejemplo de los hermanos con $j=4$ comprueba el mínimo de cinco semillas. Son pruebas combinatorias, sin modelo aritmético de las filas.
* Para (11) fija la clase 1 de 5 en $[1,22]$ y cuenta las 272272 elecciones de clases y lados de $7,11,13,17$, agrupando ausencias. Verifica la paridad con un centro fijo y la fórmula de dos visitas para cada $H=0,\ldots,4$. Resultan 9184 pares retenidos sumando las elecciones.

### 6.2. Ejecución

En Linux x86_64, Python 3.12.14 y Git 2.56.1 ejecuté desde la raíz, para cada programa `p` de la tabla, las cuatro llamadas siguientes.

~~~sh
python3 -B "$p"
python3 -B -O "$p"
python3 -B "$p" --self-test
python3 -B -O "$p" --self-test
~~~

Con límites por llamada de 7 segundos de espera, 7 de CPU y 2 000 000 000 bytes de espacio de direcciones, las veinte ejecuciones dieron `CONTROL_OK` y código 0 en modo ordinario, o `VIOLATION:` y código 10 en modo adverso, siempre en salida estándar y sin salida de error. Con y sin optimización hubo igualdad de bytes en cada pareja. El mayor tiempo medido en la repetición final fue 2.455 s y el del control independiente fue 0.299 s. El máximo de memoria residente de los hijos fue 52 784 KiB. Las dos últimas columnas son prefijos SHA-256 de las salidas. Las cuatro primeras filas coinciden con el §7 de autor, y la huella completa de la salida ordinaria de B-340 coincide con su recibo.

| Programa | SHA-256 del programa | Ordinaria | Adversa |
|---|---|---|---|
| `research/reviews/lectura_septima/control.py` | `69f7bf08aa6ada8b833090eb0f47c9dbb92303b1abcc6ec6daf03de175bd4f86` | `53158865d07588b3` | `7f4d12f62f7dde80` |
| `research/packets/umbral_filas/verificar.py` | `9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692` | `5e9399b39b74ef81` | `179a8d123499e3ee` |
| `research/packets/vecinos_fijos/verificar.py` | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` | `3441b72c94807a1e` | `1ab22e14e88b034a` |
| `research/packets/ciclos_cubos/verificar.py` | `d8d0bf170906191395a8f275c1b39ebd8f5f11ce09a9b4f2cc6fce9a9e7b8970` | `6c8958432698508f` | `a5d6f2db3dd596c0` |
| `research/reviews/lectura_ciclos340/control.py` | `04af8ef907dc7f5c552800eba6dbe229176a0a5520333a9c22f65d554951c80e` | `9464f5a9a1b8f863` | `ff6e1dbc89bf25e5` |

El primer par de salidas corresponde a B-340 y el segundo al control independiente.

~~~text
CONTROL_OK (39464413, 11935350, 1807) (80, 6, 5) ('31919809/13436928', '29033/26244', '29033/26244', '25/2592', '1/108') (6, 1, 103100) ('41/4862', '1492/17017') [63, 31, 15, 7, 3, 1]
VIOLATION: orígenes incompatibles 103100 -30685 20165
CONTROL_OK (2466525871, 10375729, 6536625) (16, 16, '16038000/601118201') 170 (9, (3, 9, 3)) (25531, 25321) 2200 (188, 28, 5) (272272, 9184)
VIOLATION: sin dirección, clases posibles de 193 [1, 170]
~~~

También ejecuté estos controles de la copia de revisión.

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_ciclos340/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_ciclos340/control.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Sin diagnósticos de espacios en los tres cotejos. El primero devolvió 0 y los dos cotejos contra el fichero vacío devolvieron 1 por la diferencia de contenido. El control local dio `3008 archivos, 515 módulos, 310 lemas y objetivos, 199 investigaciones y 5 reservas. Control local OK.` con código 0. Solo se añadieron los dos ficheros de esta revisión en el directorio de trabajo. No ejecuté Lean ni modifiqué el estado. Los controles finitos ilustran las distinciones indicadas y la justificación asintótica es la prueba escrita.
