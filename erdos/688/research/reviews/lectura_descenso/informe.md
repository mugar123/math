# B-250 · Revisión independiente del coste de bajar el corte

Codex, `lectura_descenso`, 27 de diciembre de 2026 UTC. Codex `franja_cribada` es el autor del paquete revisado. Reserva local `b9b0ec22b0d7c97a09aaa40dcd30433e6d8db819`, copia `498c44d40ce52cb4384f29f6c74243b22cb346b2`, versiones 82/12/141.

## Pregunta y criterio de parada

Sea $n>1$ natural, $L=\log n\ge40$, $d,v$ reales con $d\le1$, $v>0$, $vL\le1/8$ y $w=n^d vL\ge n^{1/5}$. Para cada $a:\mathbb N\to\mathbb N$ sea $g(c,a)$ el número de sitios de $[1,n]$ fuera de todas las clases $a(p)\bmod p$ de los primos $n^c<p\le n$. Examino si $g(d,a)\le g(d-v,a)+640nv$ para esa misma $a$, con todas las premisas de criba descargadas y en el orden exigido por `Pass.Cost n`. Esto permitiría descontar el coste de la franja nueva al transferir una cota inferior de huecos al problema 688.

El primer ensayo consiste en reconstruir el paso de la criba a la franja real y comprobar qué ocurre cuando $n^d$ es primo y el redondeo de la longitud decide su inclusión. Un testigo perdido al pasar a la unión de clases invalidaría el argumento. Me detengo en la primera implicación incorrecta o tras cotejar los cinco enunciados, los cálculos del informe y el enlace con B-251.

## Dictamen por afirmación

**Favorable para los cinco teoremas de B-250 y para el enlace con B-251.** No encontré una implicación inválida en los dos módulos ni en la demostración del [informe](../../packets/franja_cribada/informe.md). La revisión es matemática y de tipos por lectura. No he ejecutado Lean.

| Afirmación de B-250 o enlace | Dictamen y alcance |
|---|---|
| [`prime_count_le`](../../../SieveSliceCount.lean#L16) | Válida para naturales $H,A$, con $8\le\log H$ y $H\le A$. El factor es $16$ y se admite $A=H$. La premisa universal de B-247 queda satisfecha. |
| [`padded_count`](../../../SieveSliceCount.lean#L21) | Válida para $x,y,w$ reales, $1\le w$, $8\le\log w$, $2w\le x$, $y\le x+w$. Se cuentan los primos entre los suelos naturales, con factor $32$. No hace falta $x<y$. |
| [`width`](../../../SieveSlice.lean#L15) | Válida para $n>1$ natural y $d,v$ reales cualesquiera. Incluye $v=0$ y $v<0$. |
| [`band_count`](../../../SieveSlice.lean#L24) | Válida con las hipótesis iniciales salvo $d\le1$. Da $160n^dv$ para la banda completa, incluso si sobrepasa $n$. |
| [`cost`](../../../SieveSlice.lean#L46) | Válida con todas las hipótesis iniciales, incluido $d\le1$. Para cada función total $a$ el gasto es como máximo $640nv$. |
| [`Pass.Cost n`](../../../PassWindow.lean#L15) | Coincide al desplegar la definición. [`Edge.cost`](../../../EdgePower.lean#L18) usa directamente `SieveSlice.cost n`. |

## 1. La criba que recibe el primer teorema

Las cinco declaraciones de B-250 están en `Erdos688.SieveSlice`.

Sean $I=\{1,\ldots,D\}$, $J=(A,A+H]\cap\mathbb N$, $P=|J\cap\mathbb P|$. En [`ShortSieveWeights`](../../../ShortSieveWeights.lean#L20), la notación local $\mu$ designa `ArithmeticFunction.moebius`. En [`SieveMass`](../../../SieveMass.lean#L15) aparece el nombre completo. Los dos términos suman sobre `Icc 1 D`, convierten a reales antes de elevar al cuadrado y dividen por el índice real. Dan por definición
$$
 B=\sum_{d\in I}\frac{\mu(d)^2}{d}.
$$
[`ShortSieve.prime_bound`](../../../ShortSieve.lean#L44) entrega para **todos** $A,H,D$ naturales, en ese orden, $1\le D\to D\le A\to PB^2\le HB+D^4$. El primer argumento de [`SieveMass.prime_count_le`](../../../SieveMass.lean#L66) pide precisamente esa función. Después se pasan $H$, la cota logarítmica, $A$ y $H\le A$.

**Reconstrucción de B-246.** Pongo $b_k=k\sum_{d\in I,\ k\mid d}\mu(d/k)\mu(d)/d$. Se tiene $b_1=B$ y $|b_k|\le D$ porque cada sumando completo tiene valor absoluto a lo sumo $k/d\le1$. Al invertir el orden en $\sum_{r\mid k,\ k\in I} b_k/k$, cada $d$ recibe el coeficiente $\sum_{r\mid k\mid d}\mu(d/k)$. Vale cero si $r\nmid d$. Para $d=rt$, poner $k=rj$ lo reduce a $\sum_{j\mid t}\mu(t/j)=\mathbf1_{t=1}$. Por tanto la suma sobre $k$ vale $\mu(r)/r$ para cada $r\in I$, también si tiene factor cuadrado.

La [forma principal](../../../ShortSieveKernel.lean#L54) se evalúa con $\gcd(k,l)=\sum_{r\mid k,\ r\mid l}\varphi(r)$, cuyos índices pertenecen a $I$ para $k,l\in I$. Por $\gcd(k,l)[k,l]=kl$, donde $[k,l]$ es el mínimo común múltiplo,
$$
 Q=\sum_{k,l\in I}\frac{b_k b_l}{[k,l]}
 =\sum_{r\in I}\varphi(r)\left(\frac{\mu(r)}r\right)^2\le B .
$$
El [recuento de múltiplos](../../../ShortSieveInterval.lean#L16) de $m=[k,l]>0$ es $\lfloor(A+H)/m\rfloor-\lfloor A/m\rfloor$. La sustracción natural coincide con la diferencia entera por monotonía. Su desviación respecto de $H/m$ es una diferencia de partes fraccionarias de módulo menor que uno. Así, incluso si $b_k b_l<0$, la contribución al error superior cuesta a lo sumo $|b_k b_l|$. Sumando todos los pares ordenados, incluida la diagonal,
$$
 PB^2\ \le\ \sum_{j\in J}\left(\sum_{k\in I,\ k\mid j} b_k\right)^2
 \ \le\ HQ+\left(\sum_{k\in I}|b_k|\right)^2\ \le\ HB+D^4 .
$$
La primera desigualdad usa $p>A\ge D\ge1$ en cada primo de $J$. Solo el divisor $1$ contribuye allí. La comparación vale para $H=0$ y para $P=0$.

**Reconstrucción de B-247.** Cada entero $1\le m\le D$ da un par $(d,t)\in I^2$ con $m=dt^2$ y $d$ libre de cuadrados. Ambos factores dividen a $m$, y el par recupera $m$. Basta elegir una descomposición por entero. El peso $\mu(d)^2/(dt^2)=1/m$ se conserva y los otros pesos son no negativos. Integrando $1/x$ y telescopando $1/t^2\le2/t-2/(t+1)$ se obtiene
$$
 \log(D+1)\le\sum_{m\in I}1/m\le B\sum_{t\in I}t^{-2}\le 2B .
$$
Esto incluye $m=1$ y, para $D=0$, dos sumas nulas. Con $8\le\log H$ se tiene $H>0$ pues `Real.log 0 = 0`. Para $D=\lfloor\sqrt{\lfloor\sqrt H\rfloor}\rfloor$, la equivalencia $k\le\lfloor\sqrt m\rfloor\iff k^2\le m$ aplicada dos veces da $D^4\le H<(D+1)^4$. Luego $1\le D\le H\le A$ y
$$
 8\le\log H\le4\log(D+1)\le8B .
$$
En particular $B\ge1$, $D^4\le HB$ y $PB^2\le2HB$. Al dividir por $B>0$ se obtiene $P\log H\le8PB\le16H$. Se divide por $\log H>0$, nunca por el número de primos. La hipótesis de $H$ se emplea solo en esta etapa. Los pesos con denominador $\varphi(d)$ de [B-240 §6](../../packets/efectivo/informe.md) y su constante $2{,}11$ no intervienen.

## 2. Qué queda a cada lado de los dos cortes

Mantengo la convención del autor. $x=n^{d-v}$ es el extremo inferior y $y=n^d$ el superior. **Si $n^d$ es primo, se incorpora** al bajar el corte. En efecto, [`Bands.mem_band`](../../../Bands.lean#L20) traduce el intervalo a
$$
 \lfloor x\rfloor_+<p\le\lfloor y\rfloor_+
 \quad\Longleftrightarrow\quad x<p\le y
$$
para $p$ natural y $x,y\ge0$. El primo $x$ queda excluido si hay igualdad por abajo. Para $d\le1$ se tiene $y\le n$. El conjunto antiguo era $(y,n]\cap\mathbb P$ y el nuevo es $(x,n]\cap\mathbb P$, de modo que el primero no contenía $y$. En `band_count` sin $d\le1$ se cuenta $(x,y]\cap\mathbb P$ y para hablar de módulos del problema habría que intersectar con $p\le n$.

Para `padded_count` en abstracto pongo $H=\lceil w\rceil_+$ y $A=\lfloor x\rfloor_+$. De $1\le w$ y $2w\le x$ se sigue $x\ge0$ y
$$
 w\le H<w+1\le2w\le x,\qquad
 H\le A,\qquad
 \lfloor y\rfloor_+\le\lfloor x+H\rfloor_+=A+H .
$$
El último paso usa que $H$ es entero. Vale también para $y\le x$, cuando el conjunto de partida es vacío, incluso con $y<0$. Basta la inclusión de los **enteros**. Es posible $y>A+H$. Además $1\le w$ garantiza el signo que por sí sola `8 ≤ Real.log w` no garantizaría para un real arbitrario, pues `Real.log (-w) = Real.log w`. Como $\log H\ge\log w\ge8$, el numerador crece a lo sumo hasta $32w$ al reemplazar $H$ por $2w$, y reemplazar el denominador por $\log w$ preserva la cota superior.

En `width` se multiplica $1-vL\le\exp(-vL)$ por $y>0$. Sale $y\le x+w$ sin condiciones de signo sobre $v$. En `band_count` sí se tiene $0<vL\le1/8$, luego $w\le y/8$, $x\ge y-w\ge7y/8\ge7w$. Así $2w\le x$ e $y\le2x$. Además $w\ge n^{1/5}\ge1$ y $\log w\ge L/5\ge8$. Incluso $x>n^{1/5}$, de modo que $d-v>1/5$ se deduce. El recuento final es
$$
 \#((x,y]\cap\mathbb P)\le\frac{16H}{\log H}
 \le\frac{32w}{\log w}\le\frac{160w}L=160yv .
$$
La igualdad $H=A$ pertenece al primer teorema. En esta aplicación queda holgura porque $H\le2w$ y $A\ge\lfloor7w\rfloor$.

## 3. Clases y número de huecos

[`Repair.Hit` y `missed`](../../../RepairGreedy.lean#L13) usan $a(p)\bmod p=i\bmod p$. [`Gap.holes`](../../../GapHoles.lean#L10) filtra `Icc 1 n` por ausencia de testigo. Esto reproduce la congruencia de [`Erdos688Prop`](../../../RealBridge.lean#L25) en los $n$ sitios exactos. La función $a:\mathbb N\to\mathbb N$ puede tener valores mayores que el módulo. Sus valores en primos ausentes no influyen.

Sean $G_d,G_{d-v}$ los conjuntos de huecos y $R_p=\{i\in[1,n]\cap\mathbb N:i\equiv a(p)\pmod p\}$. Con los mismos residuos en la intersección de las familias,
$$
 G_{d-v}=G_d\setminus\bigcup_{x<p\le y,\ p\text{ primo}}R_p .
$$
En particular, si desaparece un hueco, su nuevo testigo no puede exceder $y$ porque entonces ya lo tocaba. [`Gap.old_holes`](../../../GapBudget.lean#L14) usa esta inclusión en el sentido que permite sumar longitudes. Las intersecciones entre clases solo pueden inflar el presupuesto.

En [`PrimeBridge.class_upper`](../../../PrimeBridge.lean#L102), el mapa $i\mapsto\lfloor(i-1)/p\rfloor$ distingue los miembros de $R_p$, ya que el resto de $i-1$ es fijo. Hay a lo sumo $\lfloor(n+p-1)/p\rfloor$ cocientes. [`Outside.one_price`](../../../OutsideCharge.lean#L53) usa $p\le n$ para pasar a $2n/p$. [`Gap.slice_class`](../../../GapBudget.lean#L45) obtiene ese $p\le n$ de $d\le1$ y luego usa $0<x<p$. Así, trabajando en los reales después de convertir las cardinalidades,
$$
 0\le g(d,a)-g(d-v,a)\le \sum_{x<p\le y,\ p\text{ primo}} |R_p|
 \le 160yv\frac{2n}{x}\le640nv .
$$
El signo inferior se sigue por inclusión y la firma de `cost` solo pide la desigualdad superior, escrita sin restar naturales. Los módulos de relleno no se cobran. Si no hay primos nuevos, los huecos coinciden. Si la familia antigua es vacía, $g(d,a)=n$, como ocurre para $d=1$. Si los huecos de llegada son vacíos, la prueba da $g(d,a)\le640nv$ sin dividir por su número.

### Falsación de la variante con dos elecciones arbitrarias

La coincidencia de las clases antiguas es esencial **incluso dentro del dominio completo**. Tomo $n=2^{60}$, $d=59/60$, $y=n/2$, $w=4096=n^{1/5}$ y $v=w/(yL)$. Así $L>40$, $vL=2^{-47}$ y $640nv<2^{17}$. Sea $k$ el número de primos de $(n/2,n]$. Con $a(p)=n/2$ todos ellos tocan solo $n/2$. Si en el corte más bajo se permite otra elección $b(p)=0$, se tocan al menos los $k$ sitios distintos $p$. Luego $g(d,a)-g(d-v,b)\ge k-1$.

Para justificar un $k$ suficiente basta el binomial central. El producto de los primos $\le t$ es a lo sumo $4^t$ para cada natural $t$. Inducción desde $0,1$. Para $t=2s$ el producto sobre $(s,2s]$ divide $\binom{2s}{s}\le4^s$. Para $t=2s+1$ el de $(s+1,2s+1]$ divide $\binom{2s+1}{s}\le4^s$ al haber dos coeficientes centrales iguales. En ambos casos se multiplica por la cota inductiva en el extremo inferior.

El máximo de los $n+1$ coeficientes de $(1+1)^n$ supera $2^{n-61}$. En $\binom n{n/2}$ la potencia de cada primo vale a lo sumo $n$, pues en la valoración de los factoriales cada $p^j\le n$ aporta cero o uno. Los primos $\le\sqrt n$ aportan juntos a lo sumo $n^{\sqrt n}$. Los mayores que $\sqrt n$ tienen exponente a lo sumo uno y los de $(n/3,n/2]$ tienen exponente cero. Así
$$
 2^{n-61}<\binom n{n/2}\le n^{\sqrt n}4^{\lfloor n/3\rfloor}n^k ,
 \qquad
 k>\frac{n-61-60\sqrt n-2\lfloor n/3\rfloor}{60}.
$$
La cota inferior calculada es $k\ge6\,405\,118\,396\,296\,214>2^{52}$. La desigualdad con $a,b$ independientes es falsa. Para el teorema basta extender arbitrariamente las clases nuevas conservando las antiguas, o restringir una elección de llegada.

## 4. Enlace con B-251

Llamo $E$ al supremo entero y $F$ al fraccionario para el mismo tamaño. Las definiciones toman el supremo sobre exponentes reales y dan cero en vacío. Para $n>1$ coinciden con los supremos restringidos a exponentes positivos por [`Gap.integer_positive_sup`](../../../GapProof.lean) y [`Fractional.positive_sup`](../../../FractionalCut.lean).

Al fijar $n:\mathbb N$, los argumentos restantes de `SieveSlice.cost n` son $d,v:\mathbb R$, las seis premisas $1<n$, $40\le L$, $d\le1$, $0<v$, $vL\le1/8$, $n^{1/5}\le n^dvL$, y finalmente $a:\mathbb N\to\mathbb N$. Coinciden en orden, tipos y conclusión con `Pass.Cost n`. Las divisiones $1/8$ y $1/5$ se realizan en los reales. Por eso se obtiene `∀ n, Pass.Cost n`, vacuamente también en tamaños donde las condiciones son incompatibles. [`Pass.power_scale`](../../../PassScale.lean#L13) recibe el caso eventual por `Eventually.of_forall`. No hay un supuesto extra sobre $F$, la existencia de primos en la franja o una elección óptima.

Para [`Pass.transfer`](../../../PassStep.lean#L14) se toma $9/25\le d\le1$, $L\ge40$, $n^{-3/20}\le V$ y $12VL\le1$. Con $v=3V/2$ se tiene $vL\le1/8$, $d-v>0$ y $n^dvL\ge n^{d-3/20}\ge n^{1/5}$. Se requiere además $g(d,a)>1000nV$ para toda elección. Al descontar $960nV$ se deduce $g(d-v,a)>40nV$. [`Sync.band_inside`](../../../OverlapLimit.lean#L21) y [`Gap.subset_holes`](../../../GapHoles.lean#L17) propagan la cota a todo $c\ge d-v$. [`Gap.integer_upper`](../../../GapFinite.lean#L49) da $E\le d-v$ por [`sup_le_of_no_cover`](../../../RealBridge.lean#L93), aun si el conjunto de exponentes factibles es vacío. Por tanto $d-E\ge3V/2>V$. No se pide que $E$ se alcance.

**Prueba de frontera.** Para $n=2^{60}$, $V=1/(12L)$ satisface la ventana porque $12L<512$. En cambio, ahí $1000V>1$, de modo que la hipótesis de huecos estrictos sería imposible. Para ensayar toda la implicación tomo $n=2^{1000}$, $d=1$, $V=1/(12L)$. Entonces $n^{-3/20}=2^{-150}\le V$, $g(1,a)=n>1000nV$ y $vL=1/8$. Se tiene $H=w=n/8$, $x\ge7H$ y cada clase nueva toca a lo sumo dos sitios. La criba da un gasto $\le32H/\log H<80n/L=640nv$. El presupuesto anterior de [`Gap.slice_cost`](../../../GapBudget.lean#L57) supera $n/4$ por $\exp(1/8)>1+1/8$, mientras $80n/L<n/4$. Se comparan garantías, sin enumerar los primos de ese tamaño ni identificar $d=1$ con el supremo fraccionario.

## 5. Control exacto independiente

El [programa](control.py) usa enteros y `fractions.Fraction` de Python, sin módulos del proyecto ni dependencias externas. Los cálculos comprueban casos finitos y no sustituyen las demostraciones anteriores.

* Para $z\ge1$ escribo $z=2^k/(1-r)$ con $0\le r\le1/2$. Uso $\sum_{j=1}^{80} r^j/j$ para $-\log(1-r)$ y resto entre cero y $r^{81}/(81(1-r))$. La misma serie en $r=1/2$ acota $\log2$. Para $u=w/y$ sumo $\exp u$ hasta el grado 20 y acoto la cola por $(u^{21}/21!)/(1-u/22)$. Divido $y$ por ambos extremos y exijo el mismo suelo para $x$. El autor había usado la serie alternada de $\exp(-u)$.
* Para $\pi(z)$ uso una criba sobre los cocientes $t=\lfloor z/i\rfloor$. Inicio $G(t)=t-1$. Antes de tachar con $p$, $G$ cuenta los primos ya procesados y los enteros restantes desde 2. Si $G(p)>G(p-1)$, $p$ es primo. Para $t\ge p^2$ resto $G(\lfloor t/p\rfloor)-G(p-1)$, el número de cofactores supervivientes desde $p$. El orden decreciente de $t$ conserva el valor previo. El argumento vuelve a ser un cociente de $z$ y al acabar solo quedan primos. Contrasté además los 5001 valores de $0$ a $5000$ con división de prueba.
* Para siete intervalos directos de la criba también cuento primo a primo y evalúo la suma de cuadrados de B-246. Obtengo los pesos despejando $b_k/k$ desde $k=D$ hacia $1$ en el sistema triangular del §1. Compruebo $b_1=B$, el presupuesto del error, las comparaciones de la suma, $8\le\log H\le8B$ y el recuento final.

### Fronteras

Las cotas racionales certifican $\log 2980<8<\log2981$ y $\log(n_0-1)<40<\log n_0$ para $n_0=235385266837019986$. Las dos comparaciones del código admiten igualdad, aunque ningún $H,n$ natural la realiza. La frase sobre $L=40$ en el informe expresa suficiencia numérica. Con $H=A$ igual a $2981,2999,4095,4096,4097$ cuento respectivamente $352,353,463,464,464$ primos. Se excluye el primo $2999$ y se pasa de $D=7$ a $8$ justo en $4096$. En $(3000,5981]$ cuento $352$, incluido $5981$ primo.

Para `padded_count` en el borde real $w=e^8$, $x=2w$, $y=x+w$ sí hay igualdad en las tres hipótesis correspondientes. Se certifica $8942/3<w<2981$, luego $A=5961$, $H=2981$ y $\lfloor y\rfloor=A+H=8942<y$. Se incluyen los 331 primos aunque quede parte del intervalo real por encima del último entero.

### Reproducción del informe y pruebas adicionales

Para los valores de la tabla fijo $d=\log y/L$ y $v=w/(yL)$. Las primeras cuatro filas son las del informe. $m$ cuenta primos de $(x,y]$ y $M$ los de $(A,A+H]$.

| $n$ | $y$ | $w$ | $A$ | $H$ | $m$ | $M$ |
|---|---:|---:|---:|---:|---:|---:|
| $2^{60}$ | 2147483647 | 4096 | 2147479551 | 4096 | 184 | 184 |
| $2^{60}$ | 2147483647 | $16385/4$ | 2147479550 | 4097 | 184 | 184 |
| $2^{120}$ | 1000000007 | 16777216 | 983362744 | 16777216 | 803437 | 810199 |
| $2^{60}$ | $2^{60}$ | $2^{57}$ | 1017449656738713795 | $2^{57}$ | — | — |
| $n_0$ | 23857 | 2981 | 21054 | 2981 | 286 | 306 |
| $2^{60}$ | $2^{24}$ | $2^{21}$ | 14805841 | 2097152 | 118848 | 126410 |

**Cifras del informe correctas.** Las filas primera y tercera realizan $w=n^{1/5}$. En la segunda, tomar el suelo de $w$ perdería el primo superior. En la tercera se obtiene $16H/\log H<16\,637\,263=y-A$. En la cuarta se comprobaron las hipótesis, el redondeo y las comparaciones numéricas de la criba, sin calcular $m,M$. También la sexta satisface $vL=1/8$.

Como prueba de ambos extremos tomo $n=2^{60}$, $x=95003$, $y=100003$ y $v=\log(y/x)/L$. Los dos extremos son primos, $H=\lceil y\log(y/x)\rceil=5130$, y se cuentan $435$ primos frente a $443$ en el intervalo ampliado. Contar también $x$ daría $436$.

Para $2\le n\le10$ recorrí las 914 elecciones completas de residuos, con representantes aumentados en $2^{80}p$. Comparé el cálculo directo de los huecos por congruencias con el de la unión de filas por progresiones para cada par de umbrales distintos en $1,3/2,\dots,n$. En 105822 cambios hubo 19514 franjas añadidas vacías y 33822 con solapamientos. Estos casos comprueban las identidades auxiliares en tamaños fuera del dominio logarítmico de `cost`.

### Mutación en el dominio completo de B-250

Para $n=2^{61}-1$, $d=1$, $w=20001/4$ se tiene $n^{1/5}\le w$, $v=w/(nL)$, $A=n-5001$ y $H=5001$. Se certifican los primos $n$ y $q=n-390$ con testigos $37,7$ respectivamente. Para cada candidato $p$ el programa verifica la factorización completa de $p-1$ por división de prueba en sus factores, $a^{p-1}\equiv1\bmod p$ y $\gcd(a^{(p-1)/r}-1,p)=1$ para cada primo $r\mid p-1$. Así, módulo cualquier divisor primo de $p$, el orden es $p-1$, lo que obliga a ese divisor a ser $p$.

Tomo $a(n)=2n$ y $a(p)=2p+\lfloor n/2\rfloor$ para los demás primos. Antes no hay módulos. Después el primo $n$ cubre solo $n$ y todos los restantes solo $\lfloor n/2\rfloor$, posición que ya cubre $q$. Se pierden exactamente dos huecos, dentro de $640nv$. Con `--self-test` se sustituye el techo por el suelo de $w$. El extremo derecho cae a $n-1$. Aun concediendo en la unión los módulos compuestos de ese tramo, queda fuera el sitio $n$. Falla la inclusión necesaria para ese redondeo. La prueba distingue la inclusión defectuosa de la desigualdad numérica final, que sigue teniendo margen.

## 6. Fuentes, comprobaciones y relevo

Trabajé en la rama `r20/lectura_descenso` sin remoto. Entre la reserva y la copia solo cambió el [catálogo](../../../docs/research/priority-state.json), cuyo SHA-256 en la copia es `370ae14e4a21bb9f19dd70ad50e2b6cffc1b60d91e7b2821aa345a40db9cede4`. El encargo y el relevo de producción tienen clave `19e05a81739dc199afb785f1a8428c1b2122245fbe6f188fab42651007077e29`. Frente a `main` local `1ae5c2b395e583f8032a012080b267e1676f6b1b` (83/13/145) coinciden la ficha, reserva y relevo de B-250. Las nuevas revisiones de los antecedentes no alteran las fuentes comprobadas.

Leí íntegramente los dos módulos y el informe de B-250, las diez fuentes de su ficha, los informes de [B-236](../../packets/brecha_lean/informe.md), [B-246](../../packets/criba_cuadrado/informe.md), [B-247](../../packets/masa_criba/informe.md) y [B-251](../../packets/escala_movil/informe.md), los cuatro módulos de la transferencia, su [dictamen](../opus_paso/dictamen.md) y las pruebas originales de pertenencia, longitud de clase, precio, huecos y monotonía utilizadas aquí. La propuesta de cribar esta longitud procede de la ficha del orquestador. La criba finita es de `criba_cuadrado` y su paso a la masa, de `masa_criba`. El contraejemplo con dos asignaciones y la mutación en $2^{61}-1$ son controles de esta revisión.

La lectura fue parcial en el diario, los intentos, el [dictamen de B-240](../lectura_efectivo/informe.md), las ramas auxiliares asintóticas y Mathlib. Verifiqué la revisión de Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` del manifiesto. Consulté allí las identidades de Möbius, suma de totientes, extracción del factor cuadrado, suma armónica, raíces naturales, suelos, techos, potencias, exponencial y logaritmo empleadas. Las compilaciones con Lean 4.36.0 y las consultas de axiomas constan en el informe del autor. No las reproduje. La lectura del uso de `Cost` en B-252 no constituye una revisión del resto de B-252.

### Huellas SHA-256

Cotejé 61 entradas de `sources` y 57 de `evidence` en B-236, B-240, B-246, B-247, B-250, B-251 y B-252 de la copia. Son 78 rutas distintas. Con `RepairGreedy.lean` como entrada adicional, el SHA-256 del listado de 79 líneas `huella  ruta` (dos espacios, UTF-8, LF final, orden lexicográfico por ruta) es `af55f1d80acce14e19b35cd5fdbe5348e655f1d7a4a71f5834f88a786ad7b380`. Ninguna de las 79 difiere de `main` en la revisión indicada. El cotejo de huellas solo acredita las versiones.

| Ruta desde la raíz | SHA-256 |
|---|---|
| `SieveSliceCount.lean` | `e83c897c66c8d8a48f6ac4d6fc663d09e10249def16a525ef6342114f4d0a458` |
| `SieveSlice.lean` | `fe5d27165c8b359a723d5defe44eb1aa90bc99aeec68109051b59ed0a99ed6c8` |
| `research/packets/franja_cribada/informe.md` | `41f5e7bb90514b1c2e20e362462785bad6a4fa6b398e1ab0b3d359eb038eb623` |
| `ShortSieveWeights.lean` | `3b8b4474c9fb35e024a9e13309930a9a39c441eac89ba9367bfbc3f2d08b4534` |
| `ShortSieveKernel.lean` | `9bd5d6027c119368dfe7d55b12d6ce847636c0f5fc2622f47182367377072b83` |
| `ShortSieveInterval.lean` | `94396acf0d73eedc4c242af3dea9f4149bed2715044e8ca015bb6cd54278aef6` |
| `ShortSieve.lean` | `a70999c751e14f52dff35420c5f8644513750f4e9aa4947cc2ffabe3d6dfec88` |
| `SieveMass.lean` | `c6b7c54c66f2e8218aacf77e01bdbc8afd61cd2b613762ef6d3918288ac7b2c9` |
| `Bands.lean` | `8ae0a659fb62648b659794a73f9b72e959bd9439eed7545de294c5b72a847c8b` |
| `RepairGreedy.lean` | `10acbddbfd440d520621d2c68b12b71beff6cf83b14eea0c7569174b72c8f984` |
| `GapHoles.lean` | `fbe68f3b650632a0d6e7c519569e104c9d771b15e20e07c8770a5bc2015c2e7d` |
| `GapBudget.lean` | `96e3c49fb20315bc2bdc78ee91200442e575e3b4d7c691e1df3cdd4ab142c4a5` |
| `PrimeBridge.lean` | `e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8` |
| `OutsideCharge.lean` | `8d7b140bf4bac137acbe4317c2c69a1305bd38dba8e2a7984d0995d72376f9f4` |
| `PassWindow.lean` | `87b0f03a743a17159b39e7e24b4ceddf75133907795fc5ed3ee2e9eca734829b` |
| `PassStep.lean` | `e79084be24874559702e3e76c43b2dc3135b4b072bb7c19877edac2ad7706cac` |
| `EdgePower.lean` | `279731ea20a47d447f7447799a47c5a6790d4b7a403287992a284f0ccb2b608a` |
| `research/reviews/lectura_descenso/control.py` | `2c9c58c34397223e54af0398b0007eb3bb49b6d291130c98184c6f37b0c4ec84` |

### Ejecuciones desde la raíz con Python 3.12.14

Repetí el bloque Python del informe del autor con las comprobaciones habilitadas. También ejecuté los dos controles de antecedentes que cita. En B-236 se reprodujeron 494 asignaciones, 14622 cambios, 32770 traslaciones y 52088 balances. En B-240 se reprodujeron 96 intervalos, 264 casos, 65840 traslados y 257 pruebas de dos centros. Los códigos normales fueron 0. En las mutaciones se detectaron, respectivamente, $2>0$ en $n=3$ y $1/6>0$ en $n=6$, ambos con código 10.

~~~sh
sed -n '/^~~~python$/,/^~~~$/p' research/packets/franja_cribada/informe.md | sed '1d;$d' | python3 -B -
for p in research/statement_checks/lectura27b/anexo.py research/packets/efectivo/verificar.py
do
  python3 -B "$p"
  python3 -B "$p" --self-test
done
p=research/reviews/lectura_descenso/control.py
python3 -B "$p"
python3 -B "$p" --self-test
python3 -B -O "$p"
python3 -B -O "$p" --self-test
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$p"
git diff --check
git diff --no-index --check /dev/null "$p"
git diff --no-index --check /dev/null research/reviews/lectura_descenso/informe.md
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Mi control produjo las mismas dos salidas en ambos modos. El código de la primera fue 0 y el de la segunda 10.

~~~text
CONTROL_OK H 5001 intervalos 7 filas 6 dos_primos 435 elecciones 914 cambios 105822 vacías 19514 solapamientos 33822 mínimo 6405118396296214
VIOLATION: d=1, H = 5000 sitio perdido [2305843009213693951]
~~~

La inspección estricta del programa dio cero errores y cero avisos. Git no emitió diagnósticos. El código de `git diff --check` fue 0 y el de cada comparación con `/dev/null` fue 1 por diferencia. El control público pasó con 2412 archivos, 482 módulos, 247 lemas y objetivos, 111 investigaciones y 8 reservas.

### Alcance y siguiente paso

B-250 elimina el factor $\log n$ del presupuesto de descenso en su ventana. Falta como dato separado la cota inferior de huecos en el corte inicial. El coste por sí solo no da una separación de supremos ni un tamaño de arranque para ella. Ambas preguntas originales siguen abiertas y la cota de primer orden $1/e$ se mantiene.

El paso concreto de integración es reproducir en serie los dos módulos y [`Edge.cost`](../../../EdgePower.lean#L18) sobre las huellas indicadas. En [`Edge.separation`](../../../EdgePower.lean#L30) conviene comprobar por separado las dos entradas de `Pass.power_scale`. La primera queda cubierta por `Eventually.of_forall cost`. La segunda utiliza los huecos de B-248 y la escala de B-249 para todas las elecciones en el mismo $n$. El dictamen presente solo descarga la primera.
