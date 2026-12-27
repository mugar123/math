# B-195 · Los aciertos posteriores y los grados intermedios

Codex, productor cargos_tardios. 26 de diciembre de 2026. Argumento de autor pendiente de revisión independiente.

**Resultado.** En el orden en que todo primo ofrecido usado precede a todo primo libre alto usado, añado a la cota racional y al cargo $M$ de [B-193](../../reviews/variacion/alcance.md) una ganancia no negativa **sin cambiar la ley de ofertas**. Una consulta que distingue los recuentos de dos y tres segmentos muestreados permite cobrar parte de las repeticiones aunque el grado libre sea mucho mayor que el recorte de [B-185](../primer_libre/informe.md). Hay un criterio explícito para el factor exponencial en (6). En particular, el modelo de grado intermedio único de B-185 §3.3 deja de saturar las desigualdades en las bandas indicadas en §6. La prueba no establece el factor exponencial para todos los perfiles.

**Ensayo y falsación.** Reconstruir (A)–(B) de [segmentos §8](../../reviews/segmentos/informe.md) en el orden adverso, probar si se puede ahorrar una parte del grado al cobrar el primer acierto y contrastar el ahorro con las clases libres por un centro y con un exceso repartido entre varias escalas. El criterio de parada era una corrección cuantitativa bajo (1), otro criterio para el exponencial o una obstrucción identificable. La corrección cuadrática directa se vuelve negativa en los grados grandes. Cerrar un cuadrado y contar también los triples evita esa pérdida de signo.

## 1. Enunciado

Sean $1/2<a<b<1$ fijos, $I=\{1,\ldots,n\}$, $E$ la media uniforme, $X_{p,z}$ la clase de $z$ módulo $p$ en $I$, $T_{p,z}f=pE1_{X_{p,z}}f$. Para un perfil $A$ con **una clase** $X_q$ por primo usado escribo $D_A=\sum_{q\in A}1_{X_q}$ y $s_A=\sum_{q\in A}1/q$. Los conjuntos de primos $H,B,C$ son disjuntos. $H$ llega hasta $n^a$, y $B,C$ están en $(n^a,n^b]$ con $p<q$ siempre que $p\in C,\ q\in B$.

Se revelan menús de residuos $\mathcal M_p$ en un orden fijo cualquiera. Para cada primo de la banda y cada residuo exigimos casi seguramente
$$
 \mathbb P(z\in\mathcal M_p\mid\text{ofertas anteriores})
 \le\beta_n n/p^2,\qquad 0<\beta_n\longrightarrow0
 \quad\text{determinista}.                                                   \tag{1}
$$
Tras ver todo se eligen los tres perfiles, libres en $H,B$ y con clase ofrecida en $C$. Caben omisiones y menús vacíos. Los errores $o_{\mathbb P}(1)$ son simultáneos para todas esas elecciones y las indicadas en cada fórmula. Para cada tolerancia fija, la probabilidad de que exista un exceso superior a ella tiende a cero para cada sucesión admisible. No se afirma una velocidad común.

Defino
$$
\begin{gathered}
 D=D_B,\quad T=s_C,\quad Y_0=\{D_H=0\},\quad Y_*=Y_0\cap\{D_C=0\},
 \qquad v=E1_{Y_*}1_{D>0},\\
 \Gamma=E1_{I\setminus Y_0}D,\quad \Delta=E1_{Y_*}(D-1)_+,
 \qquad G=s_B-(1+T)v.
\end{gathered}
$$
El primer acierto $F(p)$ es la parte de $Y_0\cap X_p$ donde no acierta ningún primo menor de $C$. Para $P\subseteq C$ pongo $F(P)=\bigcup_{p\in P}F(p)$, $F=F(C)$ y
$$
 m_P(r)=\sum_{p\in P,\ p<r}1/p,\qquad
 M=\sum_{r\in C}m_C(r)\,E1_{F(r)}1_{D>0}.
$$
Así $M$ es exactamente $\sum_\sigma L_\sigma(C)$ de B-193 a altura uno, es decir con $\rho=1/D$ si $D>0$ y uno si $D=0$. El orden para $F(p)$ es el de tamaños.

Escribo $L=\log(2n)$, $\ell=\min(L,\log(1/\beta_n))/2$ y $V_n=\exp(L/\ell^{1/4})=n^{o(1)}$, para $n$ grande. Parto la banda en bloques $(P_i,\min(2P_i,n^b)]$ con $P_i=2^{i-1}n^a<n^b$, $1\le i\le m$. Sean $C_i$ los primos usados de $C$ en ese bloque, $s_i=s_{C_i}$, $F_i=F(C_i)$ y
$$
 Q_i=E1_{F_i}(D-1)_+,\qquad
 w_i=\prod_{j<i}(1+s_j).
$$
Para $x\in F_i$ uso el índice $i=i(x)$. En toda la nota $w$ representa estos pesos y $\mathbf1$ los pesos constantes uno.

Para empezar basta usar una fila entera como segmento y $N=n^b$. En general se admite un tope determinista $n^b\le N\le n/V_n^2$ para el número de segmentos de las filas de $B$, cada fila particionada en progresiones de términos consecutivos. Los segmentos llevan la etiqueta de su fila. La partición $\mathcal D$ puede decidirse al final. Para $i$ fijo definimos
$$
 \omega_i=P_i/(NL^2),\quad r_i=1-\omega_i,\quad
 G_i(d)=\sum_{j=0}^{d-1} r_i^j,\quad
 \tau_i=\min\left(\tfrac12,\frac{P_i\sqrt n}{N^{3/2}L^3 V_n}\right).
$$
La tasa de muestreo $\omega_i$ crece con $i$. Las ganancias que siguen se calculan para ese $N$.

### Cálculo de la ganancia cúbica

Partimos los bloques consecutivos en grupos $J$. Se puede tomar un solo grupo. Se admiten hasta $g_n$ grupos, con $g_n\ge1$ determinista y $g_n\log L/L\to0$. Si $R_J$ es el menor $P_i$ del grupo, se usa en él el tope $\tau_J=\min_{i\in J}\tau_i$. En cada grupo se permite una partición $\Pi_J$ de $I$ en celdas $S$. Basta $\Pi_J=\{I\}$. Se admiten hasta $R_J/L^3$ celdas de una partición elegida entre $\le \exp(R_J)$ posibilidades prefijadas para ese grupo. Por ejemplo se pueden usar intervalos con fronteras elegidas al final si el número de estos respeta el tope, pues $n^{2R_J/L^3}\le\exp(R_J)$. Los grupos y particiones se eligen después de las ofertas entre los permitidos.

Tomemos $A\subseteq\mathcal D$, $d(x)=\sum_{\sigma\in A}1_\sigma(x)$, $P\subseteq C$ **común** y $z=\mathbf1$ o $w$. En $x\in F_i$ pongamos $b_i(d)=r_i^d(d-1)_+$. En cada parte $U=S\cap\bigcup_{i\in J}F_i$ formamos
$$
 A_U=E1_{U\cap F(P)}z_i b_i(d)d,\qquad
 B_U=E1_U z_i b_i(d)d^2,\qquad
 t_U=\min(\tau_J,A_U/B_U),
$$
con $t_U=0$ si $B_U=0$. La letra $B_U$ denota un momento, no un conjunto de primos. Todas las medias están divididas por $n$. La ganancia es
$$
 \boxed{\quad
 \mathcal L_z(A,P)=E1_{F(P)}z_i\{d-G_i(d)\}
        +\sum_{J,S}\left(2t_U A_U-t_U^2 B_U\right).
 \quad}                                                                    \tag{2}
$$
La segunda parte maximiza por celda la parábola sobre $[0,\tau_J]$. Cada máximo es no negativo. Si se alcanza el óptimo interior contribuye $A_U^2/B_U$. En el denominador se usa **todo** $U$ para limitar los posibles cargos de aciertos posteriores con primera etiqueta fuera de $P$. Como $2td-t^2d^2\le1$ y
$G_i(d)\ge1+r_i^d(d-1)$ cuando $d\ge1$,
$$
 0\le \mathcal L_z(A,P)\le E1_{F(P)}z_i(d-1)_+ .
$$
Abrevio $\mathcal L_z=\mathcal L_z(\mathcal D,C)$.

### Dos cotas y la variación

Con solo (1), simultáneamente,
$$
 \boxed{\quad G\ \ge\ \Gamma+\Delta+M+\mathcal L_{\mathbf1}
             -o_{\mathbb P}(1).\quad}                                         \tag{3}
$$
Además
$$
 \boxed{\quad
 e^T v\ \le\ s_B-\Gamma-\Delta+
              \sum_i(w_i-1)Q_i-\mathcal L_w+o_{\mathbb P}(1).
 \quad}                                                                     \tag{4}
$$
La suma de los cargos $M$ de (3) ya está incorporada en la iteración de (4). Las mejoras de las dos fórmulas se pueden comparar sin sumarlas.

He aquí la forma por segmentos. Para cada $\sigma\in\mathcal D$ defino
$$
 \bar a_\sigma=E1_{Y_*}1_\sigma\rho,\qquad
 x_\sigma(P)=s_P\bar a_\sigma+
        \sum_{r\in C}m_P(r)E1_{F(r)}1_\sigma\rho-E1_{F(P)}1_\sigma.
$$
Son las diferencias de (A) de B-193 porque todo $C$ precede a $B$. Se tiene
$$
 \sum_{\sigma\in A}x_\sigma(P)+\mathcal L_{\mathbf1}(A,P)
 \le o_{\mathbb P}(1).                                                       \tag{5}
$$
En particular, tomar $A=\{\sigma:x_\sigma(P)>0\}$ recupera (A). Ahora
$\sum_{\sigma\in\mathcal D} x_\sigma(C)=\Gamma+\Delta+M-G+o(1)$
por $ED=s_B+O(|B|/n)$. La identidad
$|x_\sigma(P)|=2(x_\sigma(P))_++x_\sigma(C\setminus P)-x_\sigma(C)$
y (5) para esos segmentos y para $(\mathcal D,C\setminus P)$ dan
$$
 G\ge\Gamma+\Delta+M+\sum_\sigma|x_\sigma(P)|
       +2\mathcal L_{\mathbf1}(A,P)
       +\mathcal L_{\mathbf1}(\mathcal D,C\setminus P)-o_{\mathbb P}(1).
$$
Sin las dos ganancias es precisamente (B) de B-193 a altura uno tras multiplicar por $1+T$. Para (3) basta (5) con $A=\mathcal D,\ P=C$.

En el dominio de esta nota la ley del átomo cero de [B-163 y B-167](../poisson_altos/alcance.md) permite restar $v$ a $e^{-T}E1_{Y_0}+o_{\mathbb P}(1)$ para estimar la proporción $h/n$ de huecos. En particular para
$$
 h/n\ge e^{-T}(E1_{Y_0}-s_B)-o_{\mathbb P}(1)
$$
basta que los perfiles estudiados cumplan, salvo $o_{\mathbb P}(1)$ uniforme,
$$
 \mathcal L_w+\Gamma+\Delta\ \ge\ \sum_i(w_i-1)Q_i .
 \tag{6}
$$
También basta $\mathcal L_w\ge (1-e^{-T})\sum_i w_iQ_i-o_{\mathbb P}(1)$, pues $w_i\le e^T$. Cualquiera de estas hipótesis debe imponerse con una envolvente común o probarse para el supremo del defecto positivo en la familia. En particular (6) es un criterio, no una consecuencia general demostrada de (1). Minorizar $M$ como en [B-193 §8](../../reviews/variacion/dictamen.md) es otra condición suficiente. No demuestro una equivalencia entre esa minoración y el exponencial.

## 2. El estimador que descuenta repeticiones

Fijo $0<\eta<1/10$ recíproco de un entero. En el bloque $i$ abrevio $\omega=\omega_i,\ r=1-\omega$. Dado $d\in\mathbb N$, sea $N_d$ binomial de parámetros $d,\omega$. Para $0\le t\le\tau_i$ pongo
$$
 \begin{split}
 R_t(N_d)&=\frac{1_{N_d\ge1}}{\omega}
   -(1-\eta)\left\{2!(2t-2t^2)(r/\omega)^2 1_{N_d=2}
                       -3!t^2(r/\omega)^3 1_{N_d=3}\right\},\\
 y_t(d)&=\mathbb E R_t(N_d)
   =G_i(d)-(1-\eta)r^d d(d-1)(2t-t^2d).
 \end{split}                                                                \tag{7}
$$
La igualdad usa $\mathbb E[j!(r/\omega)^j1_{N_d=j}]=r^d(d)_j$, con $(d)_j$ el factorial decreciente, y $d^2(d-1)=(d)_3+2(d)_2$. El término cúbico es necesario para el signo de la media. En efecto
$$
 y_t(d)\ge1_{d>0},\quad y_t(d)\ge\eta G_i(d),
$$
por $2td-t^2d^2=1-(1-td)^2$ y la cota de $G_i$. Se usa una sola muestra de segmentos, de la que se leen los recuentos hasta tres. Los valores observados sí pueden tener signo.

Sean $H_i=\omega_i^{-1}+\tau_i^2\omega_i^{-3}$ y $c_\eta$ una constante que puede cambiar. Se tiene
$$
 |R_t|\ll H_i,\qquad
 \mathbb E|R_t|\ll_\eta y_t(d),\qquad
 \mathbb E R_t^2\ll_\eta H_i y_t(d).                                        \tag{8}
$$
Para la primera cota se usa $2t/\omega^2\le 1/\omega+t^2/\omega^3$. Para la segunda, si $td\le4$ la media de los módulos de los términos correctores está acotada por una constante por $r^d d\le G_i(d)$. Si $td>4$, entonces $t^2d^2-2td\ge t^2d^2/2$ y los dos términos en módulo aportan a lo sumo una constante por $r^d(d-1)t^2d^2$ en media. Esta última cantidad está dominada por $2y_t(d)/(1-\eta)$. El caso $d=0$ da cero. Esto prueba (8).

Por la elección cuantitativa del tope,
$$
 \frac pn H_i\le \frac{2NL^2}{n}+\frac2{V_n^2}
       \le \frac{2L^2+2}{V_n^2}\qquad(p\text{ del bloque }i).                \tag{9}
$$
Cuando $N=n^\delta$ con $b\le\delta<1$ y $3\delta<1+2a$, se tiene $\tau_i=1/2$ en todos los bloques para $n$ grande, pues $V_n=n^{o(1)}$. En particular, para una fila por segmento basta $3b<1+2a$. En las demás bandas se mantiene la fórmula con su tope.

## 3. Palabras y pruebas de lista

### 3.1. Entradas y muestras

Uso la criba global de [B-163 (4)](../poisson_altos/informe.md), válida para toda función real común $g$,
$$
 \sum_{n^a<p\le n^b}\frac n{p^3}\sum_z|T_{p,z}g-Eg|^2
       \le c_a E g^2.                                                       \tag{10}
$$
El margen $a>1/2$ es fijo. No se aplica una vez por cada grupo $J$. Por Chebyshev y Mertens, $\pi(2P_i)\ll_a P_i/L$, $s_i\ll_a 1/L$, $T+s_B\le\log 2+o(1)$ y $ED\le2$ eventualmente. El redondeo por fila es $\le1/n$ en media.

En cada grupo se reinicia el índice de las marcas de [B-180 §§2–3](../primer_acierto/informe.md) y se registran completos $H$ y los primos usados por $C$ en los grupos anteriores, con sus clases. Sea $Y^J$ el conjunto tras esas filas. Para una consulta al primo $p$ del grupo, sea $j_p(x)$ el grado en las filas de $C$ del propio grupo **estrictamente menores** que $p$. El núcleo $Z$ de B-180 usa tres muestras independientes de esas filas con tasas $2\theta,2\theta,\theta$, $\theta=\sqrt\ell/L$, una misma tasa de referencia en toda la banda. En un punto de grado previo $j$,
$$
 k_j=\mathbb E Z\ge1_{j=0},\qquad
 \sum_{j\ge0}k_j\le1+2\eta,\qquad
 |Z|\le C_n,\quad \mathbb E Z^2\le C_n k_j,\qquad
 C_n=\exp(O_\eta(L/\sqrt\ell)).
 \tag{11}
$$
En detalle, la inversión de B-180 (6)–(7) da coeficientes $u_l$ acotados por $\exp(O_\eta(1)/\theta)$ con $q_j=\mathbb E u_{\operatorname{Bin}(j,\theta)}$, $q_0=1$, $\sum_{j>0}q_j^2\le\eta$. Sea $m_0=(1-2\theta)/(1-\theta)$. Para los recuentos $N_1,N_2,N_3$ se usa
$Z=(m_0/2)^{N_1+N_2}u_{N_1}u_{N_2}+\eta\theta 1_{N_3=0}$.
Multiplicar la probabilidad del recuento $l$ de tasa $2\theta$ por $(m_0/2)^l$ la convierte en $m_0^j$ veces la de tasa $\theta$. Por ello $k_j=m_0^{2j}q_j^2+\eta\theta(1-\theta)^j$. Además $m_0\le1-\theta$ y $(m_0/2)^{2l}\le(m_0/2)^l$. El segundo momento se acota así por $\exp(O_\eta(1)/\theta)(1-\theta)^j$, que da (11) por la tercera muestra. Se cumplen $\theta\le1/8$ eventualmente y $1/\theta=o(L)$. El argumento de inversión usa Parseval sobre los coeficientes de índice positivo tal como se precisa en el [alcance de B-180](../primer_acierto/alcance.md).

Para el bloque $i$ tomamos esas tres muestras sobre las filas del grupo hasta el final del bloque, restringiéndolas a los primos anteriores al efectuar cada consulta. Independientemente se muestrean los segmentos de $A$ con tasa $\omega_i$, con monedas independientes. Al consultar $p$ se suprimen todos los segmentos de la propia fila de $p$, si la hubiera. Sea $d_{-p}$ el grado de los restantes antes del muestreo. Con el parámetro $t(x)=t_U$ de su celda en el grupo, se estima
$$
 y_{p,z}=T_{p,z}\big(1_{Y^J}y_{t(x)}(d_{-p})k_{j_p}\big)
$$
por $\widehat y_{p,z}$ calculada en cada posición con $R_{t(x)}$ del número de segmentos muestreados que la tocan y con el $Z$ de sus tres recuentos, en vez de sus dos medias. La palabra solo necesita los valores de $t$ por celda, no los $U$ ni el perfil real. En posiciones de la celda fuera de $F$ se usa el mismo $t$. De momento se redondean los parámetros hacia abajo en una malla de paso $n^{-12}$, con el cero incluido.

En una consulta fija, cada moneda que interviene pertenece a una fila de primo $q\ne p$ y su clase toca a lo sumo una posición de $X_{p,z}$ por $pq>n$. Por tanto los productos de posiciones distintas son independientes. Por (8) y (11) los sumandos centrados, ya multiplicados por $p/n$, tienen módulo $\ll_\eta (p/n)H_i C_n$ y la varianza de la suma es $\ll_\eta (p/n)H_i C_n\,y_{p,z}$. Por (9) ambos coeficientes de control son $\le V_n^{-1}$ eventualmente, pues $L/\sqrt\ell=o(L/\ell^{1/4})$ y $\log L=o(\log V_n)$. Bernstein para ambas colas con umbral $\eta(1+y_{p,z})$ da fallo $\le2\exp(-c_\eta V_n)$ por consulta, usando $(1+y)^2\ge1+2y$ para $y\ge0$. Hay menos de $n^2$ consultas posibles por bloque.

### 3.2. Coste y simultaneidad

En cada grupo se tratan los bloques con $P_i\ge R_J L^2$. Los demás suman masa $O_a(g_n\log L/L)=o(1)$ porque hay $O(\log L)$ por grupo. Sus filas permanecen en los índices y en los supervivientes. En los bloques tratados, los tamaños esperados de las muestras de segmentos y de cada muestra de $C$ son $\le P_i/L^2$ y $O_a(\theta P_i/L)$, respectivamente. Por Markov se les imponen techos de constantes suficientemente grandes por esas cotas redondeados arriba, con probabilidad conjunta mayor que $1/2$. La concentración anterior da la existencia, para cada perfil y bloque, de una palabra de esos tamaños con
$$
 |\widehat y_{p,z}-y_{p,z}|\le\eta(1+y_{p,z})
 \quad\text{en todas las consultas del bloque}.                           \tag{12}
$$
La palabra registra los datos completos de las filas hasta el inicio del grupo que definen $Y^J$, las muestras, el grupo, la partición de celdas, los parámetros redondeados y una media redondeada en $[0,2]$ a paso $\eta$. Un segmento se especifica por primo, primer término y longitud. No se registra la partición completa de las filas libres. El logaritmo del número prefijado de palabras es a lo sumo
$$
 O_a\left((R_J+1)L+P_i/L+\theta P_i\right)+O_\eta(1)
      =o(\ell P_i/L).
$$
Aquí $R_J L\le P_i/L$ y $\sqrt\ell=o(\ell)$. Incluso la elección de las fronteras diádicas del grupo cabe en esta cuenta. Se fijan antes del sorteo el diccionario y la regla que produce listas para cada palabra. La existencia de una palabra buena es una afirmación determinista para cada perfil.

En efecto, para listas prefijadas $\mathcal B_p$ de un bloque y $W_i=\sum_p n|\mathcal B_p|/p^3$, si $\lambda>0$ es fija se tiene
$$
 \mathbb P\left(\sum_p\frac{1_{\mathcal M_p\cap\mathcal B_p\ne\varnothing}}p
        >\frac{\beta_n e^\ell}{\ell}W_i+\frac{\lambda}{L}\right)
   \le \exp(-\ell P_i\lambda/L).
 \tag{13}
$$
Dada la historia, la esperanza de $\exp(\ell P_i1_{\mathcal M_p\cap\mathcal B_p\ne\varnothing}/p)$ es a lo sumo $\exp(P_i e^\ell\beta_n n|\mathcal B_p|/p^3)$ por la secante de la exponencial, (1) y unión. Se itera en el orden fijo de revelación, con factores uno fuera del bloque, y se aplica Markov. Así (13) vale en el sentido de su cota superior para todas las palabras y bloques a la vez fuera de un suceso de probabilidad tendente a cero. No se condiciona en los perfiles reales.

### 3.3. Una función por nivel de medias

Escribo $Y_i$ para los supervivientes de $H$ y $C$ antes del bloque $i$ y $Y_{m+1}=Y_*$. Pongo $g_i=1_{Y_{i+1}}1_{d>0}$ y $u_i=E1_{Y_i}1_{d>0}$. Si $x\in Y_{i+1}$, pertenece a $Y^J$ y $j_p(x)=0$ para todos los $p$ del bloque. En toda clase salvo la propia si $p\in B$, por (7) y (11),
$$
 T_{p,z}g_i\le y_{p,z}.
$$
Se registra $a_i'=\eta\lfloor u_{i+1}/\eta\rfloor$ y se pone en lista $\widehat y_{p,z}<a_i'-5\eta$. Por (12), una marca fuerza $y_{p,z}<a_i'-\eta$ y fuera de la lista $y_{p,z}\ge u_{i+1}-10\eta$. Las $g_i$ decrecen punto a punto, incluso al cambiar de grupo. Para cada valor de $a_i'$ se toma el **último** índice tratado $j$ con ese valor. Entonces $g_j\le g_i$ y $Eg_j\ge a_i'$. Toda marca salvo la propia obliga a una discrepancia mayor que $\eta$ en esa misma $g_j$. Hay $O(1/\eta)$ niveles y $Eg_j^2\le1$. Por (10) se tiene $\sum_i W_i=O_{a,\eta}(1)+O(n^{1-2a})$, sumando para las clases propias $n\sum_{p>n^a}p^{-3}$. Las palabras podían ser distintas para cada bloque.

Aplicar (13) y $\beta_n e^\ell\le\sqrt{\beta_n}$ muestra que la masa total elegida en listas es $O_a(\lambda)+o(1)$. Todas las consultas medias son no negativas. En consecuencia, simultáneamente para $P\subseteq C$,
$$
 \sum_i z_i s_{P\cap C_i}u_{i+1}
 \le \sum_{p\in P}\frac{z_{i(p)}}p y_{p,b_p}
          +O_a(\eta+\lambda)+o(1),                                        \tag{14}
$$
donde $b_p$ es el residuo elegido, $i(p)$ su bloque y $z_i\le e^T\le3$ eventualmente. A la derecha se añaden las consultas medias de los bloques iniciales no tratados, permitidas por su signo. La cota es simultánea también al quitar el redondeo de $t$. Como $d\le n$, en (7) el cambio de la media es $O(n^3 n^{-12})$ por posición y $k_j\le2$, $T_{p,z}1_I\le2$ eventualmente. Los valores grandes de una consulta realizada no intervienen en esta última comparación.

## 4. Pagar una sola vez y demostrar (3)–(5)

Cada $p\in P$ es de $C$ y no suprime ninguna fila de $B$. En la suma de la derecha de (14) una posición de $F$ solo contribuye en el grupo de su primer acierto. Los grupos posteriores la excluyen de $Y^J$ y los anteriores no la tocan. Dentro de ese grupo los índices $j_p$ de los aciertos de $C$ en la posición recorren $0,1,\ldots$ en orden creciente. Solo se cobran los de $P$. Con $i=i(x)$ su primer bloque, en el primer acierto se puede cargar una vez $y_t(d)$ del bloque $i$ si la etiqueta está en $P$. Por (11) el sobrante y el resto de los aciertos suman coeficiente $\le2\eta$. En ellos el bloque $l$ satisface $l\ge i$ y el parámetro $t$ de la celda es idéntico. Por tanto
$$
 0\le y_t^{(l)}(d)\le d+t^2 b_i(d)d^2
$$
pues $r_l\le r_i$ y $G_l(d)\le d$. Se usa esta cota superior para los sobrantes, sin exigir que $y_t^{(l)}$ decrezca en $l$.

Para los parámetros óptimos de (2), $\sum t_U^2 B_U\le\sum t_U A_U\le\sum E1_U z_i b_i(d)\le3Ed$, por Cauchy y por $t_U\le A_U/B_U$ si $B_U>0$. Así el coste agregado de todos los sobrantes es $O(\eta)$ incluso cuando el término cúbico es muy grande puntualmente. En el cargo del primer acierto se puede mayorar el término positivo en $t^2$ extendiéndolo a $F$ entero. Se obtiene
$$
 \sum_{p\in P}\frac{z_{i(p)}}p y_{p,b_p}
 \le E1_{F(P)}z_i d-\mathcal L_z(A,P)+O(\eta).
$$
El coste de reemplazar $1-\eta$ por uno en la parábola es $\le 3\eta Ed$. Al tomar $\eta,\lambda$ pequeños antes del límite en $n$, (14) da
$$
 \sum_i z_i s_{P\cap C_i}u_{i+1}+\mathcal L_z(A,P)
 \le E1_{F(P)}z_i d+o_{\mathbb P}(1).
 \tag{15}
$$

Para (5), uso $z=\mathbf1$ y $1_{d>0}\ge\rho d$, ya que $d\le D$. Al descomponer $Y_{i+1}$ en $Y_*$ y los $F_l$ posteriores, el primer sumando de (15) domina
$$
 s_P E1_{Y_*}\rho d+\sum_{r\in C}m_P(r)E1_{F(r)}\rho d
     -(\max_i s_i)Ed.
$$
El último coste cubre todos los pares $p<r$ de un mismo bloque por la disjunción de los $F(r)$. Es $o(1)$. Esta es la reconstrucción en este orden del paso de los prefijos de (C) a (A) de segmentos. Al restar $E1_{F(P)}d$ se obtiene (5), y §1 da (3).

Para (4), uso $A=\mathcal D,\ P=C,\ z=w$. Entonces $u_i-u_{i+1}=E1_{F_i}1_{D>0}$ y $E1_{F_i}D=u_i-u_{i+1}+Q_i$. Como $w_{i+1}=(1+s_i)w_i$, (15) da por telescopado
$$
 w_{m+1}v\le u_1+\sum_i w_iQ_i-\mathcal L_w+o_{\mathbb P}(1).
$$
Aquí $u_1=ED-\Gamma-\Delta-\sum_i Q_i$. Finalmente
$0\le T-\log w_{m+1}\le\frac12\sum_i s_i^2=o(1)$.
Esto prueba (4) con el signo y los factores de (6). Hasta (15) la supresión propia funciona incluso si se entrelazan los primos de $B,C$. El orden se usa al identificar los coeficientes de (5) y $M$ con los de B-193.

## 5. Varios grados en una misma celda

Hay una extensión con un número fijo $k\ge2$ de raíces. Sea $N\le n^\delta$, $\delta\ge b$ fijo, y supongamos
$$
 R_k=\max(2k+1,4k-3),\qquad R_k(\delta-a)<1-a.
 \tag{16}
$$
Para dos raíces basta $5\delta<1+4a$. En cada celda del grupo elegimos $0\le t_j\le1$ para $1\le j\le k$ y $P_t(d)=\prod_{j=1}^k(1-t_jd)$. En vez del máximo de la parábola de (2) usamos el máximo de
$$
 E1_{U\cap F(P)}z_i\,(\alpha_i(d))_+
   -E1_U z_i\,(-\alpha_i(d))_+,\qquad
 \alpha_i(d)=b_i(d)\{1-P_t(d)^2\}.                                         \tag{17}
$$
El máximo existe por continuidad, es no negativo por $t=0$ y está acotado por $E1_{U\cap F(P)}z_i b_i(d)$. Cuando $P=C$ y las repeticiones de la celda se producen en como máximo $k$ grados distintos, se puede escoger una raíz en cada uno. Entonces (17) alcanza esa última cantidad. No se afirma que $G_i(d)-1=b_i(d)$ exactamente. La pérdida de esa comparación se mide en §6.

### Prueba de la extensión

El polinomio $(d-1)(1-P_t(d)^2)$ se anula en $0,1$. Escribámoslo como $\sum_{j=2}^{2k+1}c_j(d)_j$. Los $c_j$ son acotados en función de $k$. En (7) sustituimos el contenido de las llaves por
$$
 \sum_{j=2}^{2k+1} c_j j!(r/\omega)^j 1_{N_d=j}.
$$
La misma inversión da $y_t(d)=G_i(d)-(1-\eta)\alpha_i(d)$, mayor o igual que $1_{d>0}$ y que $\eta G_i(d)$. Se tiene
$$
 |R_t|\ll_k\omega^{-(2k+1)},\qquad
 \mathbb E R_t^2\ll_{k,\eta}\omega^{-R_k} y_t(d).
 \tag{18}
$$
Para comprobar la segunda estimación, los átomos son disjuntos y basta acotar
$$
 G_i(d)/\omega+\sum_{j=2}^{2k+1} c_j^2\omega^{-j} r^d(d)_j.
$$
Los casos $d=0,1$ son inmediatos. Sea $d\ge2$. Si ningún $t_l d$ pertenece a $(1/2,2)$, entonces $|1-t_l d|\ge(1+t_l d)/3$ para todo $l$. Desarrollando primero en potencias y después en factoriales decrecientes,
$$
 \sum_j |c_j|d^j \ll_k d\prod_l(1+t_l d)^2 \ll_k d P_t(d)^2.
$$
En el primer paso cada potencia $d^j$ aporta a lo sumo una constante por $d^j$ en la norma de coeficientes ponderada, porque $d\ge1$ y el grado es fijo. Ahora $r^d dP_t(d)^2\le2y_t(d)/(1-\eta)$ por $G_i(d)\ge b_i(d)$. Esto basta para (18) pues $|c_j|\ll_k1$.

En el otro caso algún $t_l\le 2/d$. El coeficiente de grado $2k+1$ lleva $t_l^2$, y los dos grados superiores se obtienen omitiendo a lo sumo uno de los $2k$ factores lineales del producto, o tomando el término constante de $d-1$ en vez del lineal. Por ello $c_{2k+1}=O_k(d^{-2})$ y $c_{2k}=O_k(d^{-1})$, también después del cambio de base triangular. Para todo $j\ge0$ fijo,
$r^d d^{1+j}\ll_j\omega^{-j} G_i(d)$, usando $G_i(d)\ge(d/2)r^{d/2}$ y la acotación de $x^j e^{-x/2}$. Las contribuciones de los grados $2k+1,2k$ y los inferiores cuestan respectivamente exponentes de $1/\omega$ a lo sumo
$$
 2k+1+\max(0,2k-4),\qquad 2k+\max(0,2k-3),\qquad 4k-3
$$
multiplicando $O_k(G_i(d))$. Con $G_i(d)\le y_t(d)/\eta$ se obtiene (18).

Por (16), $(p/n)\omega_i^{-R_k}\ll n^{a-1+R_k(\delta-a)}L^{2R_k}$ es menor que una potencia negativa fija de $n$ eventualmente. Sigue siendo así después de multiplicar por $C_n$ de (11). Se repite §3 usando una malla de paso $n^{-4k-10}$ para cada $t_l$, con coste logarítmico $O_k(L)$ por celda. La variación de $\alpha_i$ es a lo sumo $O_k(n^{2k+1})$ por unidad de cambio en cada coordenada en $[0,1]^k$. Finalmente, al repetirse un acierto dentro del grupo, la parte negativa de $\alpha_l(d)$ es a lo sumo la del primer bloque $i$, porque $r_l\le r_i$ y $P_t$ no cambia en la celda. Su integral ponderada en $F$ es a lo sumo la parte positiva en $F(P)$ por la elección del máximo en (17). Esta última está acotada por $3Ed$. Así se controlan los sobrantes igual que en §4. Se recuperan (3)–(5) con la ganancia modificada.

## 6. Consecuencias, límite del ensayo y contraste aritmético

### 6.1. Un criterio de dispersión

Escribo $Q_z=\sum_i z_i Q_i$ y $B_z^*=E1_F z_i b_i(D)$. Por convexidad de $x\mapsto r_i^x$, en cada $d\ge2$,
$$
 G_i(d)-1=\sum_{j=1}^{d-1}r_i^j
 \le\sum_{j=1}^{d-1}\left(1-j/d+(j/d)r_i^d\right)
 =\tfrac12(d-1)(1+r_i^d).
$$
Por tanto el primer término de (2) en $(\mathcal D,C)$ es al menos $(Q_z-B_z^*)/2$. Basta que la parábola de (2) con $z=w$ recupere **la mitad de $B_w^*$**, salvo $o_{\mathbb P}(1)$, para obtener (6), pues $1-e^{-T}\le1-a/b+o(1)<1/2$ eventualmente. La misma conclusión vale para (17).

Con $\tau_J=1/2$, el tope no interfiere porque $D\ge2$ en el soporte de $b_i(D)$. En una celda con masa positiva para la medida $1_U w_i b_i(D)$, la proporción recuperada es el cuadrado de la media de $D$ dividido por su segundo momento bajo esa medida normalizada. Basta, por ejemplo, una varianza a lo sumo el cuadrado de la media. En general basta para el exponencial que existan parámetros permitidos con
$$
 E1_F w_i b_i(D)\,(1-t_U D)^2
 \le \tfrac12 B_w^*+o_{\mathbb P}(1).
 \tag{19}
$$
La desigualdad permite excepciones cuyo coste en esa integral tienda a cero. No basta suponer que las posiciones excepcionales tengan densidad tendente a cero.

**Una escala que puede variar.** Si en la parte $U$ todos los grados $D\ge2$ están en $[d_0,\lambda d_0]$, con $d_0\ge2$ y $1\le\lambda\le3+2\sqrt2$, tomamos
$t_U=2/((1+\lambda)d_0)$ en el ensayo, siempre que sea $\le\tau_J$. Así $(1-t_U D)^2\le((\lambda-1)/(\lambda+1))^2\le1/2$. Se consigue (19) aunque $d_0$ crezca y varíe por celda. En particular, para filas enteras, $3b<1+2a$ y un solo grado repetido, no hay requisito de tamaño adicional en ese grado. Bajo (16) sirven hasta $k$ grados repetidos arbitrarios por celda sin necesidad de que estén próximos entre sí. En ese caso el producto de §5 se anula en todos ellos.

**Igualdad racional.** Si $s_B,T$ tienen límites positivos y $G=o_{\mathbb P}(1)$, (3) obliga a $\Gamma,\Delta,M,\mathcal L_{\mathbf1}=o_{\mathbb P}(1)$. Entonces $E1_F G_i(D)=Tv+o_{\mathbb P}(1)$, pues $E1_F D=ED-\Gamma-v-\Delta$. Además $E1_F1_{D>0}=o_{\mathbb P}(1)$. En efecto, para los primeros aciertos con $m_C(p)\ge\varepsilon$ su masa de puntos con $D>0$ cuesta $\le M/\varepsilon$. Los demás aciertos tienen capacidad $\le\varepsilon+\max_{p\in C}1/p+|C|/n$, con máximo cero en el vacío. Hacemos tender $\varepsilon$ a cero al final. Resulta
$$
 Q_{\mathbf1}=Tv+o_{\mathbb P}(1),\qquad
 B_{\mathbf1}^*=Tv+o_{\mathbb P}(1),\qquad
 \sum_{J,S}(2t_U A_U-t_U^2 B_U)=o_{\mathbb P}(1)
 \quad\text{para } A=\mathcal D,\ P=C,\ z=\mathbf1.
$$
La segunda igualdad usa la convexidad recién probada. Donde no interviene el tope, la proporción de la masa $B_{\mathbf1}^*$ en celdas de coeficiente de variación acotado debe tender a cero para cada cota fija. Esto refuerza el criterio de grado intermedio de B-185. Si $\tau_J$ es menor que $1/2$, una celda en un único grado $d_0$ tiene proporción recuperada $1-(1-\min(\tau_Jd_0,1))^2$. En ese caso para escapar de la corrección hace falta también que $\tau_Jd_0$ tienda a cero en medida ponderada. Estas son consecuencias necesarias, no una construcción de perfiles de igualdad.

### 6.2. Contrastes

**Centro común.** Con $H$ vacío y todas las clases de $B$ pasando por un mismo centro de $I$, dos filas distintas solo se cortan en ese punto porque su producto excede $n$. Así $\Delta+Q_{\mathbf1}\le |B|/n=o(1)$ y $\mathcal L_w\le Q_w=o(1)$. Con solo (1), (4) da $v\le e^{-T}s_B+o_{\mathbb P}(1)$. Fijados los primos y las clases de $C$, al promediar un centro uniforme cada posición recibe de cada $q\in B$ probabilidad $1/q+O(1/n)$. Algún centro da $v\ge s_B E1_{Y_*}-O(|B|/n)=e^{-T}s_B-o_{\mathbb P}(1)$. En particular se conserva el ajuste aritmético de B-180 y B-193.

**Un solo grado intermedio.** La receta de masas de B-185 §3.3 se puede adaptar, por ejemplo, a $a=0{,}52,\ b=0{,}66$, con $T=1/20$ anterior a la masa $s_B=21/200$ y $v=1/10$. Caben por Mertens en $(0{,}52,0{,}56]$ y $(0{,}57,0{,}66]$. En efecto $\log(0{,}56/0{,}52)>1/20$ y $\log(0{,}66/0{,}57)>21/200$ por $\log y\ge1-1/y$. Sea $\beta_n\to0$ con $\log(1/\beta_n)=o(\log n)$ y $d_0=\lceil\beta_n^{-2}\rceil$. Con grados ofrecidos Poisson independientes por bloques, ponemos $D=1$ en masa $v$ dentro del átomo sin aciertos y $D=d_0$ en masa $v s_i/d_0$ dentro del átomo de acierto único del bloque $i$. Las masas caben porque $v<e^{-T}$ y esas probabilidades son $e^{-T}$ y $s_i e^{-T}$. Tomamos $D=0$ en lo demás. Entonces $ED=(1+T)v=s_B$, $Q_{\mathbf1}\to Tv$ y $M=o(1)$. Los recortes $o(1/\beta_n)$ aplicados al primer acierto cobran $o(1)$ en esas posiciones. Con $N=n^b$ se cumplen $3b<1+2a$ y $\max_{s_i>0}\omega_i d_0=o(1)$. El ensayo $t=1/d_0$ en (2) da $\mathcal L_{\mathbf1}=Tv+o(1)$, incompatible con (3) y $G=0$. Este cálculo excluye tal patrón de masas para perfiles de progresiones en ese sector. No se asignan congruencias al modelo.

Hay que conservar las restricciones de la banda o el tope de (2). En el ejemplo original con toda la masa de $B$ **muy alejada** de $C$, usar $N=n^{0{,}98}$ y los bloques de $C$ hasta $n^{0{,}64}$ da $\tau_i d_0=o(1)$. La corrección así calculada no excluye ese ejemplo de medidas. Para subfamilias de filas con menor tope se pueden repetir los enunciados con el nuevo extremo superior si todos los primos retenidos de $B,C$ caen en esa banda y $H$ sigue en la parte inferior. Restringir la historia determinísticamente conserva (1) por esperanza iterada. En igualdad racional, la igualdad para cada subfamilia libre se hereda de la cota racional aplicada a ella y a su complemento, usando la subaditividad de la unión. No se puede trasladar sin prueba a las subfamilias el grado único del conjunto total.

### 6.3. Por qué un número fijo de raíces no resuelve el problema

En el mismo modelo sin congruencias, para $k$ fijo se puede repartir la masa de incidencias $v s_i$ del acierto único del bloque $i$ entre $k+1$ grados
$$
 d_j=h^{j+1},\quad 0\le j\le k,\qquad
 \nu_0=1-k/h,\qquad \nu_j=1/h\ (1\le j\le k),
$$
con $h>k$ entero que tiende a infinito, $h=n^{o(1)}$ y $h\ge\beta_n^{-2}$. Se usa en el átomo de cada bloque masa $v s_i\nu_j/d_j$ del grado $d_j$, dividiendo el átomo con una variable uniforme. En este apartado la letra $h$ es un parámetro del modelo. Tomando $N=n^b$ y una separación fija de exponentes entre el último bloque usado por $C$ y $b$, se sigue teniendo $\omega_i d_k=o(1)$ donde hay incidencias. Se puede estrechar la banda y reducir las masas conservando $s_B=(1+T)v$, con $s_B,T$ fijos positivos, para que se cumpla (16) si hace falta.

Con una celda por grupo y $P=C$, el término $D-G_i(D)$ tiene media $o(1)$ por $d-G_i(d)\le\omega_i d(d-1)/2$. Para la otra ganancia, incluso permitiendo todo polinomio real $P_0$ de grado $\le k$ con $P_0(0)=1$, la media del cuadrado en la medida $\nu$ es $\ge1-o(1)$. En efecto por Lagrange,
$$
 1=\sum_{j=0}^k l_jP_0(d_j),\qquad
 l_j=\prod_{s\ne j}\frac{d_s}{d_s-d_j},\qquad
 \sum_j\nu_j P_0(d_j)^2\ge\left(\sum_j l_j^2/\nu_j\right)^{-1}.
$$
Aquí $l_0=1+O_k(1/h)$ y $|l_j|\ll_k h^{-j(j+1)/2}$ para $j\ge1$, multiplicando los factores con $s<j$. El denominador es $1+O_k(1/h)$. En la medida de (17) cada $\nu_j$ lleva el factor adicional $(1-1/d_j)r_i^{d_j}=1-o(1)$ uniformemente, de modo que el mismo argumento sigue dando $1-o(1)$ tras extraer la masa de incidencias. Así, con esa información agregada, el ahorro de cualquier número fijo de raíces puede tender a cero, incluso cuando $Q_{\mathbf1}$ tiene límite positivo. La prueba vale también si se repite por separado la misma distribución en cada celda de una partición fija. No refuta el uso simultáneo de todas las particiones en progresiones, ni establece la existencia de clases con esas distribuciones.

### 6.4. Un contraste más fuerte con filas de longitud prescrita

Esta prueba separa las hipótesis aritméticas de las restricciones de momentos. Se puede realizar la obstrucción con ofertas y clases **reales en $C$** y una familia de conjuntos $R_q$ etiquetados por los primos libres, con las siguientes propiedades simultáneas.

* $|R_q|=\lfloor n/q\rfloor$. Cada pareja de filas distintas, incluidas las de $C$, se interseca en a lo sumo una posición.
* Tomando $D=\sum_q1_{R_q}$ y $H$ vacío, $G=o(1)$ con $T,s_B$ de límites positivos, $\Delta=0$, $M=o(1)$ y $Q_{\mathbf1}=Tv+o(1)$. Así se viola el exponencial por una constante fija en este modelo.
* Los segmentos son términos consecutivos **en el orden de las posiciones de cada conjunto**. Para todo $A,P$ de §1 se tiene $\sum_{\sigma\in A} x_\sigma(P)=o(1)$ y $\mathcal L_z(A,P)=o(1)$, también con (17) para cualquier número de raíces hasta el $k$ fijado al construir el modelo. Esto vale simultáneamente para todas las particiones en segmentos permitidas y todos los grupos y particiones de celdas dentro de un diccionario prefijado admisible. Recupera la variación por los dos signos y (18) de B-185 tomando subfamilias de filas completas.

**Restricción que falta.** No se exige $R_q=X_{q,b_q}$. La demostración no da una descripción de un segmento por su primo, primer término y longitud. No es un perfil del #688 ni un contraejemplo a (3)–(5) o al exponencial para progresiones. Muestra por qué la longitud, la intersección única y aun esas restricciones agregadas no bastan para descartarlo.

**Ofertas y uniformidad local para $C$.** Fijemos $a<c<u<b$, $C=(n^a,n^c]$ y $B^0=(n^u,n^b]$ en primos. Fijemos $N$ como en §1, $\beta_n=1/L$, $h=\lceil L^4\rceil$ en la construcción del §6.3 y $k$ fijo. En $C$ tomemos menús uniformes independientes de tamaño $\lfloor n/(pL)\rfloor$, vacíos en el resto. Se cumple (1). Elegir uniformemente un elemento de cada menú no vacío con monedas adicionales independientes da clases uniformes independientes. Los tamaños en $C$ son positivos eventualmente. Un éxito de probabilidad tendente a uno sobre ofertas y monedas implica que con probabilidad tendente a uno sobre las ofertas existe tal elección.

Escribo $S_0=Y_*=\{D_C=0\}$, $S_p=X_p\cap\{D_C=1\}$. Tomo $1-u<\gamma<1-c$ y una partición fija en $\lceil n^\gamma\rceil$ intervalos $J'$ de longitudes que difieren a lo sumo en uno. Fijo $\epsilon=n^{-\xi}$ con $0<10\xi<\min(1-\gamma-c,1-b,a+u-1)$. Con probabilidad tendente a uno,
$$
 \frac1n\sum_{J'}\left(
 \big||S_0\cap J'|-e^{-T}|J'|\big|
 +\sum_{p\in C}\big||S_p\cap J'|-e^{-T}|J'|/p\big|\right)\le\epsilon^2.
 \tag{20}
$$
Para $S_0$, exponer las clases una a una da incrementos de la martingala de esperanzas condicionales de módulo $\le2(|J'|/p+1)$ en el paso de $p$. Por ortogonalidad la varianza es $O(|J'|^2 n^{-a})$ pues $|J'|\gg n^{1-\gamma}\gg n^c$ y $\sum_{p>n^a}p^{-2}=O(n^{-a})$. La media es $|J'|\prod_{p\in C}(1-1/p)=|J'|(e^{-T}+O(n^{-a}))$. Para $S_p$ fijamos primero $X_p$. En dos posiciones distintas de $J'\cap X_p$ cada $r\in C\setminus\{p\}$ evita ambas con probabilidad $1-2/r\le(1-1/r)^2$ por $pr>n$. La independencia de las clases da covarianza no positiva para los dos indicadores de acierto único. La varianza condicionada es $\le|J'\cap X_p|$ y la media es $|J'\cap X_p|\prod_{r\ne p}(1-1/r)$. Su distancia a $e^{-T}|J'|/p$ es $O(1+n^{-a}|J'|/p)$. Cauchy, $\sum_{p\in C}1/p=O(1)$ y la suma en $J'$ acotan la esperanza del miembro izquierdo de (20) por
$O(n^{-a/2}+n^{(\gamma+c-1)/2}+n^{\gamma+c-1})$. Markov prueba (20).

**Filas aleatorias antes de igualar sus longitudes.** Fijadas clases con (20), escribo $s=s_{B^0}$, $v_0=s/(1+T)$, $v'=(1+\epsilon)v_0$ y $\lambda_q=1/(qs)$. Se tiene $v'e^T<1$ eventualmente porque $s+T\le\log 2+o(1)$ y $e^t(\log 2-t)/(1+t)$ decrece de $\log2$ a cero en $[0,\log 2]$. En cada $x$, independientemente de las demás posiciones, elijo un grado inicial $d^*$ como sigue.

* Si $x\in S_0$, se asigna grado uno con probabilidad $v'e^T$.
* Si $x\in S_p$, se asigna grado $d_j$ con probabilidad $v'e^T\nu_j/d_j$ para cada $0\le j\le k$ del §6.3.
* Toda probabilidad restante corresponde a grado cero.

Dado $d^*=d$, se eligen $d$ etiquetas independientes de distribución $\lambda_q$ en $B^0$, condicionadas a ser distintas, y se incluye $x$ en cada fila así elegida. El máximo grado $d_k$ es polilogarítmico para $k$ fijo. La probabilidad de alguna coincidencia antes de condicionar es $O(d_k^2 n^{-u})$ por la unión sobre parejas. Hay suficientes etiquetas, pues $|B^0|\ge n^u s$. La probabilidad de inclusión de $q$ es $d\lambda_q(1+O(d_k^2 n^{-u}))$, aplicando la misma unión con una etiqueta ya fijada y sumando las $d$ alternativas disjuntas bajo el condicionamiento. Dos etiquetas distintas $q,r$ tienen probabilidad conjunta $O(d_k^2\lambda_q\lambda_r)$.

Por (20), condicionalmente a $C$ el tamaño esperado de cada fila es $(1+\epsilon+o(\epsilon))n/q$, uniformemente. En efecto la media espacial de $d^*$ promediada además sobre el sorteo auxiliar es $v'e^T E(1_{S_0}+\sum_p1_{S_p})=v'(1+T+O(\epsilon^2))$. En cada fila se suman indicadores independientes por posiciones. Bernstein y $n/q\ge n^{1-b}$ aseguran simultáneamente para todas las filas tamaños entre $(1+\epsilon/2)n/q$ y $(1+2\epsilon)n/q$ con probabilidad tendente a uno.

**Reparación de intersecciones y longitudes.** El número esperado de pares de posiciones distintas en una misma pareja de filas libres es, sumando sobre parejas, $O(n^2d_k^4(\sum_q\lambda_q^2)^2)=O(n^{2-2u}d_k^4)$. Con una fila libre y otra de $C$ se obtiene $O(d_k^2\sum_p|X_p|^2\sum_q\lambda_q^2)=O(n^{2-a-u}d_k^2)$. Aquí se utiliza la independencia entre posiciones tras fijar $C$. Por Markov la suma de ambos conteos es $\le n\epsilon^3$ con probabilidad tendente a uno. Retiramos todas las incidencias libres que intervienen en tales pares de posiciones, a lo sumo $4n\epsilon^3$. Se descartan por completo las filas que perdieron más de $\epsilon n/(4q)$ incidencias, de masa total $\le16\epsilon^2$. Las restantes se recortan a $\lfloor n/q\rfloor$. Se eliminan en total $O(\epsilon n)$ incidencias, pues $|B^0|\le n^b$ y se tienen las cotas simultáneas de tamaños. Así $s_B=s+o(1)$ para el conjunto restante. Las intersecciones solo disminuyen. El coste normalizado de estas eliminaciones incluso multiplicado por cualquier potencia fija de $d_k$ sigue siendo $o(1)$.

**Restricciones por segmentos.** Antes de recortar, para cada $q$ fijemos una unión $I_q$ de intervalos de $I$, con $\le N$ intervalos en total. Admitimos conjuntos vacíos. Escribamos $d_A^*(x)$ para el número de etiquetas de $x$ con $x\in I_q$, y $f(x)=\sum_q\lambda_q1_{I_q}(x)$. Con $P\subseteq C$ fijo y $S(P)=\bigcup_{p\in P}S_p$, (20) implica uniformemente
$$
 E1_{S_0} f=e^{-T}Ef+o(1),\qquad E1_{S(P)} f=e^{-T}s_P Ef+o(1).
$$
En efecto, reemplazar cada $I_q$ por celdas enteras de la partición de (20) cuesta en media ponderada $O(n^{-\gamma}N\max_q\lambda_q)=O(n^{1-\gamma-u})=o(1)$ por los dos extremos de cada intervalo. Para las celdas completas basta (20) porque los pesos suman uno. Las esperanzas auxiliares de $E1_{S_0}d_A^*$ y $E1_{F(P)}d_A^*$ son entonces $v'Ef+o(1)$ y $v's_P Ef+o(1)$. En la segunda solo pueden contribuir los $S_p$ de $P$. La masa esperada de $1_F1_{d^*>0}$ es $O(1/h)$.

Todos estos promedios se concentran simultáneamente. En efecto, para cualquier elección fija de intervalos y etiquetas se suman funciones independientes de cada posición, acotadas por una potencia fija de $L$. Incluso al añadir grupos, celdas, las dos opciones de pesos y parámetros por celda en la malla de §5, el logaritmo del número de elecciones es $O_k(NL+n^b L)$, acotado por $o(n/L^A)$ para cualquier $A$ fijo. Esto usa $\log V_n/\log L\to\infty$. Hoeffding a tolerancia $1/L$ cuesta por elección $\le2\exp(-c_k n/L^{A_k})$ para algún $A_k$ fijo. La unión es admisible. Este mismo argumento se aplica al promedio polinómico del párrafo siguiente, con el exponente de $L$ que requiera.

Tras las retiradas, toda subfamilia de segmentos se representa por intervalos de este tipo en las filas iniciales, con posibles errores solo en incidencias retiradas. Se usa el intervalo entre el primer y el último término de cada segmento. Por tanto $v=v_0+o(1)$, $\Delta=0$, $M=o(1)$, $G=o(1)$ y $\sum_{\sigma\in A}x_\sigma(P)=o(1)$ uniformemente, ya que el sumando con $m_P$ está dominado por $T E1_F1_{D>0}=o(1)$. El caso de filas completas de $B'\subseteq B$ tiene $Ef=s_{B'}/s$ y da (18) de B-185 por los dos signos en $P$. La igualdad $Q_{\mathbf1}=Tv+o(1)$ sigue de la contabilidad y $H$ vacío.

**Las ganancias también se anulan.** Basta acotar la ganancia con $P=C$, que domina la de cualquier parte tanto en (2) como en (17). Basta hacerlo antes de las retiradas por su coste polilogarítmico ya acotado y por la uniformidad en los intervalos. Donde $F$ toca el grado solo contribuyen los $S_p$. En ellos $\omega_i d_k\ll n^{c-b}d_k=o(1)$, luego el término geométrico es $o(1)$ en media por $d-G_i(d)\le\omega_i d(d-1)/2$ y el primer momento acotado.

Fijemos una posición $x\in S_p$ y las elecciones prefijadas de la unión anterior. Sea $f=f(x)$ y, para cada posible $d_j$, realicemos en un espacio auxiliar $Y_j$ con la ley de $d_A^*(x)$ condicionada a $d^*=d_j$. Es el número de etiquetas en la parte de masa $f$, tras el condicionamiento de distinción. Su media dividida por $d_j$ es $f+o(1)$ uniformemente. Para todo polinomio de §5, incluso el de una sola raíz,
$$
 \sum_{j=0}^k\frac{\nu_j}{d_j}\,
 \mathbb E\big[r_i^{Y_j}(Y_j-1)_+P_t(Y_j)^2\big]\ \ge\ f-o(1).              \tag{21}
$$
Si $f<h^{-1/4}$ basta la no negatividad. En otro caso, antes de condicionar cada cuenta es binomial de media $d_j f\ge h^{3/4}$. Por Chebyshev la probabilidad de desviación relativa $>h^{-1/8}$ es $O(h^{-1/2})$ para cada cuenta, y sigue siendo $o(1)$ al condicionar en un suceso de probabilidad $1-o(1)$. Podemos realizar las cuentas independientemente. Excepto con probabilidad $o(1)$ todas satisfacen $Y_j=(1+o(1))fd_j$. En ese suceso son positivas y distintas, con cocientes consecutivos $(1+o(1))h$. Los coeficientes de Lagrange en los nodos $Y_j$ cumplen las mismas cotas del §6.3, uniformemente. Además $r_i^{Y_j}(Y_j-1)_+/d_j=(1+o(1))f$. Aplicando el argumento del §6.3 al polinomio de término constante uno y usando la no negatividad fuera del suceso se obtiene (21).

La misma suma sin $P_t^2$ es a lo sumo $f+o(1)$ por la media de $Y_j$. La diferencia de ambas, multiplicada por $v'e^T z_i$, acota por arriba en $o(1)$ la esperanza auxiliar del ahorro polinómico en cada posición. La concentración simultánea anterior y la aproximación por la malla dan la cota aun al maximizar los polinomios después de observar todas las filas. El cero es admisible como elección de todos los parámetros. Esto concluye la obstrucción simultánea. No se afirma que las filas construidas satisfagan las consultas de la criba en cada residuo. El contraste solo cubre las conclusiones de primer acierto, variación y ganancias especificadas.

## 7. Procedencia, comprobaciones y relevo

**Versión.** Reserva de B-195 como productor cargos_tardios, clave `632d38469f9055cf624ea4da29c7f4a90890b2aabcf5d784a3845ab938b2bf5f`. Base `3dd29c49cc958f54777b681517776e6750b3143b`. Rama `r20/cargos_tardios`, copia `9914ae3a7ffc5683e65d27f5f3e7286ca56a0815`, versiones 37/6/59. Sin remoto configurado. Al cotejar la referencia local `main` en `c75bd2cadaf44fb1982579b58c18d40711f14281`, versiones 37/6/64, seguían la reserva y las fuentes de la ficha. Las cinco huellas de esta coinciden con las calculadas.

**Créditos y lectura.** De B-163 y B-167, poisson_altos y sus revisores, se emplean la criba global y el átomo cero de la ley conjunta. La inversión por tres muestras y el cargo inicial son del orquestador en B-180. El muestreo de segmentos procede de B-79. B-170 y su revisión preceden a la elección de las funciones en los supervivientes. De primer_libre en B-185 tomo el último representante por nivel, el problema del exceso intermedio y el modelo inicial. De la revisión de segmentos y B-193 tomo los cargos ponderados y la comparación por variación. Aporto el estimador de (7), las ganancias por celdas, el criterio (6), la extensión de §5 y los contrastes de §§6.3–6.4. No se afirma prioridad bibliográfica.

Leí las pruebas de las cinco fuentes de la ficha, los dos controles de partida y los textos matemáticos de la relación siguiente. Leí ambas partes disponibles del dictamen de B-180. No está disponible el comienzo perdido de la respuesta histórica que ya señala su alcance. No uso ese fragmento ni las propuestas ajenas al alcance de las revisiones como premisas. El catálogo, los intentos y el diario se consultaron selectivamente. Los controles anteriores ajenos a la ficha se ejecutaron como contraste, sin auditar su código íntegro. Las huellas SHA-256 siguientes parten de la raíz de la copia.

~~~text
cf15caa49a1456ef12469a525ee90560ee94f75814e504b5262bbcb37d02692e  research/packets/primer_libre/informe.md
1c81aa5054744f7055b44ae65eb902cdd1284978a2a49f47a5dd0e69777b2e44  research/packets/primer_libre/alcance.md
04043b892add02b6627f76a24b04aab4ef080ad5c1178a7ce9d1f20f6f572604  research/packets/primer_libre/verificar.py
34bfe2bb3bffb2a0a06ddeec134a19a26103429af689a3a5a480eef33df3e26c  research/packets/primer_acierto/informe.md
bec1e7e588972677e70e6cb79749c020160b3e153a4f8c3b7e201c3c563355f0  research/packets/primer_acierto/alcance.md
9b7bb88a11c033e86e1136c194c4709921a2585218999be69cfa3e81a1df70fc  research/packets/primer_acierto/verificar.py
64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0  research/packets/poisson_altos/informe.md
7c93fb698e767679f5ac6887ac1b690f19baf652d9d739d578cad4d83aaf9185  research/packets/poisson_altos/alcance.md
af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9  research/packets/poisson_altos/verificar.py
39d13f2c2f8666c329417245af3b60b8658bf6dbf3c7b7fa016fbb02b97a3a3f  research/reviews/segmentos/informe.md
23234667f3496c999e5f1b6eef790448b6989e800666721ecdb5f00652c9b6e1  research/reviews/segmentos/control.py
0fc5117266fe0862b0596430d53f07bd2b716b5ac9df52c083cccf5d2a4388f9  research/reviews/variacion/dictamen.md
64bf42b937980044c686423f16a6138e43f4e95bc0e1e11f245dbc0d53fa21d4  research/reviews/variacion/alcance.md
74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812  research/packets/menus/informe.md
38c23a3d715957517bb978b49587c03fd92f840154ee9f699c09210b61dac196  research/packets/menus/verificar.py
614dcbd44412aaf79406f4daa4d32c071781cca5f2723a6d07652bd97e49e076  research/packets/omisiones2/informe.md
c4702ee5cfb8df93f5ee6b19ab85d15cda6f960db3d852e25b2350ae0e2fc011  research/packets/omisiones2/verificar.py
e09f27d311f5768bf0518aa06bb13d3a8f58bab269455a9c2fdae8bb4df7bb28  research/reviews/tapado/informe.md
3d74fc5aa511926cb4208f632bd82c3fcd92c80b703bb76a5abe2b4bc296f8c7  research/reviews/primer_acierto/dictamen.md
179bdfa54cc781fa3507c6aa2e66a12adaa600a033be1599788f4ecc59a9eec4  research/reviews/primer_acierto/inicio.md
dd6f38a31a9653478284b6f108799ff3031c447db6216d6feab2dc66d9bd9dec  research/reviews/criba_altos/informe.md
1761128d36467ac71406dad644dc08a6bd75bedeb90ba92b612a03a64b74180e  research/reviews/ley_altos/informe.md
640dff561f79dfb94ca4401564888a606f8a74fa5c0c6b66a34680f0a5479f59  research/packets/cargos_tardios/verificar.py
~~~

**Ejecuciones.** Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia ejecuté para cada uno de los siete programas de la relación estos cuatro modos, siendo `programa` la ruta correspondiente.

~~~sh
python3 -B "$programa"
python3 -B "$programa" --self-test
python3 -B -O "$programa"
python3 -B -O "$programa" --self-test
~~~

Los códigos fueron 0, 10, 0, 10. En cada pareja hubo salida idéntica con y sin optimización y sin salida de error. El control de B-79 escribe dos líneas antes de CONTROL_OK, que se comprobó en la salida completa. El de B-185 reprodujo 32 768 cortes y el de segmentos 147 456 combinaciones. SHA-256 de las salidas normales.

~~~text
78009cd2aafb5757745bca2c297cac8e60fd96c14b664b3c556c5d4c88377a0a  primer_acierto
72a8c0b2f135fc1c821b9bdcca4403f1f470c93072e93208702f4e87757ab4fd  primer_libre
fc95dacad4df632c0a69cc9f220be9d7aa6500fab0611849930960eddc4dcd27  segmentos
4daff635718e683a0b9bf4856d0401c7851cbd01546b1936a483d99c9c95df15  poisson_altos
0a6c3a544bdc86b4e232b9e7ce9c13aca4b7932ffd09c5005647332bef34e787  menus
17c41da130f257db0a869e6772a1f41e2cf2d1856d40a5b49edd67eec60b3ab8  omisiones2
d2d30d84e60a559b3fbf26b770c94018da39769709bcc020c977bae8633f2231  cargos_tardios
~~~

El [control nuevo](verificar.py) usa enteros y fracciones. Reconstituye los coeficientes por diferencias finitas, compara las medias binomiales en grados de cero a 32 y ensaya hasta tres raíces. En 23 perfiles de progresiones con $n=529$ contrasta los cargos por grupos, el telescopado y la elección de signos sobre los 32 conjuntos comunes de etiquetas. Utiliza tasas racionales de prueba, un núcleo positivo con las cotas de media de (11) y el defecto local positivo medido de (14), que fue necesario en 1 292 comparaciones. Se usa $ED$ exacto en vez de eliminar los redondeos por primo. También comprueba la interpolación de §6.3, el condicionamiento de las etiquetas y la eliminación de intersecciones repetidas en un ejemplo de conjuntos ordenados con $n=16\,384$. En este último se contrasta expresamente que las filas reparadas carecen de congruencia común en su módulo.

~~~text
CONTROL_OK centros=5 comparaciones=1518 defectos=1292 etiquetas=384 ganancias=334 intervalos=82 inversiones=693 mixtos=18 obstrucciones=20 parejas_reparadas=70 posteriores=826 razones=1989 topes=62 variaciones=736 átomos=11088
VIOLATION: media inferior al soporte d 3 t (Fraction(1, 2),) omega 1/10 media 54487/100000
~~~

La segunda salida, SHA-256 `fbf84c837e9659624ef327394af0ba44cb90f4a79276ecb1e56984a3a1ab8816`, corresponde a suprimir el recuento tres en la consulta real de (7). La media queda estrictamente por debajo de uno y falla la dominación de §3.3. Son controles finitos de signos, identidades y ejemplos. Los límites, la uniformidad, las colas probabilísticas y la construcción asintótica son pruebas escritas.

~~~sh
git diff --check
git diff --no-index --check /dev/null research/packets/cargos_tardios/informe.md
git diff --no-index --check /dev/null research/packets/cargos_tardios/verificar.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/cargos_tardios --allow-no-receipt --strict-warnings
python3 -B tools/check_public.py
~~~

El control de espacios no dio diagnósticos. Cada fichero nuevo contra el vacío devuelve 1 por diferencia. El control técnico sin recibo pasó con cero errores y cero avisos. El público indicó «1841 archivos, 344 módulos, 181 lemas y objetivos, 54 investigaciones y 4 reservas. Control local OK.» No se ejecutó Lean. Entrega de autor limitada al informe y al control, sin cambios de estado ni publicación.

**Siguiente ensayo.** En $3b<1+2a$ intentar que la congruencia de todos los puntos de una fila obligue a que una parte positiva de la medida $1_F b_i(D)$ tenga dispersión acotada en alguna partición permitida. Una prueba concreta sería ensayar las celdas por residuos módulo $m\le n^a/L^3$ y buscar una cota por abajo para la suma de los cocientes $A_U^2/B_U$ si se cumple la igualdad racional. La construcción de §6.4 exige usar el paso de las progresiones o una restricción de fuerza comparable. El exponencial general bajo (1) y la minoración de $M$ de B-193 quedan abiertos. Ofrecer todas las clases contradice (1). No se obtiene una mejora de la cota general $1/e$ ni se resuelve ninguna pregunta de Erdős.
