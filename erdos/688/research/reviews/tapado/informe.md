# B-170 · Dictamen sobre el tapado de las filas ofrecidas

Codex, `lectura_omisiones`, revisor independiente del orquestador. 26 de diciembre de 2026.

**Dictamen favorable a (1)–(13) en el alcance precisado abajo.** El coste truncado de las incidencias omitidas permite recuperar la cota de huecos (15) de B-163. La demostración necesita la cota condicional de las ofertas y, para quitar el coste, una hipótesis sobre los perfiles. En particular, en el corte $9/25$ y bajo (13) con constante fija, con probabilidad tendente a uno toda asignación con $h\le n/50000$ tiene $s_C<0{,}021671686$. Sigue sin probarse una mejora general de $1/e$. El §7 de este dictamen es una **propuesta distinta**, pendiente de revisión.

**Ensayo inicial.** Intenté invalidar (9) con la diagonal de una clase libre, elegir máscaras retrospectivamente y hacer que muchos primos de un bloque cobraran la misma omisión. El criterio de parada era reconstruir la estimación uniforme y el ejemplo aritmético con $C$ no vacío, o aislar el primer fallo mediante un caso discriminante.

## 1. Versión, lectura e hipótesis

Reserva `1985459c9f476117bab5d601fba50e12891e04314476018022745963febdd00b` sobre `ddd93353b61271e518ad7a915c12390f1d1a609d`. Copia `r20/lectura_omisiones` y referencia local inicial `main` en `284335a04ca0a47b559d651b4c24766a68dce0e7`, versiones 23/6/36, sin remoto. Desde la reserva solo cambió el catálogo. Cotejé los siguientes SHA-256.

| Fuente | SHA-256 |
|---|---|
| [B-170, informe](../../packets/omisiones2/informe.md) | `614dcbd44412aaf79406f4daa4d32c071781cca5f2723a6d07652bd97e49e076` |
| [B-170, programa](../../packets/omisiones2/verificar.py) | `c4702ee5cfb8df93f5ee6b19ab85d15cda6f960db3d852e25b2350ae0e2fc011` |
| [B-170, recibo](../../packets/omisiones2/gate0_receipt.json) | `98adc8f61ef8b829fe9c6920c1f67e5a4260d0bc8bc31b0203de1ab5ed5998cb` |
| [Primer relevo](../ley_altos/relevo_omisiones.md) | `02aa403a32e5c28ae17649aad8a0b3e82a7e454c17ace75ee45037e876f56f94` |
| [B-163](../../packets/poisson_altos/informe.md) | `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` |
| [Alcance de B-163 y B-167](../../packets/poisson_altos/alcance.md) | `7c93fb698e767679f5ac6887ac1b690f19baf652d9d739d578cad4d83aaf9185` |
| [Dictamen sobre la ley](../ley_altos/informe.md) | `1761128d36467ac71406dad644dc08a6bd75bedeb90ba92b612a03a64b74180e` |
| [Dictamen sobre la criba](../criba_altos/informe.md) | `dd6f38a31a9653478284b6f108799ff3031c447db6216d6feab2dc66d9bd9dec` |
| [B-79](../../packets/menus/informe.md) | `74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812` |

Leí completos los informes de la tabla y los tres ficheros de B-170. Contrasté además los recuentos de [B-72 §1](../../packets/adversaria/informe.md), la criba (4) de [B-75](../../packets/universales/informe.md), las palabras de [B-102 §2](../../packets/distancia/informe.md) y [B-161 §§5, 7](../../packets/marcas_exactas/informe.md) y las comparaciones de [B-162 §§4–6](../ley_grado/informe.md). Leí selectivamente estos últimos antecedentes, el catálogo, el diario y los intentos. La prueba requerida por encima de la raíz está completa en B-163. Las ampliaciones de sus revisores y el resultado sobre menús bajo la raíz no son premisas de B-170.

En $I=[1,n]\cap\mathbb Z$ escribo $E$ para media uniforme, $X_{p,z}$ para la clase $z$ módulo $p$ y $T_{p,z}g=pE(g1_{X_{p,z}})$. En la banda $\mathcal P=(n^a,n^b]$ de primos, con $1/2<a<b<1$ **fijos**, se revelan menús en cualquier orden fijo. Se requiere casi seguramente, para todo $p,z$,
$$
 \mathbb P(z\in\mathcal M_p\mid\text{toda la historia anterior})
 \le\beta_n n/p^2,\qquad 0<\beta_n\longrightarrow0
$$
con cota determinista. Se admiten menús vacíos. Tras la revelación se eligen subconjuntos disjuntos $B,C$ de la banda y $H$ de los primos $\le n^a$, con una clase por primo usado, ofrecida en $C$ y libre en $B,H$. Escribo $D_A$ para el grado de las clases de $A$, $s_A=\sum_{p\in A}1/p$, $Y_0=\{D_H=0\}$, $h=|Y_0\cap\{D_B=D_C=0\}|$. Se admiten también elecciones posteriores de $R\subset I$, $|R|\le n^a$, $F=1_{I\setminus R}D_B$, $0\le f\le F$ real con $Ef^2\le K$ fijo. Con $L=\log(2n)$ y $\lambda=\min(1,\log(1/\beta_n)/L)$, la afirmación es
$$
 \Delta=E[1_{Y_0}(F-f)\min(D_C,1/\lambda)],\qquad
 h/n\ge e^{-s_C}(E1_{Y_0}-s_B)-\varepsilon-A_\varepsilon\Delta .
$$
Para cada $\varepsilon>0$ se elige $A_\varepsilon$ finito solo en función de $a,b,K,\varepsilon$. La probabilidad de que exista una elección que viole la desigualdad tiende a cero. La velocidad puede depender de la sucesión $\beta_n$.

## 2. Entradas que se necesitan de B-163

Por clase el error de redondeo en la cuenta es a lo sumo uno. Así $|ED_A-s_A|\le |A|/n$. Las potencias primas en $(m,2m]$ aportan cada una al menos $\log p$ a $\log\binom{2m}m$. Sumando diádicamente se obtiene $\psi(x)\ll x$, de donde $\pi(x)\ll x/\log x$. Contar los factores de $\lfloor x\rfloor!$ da $\sum_{p\le x}\log(p)/p=\log x+O(1)$ tras dividir por $x$, pues el coste de potencias propias está acotado por $\sum_{j\ge2}\log(j)/(j(j-1))$. Sumación parcial da la masa $\log(r/l)+O_l(1/\log n)$ en $(n^l,n^r]$ con $0<l<r\le1$. En particular $EF\le2$ eventualmente.

**Criba (3).** La entrada necesaria es
$$
 \sum_{p\in\mathcal P}\frac n{p^3}\sum_{z\bmod p}(T_{p,z}g-Eg)^2
 \le c_a E(g^2).
$$
Por ortogonalidad el miembro izquierdo es
$n^{-2}\sum_{p,j}(n/p^2)|\widehat g(j/p)|^2$, donde $\widehat g$ es la suma exponencial sin normalizar y $1\le j<p$. Se necesita un peso acotado en arcos de radio $1/n$. Reconstruí el argumento de B-163 §2. Una aproximación reducida $(h,d)$ a $t$ con $d\le\sqrt n$, $e=dt-h$ y $Q=\max(d,n|e|)\le2\sqrt n$ sirve para todos los bloques. En $P<p\le2P$, tras levantar $j$, cada frecuencia del arco da $v=dj-hp$ con $1\le|v|\le4QP/n$, $(v,d)=1$, $|v-pe|\le2dP/n$. Para $v$ fijo queda una progresión coprima con $O(P/Q)$ índices, tomando una ventana de $\lceil4P/Q\rceil+2$ índices aun en el último bloque. Su logaritmo es $\gg_a\log n$.

En $N$ índices de una progresión de paso $d$ el número $m$ de primos $>\sqrt N$ es $\ll (d/\varphi(d))N/\log(2N)$. En efecto, para cada módulo libre de cuadrados $q\le\sqrt N$ coprimo con $d$, los índices contados evitan todos los factores de $q$ al restar la raíz de la progresión módulo $q$. Sumar sus exponenciales sobre las fracciones reducidas de denominador $q$ tras ese traslado da $m\mu(q)$. Cauchy da energía $\ge m^2/\varphi(q)$. Por separación $1/N$ la energía total es $O(Nm)$, integrando en arcos disjuntos y aplicando Parseval a la suma y su derivada. Agrupar por radical muestra que $\sum_q1/\varphi(q)$ domina la suma armónica coprima con $d$, a su vez $\gg(\varphi(d)/d)\log(2N)$. En la ventana anterior $p>\sqrt N$ eventualmente.

Al sumar el peso $n/p^2$ primero en $P\ge |v|n/(4Q)$ resulta $O_a(d/(\varphi(d)|v|\log n))$. La suma sobre $1\le |v|\le n$, $(v,d)=1$, cancela ese factor. En efecto $(l,w)\mapsto lw$ es inyectiva para $l\mid d$, $(w,d)=1$ y $\sum_{l\mid d}1/l\ge d/(2\varphi(d))$. Con el peso de arco acotado, integrar en arcos de longitud $1/n$ y acotar $\int 2|\widehat g\,\widehat g'|$ por Cauchy y Parseval da (3) para una misma $g$ real en toda la banda.

**Ley y segundo momento.** En B-163 §§3–5 la cota para listas fijas se une sobre las palabras de cada nivel $t$. Para $n^u<p\le n^v$, $v-u<1-b$, el coste logarítmico $O_\eta(n^{b+v-1}L^2/t)$ es menor que el exponente $n^{u-\kappa}/(2t)$ si $0<\kappa<1-b-v+u$. El representante de energía mínima tiene segundo momento a lo sumo el real. Al suprimir la fila consultada se protege la clase propia para $t<4$. Para $t\ge4$ la desviación estricta del representante de más de $t/2$ solo puede ser positiva. Sumar las colas diádicas da el error $o_{\mathbb P}(1)(1+ED_C^2)$ al tomar por perfil el propio $C$. Cada pareja ordenada distinta se cuenta una vez, luego
$$
 |ED_C^2-(1+s_C)ED_C|\le o_{\mathbb P}(1)(1+ED_C^2).
$$
Absorber primero acota $ED_C^2$ y luego da $ED_C^2=s_C+s_C^2+o_{\mathbb P}(1)$, también para cada subfamilia elegible.

Las máscaras de niveles anteriores, incluidos los de $H$, se forman antes de los menús, dejando un margen fijo al inicio de cada grupo. Usar ambos conjuntos de signos da el control en norma uno de las medidas de aciertos. La transición de grado por un grupo de masa $s$ difiere de una convolución de Bernoulli en a lo sumo $2E[d(d-1)]+o_{\mathbb P}(1)$ en norma uno, con $d$ su grado. Pasar a Poisson cuesta a lo sumo $2s^2$. Al sumar sobre un número fijo de grupos y luego hacerlo grande se obtiene la ley. Para la ley conjunta se suman los signos en los niveles de $H$ por cada grado alto fijo y se trunca este último por su primer momento. De aquí se usan la ley marginal de $D_C$ y $E1_{Y_0}1_{D_C=0}=e^{-s_C}E1_{Y_0}+o_{\mathbb P}(1)$, uniformes. La ley ponderada con omisiones de B-163 no interviene.

## 3. Listas y transmisión de (4) a (10)

Sea $\ell=\lambda L/2$. Se cumplen $\ell\to\infty$ y $\beta_n(e^\ell-1)\le\sqrt{\beta_n}$ incluso si la definición de $\lambda$ se satura en uno. Para listas **prefijadas** $\mathcal L_p$ en $(P,2P]$ y $H_p$ indicador de que el menú corta la lista, la unión condicional y la secante de la exponencial dan
$$
 \mathbb E(e^{\ell P H_p/p}\mid\text{pasado})
 \le 1+(P/p)(e^\ell-1)\beta_n n|\mathcal L_p|/p^2 .
$$
Al iterar desde el último menú, con factores uno en los primos ajenos, la esperanza del producto es $\le\exp(P\sqrt{\beta_n}W)$ con $W=\sum_p n|\mathcal L_p|/p^3$. Markov da, para $r>0$,
$$
 \mathbb P\Big(\sum_p H_p/p>(\sqrt{\beta_n}/\ell)W+r\Big)
 \le e^{-\ell P r}.
$$
Esta es (4). Se permite que las clases de un mismo menú estén correlacionadas.

Fijo $a<u<v\le b$, $J=C\cap(n^u,n^v]$ y una familia determinista de máscaras $\mathcal Y$ con $\log(1+|\mathcal Y|)\le n^{u-\gamma}$, $\gamma>0$ fijo. Escribo $P_i=2^{i-1}n^u$ y $J_i$ para la parte en $(P_i,2P_i]$, truncando al final. Para $0<\rho<1$ y $\theta=\rho\lambda$ se marcan $\lceil\theta|J_i|\rceil$ filas de $J_i$. En cada bloque la masa marcada es como máximo $2\theta s_{J_i}+1/P_i$. Los techos suman $O(n^{-u})$ en masa y los redondeos $O(n^{b-1})$. Así, para el conjunto $V$ que evita todas las marcas,
$$
 E1_{I\setminus V}\le2\theta s_J+o(1),\qquad
 g=1_Y1_V f,\qquad Eg\ge E(1_Yf)-O_K(\sqrt\rho)-o(1).
$$
Esto prueba (6) por Cauchy. El conjunto $V_i$ evita las marcas hasta el bloque $i$ **inclusive**. Se mantiene $V\subseteq V_i$.

Para $0<t<1/10$, el registro de (7) necesita $O(n^a L)$ para $R$, a lo sumo $n^{u-\gamma}$ para $Y$ y $O_t(1)$ para $\lfloor Eg/t\rfloor$ dado $Eg\le2$. Los primos marcados y sus clases hasta el bloque $i$ son $O_a(\theta P_i/L+L)$ pares por suma geométrica y Chebyshev. Con $O(L)$ bits por par se obtiene (7), admitiendo longitudes y bloques vacíos. El entero que da $m=t\lfloor Eg/t\rfloor$ puede contener información del futuro. Basta enumerar todas sus posibilidades.

Para (8), de los $N$ primos de la banda se muestrea uno uniformemente con reposición en cada símbolo, vacío si no está en $B$. En la consulta $p,z$ se da cero al propio $p$. Denoto por $F_{-p}$ el grado fuera de $R$ eliminando esa fila si está en $B$. De otra fila se recibe $Np/n$ por cada punto en $Y\cap V_i\cap X_{p,z}$ fuera de $R$. Como $pq>n$ hay a lo sumo uno. Así la media auxiliar es $y=T_{p,z}(1_Y1_{V_i}F_{-p})$ y el tope $U=\max(1,2NP_i/n)$. La banda vacía es trivial. Para $|s|\le1/2$ la secante da $\mathbb E e^{s(Z-y)/U}\le e^{ys^2/U}$. A distancia $t(1+y)/20$, usando $s=\pm t/40$, el exponente de cada cola de la media de $k$ símbolos es a lo sumo $-kt^2(2+y)/(1600U)$. Con $k=\lceil20000t^{-2}UL\rceil$ la unión sobre menos de $n^2$ consultas cuesta $o(1)$. Esta es una prueba de existencia de una palabra para cada perfil, máscara y elección de marcas. Su coste logarítmico es $O_t((1+n^{b-1}P_i)L^2)$.

**Paso decisivo.** Las listas se computan a partir del registro y la palabra. Para los datos reales y cualquier palabra buena,
$$
 y<m-3t\ \Longrightarrow\ \widehat y<m-2t\ \Longrightarrow\ y<m-t .
$$
La primera implicación usa $y\le2$. Para la segunda, si $y\ge m-t$, entonces $\widehat y\ge(1-t/20)y-t/20\ge m-t-3t/20$. Fuera de la clase propia si $p\in B$, se tiene $T_{p,z}g\le y$ por positividad, $V\subseteq V_i$ y $f\le F$. Por tanto cada entrada de la lista, salvo esa excepción, exige $T_{p,z}g<Eg-t$. Hay una única $g$ para todos los bloques del grupo, aunque cada uno utilice otra palabra. Se aplica (3) **una sola vez** y queda
$$
 \sum_i W_i\le c_a Eg^2/t^2+n\sum_{p>n^a}p^{-3}
 \le c_a K/t^2+O(n^{1-2a}).
$$
Esta es (9). Una desviación baja de $Tg$ por sí sola puede ocurrir con $y$ alto. Tampoco se transmite una desviación alta de $y$ a $Tg$.

En (4) se pone $r=\tau/L$ para cada registro y palabra posibles. El exponente disponible es $\tau\lambda P_i/2$. Al dividir el coste por $\lambda P_i$ quedan $O_a(\rho)$ y términos acotados, para $t$ fijo, por una constante multiplicada por
$$
 n^{a-u}L^2+n^{-\gamma}L+n^{-u}L^3+n^{b-1}L^3=o(1),
$$
usando $\lambda\ge1/L$ eventualmente. Elegir $\rho$ pequeño en función de $a,\tau$ permite la unión sobre los $O(L)$ bloques, incluso si el último está casi vacío. Sobre este suceso se escogen los datos reales y una palabra buena en cada bloque. No se condicionó en esos datos. Por (9) la masa de elecciones de $J$ dentro de las listas es $O(\tau)+o(1)$ para $t$ fijo. Cada elección restante da $y\ge m-3t\ge Eg-4t$. Aquí $F_{-p}=F$ por disjunción. Sumando con peso $1/p$, usando $Eg\le2$, $s_J\le2$ y (6), se obtiene (10),
$$
 \sum_i E(1_Y1_{V_i}F d_i)\ge s_J E(1_Y f)
             -O_{a,K}(\tau+t+\sqrt\rho)-o(1),
$$
con $d_i=D_{J_i}$. Sirve el mismo error incluso si $Eg-4t<0$.

## 4. Promedio de las marcas y contraensayos

Se fijan las ofertas en el suceso uniforme anterior y todos los datos hasta $Y,f$. Solo ahora se sortean marcas uniformes sin reposición, independientemente por bloque. Para una posición con $d_i$ incidencias del bloque $i$, de tamaño $m_i>0$ y con $k_i$ marcas, la probabilidad de evitarlas es
$$
 \binom{m_i-d_i}{k_i}/\binom{m_i}{k_i}
 \le (1-k_i/m_i)^{d_i}\le(1-\theta)^{d_i}.
$$
Se obtiene multiplicando las probabilidades de dejar sin marcar esas $d_i$ filas una a una. Si es imposible, la probabilidad es cero. Un bloque vacío o sin aciertos da factor uno. Para $D_i=\sum_{l\le i}d_l$ y $d=\sum_i d_i$,
$$
 \mathbb E_{\rm marcas}\sum_i d_i1_{V_i}
 \le \sum_i d_i(1-\theta)^{D_i}
 \le \sum_{r=1}^d(1-\theta)^r
 \le\min(d,1/\theta)\le\rho^{-1}\min(d,1/\lambda).
$$
Esta prueba discreta de (11) requiere el extremo derecho $D_i$. Si solo se taparan los bloques anteriores, un primer bloque con $d_1>1/\theta$ ya lo refutaría. Para $\theta=1/k$, un bloque de $k^2$ filas con $k$ aciertos da coste $k\binom{k^2-k}{k}/\binom{k^2}{k}$. El logaritmo del cociente es $\sum_{j=0}^{k-1}\log(1-k/(k^2-j))=-1+O(1/k)$. El orden $1/\theta$ es necesario en este promedio puntual.

Al promediar (10), la contribución de $f$ por la izquierda es a lo sumo $E(1_Yfd)$ y la de $F-f$ está acotada por (11) con su peso. Fijar primero $t,\tau$ y luego $\rho$ suficientemente pequeños da (5) para toda $\eta>0$ suficientemente pequeña,
$$
 E(1_Y f d)\ge s_J E(1_Y f)-\eta
 -C_\eta E[1_Y(F-f)\min(d,1/\lambda)] .
$$
La constante $C_\eta=\rho^{-1}$ es independiente del grupo y de la familia. En particular las máscaras concretas pueden depender del sorteo.

**Límite de esa uniformidad.** Si se permitiese elegir también la familia después de ver los menús, se podría hacer $\mathcal Y=\{\{d=0\}\}$. Tómese $J$ un grupo completo de masa límite positiva con una oferta uniforme independiente por primo, y $B$ otra banda disjunta de masa límite positiva. Dado $Y=\{d=0\}$, elíjase un centro común para todas las clases de $B$ y sea $R$ ese punto. Entonces $F=f\le1$ fuera del centro y allí se ha puesto cero. Al promediar el centro uniforme se obtiene algún centro con $E(1_Y f)\ge s_B E1_Y-O(|B|/n)$, pues se pierde a lo sumo una incidencia por fila al quitar el centro. Como $E1_Y\ge1-s_J-o(1)$, la derecha de (5) es positiva para $\eta$ pequeña y la izquierda es cero. El argumento original enumera la familia **antes** y así evita este fallo. Un centro compartido aleatorio para las propias ofertas tampoco satisface la hipótesis condicional, pues dos ofertas lo determinan aun cuando las marginales sean pequeñas.

## 5. Recurrencia, extremos y cuantificadores

Se puede reemplazar $f$ por $\max(f,1_{F>0})\le F$ porque $F$ es entero. Queda $Ef^2\le K+1$ y solo disminuye (1). Fijo $m$ grande, divido $(a,b]$ en $m$ partes iguales y retiro al inicio de cada una $(b-a)/m^2$ en exponentes. En las partes retenidas sean $d_j$ los grados de $C$ y $t_j$ sus masas, $\max t_j\ll_a 1/m+o_m(1)$. La masa retirada es $O_a(1/m)+o_m(1)$. Para $Y_j=Y_0\cap\{d_l=0,\ l<j\}$ las opciones de omisión o clase hasta $n^w$, con $w<u$ y $u$ el inicio retenido, dan logaritmo de cardinal $O(n^wL)$. Sirve $\gamma=(u-w)/2$ incluso en $j=1$ con $w=a$. El orden de grupos es para el análisis, independientemente del orden de revelación.

Con $v_j=E(f1_{Y_j})$, la identidad $1_{d_j>0}=d_j-(d_j-1)_+$ y (5) dan
$$
 v_{j+1}\le(1-t_j)v_j+\eta+C_\eta\Delta_j+
 E[f1_{Y_j}(d_j-1)_+],\qquad
 \Delta_j=E[1_{Y_j}(F-f)\min(d_j,1/\lambda)] .
$$
En cada punto contribuye como máximo el primer grupo retenido que acierta. Así $\sum_j\Delta_j\le\Delta$ aun cuando hubiese aciertos entre las filas retiradas.

Sea $U=\bigcup_j\{d_j\ge2\}$. Por el segundo momento de cada subfamilia y el redondeo, $E1_U\le\sum_j E[d_j(d_j-1)]\le O_a(1/m)+o_{\mathbb P,m}(1)$. La suma de los términos repetidos es a lo sumo
$$
 E(fD_C1_U)\le\sqrt{K+1}\big(T^2E1_U+E[D_C^2 1_{D_C>T}]\big)^{1/2}.
$$
Para $T$ fijo, restar los primeros $T+1$ átomos al segundo momento de $D_C$ acota la cola por $\sum_{k>T}k^2 2^k/k!+o_{\mathbb P,T}(1)$. Se elige primero $T$, luego $m$, después $\eta$ con $m\eta$ pequeño y sus parámetros de §4, finalmente $n$ grande. En cada límite probabilístico el número de grupos y los umbrales ya están fijos.

La iteración tiene factores en $[0,1]$ y producto $\le e^{-s_C}+O_a(1/m)+o_m(1)$. Además $v_1\le s_B+O(n^{b-1})$. Los supervivientes de $H,C$ que toca $B$ tienen proporción a lo sumo $|R|/n+v_{m+1}$, ya que las filas retiradas de $C$ solo pueden reducir los supervivientes. Restar esta cota del átomo conjunto de §2 prueba (2).

**Error.** Para cualesquiera $K$ fijo y envolvente determinista $\delta_n\to0$, el supremo de la parte positiva de $e^{-s_C}(E1_{Y_0}-s_B)-h/n$ sobre los perfiles con testigo $\Delta\le\delta_n$ tiende a cero en probabilidad. En efecto para tolerancia $\xi$ se usa (2) con $\varepsilon=\xi/2$ y eventualmente $A_{\xi/2}\delta_n\le\xi/2$. También sirve que el supremo de los costes de una familia tienda a cero en probabilidad. Esta deducción no aporta un umbral simultáneo sobre todas las velocidades y cotas $K$.

Si se borran $D$ incidencias individuales fuera de $R$ hasta dejar segundo momento acotado, basta $D=o(n\lambda)$ por $\Delta\le D/(n\lambda)$. Siempre $\lambda L\to\infty$, luego sirve $O(n/L)$. Si $\beta_n\le n^{-\xi}$ para $\xi>0$ fijo, $\lambda$ queda separada de cero y sirve $o(n)$. La condición suficiente (13) es
$$
 E[D_B\min(D_B,L)1_{Y_0\setminus R}1_{D_C>0}]\le K .
$$
Sobre $Y_0\setminus R$ con $D_C>0$ se toma $f=F$ si $F\le L$ y cero en caso contrario. En el resto se toma $1_{F>0}$. Así $Ef^2\le K+1$ y $\Delta\le K/(\lambda L)$. La misma cuenta admite un tope $T_n$ con $\lambda T_n\to\infty$.

Para (12), con $H$ hasta la raíz, basta disponer de la cota condicional y los testigos anteriores **en cada banda interior fija**, pudiendo cambiar con ella $\beta_n,K,R,f$ y la envolvente. Fijo $0<\delta<1/4$ y aplico (2) con $a=1/2+\delta$, $b=1-\delta$. Al restringir la historia se conserva la cota condicional por la torre de esperanzas. Los extremos de $B,C$ tienen masa $O(\delta)+o(1)$ y capacidad dividida por $n$ a lo sumo esa masa más $\pi(n)/n$. Las derivadas en las dos masas de la derecha de (12) están acotadas. Esto permite elegir $\delta$ según la tolerancia antes de $n$. El argumento no traslada el segundo momento hasta la raíz. Bajo (13) global, $|R|\le\sqrt n$ sigue permitido y restringir $B,C$ solo disminuye el integrando.

## 6. Separación aritmética y aplicación

En el ejemplo de B-170 $H$ es vacío. Para cada primo de $(n^{3/5},n^{7/10}]$ se ofrece una clase uniforme independiente y se eligen todas ellas para $C$. Fuera se ofrecen menús vacíos. En una banda con extremo $b$ basta $\beta_n=n^{b-1}$, pues $p/n\le n^{b-1}$. Para todo resultado del sorteo $S=\{D_C=0\}$ tiene al menos $n/2$ posiciones eventualmente por $s_C=\log(7/6)+o(1)$ y el redondeo. La masa límite de $C$ es positiva.

Se reparten equilibradamente los primos $B=(n^{9/10},n]$ entre $r=\lfloor n^{3/5}\rfloor$ etiquetas y se inyectan estas uniformemente en $S$. La clase de cada primo pasa por el centro de su etiqueta. Para $x\notin S$ dos primos de la misma etiqueta no pueden acertar en $x$, pues solo se cruzan en el centro. Con etiquetas diferentes hay a lo sumo $(n/p+1)(n/q+1)$ pares favorables de centros entre $|S|(|S|-1)$ posibles, lo que da probabilidad $O(1/(pq))$. Al sumar las parejas ordenadas y usar el primer momento para la diagonal, el promedio sobre las inyecciones de $E[D_B^2 1_{D_C>0}]$ es $O(s_B+s_B^2+|B|/n)=O(1)$. Alguna inyección sirve para (13), para **cada** perfil de $C$.

Por $\binom{2m}m\ge4^m/(2m+1)$ y $\binom{2m}m\le(2m)^{\pi(2m)}$ con $m=\lfloor n/2\rfloor$, $|B|\gg n/\log n$. La segunda desigualdad se obtiene contando a lo sumo una unidad de valoración por potencia prima. Cada centro tiene al menos $\lfloor |B|/r\rfloor\gg n^{2/5}/\log n>L^4$ incidencias. Tras retirar cualesquiera $\lfloor\sqrt n\rfloor$ posiciones quedan $\gg n/\log n$ incidencias allí. La media antigua de B-163 (16) crece al menos como $\log^3 n$. Es una separación de las dos condiciones globales. En cualquier banda de extremo fijo $b<1$ el número de incidencias aportadas por las filas en sus centros asignados es a lo sumo $n^b$. Por ello este ejemplo no decide la necesidad de hipótesis cuando se recortan extremos.

En $c=9/25$ se usa una clase para cada primo $n^c<p\le n$, $H$ hasta la raíz, $C$ los aciertos altos de las ofertas y $B$ los demás altos. Se tiene $s_H=\log(25/18)+o(1)$, $E1_{Y_0}\ge1-s_H-o(1)$ y $s_B+s_C=\log2+o(1)$. Por (12),
$$
 h/n\ge G(s_C)-o_{\mathbb P}(1),\qquad
 G(s)=e^{-s}(1+s-\log(25/9)).
$$
La derivada es positiva antes de $\log(25/9)>\log2$. Para comparar $G(s)$ con $1/50000$ multipliqué la diferencia por $e^s$ y acoté $\log(25/9)=-2\log(1-2/5)$ truncando en 36 con cola $\le 2(2/5)^{37}/(37(1-2/5))$. Para $e^s$ tras grado 7 el resto es $\le s^8/(8!(1-s/9))$. Los márgenes de la diferencia multiplicada son $<-696\cdot10^{-12}$ en $0{,}021671685$ y $>303\cdot10^{-12}$ en $0{,}021671686$. Este último margen fijo da la conclusión del inicio. La demostración mantiene (13) como hipótesis. Borrar libremente todos los aciertos de $B$ sobre $\{D_C>0\}$ tampoco permitiría afirmar la ley ponderada de B-163. Con $B$ por un centro y $R$ ese centro, el peso así obtenido queda en $\{D_C=0\}$ y para un centro adecuado tiene media separada de cero, como en el contraensayo del §4.

## 7. Propuesta del revisor, separada del dictamen

**Una constante para todos los truncamientos fijos.** Mantengo la banda y los menús de §1. Para $M\ge1$ fijo pongo $f_M=\min(F,M)$ y
$$
 \Delta_M=E[1_{Y_0}(F-M)_+\min(D_C,1/\lambda)] .
$$
Propongo que existe $c(a)$ tal que para cada $0<\varepsilon<1$ y después para cada $M\ge1$ fijo, con probabilidad tendente a uno y simultáneamente para $H,B,C,R$,
$$
 h/n\ge e^{-s_C}(E1_{Y_0}-s_B)-\varepsilon
            -\frac{c(a)}{\varepsilon}\Delta_M . \tag{A}
$$
La novedad es que el coeficiente de $\Delta_M$ se elige **antes de $M$**. B-170 (2) aplicado directamente con $Ef_M^2\le2M$ permite que crezca con $M$.

Uso los grupos y máscaras de §5, pero al formar las listas del grupo $j$ tomo como función común
$$
 g_j=1_{Y_{j+1}} f_M,\qquad v_j=E(1_{Y_j}f_M).
$$
Esta función evita todas las filas del grupo. Para cualquier elección de marcas y cada bloque $i$ del grupo vale $g_j\le1_{Y_j}1_{V_{j,i}}F$. Por ello el argumento de (7)–(9) funciona sin perder nada en (6). Solo se comunica la media redondeada de $g_j$ junto con $Y_j$, las marcas hasta $i$, $R$ y la palabra. No hay que comunicar $Y_{j+1}$. Para aplicar la criba a $g_j$ basta $Eg_j^2\le M EF\le2M$.

Escribo $d_{j,i}$ para el grado del bloque. En cada grupo la masa de aciertos de lista es a lo sumo
$$
 b_j=\frac{\sqrt{\beta_n}}{\ell}
       \big(2c_a M/t^2+O(n^{1-2a})\big)+N_j\tau/L,
$$
donde $N_j$ es su número de bloques y se toma una cota positiva para el término $O$. En efecto (4) se impone sobre las mismas familias de registros de §3 y luego se aplica (9) con $g_j$. Tomo $\rho=c_0(a)\tau$ con $0<c_0(a)<1$ suficientemente pequeño para esa unión. Por $Eg_j=v_{j+1}\le2$, para todas las marcas,
$$
 t_j v_{j+1}
 \le \sum_i E(1_{Y_j}1_{V_{j,i}}F d_{j,i})+e_j,
 \qquad e_j=4t\,t_j+2b_j .
$$
En total $\sum_j N_j\le (b-a)\log n/\log 2+m$. Como $\sum_j t_j\le2$,
$$
 \sum_j e_j\le 8t+4\tau+o_{a,b,m,M,t,\tau}(1).
$$
El término que contiene $M$ desaparece con $n$ para $m,M,t$ fijos. Pagar $O(\tau)$ por cada grupo por separado perdería la independencia respecto de $M$.

Promedio ahora sobre las marcas. La parte de $F-f_M$ cuesta a lo sumo $\rho^{-1}\Delta_{M,j}$ por (11), con $\Delta_{M,j}$ análoga a la de §5. Para la de $f_M$ se tiene
$$
 E(1_{Y_j}f_M d_j)\le v_j-v_{j+1}+M E(d_j-1)_+ .
$$
Así
$$
 (1+t_j)v_{j+1}\le v_j+M E(d_j-1)_+
              +\rho^{-1}\Delta_{M,j}+e_j . \tag{B}
$$
La suma de los términos repetidos con su factor $M$ es $O_a(M/m)+o_{\mathbb P,m,M}(1)$ por el segundo momento de cada grupo. Sigue valiendo $\sum_j\Delta_{M,j}\le\Delta_M$. La iteración usa factores $(1+t_j)^{-1}\le1$ con producto $\le e^{-s_C}+O_a(1/m)+o_m(1)$ por $\log(1+t_j)\ge t_j-t_j^2/2$. Finalmente $v_1\le s_B+o(1)$ y $f_M\ge1_{F>0}$. Se concluye como en §5. En concreto se pueden fijar $t=\tau=\varepsilon/100$, luego $\rho=c_0(a)\tau$, después tomar $m$ suficientemente grande en función de $a,M,\varepsilon$ y al final $n$ grande. Esto da (A) con $c(a)=100/c_0(a)$.

**Consecuencia que distingue la propuesta.** Para una familia de perfiles con sus testigos $R$, basta que para cada $\alpha>0$
$$
 \lim_{M\to\infty}\limsup_{n\to\infty}
 \mathbb P\{\sup\Delta_M>\alpha\}=0 . \tag{C}
$$
En efecto, para una tolerancia se fija primero $\varepsilon$ en (A), se usa allí cada $M$ fijo y se hace tender $M$ a infinito después del límite superior de las probabilidades de fallo. Así se recupera (12) en la banda, y en toda la franja si (C) se exige en cada banda interior. Cuando $\beta_n\le n^{-\xi}$, $\xi>0$ fijo, basta la integrabilidad uniforme en este sentido del grado libre sobre $(Y_0\setminus R)\cap\{D_C>0\}$. Por ejemplo bastaría allí un momento de orden $1+\sigma$ fijo, $\sigma>0$. No se afirma (A) simultánea para $M$ creciendo con $n$.

La condición de B-170 con $\Delta=o_{\mathbb P}(1)$ uniforme implica (C). En efecto
$$
 \Delta_M\le\Delta+\sqrt K\sqrt{E[D_C^2 1_{F>M}]},
$$
y $E1_{F>M}\le2/M$ permite usar la cola uniforme de §5. Como contraste abstracto, en un espacio de probabilidad tomo $F$ con masas $2^{-3j/2}/16$ en $2^j$ para $1\le j\le n$ y resto en cero, $D_C$ independiente de ley $\operatorname{Pois}(1/4)$, $\lambda=1/10$ y $Y_0$ todo el espacio. Entonces $\Delta_M\le10E(F-M)_+$ tiende a cero uniformemente en $n$. Para cada entero fijo $J\ge1$ y $0\le f\le F$,
$$
 E(f^2)\ge E[1_{D_C>0}\min(F,2^J)^2]-2^{J+1}\Delta .
$$
Esto sigue por la constante de Lipschitz de la función cuadrática truncada y porque el peso de $\Delta$ es al menos uno cuando $D_C>0$. Si $\Delta\to0$, la independencia hace crecer el miembro derecho sin cota al pasar al límite en $n$ y luego en $J$. El ejemplo separa las hipótesis de momentos sin exhibir un perfil aritmético ni una ley de ofertas. Falta saber si (C) vale para todas las clases libres de una banda interior.

## 8. Comprobaciones y relevo

El [control independiente](control.py), SHA-256 `385412a278f02cf14de872aef06a47e950541da9e9f5f400dddd4af8de3a88bc`, usa Python estándar sin importar controles anteriores. Desde la raíz de la copia ejecuté los cuatro comandos siguientes, también con `-O` después de `-B`.

~~~sh
python3 -B research/packets/omisiones2/verificar.py
python3 -B research/packets/omisiones2/verificar.py --self-test
python3 -B research/reviews/tapado/control.py
python3 -B research/reviews/tapado/control.py --self-test
~~~

En ambos modos los códigos fueron 0, 10, 0, 10, sin salida de error y con idéntica salida estándar. Los SHA-256 de las salidas positivas fueron `17c41da130f257db0a869e6772a1f41e2cf2d1856d40a5b49edd67eec60b3ab8`, coincidente con el recibo de autor, y `aa609b0cf3c0860d7fb4075f6031c9d73e065a8dfab0a5ed3a1a575759a1db91`. Con Python 3.12.14 obtuve lo siguiente.

~~~text
CONTROL_OK bloques=80 prefijos=32000 picos=6 consultas=90720 necesarias=46920 marcas=46920 muestras=144 márgenes_1e-12 (681, 297)
VIOLATION: tope con bloque actual 2 ((1, 0, 1), (1, 0, 1), (3, 3, 2)) 3
CONTROL_OK historias=486 listas=32 propias=316 consultas=39984 sumas=48 pasos=36 recortes_activos=12 sin_recíproco=115 centros=4096 numerador=12857 márgenes [696, 303]
VIOLATION: g común sin tapar 29 1 Tg 87 media 63 t 3
~~~

* El control propio recorre las historias condicionales de cinco menús en orden $17,23,11,19,13$, con $23$ intercalado fuera del bloque. Comprueba el producto de secantes de §3 con $n=72$ y $\beta=1/4,1/576$, incluidas las dos ramas de $\lambda$.
* Para $n=161$, $t=3/322$, calcula $y$ por filas y $Tg$ por posiciones. Los extremos del error de (8) prueban las inclusiones para cualquier aproximación admisible. Hay 316 casos que requieren la excepción propia y 115 que contradicen la transmisión recíproca incluso con $Tg<Eg-4t$. Se compara $W$ con la energía exacta dividida por $t^2$ más la diagonal, y el cobro promedio con la suma geométrica y la parte determinista de (B).
* La mutación suprime el factor $1_V$ en $g$. En el primer perfil todas las filas pasan por uno, $f=\min(F,3/2)$, $Y=I$, $R=\{3,7\}$. Se marca $29$ y $z=1$ tiene consulta cero por el tapado, así que entra en la lista. Para la función mutada $T_{29,1}g=87/322$ y $Eg=63/322$. Falla la inclusión necesaria para (9) fuera de la clase propia, pues $29\in C$. Existe una palabra admisible en este ejemplo para la longitud prescrita. Basta repetir rondas completas de los 17 primos y rellenar el resto con vacíos. El error relativo en cada consulta no nula es menor que $17/k<t/20$. El control del autor altera la máscara de los prefijos.
* Para $n=2^{20}$ el programa construye ambas familias del §6 con $4096$ centros y obtiene $E[D_B^2 1_{D_C>0}]=12857/2^{20}$. Por separado, para $n=2^{200}$ usa la cota binomial $\pi(n)>(n-201)/200$ y $100<L<201$ para comprobar que la media antigua supera $10^5$ aun tras el recorte. Estas comprobaciones y las de márgenes son exactas. Los límites requieren el argumento escrito.

Repetí en ambos modos los controles `poisson_altos/verificar.py` y `menus/verificar.py` en `research/packets` y `ley_altos/control.py` y `criba_altos/control.py` en `research/reviews`. Todos devolvieron 0 con `CONTROL_OK` y 10 con `VIOLATION:` en `--self-test`, con salidas idénticas entre modos. Se reprodujeron respectivamente 36 992 consultas, 10 080 pasos, 371 200 consultas y 340 200 reselecciones.

Pasaron `git diff --check` y `python3 -B tools/check_public.py` con «1685 archivos, 325 módulos, 161 lemas y objetivos, 35 investigaciones y 5 reservas. Control local OK.» Comprobé también los dos ficheros nuevos con `git diff --no-index --check` frente al vacío, sin diagnósticos. La referencia local `main` en `30dec073a34c40a20c46f8838bf385bb00a0c8a8`, versiones 23/6/38, conserva la reserva y las fuentes de esta lectura. Solo se entregan este informe y el control, sin cambios de estado ni ejecución de Lean.

**Primer paso siguiente.** Revisar por separado (A)–(C), en especial que el coste de todos los bloques sea $O(\tau)+o_{m,M}(1)$. Para una banda fija y $\beta_n\le n^{-\xi}$, intentar después acotar uniformemente $E[1_{Y_0\setminus R}1_{D_C>0}(D_B-M)_+]$ al hacer grande $M$. El primer obstáculo aritmético es que una cota para la proporción de posiciones con $D_B>M$ no acota por sí sola el número de incidencias que soportan.
