# B-359 · Lectura independiente de los encuentros en un arco

Codex, `lectura_arcos359`, lote 268 de Erdős 688. Revisé los §§1–8 y (1)–(23) del [informe de `arcos_incidencias`](../../packets/arcos_incidencias/informe.md) y su [control](../../packets/arcos_incidencias/verificar.py), lote 266 de Codex. Las secciones y ecuaciones sin otra atribución remiten a esa versión.

**Dictamen favorable como prueba escrita en sus dominios.** Con una clase por cada primo de $(M^{0.582},M^{0.5821}]$ en $[1,M]$ y unión de tamaño $o(M)$ a lo largo de una sucesión, eventualmente se pueden exigir juntas (3)–(7), las dos cajas y la separación opcional de §6.2. La tasa de crecimiento de $L$ puede ser arbitrariamente lenta. (20) funciona aun con el mismo primo en muchas aristas disjuntas. En (22)–(23) hay que fijar las aristas con sus dos segmentos. La interpretación de (23) para los términos de las rectas requiere además fijar las diferencias dentro de cada etiqueta.

Hay una precisión de recuento en el ensayo descartado del §2. No afecta al argumento con múltiplos. **Sigue abierta la cota superior uniforme para la primera suma de (5)** y no cambia la cota general $1/e$. Los anexos A–D contienen propuestas propias adicionales, separadas del dictamen. En particular A da una alternativa elemental a Burgess y B refuerza la selección. C y D distinguen dos niveles de información sobre las aristas.

## 1. Qué intenté refutar y cuál es la escala

Intenté romper (10) al fijar un múltiplo y cambiar la lista de terceros con él, forzar $j=0$ en (15) y perder factores del menor al usar en §7.2 filas de la muestra que no pertenecen a la base. También comprobé si la nueva función afín contradecía la exclusión de B-353. Mi criterio de cierre fue aislar el primer fallo sustancial o reconstruir las implicaciones, incluidos los cambios de cuantificadores y la aplicación al exponente.

Tomo $M$ entero, $I=\{1,\ldots,M\}$, $a=0.582$, $b=0.5821$, $r=0.7905$, $\eta=0.0001$, $c=1/100$ exactos. Para cada primo $M^a<p\le M^b$ se elige un único $1\le c_p\le p$ y se usa **toda** la clase $X_p$ en $I$. Pongo $U=\bigcup X_p$. En (1),
\[
 R=M^r,\quad D=R^2/M=M^{0.581},\quad H=M/R=M^{0.2095},\quad
 E=M^\eta,\quad M^{0.2084}=T_-\le T_p=R/p<T_+=M^{0.2085}.
\]
En particular $p>D$, $p q>M$ para etiquetas distintas y $H T_p=M/p$. Un par comparte a lo sumo un sitio.

Para (2) rehice la entrada de [B-333 §1](../../packets/rectas_digitos/informe.md). El producto de los primos de $(m,2m]$ divide a $\binom{2m}{m}\le4^m$. Sumando para potencias de dos da $\sum_{p\le x}\log p\ll x$, y separando en $\sqrt x$ da $\pi(x)\ll x/\log x$. En la factorización de $\lfloor x\rfloor!$, las primeras potencias cuestan $x\sum_{p\le x}(\log p)/p+O(x)$ y las superiores a lo sumo $x\sum_{j\ge2}\log(j)/(j(j-1))$. Por comparación con la integral de $\log t$ se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Al sumar por partes con $1/\log x$ el error en $(M^\alpha,M^\beta]$ es $O(1/(\alpha\log M))$. Resulta $\sum 1/p=\log(\beta/\alpha)+O(1/(\alpha\log M))$ allí, con $0<\alpha\le\beta$. Cada $|X_p|=M/p+O(1)$, así que (2) vale uniformemente. Tomando $L=\lfloor\min(E,\sqrt{M/|U|})\rfloor$, se tiene $L\to\infty$ y $2L|U|=o(M)$. Ese es el coste máximo **en incidencias** de omitir sitios de grado menor que $2L$.

## 2. Activación y levantamiento, (3)–(4) y (8)–(9)

En el ensayo de paso primo sin múltiplos, si se cuentan solo fracciones reducidas estrictamente interiores, la medida exacta es $2c(p-1)/M$. El valor $2cp/M$ de §2 cuenta también el resto cero en el círculo o sirve como equivalente. No interviene en (3) ni en (18). La estrella con $k^2$ hojas tiene cociente $2k^3/(2k^2)=k$, y todo subgrafo no vacío tiene grado mínimo a lo sumo uno.

Ahora $s=pt$ con $T_p\le t<2T_p$. Se buscan $0<h<s$ con $(h,s)=1$ y $|h/s-\theta|\le c/M$, usando $\theta$ uniforme en $[0,1)$. La separación entre dos fracciones reducidas distintas de esa etiqueta es al menos $1/(ptt')>p/(4R^2)>2c/M$. Esto incluye dos numeradores del mismo paso. Dos etiquetas no comparten denominador porque $p q>M>2R$ eventualmente. La separación general $1/(4R^2)$ da a lo sumo $1+8cD$ etiquetas activas por $\theta$. En cada una hay $t$ clases de paso $s$ dentro de $X_p$, con tamaños entre $H/2-1$ y $H+1$.

En una de esas clases, $x=x_0+js$, la oscilación de $\theta x-jh$ es a lo sumo $c$. Al añadir $\rho$ uniforme independiente de $\theta$ el piso es constante salvo en un conjunto de medida a lo sumo $c$. Dos clases prefijadas tras ver $\theta$ se conservan juntas con probabilidad al menos $1-2c$. Una misma ordenada $y(x)=\lfloor\theta x+\rho\rfloor$ sirve para todo encuentro. En la clase conservada $w=h x-s y(x)$ es constante, $|w|\le(1+c)s$ y $w\equiv h c_p\bmod p$. La unidad $h\bmod s$ separa los residuos de los segmentos distintos. Esto prueba (4).

Para $s=pt$, $s'=qt'$ coprimos, elijo un signo y tomo $cD/4\le d\le cD/2$, $(d,ss')=1$. Entonces $h\equiv d(s')^{-1}\bmod s$ determina un único $0<h<s$ y $h'=(hs'-d)/s$ está estrictamente entre $0$ y $s'$ porque $d<s'$. Ambos numeradores son unidades. El arco común mide $2c/M-d/(ss')\ge3c/(2M)$ y no se recorta en los extremos, por $2R=o(M)$. La unicidad por etiqueta hace disjuntos los arcos de ternas distintas para esa pareja y signo.

Para la cota inferior de §3.1 tomo $d=k\ell$, con $D/E<\ell\le D/\sqrt E$ primo. Es único pues $(D/E)^2>D$. Se tiene $k\le cE/2$, $\ell>2T_+$, $p,q>D$. Basta pedir coprimalidad dos a dos entre $k,t,t'$. Sus tres intervalos tienen longitudes $\gg\sqrt E,T_p,T_q$ respectivamente y extremo superior a lo sumo dos veces la longitud. Para un conjunto fijo de primos el resto chino da la densidad producto de $1-3/j^2+2/j^3$ sobre esos primos $j$, con error uniforme tendente a cero. Para cada par de intervalos y $j>B$, la proporción prohibida es $O(1/j^2)$ contando los múltiplos hasta el extremo superior. La cola cuesta $O(1/B)$ y el producto infinito es positivo. Fijando $B$ primero hay $\gg T_pT_q D/\ell$ opciones por $\ell$. La suma de $1/\ell$ tiende a $\log((0.581-\eta/2)/(0.581-\eta))>0$. Así se obtiene (6) antes de la distinción de factores. La medida para la pareja es $\asymp T_pT_q D/M$ y para múltiplos fijados la cota superior es $O(D/M)$, por los $O(D)$ valores de $d$.

## 3. Las dos excepciones del §4

**Base común.** Escribo $\Phi_\theta(u,v)=(u/\sqrt M,\sqrt M(v-\theta u))$. Si $\Phi_\theta(\mathbb Z^2)$ tiene vector no nulo de norma menor que $1/E$, su preimagen $(u,v)$ cumple $0<|u|\le\sqrt M/E$ y $|v-\theta u|\le1/(\sqrt M E)$. Por (3),
\[
 z=hu-sv,\quad z'=h'u-s'v,\qquad
 |z|,|z'|\le 2(1+c)\sqrt D/E,\qquad s'z-sz'=d u\ne0.
\]
Con $s,s'$ fijados hay $O(D/E^2)$ pares de la caja. Cada entero no nulo de la derecha tiene tamaño polinómico y $M^{o(1)}$ divisores uniformemente. En efecto para todo $\epsilon>0$, $j+1\le p^{\epsilon j}$ para todos salvo finitos primos, y en los restantes el cociente se acota por una constante por primo. Se pierden $o(D/M)$ de medida por pareja de múltiplos. Aquí se necesita la cuenta **dentro** de los arcos de la pareja.

En el resto, una base de la red de covolumen uno empieza por un vector mínimo primitivo de longitud $\lambda\ge1/E$. Reduciendo la segunda columna por él, sus componentes tienen módulos a lo sumo $\lambda/2$ y $1/\lambda$. La minimalidad da $3\lambda^4\le4$. La base y su inversa tienen entradas $O(E)$. Las imágenes por $\Phi_\theta$ de los puntos y direcciones tienen normas $O(\sqrt M)$ y $O(R/\sqrt M)$ respectivamente. Tomar coordenadas en esa base es aplicar a los datos iniciales la inversa de una base de $\mathbb Z^2$. Esto prueba las dos cajas por la misma transformación. El método de [B-339 §3.1](../../packets/union_escalas/informe.md) aporta el antecedente geométrico. No se usa su criba.

**Tercera activación.** Fijo $p,q,l$ distintos y, desde el comienzo, $t$ de $p$. Uso $s=pt,\ s'=qt',\ s''=lt''$. Con $d=hs'-h's$ de cualquiera de los signos y $e=hs''-h''s$ resulta
\[
 v=dt'',\quad lv\equiv s'e\bmod s,\quad
 0<|v|\le cDT_l,\quad |e|\le 8cD .
\]
Es (11). La red escalada por $(DT_l,D)$ tiene covolumen $s/(D^2T_l)$ porque $l$ es unidad módulo $s$. Con longitud mínima $\lambda_1$, las rectas paralelas al vector mínimo están separadas por el covolumen dividido por $\lambda_1$. Cada una lleva $O(1+1/\lambda_1)$ puntos en la caja. Si $\lambda_1>\sqrt2$ solo entra el origen, y en otro caso multiplicar da (12).

Para $B=M^{0.0004}$, si $\lambda_1\ge B/D$ hay $O(D/B)$ puntos, pues $DT_l/s\le D/l\le M^{-0.001}$. Cada $v\ne0$ da $M^{o(1)}$ posibilidades de $d$, cada una de medida $O(1/M)$. Si $\lambda_1<B/D$, existe
\[
 lv_0=qt'e_0+s j,\qquad |v_0|\le BT_l,\quad
 0<|e_0|\le B,\quad |j|\le3B .
\]
En efecto $e_0=0$ forzaría $s\mid v_0$ y $BT_l<s$. El tope de $j$ usa $l T_l=R$ y $s'<2R$. Para el $t$ ya fijado, $t'\equiv -s j(qe_0)^{-1}\bmod l$ tiene a lo sumo un representante en su intervalo. Son $O(B^2)$ excepciones, cada una de medida $O(D/M)$. En total la medida a $t$ fijo es
\[
 \ll \frac{D T_q}{M}\left(M^{-0.0004+o(1)}+M^{-0.2076}\right)
 \ll \frac{D T_q}{M}M^{-0.0003}.
\]
Sumar en $t$ da (10). Se puede fijar cualquiera de los extremos, cambiando el signo si procede. La cota usa la suma en el múltiplo opuesto. En el ensayo finito $2(269\cdot5)=257\cdot4+277\cdot6$, con numeradores respectivos $611,467,755$, los dos determinantes desde el primer paso son $-7,7$. La tercera fracción ya concurre en el centro del arco. No se ha supuesto independencia para una terna concreta.

## 4. Factores repetidos, (13)–(16)

En el grafo previo se fija en $p$ un conjunto de $N\le2LM/p$ vecinos distintos. En (13), $J=\lfloor2T_+\rfloor<p$, $p\notin\mathcal Q$ y $0<|u|,|v|\le E<p$. Por ortogonalidad en las unidades la cuenta exacta lleva el factor $\chi(u)\overline{\chi(v)}$. Quitar su fase por la desigualdad triangular da (14). El principal cuesta $N^2J^2/(p-1)$, con $N/p\le 2M^{-0.1639}$.

Cotejé en el PDF de Enrique Treviño, *The Burgess inequality and the least k-th power non-residue*, [arXiv 1412.3062v2](https://arxiv.org/abs/1412.3062v2), la definición de $S_\chi$ de p. 1, el teorema 1 de p. 2 y la tabla 1 de p. 3. Se admiten $p$ primo, carácter no principal, extremo inicial entero no negativo, longitud entera positiva y parámetro entero de $2$ a $10$. Tomo extremo $0$, longitud $J$, parámetro $3$ y $p_0=10^7$, válido eventualmente. La constante tabulada es $2.0197$. Por tanto
\[
 \frac1J\left|\sum_{j\le J}\chi(j)\right|
 \ll J^{-1/3}p^{1/9}(\log p)^{1/3}\ll M^{-0.004},
 \qquad 0.2085/3-0.5821/9-0.004=37/45000 .
\]
El otro segundo momento normalizado cuenta parejas de vecinos iguales módulo $p$, a lo sumo $N(1+M^{b-a})$. Se obtiene $O(N T_+^2 M^{-0.0079})$. Se ha comprobado el uso del enunciado externo. El anexo A permite prescindir de él.

Para dos aristas incidentes con el mismo primo grande, resto los determinantes con coeficientes cruzados $v,u$ de módulo entre $1$ y $E$. Invertir $h_p\bmod s_p$ da $s_p\mid vqt_q-uq't_{q'}$. La diferencia es no nula pues $q$ no divide $u q't_{q'}$. Su módulo es menor que $4ER$, así que el cociente $j$ cumple $0<|j|\le4E$. Es (15). Con $u,v$ intercambiados, (13) cuenta los dos vecinos con sus múltiplos. Una vez dado también $j$, la igualdad fija $t_p=(v q t_q-u q't_{q'})/(jp)$ si resulta admisible. Cobrar otro factor $T_p$ sería incorrecto.

Cada tupla cuesta $O(D/M)$ en medida por una de las aristas. Con $E^3$ elecciones de coeficientes y peso máximo $1/T_-^2$, el exponente en (16) es a lo sumo $-0.0079+3\eta+2(b-a)=-0.0074$. La comparación es válida incluso si los encuentros de ambas aristas están en lugares distintos y en segmentos distintos de $p$.

## 5. Selección simultánea y contenido, (5)–(7) y (17)–(18)

Ordeno cíclicamente las etiquetas en cada sitio de grado al menos $2L$ y tomo las $\lfloor L/2\rfloor$ siguientes desde cada una. No hay duplicación en sentido inverso ni en otro sitio. En el grafo simple previo $\mathcal B$ cada marca aporta grado $2\lfloor L/2\rfloor$, luego $|\mathcal B|\asymp LM$ y $N_p\le L|X_p|\le 2LM/p$ como en (17). Se fija $\mathcal B$ antes de $\theta,\rho$. La probabilidad de conservar una arista, antes de las tres retiradas, es $\asymp T_pT_q D/M$ por el arco y el corte vertical. Al ponderar por $1/(T_pT_q)$, el peso total esperado es $\asymp D|\mathcal B|/M\asymp LD$, como en (18).

* El coste por base excepcional es $o(LD)$ al sumar la cota por pareja con sus pesos.
* Para una arista en $x$, hay a lo sumo $L$ alternativas incidentes por extremo en ese sitio dentro de $\mathcal B$. La pérdida relativa es $O(LM^{-0.0003})$. Más generalmente, fijados $p,t$, en los sitios $x+jpt$, $|j|\le E$, hay a lo sumo $(2\lfloor E\rfloor+1)L$ visitantes alternativos de $\mathcal B$. Se excluye la propia arista. La lista se fija **antes** de recorrer $t'$ y no depende del numerador activo. La versión a $t$ fijo de (10), sumada luego en $t$, cuesta en ambos extremos $O(EL M^{-0.0003})=o(1)$ en proporción a (18). Esto incluye el sitio repetido e impone la separación opcional en el índice del segmento.
* Para las repeticiones de factor en toda la etiqueta, (16) se suma con $\sum N_p=2|\mathcal B|$. El coste es $o(LD)$.

Hay por tanto un mismo $\theta,\rho$ con peso al menos $c_0 LD$. Retirar un segmento malo de $p$ cuesta menos de $c_1 L/T_p$ y retirar una etiqueta mala menos de $c_1L$. En cualquier orden el coste total es a lo sumo $3c_1L(1+8cD)$. Con $c_1>0$ suficientemente pequeño se conserva al menos la mitad del peso. Se obtienen los tres enunciados de (5), con los grados mínimos en la misma selección $\mathcal A$ de aristas,
\[
 \sum_{pq\in\mathcal A}\frac1{T_pT_q}\gg LD,\qquad
 \sum_{q\sim p}\frac1{T_q}\gg LT_p,\qquad
 \sum_{pq\text{ en }v}\frac1{T_q}\gg L \quad(v\text{ de }p).
\] Para $n$ etiquetas y $m$ segmentos se tiene $n\ll M^{0.581}$ y $m\ll M^{0.7895}$. Los grados ordinarios son al menos $c_1LT_-^2$ y $c_1LT_-$ respectivamente. Los márgenes de los exponentes frente a $n^{0.717},m^{0.263}$ son $223/10^6$ y $1523/(2\cdot10^6)$.

En un encuentro entero $(x,y)$ se tiene $w=xh-ys$ para las dos filas del menor. Con $\Delta=h_p s_q-h_q s_p$ los tres menores son, salvo signos, $\Delta,x\Delta,y\Delta$. Por tanto el contenido es $|\Delta|$. La reducción de las fracciones y $(s_p,s_q)=1$ implican $(\Delta,s_ps_q)=1$, y al dividir los menores se obtienen ambas congruencias de (7), incluso módulo el determinante completo. El requisito de posiciones distintas se impone por etiqueta, sin prohibir coincidencias de aristas sin extremo común.

## 6. Afinidad y rango, (19)–(23)

### Comparación con B-353

En [B-353 §§1–2 y 10](../../packets/anclas_rigidas/informe.md) se igualan las funciones afines de los índices originales $t_i=(x-c_i)/p_i$ en todas las marcas de un sitio del grupo. Su [alcance](../../packets/anclas_rigidas/alcance.md) sobre dimensión dos se refiere a la segunda selección de [B-337](../../packets/nucleo_rigido/alcance.md), en $1/(e-1)<a<b<3/5$, con casi todas las marcas y mínimo de grado por sitio tendiendo a infinito. Los certificados de (37)–(40) de B-353 fuerzan la afinidad en pares de esas filas completas. La distinción entre índices y sitios también figura en [B-333](../../packets/rectas_digitos/alcance.md).

Aquí $y(x_0)+h_p j$ es afín en $j=(x-x_0)/s_p$ para **cada segmento** por separado. Sus valores coinciden en los contactos, y las pendientes en $x$ son distintas entre etiquetas. Toda subcolección de las ecuaciones admite esa misma solución. Ni siquiera todas juntas fuerzan la igualdad de las funciones en $x$ entre segmentos de dos etiquetas distintas. Es legítimo reutilizar la identidad de contenido de B-353 con ordenada entera, teniendo en cuenta el signo de $w$. Sería ilegítimo trasladar sus certificados a una variable afín por segmento o deducir una tercera libertad en su sistema original. Tampoco se requiere en B-359 el teorema de exclusión de B-353 para seleccionar las aristas.

### El menor con un mismo primo en varias filas

En §7.2 parto de un grafo simple de a lo sumo $M$ vértices, primos $\ell\ge\sqrt M$ distintos en cada vértice, una matriz entera de altura $\le M^C$, $C\ge1$, y (19) con unidad por arista común a todas las columnas. Fijo una base de filas $F$ de tamaño $k$. Para la muestra independiente $S$ de probabilidades $\alpha_j\in[0,1]$, cada fila de $F$ ve en media $\mu\ge B_0=32(C+2)$ vecinos, con varianza $\le\mu$. Chebyshev da probabilidad $\le4/B_0$ de ver menos de $B_0/2$. Si $b(S)$ es el número de esos defectos en $F$, $\mathbb E b(S)\le4k/B_0$.

Empiezo una nueva base con filas que generan el espacio de las de $S$ y la completo desde $F$. Se añaden al menos $k-|S|-b(S)$ filas sin defecto. Elijo $k$ columnas que dan un menor $\Delta_S\ne0$. Fijado un primo $\ell$, para cada fila añadida buena que tenga arista de ese color hacia $S$ resto el representante entero de su escalar multiplicado por la fila vecina. Si se invierte la orientación se usa la unidad inversa. La vecina puede estar **fuera de la base elegida**. Está en el espacio racional de las primeras filas también al restringir columnas. Restarla no cambia el determinante y el resultado es entero porque se restó la propia fila entera multiplicada por un entero. No se han reducido coeficientes racionales módulo $\ell$.

Las primeras filas no cambian. Para ese $\ell$ cada fila añadida interviene a lo sumo una vez, y se obtienen simultáneamente tantas filas divisibles por $\ell$ como aristas cobradas con ese primo. Se vuelve al determinante original para cada primo y se multiplican las potencias coprimas. Con $k\le M$, Hadamard da
\[
 M^{(B_0/4)(k-|S|-b(S))}\le|\Delta_S|\le M^{(C+1)k}.
\]
La desigualdad inferior es trivial cuando el exponente es negativo. Para $k>0$ las hipótesis obligan a $M>1$. Tomando logaritmos y esperanzas,
\[
 (1-4(C+2)/B_0)k\le\sum_j\alpha_j.
\]
El coeficiente es $7/8$, suficiente para (20), e igualmente vale para rango cero. En §7.4 la columna constante junto a $23I_{400}$ da rango $400$ y $2\sum\alpha=384$ sin la distinción local. Las $k$ copias del segundo ejemplo tienen rango $k$, grado $k$ y $\sum\alpha=192k$, con la distinción. Son contrastes del lema abstracto.

### Aplicaciones

En (21) todos los vectores enteros acotados se pueden poner como columnas. Por (7) sirve el mismo escalar $s_v/s_{v'}$ en todas y por (6) $\ell>M^{0.5809}>\sqrt M$. Hay menos de $M$ filas eventualmente. Con $\alpha_v=B_0/(c_1 LT_p)$ la suma vecinal es al menos $B_0$ por el tercer grado de (5), mientras que $\sum\alpha_v\le 2B_0 n/(c_1 L)$. Esto prueba (22). En etiquetas uso $\alpha_p=B_0/(c_1 L T_- T_p)$, con suma vecinal al menos $B_0 T_p/T_-$ por el segundo grado. Esto da (23). En ambas elecciones las probabilidades son menores que uno eventualmente.

Los términos $w_v$ tienen altura permitida, al igual que las diferencias de dos realizaciones tomando $C=2$. La proyección sobre una base de coordenadas del dual es inyectiva en el espacio generado. En la segunda aplicación a dos realizaciones, las diferencias internas a cada etiqueta han de conservarse para que el incremento sea único por etiqueta. Todos estos argumentos requieren el mismo conjunto de aristas con sus pares de segmentos y los mismos pasos y numeradores. La dimensión de la envolvente racional no proporciona por sí sola una familia grande de realizaciones.

## 7. Consecuencia exacta para Erdős 688

Si se acotase uniformemente por $O(D)$ el peso total de las familias descritas en §1.3, sin presuponer (5), se contradiría $L\to\infty$ en toda sucesión con $|U|=o(M)$. Por el mínimo finito en cada tamaño habría $\delta>0$ con $|U|\ge\delta M$ eventualmente para **toda** elección de la franja. Verifiqué el paso de [B-324 §1](../../packets/descuento_general/informe.md) y B-333 §1 con las longitudes reales de las filas.

Con $e_9=\sum_{i=0}^9 1/i!$ se tiene $a(e_9-1)-1=241/6048000>0$. Sirven $u=0.367880$ y $v=0.367882$, pues $u e_9>1$ y $v<a/(1+a)$. En $[1,N]$ con corte fijo $0<z<1/e$ incorporo al final los primos $N^u<l\le N^v$. Si su clase empieza en $x_l$, su longitud entera es $M_l=1+\lfloor(N-x_l)/l\rfloor=N/l+O(1)$. Por $a(1-v)>v$, cada primo $M_l^a<p\le M_l^b$ es anterior y admisible. Cubre exactamente los índices $i\equiv1+(c_p-x_l)l^{-1}\bmod p$ entre $1$ y $M_l$. Se descuentan al menos $\delta M_l$ posiciones en la fila de $l$, una vez por sitio en esa fila. Se pueden cobrar en otra fila posterior aun si las posiciones originales se repiten. Cada sitio de grado $d>0$ contribuye a $d-1$ descuentos en total. Resultaría
\[
 W/N\ge\delta\log(v/u)-o(1),\qquad
 \limsup_N\varepsilon_N\le\exp(-1-\delta\log(v/u))<1/e .
\]
En efecto la capacidad es $(-\log z+o(1))N$ y se excluye todo $z$ fijo entre la cantidad de la derecha y $1/e$. Toda cobertura a un corte mayor se extendería a ese $z$, preservando el extremo inferior estricto. A la inversa, con cortes tendiendo a $1/e$ y $o(N)$ huecos se tendría $W=o(N)$ y una unión de densidad decreciente en alguna sucesión de filas por el mismo recuento y $\log(v/u)>0$. La exclusión de esas uniones sigue pendiente. Ni la ganancia estricta ni $0.36$ se han obtenido.

## Anexo A · Alternativa elemental a Burgess en (13)

Propuesta de esta lectura. Adapto la cuenta de productos y Hölder de [B-330 §2.2](../../packets/vecinos_fijos/informe.md). Aquí el intervalo empieza en uno y se puede incluir al carácter principal. Pruebo directamente
\[
 \#(13)\ll N T_+^2 M^{-0.054}.
 \tag{A}
\]

Escribo $A_\chi=\sum_{q\in\mathcal Q}\chi(q)$, $B_\chi=\sum_{1\le j\le J}\chi(j)$ y $\mathbb E_\chi$ para la media sobre todos los caracteres. En (14) aplico Hölder a $|A_\chi|^{4/3}$ y $|A_\chi|^{2/3}|B_\chi|^2$. Sale
\[
 \#(13)\le
 (\mathbb E_\chi |A_\chi|^2)^{2/3}
 (N^2\mathbb E_\chi |B_\chi|^6)^{1/3}.
\]
La ortogonalidad se obtiene, por ejemplo, sumando la serie geométrica en el grupo cíclico de unidades. El primer momento entre paréntesis es $\le N(1+M^{b-a})$. En el sexto momento se comparan dos productos de tres enteros de $[1,J]$. Fijada la primera terna, hay $\le1+J^3/p$ enteros posibles para el segundo producto, cada uno con a lo sumo $\tau(m)^2=M^{o(1)}$ descomposiciones ordenadas. Como $3\cdot0.2085>0.5821$, resulta
\[
 \mathbb E_\chi |B_\chi|^6\ll J^6 M^{o(1)}/p,\qquad
 \frac{\#(13)}{NJ^2}
 \ll M^{o(1)}
       \left(\frac{N(1+M^{b-a})^2}{p}\right)^{1/3}
 \ll M^{-1637/30000+o(1)}
\]
para $N>0$. Aquí $N/p\le2M^{-0.1639}$. La cuenta es vacía para $N=0$. Esto da (A) y permite mantener todo (15)–(16) sin la estimación externa. No se afirma una cota para caracteres individuales.

## Anexo B · Separación en las dos escalas y grados comparables

Propuesta de esta lectura bajo las mismas hipótesis de (1)–(7). Se pueden añadir simultáneamente, escribiendo $m_p$ para los segmentos de $p$ y $V_p$ para sus vecinos en el grafo final,
\[
 \begin{split}
 n&\asymp D,\qquad m_p\asymp T_p,\qquad
 \#\{p\text{ retenido}:P<p\le2P\}\ll D/\log M\quad(P>0),\\
 \sum_{q\in V_p}1/T_q&\asymp L T_p,\qquad
 \sum_{pq\text{ en }v}1/T_q\asymp L\quad(v\text{ de }p).
 \end{split}
 \tag{B1}
\]
Para dos aristas $pq,pl$ en $p$ exijo, con una constante fija $\kappa>0$,
\[
 |x_{pq}-x_{pl}|/p>
 \frac{\kappa H}L\max(1/T_q,1/T_l).
 \tag{B2}
\]
Cuando usan el mismo segmento exijo también (B2) con divisor $s_p$ en lugar de $p$. El lado derecho es al menos $\kappa M^{0.001}/L$, eventualmente mayor que $E$.

### B.1. Tercera activación sin pérdida subpolinómica en el término principal

Fijados $p,q,l,t$ como en §4.2, la medida allí, sin exigir factor grande, es
\[
 \ll \frac{D T_q}M\,\frac D l
     =\frac{D T_q}M\,\frac{T_l}H .
 \tag{B3}
\]
Para probarlo conservo los dos múltiplos $t',t''$ en la red
\[
 \{(d,e)\in\mathbb Z^2:l t''d\equiv q t'e\bmod s\},\qquad s=pt .
\]
Tiene índice $s$ por $(qt',s)=1$. Denoto por $\lambda$ su mínimo euclídeo sin escalar. La caja $|d|,|e|\le D$ tiene $O(1+D/\lambda+D^2/s)$ puntos por el argumento de (12). Cada par de determinantes da a lo sumo $O(1/M)$ de medida por (9). Para $\lambda\ge s/D$ basta el término $D^2/s$, que también absorbe el uno.

Para $1\le V\le s/D$ cuento los $(t',t'')$ con $\lambda\le V$. Un testigo $(i,j)$ tiene $ij\ne0$. Si $i=0$ se tendría $s\mid j$ y si $j=0$ se tendría $s\mid t''i$, imposible para $0<|t''i|\le2T_+s/D<s$. Escribo $X=t''i$, $Y=t'j$. Cuento en la caja $|X|,|Y|\le2T_+ V$ los puntos de la red $lX\equiv qY\bmod s$. Esta tiene índice $s$ y mínimo $\gg T_-$. En efecto $lX-qY$ o bien tiene módulo al menos $s$ o bien se anula y, fuera del origen, obliga a $q\mid X,\ l\mid Y$ con ambos no nulos. Cada par no nulo procedente de un testigo da $M^{o(1)}$ posibilidades para los dos múltiplos por divisibilidad. El número buscado es, por tanto,
\[
 \ll M^{o(1)}
   \left(1+\frac{V T_+}{T_-}+\frac{V^2 T_+^2}{s}\right).
\]
Sumando $D/\lambda$ para $\lambda<s/D$ por intervalos diádicos, con el último truncado, el coste adicional es
\[
 \ll M^{o(1)}(D+D T_+/T_-+T_+^2)
 \ll M^{0.5811+o(1)}.
\]
El presupuesto $T_q T_l D^2/s$ es al menos $\tfrac12 M^{0.7883}$. Absorbe ese coste incluso con las pérdidas del divisor. Al dividir por $M$ y usar $T_l/s\le1/l$ queda (B3).

### B.2. Retirar solo la arista más ligera

Parto de (18), antes de las podas finales. Para cada par que infrinja (B2) en cualquiera de las dos métricas, ordeno $T_q\le T_l$ y retiro $pl$, de peso menor. Puedo señalar todas las retiradas antes de realizarlas. Para $pq$ y $t$ fijos hay $O(L+\kappa H/T_q)$ competidoras de $\mathcal B$ en total. En efecto se miran los sitios $x_{pq}+jp$ y $x_{pq}+jpt$ con $|j|\le\kappa H/(L T_q)$, cada uno con a lo sumo $L$ aristas en $p$. Esto cubre las posiciones repetidas. La suma del coste se calcula cargando la pérdida de $pl$ a $pq$. Por (B3), para una competidora, la medida multiplicada por el peso retirado es a lo sumo
\[
 \ll \frac{D T_q}M\,\frac1{T_pT_q}
        \frac{T_l}H\frac{T_q}{T_l}
 =\frac{D T_q}M\,\frac1{T_pT_q}\frac{T_q}H .
\]
Sumando competidoras y los $O(T_p)$ valores de $t$ el coste por $pq$ y extremo es $O((\kappa+LT_+/H)D/M)$. Se elige primero $\kappa$ suficientemente pequeño, pues $LT_+/H\le M^{-0.0009}$. Las retiradas de §4.1 y (16) conservan sus costes. Sigue quedando en esperanza $\gg LD$.

En el índice del segmento, los intervalos centrados en los contactos de radio $\kappa H/(2L T_q)$ son disjuntos y caben en un tramo de longitud $O(H)$. Esto da $\sum_{pq\text{ en }v}1/T_q\ll L$ y, sumando, $\sum_{q\in V_p}1/T_q\ll L T_p$. Cada etiqueta cuesta ahora a lo sumo $O(L)$ en peso de (5).

### B.3. Control por escala antes de fijar el arco

Parto la franja en intervalos diádicos disjuntos $I_j$ y escribo $\mu_j=\sum_{p\in I_j}1/p$, $Z_j$ para el número de activaciones (3) en $I_j$ antes de cualquier retirada. Se tiene $\max\mu_j\ll1/\log M$ por la cota de $\pi$ y $\sum\mu_j=O(1)$. Un primo se activa con probabilidad $O(D/p)$ contando sus fracciones. Para dos primos, incluso sin coprimalidad de los pasos, se tiene probabilidad $O(D^2/(p q))$. En efecto, a pasos fijos $s,s'$ y $g=(s,s')$, el determinante es un múltiplo no nulo de $g$ de módulo $\le8cD$. Para cada valor hay a lo sumo $g$ numeradores de la primera fracción pues la congruencia los fija módulo $s/g$. El segundo queda determinado. Son $O(D)$ parejas, de medida $O(1/M)$ cada una. Se suman los múltiplos y se usa $T_pT_q D/M=D^2/(p q)$.

Así $\mathbb E Z_j^2\ll D\mu_j+D^2\mu_j^2$. Si se quitan las etiquetas de las escalas donde $Z_j>A D/\log M$, el número esperado de etiquetas quitadas es
\[
 \le\frac{\log M}{A D}\sum_j\mathbb E Z_j^2\ll D/A .
\]
Por B.2 el coste esperado es $O(LD/A)$. Tomo $A$ fijo suficientemente grande. Ahora se fija el arco y el corte común y se hace la poda de §6.3 con constante suficientemente pequeña. Las cotas superiores se preservan. El peso total $\gg LD$ obliga a $n\gg D$, y la cota inferior por etiqueta junto a la superior por segmento obliga a $m_p\gg T_p$. Cualquier intervalo de razón dos toca a lo sumo dos escalas diádicas. Esto demuestra (B1). En particular $\sum_p 1/T_p\ll D/(T_-\log M)$ por suma geométrica, lo que en esta selección permite dividir también por $\log M$ el último tope $O_C(n/(L T_-^2))$ de (23).

## Anexo C · Recuperación de las clases cuando se conoce el reparto en segmentos

Propuesta de esta lectura. En una familia de (1) y (3)–(7) fijo $s_p,h_p$, las aristas entre etiquetas y la partición de las aristas de cada etiqueta según el segmento en que inciden. **No fijo los residuos de esos segmentos ni las diferencias de sus términos.** Para todas las realizaciones por clases verdaderas existe una misma lista de
\[
 O\left(\frac{n}{L T_-}\right)
 \tag{C1}
\]
etiquetas cuyos $c_p$ determinan todos los $c_p$ y las posiciones $x_{pq}$. En esta afirmación se pueden desconocer $\theta,\rho$. Si se fijan también, los mismos datos determinan todos los $w_v$. Cada $c_p$ de la lista se lee en un solo $w_v$ de $p$ por (4). Es una afirmación de determinación de realizaciones enteras, distinta de acotar la dimensión de un espacio lineal.

### C.1. Cuántos segmentos ya localizados permiten cambiar una clase

Supongamos conocidas las clases de un conjunto $K$ de etiquetas. La posición de cada arista entre dos de ellas queda fijada por el resto chino y la longitud $M$. Para recuperar $p\notin K$, cuento los vecinos $q\in K$ para los que la arista $pq$ usa en $q$ un segmento que ya contiene alguna arista $qr$ con $r\in K$. El sitio $x_{qr}$ fija ese segmento módulo $s_q$.

Si en dos realizaciones que coinciden en $K$ cambia $c_p$, el desplazamiento del contacto $pq$ es $s_q j_q$ con $0<|j_q|\le M/s_q$ en cada uno de esos vecinos. Poniendo $\Delta_{pq}=h_p s_q-h_q s_p$,
\[
 \Delta_{pq}j_q\equiv h_p(c'_p-c_p)\bmod p,\qquad
 0<|\Delta_{pq}j_q|\le(cD/2)H=cR/2 .
\]
Los enteros de la izquierda son distintos al variar $q$. Una igualdad exigiría que el mismo entero no nulo fuera divisible por dos primos distintos de (6), de producto mayor que $(D/E)^2\gg R$. Por la longitud del intervalo y el residuo común hay a lo sumo $1+cT_p$ vecinos así. **Más** de esa cantidad basta para determinar $c_p$.

### C.2. Una sola lista para todas las realizaciones

Por (5), con el $c_1$ de la poda, cada segmento tiene al menos $c_1 L T_-$ vecinos distintos y cada etiqueta al menos $c_1 L T_p T_-$ vecinos distintos. Desde las ya conocidas $K$, en el conjunto $V$ restante tomo dos muestras independientes $A,B$ de probabilidad $f=16/(c_1 L T_-)<1$ por etiqueta y muestra. Añadiré las clases de $A\cup B$ a los datos. En el primer paso $K$ es vacío.

Para cada $p\in V$, en cada vecino $q$ la probabilidad de que el segmento que recibe $pq$ carezca de vecinos en $K\cup A$ es a lo sumo $e^{-16}$. Por Markov la probabilidad de que fallen más de la mitad de los vecinos $q$ de $p$ es a lo sumo $2e^{-16}$. En caso favorable, tras fijar $A$, cuento entre los que pasan a los $q$ pertenecientes a $K\cup B$. La media es al menos $f c_1 L T_p T_-/2=8T_p$ y la varianza es a lo sumo la media por independencia en los distintos $q$. Por Chebyshev la probabilidad de que haya a lo sumo $1+c T_p$ es $o(1)$ uniformemente. Si $p$ mismo entra en una muestra ya se conoce, y si no entra, el vecino de cada segmento que sirvió en el primer paso es distinto de $p$.

Por tanto, tras aplicar C.1 con $K\cup A\cup B$, quedan en esperanza menos de $|V|/8$ etiquetas sin determinar. El coste esperado de las dos muestras es a lo sumo $2f|V|$. Hay una elección que deja a lo sumo $|V|/2$ sin determinar y cuesta a lo sumo $8f|V|$, por Markov en ambas cuentas. Se agregan a $K$ las etiquetas de las muestras y todas las deducidas. La suma geométrica da (C1). Las decisiones usan los parámetros, el grafo y su reparto, sin consultar los valores de las clases. Para la deducción basta comparar dos realizaciones que coinciden en la lista, sin tener que encontrar una realización nueva.

Recuperadas las clases, cada arista fija un sitio y cada segmento tiene alguna arista. Si $\theta,\rho$ siguen libres, para cada sitio $x$ el valor $\theta x+\rho$ varía en un intervalo de longitud a lo sumo $1+2c<2$ por (3). Hay a lo sumo dos rectas de cambio de piso por sitio en el plano $(\theta,\rho)$. Son $O(M)$ rectas, con $O(M^2)$ caras contando las de todas las dimensiones, pues cada recta se divide en $O(M)$ trozos al insertarla. Así quedan a lo sumo $O(M^2)$ vectores de términos por vector de clases. Nada de esto acota el rango de todas las soluciones abstractas de (21).

## Anexo D · Si solo se conocen las parejas de etiquetas

Propuesta de esta lectura. Se puede omitir incluso la partición en segmentos a cambio de una lista de posibilidades por clase. Mantengo (1) y un grafo simple de etiquetas con el segundo grado de (5). En esta sección llamo $N_p$ al grado ordinario **de ese grafo** y $N_*=\min N_p\gg L T_-^2$. Basta que cada arista represente una intersección real de las clases en $I$. No se necesitan los pasos compuestos, los numeradores ni los factores.

Hay una misma muestra $S$ de $O(n\log M/N_*)$ etiquetas tal que, al conocer sus clases, las opciones para cada $c_p$ exterior están contenidas en una progresión módulo $p$ de longitud
\[
 1+O\left(\frac{M}{p N_p}\right)
 \le 1+O\left(\frac{M^{0.0011}}{L}\right).
 \tag{D1}
\]
La dirección de la progresión, cuando se necesita, se puede elegir en función solo de las etiquetas y el grafo. En particular el número de vectores posibles de clases para el grafo es $\le(C M^{0.0011}/L)^n$ para alguna constante fija $C$. Para esta última cuenta se usa $L\le M^{0.0001}$ y $M^{b|S|}=\exp(o(n))$. El grafo sigue siendo un dato.

### D.1. Compatibilidad simultánea de dos desplazamientos

Un vecino $q$ acepta $d\bmod p$ si existe un entero $z_q(d)$ con
\[
 q z_q(d)\equiv d\bmod p,\qquad |q z_q(d)|\le M-1 .
\]
Es único porque $p q>2M$ eventualmente. Esto se aplica a la diferencia entre dos posiciones de contacto si se mantiene la clase de $q$. Elijo $S$ por muestreo independiente con probabilidad $20\log M/N_*$. Pido que toque para cada $p$ su vecindario y, para cada $d$, el conjunto de vecinos que lo rechazan siempre que éste tenga al menos $N_p/4$ elementos. Hay a lo sumo $2M^2$ pruebas, con probabilidad de fallo individual $\le M^{-5}$. Por unión y Markov para el tamaño se consigue lo pedido.

Fijo $p$ y llamo $Y$ al conjunto de los $d$ aceptados por todos sus vecinos de $S$. Si $d,e\in Y$, el conjunto $Q$ de vecinos que aceptan ambos contiene a los de la muestra y tiene tamaño al menos $N_p/2$. Los dos vectores $(z_q(d))_{q\in Q}$ y $(z_q(e))_{q\in Q}$ son linealmente dependientes sobre $\mathbb Q$. En efecto, de ser independientes tomo $K=M^{1-a}$, $h=\lfloor p/(16K)\rfloor$ y
\[
 B=\{id+je\bmod p:0\le i,j\le h\}.
\]
Una colisión daría en cada $q$ una combinación entera de los dos desplazamientos, de módulo $\le2hK<p$, divisible por $p$. Esto contradice la independencia. Luego $|B|=(h+1)^2\gg M^{0.328}$. Pero para cada $q\in Q$ los residuos $q^{-1}B$ están en $[-p/8,p/8]$ módulo $p$. El coeficiente de Fourier sin normalizar de $1_B$ en $q^{-1}$ tiene módulo al menos $|B|/2$ por la parte real. Hay al menos $|Q|/(1+M^{b-a})$ frecuencias distintas. Por Parseval, cuya suma de cuadrados es $p|B|$,
\[
 |B|\le 4p(1+M^{b-a})/|Q|\ll M^{0.1654},
\]
contradicción. Aquí se usó $N_p\gg L T_p T_-\gg M^{0.4168}$.

### D.2. Una progresión corta y común

Si $Y=\{0\}$ ya se tiene unicidad. En otro caso, al restringir al vecindario no vacío de la muestra, todos los vectores son múltiplos enteros de un mismo vector primitivo $v=(v_q)$. Basta dividir uno no nulo por el máximo común divisor de sus componentes y usar Bézout. En un vector no nulo $k v$ se tiene $0<|k|<p$ por el tamaño de las componentes. Así todos los $q v_q$ dan el mismo $\delta\ne0\bmod p$. Por unicidad de los representantes cortos resulta exactamente
\[
 Y=\{k\delta:|k|\le A\},\qquad
 A=\left\lfloor \frac{M-1}{\max_{q\sim p,\ q\in S}|q v_q|}\right\rfloor .
\]
En particular $2A<p$ eventualmente. Aplico D.1 a $\delta,A\delta$. En al menos $N_p/2$ vecinos se cumple $z_q(A\delta)=A z_q(\delta)$, pues la proporción ya está fijada en la muestra. Así los enteros $q z_q(\delta)$ en esos vecinos son no nulos, de módulo $\le(M-1)/A$ y congruentes módulo $p$. Son distintos porque una igualdad implicaría que dos primos distintos de producto mayor que $M$ dividen al mismo entero. Se obtiene $N_p/2\le1+2M/(p A)$ y $A\ll M/(pN_p)$.

Entre las clases de $p$ que tocan las de todos sus vecinos muestreados, tomo una $c_0$ si existe. Las demás son $c_0+k\delta$ con $|k|\le A$. Para cada vecino muestreado $q$, si el sitio inicial es $x_q$, el nuevo ha de ser exactamente $x_q+k q v_q$, y basta que permanezca en $I$. Estas condiciones cortan un intervalo de enteros en $k$, de diámetro a lo sumo $A$ por la componente de valor $|qv_q|$ máximo. Sale (D1) usando $M/(pT_p T_-)=H/T_-=M^{0.0011}$. Otras aristas pueden restringir la lista aún más. En el grafo previo de (17), para una etiqueta con $N_p\gg L M/p$ y todas las clases vecinas conocidas ya habría unicidad por el mismo recuento de enteros aplicado a cualquier $d\ne0$. El grafo posterior a la selección garantiza un grado menor y no he probado allí esa unicidad.

## 8. Evidencia, límites y primer paso siguiente

### Procedencia

Revisión de Codex, 28 de diciembre de 2026 UTC, rama local `r20/lectura_arcos359`, base `f9965884231f6586a285da5412932bec038512a1` y copia `17993fbb99a48c55c8577c9616fd678cc0b8a9de`. Las versiones de estado, prioridad y catálogo son 159/15/330 en ambas. Solo difieren en la reserva. Clave de B-359 `aa34f4f82adcbab138034c181b5758f5ce0fc0a8086b87ecb4368b1abdf8ea14`. Sin remoto configurado. La referencia local `main` se leyó al comienzo en `310c3349aedd835e2a5e8cf6a790cac098cadec0` (159/15/331) y durante el cotejo final en `753785aaec7848cc1877db7348f4f7b48feaa01e` (159/15/332). Los cambios de esa referencia no tocan las fuentes ni los programas aquí usados.

La fuente de producción corresponde a la reserva `e15991ce0cd5660c3496a5cf4bd4d34c1e326e7f`, versiones 158/15/328. Los dos archivos de la entrega coinciden byte a byte con los integrados en `9fb0d646423e3cd8f28db6222194a3b255590574`. Cotejé los SHA-256 con la ficha, el relevo y la fuente del autor. Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo, las reservas y los antecedentes fijados. La lectura del diario, los intentos, las revisiones anteriores y las fuentes auxiliares no fijadas fue dirigida. De B-333 y B-324 usé el §1, de B-337 el dominio de la selección y de B-330 el §2.2 como antecedente de A. La revisión de B-359 es completa. No se repite la auditoría de las selecciones de B-333, B-337 o B-353. Son antecedentes de la comparación. Del PDF local cotejé las primeras páginas para el enunciado externo. No hice consultas externas, ni ejecuté Lean, ni modifiqué el estado.

| Fuente | SHA-256 |
|---|---|
| `research/packets/arcos_incidencias/informe.md` | `9f9d13f9b5b21eea4dd42da558d72de15afa34a5b217c54f0a641da728d82661` |
| `research/packets/arcos_incidencias/verificar.py` | `5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7` |
| Treviño, PDF 1412.3062v2 | `676bb69d2d5d5c422b0cb7f3edc1d265c80ce01655e07d2c5db2b8d399d42321` |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/anclas_rigidas/alcance.md` | `57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c` |
| `research/packets/anclas_rigidas/informe.md` | `811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429` |
| `research/packets/nucleo_rigido/alcance.md` | `8784b79a020a4a77c3e39b754fac52a867f7dc40724619fa0fdb72844c440e00` |
| `research/packets/union_escalas/alcance.md` | `e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5` |
| `research/packets/union_escalas/informe.md` | `6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |

### Comprobaciones

Usé Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia ejecuté en serie los cuatro comandos siguientes por cada ruta de la tabla, con `PYTHONDONTWRITEBYTECODE=1`. En cada hijo fijé `RLIMIT_AS` en 2 000 000 000 bytes, `RLIMIT_CPU` en siete segundos y `timeout=7` en `subprocess.run` al capturar la salida.

~~~sh
python3 "$ruta"
python3 -O "$ruta"
python3 "$ruta" --self-test
python3 -O "$ruta" --self-test
~~~

En los once programas comprobé códigos 0 y 10, los marcadores `CONTROL_OK` y `VIOLATION:` respectivamente, salida de error vacía y coincidencia byte a byte de la salida estándar entre los dos modos de optimización. El mayor tiempo de pared por ejecución fue inferior a 2.7 segundos y el del [control de esta lectura](control.py) inferior a 1.6 segundos.

| Programa | SHA-256 |
|---|---|
| `research/packets/arcos_incidencias/verificar.py` | `5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7` |
| `research/packets/anclas_rigidas/verificar.py` | `08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6` |
| `research/packets/nucleo_rigido/verificar.py` | `9a54d34e0760ff19b8ad2b7b5a4b1708fe5051aac7c7fd39e517cdbd9dd3696e` |
| `research/packets/union_escalas/verificar.py` | `6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793` |
| `research/packets/rectas_digitos/verificar.py` | `210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f` |
| `research/packets/vecinos_fijos/verificar.py` | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` |
| `research/reviews/lectura_anclas353/control.py` | `3aae80689370c6847b514616e2230d3f4efc8da3fd7695ee56e778e1c5f5545b` |
| `research/reviews/lectura_rigidez337/control.py` | `3578010ba359468d2f29008d85fda0a2cb4ba1b853174e87b2d3c2942baf9a8f` |
| `research/reviews/lectura_criba339/control.py` | `edabeab5a749a094a9eea8be5c65ae343e961cfd7a4c6a2507189f927d753d61` |
| `research/reviews/lectura_rectas333/control.py` | `e5f8328346b01b12a1b98d70bb8c0bea008b77c5aacb7170ed5aa10ecd63b847` |
| `research/reviews/lectura_arcos359/control.py` | `2460373b67ab4644d525718fcd3d25a697095fec1731a4752b29951a432a4e56` |

El control del autor reprodujo exactamente sus dos líneas. Sus 666 arcos se recorren en el punto medio para la comprobación vertical. Sus 598 contactos con terceras fracciones cuentan coincidencias de intervalos. Los ensayos de (15) y de menores comprueban cuentas finitas, con parámetros auxiliares.

~~~text
CONTROL_OK (20, Fraction(241, 6048000)) (666, 1816, 598) 106 (285, 36, (400, Fraction(384, 1)))
VIOLATION: pasos, arcos, contenido, repetición, menor
~~~

Salidas de esta lectura, de SHA-256 `7d2730ee694d1664e0dacacab4b53f867e259ec463b9e3a1bfdd2ca30e2ac158` y `c13a1113e70f4ce23070380beda658be26ac6f972b1424116f4f65fbcbd19ee7` contando el salto final.

~~~text
CONTROL_OK (26, '1637/30000') (360, 74, 246) ('263/269', 2, 5) (160, 80) (192, 144) (24, 18, 72) (5, 3)
VIOLATION: Burgess, signo, divisor, altura, anclaje, coeficiente, coste, productos, potencia, dirección
~~~

* Los 26 márgenes racionales incluyen la transferencia y los anexos. Se detecta elevar el ahorro de Burgess a $0.005$ con esos parámetros.
* En otra escala, $M=4096,\ R=1024,\ c=1/16$, uso cinco primos de $257$ a $277$. Por $t$ y signo comparo todos los terceros numeradores en el intervalo con los obtenidos por (11). Hay 360 coincidencias, 74 testigos cortos para el corte auxiliar $B=3$ y 246 vectores en la comparación de B.1 por múltiplos y por divisores. Se detectan la omisión de un signo y la de divisores de una orientación.
* Para los pasos $1076,1799,1355$ y numeradores $189,316,238$, el recorte vertical común en dos sitios funciona en medida $263/269$. Cambiar un término $w$ en una unidad altera el contenido. En C.1, los desplazamientos comunes módulo $269$ son cinco si se usan $257,271$ como pasos y solo el cero si se conservan los segmentos de pasos $1799,1355$. Con los pasos $1028,1662$ del ejemplo de factor repetido quedan cinco.
* El contraste de (15) halla 160 coincidencias entre las dos cuentas, 80 con coeficiente negativo. Se detecta omitir $j=2$ y cargar la arista más pesada en B.2. En 192 cuentas de (13) hay 144 desigualdades estrictas frente a (14). Verifico el paso de Hölder de (A) elevado al cubo mediante las energías enteras. Omitir los productos distintos que se hacen iguales módulo $p$ falla.
* En 24 menores hay 18 casos con un primo cobrado tres veces y 72 usos de filas muestreadas fuera de la base elegida. Entre ellas $(1,1)$ está en el espacio de $(5,0),(0,7)$ sin ser combinación entera. Se detecta perder una potencia de 5.
* En D tomo $p=1000003$, $M=200p$ y nueve primos mayores que $5p$. Dos de ellos ya dan la misma lista de cinco desplazamientos. Quedan tres opciones al imponer el intervalo de los contactos. Alterar una coordenada rompe la dirección común. Las escalas de estos ensayos ilustran las identidades y distinguen sus hipótesis. Las cotas asintóticas requieren los argumentos escritos.

`git diff --check` terminó con código 0 y sin diagnósticos. Para incluir también los dos ficheros nuevos, ejecuté `git diff --no-index --check /dev/null RUTA` en ambos. El código 1 indicó diferencia con el vacío y no hubo diagnósticos de espacios. `python3 tools/check_public.py` terminó con código 0 en esta copia y dio `3162 archivos, 531 módulos, 331 lemas y objetivos, 219 investigaciones y 4 reservas. Control local OK.`

### Límite y siguiente ensayo

La selección de B-359 no controla el peso desde arriba. En los anexos, C conoce qué aristas de cada etiqueta usan el mismo segmento y D solo conoce el grafo de etiquetas. En ambos casos se conserva el grafo como dato de partida. **Primer ensayo siguiente.** Una vez fijada la muestra de D, para cada $p$ con alternativas compararía dos de sus clases en los vecinos $q$ que mantienen la suya. Con las mismas direcciones de (3) y los factores de (6), si la pareja sigue usando el mismo segmento físico de $q$, la cuenta de C.1 permite a lo sumo $1+cT_p$ vecinos así. Se trata de acotar simultáneamente los cambios de segmento en los demás vecinos mediante las progresiones de D.2 y las dos separaciones de B.2, permitiendo que cambie el reparto. La prueba actual no excluye esas reasignaciones y tampoco determina las parejas de etiquetas desde las direcciones.
