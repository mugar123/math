# B-357 · Dictamen sobre el divisor fijo y los dos datos de interpolación

**Dictamen favorable como prueba escrita a los §§1–8 y (1)–(24) en sus dominios.** Tanto los signos como el escalón, por separado, dan la equivalencia (4). Para el grado acotado, (12) calcula el multiplicador común. Un dato particular puede costar menos aun en un primo impar. (11) es una condición necesaria por clase. En §3 se exhibe un caso que satisface todas sus desigualdades sin admitir la interpolación solicitada.

**Efecto en Erdős 688.** Para $1/(e-1)<a<b\le1$ basta cualquiera de las cuatro condiciones de (4). Sigue sin demostrarse su cumplimiento. La cota incondicional en (21) llega a $1/2$ en la escala del divisor fijo. (24) requiere superar $1/(e-1)=0{,}5819767\ldots$. La cota general del exponente permanece en $1/e$ y las dos preguntas siguen abiertas. Los cálculos de esta revisión son finitos. La revisión se hizo sin Lean.

## 1. Objeto de la lectura

Codex, revisión independiente `lectura_divisor357`, lote 264, 28 de diciembre de 2026 UTC. Base de reserva `1f894423ab06392107922e9d2b097265dc45925e`, rama `r20/lectura_divisor357` en `64a63f955628e2c00f3a6dcb5c18c1d94eb2443b`, versiones **155/15/327** de estado, prioridad y catálogo. El único cambio de la base a la copia afecta al catálogo. Sin remoto. La producción de Codex `denominadores_intervalos`, lote 260, tuvo base `099f3628442beca7b3d7e95949781f6a77bf396a`, copia `c0a18163544500f862faf2104e189800e3854916` y versiones 154/15/323. Los dos archivos de autor coinciden con la integración `f00a7cf34f3c86d08b0399fa5515d759791d3484`.

| Fuente cotejada | SHA-256 |
|---|---|
| [B-357, informe](../../packets/denominadores_intervalos/informe.md) | `c83717b55378949d32e950fcdc3dd10bb53f79add72902515574e20a52208d3c` |
| [B-357, verificador](../../packets/denominadores_intervalos/verificar.py) | `2bb8a669247e71b851d1bc43d952b2ae706c59f7d5981254dd4ed7bef6ecf7e0` |
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-336, informe](../../packets/umbral_filas/informe.md) | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| [B-336, alcance](../../packets/umbral_filas/alcance.md) | `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |
| [B-336, verificador](../../packets/umbral_filas/verificar.py) | `9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692` |
| [B-339, informe](../../packets/union_escalas/informe.md) | `6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7` |
| [B-339, alcance](../../packets/union_escalas/alcance.md) | `e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5` |
| [B-339, verificador](../../packets/union_escalas/verificar.py) | `6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793` |

Comprobé [estado](../../../docs/STATE.md), [ficha, reservas y relevos](../../../docs/research/priority-state.json), [diario](../../journal.md), tabla de intentos y [ronda 31](../../../RONDA_31.md). Al cotejar `main` en `6a7fc1deb65b76b4be7e9dbd338039a20bc84cc0`, versiones 157/15/327, seguían idénticas las fuentes de la tabla. B-336 §1 aporta el recuento por filas y las sumas sobre primos. B-339 §§5–6 explica el límite de la comparación por frecuencias para listas de muchos restos distintos. Ninguna conclusión sobre esas listas se aplica aquí a un resto único.

**Pregunta sometida a prueba.** ¿Detecta cada dato de (1) la positividad de la densidad mínima de unión? Primero intenté falsar (11) borrando extremos y sitios interiores cuando la longitud llega a $p$, y (12) contrastando el exponente predicho con el índice de una red de evaluaciones enteras. El criterio de cierre fue aislar el primer fallo con un caso discriminante o reconstruir ambas direcciones, los errores uniformes y el traslado al #688. El anexo A recoge comprobaciones adicionales del lector que requieren revisión separada para su uso como resultados nuevos.

## 2. El intervalo, el divisor fijo y los multiplicadores

Sea $M$ entero positivo, $I=[1,M]\cap\mathbb Z$, $S\subseteq I$, $d=|S|$, $T=I\setminus S$ y $F_T=\prod_{t\in T}(X-t)$. Escribo $N(T)$ para el máximo común divisor positivo de sus valores en **todos** los enteros. Sean $1/2<a<b\le1$ fijos y $\mathcal P$ los primos de $(M^a,M^b]$. En cada tamaño se escoge libremente una clase por primo. $M f_M$ es el mínimo número de sitios de la unión. Las afirmaciones logarítmicas usan $M\ge2$ y logaritmos naturales.

Para cada $p$ y resto $r$, sean $L_r,k_r$ las poblaciones de $I,S$, respectivamente, $g_p=\min_r(L_r-k_r)$ y $K=\lfloor M/p\rfloor$. Hay al menos una clase de tamaño $K$ y todas miden $K$ o $K+1$. Cada evaluación de $F_T$ contiene al menos $g_p$ factores divisibles por $p$. Si $p^2>M$, una clase minimizante contiene $g_p\le K<p$ elementos de $T$. Un levantamiento módulo $p^2$ los evita todos. Evaluar en él da exactamente $g_p$, probando (5) primo a primo. En el borde $M=9,p=3,S=\varnothing$ sale $v_3(9!)=4>3$.

Para cada $S$, completando una clase minimizante de cada primo se obtiene una unión de tamaño a lo sumo $d+\sum_{\mathcal P}g_p$. La cuenta por suma sigue siendo superior cuando coinciden sitios. Toda unión óptima tomada como $S$ anula los $g_p$. Esto prueba (2) con $\Omega$ contando las potencias con multiplicidad. El argumento incluye la familia vacía.

Para $t=|T|$, Newton en cualquier origen entero comunica, por transformaciones triangulares enteras de diagonal uno, la lista de $t+1$ valores consecutivos con las primeras $t+1$ diferencias. Los binomiales toman valores enteros también en argumentos negativos. Por tanto el máximo común divisor de la lista divide a todos los valores y a la diferencia de orden $t$, que es $t!$. Si $S\ne\varnothing$, $I$ tiene longitud suficiente y los valores no nulos, en módulo, son $(x-1)!(M-x)!/V_x$ para $x\in S$, donde $V_x=\prod_{y\in S\setminus\{x\}}|x-y|$. Esto prueba (6) y (7). Para $S=\varnothing$ se usa $F_I(X)=M!\binom{X-1}{M}$. Para $T=\varnothing$ se obtiene $N=1$.

Denoto por $D(S,h)$ el mínimo multiplicador positivo de un dato entero $h$ en $S$ para interpolar en $\mathbb Z[X]$. Los multiplicadores con signo y cero forman un ideal. La función que vale uno en $x$ y cero en los demás necesita un múltiplo de $V_x$, pues se pueden sacar sucesivamente los factores mónicos $X-y$ en $\mathbb Z[X]$. Su producto con el signo adecuado alcanza $V_x$. Resulta que el multiplicador común es $B(S)=\operatorname{mcm}_x V_x$ y $D(S,h)\mid B(S)\mid(M-1)!$. La reducción módulo el mónico $F_S$ conserva la integridad y los valores. Para $p^2>M$ las distancias no nulas nunca son múltiplos de $p^2$, lo que da (8). En el conjunto vacío todos los multiplicadores mínimos valen uno.

En (9) se toma el indicador de $S_1$ en la partición $S=S_0\sqcup S_1$. Si $A$ interpola $Dh$, entonces $A$ es múltiplo de $F_{S_0}$ y $D-A$ de $F_{S_1}$. Recíprocamente, de una descomposición de $D$ en esa suma de ideales se toma el sumando que se anula en $S_0$. También vale si una parte es vacía. Para los signos $(-1)^x=2\,1_{2\mid x}-1$, sumar una constante entera no cambia el ideal y multiplicar por dos conserva las valuaciones en los primos impares. En $M=3,S=\{1,3\}$ se tiene $D(S,(-1)^x)=1$ y $D(S,1_{2x>M})=2$.

## 3. Necesidad local en (11) y alcance de (3)

Tomo $p$ impar, $p^2>M$ y una clase $c+pt$ de longitud $1\le L\le p$ con $1\le c\le p$. Sea $U\subseteq[0,L-1]$ el conjunto de índices presentes y $g=L-|U|$. Trabajo en $R=\mathbb Z_{(p)}$. Si $U$ es vacío la cota es trivial. En otro caso el interpolante $H(Y)=\sum_i h_iY^i$ de grado $<|U|$ de los datos $h(c+pt)$ en $U$ pertenece a $R[Y]$, porque las diferencias de índices son unidades.

**Una prueba por división mónica.** Si $A=Dh$ sobre $S$ y $p^jA\in R[X]$ con $D>0$ entero, $j\ge0$ entero, reduzco $p^jA$ módulo $\prod_{t\in U}(X-c-pt)$ en $R[X]$. Sustituir $X=c+pY$ en el resto da exactamente $p^j D H(Y)$ por unicidad. El coeficiente de $Y^i$ es divisible por $p^i$. Por tanto
$$
 v_p(D)+j\ \ge\ e_r:=\max\big(\{0\}\cup\{i-v_p(h_i): h_i\ne0\}\big).
$$
En particular, $v_p(D)+j$ acota el grado de $Q=\overline H$ si $Q\ne0$. Esta necesidad algebraica también vale para $p=2$. Esta vía evita dividir un polinomio de grado alto por una potencia de $p$ antes de saber qué coeficientes la admiten. En la prueba del autor, si $s=v_p(D)+j<L-1-2g$, hay más de $s$ índices presentes. La matriz de $s+1$ de ellos es invertible sobre $R$. Al truncar después de grado $s$ el error es divisible por $p^{s+1}$, luego los coeficientes truncados se pueden dividir por $p^s$. También queda justificada esa reducción.

Quedan por lo menos $L-1-2g$ pares consecutivos internos a $U$. Para los signos, $Q(Y+1)+Q(Y)$ se anula en sus comienzos. Tiene el grado de $Q$ pues se duplica su coeficiente principal. Para el escalón, cada mitad de $I$ contiene al menos $\lfloor L/2\rfloor$ sitios de la clase original. En efecto, si la primera contiene $k+1$, entonces $c+2kp\le M-c$. Si la segunda contiene $k+1$, tras la reflexión $x\mapsto M+1-x$ el nuevo representante $c'$ cumple $c'+2kp\le M+1-c'\le M$. En ambos casos $L\ge2k+1$. Cuando $L-1-2g>0$ queda un sitio en cada mitad. Así $Q$ es no constante y $\deg Q<p$. La diferencia $Q(Y+1)-Q(Y)$ tiene grado $\deg Q-1$ y al menos $L-2-2g$ raíces, descontando a lo sumo una transición. Se obtiene (11) y, con $j=0$, (10). Cuando el lado derecho es no positivo basta la no negatividad.

El coste de dos por borrado es real incluso con cota positiva. Para $M=21,p=5,c=1,L=5$ los signos en $S=\{1,6,16,21\}$ tienen interpolante $-1+2Y(4-Y)/3$. El escalón en $S=\{1,6,11,21\}$ tiene interpolante $Y(Y-1)/2-5Y(Y-1)(Y-2)/24$. En ambos casos $e_r=2=L-1-2g$ con $g=1$. Sustituir $Y=(X-1)/5$ y despejar los denominadores alcanza esa valuación. En cambio, que se cumpla la desigualdad numérica de (11) no garantiza la interpolación. Con $M=8,p=3,S=\{1,4\}$ todas las cotas por clase admiten cero, pero los signos exigen $v_3(D)\ge1$ por la pendiente $2/3$.

Para todo $S$ se tiene $v_p(D)\le K-g_p$, por $k_r\le L_r-g_p$ y (8). Por tanto $(K-1-v_p(D))_+\ge g_p-1$. En una unión óptima hay una clase completa por primo y (10) anula el sumando. Si $p=2$ y $M<4$, se anula por $K\le1$. Así el mínimo de (3) pertenece a $[M f_M-|\mathcal P|,M f_M]$. Con un solo primo la pérdida de una unidad se alcanza ya tomando $S=\varnothing$, pues la unión mínima mide $K$.

## 4. Grado acotado y paso de lo local a lo global

Fijo $0\le m<M$ entero, $d\le m+1$ y un primo $p$ cualquiera con $p^2>M$, incluido el 2 si corresponde. Mantengo $R=\mathbb Z_{(p)}$. En esta sección los polinomios tienen coeficientes racionales y deben tomar valores enteros en **todo** $\mathbb Z$. Sus multiplicadores mínimos para $h$ y para todos los datos son $D_m(S,h)$ y $B_m(S)$. Existen por los interpolantes ordinarios de grado $<d$ cuando $d>0$. Para $d=0$ la fórmula (12) da cero como exponente, de acuerdo con la convención.

### 4.1. Ideales y necesidad

Por Newton, en grado $\le m$ la base $\binom Xj$, $0\le j\le m$, identifica la condición de valores en $\mathbb Z$ con coeficientes en $\mathbb Z$ en esa base. Lo mismo vale para valores en $R$ y coeficientes en $R$. Un testigo local que interpola $u h$ con $u\in R$ pasa a uno global multiplicando por un entero primo con $p$ que despeje a la vez los coeficientes binomiales y $u$. La valuación queda intacta. Toda solución global es local. Por tanto el exponente del generador del ideal de multiplicadores de cada dato coincide con el mínimo local. Es válido elegir testigos distintos por primo. Para todos los datos se intersectan los ideales de los indicadores unitarios, puesto que basta sumar las soluciones de esos indicadores, con los coeficientes del dato. El generador de la intersección es su mínimo común múltiplo.

Sea $x\in S$, de resto $r_0$, $k=k_{r_0}$ y $W=F_{S\setminus\{x\}}$. Cualquier solución local $A$ nula en los demás nodos y no nula en $x$ se escribe $p^{-\alpha}WH$ con $\alpha\in\mathbb Z$ y $H\in R[X]$ de reducción no nula. Como $W$ es mónico, $WH$ sigue siendo no nulo al reducir como polinomio. De $p^2>M$ y la base binomial se sigue que $p^{\lfloor m/p\rfloor}A\in R[X]$, así que $\alpha\le\lfloor m/p\rfloor<p$.

Si $\alpha>0$, escribo $(WH)(r+Y)=\sum_i b_iY^i$. Al evaluar en $Y=pt$ para $0\le t<\alpha$, todos los valores son cero módulo $p^\alpha$ y se pueden suprimir los términos $i\ge\alpha$. La matriz en los índices $t$ tiene determinante unidad. Por tanto $p^ib_i\in p^\alpha R$ para $i<\alpha$. Se obtiene multiplicidad al menos $\alpha$ en cada resto de la reducción de $WH$. Además $W$ fuerza multiplicidad $k_r-1_{r=r_0}$. Como los factores de restos distintos son coprimos,
$$
 \sum_r\max\{k_r-1_{r=r_0},\alpha\}\le m .
$$
Para $\alpha\le0$ esto es $d-1\le m$. Es precisamente (13).

Sea $h_*$ el máximo entero $j\ge0$ con $\sum_r\max(k_r,j)\le m+1$. Al sustituir $\alpha$ por $j=\min(k-1,\max(0,\alpha))$ en (13), la suma sigue siendo admisible, también si se sube de un valor negativo a cero. La suma pasa a ser $\sum_r\max(k_r,j)-1$, luego $j\le h_*$. De $v_p(W(x))=k-1$, $H(x)\in R$ y $A(x)\in R$ se deduce $v_p(A(x))\ge(k-1-h_*)_+$, incluso si $\alpha>k-1$.

### 4.2. Suficiencia

Con $\alpha=\min(h_*,k-1)$ formo
$$
 A(X)=p^{-\alpha}W(X)\prod_{r\ne r_0}(X-r)^{(\alpha-k_r)_+}.
$$
Su grado es $\sum_r\max(k_r,\alpha)-1\le m$. Al evaluar el numerador en cualquier entero hay al menos $\alpha$ factores divisibles por $p$ en su clase. Al evaluar en $x$ todos los factores añadidos son unidades. Así $A$ ya toma valores enteros globalmente y $v_p(A(x))=k-1-\alpha$. El máximo de estas valuaciones mínimas por nodo da (12). El encaje
$$
 \left\lfloor\frac{m+1-d}{p}\right\rfloor\le h_*
 \le \left\lfloor\frac{m+1}{p}\right\rfloor
$$
sigue comparando la suma definitoria con $pj$ y con $d+pj$. Si $h_*>\lfloor m/p\rfloor$, necesariamente $p h_*=m+1$ y todos los $k_r\le h_*$. La valuación de (12) ya es cero. En los denominadores de los binomiales sigue rigiendo $\lfloor m/p\rfloor$. El coeficiente principal $1/m!$ de $\binom Xm$ ya requiere esa potencia de $p$.

### 4.3. Segundo cálculo por menores enteros

Esta es la vía de mi [control](control.py). Escribo $R_m(x)=(\binom x0,\ldots,\binom xm)$ y $E$ para la matriz de esas filas en $S$. La imagen $E\mathbb Z^{m+1}$ tiene rango $d$ por interpolación racional. Su índice $J_m(S)$ en $\mathbb Z^S$ es el máximo común divisor de los menores de orden $d$. En efecto, por operaciones enteras invertibles de columnas se puede dejar una matriz triangular de rango completo y columnas cero, reduciendo sucesivamente cada fila por Euclides en las columnas aún libres. Las operaciones preservan el ideal de menores y la imagen. El producto absoluto de la diagonal da tanto el índice como el máximo común divisor. El índice de la imagen al añadir una columna $h$ será $J_m(S,h)$. La imagen ampliada, módulo la inicial, es cíclica generada por $h$, de donde
$$
 D_m(S,h)=J_m(S)/J_m(S,h).
$$
Para un indicador unitario en $x$ el denominador de este cociente es $J_m(S\setminus\{x\})$, por proyección fuera de $x$.

Las filas en $m+1$ enteros consecutivos forman una base de $\mathbb Z^{m+1}$, pues para $|U|=m+1$ el determinante con nodos en orden creciente es
$$
 V_m(U)=\frac{\prod_{u<v,\ u,v\in U}(v-u)}{\prod_{j=0}^m j!},
$$
que vale uno en ese tramo. Completar las filas de $E$ con elementos de esa base y tomar el máximo común divisor de los determinantes da $J_m(S)$. Basta la multilinealidad en las filas añadidas, pues completando con vectores coordenados se obtienen todos los menores. Se puede usar también cualquier entero como nodo adicional. Para $J_m(S,h)$ se incorpora al máximo común divisor inicial, por expansión de la última columna, la lista de enteros
$$
 \sum_{x\in S}(-1)^{|\{u\in U:u<x\}|}\,h(x)\,V_m(U\setminus\{x\}),
 \qquad U\supset S,\quad |U|=m+2 .
$$
Los nodos adicionales llevan valor cero. Si al completar se repite un nodo de $S$, el determinante es cero o múltiplo de $J_m(S)$ por sustracción de filas. Por eso se pueden omitir las repeticiones. La lista vacía deja intacto el índice inicial.

Se recupera (12) por esta segunda vía. Para una ampliación a $m+1$ nodos y poblaciones finales $n_r\ge k_r$, el coste en el numerador de $V_m$ es al menos $\sum_r\binom{n_r}{2}$. Se alcanza repartiendo los nuevos nodos sin repetir levantamientos módulo $p^2$ en cada clase. Para minimizarlo se elevan los $k_r$ hasta $\max(k_r,h_*)$ y se reparte el resto de uno en uno en clases distintas de altura $h_*$. Quedan suficientes clases por maximalidad de $h_*$. La regla es óptima porque el incremento al pasar de $n$ a $n+1$ es $n$, creciente. Además $h_*\le p-1$ y $k_r\le p$, así que se pueden hacer los levantamientos.

Al suprimir $x$ del conjunto de nodos obligatorios, si $k\le h_*$ se conserva el mismo mínimo. Si $k>h_*$ se libera un nodo de coste $k-1$, que se puede recolocar con coste $h_*$. Para verificar la optimalidad en ambos casos basta restar $h_*\sum n_r$, constante. Cada función $\binom n2-h_* n$ alcanza su mínimo en $h_*,h_*+1$ y luego crece. Las ocupaciones descritas minimizan cada sumando bajo su nuevo límite inferior. Por tanto la disminución exacta del mínimo es $(k-1-h_*)_+$. El denominador de $V_m$ se cancela en el cociente de índices. Así se comprueba la necesidad y la suficiencia de (12) sin presuponer la forma del polinomio local.

## 5. Errores, equivalencia y traslado

**(15) y (16).** Para el extremo inferior se toma un resto que realiza $g_p$, con $L_r\ge K$, y se aplica (11) con $j=\lfloor m/p\rfloor$ a un testigo de $D_m$. Para el superior se usa $D_m\mid B_m$, $\max k_r\le K+1-g_p$ y la cota inferior de (14). Esto da
$$
 (K-1-2g_p-\lfloor m/p\rfloor)_+
 \le v_p(D_m)\le (K-g_p-\lfloor(m+1-d)/p\rfloor)_+ .
$$
Para coeficientes enteros se omiten los dos pisos ligados al grado. La aplicación del extremo inferior se hace para $p$ impar. El extremo superior también sirve para $B_m$. En $M=24,p=5,m=14,S=\{5,10,15,20\}$ el intervalo de (15) es $[1,2]$ y los menores confirman el extremo inferior para ambos datos. En $M=23,p=11,m=11,S=\{1,12,23\}$ sustituir el piso del extremo superior por $\lfloor m/p\rfloor$ daría uno. Los dos datos requieren exponente dos.

Con $m=\lfloor\lambda M\rfloor$, $0<\lambda<1$ fijo y $\mu=1-\lambda$, las desigualdades
$$
 K\ge M/p-1,\qquad
 \lfloor m/p\rfloor\le\lambda M/p,\qquad
 \lfloor(m+1-d)/p\rfloor\ge(\lambda M-d)/p-1
$$
dan el término $-2$ en el extremo inferior y $d/p+1$ en el superior de (16). En efecto $(z-2)_+\ge z_+-2$ y $(\mu u-g)_+\le\mu(u-g)$ para $0\le g\le u=M/p$. El factor $\mu$ delante de $g_p$ importa. Con $S=\varnothing$, $g_p=K$ y $K$ grande, restar $g_p$ sin ese factor daría una cota superior negativa. En la modalidad ordinaria se pone $\mu=1$ y se suprime $d/p$. El anexo A contrasta el tamaño de las demás correcciones.

**(17) y (18).** El producto de los primos de $(k,2k]$ divide $\binom{2k}{k}\le4^k$. Por suma diádica $\vartheta(x)=\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ se obtiene $\pi(x)\ll x/\log x$. En la suma de Legendre para $\log(\lfloor x\rfloor!)$ quitar las potencias superiores cuesta a lo sumo $x\sum_{j\ge2}\log j/(j(j-1))=O(x)$. Quitar los pisos del primer nivel cuesta a lo sumo $\vartheta(x)$. La comparación integral de la suma de logaritmos da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Sumando por partes contra $1/\log x$ en $(M^a,M^b]$ resulta $\log(b/a)+O_a(1/\log M)$ para la suma de recíprocos. Se conservan el extremo inferior estricto y el superior cerrado.

Para un entero positivo $z$ pongo $z_{\mathcal P}=\prod_{p\in\mathcal P}p^{v_p(z)}$. Escribo $\rho=d/M$, $H=\log D_{\mathcal P}/(M\log M)$ para el multiplicador de la modalidad elegida, $G=\sum_{\mathcal P}g_p\log p/(M\log M)$. Para $M$ grande los primos de la franja son impares. Por (2) y (5),
$$
 a(f_M-\rho)\le G=\frac{\log N(T)_{\mathcal P}}{M\log M}
 \le \frac bM\sum_{\mathcal P}g_p .
$$
Multiplicando (16) por $\log p$ y sumando, las constantes por primo cuestan $O(M)$ incluso con $b=1$. Se obtiene
$$
 \mu(b-a)-2G-O(1/\log M)\le H
 \le\mu(b-a)-\mu G+(b-a)\rho+O(1/\log M).
$$
Esto implica (18), con el término $(b-a)\rho$ prescindible para coeficientes enteros. Todos los errores son uniformes en $S$.

### Los dos sentidos de (4)

(A) exige $\liminf f_M>0$. En (B), (C) y (D) los cuantificadores son $\exists\epsilon,\eta>0$, $\exists M_0$, $\forall M\ge M_0$, $\forall S\subseteq I$ con $d\le\epsilon M$. Se pide $G\ge\eta$ en (B) y $H\le\mu(b-a)-\eta$ en (C) y (D), para $\mu=1$ y $\mu=1-\lambda$ respectivamente.

Si $\delta\in(0,\liminf f_M)$, eventualmente $f_M\ge\delta$. Se puede elegir $\epsilon>0$ menor que $\lambda$ y $\delta/2$, con $(\mu a+b-a)\epsilon<\mu a\delta/2$. Entonces (B) admite $\eta=a\delta/2$ y las cotas superiores de (C) o (D) admiten $\eta=\mu a\delta/4$ para $M$ grande. Se puede tomar el mínimo entre las elecciones de las dos modalidades. A la inversa, si $\liminf f_M=0$, en una sucesión de uniones óptimas se tiene $\rho=f_M\to0$, $g_p=0$ para todos los primos de la franja y $G=0$. En particular $N(T)_{\mathcal P}=1$ y $H\to\mu(b-a)$. Esto contradice cualquiera de (B), (C) o (D) con $\epsilon,\eta>0$ fijos. El argumento vale para **cada uno** de los datos de (1) y también con $B,B_m$, pues las cotas superiores ya se obtuvieron para los multiplicadores comunes. El grado exige $d\le m+1$, automático en la sucesión elegida. No se toma un límite con $\lambda\to1$.

### Traslado al problema original en (19)

Sea $\varepsilon_n$ el supremo de los cortes positivos que admiten una cobertura de $[1,n]$, con valor cero si no hay ninguno. Para $a>1/(e-1)$ se pueden elegir $u,v$ con $1/e<u<v<a/(1+a)$. En $[1,n]$ y corte fijo $0<c\le1/e$ se ordenan de mayor a menor los primos $n^c<p\le n$. Una fila con $n^u<p\le n^v$ tiene $M=1+\lfloor(n-x_0)/p\rfloor=n/p+O(1)$ sitios $x_0+(i-1)p$, con $1\le x_0\le p$. Uniformemente $M\ge n^{1-v}-1\to\infty$ y $M^a>p$ eventualmente por $a(1-v)>v$. Para cada primo auxiliar $M^a<q\le M^b\le n$ hay ya una clase elegida, que sobre los índices es $1+(a_q-x_0)p^{-1}\pmod q$. Se ocupan por tanto al menos $\delta M$ índices distintos si vale (A).

Cada acierto salvo el primero en un sitio se cuenta una vez al recorrer todas las filas y preguntar si el sitio ya tenía un acierto. Así se cuenta $W=\sum_x(D(x)-1)_+$, donde $D(x)$ es el grado en el problema original. La suma parcial por las filas anteriores da
$$
 W/n\ge\delta\log(v/u)-o(1),\qquad
 \#\mathrm{huecos}/n=1+W/n+\log c+o(1).
$$
La segunda igualdad usa la capacidad real $\sum_xD(x)=n\sum_{n^c<p\le n}1/p+O(\pi(n))$. En particular no se cobran cruces con multiplicidad dentro de una fila. Para cada $c>\exp(-1-\delta\log(v/u))$ hasta $1/e$ hay eventualmente huecos en toda elección. Aumentar el corte solo quita primos, de modo que $\varepsilon_n\le c$ eventualmente. Tomar el ínfimo de esos $c$ tras el límite superior prueba (19), sin suponer alcanzado el supremo finito. El caso $a=1/(e-1)$ no deja espacio para $u,v$ en este argumento.

## 6. El control de todos los primos

**(20).** Para $S\ne\varnothing$ se tiene $N(T)V_x\mid (M-1)!$ en cada nodo. Tomando el mínimo común múltiplo resulta $N(T)B(S)\mid(M-1)!$. En todo primo las dos valuaciones suman al menos $K-1$ porque son al menos $g_p$ y $\max_r(k_r-1)_+$, respectivamente, y en una clase minimizante $k_r\ge K-g_p$. El déficit respecto a $v_p(M!)$ está acotado por $1+\sum_{j\ge2}\lfloor M/p^j\rfloor$ y su coste logarítmico es $O(M)$ por (17). Para el conjunto vacío el producto vale $M!$.

Una forma más precisa de la divisibilidad es
$$
 \frac{M!}{N(T)B(S)}\ \Bigm|\ \operatorname{mcm}(1,\ldots,M).
$$
En efecto, para $S\ne\varnothing$ la fórmula (7) da
$$
 \frac{M!}{N(T)}
 =\operatorname{mcm}_{x\in S}\left(M\binom{M-1}{x-1}V_x\right).
$$
En $v_p\binom{M-1}{x-1}$ cada potencia $p^j\le M$ aporta a lo sumo uno por los pisos y aporta cero si $p^j\mid M$, pues $M-1\equiv-1\pmod{p^j}$. Por ende $M\binom{M-1}{x-1}$ divide al mínimo común múltiplo indicado. Cada $V_x$ divide $B(S)$, lo que prueba la divisibilidad. El orden lineal del error logarítmico es necesario incluso para un conjunto de un solo nodo central, donde el cociente es $M$ veces el binomial central de la fila $M-1$, al menos $2^{M-1}$.

**(22) y (21).** Para $G(\theta)=\sum_{x\in I}(1_S(x)-\rho)e^{2\pi i x\theta}$, la frecuencia cero es nula. La ortogonalidad módulo $p$ da exactamente
$$
 \sum_{h=1}^{p-1}|G(h/p)|^2=p\sum_r(k_r-\rho L_r)^2 .
$$
En el círculo, las fracciones reducidas de denominadores primos $\le\sqrt M$ están separadas por $1/M$ o más, también en el paso por cero. En los arcos de longitud $1/M$ centrados en ellas se acota el valor central de $|G|^2$ por la media más la variación. Al sumar, la integral total de la derivada en valor absoluto es a lo sumo $2\|G\|_2\|G'\|_2\le4\pi M\|G\|_2^2$. Por Parseval $\|G\|_2^2=d(1-\rho)$, así que se obtiene (22) incluso con ese factor adicional $1-\rho$ a la derecha.

La contribución de $\rho L_r$ a $\sum_{p\le\sqrt M}\max_r k_r\log p$ es $O(\rho M\log M)$. En la discrepancia se aplica Cauchy con $\sum_{p\le\sqrt M}(\log p)^2/p=O(\log^2 M)$ y (22), dando $O(\sqrt\rho M\log M)$. Por cada $p^j$ con $j\ge2$ y cada $x$, los demás nodos congruentes con $x$ son a lo sumo $\lfloor(x-1)/p^j\rfloor+\lfloor(M-x)/p^j\rfloor\le\lfloor M/p^j\rfloor$. El coste agregado es $O(M)$ aun maximizando por nodo. Para $p>\sqrt M$ basta (8) y la suma de $M\log p/p$ hasta $M$, que es $\tfrac12 M\log M+O(M)$. Así (21) se obtiene con error normalizado uniforme $O(\sqrt\rho+1/\log M)$ usando (20) para el divisor fijo.

**(23).** En los pequeños $B_m\mid B$. En los grandes el extremo superior de (16) para $B_m$ cobra $\mu M/p+d/p+1$ por primo a lo sumo. Utilizarlo para todos los $p>\sqrt M$ hasta $M$ es legítimo porque la prueba local solo usa $p^2>M$. La cuenta ponderada da $(\mu/2+O(\sqrt\rho+1/\log M))M\log M$. En una sucesión con $d=o(M)$ el grado es admisible eventualmente. El argumento de separación de (22) puede fallar en los grandes. Por ejemplo, para $M=10$ los centros $2/5$ y $3/7$ están a distancia $1/35<1/M$.

En (24) se considera
$$
 \gamma=\lim_{\epsilon\downarrow0}\liminf_{M\to\infty}
     \min_{|S|\le\epsilon M}\frac{\log N(I\setminus S)}{M\log M}.
$$
Para $\epsilon$ decreciente los mínimos en esta definición aumentan débilmente. Por (6) y (21) el límite exterior existe entre $1/2$ y $1$. Por (20) coincide con
$$
 1-\lim_{\epsilon\downarrow0}\limsup_{M\to\infty}
     \max_{|S|\le\epsilon M}\frac{\log B(S)}{M\log M}.
$$
Si $\gamma>1/(e-1)$, fijo $a$ estrictamente entre esos dos números y $b=1$. Existe un $\epsilon>0$ con mínimo normalizado de límite inferior estrictamente mayor que $a$. La contribución a $\log N(T)$ de $p\le M^a$ es a lo sumo $aM\log M+O(M)$ por $N(T)\mid M!$, (17) y las potencias superiores. Resulta (B) con margen fijo para todo conjunto de tamaño $\le\epsilon M$ y todo $M$ grande. Equivale a (A), así que vale (19). Esta deducción respeta el orden de los dos límites.

Para el coste global de un dato basta una cota superior uniforme estrictamente menor que $\mu(1-1/(e-1))$ en escala $M\log M$ sobre sucesiones con $d=o(M)$. Si se elige $a>1/(e-1)$ suficientemente próximo al umbral, la cota queda por debajo de $\mu(1-a)$. Una sucesión de uniones óptimas de densidad tendente a cero la contradice ya en la franja $(M^a,M]$ por (18). La condición con $\mu=1$ corresponde a coeficientes enteros. La de $0<\mu<1$ requiere $\lambda$ fijo.

## 7. Casos que distinguen las afirmaciones y atribución

* **Dos mitades.** Para el escalón, toda constante no nula del ideal de (9) paga al menos $L-1$ factores $p$ si se incluye una clase completa de longitud $L$ de un primo impar con $p^2>M$. Si $L=1$ la cota es cero. En una hipotética sucesión de uniones de densidad tendente a cero, los dos costes logarítmicos de franja, divididos por $M\log M$, tienden a $b-a$ y $(1-\lambda)(b-a)$ por (18). El ahorro relativo $\lambda+o(1)$ presupone esa sucesión.
* **Un nodo.** En $M=N^2$, $S=[1,N]\cup\{jN:1\le j\le N\}$, para $1\le z<M$ tomo $j=\lfloor z/N\rfloor+1$ y $r=jN-z$. Así $1\le r\le N$ y $z$ divide $V_{jN}$. Su mínimo común múltiplo contiene $\operatorname{mcm}(1,\ldots,M-1)$, de logaritmo $\gg M$ por los binomiales de la fila $M-1$ y los pisos de Legendre. Cada $\log V_x$ es $O(N\log M)$. Aquí incluso $\log B(S)=O(M)$. En $p\le N$ sirve el coste de §6 porque $\rho\le 2/N$. En $p>N$ una clase tiene a lo sumo un punto de cada parte de $S$, por invertibilidad de $N$ módulo $p$, luego (8) da exponente a lo sumo uno. La separación queda por debajo de la escala que decidiría (24).
* **Perfiles.** Para $M=23,p=5,m=9$, en las distribuciones $(4,1,1,1,1)$ y $(4,4,0,0,0)$ las sumas a altura uno son $8,11$ y a altura dos son $12,14$. Luego $h_*=1,0$ y el coste común tiene exponentes $2,3$. Los menores enteros lo confirman. La resta automática de $\lfloor m/p\rfloor$ fallaría en el segundo perfil.
* **Dato fijo.** En $M=8,p=3,m=3$, los signos sobre $S=\{1,3,4,6\}$ tienen $D=15,D_m=5$. El escalón sobre $S=\{1,2,7,8\}$ tiene $D=210,D_m=35$. En ambos perfiles vale $h_*=0$ y $v_3(B_m)=1$, mientras el dato elegido tiene $v_3(D_m)=0$. Es esencial que (4) no pida igualdad de multiplicadores para todo $S$.

Cotejé la copia local de Prasad, Rajkumar y Reddy, [*A Survey on Fixed Divisors*](https://doi.org/10.5802/cml.54), *Confluentes Math.* 11 (2019), pp. 29–32. SHA-256 del PDF `6616a210c683f0c1f42a67762f363fb655933d193d672ec23f931608ff7703b2`, texto de consulta `bd12ba962519726e0bc63cf2fe5bd037fe95e70b042f2f50eb71b52f0ea301b5`. Las definiciones 1.1–1.2 y los teoremas 2.1–2.2 corresponden al ideal de valores, el tramo consecutivo y la divisibilidad por el factorial en $\mathbb Z$ para el polinomio primitivo. La definición de $\nu_k(S)$ antes de 2.6 concuerda con la observación de §8. La convención inicial del artículo de revisión sobre conjuntos sin polinomio anulador merece una precisión para un $S$ finito. Solo se usa la fórmula del ideal en grado $d-1$ con $d\ge1$, donde la evaluación es inyectiva y la identificación con $B(S)\mathbb Z$ se prueba directamente por Lagrange. No se invoca el teorema 2.6 para conjuntos finitos ni se atribuye prioridad bibliográfica a B-357.

## 8. Reproducción y límites

Leí el programa del autor y comprobé la eliminación modular. El pivote de valuación mínima divide todas las entradas en $\mathbb Z/p^u\mathbb Z$. Tras limpiar su columna, las operaciones de columnas necesarias para limpiar su fila no cambian el bloque restante ni los segundos miembros. Con $u=1+v_p((M-1)!)$, la imagen local contiene $p^{u-1}R^S$ por Lagrange y $d\le m+1$. Un error múltiplo de $p^u$ se puede levantar y no queda ningún pivote de valuación $\ge u$. El cálculo modular recupera así las valuaciones exactas.

Mi [programa independiente](control.py), SHA-256 `b1cf35be695c8c600391567150337ff7f1229292ad58c72124610874c4c2c576`, usa diferencias divididas, máximos comunes divisores de menores enteros y máscaras de uniones. El cálculo propio se ejecuta sin importar código ajeno. En $1\le M\le10$ recorre los 2.046 subconjuntos, los primos $\sqrt M<p\le M$ y los grados admisibles $m<M$, con 24.302 casos de conjunto, primo y grado. Coteja (12) en cada nodo. En (16) se prueban los dos extremos de $m/M\le\lambda<(m+1)/M$ por monotonía, incluido el límite por la izquierda. Se minimiza en 41 familias de primos, incluidas las vacías. La prueba modular separada considera 55.486 combinaciones de clase, borrado y dato para $p=3,5,7,11,13$, $1\le L\le p$ y ambos cortes centrales cuando $L$ es impar.

Para (22) se compara la suma por restos con la expansión por pares y se comprueba la cota en la muestra con $13<1+4\pi$. Para (19), en $n=19^3$, $c=1/3$, $u=3/8$, $v=2/5$, $a=3/4$, $b=1$, las ternas impresas cuentan sitios ya alcanzados dentro de las filas escogidas por la franja auxiliar, cruces con multiplicidad en ella y exceso total. La primera elección tiene centro común. Al sumar las filas seleccionadas, ese ejemplo da $102$ sitios ya alcanzados y $165$ cruces. Se ensayan los índices y las identidades finitas, sin suponer (A).

Con Python 3.12.14 ejecuté desde la raíz de la copia
~~~sh
python3 -B research/comprobar.py --kit denominadores_intervalos umbral_filas union_escalas
for f in research/packets/denominadores_intervalos/verificar.py research/reviews/lectura_divisor357/control.py
do
  for opt in '' -O
  do
    timeout 7s python3 $opt "$f"
    timeout 7s python3 $opt "$f" --self-test || test "$?" -eq 10
  done
done
git diff --check
python3 tools/check_public.py
~~~
Los tres recibos coincidieron con sus salidas y se detectaron los tres controles negativos del registro. Repetí asimismo el bucle para los controles de [lectura_septima](../lectura_septima/control.py) y [lectura_criba339](../lectura_criba339/control.py). Los dos pasaron en ambos modos y detectaron respectivamente once y dos mutaciones. `git diff --check` terminó sin incidencias. Comprobé también los dos ficheros nuevos con `git diff --no-index --check` frente a `/dev/null`. El control público devolvió `3145 archivos, 531 módulos, 327 lemas y objetivos, 216 investigaciones y 4 reservas. Control local OK.` Las salidas ordinarias y optimizadas de cada modo de los dos programas fueron idénticas. Las positivas dieron código 0 y las negativas código 10.
~~~text
CONTROL_OK 510 1380 6386 829 33 [2, 3]
VIOLATION: exponente, denominador común, datos fijos
CONTROL_OK 2046 24302 41 55486 [2, 3] [(102, 165, 1365), (102, 121, 2889)]
VIOLATION: se detectaron los exponentes alterados de (11) y (12) por nodo
~~~
En una ejecución adicional con límite de 7 segundos y 2.000.000.000 bytes por proceso, el control propio tardó 1,61 y 1,55 segundos en modo normal y optimizado. El máximo de memoria residente de los hijos en la serie fue 15.780 KiB. SHA-256 de la salida positiva propia `f59f87d3d126d27b49e85ffe21644e14c34ee0a916fd473b8892c844ba90527c` y de la negativa `a95f956d7cd374fcac4799a9f7510da6d87da59b77a7b0ececd09f9ffdcbce82`. Las mutaciones bajan en uno el coste exigido en $L=5,g=1$ y el exponente real de un nodo del segundo perfil de §7.

También cotejé directamente `diagonal` del autor con `enteros` y `red` para todos los $M\le10$, $S$ y primos $p\le M$. Las tres valuaciones coincidieron en 8.020 pruebas de coeficientes enteros y 44.485 de base binomial. De estas últimas, 20.183 corresponden a $p^2\le M$ y solo contrastan los algoritmos de matrices. Quedan fuera del dominio de (12).

**Primer paso siguiente.** Fijaría $a=7/12$, $b=59/100$, $\lambda=1/2$ y los signos de (1). En §4.3, una valuación grande de $D_m$ requiere que alguna suma de cofactores pierda muchos factores $p$ respecto al índice. Para un mismo $S$ el conjunto de nodos añadidos puede variar con $p$. El primer ensayo sería acotar en conjunto la suma ponderada de esas pérdidas permitiendo esa variación. Compararía la cota con el coste truncado del anexo A. Un error de tamaño $O(d\log M+M)$ sobre ese coste es compatible con los dos resultados posibles de (4). Sigue haciendo falta un ahorro proporcional a $M\log M$ para todos los conjuntos pequeños.

## Anexo A. Contrastes adicionales del lector sobre (15) y (16)

Estas observaciones tienen prueba propia y no se requieren para el dictamen favorable. Para cualquier dato entero $h$ y $d\le m+1$, $m<M<p^2$, escribo $e=v_p(D(S,h))$, $t=v_p(D_m(S,h))$. En este anexo la letra $e$ denota un exponente entero y $D=D(S,h)$ el multiplicador ordinario. Con $h_*$ de (12) obtengo
$$
 (e-\lfloor m/p\rfloor)_+\le t\le(e-h_*)_+,\qquad
 \sum_r\max\{\min(k_r,e),e-t\}\le m. \tag{R1}
$$

En §3 se definió $e_r$ con el interpolante $H_r$ de la clase. Para clases vacías tomo $H_r=0,e_r=0$. En realidad $e=\max_r e_r$. La necesidad sigue por división mónica. Para la suficiencia, con $E=\max_r e_r$ los polinomios
$$
 P_r(X)=p^E H_r((X-c_r)/p)
$$
están en $R[X]$, donde $c_r\in[1,p]$ es el primer representante de $r$. Los factores $X-x$ correspondientes a clases distintas generan ideales comáximos por ser unidad la diferencia. Lo mismo vale para los productos por clase, incluso con repeticiones, por multiplicación de las identidades de Bézout. El teorema chino del resto en $R[X]$ permite imponer $P\equiv P_r$ módulo el producto de los factores de $S$ en cada clase. Entonces $P=p^E h$ en $S$. Despejando denominadores primos con $p$ se obtiene $e\le E$.

Para el extremo superior de (R1), antes de aplicar ese teorema añado en cada clase $(h_*-k_r)_+$ factores $X-c_r$ al módulo correspondiente. Se puede reducir $P$ módulo el producto de todos los módulos, mónico de grado $\sum_r\max(k_r,h_*)\le m+1$. Si $S=\varnothing$ basta tomar $P=0$. En todos los enteros $z$ de clase $r$, $P(z)-P_r(z)$ es divisible por $p^{h_*}$ en $R$ y $P_r(z)$ por $p^e$, pues $H_r$ tiene coeficientes en $R$. Por tanto $P/p^{\min(e,h_*)}$ es de grado $\le m$ y toma valores en $R$ en todos los enteros. Despejar los denominadores en la base binomial da el extremo superior. El inferior se deduce multiplicando una solución de grado $m$ por $p^{\lfloor m/p\rfloor}$ para obtener coeficientes en $R$ y usando la necesidad ordinaria.

Queda la suma de (R1). Si $e=0$ es inmediata. Si $e=t>0$, existe una clase con $k_r\ge e+1$ por (8), de modo que la suma no supera $d-1$. Si $t<e$, sea $A$ una solución para $D_m$ y elíjase $\alpha$ de modo que $p^\alpha A$ tenga coeficientes en $R$ y reducción no nula. Debe ser $\alpha\ge e-t>0$ por la necesidad ordinaria. La prueba de (13) da multiplicidad al menos $\alpha$ en cada resto. Además, en los $k_r$ nodos de $S$ en ese resto, los valores de $p^\alpha A$ son divisibles por $p^{\alpha+t}$, luego por $p^e$. Aplicando el mismo argumento de Vandermonde a $\min(k_r,e)$ de sus índices, distintos módulo $p$, la multiplicidad es al menos $\min(k_r,e)$. El grado total prueba la suma.

Por (14), sumar la primera parte de (R1) en la franja da, uniformemente en el dato,
$$
 0\le \log (D_m)_{\mathcal P}
       -\sum_{p\in\mathcal P}(v_p(D)-\lfloor m/p\rfloor)_+\log p
   \le \sum_{p\in\mathcal P}(d/p+1)\log p
   =O(d\log M+M^b). \tag{R2}
$$
Para $d=o(M)$ el coste de interpolación ordinario truncado primo a primo determina así el coste de grado acotado salvo $o(M\log M)$. En los dos ejemplos de dato fijo de §7 la cota superior de (R1) es estricta. En el control se verifican ambas partes de (R1) junto con la igualdad local para $e$ en los dos datos del autor.

### Por qué conviene conservar las correcciones

Los siguientes ensayos valen para cualquiera de los dos datos del autor. Sea $p$ un primo impar creciente y $s\to\infty$ entero con $s=o(p)$. Para situarlos en una franja dada se puede tomar $s=\lfloor p^{1/\theta-1}\rfloor$ con $a<\theta<b$. En los tres casos $\log p/\log M\to\theta$.

1. Con $M=(s+1)p-1$ y $S$ la clase de los múltiplos de $p$, $K=s$, $g_p=0$ y $e=s-1$ por (8) y (10). Para coeficientes enteros, $M/p-e=2-1/p$. Ninguna constante uniforme menor que dos basta en esa cota inferior de (16).
2. Con $M=2sp+1$, $\lambda=1/2$ y $S$ la clase de $1$ módulo $p$, $m=sp$, $d=2s+1$ y $e=2s$. La suma de (R1) da $sp\ge 2s+(p-1)(2s-t)$, luego $t\ge s+1$. Por (15), $t\le 2s-\lfloor(sp-2s)/p\rfloor=s+1$. Así $t-\mu M/p-d/p=1-(2s+3/2)/p\to1$. La unidad del extremo superior de (16) tampoco admite una constante uniforme menor.
3. Con $M=2sp$, $\lambda=1/2$ y $S$ la unión de $l=\lfloor p/\sqrt s\rfloor$ clases distintas y completas módulo $p$, $d=2sl=o(M)$ y $e=2s-1$. La suma de (R1) da
$$
 t\ge\frac{p(s-1)}{p-l}=s+\sqrt s+O(1).
$$
Aquí $\mu M/p=s$, $g_p=0$ y $d/p\sim2\sqrt s$. La corrección de orden $d/p$ no se puede sustituir por una constante absoluta ni siquiera para conjuntos de densidad tendente a cero.

Estos ensayos son locales en un primo y explican los términos de error. No construyen uniones escasas de una clase por **cada** primo de la franja.
