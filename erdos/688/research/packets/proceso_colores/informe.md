# B-261 · Colores y traslaciones en el intervalo

Codex, `proceso_colores`, 27 de diciembre de 2026 UTC. Base de reserva `673bf504efe150bb1b08a2f9ad1f4e92ba04fe15`, copia `945fff2d0197fd47a0710503805780637d3a57f7` en `r20/proceso_colores`. Versiones 84/13/148.

**Pregunta inicial.** Para $n\to\infty$, $c_n\to1/e$, una clase por primo $n^{c_n}<p\le n$ con solo $o(n)$ huecos en $[1,n]$ y $W=o(n)$, ¿la repetición de cada color en los múltiplos de su primo contradice la covarianza entre todas las bandas a la vez? El ensayo inicial compara la matriz de grados trasladados con la de colores únicos y condiciona en el primo de origen. Se busca una contradicción sin tasa de $W/n$, suficiente para lograr una mejora fija de $1/e$. La falsarían un contraejemplo que satisfaga los momentos invocados o una acumulación incontrolada de los errores al sumar desplazamientos. Se contrastan el color independiente, el centro común y la construcción de campo finito. Si la contradicción no se alcanza, el criterio de cierre exige un paso que conserve contenido de primer orden o una obstrucción discriminante probada.

**Resultado de autor.** No excluyo la sucesión crítica. Pruebo una condición necesaria de primer orden que distingue dos tipos de repetición. Para verla basta la banda $A=(n^{0{,}368},n^{0{,}370}]\cap\mathbb P$. Sea $Y_p(x)$ el indicador de que el **único** primo que acierta en $x$ entre todos los del corte es $p$, prolongado por cero. Escribo
$$
 m=\lceil n^{0{,}11}\rceil,\qquad
 Z_{p,d}(x)=\prod_{j=1}^6 Y_p(x+jdp),\qquad
 F_d(x)=\sum_{p\in A} Z_{p,d}(x).
$$
Una palabra de color $p$ exige así seis apariciones **del mismo primo**. El centro $x$ no figura en ella y la palabra se evalúa en el intervalo, con valor cero fuera de él. Para todos salvo $o(m)$ enteros $m\le d\le2m$,
$$
 \boxed{\quad \frac1n\sum_{x=1}^n F_d(x)(F_d(x)-1)
       =\log^2(370/368)+o(1).\quad}                                    \tag{1}
$$
La masa positiva está en $o(n)$ centros. El §3 controla además todas las parejas y todos los desplazamientos simultáneamente, con dos multiplicadores buenos distintos si se quiere. El §3.1 afina el recuento por fila de B-257, el §4 trata las parejas que cruzan la raíz y el §5 permite elegir una ventana **después** de observar el choque. En §3.2 las palabras crecen sin tasa prefijada y reaparecen juntas en centros separados por más de $n^{0{,}79}$, también en toda la franja inferior con otra escala. La fórmula (10a) da la versión de dos centros para el triángulo que cruza la raíz.

**Umbral para elegir los desplazamientos.** Los §§4.1–4.2 permiten fijar, ya conocidas las clases, hasta $\exp(n^{1/e+o(1)})$ cuadros arbitrarios de desplazamientos, con un entero por pareja de primos en cada cuadro. Para todos ellos a la vez se pueden elegir palabras por primo que recuperen la ley de parejas con $pq\le n$. El cuadro que se consulta se puede decidir al final. Para cada $a>1/e$ fijo hay familias de hasta $\exp(n^a)$ cuadros que lo impiden con discrepancia positiva, con independencia de las clases. El §4.2 calcula el peor error posible para **cada** presupuesto, incluida la transición entre $1/e$ y $1/2$. Es la masa de parejas cuyo primo menor no supera $n^a$ cuando se permiten $\exp(n^a)$ cuadros, salvo $o(1)$.

**Prueba discriminante.** En §§6–8 construyo conjuntos de posiciones sin la condición de congruencia, para **todos** los primos de un corte $c_n\to1/e$. Conservan tamaños de fila, encuentros exactos para cada pareja distinta con $pq\le n$, a lo sumo un encuentro para las restantes, ternas únicas, $o(n)$ huecos y $W=o(n)$. Para todo desplazamiento común no nulo conservan las leyes de parejas compatibles de incidencias y colores con error agregado $o(n)$. En $A$ respetan incluso
$$
 \sum_{p\in A}\sum_{x=1}^n
       |Y_p(x+k_p p)-Y_p(x)|=o(n)
 \qquad (|k_p|\le 12m),                                                \tag{2}
$$
uniformemente con un entero distinto por fila, y lo mismo para las incidencias. Sin embargo el miembro izquierdo de (1) tiende a **cero para todo** $d$ de ese intervalo. Por tanto el traslado de la identidad de parejas hasta palabras de colores únicos no se obtiene de esos datos. En el modelo no se exige (2) fuera de $A$.

## 1. Notación y el error que hay que evitar

Sea $I=[1,n]\cap\mathbb Z$, $E=n^{-1}\sum_{x\in I}$ y $\mathcal P=(n^{c_n},n]\cap\mathbb P$. Cada $p\in\mathcal P$ tiene una sola clase $a_p\bmod p$ elegida libremente. Llamo $X_p$ a su indicador en $I$, $B_p=X_p-Y_p$, $D_T=\sum_{p\in T} X_p$, $s_T=\sum_{p\in T}1/p$ y
$$
 W=\sum_{x\in I}(D_{\mathcal P}(x)-1)_+,\qquad w=W/n.
$$
Prolongo las señales por cero fuera de $I$ salvo cuando indique que uso la clase periódica. Las normas de funciones en $I$ usan $E$. Los desplazamientos pueden depender de los residuos. Los desplazamientos, los multiplicadores de las palabras y los índices de ventanas son enteros. En §§1–5 rigen las hipótesis iniciales $c_n\to1/e$ y $w=o(1)$, salvo mención explícita. Al tomar supremos de errores sobre una familia vacía uso el valor cero.

Se usarán $\pi(t)\ll t/\log t$ y, para $b$ separado de cero y $b<d\le1$,
$$
 \sum_{n^b<p\le n^d}\frac1p=\log(d/b)+O(1/\log n).
$$
Recuerdo la deducción de [B-211, §1](../ecos_traslados/informe.md). Para $\Lambda(p^j)=\log p$ y $\Lambda=0$ fuera de las potencias primas, la valoración de $\binom{2l}l$ da $\sum_{l<t\le2l}\Lambda(t)\le 2l\log 2$. Sumando para $l$ potencias de dos resulta $\sum_{t\le x}\Lambda(t)=O(x)$ y se obtiene la cota de $\pi$ separando en $\sqrt x$. En la identidad para $\log(\lfloor x\rfloor!)$ se reemplaza $\lfloor x/t\rfloor$ por $x/t$ con coste $O(x)$ al sumar contra $\Lambda(t)$. La comparación con la integral de $\log t$ y la convergencia de $\sum_{t\ge2}\log(t)/(t(t-1))$ para retirar las potencias superiores dan $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La sumación parcial contra $1/\log t$ da la fórmula.

Hay $n/p+O(1)$ incidencias en cada fila. Por tanto $E D_{\mathcal P}=1+o(1)$ y cubrir $n-o(n)$ sitios es equivalente aquí a $w=o(1)$. Tenemos
$$
 E\sum_p B_p\le2w,\qquad
 \mathcal C=\{(p,q)\in\mathcal P^2:p\ne q,\ pq\le n\},\qquad
 |\mathcal C|\ll n/\log n .                                             \tag{3}
$$
La última cota suma $\pi(n/p)\ll n/(p\log n)$ sobre los $p$ con algún compañero. Para cada $|h|<n$, el resto chino da
$$
 \left|\sum_{x\in I} X_p(x)X_q(x+h)-\frac{n-|h|}{pq}\right|\le 1
 \qquad(p\ne q).                                                       \tag{4}
$$
En el intervalo común de longitud $n-|h|$ queda una única clase módulo $pq$. Si $p=q$ el término principal es $(n-|h|)1_{p\mid h}/p$ con el mismo error. Los extremos del intervalo no se identifican.

Para $p\ne q$, la diferencia de los productos de incidencias y colores es la suma de $B_p B_q'$, $Y_p B_q'$ y $B_p Y_q'$, con la prima indicando el traslado por $h$. Los dos últimos suman a lo sumo $4w$ en media sobre todas las parejas, por exclusividad. En $h=0$ el primero absorbe **todo** el producto de incidencias. Para $R\subseteq\mathcal P\cap[1,\sqrt n]$ de masa $s_R$ separada de cero, $g_R=(D_R-1)_+$, resulta uniformemente en $h$
$$
 E\bigg(\sum_{p\in R}Y_p(x)\bigg)\bigg(\sum_{q\in R}Y_q(x+h)\bigg)
 = (1-|h|/n)s_R^2 + s_R1_{h=0}-E g_R(x)g_R(x+h)+o(1).                  \tag{5}
$$
En efecto, $\sum_R B_p-g_R$ es un indicador de media $\le2w$, $E D_R^2=O(1)$ por (4), y un $h$ no nulo tiene a lo sumo dos divisores primos del corte para $n$ grande, pues $3c_n>1$. El error de (4) en toda la banda es $o(1)$ en media. Esta es la obstrucción de [B-211](../ecos_traslados/alcance.md) en el intervalo sin vuelta. Por (3), cambiar $Y_p$ por $X_p$ en una suma lineal cuesta poco incluso con un desplazamiento distinto por primo. En (1) el otro factor puede ser grande precisamente donde se paga el error.

## 2. Una estimación en el índice de una fila

Sea $p\in\mathcal P$, $N=n/p$ y $\mathcal Q\subseteq\mathcal P\setminus\{p\}$ con $q\le Q\le N$ para todo $q\in\mathcal Q$. Para cada $q$ tomo una clase $b_q\bmod q$ en el índice $t$ y defino en todos los enteros
$$
 d(t)=\sum_{q\in\mathcal Q}1_{t\equiv b_q\bmod q},\qquad
 d_K(t)=\frac1M\sum_{k\in K} d(t+k).
$$
Aquí $K$ tiene $M\ge1$ enteros distintos y diámetro $\le 20n$. Para todo intervalo $J$ de a lo sumo $4N$ índices,
$$
 \boxed{\quad
 \left(\frac1N\sum_{t\in J}|d_K(t)-s_{\mathcal Q}|^2\right)^{1/2}
 \ll M^{-1/2}+\frac{Q}{\sqrt{NM\log n}}+\sqrt{\frac QN}.
 \quad}                                                               \tag{6}
$$
Si $K$ es consecutivo se suprime el último sumando. Se admiten las elecciones por fila, posteriores a conocer todas las clases. La máscara básica es la de [ronda 7, (1)](../../../concentracion/ronda7/saltos.md) y su [revisión, §1](../../../concentracion/ronda7/revisiones/revision_saltos.md). La separación en escalas evita usar el mayor denominador para los choques en los menores. Esto permite llegar hasta $Q=N$.

**Prueba.** En frecuencias distintas de cero del primo $q$ los coeficientes del centrado son los de una clase multiplicados por la media de $e(ak/q)$, $e(t)=\exp(2\pi i t)$. Por ortogonalidad su energía total para ese $q$ vale
$$
 \frac1{qM^2}\sum_{k,l\in K}1_{q\mid k-l}-\frac1{q^2}.                  \tag{7}
$$
Si $K$ es consecutivo, para cada $k$ hay a lo sumo $M/q+1$ elecciones de $l$, con lo que (7) es $\le 1/(qM)$. En el caso general, sobre $Q'/2<q\le Q'$ el total de (7) es $\ll1/(M\log n)+1/Q'$. Se usa la cota de $\pi$ y que $0<|k-l|\le20n$ tiene a lo sumo dos divisores del corte eventualmente. En el grupo completo $q\le\sqrt N$ se puede usar directamente $O(1/M+n^{-c_n})$.

Para frecuencias separadas en el círculo por $\Delta$, la síntesis sobre $J$ tiene norma al cuadrado $\le \Delta^{-1}+4\pi |J|$ con las sumas sin dividir. Por dualidad basta acotar la suma de $|T|^2$ en las frecuencias para $T(\xi)=\sum_{j=0}^{|J|-1}c_j e(j\xi)$, trasladando los índices. En cada arco centrado de largo $\Delta$ se paga la media de $|T|^2$ y la integral de $2|TT'|$. Los arcos tienen interiores disjuntos y la cota se sigue por Parseval y Cauchy.

Los cocientes reducidos de denominadores $\le Q'$ distan al menos $1/(Q')^2$. Agrupo primero todos los $q\le\sqrt N$ y luego los restantes en tramos diádicos descendiendo desde $Q$. En cada tramo alto se paga en norma
$$
 \ll\frac{Q'}{\sqrt N}\left(\frac1{\sqrt{M\log n}}+\frac1{\sqrt{Q'}}\right).
$$
Las dos sumas geométricas dan los dos últimos términos de (6). Para el grupo bajo el error $O(n^{-c_n/2})$ adicional queda absorbido. Cuando hay compañeros se tiene $Q\ge n^{c_n}$ y $N\le n^{1-c_n}$, luego $Q/N\ge n^{2c_n-1}\ge n^{-c_n}$ eventualmente. La familia vacía es inmediata. En el caso consecutivo solo se usa el término $1/(qM)$ de cada primo y queda probada también la supresión indicada.

**Enteros en el intervalo original.** Para un conjunto $K$ arbitrario se puede sustituir $d_K(t)$ en (6) por
$$
 \frac1M\sum_{h\in K}\sum_{q\in\mathcal Q} 1_{b+pt+h\equiv a_q\bmod q}.
$$
En la frecuencia $a/q$ del índice aparece el factor $e(a\bar p h/q)$, con $p\bar p\equiv1\bmod q$. La permutación $a\mapsto a\bar p$ preserva (7) porque la condición es todavía $q\mid h-h'$. Para este paso no es preciso que los $h$ sean congruentes módulo $p$.

## 3. Palabras simultáneas en toda la parte inferior

Fijo $1/e<u<a\le v\le1/2$, $A_0=(n^u,n^a]\cap\mathbb P$ y una familia $A_0\subseteq R\subseteq\mathcal P\cap[1,n^v]$. Pongo $P=n^v$, $Q=n^a$ y
$$
 \rho=|\mathcal P\cap[1,P]|^2/n+n^{-c_n}=o(1),\qquad
 L_*=\frac{P Q^2}{n(\log n)^2}.
$$
Sea $H=H_n\ge1$ con $HP=o(n)$. Para $|k|\le H$, defino
$$
 G_k(x)=\sum_{p\in R} B_p(x+kp).
$$
Para todo conjunto $K\subseteq[-H,H]\cap\mathbb Z$ no vacío de tamaño $M$,
$$
 \boxed{\quad
 \frac1M\sum_{k\in K} E G_k^2
   \ll_{u,a,v} \sqrt{w+\rho}+\sqrt{w L_*/M}.
 \quad}                                                               \tag{8}
$$

**Alineación.** En $C=\{D_R\ge2\}$,
$$
 \left\|1_C\left(D_R-\frac{s_R}{s_{A_0}}D_{A_0}\right)\right\|_2^2
 \ll w+\rho .
$$
En efecto escribo la diferencia como $\sum_{p\in R} b_p X_p$ con coeficientes acotados de suma $\sum b_p/p=0$. En el cuadrado completo, los términos de primos distintos suman $O(\rho)$ por (4) y la cancelación, y se anulan fuera de $C$. La diagonal restringida a $C$ cuesta $O(w)$ por (3). Es el paso de comparación entre bandas de [B-196, §1](../choque_entre_bandas/informe.md) y [B-259, §5](../espectro_farey/informe.md). No utilizo la fórmula original de B-259 para normalizar la masa. Como precisa su corrección posterior, en $C$ se tiene $D_R^2=D_R(D_R-1)+g_R+1_C$.

**Transferencia.** Se tiene $0\le G_k\le D_R$ por la congruencia, aun en el borde, y $E G_k\le 2w$. En $I\setminus C$ basta $G_k^2\le G_k$. En $C$ acoto el segundo factor por $D_R$ y aplico la alineación con Cauchy y $\|D_R\|_2=O(1)$. Queda
$$
 E G_k^2\ll \sqrt{w+\rho}+E G_kD_{A_0}.
$$
En la última media las coincidencias con el mismo primo cuestan $\le2w$. Para las demás, cambio a $y=x+kp$ en el término de $p$. Escribo $y=b+pt$ en su clase, $1\le b\le p$, $0\le t<N+O(1)$. Para mayorar $D_{A_0\setminus\{p\}}(y-kp)$ prolongo cada congruencia a todos los índices. El paso $p$ es invertible para todos los demás primos, de modo que se obtiene el $d(t-k)$ de (6). Con $\theta_p=p E B_p$ y $N=n/p$, Cauchy y (6) dan
$$
 \frac1M\sum_{k\in K} E B_p(x+kp)D_{A_0\setminus\{p\}}(x)
 \ll \frac{\sqrt{\theta_p}}p
       \left(1+Q\sqrt{\frac p{nM\log n}}\right).
$$
Ahora $\sum_{p\in R}\theta_p/p\le2w$, $\sum_{p\in R}1/p=O(1)$ y $|R|\ll P/\log n$. Otra aplicación de Cauchy demuestra (8). No se ha sumado $M$ veces un error de norma uno.

**Excepciones y las dos palabras.** Para $\tau=(w+\rho)^{1/4}$, el conjunto $\mathcal E$ de los $k$ con $E G_k^2>\tau$ tiene tamaño $O(\sqrt w L_*)=o(L_*)$ por (8) aplicado al propio conjunto si no es vacío. Para cualquier entero $b\ge1$ fijo y cualquier lista $\mathbf k=(k_1,\ldots,k_b)$ en $[-H,H]\setminus\mathcal E$, sea
$$
 Z_{p,\mathbf k}(x)=\prod_{j=1}^b Y_p(x+k_j p)\quad(x\in I)
$$
y cero fuera. La lista se toma común a los primos aunque la traslación dependa de cada uno. Vale $Z_{p,\mathbf k}\le X_p$. Fuera de las dos franjas extremas de anchura $\lceil HP\rceil$,
$$
 \sum_{p\in R}(X_p-Z_{p,\mathbf k})\le\sum_{j=1}^b G_{k_j}.
$$
En los extremos uso el mayorante $D_R$, cuyo cuadrado tiene masa $O(HP/n+\rho)$ allí por el recuento en cada intervalo de una o dos clases. Resulta
$$
 \sup_{\mathbf k}\left\|\sum_{p\in R}(X_p-Z_{p,\mathbf k})\right\|_2=o(1).
$$
Para dos listas buenas $\mathbf k,\mathbf l$, cada una de longitud acotada, concluyo
$$
 \boxed{\quad
 \sup_{|h|<n}
 \sum_{p,q\in R}\left| E Z_{p,\mathbf k}(x) Z_{q,\mathbf l}(x+h)
  - (1-|h|/n)\left(\frac{1_{p\ne q}}{pq}+
             \frac{1_{p=q}1_{p\mid h}}p\right)\right|=o(1).
 \quad}                                                               \tag{9}
$$
En efecto la diferencia respecto al producto de las $X$ tiene signo antes de sumar. Cambio un factor cada vez y aplico Cauchy con $\|D_R\|_2=O(1)$, también en el lado desplazado por la prolongación por cero. Después uso (4). Las listas, los subconjuntos de parejas y $h$ admiten selección posterior simultánea. No afirmo que se pueda cambiar la lista libremente en **cada** pareja. Para $h=o(n)$ se puede omitir el factor de borde. Se conserva la diagonal incluso cuando se pide un múltiplo del primo de la etiqueta.

Para (1) uso $R=A_0=A$, $H=12m$ y la lista $d,2d,\ldots,6d$. Por cada $j$, el mapa $d\mapsto jd$ es inyectivo. Intervienen a lo sumo $6|\mathcal E|=o(m)$ valores de $d$ con alguna entrada excluida. Tomar $h=0$ en (9) y retirar la diagonal prueba (1), pues $\sum_{p\in A}p^{-2}=o(1)$. Además $F_d\le D_A$, por lo que todos los sumandos no nulos del segundo factorial están en $C$, de tamaño $\le W$.

El número seis solo fija una prueba concreta. Para una sola letra, $h=0$ y $k=0$, los colores son exclusivos y el segundo factorial es cero. Este $k$ es necesariamente excepcional. Por otro lado, (3) da (2) para cualquier selección en las clases verdaderas, añadiendo por fila a lo sumo $|k_p|+1$ pérdidas de borde. (8)–(9) recuperan los **productos** pese a esa excepción en cero.

### 3.1. Contar desplazamientos de todos los residuos de una vez

Para comparar con B-257, §3, examiné su informe en la referencia posterior indicada en §10. Conservo aquí los conjuntos $A_0\subseteq R$ y la definición de $B_p$ del presente trabajo. Sean $f=g_R/s_R$, $f_0=g_{A_0}/s_{A_0}$. Para todo $\gamma>0$ fijo hay $R^*\subseteq R$ con $s_{R\setminus R^*}\ll_\gamma \sqrt{w+\rho}$ tal que para **cada** $p\in R^*$,
$$
 \#\{h\in\mathbb Z:|h|<n,\ p E B_p(x)f(x+h)\ge\gamma\}
       \ll_\gamma\theta_p\,\frac{p Q^2}{n\log n}.                    \tag{9a}
$$
También se puede usar el indicador menor $X_p1_{D_R\ge2}$ tanto en la consulta como en $\theta_p$. Aquí y en la prueba $\theta_p$ se calcula siempre con el mismo indicador que la consulta.

La alineación de §3 y la cota para $|C|/n$ dan $\|f-f_0\|_2\ll\sqrt{w+\rho}$, pues las uniones sustraídas están acotadas en $C$ y ambos excesos se anulan fuera. Para cada $p$ elijo $h_p$ que maximiza $p E B_p(x)|f-f_0|(x+h)$. La suma de los máximos con peso $1/p$ es $\le E|f-f_0|(y)\sum_{p\in R} X_p(y-h_p)\ll\sqrt{w+\rho}$ por Cauchy. Cada sumando de la última suma se domina por una clase de $p$ con su nueva fase y (4) acota el segundo momento en toda la banda. Fuera de la masa indicada puedo sustituir $f$ por $f_0$ y exigir $\gamma/2$.

Para los $M>0$ enteros restantes de la consulta de una fila uso $g_{A_0}\le D_{A_0\setminus\{p\}}$ y la versión de (6) para enteros del intervalo original. Cauchy da
$$
 \gamma s_{A_0}/2\ll\sqrt{\theta_p}\left(1+Q\sqrt{\frac{p}{nM\log n}}\right).
$$
Retiro los $p$ con $\theta_p$ mayor que una constante positiva suficientemente pequeña en función de $\gamma$ y de la banda. Cuestan $O_\gamma(w)$ por (3). Absorbo el primer término y resulta (9a). Para $M=0$ ya se cumple. En particular, ponderando por $1/p$ tras dividir cada cardinal por $p n^{2a-1}$, el total es $O_\gamma(w/\log n)$.

En las bandas de B-257 esto permite comparar con su (11), que obtiene $O_\gamma(\sqrt w)$ tras contar residuos candidatos. Si solo se quiere su indicador de origen, puede trabajarse con $\mathcal P=R$ en la definición de $w$, $B_p$ y (3), omitiendo la hipótesis de cobertura y suponiendo únicamente $E g_R\to0$. El error $\rho$ sigue calculado con el corte inferior que contiene a $R$. Aquí se acota el número de representantes enteros. El entero cero puede seguir siendo el único con puntuación grande para cada primo y no se excluye su clase propia.

### 3.2. Palabras crecientes en centros muy alejados

Esta consecuencia usa la repetición de una pareja en **todos** los múltiplos de su producto, sin sumar una vez por múltiplo el coste de borrar los colores. Vuelvo a $R=A_0=A$ y tomo
$$
 J_*=\lfloor\min((w+\rho)^{-1/16},\log n)\rfloor,\quad H=2mJ_*,
 \qquad U_{p,d}(x)=\prod_{1\le |j|\le J_*}Y_p(x+jdp)\quad(x\in I)
$$
con valor cero fuera de $I$. Se tiene $J_*\to\infty$ sin hipótesis de velocidad. Existe $\mathcal D\subseteq[m,2m]\cap\mathbb Z$ con complemento en ese intervalo de tamaño $o(m)$ para la que (9) vale al tomar $U_{p,d},U_{q,e'}$ con cualesquiera $d,e'\in\mathcal D$. En efecto, se excluyen a lo sumo $2J_*|\mathcal E|=o(m)$ enteros. En el interior la pérdida en norma dos es $\le 2J_*\sqrt\tau=o(1)$ y en las franjas extremas sigue siendo $o(1)$ porque $HP=o(n)$. No se asegura el crecimiento a una potencia fija de $\log n$.

Para $p\ne q$ en $A$, $|h|<n$, ordeno de menor a mayor
$$
 T_{pq,h}=\{x\in I:X_p(x)X_q(x+h)=1\}.
$$
Es una progresión de paso $pq$ si tiene al menos dos elementos. Para $d,e'\in\mathcal D$ llamo buenos a los elementos donde $U_{p,d}(x)U_{q,e'}(x+h)=1$. La prueba de (9) acota por $o(n)$ el total de elementos malos, sumado en todas las parejas. Uniformemente en $h,d,e'$, salvo $o(n)$ triples $(x,p,q)$ con $x\in T_{pq,h}$, **todo tramo consecutivo de esa progresión que contenga a $x$ tiene proporción $1-o(1)$ de elementos buenos**. En efecto, para una tolerancia $\eta>0$ el número de elementos cubiertos por tramos de proporción mala superior a $\eta$ es a lo sumo tres veces el número de malos dividido por $\eta$. Basta elegir tramos disjuntos en orden decreciente de longitud y triplicarlos para cubrir los omitidos. Se suma sobre las parejas y se deja tender $\eta$ a cero suficientemente despacio. El conjunto excepcional puede variar con $h,d,e'$.

Incluso se pueden imponer imágenes concretas. Cualquier inyección parcial de cada $T_{pq,h}$ en sí mismo lleva a elementos malos a lo sumo tantos puntos como malos hay en el destino. Lo mismo vale para una cantidad acotada de inyecciones por pareja, elegidas tras conocer las clases. Por ejemplo, con $h=0$ y $u_{pq}=pq\lceil n^{0{,}80}/(pq)\rceil$, para cualesquiera $d,e'\in\mathcal D$ se obtiene
$$
 \boxed{\quad
 \sum_{p\ne q\in A} E U_{p,d}(x)U_{q,d}(x)
                   U_{p,e'}(x+u_{pq})U_{q,e'}(x+u_{pq})
   =\log^2(370/368)+o(1).
 \quad}                                                               \tag{9b}
$$
La inyección traslada el centro en una distancia entre $n^{0{,}80}$ y $n^{0{,}80}+n^{0{,}74}$. El recorte de los dominios en el borde cuesta a lo sumo $\sum_{p\ne q\in A}(u_{pq}/(pq)+1)=o(n)$ y (4) da el total inicial. Se obtienen así palabras simultáneas con los mismos dos nombres de primo en dos zonas remotas. En (9b) el desplazamiento depende de ambas etiquetas.

**Toda la franja inferior.** La misma identidad (9b) se cumple al reemplazar $A$ en la suma por $R=\mathcal P\cap[1,\sqrt n]$ y la constante por $\log^2(e/2)$. Para ello conservo $A_0=A$, tomo $v=1/2$, recalculo $\rho,J_*$ con ese $R$ y sustituyo $m$ por $\lceil n^{0{,}24}\rceil$ en $H$ y en el intervalo de multiplicadores. Así $L_*=n^{0{,}24}/(\log n)^2$, de modo que siguen valiendo las mismas estimaciones de excepciones y bordes para las palabras. Las parejas con $pq>n/\sqrt{\log n}$ se pueden omitir a coste $O(|R|^2(1+\sqrt{\log n}))=o(n)$ en el recuento por (4). Para las restantes $u_{pq}\le n^{0{,}80}+n/\sqrt{\log n}=o(n)$, y la fórmula del recorte de los dominios sigue dando $o(n)$. La distancia entre centros supera la longitud de las palabras, que es $O(n^{0{,}74}\log n)$ en el intervalo.

## 4. Toda pareja con producto admisible

Aquí no supongo una cota cuadrática para las clases de encima de la raíz. Sea $b\ge1$ fijo. Para cada $p$ que aparezca en $\mathcal C$ elijo una lista de candidatos
$$
 K_p\subseteq\{k\in\mathbb Z:|k|p\le n/\sqrt{\log n}\},
 \qquad |K_p|\ge n/(p\log n).
$$
Pueden escogerse tras ver todas las clases. Hay **una** elección $k_p\in K_p$ por fila tal que, escribiendo $Z_p(x)=\prod_{j=1}^b Y_p(x+jk_p p)$ en $I$ y cero fuera,
$$
 \boxed{\quad
 \sup_{|h|<n}\sum_{(p,q)\in\mathcal C}
 \left| E Z_p(x)Z_q(x+h)-\frac{1-|h|/n}{pq}\right|=o(1).
 \quad}                                                               \tag{10}
$$
También se tiene con probabilidad tendente a uno para elecciones uniformes independientes. Si los candidatos se limitan a un bloque más pequeño, el argumento admite $Q_p\le n/p$ y $|K_p|\ge\max(1,p Q_p^2/(n\log n))$ siempre que solo se pidan las parejas de una relación simétrica con $q\le Q_p$.

Para verlo fijo $h$ y una letra $j$. El coste por primer extremo es la suma de las variables independientes
$$
 T_p(k_p,h)=E B_p(x+jk_p p)\sum_{q:(p,q)\in\mathcal C}X_q(x+h).
$$
Por el mismo cambio a $y$ de §3 y (6) con $Q_p=n/p$, la esperanza de cada una es $O(\sqrt{\theta_p}/p)$. El conjunto de índices es ahora $-jK_p$ y las clases de $d$ incorporan $h$. Su diámetro es $\le20n$ para $n$ grande, puesto que $b$ es fijo y $p\ge n^{c_n}$. El total esperado es $O(\sqrt w)$. Además $T_p\ll1/p$ para toda elección por $B_p(x+jk_p p)\le X_p(x)$ y (4), ya que hay a lo sumo $n/p$ compañeros. De aquí que la suma de cuadrados de longitudes de los rangos sea $O(n^{-c_n})$.

Uso la siguiente cota también en los controles probabilísticos de §§7–8. Si se revelan decisiones sucesivamente y las diferencias de medias condicionales tienen rangos de longitudes acotadas por $c_i$, la cola superior a distancia $t>0$ de la esperanza es $\le\exp(-2t^2/\sum c_i^2)$. Para cada incremento centrado el logaritmo del momento exponencial condicional tiene segunda derivada a lo sumo $c_i^2/4$, por la varianza con cambio de pesos y comparación con el punto medio. Integrando dos veces, iterando la esperanza condicional y optimizando el parámetro en Markov se obtiene la cota. Para decisiones independientes basta la variación máxima al cambiarlas de una en una. En una permutación uniforme se pueden revelar las imágenes de una en una y usar la variación máxima por una transposición, acoplando dos continuaciones mediante ese intercambio.

La cota con $t=n^{-1/10}$ permite sumar sobre $|h|<n$ y las $b$ letras. Los otros extremos se pagan con $-h$ y la simetría. Si $x+jk_p p$ sale de $I$ basta cobrar una franja extrema de anchura $\lceil bn/\sqrt{\log n}\rceil$ en el primer o segundo argumento. Por (3)–(4) cuesta $O_b(1/\sqrt{\log n})$ en el total de parejas, pues $\sum_{\mathcal C}1/(pq)=O(1)$. Así se cambia a ambas $X$, y (4) termina la prueba. Para la relación menor se usa el mismo razonamiento con la nueva cota en (6).

Por ejemplo, al sumar (10) con $h=0$ sobre $p\in A$ y $n^{0{,}50}<q\le n^{0{,}62}$, los productos $Z_p Z_q$ tienen masa $\log(370/368)\log(62/50)+o(1)$. Todas esas parejas satisfacen $pq\le n^{0{,}99}$. Para todo el triángulo de B-238 se obtiene, uniformemente en $|h|<n$,
$$
 \sum_{n^{c_n}<p\le\sqrt n<q,\ pq\le n} E Z_p(x)Z_q(x+h)
   =(1-|h|/n)\int_{1/e}^{1/2}\log(2-2t)\,\frac{dt}t+o(1).
$$
En efecto, al fijar $p=n^t$ el sumatorio interior de $1/q$ vale $\log(2-2t)+O(1/\log n)$ por §1 y en la suma contra $1/p$ basta partir el intervalo de exponentes en trozos fijos y luego afinar la partición. El cambio del límite inferior de $c_n$ a $1/e$ cuesta $o(1)$ por el mismo recuento.

**Longitud creciente y segunda aparición.** La prueba de (10) permite
$$
 b=\left\lfloor(w+1/\log n)^{-1/4}\right\rfloor\longrightarrow\infty .
$$
En efecto $b\le(\log n)^{1/4}$, el diámetro sigue siendo $\le20n$ y el error total es $O(b(\sqrt w+n^{-1/10}+1/\sqrt{\log n}))=o(1)$ con probabilidad tendente a uno. La unión sobre las letras solo multiplica la probabilidad de fallo por $b$. En particular, para las parejas $\mathcal T$ del triángulo anterior con $pq\le n/\sqrt{\log n}$ y la misma elección de $k_p$ de (10),
$$
 \sum_{(p,q)\in\mathcal T} E Z_p(x)Z_q(x)Z_p(x+u_{pq})Z_q(x+u_{pq})
   =\int_{1/e}^{1/2}\log(2-2t)\,\frac{dt}t+o(1).                       \tag{10a}
$$
Se aplica la inyección de §3.2 tras omitir $O(|\mathcal C|(1+\sqrt{\log n}))=o(n)$ incidencias, por (3)–(4). La diferencia antes de aplicar la inyección vuelve a tener signo porque $Z_p\le X_p$. Además de la elección anterior de $u_{pq}$ se admite **cualquier** múltiplo de $pq$ de tamaño uniformemente $o(n)$ elegido por pareja, ya que el coste del recorte sigue siendo $o(n)$. Para que los dos conjuntos de letras queden separados en (10a) basta por ejemplo tomar $u_{pq}=pq\lceil n/((\log n)^{1/8}pq)\rceil$, pues cada palabra se extiende a lo sumo $n/(\log n)^{1/4}$ desde su centro. Se mantienen los mismos $k_p$ en todos los ensayos.

### 4.1. El número de cuadros de desplazamientos que se pueden ensayar

Un cuadro $\mathbf h$ asigna a cada pareja ordenada $(p,q)\in\mathcal C$ un entero $|h_{pq}|<n$. No se pide simetría. Fijados la asignación de clases y los conjuntos $K_p$ de §4, se puede escoger **cualquier** familia $\mathcal H$ de cuadros tal que
$$
 \log\max(1,|\mathcal H|)\le n^{a_n},\qquad a_n\longrightarrow 1/e .
$$
Una vez fijada la familia hay una elección de $k_p\in K_p$, común a toda ella, tal que con las palabras de §4, incluso las de longitud creciente indicada allí,
$$
 \boxed{\quad
 \sup_{\mathbf h\in\mathcal H}\sum_{(p,q)\in\mathcal C}
 \left| E Z_p(x)Z_q(x+h_{pq})-\frac{1-|h_{pq}|/n}{pq}\right|=o(1).
 \quad}                                                               \tag{10b}
$$
También aquí sirve la elección independiente uniforme con probabilidad tendente a uno. Después de conocer las palabras se pueden seleccionar el cuadro y un subconjunto cualquiera de las parejas. Para un ejemplo de elección libre, se puede fijar una partición de las parejas en $\le n^{1/e+o(1)}$ grupos. Al final se elige un entero por grupo sin más restricción que su tamaño, pues el logaritmo del número de cuadros tiene una cota del mismo tipo. En particular se pueden incluir todos los cuadros constantes y se conserva (10).

**Prueba.** Retiro temporalmente las parejas con al menos un primo $\le n^{\alpha_n}$, donde
$$
 \alpha_n=\max(a_n,c_n)+\frac{4\log\log n}{\log n}.
$$
Como $\alpha_n\to1/e$, el coste en el lado izquierdo de (10b) es $o(1)$ **para todos los cuadros y todas las elecciones**. En efecto $Z_p\le X_p$, por lo que bastan (4), $|\mathcal C|/n=o(1)$ y la masa recíproca $o(1)$ del tramo retirado por §1.

Para las demás parejas sustituyo $h$ por $h_{pq}$ en $T_p$ del §4. Con $y=x+jk_p p=b_p+pt$, donde $1\le b_p\le p$ representa la clase de $p$, la condición para $q$ en el otro extremo se ha convertido en
$$
 b_p+p(t-jk_p)+h_{pq}\equiv a_q\pmod q .
$$
Es una clase de $t-jk_p$ por $q$ y el desplazamiento del índice es común en esa fila. Por eso (6) y la cota $O(\sqrt w)$ para la esperanza total siguen siendo válidas. La cota de rango $O(1/p)$ también vale para un entero distinto por pareja, por (4). Por tanto la suma de cuadrados de longitudes de rangos es $O(n^{-\alpha_n})$ usando $\sum_{p>n^{\alpha_n}}p^{-2}\ll n^{-\alpha_n}$. La probabilidad de superar la esperanza en $(\log n)^{-1/2}$ es
$$
 \le\exp\left(-c\,n^{\alpha_n}/\log n\right)
 \le\exp\left(-c\,n^{a_n}(\log n)^3\right)
$$
con una constante $c>0$. Se suma sobre la familia, las letras y los cuadros traspuestos con cambio de signo para el segundo extremo. Las franjas extremas se cuentan por cada pareja en sus propias coordenadas. Cada una aporta a lo sumo su longitud dividida por $pq$ más uno. Por tanto el coste total sigue siendo $O(b/\sqrt{\log n}+|\mathcal C|/n)=o(1)$ en media. Esto prueba (10b).

También subsiste (10b) si se multiplica el integrando por $Z_p(x+u_{pq})Z_q(x+h_{pq}+u_{pq})$, con $pq\mid u_{pq}$ y $\max |u_{pq}|=o(n)$, tras elegir el cuadro y las palabras. En efecto se traslada dentro de $T_{pq,h_{pq}}$ como en §3.2. El número de puntos perdidos por el recorte es $\le\sum_{\mathcal C}(|u_{pq}|/(pq)+1)=o(n)$. El total de fallos de palabras en las progresiones antes del traslado es $o(n)$ por (10b), (4) y el signo de las diferencias respecto a las incidencias. En los puntos trasladados se paga a lo sumo ese mismo total. Esta libertad de elegir un múltiplo del producto no aumenta el número de cuadros que hay que incluir en la unión de sucesos.

### 4.2. Ley exacta del peor error para cada presupuesto

Se puede calcular cuánto falla (10b) para **todos** los exponentes del presupuesto, y hacerlo simultáneamente en las subbandas. Para $\mathbf k=(k_p)_p$ con $k_p\in K_p$ y pesos $0\le\omega_{pq}\le1$ en $\mathcal C$, sea
$$
 \mathcal L_\omega(\mathbf k,\mathbf h)=
 \sum_{(p,q)\in\mathcal C}\omega_{pq}
 \left| E Z_p(x)Z_q(x+h_{pq})-\frac{1-|h_{pq}|/n}{pq}\right|.
$$
Los pesos son arbitrarios y fijos en el juego. Primero se proponen los cuadros posibles, después se elige una palabra por primo y al final se revela cuál de los cuadros se utiliza. Para $0\le a\le1$ defino
$$
 V_n(a,\omega)=
 \max_{\substack{\mathcal H\ne\varnothing\\\log|\mathcal H|\le n^a}}
 \min_{\mathbf k}\max_{\mathbf h\in\mathcal H}
 \mathcal L_\omega(\mathbf k,\mathbf h),\qquad
 M_n(a,\omega)=
 \sum_{\substack{(p,q)\in\mathcal C\\\min(p,q)\le n^a}}
 \frac{\omega_{pq}}{pq}.
$$
Aquí el parámetro $a$ es solo el exponente del presupuesto. Como en §4 exijo $|K_p|\ge n/(p\log n)$ y $|k|p\le n/\sqrt{\log n}$ para cada $k\in K_p$. Para $1\le b\le(\log n)^{1/4}$, sin exigir todavía $w=o(1)$, se tiene uniformemente en $a$, los pesos, los residuos y esos conjuntos
$$
 \boxed{\quad
 M_n(a,\omega)-O(1/\sqrt{\log n})
 \ \le\ V_n(a,\omega)\ \le\
 M_n(a,\omega)+O\left(b\left(\sqrt w+1/\sqrt{\log n}\right)\right).
 \quad}                                                               \tag{10c}
$$
En particular, en una sucesión crítica, con $b$ fijo o con la longitud creciente del §4, los extremos tienen diferencia $o(1)$. Para pesos uno y cualquier $a\in[0,1]$ fijo se obtiene
$$
 \boxed{\qquad
 V_n(a,1)=
 2\int_{1/e}^{\,\max(1/e,\min(a,1/2))}
    \log\!\left(\frac{1-t}{t}\right)\,\frac{dt}t+o(1).
 \qquad}                                                              \tag{10d}
$$
Así el umbral es exactamente $1/e$ para el exponente de $\log|\mathcal H|$. A partir de $1/2$ el error puede absorber toda la masa de parejas compatibles. El valor $1/e$ refleja el límite del corte inferior. Con $c_n\to c$ fijo en $(1/3,1/2)$, las pruebas de (6) y (10c) siguen siendo válidas y (10d) con $w=o(1)$ y longitud fija llevaría $c$ en lugar de $1/e$. Por tanto la aparición de $1/e$ en este cálculo no establece que sea óptimo para cubrir.

**Cota superior.** Uso la prueba de §4.1 con $\alpha_n=\max(a,c_n)+4\log\log n/\log n$. Aunque esta vez el tramo eliminado puede tener masa positiva, por $0\le Z_p\le X_p$ y (4) cada error tiene cota
$$
 \max\left(\frac{1-|h_{pq}|/n}{pq},\frac1n\right)\le\frac1{pq}.
$$
La última desigualdad usa $pq\le n$. El coste total de lo omitido es, pues, a lo sumo $M_n(a,\omega)+O(\log\log n/\log n)$. Si $a<c_n$, el tramo adicional comienza en $c_n$, y en cualquier caso su masa se acota por §1 y $\sum_p1/p=O(1)$, cortando en $1$ si fuera preciso. En lo conservado, la concentración del §4.1 controla los errores en conjunto, con pesos uno, por $O(b(\sqrt w+1/\sqrt{\log n}))$. Funciona aun cuando la familia se escoja tras conocer los residuos. No se pierde nada al introducir pesos menores, pues los módulos son no negativos. Si no queda ninguna pareja la cota ya está probada. Eso da el segundo lado de (10c).

**Cota inferior y falsación.** Pongo $\beta_n=\min(a,1/2)-4\log\log n/\log n$ y $P'=\mathcal P\cap[1,n^{\beta_n}]$. Todo primo de $P'$ tiene un compañero de la banda $A$ para $n$ grande, pues esta contiene más de un primo y $n^{1/2}n^{0{,}370}<n$. Para cada lista de enteros $|h_p|<n$, $p\in P'$, incluyo un cuadro dado por
$$
 h_{pq}=\begin{cases}
 h_p & p\in P',\\
 -h_q & p\notin P',\ q\in P',\\
 0 & p,q\notin P'.
 \end{cases}
$$
El logaritmo del número de cuadros es a lo sumo $|P'|\log(2n)\le n^a$ para $n$ grande, incluso usando solo $|P'|\le n^{\beta_n}$. Esta familia se puede fijar antes de conocer las clases. Después de **cualquier** elección de palabras tomo $h_p=k_p p$. Si $p\in P'$ y $Z_p(x)=1$, su primera letra asegura $Y_p(x+h_p)=1$, lo que fuerza $Z_q(x+h_p)\le X_q(x+h_p)=0$. Si solo $q\in P'$, la primera letra de $Z_q(x-h_q)$ requeriría $Y_q(x)=1$, incompatible con $Z_p(x)=1$. Se anulan a la vez todos los productos con algún extremo en $P'$. Como $|h_p|/n\le1/\sqrt{\log n}$, el error aportado es al menos
$$
 (1-1/\sqrt{\log n})\!
 \sum_{\substack{(p,q)\in\mathcal C\\ \min(p,q)\le n^{\beta_n}}}
       \frac{\omega_{pq}}{pq}.
$$
El primo menor nunca supera $\sqrt n$. Al pasar de $\beta_n$ a $a$ solo puede faltar una franja de masa $O(\log\log n/\log n)$ por §1, incluso si $P'$ es vacío. Así se obtiene el primer lado de (10c) sin ninguna hipótesis de cobertura.

Finalmente para (10d) se suma por el primo **menor** $p=n^t$ y se duplica para los dos órdenes. El otro primo está en $(p,n/p]$, con masa $\log((1-t)/t)+O(1/\log n)$ por §1. La misma sumación en exponentes usada para (10a) prueba la fórmula, que también vale con $a$ variable que tienda a un límite, usando ese límite en la integral.

La separación se conserva con la segunda aparición de §4.1 para cualquier límite uniforme $\max|u_{pq}|/n=o(1)$, añadiendo el coste de recorte y duplicando a lo sumo el error de transferencia en la parte conservada. Los ceros de la construcción inferior siguen siendo ceros. Para romper $1/e$ bastaría que en alguna subfamilia de parejas se forzara un error mayor que $M_n(a,\omega)$ en una constante fija para cualquier elección de palabras de longitud fija, con una familia propuesta antes de elegirlas. Los cuadros que alinean las primeras letras alcanzan la masa indicada pero por sí mismos no prueban esa separación.

## 5. Ventanas elegidas desde el choque

Elijo para cada $p$ cualquier conjunto de compañeros $\mathcal Q_p\subseteq\mathcal P\setminus\{p\}$ con $q\le Q_p\le n/p$. Considero los triples $(x,p,q)$ con $q\in\mathcal Q_p$ y $X_p(x)X_q(x)=1$, contados con su multiplicidad. Totalizan $O(n)$ por (3)–(4). Numero la fila de $p$ por $x=b+pt$ en su intervalo de índices $I_p$ como en §3. Sean
$$
 L_p=\max\left(1,\left\lceil\frac{p Q_p^2}{n\log n}\right\rceil\right),
 \quad f_p(t)=B_p(b+pt),\quad d_p(t)=D_{\mathcal Q_p}(b+pt)
 \qquad(t\in I_p).
$$
Para todo $\eta>0$, los triples cuyo índice $t$ pertenece a **algún** intervalo de índices $J\subseteq I_p$ con $|J|\ge L_p$ y $\sum_J f_p>\eta|J|$ son
$$
 \ll n\sqrt{w/\eta}.                                                    \tag{11}
$$
En particular, si $w=o(1)$, fuera de $o(n)$ triples toda ventana así de larga que contenga al choque tiene proporción $1-o(1)$ de colores únicos $p$. Es una proposición simultánea sobre las ventanas. No exige que un subconjunto arbitrario de la ventana tenga esa proporción.

**Transferencia local.** Para un primo fijo, sea $V$ la unión de una familia de intervalos de $I_p$, cada uno de longitud $\ge L=L_p$. Selecciono intervalos disjuntos en orden decreciente de longitud, omitiendo los ya intersectados. Cada omitido está en la ampliación por la longitud del seleccionado responsable a cada lado. Si la suma de longitudes seleccionadas es $T$, entonces $|V+[0,L-1]|\le4T$. Por positividad,
$$
 \sum_{t\in V} d_p(t)
 \le \sum_{y\in V+[0,L-1]} \frac1L \sum_{j=0}^{L-1} d_p(y-j)
 \ll \sqrt{TN}.                                                       \tag{12}
$$
Prolongo las congruencias en la suma de la derecha. Se ha aplicado Cauchy con (6) para $L$ consecutivos, pues $L\le N+1$ y la familia vacía no cuesta nada. Para las ventanas de (11), $T\le N\theta_p/\eta$. Sumo con $N=n/p$ y uso (3).

Hay una segunda conclusión en la banda de (1). Tomo $\mathcal Q_p=A\setminus\{p\}$ y $Q_p=n^{0{,}370}$ para $p\in A$ y ningún compañero para los demás. Fuera de $o(n)$ triples, para **toda** ventana $J\subseteq I_p$ que contenga al choque y tenga $|J|\ge m$ se cumple también
$$
 |J|^{-1}\sum_{t\in J} d_p(t)=s_A+o(1).                                \tag{13}
$$
En efecto, sea $l=\lfloor m/\sqrt{\log n}\rfloor$. La media móvil $d^*(y)=l^{-1}\sum_{j=0}^{l-1} d_p(y-j)$ de las congruencias completas tiene, por (6), diferencia respecto a $s_{\mathcal Q_p}$ de norma dos $o(1)$, normalizada por $N$ en $I_p+[0,l-1]$. Aquí $Q_p^2/N\le n^{3v-1}$, $v=0{,}370$. Para $J=[a',b']$ la suma de $d_p$ se encierra entre las de $d^*$ en $[a'+l-1,b']$ y $[a',b'+l-1]$, por recuento de las copias. Para cualquier tolerancia fija $\epsilon>0$, si falla (13) con ese error en una ventana, la suma de $|d^*-s_{\mathcal Q_p}|$ en su ampliación por la derecha es al menos $\epsilon|J|/2$ eventualmente, pues $l/m\to0$ y $1/p\to0$. Al seleccionar las ventanas disjuntas como antes, sus ampliaciones se solapan a lo sumo dos veces. El coste total de estas discrepancias es $o(N)$ por Cauchy, así que $T=o_\epsilon(N)$ uniformemente en $p$. Aplico (12), con $m\ge L_p$ para $n$ grande, y sumo. Una tolerancia que tienda a cero suficientemente despacio da (13).

Las conclusiones (11) y (13) coexisten en las mismas ventanas. Así la media de otros impactos se concentra en una fracción decreciente incluso en longitudes de orden $p m\le 2n^{0{,}48}$ del intervalo original. El tamaño es inferior al paso $pq$ de toda pareja de la banda. En particular, una misma etiqueta $q$ aporta a lo sumo un impacto en cada ventana de exactamente $m$ índices. Esto no controla la altura de los sitios que acumulan esos impactos.

## 6. Contraste sin congruencias globales

Construyo ahora el modelo anunciado. Mantengo $\mathcal P,\mathcal C$ de (3) con $c_n=1/e+1/\sqrt{\log n}$, así que para $n$ suficientemente grande $A\subseteq\mathcal P$ y
$$
 \sum_{p\in\mathcal P}1/p=1-\frac e{\sqrt{\log n}}+O(1/\log n)<1 .
$$
El extremo $0{,}368>1/e$ se comprueba sumando $1/j!$ desde $j=0$ hasta $6$. Aquí $X_p$ será el indicador de un conjunto arbitrario, con $Y_p,B_p$ definidos de la misma manera que antes. Las afirmaciones precisas, simultáneas para $n$ suficientemente grande con los errores indicados, son las siguientes.

1. Cada $X_p$ tiene $\lfloor n/p\rfloor$ sitios. Para $p\ne q$ hay exactamente $\lfloor n/(pq)\rfloor$ sitios comunes si $pq\le n$ y a lo sumo uno en el otro caso. Ninguna terna de etiquetas distintas aparece dos veces. Tanto el exceso como los huecos son $o(n)$.
2. Para $U=X$ y $U=Y$, se cumple
$$
 \sup_{0<|h|<n}\sum_{(p,q)\in\mathcal C}
 \left| E U_p(x)U_q(x+h)-\frac{1-|h|/n}{pq}\right|=o(1).              \tag{14}
$$
También se puede añadir a esa suma la diagonal de **todos** los primos con referencia $(1-|h|/n)1_{p\mid h}/p$. Es un error agregado en las etiquetas para cada $h$. No se afirma un error de un sitio para cada pareja desplazada. En $h=0$ se aplican los recuentos del punto 1 para $X$ y la exclusividad para $Y$.
3. En $A$, (2) vale para $Y$ y para $X$, pero
$$
 \sup_{m\le d\le 2m} E F_d(F_d-1)=o(1).                                \tag{15}
$$
En particular, las palabras de cada primo siguen teniendo en conjunto la masa correcta de primer orden, $\sum_{p\in A} E Z_{p,d}=s_A+o(1)$ por (2) y exclusividad salvo $o(n)$ incidencias. La discrepancia detectada en (15) es la de **dos** palabras sobre el mismo centro.

Esta construcción separa la repetición individual en esa escala de (9). El [anexo de la revisión de B-253](../../reviews/lectura_copias/informe.md) exige cantidades exactas de cada fila o pareja dentro de bloques prefijados. Aquí relajo ese requisito. Conservo los recuentos por pareja en el intervalo entero y trato también las parejas compatibles por encima y por debajo de la raíz. La reparación de parejas en sitios nuevos se inspira en [campoTernas, §2](../../../concentracion/ronda8/campoTernas.md) y ese anexo. El precedente directo del muestreo de casillas es [B-208, §7](../una_opcion/informe.md). Para cruzar la raíz se cuentan los errores agregados, incluidas las parejas con producto mayor que $n$.

### 6.1. Reservar las incidencias múltiples

Llamo activos a los primos de $\mathcal P$ con $p\le n^{1-c_n}$. Todos los que aparecen en $\mathcal C$ son activos. Su masa tiende a $\log(e-1)<0{,}6$, por ejemplo por $e<11/4$ y $e^{3/5}>7/4$ usando la serie con cola geométrica. Tomo $r=(\log n)^{1/10}$ y $M=\lfloor n/r^2\rfloor$ casillas abstractas. En cada una coloco cada primo activo independientemente con probabilidad $r/p$. Las casillas se sortean independientemente. Escribo $N_S$ para el número de casillas que contienen todas las etiquetas de $S$.

Para $p$ activo, $N_{\{p\}}\le 2n/(pr)$ simultáneamente con probabilidad tendente a uno. En efecto su media es $\le n/(pr)$ y el momento de base dos de una binomial de media $\mu$ es $\le e^\mu$. La cola en ese umbral cuesta $\le\exp(-(2\log 2-1)n/(pr))$, que admite unión sobre los activos. Los siguientes errores tienen esperanza total $O(n/\sqrt{\log n})$.

* En las parejas de $\mathcal C$, la suma de $|N_{\{p,q\}}-\lfloor n/(pq)\rfloor|$. La media está a distancia $\le r^2/(pq)$ de $n/(pq)$, la varianza es $\le n/(pq)$ y se aplica Cauchy con (3).
* En las demás parejas distintas, la suma de $(N_{\{p,q\}}-1)_+$. Se usa el segundo factorial dividido por dos. Basta
$$
 n^2\sum_{p\ {\rm activo}}\frac1{p^2}\sum_{q>n/p}\frac1{q^2}
 \ll \frac n{\log n}\sum_p\frac1p=O(n/\log n),
$$
con la última suma sobre activos. La suma interior sobre primos se acota por tramos diádicos usando $\pi$.
* Para ternas distintas, la suma de $(N_{\{p,q,l\}}-1)_+$. El mismo argumento da
$$
 O\left(n^2 r^2 \left(\sum_{p\in\mathcal P}p^{-2}\right)^3\right)
 \ll n^{2-3/e}r^2=o(n/\sqrt{\log n}).
$$
* La suma de $d^2$ en casillas de grado $d>10r$. En cada casilla $\mathbb E e^d\le\exp((e-1)r)$ eventualmente. Como $d^2\ll e^{d/2}$ y $1_{d>10r}\le e^{d/2-5r}$, la esperanza es exponencialmente pequeña en $r$, suficiente tras multiplicar por $M$.

Fijo una realización con las cotas de los primos activos y suma de errores $O(n/\sqrt{\log n})$, posible por Markov. Retiro las casillas de grado superior a $10r$. Para cada pareja y terna marco todas las casillas aún sobrantes sobre el tope respectivo, eligiendo las que se van a conservar por cada condición antes de retirar ninguna más. Borro la unión de las marcadas. Se han marcado $O(n/\sqrt{\log n})$ casillas y cada una arrastra $O(r^2)$ encuentros, por lo que la pérdida de parejas es $o(n)$. El primer descarte ya se pagó con la suma de $d^2$. No quedan excesos sobre los topes. Para cada pareja compatible añado las casillas exactas necesarias, con sus dos etiquetas solas. El total añadido es $o(n)$. Retiro cualquier casilla de grado menor que dos.

Llamo $S$ a la colección final, $d_s$ al grado de la casilla $s$ y $c_p$ al número de casillas de $p$. Se cumplen
$$
 \sum_{s\in S}d_s=o(n),\qquad 2\le d_s\le 10r,\qquad
 0\le c_p\le\lfloor n/p\rfloor .
$$
En efecto los activos cuestan a lo sumo $2n/(pr)$ más $\sum_{q:(p,q)\in\mathcal C}\lfloor n/(pq)\rfloor\le0{,}6n/p$ por primo, con $n/p\to\infty$ uniformemente, y los inactivos no reciben casillas. Para $p\in A$ hay además
$$
 c_p\gg \frac n{pr}.                                                    \tag{16}
$$
Basta contar solo sus parejas con $A\setminus\{p\}$, que suman $(s_A+o(1))n/p$ uniformemente pues $p|A|=o(n)$, y usar el tope de grado.

## 7. Colores simples de la banda de prueba

Pongo $u=0{,}368$, $v=0{,}370$, $P=n^v$, y
$$
 B=\lfloor n^{0{,}55}\rfloor,\quad R_0=\lfloor n^{0{,}16}\rfloor,\quad
 Z=\lfloor n^{0{,}73}\rfloor.
$$
Parto $I$ en bloques consecutivos de longitud $B$, salvo el último que puede ser más corto. Para cada bloque escojo dos enteros $r',z$ uniformes en $[1,R_0]$ y $[Z,2Z-1]$ respectivamente, independientes entre sí y entre bloques. En coordenada local $1\le t\le B$ del bloque, doy el color $p\in A$ si
$$
                         p\mid z-r't.                                 \tag{17}
$$
Incluso para $|t|\le 2B$ vale $0<z-r't<n^{2u}$ eventualmente por $0{,}16+0{,}55<0{,}73<2u$. No caben dos primos de $A$. Cada primo tiene una sola clase en el bloque por $r'<p$. Denoto sus indicadores provisionales por $V_p$.

En cualquier intervalo de $I$ cada recuento individual de $V_p$ difiere de la longitud dividida por $p$ en $O(n/B+1)$, luego el error sumado en $p\in A$ es $o(n)$. Para cualquier elección $|k_p|\le 12m$, el número total de cambios entre $V_p(x)$ y $V_p(x+k_p p)$ es $O((n/B+1)|A|(m+1))=o(n)$. En efecto fuera de los bordes de bloque no hay cambios y a cada lado de un borde se cuentan $\le |k_p|+1$ términos de la clase en una tira de longitud $|k_p|p<B$. Esto incluye la salida del intervalo.

Para $m\le d\le2m$, si aparece una palabra $p$ en $x$, el bloque de $x+dp$ da, al prolongar (17) hasta $x$, la misma divisibilidad, en el rango $|t|\le2B$. Como $12mP=o(B)$, hay a lo sumo dos bloques candidatos y un solo primo por bloque. Para que haya dos bloques candidatos $x$ debe estar a distancia $\le 12mP$ de un borde. Por tanto
$$
 \sum_{x\in I}\left(\sum_{p\in A}\prod_{j=1}^6 V_p(x+jdp)\right)
       \left(\sum_{p\in A}\prod_{j=1}^6 V_p(x+jdp)-1\right)
 \ll (n/B+1)mP=o(n).                                                   \tag{18}
$$
Solo se borrarán términos de $V_p$ al formar los colores únicos definitivos de $A$.

### 7.1. Las parejas a desplazamiento común dentro de un bloque

Compruebo que la ley en (14) es posible pese a (18). Para $0<h<n$, en dos posiciones $x,x+h$ de bloques distintos las probabilidades de $V_p,V_q$ son independientes, cada una $1/p+O(1/Z)$ o $1/q+O(1/Z)$ por el sorteo de $z$. El error de producto sumado en $p,q\in A$ es $o(1)$. Si están en el mismo bloque, para $p\ne q$ deben cumplirse
$$
 z\equiv r'C_{pq}\pmod{pq},\qquad C_{pq}=t+p(h\bar p\bmod q),
 \qquad p\bar p\equiv1\bmod q.                                        \tag{19}
$$
El signo es positivo porque se exige $z-r'(t+h)\equiv0\bmod q$. Como $2Z<pq$, la probabilidad conjunta es $1/Z$ multiplicado por la fracción de $1\le r'\le R_0$ para la que $\{r'C_{pq}/(pq)\}$ pertenece a $[Z/(pq),2Z/(pq))$.

Sean $H_0=\lfloor n^{0{,}05}\rfloor$, $\lambda=n^{-0{,}09}$ y $\xi=n^{-0{,}025}$. Aparto los $q\mid h$ y las parejas con
$$
 \left\|a h\bar p/q\right\|\le2\lambda
                 \quad\text{para algún }1\le a\le H_0,                 \tag{20}
$$
donde $\|\cdot\|$ es distancia al entero más próximo. Hay a lo sumo dos $q\mid h$. Para cada otro $q$ y $a$ el mapa sobre los residuos no nulos de $p$ es una permutación. Se apartan a lo sumo $O((1+P/q)(1+\lambda q))=O(P\lambda)$ primos por $a,q$. Así el coste total, sumando la probabilidad y la referencia de las parejas apartadas, es
$$
 \ll (P+P^2 H_0\lambda)/Z=o(1).
$$
En las restantes,
$$
 \|a C_{pq}/(pq)\|\ge \lambda
$$
por $H_0B/n^{2u}=o(\lambda)$. La media de $e(a r' C_{pq}/(pq))$ tiene módulo $\ll (R_0\lambda)^{-1}$ por la suma geométrica, también para los $a$ negativos con $1\le |a|\le H_0$.

Detallo el paso a intervalos. El núcleo no negativo
$$
 K(t)=H_0^{-1}\left|\sum_{j=0}^{H_0-1}e(jt)\right|^2
$$
tiene integral uno, frecuencias de módulo $<H_0$ y masa $O(1/(H_0\xi))$ a distancia $\ge\xi$ de cero, por la cota $1/(4H_0\|t\|^2)$. Convoluciono los indicadores del intervalo ampliado y contraído en $\xi$ por cada extremo con $K$. Sumando y restando la cota de cola, respectivamente, acotan el indicador puntual, incluidos sus extremos. Los coeficientes no constantes del indicador de un intervalo tienen módulo $\le1/(\pi |a|)$. Por tanto la fracción de los $r'$ difiere de la longitud en
$$
 O\left(\xi+(H_0\xi)^{-1}+
         \frac{\log(2H_0)}{R_0\lambda}\right)=O(n^{-0{,}025}).
$$
Después de dividir por $Z$ y sumar en las parejas se obtiene $O(P^2 n^{-0{,}025}/Z)=o(1)$. Todo es uniforme en $x,h$. La diagonal dentro de un bloque exige $p\mid h$ y por ello su probabilidad sumada es $o(1)$. Para dos bloques distintos se usa la suma de cuadrados de las probabilidades individuales, también $o(1)$.

### 7.2. Una sola elección para todos los desplazamientos

Para $N_{pq}(h)=\sum_{x\in I}V_p(x)V_q(x+h)$ con $p\ne q$, separo según los bloques de $x$ y de $x+h$. Cada sumando por par de bloques es cero o uno, ya que las dos clases dan una sola congruencia módulo $pq>B$ en un intervalo. Un bloque de partida toca a lo sumo dos de llegada y viceversa. Por tanto cada sumando comparte decisiones con $O(1)$ sumandos, los demás son independientes de él. Como una covarianza entre dos indicadores es a lo sumo la media del primero,
$$
 \operatorname{Var} N_{pq}(h)\ll \mathbb E N_{pq}(h),\qquad
 \mathbb E\sum_{p\ne q\in A}|N_{pq}(h)-\mathbb E N_{pq}(h)|
       \ll |A|\sqrt n=o(n).
$$
He usado $\sum_{p,q\in A}N_{pq}(h)\le n$. El §7.1 da el error de las medias y controla la diagonal directamente en esperanza. Cambiar las decisiones de un bloque modifica la suma de errores absolutos en $\le4B$ porque afecta a lo sumo $2B$ parejas de sitios y cada una tiene a lo sumo un color por extremo. Por la cota del §4, una desviación de $n^{0{,}9}$ cuesta $\le\exp(-c n^{0{,}25})$ para alguna constante $c>0$. Se suman las probabilidades sobre $h>0$, y para $h<0$ basta trasponer. Queda una elección simultánea con error $o(n)$ para las parejas de $A$, incluso con $1/p^2$ como referencia diagonal a $h\ne0$, cuya suma es $o(1)$.

## 8. Completar las filas del modelo

Coloco las casillas de $S$ en sitios distintos sin color provisional, con una inyección uniforme. Hay $(1-s_A)n+o(n)$ sitios disponibles, pues los $V_p$ son disjuntos. Es posible lograr, llamando $D_S$ al grado aportado por las casillas, que
$$
 \sup_{0<|h|<n} E D_S(x)D_S(x+h)=o(1).                                \tag{21}
$$
Para cada $h\ne0$ la esperanza se acota por $(\sum d_s)^2/(G(G-1))=o(1)$ si $G$ es el número de sitios disponibles, considerando las plazas no usadas como grados cero. Una transposición de la permutación de las $G$ plazas cambia la suma antes de dividir por $n$ en $O(r^2)$, pues solo toca las aristas con un extremo modificado. La concentración del §4 con desviación $n^{0{,}9}$ en esa suma admite unión sobre $h$.

Para cada $p\in A$ retengo exactamente $\lfloor n/p\rfloor-c_p$ sitios de $V_p$. Hay suficientes porque el error del tamaño previo era $O(n/B+1)$ y (16) lo supera por un factor que tiende a infinito. El total retirado es $o(n)$. Denoto los sitios retenidos por sus indicadores $L_p$. La ley de §7.2 se conserva en ellos porque cada retirada afecta a lo sumo dos parejas de sitios para ese $h$. Del mismo modo (2) se conserva, ya que cada cambio de un indicador de una fila paga a lo sumo dos términos en la suma, aun eligiendo $k_p$ después. La comparación vale para $X$ al añadir las $o(n)$ incidencias de $S$. La cota (18) pasa a los colores únicos por inclusión, pues en las casillas de $S$ nunca hay color único.

Sean $V$ las posiciones libres después de colocar $S$ y los $L_p$. Para cada $q\notin A$ de $\mathcal P$ reservo $l_q=\lfloor n/q\rfloor-c_q$ plazas. Hay suficientes por $\sum_p\lfloor n/p\rfloor<n$ y $|S|\le\sum_p c_p$. Coloco los $l_q$ colores simples y los huecos restantes en una permutación uniforme sobre $V$. Se cumplen así todos los requisitos del punto 1 de §6. En particular las únicas redundancias están en $S$ y el número total de incidencias es $n+o(n)$ por (3) y la cota de $\pi$. Falta justificar (14).

Para $h\ne0$, tratemos primero $V$ como un solo color auxiliar de masa $1-s_A$. En el cuadro de parejas por desplazamiento, incluidos todos los índices de $A$ y ese color, la diferencia en suma de módulos respecto al producto de las masas por $n-|h|$ es $o(n)$ uniformemente. Para las entradas de $A\times A$ ya está probado. Para obtener las filas y columnas restantes se resta del recuento individual en cada intervalo de partida o llegada, con los errores de §7 y los $o(n)$ cambios. Los sitios de $S$ alteran como máximo $2|S|$ parejas de sitios. Por otra parte
$$
 |V|=(1-s_A)n+o(n),\qquad
 \sum_{q\notin A,\ q\in\mathcal P}
 \left|\frac{l_q}{|V|}-\frac{1/q}{1-s_A}\right|=o(1)
$$
por redondeo y $\sum c_q=o(n)$. Al repartir el color auxiliar, las parejas de distintas plazas de $V$ usan muestreo sin reemplazo. El error en suma de módulos frente a dos muestras independientes es $\le 2/|V|$ por pareja de plazas, pues se puede repetir la segunda muestra si coincide con la primera. Queda el error deseado para las medias de todos los recuentos de colores, comparando con $(n-|h|)/(pq)$.

Para pasar a una realización, sea $\mathbf N$ el vector de recuentos de $Y_p,Y_q$ en $\mathcal C$ y en toda la diagonal para un $h$ dado. Tiene $O(n/\log n)$ componentes. Una transposición cambia su norma de diferencia en $\ell^1$, y por tanto en $\ell^2$, en a lo sumo ocho. Revelo la permutación como en §4. Cada incremento del vector de medias condicionales tiene norma euclídea $\le8$ por ese acoplamiento. Los incrementos son ortogonales en esperanza al condicionar en las decisiones anteriores, por lo que
$$
 \mathbb E\|\mathbf N-\mathbb E\mathbf N\|_2^2\le 64 |V|,\qquad
 \mathbb E\|\mathbf N-\mathbb E\mathbf N\|_1\ll n/\sqrt{\log n}.
$$
La segunda norma, como función escalar, también varía a lo sumo ocho por transposición. La cota de §4 con desviación $n^{0{,}9}$ permite fijar una permutación válida para todos los $h$. La referencia diagonal puede sustituirse por la de (14) porque $\sum_p p^{-2}+\sum_{p\mid h}1/p=o(1)$ uniformemente para $h\ne0$.

Por último el paso de $Y$ a $X$ en (14) cuesta a lo sumo $2 E D_S+E D_S(x)D_S(x+h)=o(1)$ por (21). Queda probado el contraste completo. Una ventaja del modelo es que también reproduce la versión de (5) con autocorrelación del exceso $o(1)$ en **todo** $h\ne0$, pues el exceso está dominado por $D_S$.

**Comprobación para las palabras crecientes.** En el modelo $w\asymp 1/r$. En efecto (16) sumada sobre $A$ da la cota inferior, pues cada casilla paga al menos la mitad de sus incidencias en exceso. La cota superior se sigue de $M$ casillas iniciales de grado restante $\le 10r$ y $O(n r^2/\sqrt{\log n})=O(n/r^3)$ reparaciones. Por ello $J_*$ de §3.2 es $O(r^{1/16})$. En §7 el coste de cambiar una fila por su traslado, sumado en todas las filas de $A$, sigue siendo $O((n/B+1)|A|(m\log n+1))$ con $|k_p|\le 2m\log n$. Las modificaciones posteriores en $A$ cuestan $O(n/r)$ por (16), la cota superior de $\sum_s d_s$ y los errores de redondeo por bloques. En total el error de (2) para cada elección en ese rango es $O(n/r)$. Puede multiplicarse por $2J_*$ y sigue siendo $o(n)$. De ahí que $\sum_{p\in A} E U_{p,d}=s_A+o(1)$ uniformemente, pero el lado izquierdo de (9b) es $o(1)$ para cualquier $m\le d,e'\le 2m$ por $U_{p,d}\le Z_{p,d}$ cuando $J_*\ge6$ y (15).

## 9. Qué queda abierto

Las dos referencias más simples no pasan todas las comprobaciones. En un proceso de colores independientes con probabilidades $(1/p)/s_{\mathcal P}$, para $k=1$ la esperanza de $\sum_{p\in A} E Y_p(x)Y_p(x+p)$ es a lo sumo $\sum_{p\in A}1/(p s_{\mathcal P})^2=o(1)$, frente a $s_A+o(1)$ por (2). Con un centro común en $I$ para las clases de $A$, fuera del centro hay a lo sumo dos de esas clases en cada punto porque tres primos dividirían una diferencia no nula menor que $n$. Descontar el centro en el recuento de parejas cuesta $O(|A|^2/n)=o(1)$ y la pérdida ya es al menos $s_A^2/2+o(1)$ en media. Esta última comprobación reproduce el mecanismo de las [correcciones de B-238, §3](../opus_superior/contraste.md). El contraste de §§6–8 evita ambos fallos y sí distingue (1).

**Ensayo en el campo finito.** Hay una dirección por etiqueta en la que falla por completo el análogo de (1) incluso conservando la repetición individual para **todos** sus múltiplos. Uso aquí solo la notación de [campoTernas, §§1–3](../../../concentracion/ronda8/campoTernas.md), independiente de la de los primos. En el grupo de tamaño $q^{19}$ de ese ejemplo, una fila de etiqueta $(t,u)$ viene dada por
$$
 U+tV+t^2W=u,\qquad Y+tZ=u\cdot AW,\qquad U_6=0.
$$
Para $b_0=A^{-1}e_6$ se tiene $(b_0)_6=0$ por alternancia. Completo el cambio de variables de su §3 tomando como dirección en $(U,V,W,Y,Z)$
$$
 \eta_{t,u}=(0,-t b_0,b_0,0,u_6/t).
$$
Sumar $j\eta_{t,u}$ conserva la fila para todo $j\in\mathbb F_q$. Dentro de ella, el valor de $V\cdot AW$ varía en $j(V_6+tW_6)=j u_6/t$ y por ello se conserva $Z-V\cdot AW$. Por la ecuación lineal en el parámetro de la fila, un punto de esta tiene varias etiquetas precisamente cuando $Z-V\cdot AW=0$, para $q>2$. Así también el color único es invariante en esa dirección. La reparación de §2 solo retira colores únicos y añade encuentros dobles en huecos. Cada color único reparado queda contenido en el anterior. Por tanto, si se exige una o más letras de ese color reparado con cualquier lista de múltiplos de su dirección, el centro tenía ese color único antes de reparar. No pueden coexistir dos palabras distintas en ningún centro. La repetición individual sigue teniendo error agregado $O(1/q)$ en media para un múltiplo arbitrario por etiqueta, pues solo se retiraron $O(q^{18})$ colores simples. Las parejas reparadas tienen en cambio segundo factorial de incidencias tendiendo a uno, por $(q-1)q^6$ etiquetas y $q^5$ encuentros por par distinto. Este contraste usa direcciones del grupo finito. No afirma (14) en ese grupo ni proporciona las progresiones enteras. Los §§6–8 dan el contraste independiente con primos verdaderos como nombres, desplazamientos enteros y (14).

En las clases verdaderas, cada centro con dos palabras tiene ambos primos. A la inversa, (9) muestra que para casi todos los multiplicadores de la prueba, la inmensa mayoría de las incidencias de parejas, **contadas por parejas**, genera las dos palabras. El hecho de que todos los términos de la palabra estén a distancia $\le12mP\ll\sqrt n$ no impide que en un centro nazcan muchas palabras. No he acotado la multiplicidad de esos centros. La técnica de centros racionales de §7 solo funciona en bloques cortos. No da una clase global por primo ni un contraejemplo para el problema 688.

**Ensayo siguiente.** En el intervalo entero, fijar un $d$ de la escala de (1) y formar en el gráfico de los colores únicos las parejas de puntos $(x+dp,p),(x+2dp,p)$ que prolongan hasta las seis apariciones. Sus abscisas $y,z$ determinan $p=(z-y)/d$ y el posible centro $2y-z$. Ensayar una cota para las coincidencias de esos centros antes de revelar las clases que pasan por ellos, usando además la repetición con el **mismo primo** en dos bloques separados por más de $n^{0{,}74}$. La identidad (9b) obliga a esas parejas a reaparecer en el mismo orden y con desplazamiento conocido. El contraste local de §7 no impone la fase de una clase a esas distancias. Un objetivo suficiente, más débil que un tope puntual en cada $d$, es que en alguna fracción positiva fija de los $d$ de $[m,2m]$ al menos una fracción positiva fija de las parejas de palabras exigidas en (1) tenga $2\le F_d\le T$ para algún $T$ fijo. En efecto $F_d(F_d-1)1_{F_d\le T}\le T(D_A-1)_+$, así que ello excluiría una sucesión crítica. Aún falta una estimación aritmética que imponga esa distribución.

Si se excluyera toda sucesión crítica con $o(n)$ huecos, existirían $\delta,\eta>0$ tales que para todo $n$ suficientemente grande en el corte $1/e-\delta$ hubiera al menos $\eta n$ huecos para cualquier elección. De lo contrario se extraería una sucesión con $\delta=\eta=1/j$ y $n$ estrictamente creciente. Por monotonía se obtendría entonces $\limsup\varepsilon_n\le1/e-\delta$, sin suponer alcanzado el supremo. El presente trabajo deja abierta esa deducción incondicional.

## 10. Procedencia y controles del autor

**Relevo B-261.** La reserva y la copia son las del encabezamiento. Solo difieren en `docs/research/priority-state.json`. No había remoto Git. Comprobé los documentos de procedimiento, estado, obstáculo, ficha, relevos y antecedentes pertinentes. En la copia, la clave de alcance es `5697c7d95e1bc010513122cbf9ecab4a1fe6a55128f73c573329b8e48073d0f1`. Cotejé también la referencia local `b5218fb81a3eea19447cd8316ff856eac3148d01`, versiones 87/13/155. Siguen iguales la reserva y las siete fuentes de la ficha. En esa referencia revisé las correcciones y alcances incorporados de B-238, B-253 y B-259. El contraste posterior de B-255, §3.2, usa la cuenta de parejas de una versión de trabajo de §6.1 y desarrolla otro control de cupos. Ningún argumento mío presupone su resultado. Al entregar, la referencia local `55bce813ac81dfd04794d4b38bf8390ff1aa4d8e`, versiones 87/13/156, había incorporado B-260 sin alterar la ficha B-261, su reserva ni esas siete fuentes.

Las siete primeras huellas corresponden a la ficha. Las demás documentan antecedentes de cálculo o comparación. Los dos últimos archivos se consultaron mediante `git show` en referencias posteriores, con las huellas que conservan en la indicada arriba. Consulté parcialmente el informe largo de B-196, en particular §1, el informe de B-208 en §7, el de B-257 hasta §3.2 para la comparación de §3.1 y el contraste de B-255 en §§1 y 3.1–3.2. La lectura del resto de investigaciones y del historial fue selectiva. Las estimaciones utilizadas se demuestran en este informe.

| Fuente | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/ecos_traslados/alcance.md` | `f257fe51dc0af9a703b07baf494dadfb9a9f64c5e0998f709c16f42d2b8a2fb9` |
| `research/packets/choque_entre_bandas/alcance.md` | `5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d` |
| `research/packets/todas_bandas/alcance.md` | `415f7e43ef4fa4672feea21439a29e86c26a98c1d47e3ad100dfa8d286dfaed0` |
| `research/packets/opus_superior/contraste.md` | `dc856dfa3679a2df301f6d000f9551808da4daabf5db1c405ab02afcce71af07` |
| `research/reviews/lectura_copias/informe.md` | `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334` |
| `concentracion/ronda8/campoTernas.md` | `5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504` |
| `concentracion/ronda7/saltos.md` | `4be206a78d3ab46da2f6fc4ae6f3bc835c607439a503e03b5cb7fd829fd2a190` |
| `concentracion/ronda7/revisiones/revision_saltos.md` | `73d45321359f083032feedca44482057d1d22e11c757fb443bf7d6948227cbf1` |
| `research/packets/ecos_traslados/informe.md` | `95428c349f998ff13d1f2e394fcaa23d93d84d6642956f36428a6ff0746ae80b` |
| `research/packets/choque_entre_bandas/informe.md` | `76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59` |
| `research/packets/espectro_farey/informe.md` | `488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2` |
| `research/packets/una_opcion/informe.md` | `896e291c3d65af45d84cea26b0ac9506319e83f2e4f1e25fca778df82baa4035` |
| `research/packets/giros_comunes/informe.md` | `6c3ca1ab437746442a062136b7c31311886c3a45f5877bada6d8e10a963cb45b` |
| `research/packets/opus_varias_filas/contraste.md` | `2c34731aa4feb826722011f74c00952e7f31362e214679e029f00bf748c1f0d7` |

**Comprobaciones finitas.** Python 3.12.14, biblioteca estándar, enteros, máscaras de bits y fracciones exactas. Ejecuté desde la raíz de la copia los siguientes comandos. El SHA-256 de `verificar.py` es `e2686aea3e6e69f68ddbc584dac1fa37bccff910766b88d326124c904fb78cb6`.

```sh
python3 -B research/packets/proceso_colores/verificar.py
python3 -B research/packets/proceso_colores/verificar.py --self-test
python3 -B -O research/packets/proceso_colores/verificar.py
python3 -B -O research/packets/proceso_colores/verificar.py --self-test
git diff --check
git diff --no-index --check /dev/null research/packets/proceso_colores/informe.md
git diff --no-index --check /dev/null research/packets/proceso_colores/verificar.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/proceso_colores --allow-no-receipt --strict-warnings
sha256sum research/packets/proceso_colores/{informe.md,verificar.py}
```

Con y sin `-O` obtuve en salida estándar, respectivamente en la ejecución normal y con la mutación, códigos 0 y 10. Los cuatro procesos se ejecutaron también con límite de 8 segundos y 2 000 000 000 bytes de espacio de direcciones por proceso, sin mensajes en la salida de errores.

```text
CONTROL_OK (360, 88, 4) ('11/100', '3/500') (25328, 1084, 6024, 54, 20) (381, 43, 660) 3576 (42, 90) (72, 1, 11100) ((6, 3, 2), 11, 80, 621) (3600, 8) (16, 256, 175, 1376, 64) (63958, 50972)
VIOLATION: signo CRT 11 13 1 1 1 [67] [78]
```

* Se confrontan 360 cálculos de (19) con las dos divisibilidades directas, con 88 aciertos y cuatro extremos del intervalo semiabierto. El mutante invierte el signo de $h$ y da 78 donde corresponde 67. El margen mínimo de las desigualdades estrictas de exponentes ensayadas es $3/500$.
* Se prueban 25 328 recuentos en intervalos, con 1 084 casos positivos de diagonal trasladada. Se ejercitan la descomposición de los errores, la carga por índice, los bordes, Cauchy, 54 coincidencias ordenadas de palabras de seis colores iguales y 20 coincidencias que sobreviven en dos centros. La enumeración de 381 máscaras comprueba (7) tanto sobre índices como sobre enteros del intervalo original. Hay 43 casos de energía cero y 660 con repeticiones de residuos. Se ensayan los recubrimientos en 3 576 casos de ventanas.
* Los dos bloques con el último truncado dan 42 recuentos y 90 términos entre bloques. En otra configuración hay 72 palabras aisladas y una coincidencia en $x=11100$ que exige un borde. El control de reparación activa los tres tipos de poda, elimina once casillas marcadas y añade ochenta de pareja. El recuento final de 621 sitios ocupados se coteja con las cuotas individuales, de parejas y de ternas. El control de permutaciones recorre 3 600 casos y alcanza la variación máxima ocho en una transposición.
* Para los cuadros de §4 se ensayan 16 elecciones por 16 cuadros. Los 16 cuadros alineados anulan sus productos y en 175 de las 256 pruebas se observa algún producto positivo. La suma de los pisos de las referencias alineadas antes de normalizar es 1376. En un segundo ensayo se comprueba por fracciones el intervalo de error del juego para cuatro cuadros y las 16 elecciones. En 64 comprobaciones el primo pequeño aparece solo en el segundo extremo.
* Para el campo finito se revisan 63 958 casos en el último bloque alternante de dos coordenadas, con 50 972 incidencias de color simple. Se incluyen pasos nulos y no nulos sobre los cuerpos de tres y cinco elementos.

Ejecuté también `python3 -B research/packets/NOMBRE/verificar.py` con y sin `--self-test` para `ecos_traslados`, `choque_entre_bandas` y `todas_bandas`. En los tres casos se obtuvieron `CONTROL_OK` con código 0 y `VIOLATION:` con código 10 para la mutación. La comprobación de diferencias no emitió diagnósticos. Con `--no-index` el código 1 señala los archivos nuevos frente a `/dev/null`. El control público de la copia informó de 2449 archivos, 482 módulos, 256 lemas y objetivos, 119 investigaciones y 8 reservas, con `Control local OK.`. La puerta de comprobación dio `PASS` para un programa, sin errores ni avisos. No se suministraron recibo ni manifiesto de constantes.

**Alcance de la entrega.** El programa comprueba identidades y casos que podrían refutar pasos concretos. Los límites son argumentos escritos de autor, pendientes de revisión independiente. No ejecuté Lean, pues solo se añaden el texto y su comprobador. No se modifica la cota de primer orden. Queda como relevo el ensayo de §9 sobre la multiplicidad de centros con dos palabras que se repiten a distancia de un múltiplo de $pq$.
