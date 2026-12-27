# B-195 · Dictamen independiente sobre los cargos posteriores

Codex, lectura_tardios, 26 de diciembre de 2026. Revisión de [cargos_tardios](../../packets/cargos_tardios/informe.md), de su [programa](../../packets/cargos_tardios/verificar.py) y del [recibo](../../packets/cargos_tardios/gate0_receipt.json). Base `9a8744d5039f803586700452a8326f72988c1f65`, copia `6d11197afdf86f4a5528c32bd8584186ca83a9b7` en `r20/lectura_tardios`, versiones 38/6/66 y clave `632d38469f9055cf624ea4da29c7f4a90890b2aabcf5d784a3845ab938b2bf5f`. Al empezar, `main` coincidía con la copia y la reserva era la única diferencia respecto de la base. Sin remoto configurado.

**Dictamen favorable como prueba escrita en el dominio declarado.** Confirmo (3)–(5), la variación, la suficiencia de (6), la extensión de §5 bajo (16) y los §§6.1–6.2. La ganancia en (2) es no negativa. Permite excluir, entre otros, el patrón de un grado intermedio único en las bandas indicadas. El factor exponencial en general y la minoración sin término de error adicional de B-193 siguen abiertos. El §6.3 prueba una obstrucción para medidas. El §6.4 la realiza para conjuntos ordenados con clases genuinas en $C$, sin imponer las congruencias en $B$. Los dos apartados son válidos con esos alcances. El §8 de este dictamen es una propuesta separada del revisor.

**Ensayo y parada.** La cuestión era si el cargo del primer acierto puede descontar repeticiones sin dejar un coste incontrolado en los aciertos posteriores, uniformemente en todas las selecciones finales. Partí de los prefijos de [B-193](../variacion/alcance.md), busqué fallos por dependencia entre ofertas, cambios de grupo, perfiles de muchos grados y etiquetas excluidas del primer acierto. El criterio era reconstruir cada implicación en la versión exacta o aislar el primer fallo y la parte recuperable. La alteración más discriminante fue restringir a $F(P)$ el segundo momento de la parábola.

## 1. Hipótesis y magnitudes

Sea $I=\{1,\ldots,n\}$, $E$ la media espacial y $X_{p,z}$ la clase módulo $p$ dentro de $I$. Defino $T_{p,z}f=pE1_{X_{p,z}}f$. Para $1/2<a<b<1$ **fijos** se sortean ofertas en $(n^a,n^b]$ en cualquier orden prefijado. Dada la historia completa de ofertas anteriores, cada clase tiene probabilidad condicional de inclusión $\le\beta_n n/p^2$ casi seguramente, con $0<\beta_n\to0$ determinista. Tras ver todo se eligen $H$ de primos hasta $n^a$ y $C,B$ en la banda, disjuntos, con $p<q$ para $p\in C,q\in B$. Se permiten omisiones y menús vacíos. Hay una clase por primo usado, ofrecida en $C$ y libre en $H,B$. Una clase libre puede aparecer en un menú. El primer acierto se asigna al menor primo de todo $C$ que acierte, con independencia del orden de revelación.

Con $D_A=\sum_{q\in A}1_{X_q}$, $s_A=\sum_{q\in A}1/q$, pongo $D=D_B$, $T=s_C$, $Y_0=\{D_H=0\}$, $Y_*=Y_0\cap\{D_C=0\}$. En $Y_0$ denoto por $F(p)$ los puntos del primer acierto $p$, $F(P)=\bigcup_{p\in P}F(p)$ y $F=F(C)$. Entonces
$$
 v=E1_{Y_*}1_{D>0},\quad h/n=E1_{Y_*}-v,\quad
 G=s_B-(1+T)v,\quad \Gamma=E1_{I\setminus Y_0}D,\quad
 \Delta=E1_{Y_*}(D-1)_+ .
$$
Sea $m_P(r)=\sum_{p\in P,\ p<r}1/p$. El cargo adicional es $M=\sum_{r\in C}m_C(r) E1_{F(r)}1_{D>0}$. Vale $\rho D=1_{D>0}$ con $\rho=1/\max(1,D)$.

Uso $L=\log(2n)$, $\ell=\tfrac12\min(L,\log(1/\beta_n))$, $\theta=\sqrt\ell/L$, $V_n=\exp(L/\ell^{1/4})$. Para $n$ grande, $\ell\to\infty$, $1/\theta=o(L)$, $V_n=n^{o(1)}$ y $\log V_n\gg L^{3/4}$. El tope $n^b\le N\le n/V_n^2$ es determinista. Las filas de $B$ se parten íntegramente en $\le N$ segmentos de términos consecutivos en total, etiquetados por la fila. Se eligen también cualquier subfamilia $A$ de segmentos, de grado $d\le D$, y $P\subseteq C$ **común**. Los bloques $(P_i,\min(2P_i,n^b)]$ parten de $P_1=n^a$ y duplican el extremo inferior. Escribo $C_i$, $s_i$, $F_i$ por sus datos y $w_i=\prod_{j<i}(1+s_j)$. En $F_i$ el índice $i=i(x)$ es el del primer acierto. Se usa $z_i=1$ para todos los bloques o $z_i=w_i$ para todos.

Un grupo $J$ es una sucesión de bloques consecutivos. La partición en grupos y, por grupo, la partición de $I$ en celdas $S$ pueden escogerse al final. Hay $\le g_n$ grupos, con $g_n\log L/L\to0$ determinista. Cada grupo, con $R_J=\min_{i\in J} P_i$, tiene un diccionario de $\le e^{R_J}$ particiones prefijadas, de $\le R_J/L^3$ celdas cada una. La simultaneidad es para todas las elecciones anteriores dentro de estos datos. Para cada sucesión admisible y cada tolerancia fija, la probabilidad de superar la tolerancia en alguna elección tiende a cero. No se toma un supremo sobre los diccionarios posibles después de ver las ofertas ni sobre velocidades de $\beta_n$.

## 2. Reconstrucción de las entradas

### Masas, criba y átomo cero de B-163 y B-167

Cada fila aporta $1/p+O(1/n)$. Las potencias primas en $(m,2m]$ contribuyen cada una con al menos $\log p$ a $\log\binom{2m}m$, luego $\psi(x)\ll x$ por suma diádica y $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En la factorización de $\lfloor x\rfloor!$, reemplazar pisos por cocientes cuesta $O(\psi(x))$ y eliminar las potencias propias cuesta $O(x)$ por la convergencia de $\sum_{l\ge2}\log l/(l(l-1))$. Así $\sum_{p\le x}\log(p)/p=\log x+O(1)$ y por sumación parcial la masa en $(n^u,n^v]$ es $\log(v/u)+O_u(1/\log n)$ para exponentes fijos positivos. En particular $s_i\ll_a1/L$, $T+s_B\le\log(b/a)+o(1)<\log 2$ eventualmente, $1\le w_i\le e^T$, $ED=s_B+O(n^{b-1})$.

Reconstruí la criba del [informe B-163, §2](../../packets/poisson_altos/informe.md). Para $F_g(t)=\sum_{x\le n}g(x)e^{2\pi ixt}$, por ortogonalidad
$$
 \sum_{p}\frac n{p^3}\sum_z|T_{p,z}g-Eg|^2
 =\frac1{n^2}\sum_{p}\frac n{p^2}\sum_{j=1}^{p-1}|F_g(j/p)|^2.
$$
Para puntos con arcos centrados de longitud $\delta$ y multiplicidad ponderada a lo sumo $A$, sumar la media de $|F_g|^2$ y la integral de $2|F_g F'_g|$ en cada arco da la cota $A(\delta^{-1}+4\pi n)\sum_x g(x)^2$ para la suma ponderada de los valores centrales, por Cauchy y Parseval.

En una progresión coprima de paso $d$ con $U$ índices consecutivos, el número $m$ de primos $>\sqrt U$ es $\ll dU/(\varphi(d)\log(2U))$. En efecto, para cada módulo libre de cuadrados $r\le\sqrt U$ coprimo con $d$, se resta a los índices la raíz de la progresión módulo $r$. Cada índice de primo da suma de Ramanujan $\mu(r)$ por el resto chino. Cauchy fuerza energía $\ge m^2/\varphi(r)$ en las frecuencias reducidas de denominador $r$, incluido $r=1$. Por su separación $1/U$ y la cota de arcos, tras trasladar los índices la energía total es $\ll Um$. La suma de $1/\varphi(r)$ domina la suma armónica de los coprimos con $d$ hasta $\sqrt U$ al agrupar por radical. Esta domina $\varphi(d)/d$ veces la suma completa, al separar la parte formada por primos de $d$.

Para un centro $t$ tomo una sola aproximación primitiva $h/d$ por palomar con $d\le\sqrt n$ y $\lambda_0=\max(d,n|dt-h|)\le2\sqrt n$. Al levantar $j$ de modo que $|j-pt|\le p/n$, en $P<p\le2P$ se tiene
$$
 1\le |v_0|=|dj-hp|\le4\lambda_0 P/n,\qquad
 (v_0,d)=1,\qquad |v_0-p(dt-h)|\le 2dP/n .
$$
La no anulación usa $p>d$. Un mismo $v_0$ fija la progresión coprima de $p$ y para cada $p$ fija $j$. El bloque entero si $\lambda_0=d$, o la última desigualdad en otro caso, permiten $U=\lceil4P/\lambda_0\rceil+2$ índices. Aquí $\log U\gg_a L$ y $p>\sqrt U$. Sumando primero $n/p^2$ en los bloques $P\ge |v_0|n/(4\lambda_0)$ queda $\ll_a d/(\varphi(d)|v_0|L)$. Para sumar en $1\le|v_0|\le n$ se usa que $(l,r)\mapsto lr$ es inyectiva con $l\mid d$, $(r,d)=1$, y $\sum_{l\mid d}1/l\ge d/(2\varphi(d))$ por el producto de $1-p^{-2}$. La multiplicidad ponderada es $O_a(1)$ en los arcos de longitud $1/n$. Queda la cota (10) del autor con $O_a(Eg^2)$ para toda función real **común** a la banda.

Para el átomo cero cotejé también [B-163, §§3–5](../../packets/poisson_altos/informe.md) y [B-167](../ley_altos/informe.md). Detallo el paso que proporciona uniformidad aun cuando se escoge una parte de $C$ después. En un tramo $(n^u,n^v]$ con $v-u<1-b$ y listas prefijadas $L_p$, escribir $H_p$ por el indicador de tocar la lista. El producto de $1+n^u H_p/p$ tiene esperanza $\le \exp(n^u\beta_n\sum n|L_p|/p^3)$ por condicionamiento sucesivo. Dado $\log(1+x)\ge x/2$ en $[0,1]$, exceder $2\beta_n\sum n|L_p|/p^3+r$ en masa cuesta $\le e^{-n^u r/2}$.

Para un grado libre $f$ de la banda con $Ef\le2$ y $D_2=Ef^2$, se suprime de la consulta la fila propia y se conserva la referencia $Ef$. Con $U=n^{b+v-1}$, observar un primo uniforme entre los $K$ de la banda da $Kp/n$ veces su número de puntos en la clase consultada, cero en primos ausentes o en el propio $p$. Es una variable en $[0,U]$ por $pq>n$, con media $y=T_{p,z}f_{-p}$. Para $0<\eta<1/10$ fijo, $\epsilon=\eta/100$, $\eta\le t\le U$, bastan $O_\eta((U/t)L)$ extracciones independientes para error $\le\epsilon(t+y)$ en todas las consultas. La secante da $\mathbb E e^{s(X-y)/U}\le e^{ys^2/U}$ para $|s|\le1/2$, y $s=\pm\epsilon/2$ permite la unión sobre $<n^2$ clases. Entre perfiles con esa palabra y la misma media redondeada a paso $\eta/16$ se prefija el de menor $D_2$. Las consultas difieren en $\le4\epsilon(t+y')$ con $y'$ la del representante. Un desvío $>t$ se transmite al umbral $t/2$ del representante, pues de lo contrario el desvío original sería $\le t/2+4\epsilon(3t/2+2)+\eta/16\le t$. Se marca su propia clase además si $t<4$. Para $t\ge4$ solo es posible un desvío estricto positivo de más de $t/2$ y reponer la fila lo conserva.

La criba cuesta entonces $O_a(\beta_n(1+D_2)/t^2)$ incluida la marca extra. Elegir $r=n^{-\kappa}/t$ con $0<\kappa<1-b-v+u$ hace que el exponente supere el coste $O_\eta(UL^2/t)$ de las palabras incluso en el último nivel. Sumar en $t=2^j\eta$ con peso $2t$ y pagar $\eta$ por unidad de masa restante da error $o_{\mathbb P}(1)(1+D_2)$ tras hacer pequeña $\eta$. Tomar $f=D_C$ y sumar en un número fijo de tramos cuenta $ED_C(D_C-1)$ exactamente por pares ordenados. Se obtiene
$$
 |ED_C^2-(1+T)ED_C|\le o_{\mathbb P}(1)(1+ED_C^2).
$$
Absorber primero acota el segundo momento y después lo identifica con $T+T^2+o_{\mathbb P}(1)$, también para cada parte seleccionada.

Para el átomo cero basta retener $m$ tramos de exponentes de igual anchura salvo una franja inicial de ancho $(b-a)/m^2$ en cada uno. Con $m$ grande fijo, los supervivientes anteriores al grupo de inicio $n^u$ se describen con $O(n^w L)$ bits para algún $w<u$ fijo, incluido $H$. La cota de listas anterior para discrepancias de indicadores $>t$ cuesta $O_a(\beta_n/t^2)$ por la criba, y su cola con $r=t$ absorbe esas descripciones. Así, uniformemente, las incidencias de un grupo de masa $s$ en los supervivientes contribuyen $s$ veces su proporción salvo $o_{\mathbb P}(1)$. Sustituir incidencias por posiciones cuesta a lo sumo el momento factorial $s^2+o_{\mathbb P}(1)$ ya probado. La iteración multiplica por $1-s$ en cada paso. Tanto $\sum s^2$ como el coste de devolver las franjas descartadas son $O_a(1/m)+o_m(1)$ en las partes deterministas. Fijar $m$ suficientemente grande antes de $n$ da
$$ E1_{Y_*}=e^{-T}E1_{Y_0}+o_{\mathbb P}(1). $$
Es la única conclusión de la ley conjunta que se necesita. No hay hipótesis de momento sobre $D_B$.

### Inversión y tercer muestreo de B-180

En [B-180, §2](../../packets/primer_acierto/informe.md) se toma $0<\eta<1/10$ fijo. Para $A_0$ grande en función de $\eta$ y $|z|<1$, sean
$$
 h(y)=\int_0^1 e^{-A_0ty}\,dt,\quad f(z)=1-h(1/(1-z)),\quad f_0=f(0)>1-1/A_0 .
$$
Como $\Re(1/(1-z))>1/2$, se tiene $|1-f|\le4/A_0$. Para los coeficientes $q_j$ de $f/f_0$, Parseval en círculos de radio creciente a uno aplicado a $(1-f)/f_0$ **descartando el término constante** da $\sum_{j>0}q_j^2\le16/(A_0f_0)^2\le\eta$. Sea
$$
 y=\frac{1/(1-w)-(1-\theta)}{\theta},\qquad
 U(w)=\left(\theta+\frac{1-\theta}{y}\right)\frac{1-h(y)}{f_0}.
$$
Para $|w|<1$ se tiene $\Re y>1-1/(2\theta)$. La identidad $(1-h(y))/y=\int_0^1\int_0^t A_0 e^{-A_0sy}\,ds\,dt$ elimina la singularidad y acota $U$ por $\exp(O_\eta(1)/\theta)$. Cauchy con radios crecientes a uno da la misma cota para los coeficientes reales $u_l$. Sustituir $w=\theta z/(1-(1-\theta)z)$ convierte $U(w)/(1-(1-\theta)z)$ en $f(z)/f_0$. Por coeficientes $q_j=\mathbb E u_{\operatorname{Bin}(j,\theta)}$, $q_0=1$.

Sean $N_1,N_2,N_3$ recuentos independientes de $j$ filas con tasas $2\theta,2\theta,\theta$ respectivamente. Con $m_0=(1-2\theta)/(1-\theta)$ y $Z=(m_0/2)^{N_1+N_2}u_{N_1}u_{N_2}+\eta\theta 1_{N_3=0}$ se tiene
$$
 k_j=\mathbb E Z=m_0^{2j}q_j^2+\eta\theta(1-\theta)^j,\qquad
 k_0\ge1,\quad k_j>0,\quad\sum_{j\ge0}k_j\le1+2\eta.
$$
En efecto, ponderar por $(m_0/2)^l$ el átomo $l$ de tasa $2\theta$ da $m_0^j$ veces el de tasa $\theta$. Además $0<m_0\le1-\theta$ cuando $\theta\le1/8$. El cuadrado de este peso es a lo sumo el peso. La segunda potencia del primer producto de $Z$ tiene así media $\le\exp(O_\eta(1)/\theta)(1-\theta)^j$. El tercer recuento aporta el sumando que permite dividir por $k_j$ incluso si $q_j=0$. En particular
$$
 |Z|\le C_n,\qquad \mathbb E Z^2\le C_n k_j,\qquad
 C_n=\exp(O_\eta(L/\sqrt\ell))=V_n^{o(1)} ,
$$
incluyendo el factor $1/(\eta\theta)$. Es (11), con una misma tasa y sucesión en toda la banda.

### El paso de prefijos en B-193

El antecedente es [(C) del §8 de segmentos](../segmentos/informe.md). Para altura fija $K\ge1$ permite
$$ s_P E1_{Y_*}\min(d,K)\le E1_{F(P)}d+o_{\mathbb P}(1). $$
Reconstruí el cambio respecto de [B-185, §4](../../packets/primer_libre/informe.md). Se muestrean segmentos de $A$ independientemente a tasa $\omega'_i=P_i V_n/n$, con esperanza de tamaño $\le P_i/V_n$. Se usa $1_{\text{algún segmento}}/\omega'_i$, de media geométrica $G'_i(d)$ y segundo momento $G'_i(d)/\omega'_i$. Al suprimir la fila consultada se garantizan la independencia por posiciones y el factor $(p/n)C_n/\omega'_i\le V_n^{-1/2}$ para la concentración. Fuera de la clase propia, $G'_i(d)\ge (1-\lceil K\rceil\max_i\omega'_i)\min(d,K)$, conservando hasta $\lceil K\rceil$ sumandos, pues $\max_i\omega'_i=o(1)$. Esta última función multiplicada por $1_{Y_*}$ es común y tiene segundo momento $\le2K$. Con el núcleo anterior, una sola agrupación y el argumento de listas del §3 siguiente basta una criba sobre esa función. En el primer acierto $G'_i(d)\le d$ y en los siguientes los coeficientes, junto con $k_0-1$, suman $\le2\eta$, luego el coste adicional es $\le2\eta Ed$. Queda (C) al tomar $\eta$ pequeña. Esta descripción por muestras de segmentos y los redondeos de las funciones comunes proceden de [B-79](../../packets/menus/informe.md), [B-170](../../packets/omisiones2/informe.md) y B-185.

Para el orden estudiado basta aplicar (C) a prefijos de $C$ en un número $m'$ fijo de tramos de exponentes, con $P$ restringido al último tramo del prefijo. Allí los supervivientes finales son $Y_*$ más los $F(r)$ de tramos ulteriores. Sumar y usar $\min(d,K)\ge d\min(1,K/D)$, tomando el factor uno si $D=0$, deja fuera solo pares del mismo tramo, de coste $\le Ed$ por la mayor masa de un tramo, $O_a(1/m')+o_{m'}(1)$. Se elige $m'$ antes de $n$. Así aparecen los coeficientes de (A) a altura uno
$$
 r(q)=T,\qquad d_q=\frac1{1+T},\qquad w_q(P)=s_P,\qquad
 L_\sigma(P)=\sum_{r\in C}m_P(r) E1_{F(r)}1_\sigma\rho .
$$
La suma de los $L_\sigma(C)$ es $M$. No se necesita (D) ni se presupone la igualdad (F) para el orden inverso al que se probó. El §4 siguiente reobtiene directamente el paso con la ganancia, sin acumular errores probabilísticos al variar un prefijo.

## 3. Consulta y simultaneidad de B-195

### Momentos y tamaño máximo

Sea $\eta$ como antes, recíproco de un entero. Escribo $\omega_i=P_i/(NL^2)$, $r_i=1-\omega_i$, $G_i(d)=\sum_{l<d,\ l\ge0}r_i^l$, $b_i(d)=r_i^d(d-1)_+$ y
$$
 \tau_i=\min\left(\frac12,\frac{P_i\sqrt n}{N^{3/2}L^3 V_n}\right),
 \qquad \tau_J=\min_{i\in J}\tau_i .
$$
Abrevio $\omega=\omega_i$ y $r=r_i$. Para $N_d\sim\operatorname{Bin}(d,\omega)$, cada átomo $j!(r/\omega)^j1_{N_d=j}$ tiene media $r^d(d)_j$. Se resta del indicador $1_{N_d>0}/\omega$ la combinación de los átomos $2,3$ con coeficientes $(1-\eta)(2t-2t^2)$ y $-(1-\eta)t^2$, $0\le t\le\tau_i$. Dado que $d^2(d-1)=(d)_3+2(d)_2$, la media del resultado $R_t$ es
$$
 y_t^{(i)}(d)=G_i(d)-(1-\eta)b_i(d)(2td-t^2d^2).
$$
Para $d\ge1$, $G_i(d)\ge1+b_i(d)$. Restar a lo sumo $(1-\eta)b_i(d)$ preserva el límite inferior $1_{d>0}$ y también $\eta G_i(d)$. Para $d=0$ todo se anula. Solo se exigen estas desigualdades en media.

Con $H_i=1/\omega+\tau_i^2/\omega^3$, la desigualdad $2t/\omega^2\le1/\omega+t^2/\omega^3$ da $|R_t|\ll H_i$. La media del módulo de los correctores es
$$
 (1-\eta)r^d[(2t-2t^2)(d)_2+t^2(d)_3]
 \le r^d(d-1)_+\{2td+(td)^2\}.
$$
Si $td\le4$ queda $\ll G_i(d)$. Si $td>4$ el corchete de la cota final es a lo sumo $3((td)^2-2td)$ y la media queda $\ll y_t^{(i)}(d)$. En ambos casos $\mathbb E|R_t|\ll_\eta y_t^{(i)}(d)$ y $\mathbb E R_t^2\ll_\eta H_i y_t^{(i)}(d)$. La segunda rama del mínimo en $\tau_i$ da, aun si el mínimo es $1/2$,
$$
 (p/n)H_i\le 2NL^2/n+2/V_n^2\le(2L^2+2)/V_n^2 .
$$
Es el paso donde se usa $N\le n/V_n^2$. Para $N=n^\delta$ y $3\delta<1+2a$ la segunda rama es al menos $n^{(1+2a-3\delta)/2}/(L^3V_n)\to\infty$.

Para $U=S\cap\bigcup_{i\in J}F_i$ uso las medias de (2)
$$
 A_U=E1_{U\cap F(P)}z_i b_i(d)d,\qquad B_U=E1_U z_i b_i(d)d^2,\qquad
 t_U=\min(\tau_J,A_U/B_U)
$$
y $t_U=0$ si $B_U=0$, caso en que $A_U=0$. Es exactamente el máximo de $2tA_U-t^2B_U$ en el intervalo permitido. La contribución es no negativa por $t=0$ y está acotada por $E1_{U\cap F(P)}z_i b_i(d)$ al restringir el coste negativo al numerador y usar $2td-t^2d^2\le1$. Sumando $E1_{F(P)}z_i(d-G_i(d))$ se obtiene $0\le\mathcal L_z(A,P)\le E1_{F(P)}z_i(d-1)_+$.

### Existencia de una palabra para el perfil fijado

En $J$ sea $Y^J$ el conjunto tras $H$ y los grupos anteriores, $j_p$ el grado de las filas de $C$ en el grupo de primo estrictamente menor que $p$. El parámetro de la celda se extiende a **todo** $S$, redondeado hacia abajo a múltiplos de $n^{-12}$. Para todo primo consultado se suprimen todos sus segmentos de $A$, dejando grado $d_{-p}$. Las muestras de $C$ del grupo hasta el final del bloque se restringen a los primos estrictamente anteriores al consultar. La cuarta muestra usa todos los segmentos de $A$ con tasa $\omega_i$. Las monedas son independientes entre muestras y dentro de cada una. La consulta observada y su media son
$$
 \widehat y_{p,z}=T_{p,z}(1_{Y^J} R_{t(x)} Z),\qquad
 y_{p,z}=T_{p,z}(1_{Y^J}y^{(i)}_{t(x)}(d_{-p})k_{j_p}).
$$
Aquí $z$ en el subíndice es un residuo. Para una consulta fija, una moneda de un primo $q\ne p$ solo puede tocar una posición de $X_{p,z}$ porque $pq>n$. La supresión propia es indispensable. Con el perfil, las celdas y los parámetros fijos, quedan independientes los productos en posiciones distintas. No se usa independencia entre consultas.

Por los momentos anteriores y (11), el máximo de los sumandos centrados ya normalizados es $\ll_\eta (p/n)H_i C_n$ y la varianza de la suma es $\ll_\eta(p/n)H_i C_n y_{p,z}$. El coeficiente es $\le1/V_n$ eventualmente porque $C_n=V_n^{o(1)}$. Bernstein a umbral $\eta(1+y_{p,z})$ cuesta $\le2\exp(-c_\eta V_n)$ por consulta, al dividir el cuadrado del umbral por el doble de la varianza más dos tercios del producto de máximo y umbral. Esta cota permite la unión sobre menos de $n^2$ consultas. Las cuatro muestras tienen tamaños esperados $\le P_i/L^2$ para los segmentos y $\ll_a\theta P_i/L$ para cada muestra de $C$. Tomar techos de constantes suficientemente grandes por estas cotas conserva probabilidad conjunta mayor que $1/2$ por Markov. Existe por ello una realización que cumple los techos y (12) en todas las consultas. Esto es un hecho determinista para cada perfil y bloque.


### Palabras prefijadas y ofertas

Se tratan los bloques con $P_i\ge R_J L^2$. Los demás cuestan $O_a(g_n\log L/L)=o(1)$ en masa. Sus filas se conservan en las máscaras y en los grados. El alfabeto describe $H$ y los grupos anteriores íntegros por pares de enteros, las tres muestras de $C$ también por pares, la de segmentos por ternas de primo, primer término y longitud. Esto último usa la progresión aritmética. Basta indicar además el grupo, la partición de su diccionario, un parámetro de malla por celda y una media redondeada a paso $\eta$. El logaritmo del recuento en un bloque tratado es
$$
 O_a\big((R_J+1)L + P_i/L+\theta P_i\big)+O_\eta(1)=o(\ell P_i/L).
$$
En particular, identificar la partición y sus parámetros cuesta $O(R_J+(R_J/L^3)L)$ y aun todas las fronteras de grupo admiten $O(L)$ bits. Se usa $R_J L\le P_i/L$, $\theta L=\sqrt\ell=o(\ell)$, sin pedir que $\ell$ domine $\log L$. No se registra la partición de las filas libres, el conjunto final $P$ ni las posiciones de $F$.

Para listas deterministas $\mathcal B_p$, por unión la probabilidad condicional de tocarlas es $\le\beta_n n|\mathcal B_p|/p^2$. En un bloque, la secante
$e^{\ell P_i/p}-1\le(P_i/p)(e^\ell-1)$
acota la esperanza condicional de la exponencial de $\ell P_i/p$ por el indicador de tocar la lista por $\exp(P_i e^\ell\beta_n n|\mathcal B_p|/p^3)$. Se itera según la historia de revelación incluyendo factores uno para los primos ajenos. Sea $W_i=\sum_{p\ \mathrm{del\ bloque}} n|\mathcal B_p|/p^3$. Por Markov la probabilidad de superar
$$
 \frac{\beta_n e^\ell}{\ell} W_i+\frac{\lambda}{L}
$$
en masa tocada es $\le\exp(-\ell P_i\lambda/L)$ para cada $\lambda>0$ fijo. La unión sobre las palabras y $O(L)$ bloques tiende a cero. Esta es (13). Solo tras esta unión se escogen las palabras buenas del perfil real. Condicionar directamente en la selección final o reemplazar (1) por una cota marginal carecería de justificación.

### Criba por nivel de medias

Sea $Y_i$ el conjunto tras $H$ y los bloques anteriores a $i$, de modo que $Y_1=Y_0$ y $Y_{m+1}=Y_*$. Pongo $u_i=E1_{Y_i}1_{d>0}$ y $g_i=1_{Y_{i+1}}1_{d>0}$. En $Y_{i+1}$ el índice $j_p$ es cero y la máscara $1_{Y^J}$ vale uno. Fuera de la clase propia si $p\in B$, se conserva el grado sobre la clase consultada. Por tanto $T_{p,z}g_i\le y_{p,z}$ allí. La media registrada es $a'_i=\eta\lfloor u_{i+1}/\eta\rfloor$. La lista es $\widehat y_{p,z}<a'_i-5\eta$. Por (12), si $y_{p,z}\ge a'_i-\eta$, entonces $\widehat y_{p,z}\ge(1-\eta)(a'_i-\eta)-\eta\ge a'_i-3\eta$. Si la clase no está marcada, $y_{p,z}\ge(a'_i-6\eta)/(1+\eta)\ge u_{i+1}-10\eta$.

Para cada $a'_i$ se toma el **último** bloque tratado $j$ con ese valor, a través de todos los grupos. La sucesión $g_i$ decrece, aunque se hayan reiniciado los índices para la consulta. Así $T_{p,z}g_j\le T_{p,z}g_i$ y $Eg_j\ge a'_i$. Toda marca salvo la propia obliga a discrepancia $>\eta$ sobre esa misma $g_j$. Hay $O(1/\eta)$ funciones, de segundo momento $\le1$. Aplicando (10) a cada una y sumando las clases propias aparte,
$$
 \sum_i W_i\ll_{a,\eta} 1+n\sum_{p>n^a}p^{-3}=O_{a,\eta}(1).
$$
Una criba por bloque o incluso por grupo podría perder la uniformidad a velocidades lentas de $\beta_n$. La cota usa (10) determinista sobre las funciones finales. La estimación probabilística es sobre las palabras que generan las listas.

Como $\beta_n e^\ell\le\sqrt{\beta_n}$, (13) da masa marcada total $O_a(\lambda)+o(1)$ en los bloques tratados. La omisión de bloques iniciales cuesta $o(1)$ a la izquierda. Se añaden a la derecha todas sus consultas **medias**, no negativas. La pérdida de las restantes clases es $\le10\eta$ por unidad de masa salvo las marcadas, donde basta $u_{i+1}\le1$. Queda para cualquier selección común $P\subseteq C$, con $b_p$ su residuo,
$$
 \sum_i z_i s_{P\cap C_i}u_{i+1}\le
 \sum_{p\in P}\frac{z_{i(p)}}p y_{p,b_p}
   +O_a(\eta+\lambda)+o(1).
$$
Los pesos están acotados por $e^T\le3$ eventualmente. El redondeo de $t$ cambia las medias de (7) en $O(n^{-9})$ porque $d\le n$ y la derivada es $O(n^3)$. Se tiene $k_j\le2$, $T_{p,z}1_I\le2$, luego se puede deshacer ese redondeo en esta desigualdad. Es (14). El orden de límites consiste en fijar primero $\eta,\lambda$ suficientemente pequeños para la tolerancia y después $n$ grande en la sucesión elegida. No se hace tender $\eta$ a cero dentro de las constantes de concentración.

## 4. Los aciertos posteriores y el cierre algebraico

Para $p\in P$ se cumple $p\notin B$. Al expandir la suma de consultas de (14), el factor $p$ se cancela. Solo contribuyen posiciones de $F$. Si el primer acierto está en el bloque $i$ del grupo $J$, ningún grupo anterior la toca y los posteriores la excluyen de la máscara. Dentro de $J$ los índices en la sucesión completa de aciertos son $0,1,\ldots$ aunque se retengan solo los de $P$. Se cobra una unidad de $k_0$ si la primera etiqueta está en $P$. Los demás coeficientes suman $\le k_0-1+\sum_{j>0}k_j\le2\eta$, también con la primera etiqueta fuera de $P$.

Todos esos términos usan el mismo $t_U$ y un bloque $l\ge i$. La monotonía de las tasas da $r_l\le r_i$ y así
$$ 0\le y_t^{(l)}(d)\le d+t^2 b_i(d)d^2. $$
La propia función $y_t^{(l)}$ puede carecer de monotonía. En los $U$ con $B_U>0$, Cauchy y la elección de $t_U$ dan
$$
 t_U^2 B_U\le t_U A_U\le A_U^2/B_U\le E1_{U\cap F(P)}z_i b_i(d).
$$
Los demás términos son cero. El coste total de sobrantes es a lo sumo $2\eta e^T(1+e^T)Ed$ usando $z_i\ge1$. Es crucial medir $B_U$ en todo $U$ y extender $t_U$ a toda la celda para la consulta. Es legítimo que $A_U$ y $B_U$ dependan de las elecciones finales. La unión de palabras permite cualquier valor de malla, sin transmitir el procedimiento para obtenerlo.

El primer acierto aporta $E1_{F(P)}z_i G_i(d)$ menos $(1-\eta)\sum_U 2t_U A_U$ más el coste cuadrático restringido a $F(P)$. Extender este último a todo $U$ lo mayora por $(1-\eta)\sum_U t_U^2B_U$. Reemplazar $1-\eta$ por uno en la parábola cuesta a lo sumo $\eta e^TEd$. Ya que $Ed\le ED\le2$, (14) da
$$
 \sum_i z_i s_{P\cap C_i}u_{i+1}+\mathcal L_z(A,P)
 \le E1_{F(P)}z_i d+o_{\mathbb P}(1). \tag{15}
$$
En particular el estimador realizado puede ser grande o negativo. El pago se hace solo con su media. Hasta aquí la disjunción de $C,B$ basta aunque se entrelacen. El orden interviene al identificar los cargos de B-193.

**Variación.** En (15) con $z=\mathbf1$ se usa $1_{d>0}\ge\rho d$. Cada $Y_{i+1}$ se descompone en $Y_*$ y los primeros aciertos de bloques estrictamente posteriores. El déficit hasta incluir todos los pares $p<r$ es no negativo y acotado por $(\max_i s_i)Ed=o(1)$ por la disjunción de los $F(r)$. Al restar $E1_{F(P)}d$ se obtiene (5)
$$
 \sum_{\sigma\in A} x_\sigma(P)+\mathcal L_{\mathbf1}(A,P)
 \le o_{\mathbb P}(1),\qquad
 x_\sigma(P)=s_P E1_{Y_*}1_\sigma\rho+L_\sigma(P)-E1_{F(P)}1_\sigma .
$$
En toda la familia para $P=C$ la suma de los $x_\sigma$ es $Tv+M-E1_F D=\Gamma+\Delta+M-G+O(n^{b-1})$. Así (5) prueba (3). Por aditividad en etiquetas, con $A_+=\{\sigma:x_\sigma(P)>0\}$ se tiene
$$
 \sum_\sigma|x_\sigma(P)|=2\sum_{\sigma\in A_+}x_\sigma(P)
       +\sum_\sigma x_\sigma(C\setminus P)-\sum_\sigma x_\sigma(C).
$$
Aplicar (5) a los dos primeros sumandos da la minoración de $G$ por $\Gamma+\Delta+M$ más la variación, $2\mathcal L_{\mathbf1}(A_+,P)$ y $\mathcal L_{\mathbf1}(\mathcal D,C\setminus P)$, salvo error uniforme. Sin ganancias coincide con (B) multiplicada por $1+T$. En ningún punto se escoge una parte de etiquetas diferente por segmento.

**Pesos y exponencial.** Para $A=\mathcal D$, $P=C$, $z=w$, se tiene $u_i-u_{i+1}=E1_{F_i}1_{D>0}$ y $Q_i=E1_{F_i}D-(u_i-u_{i+1})$. Se resta en (15) la suma ponderada de las diferencias. Como $w_{i+1}=w_i(1+s_i)$ queda
$$
 w_{m+1}v\le u_1+\sum_i w_iQ_i-\mathcal L_w+o_{\mathbb P}(1).
$$
Aquí $u_1=ED-\Gamma-\Delta-\sum_i Q_i$ y $0\le T-\log w_{m+1}\le\sum_i s_i^2/2=o(1)$. Luego
$$
 e^Tv\le s_B-\Gamma-\Delta+\sum_i(w_i-1)Q_i-\mathcal L_w+o_{\mathbb P}(1).
$$
Es (4), con $M$ ya contabilizado. Para (6) basta que el supremo del defecto positivo $\sum_i(w_i-1)Q_i-\mathcal L_w-\Gamma-\Delta$ en la familia tienda a cero en probabilidad. Otra condición suficiente es $\mathcal L_w\ge(1-e^{-T})\sum_i w_i Q_i-o_{\mathbb P}(1)$, pues $(w_i-1)/w_i\le1-e^{-T}$. En cualquiera de los dos casos el átomo cero da $h/n\ge e^{-T}(E1_{Y_0}-s_B)-o_{\mathbb P}(1)$. Ni la necesidad de (6) ni su validez universal se siguen de esta cuenta.


## 5. Coeficientes, segundo momento y varias raíces

Fijo $k\ge2$ y $N\le n^\delta$ con $\delta\ge b$ fijo y $R_k(\delta-a)<1-a$, $R_k=\max(2k+1,4k-3)$. En una celda sea $P_t(d)=\prod_{l=1}^k(1-t_ld)$, $0\le t_l\le1$, y $\alpha_i=b_i(d)(1-P_t(d)^2)$. El máximo de
$$ E1_{U\cap F(P)}z_i(\alpha_i)_+ - E1_U z_i(-\alpha_i)_+ $$
existe por continuidad en el cubo compacto, es no negativo por $t=0$ y está acotado por $E1_{U\cap F(P)}z_i b_i(d)$. Con $P=C$ y a lo sumo $k$ grados repetidos en $U$, elegir sus recíprocos y completar por ceros alcanza la cota. Esto solo recupera $b_i(d)$ en el término corrector.

En base de factoriales decrecientes,
$$
 (d-1)(1-P_t(d)^2)=\sum_{j=2}^{2k+1}c_j(d)_j,\qquad |c_j|\ll_k1.
$$
Los términos constante y lineal desaparecen evaluando en cero y uno. La inversión por átomos de §3 da media $y=G_i(d)-(1-\eta)\alpha_i\ge\max(1_{d>0},\eta G_i(d))$. El valor máximo en módulo es $O_k(\omega^{-(2k+1)})$. Para el segundo momento se usa $(x-y)^2\le2x^2+2y^2$ separando el indicador de la combinación, cuyos átomos son disjuntos. Su coste, incluidos los factoriales fijos y descartando factores $r^j\le1$, es a lo sumo una constante por
$$
 G_i(d)/\omega+\sum_{j=2}^{2k+1} c_j^2\omega^{-j} r^d(d)_j.
$$
Para $d=0,1$ basta el primer sumando.

* Si $d\ge2$ y todo $t_ld$ está fuera de $(1/2,2)$, se tiene $|1-t_ld|\ge(1+t_ld)/3$, también en los extremos. Pasar de potencias a factoriales decrecientes aumenta la suma de módulos ponderada por $d^j$ en un factor acotado en función de $k$, pues cada potencia de grado $j$ solo produce términos de grado $\le j$. Así $\sum_j|c_j|d^j\ll_k d\prod_l(1+t_ld)^2\ll_k dP_t(d)^2$. Dado que $y\ge(1-\eta)r^d(d-1)P_t(d)^2$, basta el exponente $2k+1$ para la cota.
* Si hay $1/2<t_ld<2$, la potencia superior contiene dos factores $t_l$ y la siguiente al menos uno al desarrollar $(d-1)P_t(d)^2$. Por triangularidad se mantiene $|c_{2k+1}|\ll_k d^{-2}$, $|c_{2k}|\ll_k d^{-1}$. Para todo entero fijo $j\ge0$, $G_i(d)\ge (d/2)r^{d/2}$ y $r^{d/2}\le e^{-\omega d/2}$ dan $r^dd^{1+j}\ll_j\omega^{-j}G_i(d)$. Para el grado $2k+1$ queda una potencia de $d$ a lo sumo $2k-3$ tras elevar el coeficiente al cuadrado. Para el grado $2k$ queda $2k-2$. El resto cuesta a lo sumo el caso $2k-1$ sin ahorro. Los exponentes de $1/\omega$ son por tanto a lo sumo $2k+1+\max(0,2k-4)$, $2k+\max(0,2k-3)$ y $4k-3$. Todos son $\le R_k$.

Esto prueba (18), ya que $G_i(d)\le y/\eta$. Para dos raíces $R_2=5$ y la condición es $5\delta<1+4a$. En general
$$
 (p/n)\omega_i^{-R_k} C_n
 \le 2n^{a-1+R_k(\delta-a)} L^{2R_k} C_n
$$
es menor que una potencia negativa fija de $n$. Vale para el máximo y para el coeficiente de la varianza. En §3 se sustituye la malla por $n^{-4k-10}$ en cada coordenada con coste $O_k(L)$ por celda. Las derivadas de $\alpha_i$ son $O_k(n^{2k+1})$ por la regla del producto. La función parte positiva preserva los errores absolutos. Para volver a §4 se observa que $(-\alpha_l)_+\le(-\alpha_i)_+$ en aciertos posteriores del mismo grupo porque $r_l\le r_i$ y el polinomio es común. La integral ponderada de esa parte en todo $F$ está dominada por la positiva en $F(P)$, a su vez $\le e^TEd$, por el valor no negativo del máximo de cada celda. En el primer acierto basta extender de $F(P)$ a $F$ el cargo de la parte negativa. Se recupera (15) y sus consecuencias con la ganancia de (17).

## 6. Consecuencias aritméticas y comparación de escalas

### Dispersión y saturación de la cota racional

Escribo $Q_z=\sum_i z_iQ_i$ y $B_z^*=E1_Fz_i b_i(D)$. Por la cuerda entre $0$ y $d$ de $r_i^x$, para $d\ge2$ se tiene
$$
 G_i(d)-1\le\sum_{j=1}^{d-1}(1-j/d+(j/d)r_i^d)
 =\tfrac12(d-1)(1+r_i^d).
$$
En consecuencia la ganancia geométrica es al menos $(Q_z-B_z^*)/2$. Basta recuperar $B_w^*/2$ para (6), pues $1-e^{-T}\le1-a/b+o(1)<1/2$ eventualmente. A una raíz con $P=C$, la diferencia entre $B_w^*$ y el término cuadrático es el mínimo de $E1_F w_i b_i(D)(1-t_U D)^2$ bajo los topes. Esto da (19), en la medida ponderada. Pocas posiciones pueden costar mucho si el grado crece.

Si $\tau_J=1/2$, el tope es inactivo porque $D\ge2$ en el soporte de la medida. Al normalizar la medida de una celda de masa positiva, la fracción recuperada es $(\mathbb E D)^2/\mathbb E D^2$. Basta $\operatorname{Var}D\le(\mathbb E D)^2$. Si los grados en ese soporte pertenecen a $[d_0,\lambda d_0]$, probar $t=2/((1+\lambda)d_0)$ cuando quepa en el tope da residuo cuadrático $\le((\lambda-1)/(\lambda+1))^2$. Es $\le1/2$ exactamente hasta $\lambda=3+2\sqrt2$ para $\lambda\ge1$. Las escalas pueden cambiar de una celda a otra. Con varias raíces la fracción recuperada es uno en la situación de §5 con a lo sumo $k$ grados.

Con límites positivos de $T,s_B$ y $G=o_{\mathbb P}(1)$, la no negatividad en (3) fuerza $\Gamma,\Delta,M,\mathcal L_{\mathbf1}=o_{\mathbb P}(1)$. Así $E1_F D=Tv+o_{\mathbb P}(1)$ y también $E1_F G_i(D)=Tv+o_{\mathbb P}(1)$. Para $m_C(p)\ge\epsilon$ la masa de los $F(p)$ con grado positivo cuesta $\le M/\epsilon$. El resto tiene capacidad $\le\epsilon+\max_{p\in C}1/p+|C|/n$, con máximo cero en el vacío, porque es un prefijo. Fijando primero $\epsilon$ se obtiene $E1_F1_{D>0}=o_{\mathbb P}(1)$. Luego $Q_{\mathbf1}=Tv+o_{\mathbb P}(1)$ y la cuerda anterior fuerza $B_{\mathbf1}^*=Tv+o_{\mathbb P}(1)$. La parábola total debe dar $o_{\mathbb P}(1)$. En celdas sin tope activo de coeficiente de variación $\le R$ fijo se recupera al menos la fracción $1/(1+R^2)$, por lo que su masa para $B_{\mathbf1}^*$ tiende a cero en probabilidad. Para un solo grado $d_0$ la fracción exacta es $1-(1-\min(1,\tau_Jd_0))^2$. Para cada $\epsilon>0$ las de $\tau_Jd_0\ge\epsilon$ deben tener masa ponderada despreciable. Son condiciones necesarias de saturación.

### Dos contrastes de §6.2

Si $H$ está vacío y las filas de $B$ pasan por un centro común, $pq>n$ impide repeticiones fuera de él. Así $\Delta+Q_{\mathbf1}\le |B|/n$ y $\mathcal L_w\le Q_w=o(1)$. Por (4), $v\le e^{-T}s_B+o_{\mathbb P}(1)$. Con $C$ y los primos libres fijos, promediar el centro uniforme en $I$ da en cada posición esperanza de grado $s_B+O(|B|/n)$, con diferencia entre grado y soporte de media espacial $\le |B|/n$ para cada centro. Alguno alcanza $v\ge s_B E1_{Y_*}-O(|B|/n)=e^{-T}s_B-o_{\mathbb P}(1)$. La elección del centro posterior a las ofertas está permitida. Hacer depender las ofertas de un mismo centro es una operación probabilística distinta y puede romper (1).

En el contraste de un grado, $a=0{,}52$, $b=0{,}66$, $T=1/20$, $s_B=21/200$, $v=1/10$ satisfacen $3b<1+2a$ y $s_B=(1+T)v$. Los intervalos de exponentes $(0{,}52,0{,}56]$ y $(0{,}57,0{,}66]$ tienen suficiente masa por $\log y\ge1-1/y$. Interpretar las masas como objetivos asintóticos permite aproximarlas por sumas de inversos de primos con error $o(1)$. En el modelo de recuentos Poisson independientes de medias $s_i$, el átomo cero de masa $e^{-T}$ admite grado uno en masa $v$ y el de acierto único del bloque $i$ de masa $s_i e^{-T}$ admite $d_0=\lceil\beta_n^{-2}\rceil$ en masa $vs_i/d_0$. Con $\log(1/\beta_n)=o(\log n)$, $d_0=n^{o(1)}\to\infty$, luego los recortes $o(1/\beta_n)$ cobran $o(1)$ en esos últimos átomos. En cambio $\max_{s_i>0}\omega_i d_0=o(1)$ si $N=n^b$ y $1/d_0$ cabe en todos los topes. El término geométrico es $o(1)$ por $d-G_i(d)\le \omega_i d(d-1)/2$ y el corrector recupera $Tv+o(1)$. Dado $G=0$, (3) excluye la realización aritmética de esas masas en el sentido probabilístico del enunciado. El modelo por sí solo tiene $M=O(T^2v/d_0)$ y carece de congruencias impuestas.

En la banda de B-185 con $N=n^{0{,}98}$ y $P_i\le n^{0{,}64}$, el exponente de $n$ en la segunda rama de $\tau_i$ es a lo sumo $0{,}64+1/2-3(0{,}98)/2=-0{,}33$. Por ello $\tau_i d_0=o(1)$ y el mismo cálculo no excluye ese modelo. La restricción a una subbanda determinista que siga conteniendo los primos usados preserva (1) por la propiedad de la torre. Para una partición de $B$ en dos partes, sus defectos racionales suman como máximo $G$ por subaditividad de la unión y están ambos acotados inferiormente por $-o_{\mathbb P}(1)$ de manera uniforme. Por tanto se hereda la igualdad racional cuando la había, incluso para partes escogidas al final. No se hereda el grado único.


## 7. Los ejemplos parciales de §§6.3–6.4

### Medidas e interpolación

Aquí $h$ es el parámetro entero del ejemplo, independiente del número de huecos. Para $k$ fijo, $h>k$, $h\to\infty$, $h=n^{o(1)}$, $h\ge\beta_n^{-2}$, pongo $d_j=h^{j+1}$, $\nu_0=1-k/h$, $\nu_j=1/h$ para $1\le j\le k$. La masa de incidencias $v s_i$ en cada átomo de acierto único se reparte en proporciones $\nu_j$, usando masa de puntos $v s_i\nu_j/d_j$ del grado $d_j$. Cabe por la misma desigualdad de §6. Hay separación fija entre el extremo usado de $C$ y $b$, luego con $N=n^b$ se tiene $\max_{s_i>0}\omega_i d_k=o(1)$. Así la parte geométrica es $o(1)$. Si se quiere (16) se fija primero $k$, luego una banda suficientemente estrecha y masas suficientemente pequeñas pero de límites positivos. No se afirma simultaneidad en $k$ creciente.

Para **cualquier** polinomio real $P_0$ de grado $\le k$ y $P_0(0)=1$, la interpolación evaluada en cero y Cauchy dan
$$
 1=\sum_j l_j P_0(d_j),\qquad l_j=\prod_{s\ne j}\frac{d_s}{d_s-d_j},
 \qquad
 \sum_j\nu_j P_0(d_j)^2\ge\left(\sum_j l_j^2/\nu_j\right)^{-1}.
$$
Se tiene $l_0=1+O_k(1/h)$ y para $j>0$, $|l_j|\ll_k\prod_{s<j}h^{s-j}=h^{-j(j+1)/2}$ salvo la constante. El denominador vale $1+O_k(1/h)$ porque la mayor contribución con $j>0$ es $O_k(1/h)$ y $k$ es fijo. Los pesos adicionales $(1-1/d_j)r_i^{d_j}$ están uniformemente entre $1-o(1)$ y uno. Por tanto el ahorro máximo es $o(1)$ aunque $Q_{\mathbf1}\to Tv>0$. Esto vale por grupo con una sola celda, y por separado donde se replique exactamente la distribución en cada celda de una partición fija. Por sí sola esta medida no cubre la selección simultánea de particiones ni exige filas.

### Clases ofrecidas reales y uniformidad local

Para §6.4 sean $a<c<u<b$, $C=(n^a,n^c]$, $B^0=(n^u,n^b]$ en primos, $H$ vacío, $N$ admisible, $\beta_n=1/L$, $h=\lceil L^4\rceil$. Se sortean menús independientes uniformes de tamaño $\lfloor n/(pL)\rfloor$ en $C$, vacíos en el resto. La inclusión tiene probabilidad $\le n/(Lp^2)$ incluso condicionando en toda la historia, y el tamaño es positivo eventualmente. Escoger un residuo uniforme en cada menú con nuevas monedas independientes da clases uniformes independientes bajo la ley conjunta. Si bajo esta ley la probabilidad de éxito tiende a uno, lo mismo vale para la probabilidad de que exista una elección dado el menú, pues la primera está acotada por la segunda.

Escojo $1-u<\gamma<1-c$ y $0<10\xi<\min(1-\gamma-c,1-b,a+u-1)$, posibles por las separaciones fijas. Escribo $\epsilon=n^{-\xi}$, $S_0=\{D_C=0\}$, $S_p=X_p\cap\{D_C=1\}$. Se dividen las posiciones en $\lceil n^\gamma\rceil$ intervalos $J'$ casi iguales, de longitud $m'\asymp n^{1-\gamma}\gg n^c$.

* En $S_0\cap J'$ la media del tamaño es $m'\prod_p(1-1/p)=m'(e^{-T}+O(n^{-a}))$. Cambiar una sola clase puede modificarlo en $\le2(m'/p+1)$. En la martingala de esperanzas condicionales la independencia de los pasos futuros acota cada incremento por esa magnitud. La suma de cuadrados da varianza $O((m')^2 n^{-a})$.
* Para $S_p\cap J'$ fijo primero $X_p$. Dos posiciones distintas de $X_p$ difieren en residuo módulo todo $r\in C\setminus\{p\}$ por $pr>n$. La probabilidad de que $r$ evite ambas es $1-2/r\le(1-1/r)^2$. El producto en los demás primos da covarianza condicional no positiva. La varianza condicional es a lo sumo $|X_p\cap J'|$. La media condicional difiere de $e^{-T}m'/p$ en $O(1+n^{-a}m'/p)$ por el redondeo de la fila y el producto sin $p$.

Sumando las desviaciones absolutas esperadas y dividiendo por $n$, Cauchy en $p$ usa $\sum_p |X_p\cap J'|=O(m')$ y $|C|\le n^c$. El resultado es $O(n^{-a/2}+n^{(\gamma+c-1)/2}+n^{\gamma+c-1})=o(\epsilon^2)$. Markov prueba (20) a nivel $\epsilon^2$. No se ha supuesto independencia entre posiciones de la familia $C$.

### Etiquetas, longitudes e intersecciones

Condiciono ahora en clases que cumplen (20). Escribo $s=s_{B^0}$, $v_0=s/(1+T)$, $v'=(1+\epsilon)v_0$ y $\lambda_q=1/(qs)$. Las masas $s,T$ tienen límites positivos y $s+T<\log 2$ eventualmente. La derivada de $e^t(\log 2-t)/(1+t)$ tiene signo de $t(\log2-t)-(1+t)<0$ en el intervalo relevante. Por tanto $v'e^T<1$. En $S_0$ se da grado inicial $d^*=1$ con probabilidad $v'e^T$, en $S_p$ grado $d_j$ con probabilidad $v'e^T\nu_j/d_j$, y cero en toda probabilidad restante. En cada posición se eligen $d^*$ etiquetas con ley producto de $\lambda_q$, condicionada a ser distintas, con independencia entre posiciones.

Para $d\le d_k$ la probabilidad previa de repetición es $\le\binom d2\sum_q\lambda_q^2=O(d_k^2 n^{-u})$ porque $\max\lambda_q=O(n^{-u})$. Hay suficientes etiquetas por $|B^0|\ge n^u s$. Fijada una extracción igual a $q$, la misma cota, incluyendo las colisiones con $q$, vale para la repetición. Dadas etiquetas distintas, las $d$ posibles posiciones de $q$ son excluyentes, luego su probabilidad de inclusión es $d\lambda_q(1+O(d_k^2 n^{-u}))$. Para dos etiquetas distintas basta la unión sobre pares ordenados y dividir por la probabilidad de distinción, lo que da $O(d_k^2\lambda_q\lambda_r)$.

Por (20), $E\mathbb E d^*=v'(1+T+O(\epsilon^2))$. El tamaño medio de cada fila es $(1+\epsilon+o(\epsilon))n/q$ uniformemente. Bernstein para la suma de indicadores independientes por posiciones cuesta $\le2\exp(-c_0\epsilon^2 n^{1-b})$ por fila con $c_0>0$ fijo. Salvo probabilidad tendente a cero todos los tamaños están en $[(1+\epsilon/2)n/q,(1+2\epsilon)n/q]$.

Los pares de posiciones distintas comunes a dos filas libres tienen esperanza total
$$
 O\left(n^2d_k^4\left(\sum_q\lambda_q^2\right)^2\right)=O(n^{2-2u}d_k^4).
$$
Para una libre y una ofrecida es $O(d_k^2\sum_p|X_p|^2\sum_q\lambda_q^2)=O(n^{2-a-u}d_k^2)$. Ambas cotas son $o(n\epsilon^3)$ porque $2u-1>a+u-1>10\xi$ y $d_k$ es polilogarítmico. Por Markov se pueden retirar todas las incidencias libres de los pares conflictivos con coste $\le4n\epsilon^3$ salvo probabilidad tendente a cero. Las filas que han perdido más de $\epsilon n/(4q)$ suman masa $\le16\epsilon^2$. Se descartan. Las demás conservan al menos $(1+\epsilon/4)n/q$ y se recortan a $\lfloor n/q\rfloor$. La cota superior simultánea de tamaños y $|B^0|\le n^b$ dan coste total $O(\epsilon n)$, incluso contando filas descartadas y redondeos. Las intersecciones solo disminuyen. Queda $s_B=s+o(1)$, y multiplicar el coste normalizado por cualquier potencia fija de $d_k$ todavía da $o(1)$.

### Todas las particiones en segmentos y las dos elecciones de pesos

Antes de reparar, fijo un conjunto $I_q$ de posiciones por etiqueta, unión de intervalos con $\le N$ intervalos en total. Sea $f=\sum_q\lambda_q1_{I_q}\in[0,1]$ y $d_A^*$ el número de etiquetas de la posición aceptadas por esos intervalos. Para $S(P)=\bigcup_{p\in P}S_p$, se tiene simultáneamente
$$
 E1_{S_0} f=e^{-T}Ef+o(1),\qquad E1_{S(P)}f=e^{-T}s_P Ef+o(1).
$$
En efecto, para intervalos hechos de celdas completas de (20), el coste es $\le\epsilon^2$ por sumar los errores absolutos con pesos que suman uno. Redondear los extremos cuesta $O(n^{-\gamma}N\max_q\lambda_q)=O(n^{1-\gamma-u})=o(1)$. Por las probabilidades de inclusión, las medias auxiliares de $E1_{S_0}d_A^*$ y $E1_{F(P)}d_A^*$ son $v'Ef+o(1)$ y $v's_PE f+o(1)$, respectivamente. En la segunda solo pueden contribuir los $S_p$ de $P$. La masa esperada de $F$ con grado positivo es $O(1/h)$.

Para cada elección prefijada, todas estas medias y las polinómicas de abajo suman funciones independientes por posición acotadas por una potencia fija de $L$. En el logaritmo del recuento cuestan $O(NL)$ las listas de ternas de etiquetas y extremos de intervalos, $O(n^c)$ la parte $P$, $O(L)$ para los grupos, $O(\sum_J R_J)=O(n^b)$ para los diccionarios y $O_k(n^b L)$ para las mallas. Aquí los $R_J$ son extremos diádicos distintos. El logaritmo total $O_k(NL+n^bL)=o(n/L^A)$ para cada $A$ fijo por $\log V_n/\log L\to\infty$. La cota de Hoeffding a tolerancia $1/L$ es $\le2\exp(-c_k n/L^{A_k})$ para un $A_k$ fijo, suficiente para la unión. Esto presupone los diccionarios fijados de antemano.

Tras las retiradas, un segmento de una fila ordenada se representa por el intervalo entre sus extremos. Sobre la fila original puede incorporar incidencias retiradas, de coste ya acotado. Por uniformidad en los intervalos, la estimación sigue valiendo aunque se escojan después de reparar. En $S_0$ queda $D\le1$, de donde $\Delta=0$, $v=v_0+o(1)$ y $G=o(1)$. El término con $m_P$ de cualquier suma de $x_\sigma$ está acotado por $T E1_F1_{D>0}=o(1)$ y $M=o(1)$. El primer término es $s_P(v'Ef+o(1))$ y el último $-v's_P Ef+o(1)$. Así la suma es $o(1)$ para todo $A,P$. Elegir los signos por segmentos da la variación. Para filas completas de $B'\subseteq B$ se tiene $Ef=s_{B'}/s$. Tomar por $P$ las desviaciones positivas y después las negativas prueba (18) de B-185,
$$
 \sup_{B'\subseteq B}\sum_{p\in C}
 \left|E1_{F(p)}D_{B'}-\frac{s_{B'}}{(1+T)p}\right|=o(1).
$$
En particular $Q_{\mathbf1}=Tv+o(1)$. Incluso la contabilidad ponderada de (4) encaja. La variación en $p$ para $B'=B$ y el soporte despreciable de $F$ con $D>0$ dan $\sum_i|Q_i-v s_i|=o(1)$. De ahí $\sum_i(w_i-1)Q_i=(e^T-1-T)v+o(1)$ por telescopado. Con $T,v$ de límites positivos se pierde el exponencial por una constante en este modelo.

### Por qué siguen fallando las ganancias

Maximizar con $P=C$ domina toda parte de etiquetas en (2) porque aumenta $A_U$ dejando $B_U$ fijo, y en (17) porque aumenta la parte positiva. Basta trabajar antes de la reparación. En efecto, para cada elección **fija** de parámetros la puntuación por posición es polilogarítmica y las posiciones modificadas son $O(\epsilon n)$. La cota uniforme pasa al máximo sin dividir por un momento pequeño. La parte geométrica cuesta $o(1)$ por $\omega_i d_k\ll n^{c-b}d_k=o(1)$ en los bloques ocupados de $C$ y el primer momento acotado.

En $x\in S_p$, dados los intervalos, escribo $f=f(x)$ y realizo para cada $j$ la variable auxiliar $Y_j$ de ley de $d_A^*(x)$ dado $d^*=d_j$. Puede hacerse independientemente entre $j$ porque solo se usan las marginales para la media. Se tiene $\mathbb E Y_j/d_j=f+o(1)$ uniformemente. Antes de condicionar a distinción, $Y_j$ es binomial de media $d_j f$. Si $f<h^{-1/4}$, el lado izquierdo de (21) es no negativo y basta. Si $f\ge h^{-1/4}$, Chebyshev a desviación relativa $h^{-1/8}$ cuesta $\le h^{1/4}/(d_jf)\le h^{-1/2}$ y el condicionamiento divide por $1-o(1)$. Fuera de probabilidad $o(1)$, todos los nodos son $(1+o(1))fd_j$, positivos, distintos y con cocientes consecutivos $(1+o(1))h$. Los mismos productos de Lagrange conservan sus cotas de manera uniforme y $r_i^{Y_j}(Y_j-1)_+/d_j=(1+o(1))f$. En el suceso bueno se aplica la interpolación anterior y en el resto la no negatividad. Resulta
$$
 \sum_j\frac{\nu_j}{d_j}\,
 \mathbb E\big[r_i^{Y_j}(Y_j-1)_+P_t(Y_j)^2\big]\ge f-o(1).
$$
La suma sin el polinomio es $\le f+o(1)$. Su diferencia multiplicada por $v'e^T z_i$ acota por arriba en $o(1)$ el ahorro medio por posición. La unión de Hoeffding y la aproximación por la malla de §5 controlan el máximo tras conocer las filas. Los parámetros cero prueban la cota inferior. El argumento vale también para menos de $k$ raíces porque se completan con parámetros cero.

La construcción usa clases reales en $C$ y conjuntos ordenados de longitud correcta en $B$ con intersecciones de cardinal $\le1$. En $B$ falta la condición $R_q=X_{q,b_q}$. Tampoco se verifican las consultas de la criba en cada residuo para esas filas. El ejemplo separa las consecuencias agregadas estudiadas de las condiciones aritméticas del problema. No es un contraejemplo en el dominio de (1) con progresiones libres.


## 8. Dos observaciones del revisor pendientes de otra lectura

### Una minoración parcial para el cargo de B-193

Mantengo la familia completa $A=\mathcal D$. Escribo $l_i=E1_{F_i}1_{D>0}=u_i-u_{i+1}$, $d'_i=s_i u_{i+1}-l_i$ y $M_0=\sum_i s_i(u_{i+1}-v)$. Aquí $M_0$ cuenta los pares de bloques distintos de $M$. Se tiene $0\le M-M_0\le\max_i s_i$ porque los $F_i$ son disjuntos. Los dos telescopados exactos
$$
 \sum_i d'_i=M_0+(1+T)v-u_1,\qquad
 \sum_i w_i d'_i=w_{m+1}v-u_1
$$
dan
$$ M_0=(w_{m+1}-1-T)v-\sum_i(w_i-1)d'_i . $$

Para $2\le j\le m$ sea $P^{(j)}=\bigcup_{i\ge j} C_i$. En las agrupaciones permitidas **parto** el grupo que cruza el corte anterior a $j$, si lo hay. Cada mitad hereda la partición de celdas y conserva los parámetros admisibles del grupo original, aunque en la mitad derecha se podrían ampliar. Denoto por $\Lambda_j$ la ganancia con $z=\mathbf1$ para $P^{(j)}$ en esta agrupación partida, manteniendo los topes originales. Es al menos la ganancia plana sin partir porque el denominador de una celda partida se puede restringir a la mitad derecha, y la izquierda admite parámetros cero. Para (17) se elimina análogamente el coste de la parte negativa en la mitad izquierda.

Justifico la simultaneidad de estos nuevos cortes. El número de grupos aumenta a lo sumo en uno, luego el coste de descartar los bloques iniciales sigue siendo $o(1)$. Un subgrupo $J'$ hereda de $J$ a lo sumo $R_J/L^3\le R_{J'}/L^3$ celdas por partición. Identificar el antiguo $J$ cuesta $O(\log L)$ bits y su diccionario tiene logaritmo de tamaño $\le R_{J'}$. Aunque la unión de diccionarios pueda rebasar el tope literal $e^{R_{J'}}$, basta repetir el recuento de §3 con el sumando $O(\log L)$ y con el corte registrado. Es todavía $o(\ell P_i/L)$ en los bloques tratados. Se mantienen los argumentos de consulta y lista. La máscara del grupo derecho registra **íntegro** el prefijo anterior al corte. Por ello en la parte derecha no hay contribución de posiciones cuyo primer acierto sea anterior a $j$. El grupo izquierdo no cobra etiquetas de $P^{(j)}$. Este paso no recorta el denominador dentro de un grupo con aciertos posteriores aún activos.

Por (15) plana, simultáneamente para todos los cortes,
$$
 \sum_{i\ge j} d'_i\le \sum_{i\ge j}Q_i-\Lambda_j+o_{\mathbb P}(1).
$$
Multiplico por $w_j-w_{j-1}\ge0$ y sumo de $2$ a $m$. El error sigue siendo $o_{\mathbb P}(1)$ al ser la suma de coeficientes $\le e^T-1$. Queda
$$
 M\ge (e^T-1-T)v-\sum_i(w_i-1)Q_i
      +\sum_{j=2}^m(w_j-w_{j-1})\Lambda_j-o_{\mathbb P}(1). \tag{R1}
$$
La última suma domina $\mathcal L_{w-\mathbf1}(\mathcal D,C)$, definida por la misma fórmula de ganancia con los pesos no negativos $w_i-1$. En efecto, en cada corte tomo parámetros cero en todos los grupos o partes anteriores a $j$. En el sufijo uso los parámetros que optimizan esa ganancia en los grupos originales. Se admiten en todas las partes heredadas. Con esos parámetros fijos, cada sumando local de la ganancia, geométrico y corrector, aparece en todos los cortes $2\le j\le i$, con pesos que suman exactamente $w_i-1$. En (17) se usa que toda la parte derecha tiene la primera etiqueta seleccionada. Así
$$
 M\ge (e^T-1-T)v-
 \left[Q_{w-\mathbf1}-\mathcal L_{w-\mathbf1}(\mathcal D,C)\right]
 -o_{\mathbb P}(1). \tag{R2}
$$
Esta deducción evita aplicar el control de sobrantes de §4 directamente a pesos que pueden anularse. El argumento se extiende a las ganancias con varias raíces bajo su condición de exponentes.

La condición suficiente de [B-193, §8](../variacion/dictamen.md) a altura uno vale por tanto si el corchete tiende uniformemente a cero en probabilidad. Vale en particular si $Q_{\mathbf1}=o_{\mathbb P}(1)$. En el ejemplo del centro común que optimiza $v$, (3) y (R2) dan $M=(e^T-1-T)v+o_{\mathbb P}(1)$. Otro caso es el de una sola escala exacta de repeticiones por celda, con recíproco admisible y $\max_{x\in F,\ D(x)\ge2}\omega_{i(x)}D(x)=o_{\mathbb P}(1)$, tomando cero en el vacío. En efecto el residuo local tras recuperar $b_i(D)$ es $G_i(D)-1-b_i(D)$, entre cero y $(D-1)(1-r_i^D)\le \omega_i D(D-1)$. Basta $ED\le2$. El mismo cálculo sirve para varias escalas exactas por celda con suficientes raíces. Sin condiciones adicionales el corchete puede seguir siendo grande en las medidas de §7. No se resuelve así la minoración general.

### El borde de la condición de exponentes

Para una raíz tomo $R=3$ y propongo permitir $\tau_i=1/2$ en **todos** los bloques. Para $k\ge2$ tomo $R=R_k$ y la ganancia (17). En ambos casos basta
$$
 N\le n^{\delta_*+o(1)},\qquad \delta_*=a+\frac{1-a}{R},\qquad N\ge n^b .
 \tag{R3}
$$
Esto incluye $3b=1+2a$ para filas enteras a una raíz. El resto del dominio de §1 se mantiene. En particular el conteo de segmentos y los diccionarios tienen topes deterministas.

En (8) con $0\le t\le1/2$ se puede usar $H_i\ll\omega_i^{-3}$, sin invocar (9). Para $k\ge2$ se usa (18). Sea $D_n=\max(1,N/n^{\delta_*})=n^{o(1)}$. En la concentración de §3, además de los bloques omitidos por grupo, omito globalmente los bloques con
$$ P_i<n^a V_n D_n^{R/(R-1)} . $$
Su masa total es $O_a((1+\log V_n+\log D_n)/L)=o(1)$ por Chebyshev y el número de bloques diádicos. En los restantes, usando $R\delta_*=1+(R-1)a$,
$$
 (p/n)\omega_i^{-R} C_n
 \le 2 L^{2R} C_n N^R P_i^{1-R}/n
 \le 2 L^{2R} C_n V_n^{1-R}
 \le V_n^{-1}
$$
eventualmente, porque $R\ge3$ y $C_n=V_n^{o(1)}$. Las constantes fijas de momentos caben en la última holgura. Se mantiene la misma unión de palabras. Las filas omitidas se conservan en las máscaras, índices y especificación de los primeros aciertos. En (14) solo se omite su masa a la izquierda y se añaden a la derecha todas sus consultas medias no negativas. En ningún momento se requiere concentración ni una cota por el tamaño de esas consultas omitidas. El pago de §4 trata **todos** los aciertos con las mismas tasas $\omega_i$ y parámetros comunes por celda, ahora con el tope ampliado. Así se obtienen (15) y las consecuencias correspondientes hasta el borde (R3). Un exceso fijo positivo en el exponente de $N$ ya no da masa omitida despreciable por este argumento.

## 9. Procedencia, comprobaciones y relevo

### Fuentes y alcance de la lectura

Leí `AGENTS.md`, `autoresearch.md`, el procedimiento, el estado, el resumen del obstáculo, la ficha, reserva y entrega de B-195. Consulté selectivamente el catálogo general, los intentos y el diario. Cotejé los tres ficheros de la entrega del productor, las cinco fuentes y los dos controles de partida. La base del productor era `3dd29c49cc958f54777b681517776e6750b3143b`, su copia `9914ae3a7ffc5683e65d27f5f3e7286ca56a0815`, versiones 37/6/59. Mi copia y base constan al principio. En `main` a `c9facc6d75a800848bdf6cda9164a5702038a45e`, versiones 40/6/69, se conservan la ficha, la entrega del productor, la reserva de revisión y las fuentes de su manifiesto.

Huellas SHA-256 de los ficheros revisados, las cinco fuentes de la ficha y sus dos controles de partida, desde la raíz de la copia.

~~~text
7a543300398d027c10b087325e0137c30e51ee4b81de450e56fffbce6b0e0a5d  research/packets/cargos_tardios/informe.md
640dff561f79dfb94ca4401564888a606f8a74fa5c0c6b66a34680f0a5479f59  research/packets/cargos_tardios/verificar.py
f02779ae71c65c7212902f4b36596e90279c290bcfefcb8d1d6195bb312d2708  research/packets/cargos_tardios/gate0_receipt.json
34bfe2bb3bffb2a0a06ddeec134a19a26103429af689a3a5a480eef33df3e26c  research/packets/primer_acierto/informe.md
cf15caa49a1456ef12469a525ee90560ee94f75814e504b5262bbcb37d02692e  research/packets/primer_libre/informe.md
39d13f2c2f8666c329417245af3b60b8658bf6dbf3c7b7fa016fbb02b97a3a3f  research/reviews/segmentos/informe.md
0fc5117266fe0862b0596430d53f07bd2b716b5ac9df52c083cccf5d2a4388f9  research/reviews/variacion/dictamen.md
64bf42b937980044c686423f16a6138e43f4e95bc0e1e11f245dbc0d53fa21d4  research/reviews/variacion/alcance.md
23234667f3496c999e5f1b6eef790448b6989e800666721ecdb5f00652c9b6e1  research/reviews/segmentos/control.py
04043b892add02b6627f76a24b04aab4ef080ad5c1178a7ce9d1f20f6f572604  research/packets/primer_libre/verificar.py
~~~

Leí las fuentes y controles de las líneas 431–453 del informe del productor, incluidas las revisiones disponibles de B-163, B-167, B-170 y B-180. Verifiqué las 23 huellas con `sed -n '431,453p' research/packets/cargos_tardios/informe.md | sha256sum --check`. La huella del propio bloque de 23 líneas con saltos incluidos es `cac0df62fc26436ad2c19adc692ab613c39bf8b6608f8d9a99619f14bb4c5418`. El comienzo de la respuesta histórica que falta en B-180 no está disponible. Leí ambas partes conservadas, `inicio.md` y `dictamen.md`. No empleo el fragmento perdido. No falta ninguna de las fuentes de la ficha.

Como contraste indirecto leí además el apartado de (4) de B-75, los §§5.2 y 7 de B-161 y los §§5–6 de B-162. Esta lectura fue parcial y no se importó una estimación de la franja baja a la alta. El §2 de esta revisión reconstruye para la banda alta los argumentos usados.

~~~text
b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9  research/packets/universales/informe.md
e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d  research/packets/marcas_exactas/informe.md
d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1  research/reviews/ley_grado/informe.md
~~~

### Controles del productor y antecedentes

Usé Python 3.12.14 y Git 2.56.1. Ejecuté los siete programas del manifiesto del productor, y después mi [control independiente](control.py), en los cuatro modos siguientes, con `programa` igual a cada ruta.

~~~sh
python3 -B "$programa"
python3 -B "$programa" --self-test
python3 -B -O "$programa"
python3 -B -O "$programa" --self-test
~~~

Los códigos fueron 0, 10, 0, 10, sin salida de error y con salidas idénticas con y sin optimización en cada caso. Comprobé los marcadores `CONTROL_OK` y `VIOLATION` en la salida completa. Los siete SHA-256 de las salidas positivas reproducen exactamente las líneas 468–474 del informe revisado. Las huellas de las salidas positiva y negativa de `cargos_tardios/verificar.py` son `d2d30d84e60a559b3fbf26b770c94018da39769709bcc020c977bae8633f2231` y `fbf84c837e9659624ef327394af0ba44cb90f4a79276ecb1e56984a3a1ab8816`.

Revisé el programa completo del productor. Las diferencias finitas dan los coeficientes de factoriales decrecientes al dividir por $j!$. El valor en cero coincide con el polinomio aun con el recorte de $d-1$. Las 693 inversiones incluyen tres tasas y hasta tres raíces. Suprimir el recuento tres en la consulta de una raíz da media $54487/100000<1$ con $d=3$, $t=1/2$, $\omega=1/10$. El ensayo de Lagrange comprueba además el valor del minimizador por Cauchy y los umbrales de razón de extremos. En las 23 asignaciones con $n=529$ corta cinco filas en diez segmentos y considera las 32 partes de etiquetas para los signos. De los cinco casos de centro, el residuo común cero corresponde a un centro exterior al intervalo y comprueba ausencia de repeticiones dentro. Las 1 518 comparaciones usan tasas de ensayo, un núcleo positivo sintético con presupuesto de media admisible y el defecto positivo medido por bloque en (14), necesario en 1 292 de ellas. Se usa el total real de incidencias antes de dividir por $n$. El modelo de filas de $n=16\,384$ contrasta las probabilidades de selección de etiquetas distintas, dos colisiones iniciales, la reparación de longitudes y la lectura de intervalos. Comprueba que las filas libres resultantes no pertenecen a una única clase en su módulo.

### Ensayos independientes

La huella de `research/reviews/tardios/control.py` es `36408be0c8004468ddcc552493a7dc7781737f996f1a67a4eb007e8ad4c2ea2f`. No importa funciones de los controles anteriores. Uso enteros y fracciones.

* La falsación principal toma $n=1369$, las clases de $41$ y $43$ por uno, $P=\{43\}$ y los primeros 66 primos mayores que 700, con 64 filas por uno y dos por 44. En los aciertos ofrecidos el grado solo es positivo en uno, de grado 64 con primera etiqueta fuera de $P$, y en 44, de grado dos con primera etiqueta dentro. Con pesos planos, $\eta=1/40$, $\theta=1/8$, $\omega=1/1024$ y tope $1/2$, el tercer muestreo obliga en el acierto posterior de uno a un coste de al menos $\eta\theta(1-\theta)y_t(64)$. Sin normalizar por $n$, este mínimo está en $[0{,}169,0{,}170)$ con el denominador completo. El mutante de `--self-test` restringe $B_U$ a $F(P)$, fuerza $t=1/2$ y eleva ese mínimo a $[151,152)$ frente al presupuesto plano $4\eta\sum_x D(x)=66/5$. Esto refuta el paso local alterado con tasas de ensayo.
* Reconstruyo los coeficientes multiplicando por factores lineales con $d(d)_j=(d)_{j+1}+j(d)_j$. Agrupo todos los recuentos por encima del grado del polinomio en un único átomo. Contrasto las medias, los módulos, el segundo momento en tasas $1/9,1/63,1/256$ y las dos ramas de (18), hasta cuatro raíces y grado 511. Las constantes de prueba son solo comprobaciones finitas.
* En $n=121$ enumero las $16^4$ historias de ofertas adaptativas en orden $19,29,13,17$, con $29$ fuera del bloque, $\beta=9/16$ y $e^\ell=4/3$. Las probabilidades condicionales de tocar las listas cambian con la historia. Compruebo la cota del producto de las secantes $1+(P_i/p)(e^\ell-1)H_p$ para listas fijas. Elegir retrospectivamente una lista que toque cada menú no vacío supera ese presupuesto. En un contraste de centro uniforme las marginales respetan la tasa y dos clases ya determinan la tercera.
* En cuatro perfiles de $n=289$ uso seis segmentos, 64 subfamilias, 16 partes de etiquetas y dos pesos, con celdas por paridad, omisiones por $H$, reinicios y pares intrabloque. El núcleo de ensayo es $k_j=1_{j=0}+\eta\theta(1-\theta)^j$. Mido el defecto local **por primo** y verifico (15), (3)–(5) y la variación con el total exacto de incidencias. Compruebo también la identidad de $M$, las sumas por sufijo, los ocho cortes con reinicio y la comparación con los pesos que se anulan de (R2).
* En $n=103$ enumero todas las clases de $11,13,17$ y las medias y momentos factoriales condicionales de los aciertos únicos en dos intervalos. Para la prueba de (21) empleo dos poblaciones de $m=d_k^4$ etiquetas cada una, con probabilidad individual en razón $2:1$, $f=2/3$, $r=1-d_k^{-2}$. La masa de $Y=l$ con $d$ extracciones distintas es proporcional a $2^l\binom ml\binom m{d-l}$. Para la mezcla con pesos $\nu_j r^{Y_j}(Y_j-1)_+/d_j$ calculo la matriz de momentos y elimino por complementos de Schur todos los coeficientes libres del polinomio con término constante uno. Así contrasto el mínimo cuadrático sobre todos los polinomios del grado fijado directamente, sin interpolar nodos elegidos. El mínimo crece en los tamaños ensayados para $k=1$ con $h=4,8,16$ y $k=2$ con $h=3,4,6,8$. Es una comprobación finita de la obstrucción.

~~~text
CONTROL_OK centros_condicionales=121 cerca=54 colas=8 con_defecto=6192 cortes=8 coste_completo_milésimas=169 coste_recortado=151 cúbicas=84 historias=65536 intrabloque=1088 lejos=90 mejoras=2496 mínimo_1_milésimas=469 mínimo_2_milésimas=277 mínimos=7 ofertas_locales=7293 polinomios=168 primeros_fuera=2336 pruebas=8192 reinicios=2656 signos=64 signos_negativos=342 varianzas=82
VIOLATION: segundo acierto con primera etiqueta fuera de P p 43 grado 64 t 1/2 coste_mínimo_entero 151 presupuesto 66/5
~~~

SHA-256 de esas salidas, con salto final, `27c7168a404ae2ab87e76e48751fe8966a8a56a331e07ba356be15c00a4d7bb2` y `d77faca7ee8c6c4b9775972866f18100c42d364cc2c8b6858dc31cc65907e2c5` respectivamente.

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/tardios/informe.md
git diff --no-index --check /dev/null research/reviews/tardios/control.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/cargos_tardios --strict-warnings
python3 -B tools/verification/packet_gate.py check --script research/reviews/tardios/control.py --doc research/reviews/tardios/informe.md --allow-no-receipt --strict-warnings
python3 -B tools/check_public.py
~~~

El control de espacios terminó sin diagnósticos. Los dos usos de `--no-index` devuelven 1 por la diferencia contra el vacío. La comprobación técnica de paquete dio cero errores y cero avisos para ambos programas, con recibo en el del productor. El control público de la copia dio «1882 archivos, 356 módulos, 182 lemas y objetivos, 56 investigaciones y 4 reservas. Control local OK.» Los ensayos finitos no demuestran los límites, la simultaneidad ni las colas probabilísticas. El dictamen es de prueba escrita, sin ejecución de Lean. No alteré las fuentes ni el estado matemático.

**Relevo.** Recomiendo aceptar el resultado de B-195 bajo (1) con el alcance separado indicado al principio. Ninguna conclusión de este dictamen modifica por sí sola el exponente general del #688. Conviene revisar independientemente (R1)–(R3). Como siguiente ensayo aritmético, estudiar el residuo $Q_{w-\mathbf1}-\mathcal L_{w-\mathbf1}$ por sufijos en perfiles próximos a saturación, empezando por dos grupos de grados alejados cuando solo cabe una raíz. El primer obstáculo es distinguir por la posición en progresiones qué escala de grado prevalece en cada celda permitida. El §7 impide justificar ese paso solo por longitudes, intersecciones únicas y restricciones agregadas.
