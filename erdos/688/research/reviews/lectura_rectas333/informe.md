# B-333 · Dictamen independiente sobre las rectas y los borrados

**Objeto.** Codex, agente `lectura_rectas333`, lote 228, 27 de diciembre de 2026 UTC. Revisión de la [prueba de rectas_digitos](../../packets/rectas_digitos/informe.md) y su [control de autor](../../packets/rectas_digitos/verificar.py). Las referencias numéricas entre paréntesis son las de esa prueba.

**Pregunta y regla de parada.** Para $1/(e-1)<a<b\le 2/3$ fijos, una clase arbitraria por primo de $(M^a,M^b]$ y $M\to\infty$, ¿obliga $|U|=o(M)$ a que casi toda la masa esté en los grupos de (27), incluso con (31) y (32)? Mi primer ensayo fue buscar en el plano tangente una excepción con normal isótropa y forzar el colapso de una etiqueta en su propia característica. Un fallo de signo en los costes o una identificación indebida de dos sitios en el cuerpo bastaría para invalidar esa deducción. El criterio de cierre es reconstruir §§1–8 o aislar el primer fallo y reparar lo posible. La exclusión de los grupos corresponde a B-337.

**Dictamen favorable como prueba escrita a (1)–(32) en sus dominios.** Destaco tres precisiones. En (30) se fija el espacio de soluciones antes de retirar incidencias. En (32) se trabaja en los índices de cada progresión y se separan los sitios enteros aunque tengan la misma imagen. En (26) el coste $N^{3/2}$ es despreciable hasta $b=2/3$ inclusive gracias al factor logarítmico de la cuenta de primos. La deducción termina en una condición necesaria. Sigue sin probarse una densidad positiva uniforme para las clases libres y sigue vigente $\limsup\varepsilon_n\le 1/e$.

## 1. Escalas y traslado al problema 688

En todo lo que sigue $1/(e-1)<a<b<1$ son fijos, salvo la restricción adicional indicada en cada paso. Escribo $X_p=[1,M]\cap(z_p+p\mathbb Z)$, $K_p=|X_p|$, $S=\sum_pK_p$ y $U=\bigcup_pX_p$. Como $a>1/2$, dos filas con primos distintos se cortan en a lo sumo un sitio. Dos sitios distintos de una fila determinan su primo por la misma desigualdad de productos.

Rehice (2). De $\binom{2m}{m}\le4^m$ en escalas diádicas sale $\sum_{p\le x}\log p\ll x$, de donde $\pi(x)\ll x/\log x$ al separar en $\sqrt x$. Los términos con exponente mayor que uno en la cuenta de potencias primas pesan $O(\sqrt x\log x)$. En la factorización de $\lfloor x\rfloor!$ esas potencias aportan a lo sumo $x\sum_{m\ge2}\log(m)/(m(m-1))$ y eliminar las partes enteras de los primeros exponentes cuesta $O(x)$. Al comparar con la integral de $\log t$ se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Abel con $1/\log x$ deja un resto cuya integral desde $x$ hasta infinito vale $O(1/\log x)$. Se justifican los extremos móviles de (2), y $K_p=M/p+O(1)$ da (1) con coste total de redondeos $O(M^b)$.

Para trasladarlo se toma $1/e<c<d<a/(1+a)$ y se ordenan al final los primos $n^c<r\le n^d$. En cada fila se usa su longitud entera $M_r$ y su primer sitio $s_r\in[1,r]\cap\mathbb Z$. De $x=s_r+(i-1)r$ resulta $i=1+(z_p-s_r)r^{-1}\pmod p$. La franja $(M_r^a,M_r^b]$ está íntegramente por encima de $n^d$ para $n$ grande, pues $(1-d)a>d$. Todas sus clases preceden al anclaje en cada corte fijo $0<t<1/e$. La unión de índices ya alcanzados se cobra una vez por fila. Sumando sobre todas las filas, un sitio de grado $j$ paga $(j-1)_+$. Así una cota $|U|/M\ge\delta-o(1)$ uniforme implicaría
\[
  W/n\ge\delta\log(d/c)-o(1),\qquad
  \#\text{huecos}/n\ge 1+\log t+\delta\log(d/c)-o(1).
\]
Los redondeos al sustituir $M_r/n$ por $1/r$ y al calcular la capacidad total $(-\log t+o(1))n$ cuestan, tras normalizar, respectivamente $O(n^{d-1})$ y $O(\pi(n)/n)$. La cota de huecos excluye todo corte en $(\exp(-1-\delta\log(d/c)),1/e)$ eventualmente, y cada corte mayor por extensión de las clases ausentes. Tomar el ínfimo de esos límites superiores respeta el extremo estricto $p>n^t$.

En el ejemplo $(a,b,c,d)=(3/4,99/100,37/100,42/100)$, $\delta=1/5$ daría $\delta\log(d/c)\ge 1/42$ y la serie hasta grado cinco en $43/42$ ya supera $25/9$. Para $b\le2/3$, de $e<11/4$ salen $b/a<7/6$ y $d/c<11/10$. Aun con $\delta=\log(b/a)$ el producto sería menor que $1/60$. Se tiene $\exp(1+1/60)<(68/25)(60/59)<25/9$. Este único traslado rectangular en la franja corta solo aspira a una mejora estricta de $1/e$.

## 2. Reconstrucción de la reducción geométrica del §8

### Selección y presupuesto de sitios

Aquí bastan conjuntos finitos de racionales con intersecciones de tamaño a lo sumo uno. Distingo las $N$ filas iniciales, las $n$ activas de un grupo y los sitios con marcas. En $V(E)$ se cuentan pares de coeficientes $(A_i,B_i)$ que imponen el mismo valor de $A_i+xB_i$ a las filas marcadas en cada sitio común $x$. Se mantiene el par de cada fila al borrar sitios, tal como en (25). Para tratar simultáneamente (26) y (31) pongo $T=\sum_{i\ {\rm activa}} K_i$, $R=\max(2,S(\mathcal A))$ y
\[
 \Psi=|E|-(1-\eta)T-L|U_E|-40Ln^{3/2}-\gamma T\log T.
\]
Tomo $0<\eta<1$, $L\ge2$, $\gamma=0$ para (26). Para (31) uso $0<\eta\le1/2$, $\gamma=\eta/(2\log R)$. El término en $T=0$ se define como cero.

Siempre que el conjunto de todas las incidencias restantes tenga $\Psi>0$, existe un subconjunto **minimal por inclusión** con esa propiedad. Quitar una fila con a lo sumo $(1-\eta)K_i$ marcas o un sitio con a lo sumo $L$ marcas no disminuiría $\Psi$, pues los otros costes son crecientes en enteros no negativos. Ambos tipos de marca superan entonces los umbrales. Además $L(|U_E|+40n^{3/2})<\eta T$. Se extraen todas las filas activas y se reinicia con todas las marcas de las restantes. En la parada, con $\gamma=0$, se obtiene $T\le (L/\eta)(|\bigcup_i X_i|+40N^{3/2})$. Para el refuerzo, $\gamma T\log T\le\eta T/2$ a lo sumo duplica esa cota. Las filas vacías, si las hay en el caso abstracto, pesan cero.

Dividir el grupo elegido en $h,m>0$ filas, $h+m=n$, produce dos potenciales no positivos. Llamando $s,T-s$ a sus masas y $J$ al número de sitios marcados a ambos lados, la diferencia del potencial original y la suma de las partes es
\[
 LJ-40L(n^{3/2}-h^{3/2}-m^{3/2})
 -\gamma\big(T\log T-s\log s-(T-s)\log(T-s)\big)>0.
\]
Por la cuerda entre $0$ y $1/2$ de la función cóncava $1-u^{3/2}-(1-u)^{3/2}$, que en $1/2$ vale $1-1/\sqrt2>1/4$, el paréntesis de potencias supera $\frac12\min(h,m)\sqrt n$. El otro paréntesis alcanza su mínimo en $[K_*,T-K_*]$ en un extremo y allí vale al menos $K_*\log(T/K_*)\ge K_*\log n$. Con
\[
 \Delta=\frac{\gamma K_*\log n}{2L},\qquad z=\sqrt n+\Delta
\]
se obtiene $J>20\min(h,m)\sqrt n+2\Delta$. Es una desigualdad anterior al borrado. Cada sitio retirado afecta a $J$ en a lo sumo uno, incluso si se eliminan muchas incidencias. Aplicada a una fila sola también asegura que conserva más de dos sitios en cualquiera de los borrados admitidos.

### El plano tangente y las rectas repetidas

Reconstruyo la cuenta de triples en la forma necesaria para los dos cuerpos. Se tienen a lo sumo $n$ etiquetas de rectas no puntuales, con menos de $\sqrt n$ etiquetas por plano o a lo sumo $\sqrt n$ en (28). Una marca es un sitio que da un punto de la recta. Exijo solo que cada etiqueta tenga puntos distintos para sus sitios, que las etiquetas de un mismo sitio concurran y que en él no se repita la misma recta. Esto permite puntos iguales para sitios distintos de etiquetas diferentes. Trabajo en $\mathbb Q$ o en $\mathbb F_q$ para un primo $q>4\sqrt n$.

Para cualquier subconjunto restante no vacío, en grado $d=\lceil3\sqrt n\rceil$ se cumple $(d+2)(d+3)>6n$. Hay más monomios que las $n(d+1)$ condiciones para anularse **como polinomio en el parámetro** de cada recta. Sea $F$ no nulo de grado mínimo $1\le D\le 4\sqrt n$ con esa propiedad. Alguna derivada parcial es un polinomio no nulo porque el grado es menor que la característica en el caso finito. Si todas las rectas fueran críticas, esa derivada de menor grado serviría también. Hay por tanto una etiqueta $\lambda(t)=u+tv$ con $G(t)=\nabla F(\lambda(t))$ no idénticamente nulo.

En un sitio de $\lambda$ marcado por al menos tres etiquetas, las tres direcciones proyectivas son distintas, por concurrencia y por la condición local de no repetición. Si $G\ne0$, las derivadas primera y segunda a lo largo de cada una obligan a que pertenezcan al plano vectorial $P=\ker(G^\top)$ y sean ceros de la forma $w^\top H w$, $H$ la matriz hessiana en el punto. Una cuadrática binaria no nula tiene a lo sumo dos ceros proyectivos, contando el de infinito. La restricción es pues nula en todo $P$. En característica distinta de dos, restar las evaluaciones en $v,w$ de la evaluación en $v+w$ da $2w^\top H v=0$ para todo $w\in P$. Así
\[
 G'(t)=Hv\in P^\perp=\langle G(t)\rangle .
\]
La última igualdad usa el emparejamiento no degenerado en el espacio **ambiente**. También vale si $G^\top G=0$ y el propio $G$ está en $P$.

Cada componente de $G\wedge G'$ se anula en esos parámetros y también cuando $G=0$. Si hay más de $3D$ sitios triples, las componentes de grado a lo sumo $2D$ son idénticamente nulas, ya que los parámetros sobre esta etiqueta son distintos. Dividiendo por una componente no nula de $G$ se obtienen cocientes de derivada cero. En forma irreducible $A/B$ con $A\ne0$, $A\mid A'$ y $B\mid B'$ fuerzan constantes por el grado y, sobre el cuerpo primo, por $\deg A,\deg B<q$. Los puntos lisos comparten la misma normal proyectiva. El plano tangente afín queda fijado porque contiene a $\lambda$.

En este caso las demás rectas que dan triples lisos yacen en ese plano, y cada una distinta corta a $\lambda$ a lo sumo una vez. Hay a lo sumo $\sqrt n$ sitios de este tipo y $D-1$ singulares por una componente no nula de $G$. En el otro caso hay a lo sumo $3D$ triples. En ambos cabe el tope $13\sqrt n$. Eliminar una etiqueta baja $\sum_x(\nu(x)-2)_+$ exactamente en el número de sus sitios triples. Repetir con el mismo $n$ prueba (28) y su versión por sitios enteros. Una etiqueta repetida sin marcas también se puede eliminar.

### Aplicación a (27), (31) y (32)

Fijo ahora $Z$ con $|Z|\le z$ y supongo que el núcleo en cuestión tiene dimensión al menos cuatro. En $\mathbb Q$ extiendo $1,x$ a cuatro soluciones independientes y tomo las rectas de §8.2, con primera coordenada $x$. Para (32) vuelvo a las progresiones $x=c_i+p_i t_i$, con $c_i$ su primer sitio. Tomo por cada par marcado en un sitio común fuera de $Z$ la ecuación $u_i+t_i v_i=u_j+t_j v_j$. Reduzco su matriz de **índices** $D_Z$ en un primo $q>\max(4\sqrt n,\max_i K_i)$. Aquí cada etiqueta corresponde a un primo distinto. Las dos soluciones iniciales son $(1,0)_i$ y $(c_i,p_i)_i$ y siguen independientes, pues hay más de $L$ filas y a lo sumo una de pendiente $p_i=0\bmod q$. Completo por dos soluciones $f,g$ y uso las imágenes
\[
 t\longmapsto(c_i+p_i t,\ u_i(f)+v_i(f)t,\ u_i(g)+v_i(g)t).
\]
Una ecuación de plano común sería una dependencia de las cuatro soluciones, por igualdad de sus coeficientes constantes y lineales. Si $p_i=q$ la imagen es una recta con primera coordenada constante o un solo punto. Toda imagen no puntual separa los sitios de su propia fila, pues $0\le t_i<K_i<q$.

Supóngase que un plano contiene $h\ge\sqrt n$ etiquetas. Tomo **todas** las contenidas, incluida la puntual si está dentro. Quedan $m>0$ exteriores. Una recta exterior aporta a lo sumo un sitio compartido con las interiores, por inyectividad en esa fila. Un punto exterior no aporta ninguno. Se tendría $J\le m+\sqrt n+\Delta$, imposible por el corte anterior. En efecto, para $h\le m$ vale $h\sqrt n\ge n$, y para $h>m$ vale $m\ge1$. Esto limita igualmente a menos de $\sqrt n$ las etiquetas de cualquier recta repetida.

Retiro la posible etiqueta puntual después de la prueba de planos. Cuesta a lo sumo $n-1$, ya que cada sitio suyo con marca original requería otra fila y estas vecinas son distintas por la hipótesis de intersección. Entre etiquetas con la misma recta conservo una por **sitio entero**. Para $r$ copias, sumar las pérdidas locales cuesta a lo sumo $\binom r2$, porque cada pareja se cobra en un único sitio como máximo. Su suma es $\le n^{3/2}/2$. Se conservan las etiquetas separadas en el argumento del plano tangente. La posible coincidencia de las imágenes de dos sitios enteros distintos queda así fuera de esta cuenta.

Se habían quitado a lo sumo $n^{3/2}+n\Delta$ incidencias por $Z$. En total (28) da
\[
 |E|\le 2|U_E|+\big(13+1/2+1\big)n^{3/2}+n+n\Delta.
\]
En (27) se omiten $n$ y $n\Delta$. Para (31) y (32), $n\Delta\le\eta T/(4L)\le T/16$ por $nK_*\le T$, $n\le R$, $\eta\le1/2$, $L\ge2$. El término se absorbe en $(1-\eta)T$. En todos los casos esto contradice $\Psi>0$. Se obtiene dimensión a lo sumo tres, simultáneamente para todas las elecciones de $Z$ una vez fijado el grupo.

En $\mathbb Q$ el cambio $(A_i,B_i)\mapsto(A_i+c_i B_i,p_i B_i)$ es invertible, de modo que existe algún menor no nulo de orden $2n-3$. Un primo divide a todos los menores de ese orden exactamente cuando el rango reducido es menor. El argumento modular demuestra (32) con el mismo grupo para todos los primos y borrados. En la franja, $\max_i K_i\le M^{1-a}+1$ y $4\sqrt n\ll M^{b/2}=o(M^a)$, de modo que quedan excluidos los propios $p_i$. La afirmación es sobre el máximo común divisor y ese orden concreto.

### Alcance de los exponentes y de la poda

Con $b\le2/3$ y $N\ll M^b/\log M$,
\[
 N^{3/2}/M\ll M^{3b/2-1}(\log M)^{-3/2}=o(1).
\]
En particular en el extremo la cuenta de primos por cardinal es esencial. Si $|U|=o(M)$, $v=(|U|+40N^{3/2})/M$ tiende a cero. Con $w=\max(v,1/\log M)$, $L=w^{-1/4}$, $\eta=w^{1/4}$ se cumplen los umbrales y se dejan fuera a lo sumo $2vM/\sqrt w\le2\sqrt v M$. El resto de incidencias sin marcar cuesta a lo sumo $\eta S$, y $\sum_{\mathcal B}|U_{E(\mathcal B)}|\le\eta S/L=o(M)$ incluso cobrando varias veces un sitio común a grupos distintos.

En cada grupo $n-1>(1-\eta)K_*$ por las distintas filas vecinas de una sola fila. Por $K_*\ge M^{1-b}-1$ y $R\asymp M$, $\log n/\log R$ queda separado de cero uniformemente y (31) permite al menos $c_b K_*/\sqrt{\log M}$ sitios. El mismo cálculo con $w=\max(v,F(M)^{-2})$ vale para cualquier $F(M)\to\infty$ prefijada, con grupos que pueden cambiar. Además $\sqrt n/K_*\ll M^{3b/2-1}/\sqrt{\log M}=o(1)$ y $\Delta/K_*\le\eta/(4L)$. Incluso los borrados permitidos cuestan una fracción decreciente en cada fila. El espacio solo crece por inclusión. Si empieza con dimensión dos y algún borrado de hasta $\lfloor z/2\rfloor$ sitios eleva la dimensión a tres, fijarlo deja el espacio estable para cualquier borrado adicional de ese tamaño. Si no ocurre, la dimensión dos ya es estable hasta ese tamaño. Con tres de partida hay estabilidad hasta $\lfloor z\rfloor$.

Para $\eta,L$ fijos, si en cada elección ninguna colección de los grupos de (26), disjuntos en filas, alcanza $S-\kappa M$ para algún $\kappa>0$ fijo, la cota del resto fuerza $|U|/M\ge\eta\kappa/L-o(1)$. Esta es la hipótesis cuantitativa que queda abierta.

En (30), con $d\ge3$ fijo, se elige de antemano un subespacio de $V(E)$ que contiene $x$, o todo $V(E)$. Se eligen $d-1$ funciones adicionales a $x$ preservando la independencia de cada $d$-tupla independiente de pendientes. Cada determinante es un polinomio no nulo porque la evaluación por esas formas es sobreyectiva y la columna de $x$ es la de unos. El producto finito sigue siendo no nulo y se puede evitar su conjunto de ceros sobre $\mathbb Q$. En grado $D\asymp_d N^{1/(d-1)}$ con constante alta hay más coeficientes que $N(D+1)$. En una recta de gradiente no idénticamente nulo, cada sitio con rango restante al menos $d$ anula el gradiente al aportar $d$ direcciones independientes. Cuesta a lo sumo $D$ supresiones en esa etiqueta. Se retira y se repite, midiendo los rangos siempre en el espacio inicial. En cada sitio sobreviven las marcas de una cola cuyo rango ya bajó a $d-1$ o menos. El coste $O_d(N^{d/(d-1)})$ es $o(M)$ para $b\le1-1/d$, también en la igualdad gracias al logaritmo. Este paso permite $b=99/100$ con $d=100$, sin extender allí (26).

## 3. Comprobación de los otros argumentos

### Cartas, acarreos y mapas comunes, §§2–3

Cada etiqueta de longitud $k_i\ge2$ tiene una aplicación parcial inyectiva y una carta $A_i$ de tamaño $\le Bk_i$. Uso los pares **ordenados** de puntos distintos admitidos por la carta y el filtro de desplazamientos, el peso $1/(k_i-1)$ y la masa total de éxitos $T$ de (4). Se exige $\sum_i k_i\le C_0M$. Cada primer punto cuesta a lo sumo uno, cada desplazamiento fijado por etiqueta a lo sumo $k_i/(k_i-1)\le2$ por inyectividad. Para (3) se compone con la parametrización polinómica desde el espacio completo, de fibras no vacías equicardinales. El grado se multiplica a lo sumo por $L$. La cuenta de ceros se obtiene separando la última variable y cobrando los ceros del coeficiente principal por inducción.

En §2.1, con cuerpo primo, $q^d\asymp M$ y $d,B,L,R,C_0$ acotados, $|Y|=o(M)$ permitiría un polinomio no nulo de grado $s=o(q)$ que se anulase en las imágenes usadas. Los monomios con exponentes hasta $\lfloor |Y|^{1/d}\rfloor$ dan más incógnitas que ecuaciones. Las cartas donde el polinomio no se anula del todo aportan $\le(Ls/q)\sum |A_i|=o(M)$. En las otras, $r_A(h)>Ls|A|/q$ propaga la anulación al traslado por $h$, y la misma prueba iterada a todos sus múltiplos enteros. Al recorrer así toda la recta, el coeficiente superior $F_s(h)$ es cero. Esos desplazamientos cuestan $\le2Rs q^{d-1}$ y los restantes $\le 2RBLs q^{d-1}$ por el tope de $r_A(h)$. Así $T\gg M$ fuerza $|Y|\gg M$. Para pasar a $|U|$ se requiere el límite global de imágenes por entero. En el ensayo de cifras ordinarias se puede codificar $x-1$ para incluir sin desbordamiento $M=q^d$. Los $2^d$ levantamientos posibles de las diferencias de cifras dan el filtro para las filas completas.

Para (5)–(8) tomo una inyección común $\phi$ con $M\le q^d\le M^{C_2}$, $2\le m\le M$, $E=A\cap\phi(X_p)$ de al menos dos puntos y $S_0$ su traslado que lleva a cero la imagen del menor entero participante. Si $p$ no divide ningún elemento no nulo de $V_m$, el fallo de (7) produciría $s_1+\cdots+s_{m-1}=-s$ para algún $0\ne s\in S_0$. Restando la preimagen mínima en los $m$ sumandos, se obtendría una suma positiva de múltiplos de $p$ en $V_m$. Además $|v|\le mM\le M^2$ limita a $2/a$ los divisores primos de la franja por $v\ne0$. En el subgrupo $H$ generado por $S_0$, una forma lineal no nula sobre $\mathbb F_\ell$ se extiende por una base. Para $g:\mathbb F_q\to\mathbb F_\ell$ lineal no nula, las $q$ formas $u\mapsto g(tu)$ son distintas. Aplicado por coordenadas, cada nivel de la extensión es unión de $q/\ell$ hiperplanos sobre $\mathbb F_q$. Si un nivel contuviera $S_0$, sería el nivel cero por $0\in S_0$ y la forma se anularía en todo el subgrupo generado $H$.

Tras devolver el origen, (3) limita cada masa de fase a $L/(\alpha\ell)$, $\alpha=|E|/|A|$. Si $\ell<8L/\alpha$ basta el primer sumando de (6). En otro caso un arco de radio $\alpha/(8L)$ en vueltas capta a lo sumo $1/8+1/4$. Sobre el complemento se pierde al proyectar al menos $(5/8)8(\alpha/(8L))^2\ge\alpha^2/(16L^2)$, lo que da (8). En el elemento ausente de $(m-1)S_0$, la ortogonalidad obliga a que los caracteres no triviales compensen al trivial. Luego $(m-1)\alpha^2\le16L^2\log |H|$. Junto con $|H|\le M^{C_2}$ esto prueba $\alpha\ll_{C_2}L(1/\ell+\sqrt{\log M/m})$.

Al sumar cifras de $ux+v\bmod q^d$, con $u$ unidad, el acarreo superior se pierde y los otros $d-1$ tienen a lo sumo $2m+1$ opciones cada uno. En $[-mM,mM]$ quedan a lo sumo $2m+1$ representantes por clase. Esto da (9). Para $m=\lfloor M^{a/(2d)}\rfloor$ se excluyen $O(M^{a/2})$ primos, de masa recíproca $O(M^{-a/2})$, y $q\ge M^{1/d}$ controla el otro término de (6). Para $q$ primo el factor de (10) es $O(LM^{-a/(4d)}\sqrt{\log M})$ cuando hay al menos dos imágenes. El máximo con uno cubre las intersecciones unitarias. Al ofrecer todas las bases de §3.1 se pagan $O(M^{1/d})$ mapas, uno por base. Para $d\ge2$ el nuevo $m=\lfloor M^{(a-1/d)/(2d)}\rfloor$ lleva el coste recíproco total a $O(M^{-(a-1/d)/2})$. Son mapas comunes. Restar el inicio y multiplicar por $p^{-1}$ para cada fila por separado cambia ese supuesto.

Para (11), sea $\Gamma$ la gráfica de $\phi$, $D_0=\Gamma-\Gamma$ y $|D_0|\le CM$ con $C$ fijo. Sea $X\subseteq\Gamma$ un minimizador no vacío del cociente $C'=|X-\Gamma|/|X|\le C$. Si $X_y$ es la parte de $X$ que aporta puntos nuevos al añadir $X+y$, la misma traslación añade a la unión de las traslaciones de $X-\Gamma$ a lo sumo $|X-\Gamma|-|(X\setminus X_y)-\Gamma|\le C'|X_y|$. Iterar e inyectar $(u-v,x)\mapsto(x-v,x-u)$ con representación prefijada en $j\Gamma-j\Gamma$ da $|jD_0|\le C^{2j}|X|$. Una familia maximal de traslaciones disjuntas de $D_0$ con centros en $3D_0$ tiene $\le C^8$ miembros porque están en $4D_0$. Sus centros $Y$ satisfacen $3D_0\subseteq Y+2D_0$ por maximalidad y simetría. Entonces $(m+1)D_0\subseteq(m-1)Y+2D_0$ tiene tamaño a lo sumo $m^{|Y|}C^4 M$. Contiene una traslación de $(V_m\times\{0\})+\Gamma$ de tamaño $|V_m|M$ por inyectividad de la segunda coordenada en la gráfica. Resulta $|V_m|\le C^4m^{C^8}$. Con $m=\lfloor M^{a/(2C^8)}\rfloor$, $\ell\le m$ daría los $M$ errores distintos $\ell(x-1)$, imposible por (11).

### Longitudes y fragmentación, §§4–5

Para (12)–(16) hay $J$ espacios con $d_j e_j\le D$ y $Q_j=q_j^{d_j}\le CM$, con $q_j=\ell_j^{e_j}$ y $D$ fijo. Escribo $w=(1+\log(JRCBL\log M))/\log M$ y cobro cada éxito en un solo espacio. Con $\epsilon=1/\log M$, el presupuesto $\sum_i|D_{i,j}|\le RQ_j$ y la cota dos por desplazamiento y etiqueta dan $2\epsilon M$ en espacios pequeños. Los excesos de $|D_{i,j}|$ cuestan $\le\epsilon M$ sumando $k_i$ en los infractores. El último descarte de (14) cuesta $\le\epsilon\sum_i k_i$. Quedan $Q_j\ge\epsilon M/(JR)$, $|D_{i,j}|\le JRC k_i/\epsilon$ y al menos $\epsilon k_i(k_i-1)/J$ éxitos por pareja de etiqueta y espacio retenida. En cada pareja retenida, con $\tau=\epsilon^2/(4J^2RC)$, los desplazamientos débiles producen $\le\epsilon k_i^2/(4J)$ aciertos, como máximo la mitad del mínimo exigido. Se usan al menos $\epsilon k_i/(4J)$ desplazamientos fuertes no nulos.

Sea $H$ el subgrupo aditivo que generan. En grado $s=\lfloor\tau q/(2BL)\rfloor$, $Ls|A|/q\le\tau k_i/2$. Aplicar (3) sucesivamente a polinomios trasladados propaga la anulación de $A$ a $A+H$. El rango de evaluación en $x+H$ para $x\in A$ es por ello $\le|A|$. Los monomios de exponentes $0,\ldots,q-1$ dan el rango completo por los indicadores de punto. Al dividir esos exponentes en tramos de ancho $v=1+\lfloor s/d\rfloor$, cada caja tiene rango $\le |A|$ porque se extrae un monomio fijo y los restantes tienen grado total $\le s$. Como $v>\tau q/(2dBL)$, se obtiene (15) incluso con $s=0$. En una extensión se tiene $|H|=\ell_j^r=Q_j^{r/(d_j e_j)}$, $1\le r\le d_j e_j$. Los logaritmos de los factores de (14)–(15) son $O_D(w\log M)$. Resulta $|\log_M k_i-\theta|\ll_D w$ para $\theta=r/(d_j e_j)$ de una lista fija.

En filas completas $\log_M K_p=1-\log_M p+O(1/\log M)$ uniformemente. Hay un número acotado de ventanas de anchura $O_D(w)$, con masa $O_{a,b,D}(wM)$ por (2) y redondeo $O(M^b)$. Se cobra una vez cada etiqueta y se reponen los descartes. Así se obtiene $T/M\ll_{a,b,D} w$. Para parejas de primos de exponentes $1/3<u<v<1/2$ el resto chino da $n/(pr)+O(1)$ y el producto de tres excede $n$. Fijando $p$ y sumando primero en $r$, el mismo argumento da $O_{u,v,D}(nw)$ con redondeos $O(n^{2v})$, frente a una masa inicial $(\log^2(v/u)/2+o(1))n$ al omitir la diagonal.

En (18) conservo $N\ge M^{\theta+t+\eta}$, $N\le M$, $\theta\ge\theta_0>0$, $0<\eta\le1$ y $1/\log M\le t\le t_0(\theta_0)$. Para $y=M^t$ y $n$ uniforme hasta $N$, llamo $s_y(n)$ a la parte de $n$ con primos hasta $y$ y $\Omega_y(n)$ al número de factores mayores con multiplicidades. La esperanza de $\log s_y(n)$ es $\le\log y+O(1)$, suficiente tras Markov al umbral $t^{9/10}\log M$. Para $z=5/4$ expandir $z^{\nu_p}$ en indicadores de potencias con coeficientes positivos permite usar $\Pr(d\mid n)\le1/d$ sin independencia. El factor local es $1+(z-1)/(p-z)$ para $p>y$. Por (2) el producto es $O(t^{-(z-1)})$ y la cola superior al nivel $z\log(1/t)$ cuesta $O(t^{z\log z-z+1})$.

Fuera de esas dos colas el divisor aporta un factor $e$ sin primos $\le y$ con $\log_M e\in[\theta-t-t^{9/10},\theta+t]$. Para $g(j)=2^{-\Omega_y(j)}$, $g_1(j)=g(j)1_{s_y(j)=1}$, $n=ef$ y $\lambda=z\log2$ se tiene $1\le t^{-\lambda}g_1(e)g(f)$ por multiplicatividad completa, incluso si $e,f$ comparten primos. Para cualquiera de los dos pesos $v$ de §5.1,
\[
 \sum_{j\le Y}v(j)\log j
 =\sum_{m\le Y}v(m)\sum_{p^k\le Y/m}v(p^k)\log p
 \ll Y\sum_{m\le Y}v(m)/m.
\]
Separar en $\sqrt Y$ y mayorar por el producto de Euler da (19). Sus productos para $g$ y $g_1$ son respectivamente $O(\sqrt{\log Y\log y})$ cuando $Y\ge y$ y $O(t^{-1/2})$ para $Y\le M$. Así la media de $g$ en $Y=N/e\ge M^\eta$ es $O(\sqrt{t/\eta})$, trivial también si $Y<y$. Sumando $g_1(e)/e$ en tramos de razón dos, cada uno cuesta $O_{\theta_0}(t^{-1/2}/\log M)$ y hay $O(1+(2t+t^{9/10})\log M)$ tramos. La contribución es $O_{\theta_0}(t^{9/10-\lambda}/\sqrt\eta)$. Ambas potencias $9/10-\lambda$ y $z\log z-z+1$ superan $1/40$ por las series elementales verificadas en el control. Así la proporción con divisor en la ventana es $O_{\theta_0}(t^{1/40}/\sqrt\eta)$, como en (18).

Para (17) se exige además la lista entera de tamaño fijo $R_0$, el tope $\sum_i k_i\le C_0M$ y progresiones de paso $pr_i$. Fijo $\theta$ de (16), $s=C'_D w$, $\eta=s^{1/80}$, suponiendo $s$ pequeño. Cada diferencia con signo cuesta $\le2R_0$. Para $K_p<M^{\theta+2\eta}$ que admiten algún trozo, $\log_M K_p\ge\theta-s$ y (2) limita el pago a $O(\eta M)$ por ese $\theta$. En las demás filas $N=K_p$. Los índices separados por $m<N M^{-s}$ cuestan $O(R_0 N M^{-s})$. Para el resto $m=r_i l$, $1\le l<k_i$, $r_i(k_i-1)\le N-1$ implican $l\ge k_i M^{-s}/2$. Así $|\log_M l-\theta|\le3s$ y $N\ge M^{\theta+3s+\eta}$ porque $3s\le\eta$. Se puede aplicar (18) con $\theta_0=1/D$. Sumando orientaciones y filas, $M^{-s}\le1/\log M$ y $s^{1/40}/\sqrt\eta=s^{3/160}\le s^{1/80}$ dan $T/M\ll_{a,b,D,C_0,R_0} w^{1/80}$.

### Comprobaciones de los §§6–7

Con clases cero las filas son disjuntas. Con centro uno solo se pierde el exceso de ese sitio, de orden $o(M)$. Para elecciones independientes uniformes la esperanza de $|U|/M$ es $1-\prod_p(1-1/p)=1-a/b+o(1)$. Estas pruebas separan la cuestión de la codificación de la densidad de la unión. En (20) se toman $M=q^d$, $q$ primo impar, $d$ impar y $1/d<1-b$. Los bloques completos de $q$ términos pierden en total a lo sumo $qM^b=o(M)$ de incidencias por restos. Para cada $t$, la transformación $B_0+tI$ es invertible porque en cada bloque su determinante es $t^2-\nu$. Las rectas particionan el espacio, permiten completar una biyección global en el ejemplo disjunto y cada diferencia no nula identifica la dirección. El filtro entero solo permite $O(R_0 q M^b)$ por repetición de las mismas diferencias en los bloques de una misma fila.

En §6.1 se conserva $q^d\asymp M$, $1/d<1-b$ y $q$ primo. Las funciones son muestras uniformes independientes. Dos formas no proporcionales dan una aplicación sobreyectiva a dos escalares. Para $N\le q^{d-1}/4$ el número esperado de descartes por ceros y conflictos es a lo sumo $N/q^d+\binom N2(q-1)/q^d<N/2$ para $q$ grande. Una elección conserva la masa necesaria si se parte de $\gg M/q$ formas no proporcionales. Queda sin probar que existan. En §6.2 los pasos son invertibles módulo $q$ para $M$ grande. Al normalizar por $x$, las pendientes valen uno en la identidad. El anulador del núcleo de las ecuaciones $A_k+xB_k-Y_x=0$ es su espacio de filas. Igualar los coeficientes con los de $B_i-B_j$ da los tres conjuntos de condiciones de (21). Un sitio del soporte requiere dos pesos como mínimo y una fila auxiliar requiere tres, pues dos abscisas distintas en un bloque no permiten anular a la vez los momentos de órdenes cero y uno.

Con conexión interna de $h\ge2$ bloques y todas las pendientes normalizadas forzadas a coincidir, los interceptos en $x$ también coinciden. Al quitar el primer intercepto en índices, el rango módulo $q$ es $2h-2$. Las filas de un menor testigo son independientes sobre $\mathbb Q$. Sus cofactores con signos forman un múltiplo entero no nulo de la solución $(b_i-b_1,p_i)$ sin el primer intercepto, primitiva por la presencia de dos primos distintos. Un cofactor de pendiente solo conserva $h-1$ columnas de tamaño hasta $q$ y $h-1$ hasta uno. Por desarrollo del determinante $M^a<(2h-2)!\,q^{h-1}$, sin extenderlo a restricciones procedentes de bloques exteriores.

En (23), para cada $l\ge1$ uso funciones racionales de $U$ afines en todas las filas activas de longitud mayor que $l$. Tomo productos de $l$ funciones que realicen una base de los vectores de pendientes multiplicadas, de rango $R_l$. Añado la constante. En una dependencia miro el grado máximo $l$. En cada fila activa todos los factores de grados hasta $l$ son afines por el anidamiento. Las $K_p>l$ raíces anulan el coeficiente de grado $l$ y dan una dependencia imposible de las pendientes multiplicadas. Así $|U|\ge1+\sum_{l\ge1} R_l$, también para subfamilias decrecientes. Como $\sum_l|\mathcal P_l|=S-|\mathcal P|$ para las filas completas, un promedio ponderado positivo uniforme bastaría. El $3/4$ de la franja numérica daría al menos $(3/4)(8/29)>1/5$. La separación por una sola función racional evita finitos hiperplanos propios pero, junto con la identidad, Vandermonde solo aporta a lo sumo $l+1$ por grado y en total $O(M^{2-2a})=o(M)$.

Por último, en (24) la solución identidad da $v_i=p_i\ne0$ y permite escoger una base de columnas que excluya esa variable. En un menor básico $D\ne0$ de orden $r\le2h-2$ fijo $v_i=D$ y las otras variables libres a cero. Cramer da una solución entera del sistema completo. Si las dos pendientes normalizadas coinciden en toda solución, $p_j D=p_i v_j$ con $p_i,p_j$ primos distintos, de donde $p_i\mid D$. Tras escalar las columnas de pendiente por $1/L_k$ cada fila tiene norma a lo sumo dos. Hadamard da $p_i\le |D|\le2^r\prod_{k\ne i} L_k$, como se requiere. La igualdad solo en un cuerpo finito no justifica ese paso.

## 4. Falsaciones y evidencia independiente

### Un ejemplo que distingue las dos matrices y los dos modos de contar

Tomé $M=149$, $a=7/12$, $b=4/5$ y las seis filas completas de los siguientes pares de primo e inicio
\[
 (19,1),\ (23,20),\ (37,1),\ (53,43),\ (29,10),\ (31,10).
\]
Cada uno pertenece a la franja. Numerando desde cero, las intersecciones son

| Pareja | 01 | 02 | 03 | 04 | 05 | 12 | 13 | 23 | 45 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sitio | 20 | 1 | 96 | 39 | 134 | 112 | 43 | 149 | 10 |

Formé la matriz de nueve filas en doce columnas y calculé simultáneamente los menores de orden nueve por producto exterior de las filas. El máximo común divisor es **1 en los índices** y **856957 en las abscisas**, exactamente $19\cdot23\cdot37\cdot53$. La matriz en índices conserva rango nueve en las seis características propias. En las cuatro primeras filas, los cofactores de la matriz tras quitar el primer intercepto dan el vector primitivo salvo signo. En orden de parejas $01,02,03,12,13,23$ y con orientación del primer miembro al segundo, los pesos $(-7,1,6,-4,-3,-3)/437$ aplicados a las igualdades en abscisas producen $B_0-B_1$. Al reducir en 19, el sistema dual homogéneo ampliado por el objetivo tiene un núcleo de dimensión uno cuyo último coeficiente es cero. Así la relación de abscisas pierde el certificado en esa característica.

En el control de proyecciones marqué solo los dos extremos de cada una de las nueve intersecciones. Ensayé dos borrados por separado sobre $\mathbb F_{19}$. En ambos el núcleo de índices tiene dimensión cuatro. Usé una base que comienza con la constante y la identidad.

* Borrar el sitio 10 convierte la fila 19 en un punto. Al retirarla se pierden cinco marcas. Las rectas de 23, 37 y 53 coinciden. Entre las once marcas restantes sobreviven ocho al quitar repeticiones por sitio entero, justo el coste $\binom32=3$. Si se funden las imágenes aun en sitios diferentes sobreviven solo seis. En particular $20,1,96$ tienen la misma imagen. La pérdida de cinco excedería el cobro por parejas.
* Borrar 112 hace que el 19 dé una recta con primera coordenada constante y diecinueve puntos. Las dieciséis marcas que sobreviven no exigen ninguna fusión.

El umbral $19>\max(4\sqrt6,8)$ se satisface. Los sitios tienen solo dos marcas y falta la positividad de $\Psi$. El ejemplo comprueba la necesidad de distinguir las operaciones locales, sin dar una excepción a (27) ni a (32).

### Rango, derivadas y otros controles

* En (23) calculé el núcleo racional para cada longitud, cerré las pendientes por productos de ese grado y verifiqué aparte la independencia en la unión. Los rangos son $(2,3,5,5,2,1,1,0)$ y se obtienen veinte funciones independientes en veintitrés sitios. Al cambiar $K_i>l$ por $K_i\ge l$, esas seis filas por sí solas aún dan veintitrés funciones independientes. Para que la mutación sea discriminante añadí la fila del 53 aislada, en la que se intentarían alojar cuatro funciones en tres sitios.
* Para (30) usé las primeras cuatro filas, con una etiqueta adicional de una marca en 20 y dos en 112. Los rangos iniciales allí son dos y tres. Retirar en 112 las marcas de las filas 23 y 37, cada vez con rango tres, deja todos los rangos a lo sumo dos en el espacio fijado. Recalcular el espacio con las marcas nuevas eleva a tres el rango en 20.
* Sobre $\mathbb F_5$ probé las $5^6$ matrices simétricas en el plano ortogonal a la normal isótropa $G=(1,2,0)$, con dirección elegida $v=G$. Hay 5000, 3000, 7500 y 125 matrices con cero, una, dos y seis raíces proyectivas, respectivamente. Exigir solo dos direcciones permite $Hv\notin\langle G\rangle$. Entre las 12090 parejas no proporcionales de representantes proyectivos de polinomios de grado hasta tres, ninguna da derivada nula del cociente. Añadir $t^5$ produce un fallo con la constante. Es una prueba local de álgebra. Para el argumento completo en dimensión tres se conserva $q>4\sqrt n$.
* Para (29) cotejé los dos cuadrados con signo de las desigualdades para las 19900 particiones por tamaños con $2\le n\le200$. Para (31) comprobé $T^T\ge n^{K_*}s^s(T-s)^{T-s}$ en masas de prueba para $2\le n\le24$, recorriendo todos los enteros $K_*\le s\le T-K_*$. Doblar la ganancia en el exponente falla.
* En $n=32768$ los siete anclajes del ejemplo de §1 dan 862 descuentos de sus respectivas franjas, frente a 2414 de exceso en la familia formada por ellos y los primos auxiliares usados. El recuento directo por sitios coincide con la asignación al primero. Para $M=149$ calculé $V_2$ por fibras de diferencias en base 13, primero con $x-1$ y luego con $89(x-1)\bmod169$. Cambiar el radio de los errores de $2M$ a $M$ omite el múltiplo $247=13\cdot19$ necesario en el segundo ensayo.
* Para los traslados en extensiones tomé $H=\mathbb F_5^3\times\{0\}$ dentro de $\mathbb F_{25}^4$ y $A=H\setminus\{0\}$. Se cumple (3) con $L=625/124$ por la cuenta de ceros en la cuadrícula de lado cinco. En grado tres los 125 desplazamientos fuertes son exactamente $H$. El rango de evaluación es veinte en ambos conjuntos, calculable sobre $\mathbb F_5$ porque las matrices están en el subcuerpo. El espacio generado sobre todo $\mathbb F_{25}$ tendría $25^3$ elementos. También contrasté 14493 diferencias largas de fragmentos para el paso local de §5.2 y las 81 rectas de (20) en $\mathbb F_3^5$. En la fila de múltiplos de 31 dos bloques consecutivos tienen las mismas cuatro diferencias con signo.

## 5. Procedencia y reproducción

Reserva `b3b4176176551793c04e6df02b0e63e9af6bede7`, copia `e2d8f70b0d4e953d3b387e4be411a6586a363f49`, rama `r20/lectura_rectas333`, versiones 135/15/285. Sin remoto configurado. La prueba de autor entró en `4243eb48917d1498c4c8a347a64e156155fe38c0`. Al cotejar con `main` en `76ee97d63f19dc024161c9ddb0ac7beaaa1f196e`, versiones 136/15/285, permanecían iguales la ficha, reserva y relevo de B-333 y las huellas de las siete fuentes y los dos ficheros en revisión. El cambio de estado corresponde a B-334. En el segundo cotejo, con `main` en `cdddf318a05d9fef0e390fabb3dccdb76c51f25a`, versiones 136/15/287, los cambios de B-335 y B-336 tampoco alteraban la ficha, las fuentes, la reserva ni el relevo de B-333.

Leí íntegros `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, `docs/STATE.md`, `docs/research/bottleneck-brief.md`, el informe y el verificador de B-333 y el alcance de B-324. En el catálogo consulté las fichas y relevos pertinentes. En el diario, los intentos y los antecedentes hice una lectura dirigida. Cotejé las pruebas completas de los pasos usados de [B-324 §1](../../packets/descuento_general/informe.md), [B-308 §3](../../packets/testigos_once/informe.md) y [B-304 §§1 y 7.1](../../packets/cuatro_saltos/informe.md). B-333 reconstruye esos pasos y las estimaciones polinómicas que necesita. El dictamen no depende de la conjetura de Kakeya aritmética. Los antecedentes metodológicos de Dvir, Petridis, Ruzsa, Guth y Katz, y Elekes, Kaplan y Sharir son los atribuidos por el autor. No audité el resto del catálogo ni trabajos externos.

Huellas SHA-256 en `research/packets` salvo la última.

| Fichero | SHA-256 |
|---|---|
| `rectas_digitos/informe.md` | `f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067` |
| `rectas_digitos/verificar.py` | `210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f` |
| `descuento_general/alcance.md` | `c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed` |
| `descuento_general/informe.md` | `f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349` |
| `descuento_general/verificar.py` | `0a867dce319e9d72748b9781f23ed1438d1b693609c075fe5437b78b5b9a0f06` |
| `testigos_once/informe.md` | `79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648` |
| `cuatro_saltos/informe.md` | `3472198abebf29e0f1eba01962b574f9022155e5e35efaf6cad203aec40266e6` |
| [Control del revisor](control.py) | `e5f8328346b01b12a1b98d70bb8c0bea008b77c5aacb7170ed5aa10ecd63b847` |

Linux x86_64, Python 3.12.14, Git 2.56.1. Ejecuté las órdenes equivalentes al siguiente bucle desde la raíz de la copia, mediante `subprocess.run` con límites por proceso de siete segundos de pared y CPU y 2 000 000 000 bytes de espacio de direcciones. En las doce ejecuciones se mantuvieron los códigos y los bytes de ambas salidas al activar `-O`. La salida de errores fue vacía. La prueba normal dio `CONTROL_OK` y código 0, la adversa `VIOLATION:` y código 10. El propio control exige que cada una de sus trece mutaciones dispare su comprobación prevista.

```sh
export PYTHONDONTWRITEBYTECODE=1
for archivo in research/packets/{rectas_digitos,descuento_general}/verificar.py research/reviews/lectura_rectas333/control.py
do
  python3 "$archivo"
  python3 -O "$archivo"
  python3 "$archivo" --self-test
  python3 -O "$archivo" --self-test
done
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_rectas333/control.py
git diff --no-index --check /dev/null research/reviews/lectura_rectas333/informe.md
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_rectas333 --allow-no-receipt --strict-warnings
```

SHA-256 de la salida estándar, incluido el salto de línea final.

| Control | Normal | Adverso |
|---|---|---|
| B-333 | `657f0de310c56ee92e1e9e4786e6707f1ef19fa0b9d1b91e4ae274e6c429cb0a` | `12f5eba420965eba71dc88b4b93d8b43ed8aa2a724c087a85eacd7ea306792c9` |
| Revisor | `4d18daa5d5be8f1d7ca518e245ea18b8122a9169bbeb33d426736eb784628c87` | `6df0bb28e33241ee9cc14ad23436d037be15169fa133ea793eec4a8fc0053ab2` |
| B-324 | `029e2245a1d19cdf01dbaf14f1978092e464a62a02dfca01e9a888928ef060fd` | `83cff0b2521c7fee6e7e5e913a5b9a91b6dc430697377e0e187c6592d91c4677` |

El control de autor detectó `VIOLATION: acarreo 5 3 2 -210 105`. El de B-324 detectó `VIOLATION: masa local 1 2 -7 -2 3/2 1`. Las salidas propias fueron

```text
CONTROL_OK (7, 862, 2414) ([(9, 0), (11, 7)], 125, 20) 14493 (243, 162, 4) ([1, 856957], (-19, -19, -23, 0, -37, -42, -53)) [(1, 5, 11, 8, 6), (19, 0, 16, 16, 16)] ([2, 3, 5, 5, 2, 1, 1, 0], 20, 23) (2, 3) ((0, 5000), (1, 3000), (2, 7500), (6, 125)) 12090 19900
VIOLATION: índice, excepción, escalares, divisor, cuadrado, abscisa, fusión, longitud, espacio, dos rectas, grado, corte, entropía
```

`git diff --check` terminó con código 0. En cada fichero nuevo `git diff --no-index --check` frente al vacío terminó con código 1 por la existencia de diferencias, sin diagnóstico de blancos. El control público dio `2980 archivos, 515 módulos, 307 lemas y objetivos, 195 investigaciones y 5 reservas. Control local OK.` La compuerta del directorio de revisión dio `PASS`, cero errores y cero advertencias. Es un análisis del programa sin recibo. Los cálculos finitos comprueban casos y discriminan mutaciones. La validez general se apoya en la prueba escrita. No ejecuté Lean ni modifiqué el estado.

**Siguiente ensayo concreto.** En un grupo de dimensión racional dos estable, fijar un borrado permitido y reducir en el primo de una de sus propias filas. (32) deja abierta exactamente la caída de rango de $2n-2$ a $2n-3$. Probar si una tercera solución modular independiente obligaría a que al menos $\sqrt n$ etiquetas quedaran en una misma recta del plano al dibujar la identidad y esa solución. El corte usado arriba con una recta en lugar de un plano lo impediría. Conviene distinguir desde el principio la etiqueta puntual de la vertical, usando los dos borrados del ejemplo de 149 como control de esa distinción. La exclusión de esa caída adicional y la de los propios grupos siguen pendientes.
