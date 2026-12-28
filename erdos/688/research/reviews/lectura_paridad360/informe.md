# B-360 · Dictamen sobre la interpolación simultánea de la paridad

**Dictamen favorable como prueba escrita a los §§1–9 y (1)–(51) del [informe de B-360](../../packets/paridad_simultanea/informe.md) en sus dominios.** Las reducciones a una diferencia dividida, al máximo común divisor y a conjuntos con diferencias sucesivas impares conservan la cuestión de primer orden. En (41) se permite variar la modificación con el primo, una vez fijados el conjunto de desplazamientos y su traslación. En (50) hay que conservar la hipótesis de separación para afirmar los exponentes individuales del prefijo. Encontré un empate con cancelación en el primer momento.

**Alcance para Erdős 688.** La cota general sigue siendo $\limsup\varepsilon_n\le 1/e$. Falta ahorrar una cantidad proporcional a $M\log M$ para todos los conjuntos pequeños de una franja admisible. El [anexo A](#anexo-a-una-segunda-prueba-de-la-cota-agregada) da una segunda prueba de (51) que alcanza también los empates para el coste agregado. La ampliación es del lector y queda pendiente de revisión independiente. Tampoco establece el ahorro.

## 1. Objeto y procedencia

Codex, revisión independiente `lectura_paridad360`, lote 271 del 28 de diciembre de 2026 UTC. Base de reserva `5fe054b9d90fb0d49d70aa100112a09bf21474f1`, copia `b193e9e3a2ca3c2d6a0b228ae7b1e67cb60b966e` en `r20/lectura_paridad360`, versiones **160/15/333** de estado, prioridad y catálogo. El cambio entre ambas referencias afecta solo a la reserva. Sin remoto. La producción de Codex `paridad_simultanea`, lote 266, tuvo base `e15991ce0cd5660c3496a5cf4bd4d34c1e326e7f`, copia `7cda516692b8557231b4db38d80004b8e47dd8bc` y versiones 158/15/328. Ambos ficheros matemáticos coinciden con la integración `83b37e526525af6e46f054365976529046c89e6f`.

| Fuente cotejada | SHA-256 |
|---|---|
| [B-360, informe](../../packets/paridad_simultanea/informe.md) | `06af799b0aabce68fc5f9f3e9f3fae0247fc5162441263e4bd74b07f3aeafa77` |
| [B-360, verificador](../../packets/paridad_simultanea/verificar.py) | `ba75ed30de1aab4527c79deb56d063bcc6a12ba1b5fee267fdd89569e29b4cc7` |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-357, alcance](../../packets/denominadores_intervalos/alcance.md) | `e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d` |
| [B-357, informe](../../packets/denominadores_intervalos/informe.md) | `c83717b55378949d32e950fcdc3dd10bb53f79add72902515574e20a52208d3c` |
| [Dictamen de B-357](../lectura_divisor357/informe.md) | `dc7763317ac2315d9b2dc0229a5017baf77cca747afdedff7439783e5f1924d4` |
| [B-339, alcance](../../packets/union_escalas/alcance.md) | `e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5` |
| [B-336, alcance](../../packets/umbral_filas/alcance.md) | `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |
| [B-339, informe](../../packets/union_escalas/informe.md) | `6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7` |
| [B-336, informe](../../packets/umbral_filas/informe.md) | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |

Leí la entrada de agentes, el procedimiento, el [estado](../../../docs/STATE.md), la [ficha y los relevos](../../../docs/research/priority-state.json), las entradas pertinentes del [diario](../../journal.md) y los antecedentes en la tabla de intentos. Leí íntegros la producción y el programa de B-360, las seis fuentes de su ficha, el §1 de B-336 y los §§1–6 de B-339. En estos dos últimos informes la lectura del resto fue selectiva. Los informes de B-336, B-339 y B-357 corresponden al orquestador de Codex, lotes 227, 230 y 260. Los menores y el anexo de truncación de B-357 proceden de su lector de Codex, lote 264. He vuelto a comprobar los pasos utilizados, incluido (R1), que quedó fuera del alcance aceptado en B-357. La normalización de la criba y la identidad de Krawtchouk se pueden verificar directamente. No se precisa un resultado externo sobre primos en progresiones o intervalos cortos.

**Ensayo y criterio de cierre.** Intenté falsar primero la igualdad entre índices y costes con columnas enteras y la persistencia del polo al introducir a la vez varios nodos y suprimir otros. Busqué después una cancelación en un máximo empatado. La revisión exige reconstruir cada implicación, delimitar las excepciones con sus cuantificadores y trasladar cualquier margen al problema original. Una extensión que fallase se debía separar de la parte válida con un caso discriminante.

## 2. Del índice a un margen en el problema original

### 2.1. Dominio y precio de cada dato, §1 y (1)–(5)

Uso $I=\{1,\ldots,M\}$, $S\subseteq I$, $d=|S|\le m+1$, $0\le m<M$ enteros, $f:S\to\mathbb Z$ y $h(x)=(-1)^x$. En el coste ordinario $D$ los coeficientes del polinomio son enteros. En $D_m$ el grado es a lo sumo $m$ y se exigen valores enteros en **todo** $\mathbb Z$. En ambos se minimiza el entero positivo por el que se multiplica el dato. Los multiplicadores comunes $B,B_m$ son los mínimos comunes múltiplos sobre los indicadores de un nodo, por linealidad. En el conjunto vacío todos valen uno. Trabajo en $R=\mathbb Z_{(p)}$. Las diferencias en cero identifican el segundo espacio con los coeficientes en $R$ de la base binomial. Despejar denominadores coprimos con $p$ prueba que el mínimo local da la valuación global en cada modalidad.

Sea $E$ la tabla de los binomiales de órdenes $0,\ldots,m$ y $J$ el índice de su imagen en $\mathbb Z^S$. El rango es $d$ por interpolación racional. Al adjuntar $f$ se obtiene un índice $J_f$. El orden de la clase de $f$ es a la vez $D_m$ y $J/J_f$. Para los indicadores el índice ampliado es el de la matriz sin la fila correspondiente, por proyección. Euclides por columnas preserva la imagen y el ideal de menores máximos. La forma triangular muestra que el generador positivo de ese ideal es el índice.

El determinante de los binomiales en $m+1$ nodos ordenados es el de Vandermonde dividido por $\prod_{j=0}^m j!$ y vale uno en un tramo consecutivo. Por multilinealidad, completar $E$ con esas filas en lugar de vectores coordenados genera el mismo ideal. Al adjuntar $f$ se conserva la primera lista y se añaden las ampliaciones con valor cero en las nuevas filas. La expansión por $f$ da (1) salvo signo común. Al repetir un nodo de $S$, la diferencia de filas solo tiene componente en la columna final y se recupera un múltiplo del índice inicial. Otras repeticiones dan cero. Por eso se admiten nodos auxiliares en todo $\mathbb Z$ y basta $I$. Si falta espacio para la segunda lista en $I$, la primera basta.

Supongo ahora $p^2>M$. Escribo $k_r,L_r$ para los tamaños por resto de $S,I$, $K_p=\lfloor M/p\rfloor$, $g_p=\min_r(L_r-k_r)$, $q_p=\lfloor m/p\rfloor$ y $h_p$ para la altura entera máxima con $\sum_r\max(k_r,h_p)\le m+1$. En particular
$$
 \lfloor(m+1-d)/p\rfloor\le h_p\le\lfloor(m+1)/p\rfloor<p .
$$
Con ocupaciones finales $n_r$ el numerador de Vandermonde paga al menos $\sum_r\binom{n_r}2$. Restar $h_p\sum n_r$ no cambia el mínimo. Los mínimos de cada sumando ajustado se alcanzan en $h_p,h_p+1$, o en $k_r$ si se exige un valor mayor. La maximalidad de la altura deja suficientes clases para repartir el sobrante sin pasar de $h_p+1$ en las que se elevan. Se realiza el perfil con levantamientos distintos módulo $p^2$, pues $k_r\le p$ y los sitios de $S$ ya cumplen esa distinción. Esto da (2), incluso al evaluar el exceso para una tabla con una fila obligatoria ausente. Entonces un sumando puede ser negativo.

Al suprimir $x$ como obligación, si $k_{x\bmod p}\le h_p$ se conserva el mínimo. En caso contrario se libera una unidad de coste $k_{x\bmod p}-1$ y se recoloca en una clase de altura $h_p$ que aún admite subir. El coste del indicador es exactamente $(k_{x\bmod p}-1-h_p)_+$. Con coeficientes enteros se exige el producto de distancias a los demás nodos por división mónica, y Lagrange lo alcanza. Esto prueba (3). Si $h_p>q_p$, necesariamente $p h_p=m+1$ y todos los $k_r\le h_p$. El exponente común ya se anula.

Para (4) pongo $e=v_pD(S,f)$, $t=v_pD_m(S,f)$. Multiplicar una solución binomial por $p^{q_p}$ la hace ordinaria sobre $R$. Recíprocamente, al reducir una solución ordinaria para $p^ef$ por el producto de los factores de la clase $c_r+pY$, queda
$$
 P_r(X)=p^e H_r((X-c_r)/p),
$$
con $H_r$ el interpolante en sus $k_r$ índices, de grado $<k_r$ y coeficientes en $R$ por ser distintos módulo $p$. En la clase vacía se toma cero. Se puede imponer ese mismo resto tras añadir $(h_p-k_r)_+$ factores $X-c_r$ al módulo de la clase. Los productos de clases distintas son comáximos porque las diferencias de raíces son unidades. La división por el producto total da grado $\le m$. En cada entero de clase $r$ la solución difiere de $P_r$ en un múltiplo de $p^{h_p}$ y $P_r$ toma allí valores en $p^eR$. Dividir por $p^{\min(e,h_p)}$ prueba el extremo superior de (4).

Si $t=e>0$, existe una clase con $k_r\ge e+1$, así que la suma de (4) es a lo sumo $d-1$. Si $e=0$ se anula. Para $t<e$ escojo $A$ binomial local para $p^t f$ y $\alpha$ mínimo con $P=p^\alpha A\in R[X]$. Se tiene $0<e-t\le\alpha\le q_p<p$ y $\bar P\ne0$. Si $P(c+pY)$ se anula módulo $p^v$ en $v\le p$ índices distintos módulo $p$, sus términos desde grado $v$ ya son cero módulo $p^v$. Vandermonde obliga a que los anteriores sean divisibles por $p^v$ y, al quitar las potencias de $p$ del cambio de variable, se obtiene multiplicidad $\ge v$ en $c$ para $\bar P$. En cada resto se puede tomar $v=\alpha$ con índices cualesquiera y $v=\min(k_r,e)$ con los obligatorios. Se usa el mayor de ambos y se suman los grados de factores coprimos. Da la suma de (4).

En los signos y $p$ impar, si faltan $g$ sitios en una clase de largo $L$ quedan al menos $L-1-2g$ pares consecutivos. La reducción de $H_r$ tiene grado a lo sumo $e$ por la integridad de $P_r$. Si hay pares, la suma de esa reducción con su traslación por uno es no nula y del mismo grado, y se anula en los comienzos de los pares. Usando una clase de mínimo $g_p$ y $\max k_r\le K_p+1-g_p$ se sigue (5). En $M=8$, $S=\{1,3,4,6\}$, $m=p=3$, la valuación del coste común es uno y la de los signos es cero. Este ejemplo de B-357 reaparece en mi control.

### 2.2. Magnitud y cuantificadores, (6) y (7)

Sumar la cota del binomial central por intervalos diádicos da $\vartheta(X)=O(X)$ y $\pi(X)=O(X/\log X)$ al separar en $\sqrt X$. Al expandir $\log\lfloor X\rfloor!$, las potencias superiores cuestan $O(X)$ por la convergencia de $\sum_{j\ge2}\log j/(j(j-1))$ y los pisos del primer nivel cuestan $O(\vartheta(X))$. La comparación con la integral de $\log t$ y la suma parcial contra $1/\log t$ dan (6), incluidos los extremos reales estrictos por abajo. Para $\mathcal P=(M^a,M^b]\cap\mathbb P$, $1/2<a<b\le1$ fijos, el peso $\sum_{\mathcal P}(\log p)/p$ es $(b-a)\log M+O(1)$.

Fijo $0<\lambda<1$, $m=\lfloor\lambda M\rfloor$ y $\mu=1-\lambda$. Para los signos, (5) da
$$
 (\mu M/p-2g_p)_+-2\le t_p\le \mu(M/p-g_p)+d/p+1 .
$$
El extremo superior usa $g_p\le M/p$. Si $S$ contiene una clase completa por primo y $d=o(M)$, entonces $g_p=0$ y el error total ponderado es $O(M^b+d\log M)=o(M\log M)$. Se obtiene (7) para el dato y para el coste común. Si toda unión ocupa al menos $\delta M$ sitios eventualmente, para cada $S$ se tiene $\sum g_p\ge\delta M-d$ completando una clase minimizante por primo. El ahorro normalizado en la cota superior es al menos
$$
 \mu a\delta-(\mu a+b-a)d/M-O(1/\log M).
$$
Basta escoger $\epsilon<\lambda$ con $(\mu a+b-a)\epsilon<\mu a\delta/2$. En sentido inverso, si la densidad mínima tiene límite inferior cero hay una sucesión de uniones óptimas de tamaño $o(M)$, contradictoria con cualquier margen uniforme. Así se recupera B-357 (4D) con $\epsilon,\gamma>0$ fijos para todo $M$ grande y todo $S$ de tamaño $\le\epsilon M$.

En el #688, dados $n\ge2$ entero y $c>0$, se elige una clase por cada primo $n^c<p\le n$. El supremo de los cortes que permiten cubrir $[1,n]$ es $\varepsilon_n$, con valor cero si no hay ninguno. Si $D(x)$ es el número de aciertos en $x$, escribo $W=\sum_{x=1}^n(D(x)-1)_+$. Para $a>1/(e-1)$ tomo $1/e<u<v<a/(1+a)$. En un corte fijo $0<c\le1/e$, recorro los primos admitidos de mayor a menor. La fila $x_0+(i-1)p$, $n^u<p\le n^v$, tiene $M=n/p+O(1)$ índices. Uniformemente $M^a>p$ por $a(1-v)>v$ y $M^b\le n$. El resto ya elegido $a_q$ de cada primo auxiliar impone $i\equiv1+(a_q-x_0)p^{-1}\pmod q$. La hipótesis de densidad cobraría al menos $\delta M$ **índices distintos** ya alcanzados por fila. Sumando, $W/n\ge\delta\log(v/u)-o(1)$, pues cada acierto salvo el primero cuenta una vez. Los huecos divididos por $n$ valen $1+W/n+\log c+o(1)$ por la capacidad real, con $O(\pi(n))$ redondeos. Se excluye cada $c>\exp(-1-\delta\log(v/u))$ hasta $1/e$ para todo $n$ grande en función del corte. La monotonía y el límite superior dan B-357 (19) sin exigir que el supremo finito se alcance. En el borde $a=1/(e-1)$ ya no existe esa elección de $u,v$.

## 3. Qué se puede compartir entre primos, §§2–4

### 3.1. La matriz de (8)

Para $1\le d\le m+1$ escribo $E=LA$ con $L$ una base entera de la imagen. Entonces $|\det L|=J$ y $A$ es sobreyectiva sobre $\mathbb Z^d$, también módulo cada primo. La reducción de $z_p=p^{t_p(h)}L^{-1}h$ es no nula. Si el exponente es positivo se sigue de la minimalidad. Si es cero, la divisibilidad por $p$ implicaría que $h$ es cero módulo $p$.

Para una columna de $V$ elegida en $\{0,\ldots,M-1\}^{m+1}$ con coordenadas independientes y uniformes, la preimagen de un subespacio de codimensión $j$ exige $j$ coordenadas determinadas módulo $p$ una vez fijadas las libres. La probabilidad es $\le(1/p+1/M)^j$. Partiendo de $z_p$, el primer fallo en las $d-1$ columnas se acota sumando esas potencias para $j=1,\ldots,d-1$. Sobre los primos, el término de primer orden cuesta $\log(b/a)+o(1)$ por (6) y $\pi(M)/M=o(1)$. Los demás cuestan $O(\sum_{k>\sqrt M}k^{-2})=o(1)$. Vale incluso para $a=1/2,b=1$, ya que $\log 2<1$. Una vez fijadas columnas simultáneamente buenas, la última tiene que evitar un hiperplano por primo. Queda probabilidad conjunta al menos $(1-\log(b/a))^2-o(1)$, también para $d=1$.

Así $AV$ es invertible en cada anillo local. Reemplazar la última columna por $L^{-1}h$ resta $t_p(h)$ a la valuación del determinante. Multiplicar por $\det L$ prueba las tres igualdades de (8). Para todo dato entero las coordenadas en la nueva base tienen el mismo denominador local que en la anterior. Al volver a la base binomial por $V$ no pueden perder factores necesarios porque se obtendría un interpolante de coste menor que el mínimo. Solo para los signos se ha asegurado que baste **una coordenada concreta**. La matriz puede depender de $S$.

### 3.2. Obstrucción con nodos acotados, (9)–(14)

En $1/(e-1)<a<\beta<b<2/3$, $P=M^\beta$, $K=M/P$, $M\le Z=o(P^2)$, $\Gamma=P^2/Z\to\infty$, la diferencia de sumas ponderadas de (6) en $(P,C_0P]$ es $\log C_0+O(1)$. Una constante fija suficientemente grande da $\gg P/\log P$ primos, de sobra para $\ell=\lfloor c_0\Gamma^{1/3}\rfloor$ por $\Gamma\le P^2/M$.

Para una pareja orientada $p,q$, el conjunto reservado en (11) usa $R=\lfloor\alpha K\rfloor$ restos distintos en $p$, $\alpha=(1-\lambda)/(8C_0)$. Cada punto de la reserva es $s+jq+tp$ con $|t|=O(Z/P)$ porque $Rq=O(M)$. Solo toca $O(Z/P)$ restos en $q$. Fuera de la reserva se retienen en $I$ al menos $\lfloor M/q\rfloor-R$ puntos por resto tocado, pues $pq>M$. La pieza $S_{pq}$ tiene tamaño $O(M/\Gamma)$ y la reserva en $I$ tamaño $O(K^2)$. Para $x$ fijo basta contar los valores de $t'-j$ en $s\equiv x+(t'-j)q\pmod p$, con $|t'|\le2Z/P$. Hay $O(Z/P)$ posibles y (12) sigue al dividir por $p$.

En la unión de piezas $d\ll \ell^2 M/\Gamma=o(M)$. Condicionando por una reserva, su propia pieza no ocupa en ella ningún sitio. Las otras dan esperanza $O(K^2\ell^2/\Gamma)$. Por Markov se espera a lo sumo $O_\delta(\ell^4/\Gamma)$ parejas malas en (13), con $\delta=\alpha\lambda/(32C_0)$. Para $c_0$ pequeño basta retirar a lo sumo $\ell/4$ extremos conservando el $S$ original. La cota de la intersección queda disponible para todas las parejas restantes.

En una ampliación de la primera lista y en cada sumando de la segunda, queda como máximo un nodo obligatorio ausente. El coste negativo en (2) es $O(K)$. Si $|U\cap B_{pq}|\le2\delta K^2$, se tiene $R h_p\ge8\delta K^2$ eventualmente por $h_p\ge\lambda K/(2C_0)$ y $R\ge\alpha K/2$. Un déficit $t=h_p-n_r>0$ en un resto reservado implica $k_r\le h_p$ y cuesta $t(t+1)/2$. Cauchy en a lo sumo $K$ restos da exceso $\gg K^3$ en $p$. Si la intersección es mayor, entran más de $\delta K^2$ nodos nuevos en clases de $q$ con $k_r-h_q\ge(1-\lambda)M/q-R-2\ge4\alpha K$. Un solo nodo ausente puede absorber un incremento y restar $O(K)$ más. Se obtiene el mismo orden en $q$.

La disyuntiva se decide con $U$ **antes** de quitar el nodo de cada sumando. El primo elegido vale así para toda la suma (1). Cada ampliación tiene a lo sumo un primo excepcional entre los retenidos. Con $o(\Gamma^{1/3})$ ampliaciones subsisten $\gg\Gamma^{1/3}$ primos comunes y (10) sigue de (9) y $J_f\mid J$, para máximos comunes divisores positivos. El coste excede la escala buscada porque $K^3/M=M^{2-3\beta}\to\infty$. Esto excluye la aproximación separada de los dos índices con esas familias. Quedan posibles cancelaciones al formar el cociente, y nodos sin la limitación de ventana.

En (14), por pieza $A_i$ y primo, restar un sitio de la clase más poblada da $(\max k_r(A_i)-1)_+$ diferencias distintas divisibles por el primo. Cada diferencia no nula soporta a lo sumo $\log M$ en peso total. Para la unión basta añadir una unidad por pieza y primo. En (11) las diferencias tienen $O(Z/P)$ restos módulo $q$, luego $|S_{pq}-S_{pq}|\ll M/\Gamma$. El coste común se acota por
$$
 O(M\Gamma^{-1/3}\log M+\Gamma^{2/3}M^b)=o(M\log M)
$$
porque $b+2(2\beta-1)/3<1$.

**Discriminante en una ventana de ambos signos.** Tomo $M=Z=93$, $p=17$, $q=19$, $m=67$, $s=0$, $R=1$ en (11). La reserva contiene los once múltiplos de 17 de $[-93,93]$ y $|S|=49$. En 17, $h_p=3$, $k_0=0$ y el máximo de los $k_r$ es seis. Hasta un nodo de la reserva, ese resto cuesta al menos tres en (2), frente a una pérdida posible de dos por la supresión. Desde dos nodos de la reserva, en 19 se tiene $h_q=2$, con cuatro o cinco nodos obligatorios en cada clase tocada. Cada entrada cuesta al menos dos y la supresión puede restar como máximo tres a esa cuenta, incluso en la misma clase. Queda exceso de una unidad o más en un mismo primo para todos los sumandos de la ampliación. El control verifica las dos desigualdades por perfiles. Este ejemplo finito ilustra el mecanismo sin atribuirle el orden asintótico de (10).

### 3.3. Denominadores exteriores, (15)–(19)

En (15) son disjuntos los órdenes bajos $0,\ldots,d-1$ y los altos $r,\ldots,r+d-2$ para $d=\lfloor\log_2 M\rfloor$, $r=\lfloor M/4\rfloor$ y $M$ grande. En $S=\{s,\ldots,s+d-1\}$, $s=m=\lfloor M/2\rfloor$, la base baja $L$ es unimodular. Así $D_m=B_m=1$ y, al quitar $L$, cada entrada de la matriz queda trasladada por una constante entera. La cuenta de probabilidades de §3.1 sobrevive a esas traslaciones, incluso para toda la franja sobre la raíz.

Un menor de orden $k$ de $F=L^{-1}Y$ se completa por columnas coordenadas. Al multiplicar por $L$ queda un determinante con $k$ órdenes altos. Se extrae de cada columna de orden $j$ el factor $\binom{s}{j}$. Multiplicando después por $\prod_{\ell=1}^{d-1}(s+\ell-j)$ en esa columna queda en fila $i$ el polinomio
$$
 \prod_{\ell=1}^{i}(s+\ell)\prod_{\ell=i+1}^{d-1}(s+\ell-j).
$$
Los grados en $j$ van de $d-1$ a cero, los coeficientes principales son no nulos y los órdenes son distintos. Queda un determinante entero no nulo y las multiplicaciones cuestan a lo sumo $M^{d^2}$. La expansión da también la cota superior. Con $A=\log\binom{s}{r}=(M/2)\log 2+O(\log M)$ resulta (16). Cada contribución perturbativa usa al menos una entrada de $U$ y cuesta como máximo $\exp((k-1)A+O(d^2\log M))$ incluyendo la suma, despreciable frente al mínimo anterior. Para $H$ se necesita además evitar cancelación en la expansión por $h$. Los menores de $Y$ sin una fila son positivos, por el Vandermonde en los $x$ restantes tras sacar $\binom{x}{r}$ de cada fila. Sus signos de cofactor compensan la alternancia de $h$. La perturbación por $LU$ pierde de nuevo un factor exponencial en $A$. Esto justifica (17).

Fijadas las primeras columnas, el máximo del vector de cofactores de $L^{-1}C$ es al menos $|H|/\|L^{-1}h\|_1$. La norma tiene logaritmo $O(d^2\log M)$. Al variar una coordenada de la última columna, a lo sumo una de las $M$ elecciones deja $|N|$ por debajo de un tercio de ese máximo. Se controlan así ambos signos de $\log|N/H|$ fuera de un suceso de probabilidad $\le1/M$.

Para (18), con vector primitivo, por cada potencia $p^j\mid R_0$ hay una coordenada invertible y probabilidad $\le p^{-j}+1/M$. Se suman los logaritmos. El segundo término cuesta $O(d)$ y el primero $O(\log M)$ al cortar los primos en $Md$ y usar $\log|R_0|\ll Md$. Se admite producto escalar cero. En la inducción para una submatriz $(k+1)\times k$ se fija el vector de cofactores de sus primeras $k-1$ filas, cuyo divisor común corresponde al problema traspuesto de un orden menos. La fila $k$ fija un menor no nulo por (16), aun con perturbación. Tras dividir por el divisor común, la última fila sigue teniendo entradas independientes en intervalos consecutivos, también en orientación traspuesta. La cota de (18) es uniforme en las filas fijadas. Se obtiene $O(k\log M)$ por inducción desde el menor vacío. Una aplicación adicional a $w\cdot U_d$ y $H$ da $\mathbb E\log\gcd(N,H)=O(d\log M)$.

Esta esperanza se toma antes de imponer (8). Markov con una constante grande deja probabilidad positiva de cumplir las tres condiciones. Como $(d-1)A\sim M\log M/2$, se obtiene (19). Si $T$ despeja los coeficientes binomiales del interpolante elegido, los órdenes altos exigen que las primeras $d-1$ coordenadas de Cramer multiplicadas por $T$ sean enteras. Los bajos fuerzan $TU_{id}H/N$ entero para cada $i$. Algún $U_{id}$ está entre uno y $M-1$. El denominador mínimo queda entre $|N|/(M\gcd(N,H))$ y $|N|$. Por (8) se paga fuera de la franja. El ejemplo muestra que existen sistemas malos aun entre los admitidos. No establece que todos lo sean.

## 4. Error simultáneo de truncación, §§5–7

### 4.1. El máximo y la reducción por bloques, (20)–(23)

Desde aquí se exige $1/2<a<b<1$ fijo, $0<\lambda<1$ fijo, $\rho=d/M\le\lambda/8$ y $20\eta<\min(2a-1,1-b)$ con $\eta>0$. Si $h_p\ge q_p$, (4) da error nulo. Si $h_p<q_p$, el mayorante $(e-h_p)_+-(e-q_p)_+$ crece débilmente en $e$ y el indicador de un nodo de clase máxima alcanza ambos extremos usados para el máximo. Se obtiene (20), incluido el vacío por separado. De este modo un único conjunto de primos excepcionales sirve para todos los datos.

En $(P,2P]$ con $M^a/2\le P\le M^b$ pongo $K=M/P$, $D=P^2/M$ y $l_p=\#\{r:k_r>\lambda M/(2p)\}$. Aquí $D$ sin argumentos designa la escala del bloque. Se tiene $h_p\ge\lambda M/(2p)$ eventualmente por la cota inferior de §2.1 y $K\to\infty$ uniforme. Si el error máximo es positivo, ni $q_p$ ni $h_p+1$ satisfacen la restricción de altura. Al descontar $pq_p$ o $p(h_p+1)$ respectivamente quedan
$$
 (m\bmod p)+1<(K+1)l_p,\qquad
 q_p-h_p\le1+2l_p/D.
$$
Así (23) se aplica solo al sumar sobre los primos con error.

Supongo primero (22). Con $\xi=\max(\sqrt\rho,M^{-\eta})$, el peso logarítmico de $l_p\ge\xi D$ es $\ll\rho P/\xi$. En los restantes con error, $m-pq_p<2\xi P$ y $q_p\asymp_\lambda K$. Fijado el cociente, los primos quedan en un intervalo ampliable a longitud $C_\lambda \xi D$ entre $M^\eta$ y $M$ para $M$ grande. También superan la raíz cuarta de esa longitud. Por (24) con paso uno y los $O(K)$ cocientes, el peso es $\ll \xi P$. Para la segunda estimación se añade a este control de los primos excepcionales el coste de $2l_p/D$ por la segunda de (22). La suma geométrica de los bloques, con el último recortado, da (21). La primera parte es $o(M^b)$ si $\rho\to0$, la segunda es $o(M^b\log\log M)$. El anexo A de B-357 daba $O(d\log M+M^b)$.

### 4.2. Reconstrucción de (22), (24)–(28)

Para (24) se criban los índices $t$ de un intervalo real de longitud $M^\eta\le X\le M$, con $1\le s\le M$ entero y $\gcd(s,w)=1$. Con $z=X^{1/4}$, agrupar por radical da
$$
 G_0=\sum_{d\le z,(d,s)=1}\frac{\mu^2(d)}{\varphi(d)}
 \ \ge\sum_{n\le z,(n,s)=1}1/n\ \ge\ (\varphi(s)/s)\log z.
$$
En la última desigualdad se separan de cada entero los factores primos de $s$, cuya parte de la serie armónica suma $s/\varphi(s)$. Con los pesos de §6.1 del autor, la inversión de Möbius da $\sum_{d:\,v\mid d} b_d/d=y_v$ donde se suma en $d$ múltiplo de $v$. Se tiene $b_1=1$ y $|b_d|\le d/\varphi(d)\le\tau(d)$ en el soporte. Cada primo $w+st>z$ pesa uno en el cuadrado de la suma de pesos. Para dos índices de peso no nulo su mínimo común múltiplo es coprimo con $s$. La contribución principal por unidad de longitud es $\sum_v\varphi(v)y_v^2=1/G_0$, y el error total es $O(z^2(1+\log z)^2)$, absorbido en $X/\log M$. Se obtiene (24). Separar los divisores primos de $s$ en $\log M$ da $s/\varphi(s)\ll\log\log M$ por (6). Para enteros no nulos de altura polinómica, $\tau=M^{o(1)}$ por el producto sobre primos y $i+1\le 2^i$ para cada exponente.

En cada arco de longitud $1/M$ y centro $\theta$ la red de $(s/P,K(s\theta-u))$ tiene covolumen $1/D$. El palomar hasta $\lceil\sqrt M\rceil$ da un mínimo $\ell\ll1/\sqrt D$. El vector es primitivo y se orienta con $0<s\ll\sqrt M<P$. Para una frecuencia reducida de la franja, el vector análogo de $(p,h)$ tiene longitud $\le3$. El determinante da (25) con $0<|j|=|pu-sh|\le3D\ell$ y $\gcd(j,s)=1$. Los puntos de cada recta avanzan con paso primitivo $(s,u)$ y su parámetro recorre un intervalo de longitud $\le6/\ell$. Si hay puntos, $1/(3D)\le\ell\ll1/\sqrt D$, de modo que $X=6/\ell$ sirve en (24), incluido $p>X^{1/4}$. El paso en la primera coordenada es $s$ y el resto es unidad por (25).

Contar $O(D\ell)$ rectas da (26). Si $D\ell\ge M^\eta$, la inclusión y exclusión afina su número a $O(D\ell\varphi(s)/s+\tau(s))$ y se absorbe el último término. En los demás arcos se obtiene (27) porque $P\ell\le K M^\eta$ y $j\not\equiv0\pmod p$ para $M$ grande. No se presupone que todo arco tenga el número medio de fracciones.

Escribo $g=1_S-\rho$ en $I$, $F$ su suma de Fourier y $g_{p,r}=k_r-\rho L_r$. La media más la variación de $|F|^2$ en cada arco da $\sum\sup |F|^2\le (1+4\pi)Md$ por Parseval y Cauchy. La frecuencia cero se anula y la ortogonalidad da el lado izquierdo de (28). Multiplicar por (26) da su cota, y se ahorra $\log\log M$ en la parte regular de la suma de Fourier. Cada resto en $l_p$ satisface $g_{p,r}\ge\lambda M/(4p)$ y aporta $\gg_\lambda M^2/P$. Sale la segunda de (22).

Para la primera, $Y=\lfloor K M^\eta\rfloor$ cumple $2Y<p$. En $s^{-1}+t^{-1}=v$ con $s,t\le Y$ positivos, $v=0$ es imposible. Para $v\ne0$, el palomar con $L=\lceil\sqrt{p/Y}\rceil$ da $1\le d_0\le L$ y $0<|r_0|\le p/L$ congruente con $d_0 v^{-1}$. Entonces
$$
 d_0st-r_0(s+t)=np,\qquad |n|\ll Y^{3/2}/\sqrt p,\qquad
 (d_0s-r_0)(d_0t-r_0)=r_0^2+nd_0p\not\equiv0\pmod p .
$$
Cada divisor con signo del producto fija ambos índices. El máximo número de pares por $v$ queda acotado por $R_*\ll M^{o(1)}(1+Y^{3/2}/\sqrt p)$. Con $j$ de (27), la cuarta potencia de la norma de conteo $\ell^4$ de la suma de caracteres de frecuencias $js^{-1}$ es a lo sumo $pR_*\|c\|_2^4$ para coeficientes $c_s$, por ortogonalidad y Cauchy dentro de cada suma de dos inversos. Por dualidad y Hölder, para soporte de $b_p$ de tamaño $\le D M^\eta$,
$$
 \sum_{s\le Y}|\widehat b_p(-js^{-1})|^2
 \le (pR_*D M^\eta)^{1/2}\|b_p\|_2^2.
$$
Los $O(M^\eta)$ valores de $j$ dan, respecto a $p\|b_p\|_2^2$, un factor
$$
 \ll M^{3\eta/2+o(1)}
       \big(1/K+M^{3\eta/2}/\sqrt D\big)^{1/2}\ll M^{-\eta}.
$$
Aquí $D\ge M^{2a-1}/4$ y $K\ge M^{1-b}$, lo que deja holgura incluso en los extremos.

En $\sum_{p,r}g_{p,r}\overline{b_p(r)}$ la expansión de Fourier lleva un $1/p$ por producto. Cauchy en la parte regular con Parseval para $b_p$ y en la excepcional con el factor recién obtenido da para el cuadrado la cota
$$
 \ll \frac{P^2d}{\log M}\sum_p\frac{\|b_p\|_2^2}{p}.
$$
Elegir $b_p=p g_{p,r}$ en $\min(l_p,\lfloor D M^\eta\rfloor)$ restos contados deja la misma cantidad sin cuadrar en el segundo factor. Dividiendo si es positiva y usando de nuevo el coste por resto sale la primera de (22), con el piso absorbido. Así se comprueba la uniformidad al seleccionar los restos después de conocer $S$. La adaptación de B-339 utiliza el argumento de los inversos y no necesita transferir su conclusión sobre muchas copias a una sola clase.

### 4.3. Límites de la mejora, (29)–(30) y §7.1

Sea $\sigma\to0$, $\sigma\ge1/\log\log M$, $P=M^b/C_0$, $K=M/P$ y $L=\lceil K\rceil$. El producto de los primos hasta $c_1\log M$ es $\le M^{(1-b)/2}$ para $c_1$ pequeño. El siguiente múltiplo de ese producto desde $K/\sigma$ da $s\sim K/\sigma=o(P)$ y $s/\varphi(s)\gg\log\log M$ por la suma armónica hasta $c_1\log M$. Como $s<P$, todos los primos de $(P,C_0P]$ caen en clases unidad. Su peso logarítmico es $\gg P$ por la elección de $C_0$ en §3.2. Se elige **después** una clase $u$ con peso $\gg P/\varphi(s)$.

En (30) hay $2LM/s+O(L)$ sitios. Para $p\equiv u\bmod s$ cada paso incrementa en uno la coordenada $xu^{-1}$ y la fila mide a lo sumo $L$. Hay $l\ge L\lfloor p/s\rfloor\gg\sigma p$ representantes que comienzan entre uno y $L$ y dan clases completas. Se cumple $l<p$ y $K_p-1\le e\le K_p$. Esas clases aportan $e$ cada una a la suma de (4) y las otras al menos $e-t$. Por tanto
$$
 pe-(p-l)t\le m,\qquad
 \Delta_p(h)\ge \frac{l}{p-l}(e-m/p)-1\gg\sigma K.
$$
La última desigualdad usa $e-m/p\gg K$ y $\sigma K\to\infty$. Al multiplicar por el peso elegido se obtiene (29). Tomar $\sigma=(\log\log M)^{-1/4}$ descarta $O(M^b)$. Para una tasa positiva $\omega\to0$ la elección del autor deja $\sigma^2/\omega\to\infty$. Queda una diferencia entre las potencias de $\rho$ de las cotas superior e inferior.

En cambio, $s\ll M^{1-b}\log\log M<M^a$ eventualmente. Cualquier primo de la franja recorre todos los restos módulo $s$ en cada tramo de $s$ índices. El límite $k_r\le2L((M/p+1)/s+1)$ junto con $2L/s\to0$ y $h_p\ge\lambda M/(2p)$ da $v_p B_m\le2L+1$. El coste común total es $O(M)$ en este ejemplo. En §7.1, para $0<\lambda<1/2$, los múltiplos pares de los primos de la franja móvil dan signos constantes y ocupan $O(\tau M)$ por (6) con $\tau\to0$ y $\tau\log M\to\infty$. En esos primos $k_0=\lfloor M/(2p)\rfloor$ y (3) da al menos $(1/2-\lambda)M/p-O(1)$ de coste común. Su diferencia con el de los signos excede la escala lineal y la franja tiene anchura tendente a cero.

## 5. De un polinomio corto a un dominio de modificaciones, §8

### 5.1. Detección del exponente, (31)–(33) y §8.1

Conservo las hipótesis de §4.1 de esta lectura y $d>0$. Sea $F_S=\prod_{x\in S}(X-x)$ y $H_f$ el interpolante ordinario de grado $<d$. Al dividir por el mónico $F_S$, $P=p^e H_f$ queda en $R[X]$. Si $e>0$, $\bar P\ne0$. La multiplicidad de (4) en los nodos obligatorios da
$$
 \deg\bar P\ge\sum_r\min(k_r,e),\qquad
 0\le j_p=d-1-\deg\bar P<\sum_r(k_r-e)_+ .
$$
Por Lagrange, $A_g(f)$ de (31) es el coeficiente de grado $d-1$ del resto de $g H_f$ módulo $F_S$. Por tanto $p^e A_g(f)$ es localmente entero. Módulo $p$, esa forma lineal se anula en los monomios de grado menor que $j_p$ y es no nula en $X^{j_p}$, pues a ese grado $\bar P X^{j_p}$ aún no se reduce. Esto prueba (33) y $v_p C_g(f)\le(e-q_p)_+$ por $v_p(m!)=q_p$.

Para los primos con $e>q_p$ y $j_p<T$, una coordenada de la forma es unidad. Con los $T$ coeficientes independientes en $\{0,\ldots,\lceil M^b\rceil-1\}$ la suma de las probabilidades de fallo es a lo sumo $\log(b/a)+o(1)<1$, por (6) y $\pi(M^b)=o(M^b)$. Un polinomio basta para esos primos con el dato ya fijado.

Si $e>q_p$, la suma del extremo derecho de (33) es $\le(K+1)l_p$ por bloque. Para los signos con una clase completa por primo se reduce a $2l_p$, por $e\ge K_p-1$. Para $0\le\theta\le\eta/2$, tomo respectivamente $T=\lceil M^{b+\theta}\rceil,\lceil M^{2b-1+\theta}\rceil$. El fallo $j_p\ge T$ requiere
$$
 l_p\gg D M^\theta (M^b/P)^\nu,\qquad \nu=1,2
$$
en los dos casos. La primera de (22) limita su peso a $\ll\rho P(M^{-\eta}+M^{-\theta}(P/M^b)^\nu)$. Al multiplicar por $K$ como pérdida máxima, la suma de los bloques cuesta $O(d(M^{-\eta}\log M+M^{-\theta}))=O(dM^{-\theta})$. Añadiendo (21) se obtiene (32). En concreto $2(59/100)-1=9/50$ y $M^b\rho\log\log M=o(d)$ para $d>0$. El polinomio corto es un detector del denominador.

Para $R_S(Z)$ del §8.1, aplicar $g(Z\,d/dZ)$ en uno da (31). En $-1$ la derivada de orden $i$ es $(-1)^i$ veces la suma de Lagrange del factorial descendente de grado $i$, de donde la multiplicidad exacta $d-1$. En la franja móvil de aquel ejemplo la reflexión alrededor de $c=(M+1)/2$ conserva la paridad y permuta sin punto fijo las dos clases por primo. El número de nodos es par y los valores de $F'_S$ cambian de signo. Se anula $A_1(h)$, aunque (5) y (6) cobran $(1-\lambda-o(1))\tau M\log M$ como mínimo. En $M=17$ se recupera con el nodo central $W(S\cup\{9\},h)=2/525$.

### 5.2. Añadir un nodo, (34)–(40)

Tomo $f:I\to\mathbb Z$ fijado antes de elegir $u\notin S$. Por Newton el coeficiente dominante nuevo es $(f(u)-H_f(u))/F_S(u)$, que es (37). Sea $r=u\bmod p$, $k=k_r$, $F_S=F_r B_r$ donde $F_r$ es el producto interno y $p^eH_f=F_r Q_r+P_r$ la división local de §2.1. Se tiene $v_pF_r(u)=k$ exactamente por $p^2>M$ y $B_r(u)$ unidad. Por tanto
$$
 p^e W(S\cup\{u\},f)
 =\frac{p^ef(u)-P_r(u)}{F_r(u)B_r(u)}-\frac{Q_r(u)}{B_r(u)}
$$
tiene valuación $\ge\min(0,e-k)$, dando (38). Si $k<e$ el primer cociente es cero módulo $p$ y $\bar P_r=0$ como polinomio por la fórmula de $P_r$. Tras cancelar
$V_0=\prod_s(X-s)^{\min(k_s,e)}$ en $\bar P/\bar F_S$ se obtiene $A_0/A_1$ con $A_1(r)\ne0$. La reducción de la expresión anterior es $-A_0(r)/A_1(r)$. Para $e>q_p$ el numerador es no nulo, de grado $<\sum_s(k_s-e)_+$. Añadiendo los residuos con $k\ge e$ sale (39). Esto identifica cuándo se alcanza el truncado para cualquier valor entero de $f(u)$.

Con $u$ uniforme en el complemento, cada resto pesa $O(1/p)$ por $d\le M/2$. El exceso respecto al truncado está acotado al sumar por $\log|F_S(u)|\le d\log M$. Para el defecto solo cuentan $e>q_p$. En cada bloque (39) es $O(Kl_p)$, luego la probabilidad es $\ll\min(1,l_p/D)$. Multiplicando por el coste máximo $K$ y usando (22) con recorte se obtiene $O(\rho M)$ por bloque. Sumar y añadir (21) da (35), trivial también para $d=0$ por integridad del dato en el nodo único. En los signos con clases completas, $e\ge K_p-1>q_p$ uniformemente para $M$ grande. En (39) hay a lo sumo $3l_p$ excepciones y el error absoluto cuesta $O(K)$ en ellas por (38). El coste esperado por bloque es $\ll (K/P)\sum l_p\log p\ll\rho P\log\log M$. La suma geométrica y (21) dan (36). La esperanza de la suma garantiza un nodo común.

Si hay margen para $D_m$, tomar $g=1$ en (31) da (40) para $C(A,h)=\operatorname{den}(m!W(A,h))$, reduciendo $\epsilon$ si hace falta. Si falta el margen, una sucesión de uniones de tamaño $o(M)$ satisface (7). Agregar el nodo de (36) preserva ese término y contradice (40). Para esta equivalencia sola también basta usar $l_p\ll dp/M$ y sumar por (6) el error esperado $O(d\log M)$ más $O(d\log M+M^b)$ de (4). La reflexión impide exigir la misma conclusión puntual sin ampliar el conjunto.

### 5.3. Muchas modificaciones, (41)–(43)

Ahora $d=o(M)$, $S$ contiene una clase completa por primo de la franja, $f=h$, y $\kappa,\epsilon>0$ están fijos con $\kappa+\epsilon<1-b$. Para cada $M$ se permite fijar cualquier $0\in B_0\subseteq[0,M/2]\cap\mathbb Z$, $1\le L=|B_0|\le\kappa\log_2 M$. El intervalo admisible de $u$ tiene al menos $M/2$ sitios. Se descartan los $u\in S$ para que haya una adición obligatoria. El conjunto excepcional de $u$ puede depender de $B_0$.

Para cada elección $0\in T\subseteq B_0$, sean $U,V$ las posiciones efectivamente suprimidas y añadidas. Son disjuntas y $0\in V$. La razón de productos de factores en $Y=X-u$ tiene parte polinómica entera $P$ por división mónica y residuos $c_j$ dados en §8.3. Para $x\in S$ multiplica la masa con signo $h(x)/F'_S(x)$ por el factor correcto, que se anula en los sitios suprimidos. El término nuevo en $u+j$ es $c_j h(u+j)/F_S(u+j)$. Agrupar la parte de los antiguos con denominador $x-u-j$ y ese término nuevo da $c_j W(S\cup\{u+j\},h)$. Así se comprueba (42) con el signo indicado incluso si $|U|\ge |V|$.

Se apartan los primos que identifican dos elementos de $B_0$. En los restantes cada $c_j$ es unidad. Con $R=A_0/A_1$ de §5.2, $0\le\deg A_0<\deg A_1\le 2l_p$, por lo que, aun tras cancelar factores comunes, hay un polo y todos están en $\mathbb F_p$. El número de polos es $\le l_p$. El término con $P$ de (42) multiplicado por $p^e$ es un polinomio en $u$ con coeficientes locales por (31), de grado a lo sumo $L$. Si $k_{u+j\bmod p}<e$ para todo $j\in V$, se reduce (42) al evaluar
$$
 Q(Y)-\sum_{j\in V}\bar c_j R(Y+j).
$$
Fijados $U,V$ es una sola función racional, aunque solo se utilice en las traslaciones en que son válidos.

**Prueba del polo en (43).** Si $w$ es el mayor orden, los coeficientes de $(Y-r)^{-w}$ forman una lista no nula $a_r$. Tras la traslación por $j$, el polo en $r$ pasa a $r-j$. Luego la lista de la suma es el producto de $\sum a_r Z^r$ y $\sum_{j\in V}\bar c_j Z^{-j\bmod p}$ en $\mathbb F_p[Z]/(Z-1)^p$. Cada factor tiene exponentes distintos entre cero y $p-1$ en su representante. Para $t$ términos no nulos, una multiplicidad $\ge t$ obligaría a anular en uno los $t$ operadores $(Z\,d/dZ)^i$, $0\le i<t$. La matriz en los coeficientes es de Vandermonde invertible. Las multiplicidades suman a lo sumo $l_p+|V|-2<p$ porque $l_p\le2\rho p/\lambda$ y $L=o(p)$. Así persiste un polo de orden $w$ y ningún polinomio $Q$ lo anula. Este razonamiento es en el cuerpo de funciones racionales, antes de contar valores en el cuerpo finito.

Con denominador $\prod_{j\in V}A_1(Y+j)$, el numerador es no nulo de grado $\le L+2Ll_p$. Los casos $k_{u+j\bmod p}\ge e$ añaden a lo sumo $Ll_p$ residuos. Fuera de $O(Ll_p)$ residuos se obtiene exactamente $v_pC=e-q_p$. En los demás el error absoluto es $O(M/p)$ porque cada producto de distancias tiene valuación a lo sumo $K_p$, incluso después de las modificaciones.

**Orden de las elecciones y excepciones.** Al promediar en $u$, el número de sitios de $S$ en $u+B_0$ tiene esperanza $\le2\rho L$. Se quita una proporción $\le2\sqrt\rho$ y queda $|U|\le\sqrt\rho L$ a la vez en todas las opciones. Hay a lo sumo
$$
 2^L\sum_{i\le\sqrt\rho L}\binom Li
 \le 2^L (1+\sqrt\rho)^L(\sqrt\rho)^{-\sqrt\rho L}
 \le M^{\kappa+o(1)}
$$
parejas posibles. El recorte deja $\gg M$ traslaciones y una cota $O(1/p)$ por resto. Se mayoriza la probabilidad de la unión de las excepciones por la suma sobre parejas bajo esa distribución común. Condicionar directamente a que una pareja sea válida podría concentrar $u$ en pocos restos.

Por bloque, el error esperado del **máximo en cada primo** respecto del truncado cuesta
$$
 \ll M^{\kappa+o(1)}L(K/P)\sum_{P<p\le2P}l_p\log p
 \ll M^{\kappa+o(1)}P .
$$
La segunda de (22) basta. Cada diferencia no nula entre elementos de $B_0$ tiene como máximo un divisor primo sobre $\sqrt M$. El descarte inicial cuesta $O(L^2M^{1-a}\log M)$ por las distancias, y $1-a<b$. Se suma geométricamente y se añade (21) una vez, pues el truncado es común. Markov deja $o(M)$ traslaciones malas en (41). Las constantes no dependen de la forma de $B_0$. La variante elemental de §8.4 también funciona, ya que el espaciado $1/(4P^2)$ da $O(D)$ fracciones por arco, $\sum l_p\ll \rho PD$ y por (23) un error total $\ll M^b(1+\rho\log M)$. El factor logarítmico queda absorbido en $M^\epsilon$.

**Ejemplo de orden estricto.** En $M=151$, $m=34$, tomo las clases de $76\pm1$ para $p=31,37$ y su unión como $S$. Los exponentes de $D_m$ son $(4,4)$. Con $B_0=\{0,1,2,4,7\}$ y $u=16$, los pares de exponentes de $C$ para las dieciséis elecciones son exactamente $(2,4),(3,3),(3,4)$ como conjunto. Los máximos de los errores son $(2,1)$ y ninguna elección conjunta los alcanza. Se comprueba aquí el orden de las operaciones finitas. El ensayo no invoca el umbral asintótico para ese tamaño.

### 5.4. Los divisores de (44)–(46)

La identidad $F'_I(x)=(-1)^{M-x}(x-1)!(M-x)!$ da $Y(A)=(-1)^M(M-1)!W(A,h)$, incluidos los ceros fuera de $A$. Con $Q_m=(M-1)!/m!$ se obtiene (44), también para el vacío. Cada sumando es múltiplo del divisor fijo del polinomio del complemento. En la expansión de $(2+\Delta)^{M-1}$ sobre ese polinomio en uno, las diferencias posteriores al grado $M-|A|$ se anulan. Así $Y(A)$ es múltiplo de $2^{|A|-1}$ si $A\ne\varnothing$. Para los primos impares el dato adicional de esa potencia no da un ahorro.

Para una traslación, tomar el mínimo de las valuaciones de $C$ equivale a restar de $v_pQ_m$ el máximo de las valuaciones de $\gcd(Q_m,Y(A_{u,T}))$. Esto es (45). Si (40) vale, se reduce la densidad permitida de $S$ para absorber $L=o(M)$ y se logra (46) en todas las traslaciones, al menos $M/2$. Si falta el margen, en la sucesión de (7) la diferencia del logaritmo de $G$ respecto al de $D_m$ en la franja se acota por (41) salvo $o(M)$ traslaciones. El error es $o(M)$, mientras el margen de (46) sería proporcional a $M\log M$ para al menos $\delta M$ traslaciones con $\delta>0$ fija. Queda probada la equivalencia. La suma de los pisos de $Q_m$ da $\log(Q_m)_{\mathcal P}=\mu(b-a)M\log M+O(M)$ por (6).

Para la franja móvil de §8.1 se conservan los mismos bloques con recorte. Solo se usan clases completas en los primos sumados. En la sucesión simétrica se tiene $C(S,h)=1$, mientras el logaritmo del máximo común divisor modificado en la franja móvil vale $(\mu+o(1))\tau M\log M$ salvo $o(M)$ traslaciones, por (5), (41) y (44). El error $o(M)$ se absorbe porque $\tau\log M\to\infty$.

## 6. Nodos alternantes y menores de momentos, §§8.5–8.6

**Paso de (40) a pesos positivos.** En $A=\{x_1<\cdots<x_n\}$ con diferencias sucesivas impares, $\operatorname{sgn} F'_A(x_i)=(-1)^{n-i}$, de modo que $h(x_i)/F'_A(x_i)$ tiene signo constante y $|W(A,h)|=H_1(A)$. Si faltara el margen, tomaría la sucesión de uniones de (7). Insertar el sucesor del extremo izquierdo en cada hueco de extremos de igual paridad sustituye un salto par de al menos dos por dos saltos impares. Quedan $\le 2d$ sitios, aún con las clases completas. Por (5)–(6) se conserva (7) para el coste de interpolación.

En cada hueco interior hay un número par de sitios libres. Se agrupan en pares consecutivos empezando desde el nodo de la izquierda. Insertar cualquiera de esos pares mantiene las diferencias impares a ambos lados. En cada extremo exterior se empieza desde el nodo más cercano y se pierde a lo sumo un sitio. Hay por tanto $\ge(M-|S'|-2)/2$ comienzos útiles. En (41) se permiten $B_0=T=\{0,1\}$ eventualmente y solo se pierden $o(M)$ traslaciones. Algún par útil conserva el término de (7) en la diferencia dividida del conjunto final. Se contradice cualquier margen uniforme para los alternantes de tamaño $\le\epsilon M$. La dirección opuesta sigue de (40) por restricción. Es esencial comprobar el coste de la **diferencia dividida** después de imponer la alternancia.

**(47)–(49).** Con masas $1/|F'_A(x)|$, Cauchy–Binet en la matriz de Gram de los monomios de grados $0,\ldots,j-1$ deja un cuadrado de Vandermonde por subconjunto de tamaño $j$. Cancela exactamente las distancias internas de las masas. Quedan las distancias a su complemento, dando $H_j=H_{n-j}>0$ y $H_0=H_n=1$. Por proyección ortogonal, $H_{j+1}/H_j$ es la mínima norma cuadrada mónica de grado $j$ para $0\le j<n$. Multiplicar el minimizador anterior por $X-(M+1)/2$ acota $\beta_j=H_{j+1}H_{j-1}/H_j^2$ por $(M-1)^2/4$. El producto telescópico vale $1/H_1^2$ para $n\ge1$, incluido $n=1$. Para $p^2>M$ cada diferencia de sitios distintos congruentes aporta una sola potencia. La valuación de cada término de (47) es $-\sum_r t_r(k_r-t_r)$ y la de la suma está acotada inferiormente por el mínimo, como en (49).

**(50).** Sea $p$ impar, $p^2>M$, una clase completa de tamaño $k$ y todas las demás de tamaño $\le k'<k$. Si $2j\le k-k'$, al recolocar un sitio exterior en la clase completa se gana al menos $k-2j+1$ en el máximo de (49) y se pierde a lo sumo $k'-1$. El vector óptimo es único y toma todos sus sitios de esa clase. Hace falta todavía evaluar la suma de las elecciones con el mismo vector.

Los nodos $x=c+pt$, $0\le t\le k-1$, tienen producto de distancias **con signo** a la propia clase
$$
 p^{k-1}(-1)^{k-1-t}t!(k-1-t)!.
$$
Los factores externos son unidades constantes módulo $p$. Por alternancia la masa es un signo común por $h(x)/F'_A(x)$, y $h(x)=(-1)^{c+t}$. Al multiplicarla por $p^{k-1}$ queda por tanto una unidad común por $\binom{k-1}{t}$ módulo $p$. El Vandermonde interno al cuadrado extrae $p^{j(j-1)}$. Queda en $p^{j(k-j)}H_j$, salvo una unidad, el determinante de los momentos de las masas binomiales en $t$.

Con $l=k-1$, los coeficientes $P_i(t)=[Z^i] (1+Z)^t(1-Z)^{l-t}$ tienen término principal $2^it^i/i!$ al escribir el generador como $(1-Z)^l(1+2Z/(1-Z))^t$. El producto de los generadores en $Z,W$ sumado con pesos $\binom lt$ da $2^l(1+ZW)^l$ por el binomio. Las normas cuadradas son $2^l\binom li$ y las entradas cruzadas se anulan. Volviendo a monomios, el determinante es
$$
 \prod_{i=0}^{j-1} 2^l\binom li (i!/2^i)^2,
$$
unidad para $l<p$. Se obtiene $v_pH_j=-j(k-j)$ y, tomando la segunda diferencia cuando $2j+2\le k-k'$, $v_p\beta_j=2$. Con varios restos seleccionados y un vector óptimo único, las diferencias entre restos aportan unidades fijas y la suma factoriza de la misma forma si cada resto seleccionado está completo. Ordenar las ganancias $k_r-1,k_r-3,\ldots,1-k_r$ respeta las precedencias de cada clase. Un corte sin empate garantiza unicidad.

**(51) y alcance del §9.** Para $\mathcal Q$ como en (51), $k-k'\ge\delta M/p-1$. Como $b<1$, $M/p$ tiende uniformemente a infinito y todos los $1\le j\le\lfloor\delta M/(4p)\rfloor$ satisfacen el requisito para $\beta_j$. Cada primo aporta $2\log p$ a cada numerador reducido en ese prefijo. La suma de los pisos cuesta $O(\vartheta(M^b))$ y al pasar a los denominadores se pierde a lo sumo $2n\log M$ por (48). Resulta (51) para $n=o(M)$. La disyunción final se lee en cada tamaño, separando las dos partes del peso $\log p/p$. El producto sugerido en §9 es efectivamente
$$
 \prod_{j=J}^{2J-1}\beta_j=\frac{H_{2J}H_{J-1}}{H_{2J-1}H_J}.
$$
Su valuación es $2J$ si todo el bloque está en el prefijo de (50). La cota real superior de su logaritmo no da por sí sola el coste de su denominador reducido.

## Anexo A. Una segunda prueba de la cota agregada

**Ampliación del lector, separada del dictamen.** Para cualquier conjunto alternante no vacío $A$ con $n=|A|$, escribo $D=D(A,h)$ para el multiplicador ordinario. Para todo primo $p$, incluso si $p^2\le M$, se tiene
$$
 v_p D=\max\left(\{0\}\cup
      \left\{-\frac{v_pH_j}{j}:1\le j\le\lfloor n/2\rfloor\right\}\right),
 \qquad
 D^2\ \bigm|\ \prod_{i=1}^{n-1}\operatorname{num}(\beta_i).
 \tag{R1}
$$
Los numeradores son los de las fracciones reducidas positivas. Equivale en la primera identidad a que $D$ sea el menor entero positivo que hace enteros todos los $D^jH_j$ para esos $j$.

**Prueba.** Sean $\mu_i=\sum_{x\in A}x^i/|F'_A(x)|$ los momentos y $H_h$ el interpolante ordinario de grado $<n$. Por la alternancia, $\mu_i$ es, salvo un signo común, el coeficiente de grado $n-1$ del resto de $X^i H_h$ módulo $F_A$. Fijo $e=v_p D$. Se tiene $p^e H_h\in\mathbb Z_{(p)}[X]$ por división mónica, luego $p^e\mu_i$ es localmente entero para todo $i$ y $v_pH_j\ge-je$ para todo $0\le j\le n$.

Si $e>0$, la reducción de $p^e H_h$ es no nula por minimalidad. Si tiene grado $n-j$, entonces $p^e\mu_i$ se anula módulo $p$ para $0\le i<j-1$ y es unidad para $i=j-1$. En la matriz de orden $j$ con entradas $p^e\mu_{r+s}$ hay ceros antes de la antidiagonal y unidades en ella. Su determinante es unidad, luego $v_pH_j=-je$. Como $H_{n-j}=H_j$, la cota anterior para $n-j$ obliga a $j\le n-j$. Esto prueba la primera fórmula, también para $e=0$ por la cota de integridad.

Para ese mismo $j$, ahora posiblemente distinto en cada primo, la simetría da
$$
 \prod_{i=j}^{n-j}\beta_i
   = \left(\frac{H_{j-1}}{H_j}\right)^2,\qquad
 v_p\!\left(\prod_{i=j}^{n-j}\beta_i\right)
   \ge 2\big(-(j-1)e+je\big)=2e .
 \tag{R2}
$$
El numerador reducido de un producto divide el producto de los numeradores. Como valen todas las restricciones primo a primo, se deduce la divisibilidad global de (R1). Para $n=1$ ambos productos relevantes son vacíos y $D=1$.

**Consecuencia.** De (48) y (R1),
$$
 \sum_{i=1}^{n-1}\log\operatorname{den}(\beta_i)
   \ge 2\log D + 2\log H_1
   \ge 2\log D -2(n-1)\log M ,
$$
pues $H_1\ge M^{-(n-1)}$. Si $\mathcal Q$ es **cualquier** subconjunto de primos impares de la franja para los que $A$ contiene una clase completa, el argumento de §2.1 para el dato ordinario da $e\ge\lfloor M/p\rfloor-1$. Se sigue
$$
 \sum_{i=1}^{n-1}\log\operatorname{den}(\beta_i)
 \ge 2M\sum_{p\in\mathcal Q}\frac{\log p}{p}
       -4\vartheta(M^b)-2(n-1)\log M .
 \tag{R3}
$$
Para $n=o(M)$ esto implica (51) con coeficiente dos y sin separar las dos clases más grandes. Para cada $p\in\mathcal Q$, si el máximo de las ocupaciones es $k$, alguna clase de tamaño $k$ está completa, ya que las longitudes del intervalo difieren a lo sumo en una unidad. Entonces $e=k-1$ por (3) y la cota de los signos. Cuando $e>0$, (33) asegura además que el índice $j$ de (R2) es a lo sumo el número de clases de tamaño $k$.

**Por qué sigue haciendo falta la separación en (50).** En $M=11$, $p=5$ y $A=\{1,2,3,6,7,10\}$ los saltos son impares. Las clases de 1 y 2 empatan con dos sitios cada una. A la primera le falta el 11 y la segunda está completa. Se tiene
$$
 \mu_0=4/189,\qquad \mu_1=74/945,\qquad
 (v_5H_j)_{j=0}^6=(0,0,-2,-2,-2,0,0).
$$
La predicción $v_5H_1=-1$ que se obtendría ignorando el empate falla. En cambio $j=2$ da el exponente ordinario uno y el producto central $\beta_2\beta_3\beta_4=(75/7)^2$ tiene valuación cuatro. (R2) admite un índice inicial que depende del primo. No da el control simultáneo en intervalos de índices prefijados que se busca en §9 del autor.

## 7. Reproducción del §9, límites y relevo

En la referencia local `main` en `99f3634b272d94bcef4a02480cf4840e3e072879`, versiones 161/15/336, seguían idénticos los cuatro paquetes, el dictamen de B-357 y el obstáculo. La versión 161 incorpora el alcance de B-358 y no modifica las premisas usadas aquí. La copia de revisión permanece en la referencia del encabezado.

**Reproducción.** Con Python 3.12.14 ejecuté desde la raíz de la copia
~~~sh
TMPDIR="$PWD" PYTHONDONTWRITEBYTECODE=1 python3 -B research/comprobar.py --kit paridad_simultanea denominadores_intervalos union_escalas umbral_filas
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~
El registro reprodujo los cuatro recibos y sus cuatro controles adversarios. Ejecuté también estas cuatro modalidades por programa, limitando cada hijo mediante `subprocess.run` con `timeout=7` y `resource.RLIMIT_AS` de 2 000 000 000 bytes. El siguiente bucle permite repetir las mismas ejecuciones en Linux.
~~~sh
for f in research/packets/{paridad_simultanea,denominadores_intervalos,union_escalas,umbral_filas}/verificar.py research/reviews/{lectura_divisor357,lectura_criba339,lectura_septima,lectura_paridad360}/control.py
do
  for opt in '' -O
  do
    timeout 7s prlimit --as=2000000000 python3 -B $opt "$f" || exit 1
    timeout 7s prlimit --as=2000000000 python3 -B $opt "$f" --self-test
    test "$?" -eq 10 || exit 1
  done
done
~~~
Todas las salidas positivas dieron código 0 y comenzaron por `CONTROL_OK`. Las negativas dieron código 10 y comenzaron por `VIOLATION:`. Se cotejaron los bytes de ambas modalidades con y sin optimización, sin diferencias ni salida de error. El programa de B-360 reproduce los recuentos del autor y sus siete fallos deliberados. Los SHA-256 de sus salidas son `aae19e10b6573205fc7d5d5ef04acb8fa52a3f8ff5a2bbf7efca8492f6f047ee` y `bcd064f72a1ab565944f4d2ff7a31589a699c611a4afc44b5b180550b7950725` respectivamente.

| Control previo | SHA-256 de la fuente | Prefijo SHA-256 de la salida positiva |
|---|---|---|
| [B-357](../../packets/denominadores_intervalos/verificar.py) | `2bb8a669247e71b851d1bc43d952b2ae706c59f7d5981254dd4ed7bef6ecf7e0` | `7a90c9932d89c979` |
| [Lector de B-357](../lectura_divisor357/control.py) | `b1cf35be695c8c600391567150337ff7f1229292ad58c72124610874c4c2c576` | `f59f87d3d126d27b` |
| [B-339](../../packets/union_escalas/verificar.py) | `6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793` | `6ac669925184ec61` |
| [Lector de B-339](../lectura_criba339/control.py) | `edabeab5a749a094a9eea8be5c65ae343e961cfd7a4c6a2507189f927d753d61` | `ffe33766e0347eeb` |
| [B-336](../../packets/umbral_filas/verificar.py) | `9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692` | `5e9399b39b74ef81` |
| [Lector de B-336](../lectura_septima/control.py) | `69f7bf08aa6ada8b833090eb0f47c9dbb92303b1abcc6ec6daf03de175bd4f86` | `53158865d07588b3` |

**[Control propio](control.py).** SHA-256 `90a4bb0f2e7a0cd7af80048500d61ac9d35a6c7c624e745934a578738d83d170`. Usa solo aritmética exacta y la biblioteca estándar, sin importar otros programas ni depender de comprobaciones desactivables. En la serie individual tardó 1,796 y 2,348 segundos en las positivas y 0,049 y 0,167 en las negativas. El máximo de memoria residente de los hijos fue 16 012 KiB. Las dos salidas tienen SHA-256 `4100134bf3a51ba593d78766f2c6a378c972620a1f567d031c739dfb2135b38b` y `bb954f8147bd21cf52e89b421493d81307ab35f05d7988d08b6103ec0c17f32d`.
~~~text
CONTROL_OK (2295, 6386, 98, 40) (1, 1) [(8, 7, 11, 10, 3), (23, 6, 74, 70, 60), (129, 1, 346, 327, 346)] (1386, 2088) [(17, 5, 5, 2), (41, 2, 2, 1)] (576, 246, 10580, 32, 1130) (2872, 472, 123, 4920, 162, 19, 1) 3522 (375, 814, 252, 26, 753, [0, -12, -22, -30, -36, -40, -42])
VIOLATION: multiplicidades de (4), modificación de (42), polo de (43), divisibilidad del anexo, clase separada de (50)
~~~

* Para $1\le M\le8$ se recorren todos los conjuntos y grados admisibles, incluidas las familias vacías. Euclides por columnas obtiene una base y el denominador de la solución triangular da el coste del dato. Se comparan con los dos máximos comunes divisores de las ampliaciones en $I$. Hay 2 295 elecciones de tamaño, conjunto y grado, 6 386 contrastes con primo sobre la raíz, 98 errores máximos positivos de truncación y 40 casos donde el coste común excede al de los signos.
* La ventana de §3.2 devuelve las dos holguras mínimas garantizadas. Se contrastan (8) con cada indicador y los signos, y el denominador binomial del interpolante elegido para (15). Se dan el tamaño, el número de intentos y las longitudes binarias de $|N|,|H|,T$, con semilla 271. La verificación de la criba incluye el coeficiente principal, 1 386 frecuencias y 2 088 pares de inversos. Para la muestra de (30) en $M=89$ el interpolante es único en el grado permitido, de modo que se puede calcular $D_m$ por sus valores en $-m,\ldots,0$. Se obtienen las dos correcciones de B-360.
* Con datos enteros de semilla 688, se cuentan 576 ensayos locales, 246 detecciones del primer momento y 10 580 adiciones con primo. Se distinguen 32 restos de defecto con $k<e$ y 1 130 adiciones de coste superior a $e$ antes de multiplicar por $m!$. En (41) se ensayan 2 872 modificaciones, 472 con supresiones. Para 123 ternas $(p,U,V)$ se construye el numerador de (43) como polinomio y se calculan los órdenes de los polos antes y después por traslación. En 4 920 evaluaciones admisibles se ven 162 ceros. En 19 traslaciones difieren los dos órdenes del máximo. Una combinación de primo y conjunto de desplazamientos se descarta para la prueba de polos por colisión de residuos.
* Para todos los conjuntos no vacíos de $[1,11]$ se comprueba la inserción, con 3 522 pares libres válidos en total. En los 375 conjuntos alternantes se calculan todos los determinantes por complementos de Schur y por la suma sobre cortes. Se verifican 814 casos de vector único con las clases seleccionadas completas y se observan 252 desigualdades estrictas en (49). En 26 conjuntos el denominador de $H_1$ es menor que $D$. Hay 753 pruebas de (R1) y (R2) con $e>0$. La lista final corresponde a (50) con $M=157,p=13,k=13,k'=1$, e incluye el contraste de tres productos por bloques.
* La negativa reduce indebidamente el exponente en (4), cambia el signo en (42), borra el polo en (43), quita dos factores de $25$ en el ejemplo del anexo y aplica (50) a un empate como si fuera una clase aislada. Cada alteración debe dar su fallo específico.

`git diff --check` terminó sin incidencias. Comprobé también los espacios de los dos ficheros nuevos por separado. Tras espaciar el operador de extracción de coeficientes del §6 para evitar un falso enlace, el control público informó `3172 archivos, 531 módulos, 332 lemas y objetivos, 220 investigaciones y 4 reservas. Control local OK.` Estas pruebas finitas complementan el dictamen escrito. No se ejecutó Lean ni se modificó el estado.

**Primer paso siguiente.** Una vez revisado aparte el anexo, fijaría $a=7/12$, $b=59/100$, $\lambda=1/2$ y $T=\lceil M^{9/50}\rceil$. En un conjunto alternante con clases completas, (R2) fuerza que el numerador de $H_{j-1}/H_j$ cobre al menos $e_p$ en algún $j$. Para los primos con $j>T$ se cumple $j_p=j-1\ge T$ en (33) y $e_p>q_p$ eventualmente. Se pierde en total $O(d)$ en peso de exponentes por la misma suma recortada de (22) usada en (32) con $\theta=0$. Estudiaría el mínimo común múltiplo de los numeradores reducidos de esos cocientes hasta $T$, restringido a la franja. Un ahorro fijo frente a $(b-a)M\log M$ para todos los alternantes pequeños excluiría las uniones escasas. Primero mediría los factores adicionales que proceden de una cancelación en el menor anterior, como en $75/7$ en el empate de 5. Pueden inflar la cota aun si no aumentan el coste de interpolación. No se ha probado ese ahorro ni se han resuelto las dos preguntas del #688.
