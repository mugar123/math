# B-296 · El signo de las visitas en los dos lados de una suma de frecuencias

Codex, producción de `cuentas_signo`, lote 168, 27 de diciembre de 2026 UTC. Base de reserva `bd092b36b7e0bd769c77025c5fabf7d979f3ad51`, copia `fb396fbd54ae66382b35e933dddb0412941fee78`, versiones 107/13/218. Clave `424495e702ac740270997fb7688c30786fbf6e0da337f273e7960af548896899`. Prueba escrita de autor y contrastes exactos, pendientes de lectura independiente.

## 1. Pregunta y avance

¿Se puede excluir para una masa recíproca fija de primos altos la coincidencia de (34)–(35) de [B-291](../pendiente_alta/informe.md) con una fila casi vacía? El primer intento fue contar las cuatro etiquetas por niveles de la energía, guardando el signo de las dos fases. La falsación buscada era un pico con **muchos sitios distintos** en una fila que pasara la misma prueba positiva. Como criterio de parada parcial pedí un ejemplo que separara las hipótesis o una reducción de primer orden que eliminara una de ellas.

**Resultados.**

* Los §§2–3 reconstruyen la prueba, localizan los niveles relevantes y muestran que, admitiendo dos pasos pequeños distintos en la consulta, se exige la alineación en una proporción tendente a uno de las frecuencias. Para los pasos originales la cuenta sigue siendo de orden al menos $n^{0{,}363}$. El §8 construye el pico buscado para el reparto exacto (8) de B-291, incluso preservando una pérdida decreciente si se disponía de ella. El ejemplo satisface (34)–(35) con los coeficientes de (8). No lo extiendo a los pesos de (13).
* Los §§4–7 dan otra prueba de signo, sin descartar ningún módulo alto. Las entradas usan las clases originales, sin repartir ni proyectar las repeticiones antes de formar sus fases. **Para una fila casi vacía, casi todo el espectro de una matriz hermítica debe estar cerca de $-s_A$.** Se permite preguntar por una fracción decreciente de las frecuencias del segundo grupo, elegida antes de los dos pasos y de la frecuencia de salida. La cota (18) en sentido inverso cobra sitios distintos incluso con grados arbitrarios. En el contraste escalar de (21) reaparecen cuatro etiquetas distintas, con parte real **negativa** en la prueba anterior al cuadrado. Cada una de las dos ecuaciones de la cuaterna solo admite un divisor primo alto. Esto usa las dos ecuaciones, sin reclamar unicidad para su diferencia.
* El §7.3 da la prueba escalar con los coeficientes sin modificar de la primera mitad de B-291, consultando solo una proporción de orden $n^{-0{,}06}$ de los modos de la segunda. El §7.4 permite elegir hasta $n^{0{,}09}$ intervalos después de ver la salida. El §9 da un criterio con una única escala fija en (26). En §9.1 bastan $O_\epsilon(\log n)$ ternas de prueba por módulo, elegidas antes de todas las clases. Se precisa qué falta para romper $1/e$. No he demostrado la exclusión para una masa fija de primos altos.

### Datos y normalizaciones

Sean $I=[1,n]\cap\mathbb Z$ y las bandas completas de primos
\[
 P=(n^u,n^v],\quad Q=(n^a,n^b],\qquad
 (u,v,a,b)=(368,369,633,634)/1000.
\]
Se corta $P$ en el exponente $(u+v)/2$. Llamo $A,B$ a las dos partes, en cualquier orden, dejando el extremo de corte en la inferior. Se toma una clase $a_p\bmod p$ por primo de $P$. Para una familia $C$ de clases, $X_p$ es el indicador de la clase, $D_C=\sum_{p\in C}X_p$, $U_C=1_{D_C>0}$, $w_C=n^{-1}\sum_I(D_C-U_C)$ y $s_C=\sum_{p\in C}1/p$. En $Q$ se puede elegir después una clase $b_q$ por primo. Para $q\in Q$ y $z\in\mathbb F_q$ pongo
\[
 K=n/q,\qquad T_q f(z)=K^{-1}\sum_{x\equiv z\bmod q} f(x),
 \qquad L_C(z)=T_q(1_I U_C)(z).
\]
La última función cuenta la unión de $C$ antes de cualquier reparto. Si se usa un reparto se indicará expresamente. $K$ es real. El representante cero inicia la fila de $I$ en $q$. Por $pq>n$ hay a lo sumo un sitio de cada clase $p$ en la fila. El número de sitios totales de esta es $K+O(1)$. Un módulo pesa $1/q$. El símbolo $e(t)$ denota $\exp(2\pi i t)$, $e_q(t)=e(t/q)$ y la barra en un entero es el inverso en el módulo indicado. Para funciones en $\mathbb F_q$ uso media en la variable espacial y suma en frecuencia, con $\widehat f(l)=q^{-1}\sum_y f(y)e_q(-ly)$.

Las masas de bandas fijas $(n^\xi,n^\zeta]$ tienden a $\log(\zeta/\xi)$. En efecto, el producto de los primos en $(m,2m]$ divide $\binom{2m}m\le4^m$. Sumando en potencias de dos da $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ da $\pi(x)\ll x/\log x$. En la expansión de $\log(\lfloor x\rfloor!)$ por potencias primas, sustituir $\lfloor x/p\rfloor$ por $x/p$ cuesta $O(x)$, y las potencias de orden mayor cuestan $O(x\sum_{d\ge2}\log d/(d(d-1)))=O(x)$. Comparar con la integral de $\log$ da $\sum_{p\le x}(\log p)/p=\log x+O(1)$, y sumación parcial prueba la fórmula. En particular para $n$ grande $s_P<0{,}003$ y $s_A,s_B>\eta=0{,}001$.

## 2. Qué exige exactamente el antecedente

Doy el cálculo necesario para usar [B-291, §§3, 4 y 10](../pendiente_alta/informe.md). Para cualquier señal $g$ acotada en $I$ y con cola exterior de norma de suma $O(n^{-12})$, fijada antes de recorrer los módulos, se tiene
\[
 \sum_{q\in Q}\sum_{l=1}^{q-1}
 \left|n^{-1}\sum_x g(x)e(-xl/q)\right|^2\ll n^{2b-1}.                 \tag{1}
\]
En general, para $N$ enteros consecutivos y frecuencias separadas por $\Delta$ en el círculo, la suma de cuadrados de las muestras de $\sum_x c_x e(x\theta)$ es a lo sumo $(\Delta^{-1}+4\pi N)\sum_x|c_x|^2$. Trasladando los enteros a $[1,N]$, en el arco de longitud $\Delta$ de cada muestra se acota el cuadrado por su media más la integral de $2|f'||f|$, con $f$ la suma. Los arcos tienen interiores disjuntos, y se aplican Parseval y Cauchy. La misma cota para la norma al cuadrado vale para la adjunta por dualidad. En (1) las fracciones reducidas se separan por $n^{-2b}$ y la cola es despreciable. Salvo masa recíproca $O(n^{-0{,}002})$ la suma interior es $\le n^{-0{,}363}$.

**Reparto exacto.** Repartir una vez los sitios de $U_P$ entre etiquetas que los visitan en conjuntos disjuntos $Y_p$. Para $C=A,B$ sean $Y_C=\bigcup_{p\in C}Y_p$, $\rho_C=|Y_C|/n$, $V_C=T_q1_{Y_C}$. Con $J_0=\{l:|l|_q\le q/(2n^u)\}$ y $\Pi$ retención de esas frecuencias, se toma $f_p=(1-\Pi)T_q1_{Y_p}$, $F_C=\sum_{p\in C}f_p$. Aquí $|l|_q$ es la distancia al cero en representantes centrados. Por (1) y Cauchy se obtiene para todos los $z$ en los módulos retenidos
\[
 \nu_C:=\mathbb E_y |F_C(y)|^2\le n^{-0{,}363},\qquad
 F_C(z)=V_C(z)-\rho_C+O(n^{-0{,}0485}).                              \tag{2}
\]
En efecto, la parte no constante retirada cuesta $O((n^{b-u}n^{-0{,}363})^{1/2})$. Por suma geométrica, el núcleo de $\Pi$ tiene módulo $\le q$ en cero y $\le q/(2|y|_q)$ fuera, de modo que su media absoluta es $O(\log n)$. Antes del corte cada sumando es $\le1/K$ y su suma es $\le1+1/K$. Por ello
\[
 \sup_y\sum_{p\in P}|f_p(y)|^2\ll (\log n)^2/K.                       \tag{3}
\]
Además $|\rho_C-s_C|\le w_P+O(n^{v-1})$. Fuera de $J_0$ se escribe $lp=kq+h$, $|h|<q/2$, $1\le k<p$, $p\nmid h$, y
\[
 \widehat f_p(l)=p^{-1}e_p(h a_p\bar q)\,\frac pn
                   \sum_{x\in Y_p}e(-hx/(pq)).
\]
En efecto $lp/q$ se separa de $0,p$ en más de $1/2$ y $-k\equiv h\bar q\bmod p$.

**Versión proyectada.** Aquí se presupone $w_P=o(1)$. Recuerdo por qué el signo de esta otra versión solo proporciona una de las desigualdades. En la notación de B-291, $Z$ es la convolución en los enteros de un intervalo central $[\lceil n^{0{,}995}\rceil,n-\lceil n^{0{,}995}\rceil]$ con la sucesión de masa uno proporcional a $\operatorname{sinc}(x/n^{0{,}985})^{1600}$, donde $\operatorname{sinc}(t)=\sin(\pi t)/(\pi t)$, continuada por uno. Se tiene $0\le Z\le1$, $\sum Z/n=1-o(1)$, $\sum_{x\notin I} Z(x)\ll n^{-14}$ y radio de Fourier $\le n^{-0{,}98}$. Para la cola, el normalizador es de orden $n^{0{,}985}$ por el intervalo central de la sinc y la cota $\min(1,1/|t|)$, y la cola total está acotada por $O(n(n^{-0{,}01})^{1599})$. Para el radio se convolucionan en el círculo 1600 densidades uniformes de anchura $n^{-0{,}985}$ centradas en cero. Sus coeficientes son las potencias de la sinc, el radio es $\le800 n^{-0{,}985}$ y se recupera la convolución continua por la serie absolutamente convergente. La unicidad se sigue, por ejemplo, de las medias de Fejér, cuyos núcleos $d^{-1}|\sum_{j<d}e(jt)|^2$ para $0\le j<d$ tienen masa uno y masa $O_\delta(1/d)$ fuera de $\|t\|<\delta$.

Sea $E_p=(I\cap\{X_p=1\})\setminus Y_p$, $\tau=\max(1/\log n,\sqrt{w_P})$, $d=\lceil \tau n/p\rceil$ y $v_x=(e(jx/n))_{0\le j<d}/\sqrt d$. Si $R_p(x)$ es el cuadrado de la norma de la proyección de $v_x$ sobre el espacio generado por los $v_y$, $y\in E_p$, es uno en $E_p$, está en $[0,1]$ y tiene media sobre $I$ a lo sumo $|E_p|/d$. En efecto $\mathbb E_I v_x v_x^*=\mathrm{Id}/d$ y basta tomar traza contra la proyección. Para $W_p=Z(1-R_p)$ y $f_p=T_q((X_p-1/p)W_p)$ se tiene
\[
 \sum_p X_pW_p\le U_P\ \text{en }I,\qquad
 \sum_p\frac{1-n^{-1}\sum W_p}{p}
 \le s_P(1-n^{-1}\sum Z)+w_P/\tau+O(n^{-15})=o(1).
\]
La transformada de $W_p$ tiene radio $\le n^{-0{,}98}+\tau/p=o(1/p)$ uniformemente, pues $R_p$ solo tiene modos $j/n$, $|j|<d$. Al expandir $X_p-1/p$, solo puede contribuir un $1\le k<p$ en cada $l$, con $h=lp-kq=o(q)$, y
\[
 \widehat f_p(l)=p^{-1}e_p(h a_p\bar q)\,
                 n^{-1}\sum_x W_p(x)e(-hx/(pq)).
\]
La frecuencia cero no aparece. Por (1) para $\sum_{p\in C}(X_p-1/p)W_p$ y $\sum_{p\in C}W_p/p$, y Cauchy en los $O(n^{b-u})$ modos de la segunda señal, se obtiene
\[
 \nu_C\le n^{-0{,}363},\qquad
 -s_C-o(1)\le F_C(z)\le V_C(z)-s_C+o(1).                              \tag{4}
\]
Las dos señales son acotadas en $I$, con cola $O(n^{v-14})$. Cada $f_p$ tiene módulo $\le 2/K$ y la suma de módulos es $\le3$ para $n$ grande. En (3) se puede usar $6/K$. Las dos mitades están fijadas de antemano y basta la unión finita de las excepciones. No se usa simultaneidad sobre todas las permutaciones de las etiquetas.

### Los niveles y las cuatro etiquetas

Para $d=f=1$ se toman los $d_{pr}(j),M_j,E_j,N_j$ de B-291 §10. Para evitar confundir un paso con una etiqueta, en lo sucesivo llamo $d,f$ a los dos pasos y $D_{pr,j}$ a una contribución. La definición siguiente para $d=f=1$ incorpora ya el giro $e_q(jz)$ en $M_j$ y no cambia $E_j,N_j$.
\[
\begin{split}
 D_{pr,j}&=\sum_{dl+fm=j}\widehat f_p(l)e_q(lz)\widehat f_r(m)e_q(mz),
 & M_j&=\sum_{p\in A,r\in B}D_{pr,j},\\
 E_j&=\sum_{p,r}|D_{pr,j}|^2,
 & N_j&=|M_j|^2-\sum_p|\sum_rD_{pr,j}|^2-\sum_r|\sum_pD_{pr,j}|^2+E_j .
\end{split}                                                           \tag{5}
\]
Allí y en adelante la ecuación de frecuencias se toma en $\mathbb F_q$. Por inclusión y exclusión $N_j$ retiene precisamente $p\ne p',r\ne r'$. Son cuatro etiquetas distintas. Cambiar cada etiqueta por un signo independiente da esperanza de la energía igual a $E_j$, por ortogonalidad de los signos, sin dar una cota para $N_j$.

Para cualesquiera pasos no nulos, $D_{pr,j}$ es el coeficiente $j$ de $f_p(z+dt)f_r(z+ft)$. Cauchy, Parseval y (3) dan, con $C_0=6$ en (4) y $C_0=O(\log^2 n)$ en (2),
\[
 \sum_j M_j=F_A(z)F_B(z),\quad |M_j|\le\sqrt{\nu_A\nu_B},\quad
 \sum_j E_j\le C_0^2/K^2,\quad
 q\sum_j|N_j-|M_j|^2|\le q(C_0(\nu_A+\nu_B)/K+C_0^2/K^2)=o(1).
                                                                         \tag{6}
\]
Por ejemplo la primera resta en (5), sumada en $j$, es la media en $t$ de $|F_B(z+ft)|^2\sum_p|f_p(z+dt)|^2$.

Mi primer recuento reduce los niveles posibles sin dar la cota suficiente sugerida en B-291. Los $E_j>n^{-1{,}09}$ cuestan en $\sum|M_j|$ a lo sumo $n^{-0{,}363+1{,}09}C_0^2/K^2=o(1)$. Los $E_j<n^{-2{,}01}$ cuestan $\le qn^{v-1{,}005}=o(1)$ por $|M_j|\le n^v\sqrt{E_j}$. Los $N_j<|M_j|^2/2$ cuestan $o(1)$ por Cauchy y (6). Si $F_A(z)F_B(z)\ge\eta^2-o(1)$, los $j$ donde
\[
 \operatorname{Re} M_j\le(\eta^2/24)n^{0{,}049}\sqrt{E_j}
\]
aportan como máximo $(\eta^2/24)n^{0{,}049}\sqrt q\,C_0/K$, a lo sumo $\eta^2/4$ en (4) pues $0{,}049+b/2=1-b$. En (2) basta tomar $q\le n^b/\log^{10}n$, perdiendo masa recíproca $o(1)$ por la fórmula de primos del §1, o directamente $q\le n^{0{,}6335}$ para el ejemplo. Por el máximo de (6) quedan $\ge(\eta^2/2)n^{0{,}363}$ frecuencias con
\[
 n^{-2{,}01}\le E_j\le n^{-1{,}09},\quad
 \operatorname{Re} M_j>(\eta^2/24)n^{0{,}049}\sqrt{E_j},\qquad
 N_j>(\eta^4/1152)n^{0{,}098}E_j.                                    \tag{7}
\]
En alguna franja diádica quedan $\gg n^{0{,}363}/\log n$. No se deduce el signo de cada factor del signo del producto. El §8 exhibe los dos factores positivos en (2).

## 3. Separar el centro de los demás sitios por dos pasos

Sea $\mathcal D_q$ el conjunto de $1\le d,f\le\lfloor\sqrt q\rfloor$ coprimos. Hay $\gg q$ parejas, pues la proporción descartada es a lo sumo $\sum_{j\ge2}j^{-2}<1$. Las razones $f/d$ son distintas en $\mathbb F_q$ porque ambos productos cruzados son menores que $q$. Normalizo por el cardinal de $\mathcal D_q$ y por $q$ al promediar en $(d,f,j)$.

Si $X(y)$ toma valores en un espacio de Hilbert y $G$ es escalar, sea $M_j$ el coeficiente de Fourier en $t$ de $X(z+dt)G(ft)$. Entonces
\[
 \mathbb E_{d,f,j}\|q M_j-X(z)G(0)\|^2
 \le \frac{\sum_{y\ne z}\|X(y)\|^2\sum_{t\ne0}|G(t)|^2}{|\mathcal D_q|}.
                                                                         \tag{8}
\]
En efecto Parseval en $j$ da la suma de $\|X(z+dt)\|^2|G(ft)|^2$ sobre $t\ne0$, sin factor adicional. Los pares $(z+dt,ft)$ no se repiten al recorrer las ternas consideradas, pues recuperan $f/d$ y luego $t$. El mismo argumento funciona para cualquier conjunto previo de razones distintas cambiando el denominador.

Para (5) se usa $X=F_A$, $G(t)=F_B(z+t)$. El error cuadrático es $O(q\nu_A\nu_B)=O(n^{-0{,}092})$. Por (6) y Markov, para (4) y (2) con $q\le n^b/\log^{10}n$, salvo proporción $o(1)$ de las ternas, se tiene
\[
 q M_j=F_A(z)F_B(z)+o(1),\quad q^2N_j=|F_A(z)F_B(z)|^2+o(1),
 \qquad q^2 E_j=o(n^{-0{,}098}).                                     \tag{9}
\]
Para la última cota, $q\sum E_j\le q C_0^2/K^2\ll n^{-0{,}098}\log^{-26}n$. Si el producto supera $\eta^2-o(1)$, (7) sigue para esa proporción $1-o(1)$, usando $E_j\ge |M_j|^2n^{-2v}$ para el extremo inferior. La conclusión es uniforme en $z$ en el sentido de que el coste de las excepciones es uniforme. Las ternas descartadas pueden depender de $z$.

Para ver directamente el signo en estos mismos coeficientes se puede sumar al segundo factor $2s_B1_{t=0}$. En frecuencia añade $2s_B/q$ en todos los modos, y la salida de $qM_j$ cambia exactamente en $2s_B F_A(z)$. Es una identidad que necesita todavía conocer la suma lineal completa. En lo que sigue la entrada auxiliar usa solo una fracción decreciente de los modos. También se elimina la dependencia de los coeficientes de $A$ en un reparto arbitrario de los sitios repetidos.

## 4. Una matriz con las fases de las clases, antes de elegir la fila

Las hipótesis de esta sección son solo las del §1. **No se pide pérdida pequeña.** Sea $\kappa\to0$, $\kappa\ge1/\log n$. Para cada $q$ tomo $k=\lfloor\kappa K\rfloor$ y escribo
\[
 v_x=(e(i x/n))_{0\le i<k},\quad
 \|T\|_{\rm F}^2=\operatorname{tr}(T^*T),\quad
 \|T\|_*=\|T\|_{\rm F}/\sqrt k .
\]
Los vectores de este apartado tienen norma $\sqrt{k}$. Uso la siguiente ventana de soporte **dentro** de $I$. Con $H=\lfloor n^{0{,}8}\rfloor$, $m_0=128H$ y $V$ la probabilidad uniforme en los enteros $[-H,H]$, sea
\[
 Z=1_{[1+m_0,n-m_0]\cap\mathbb Z}*V^{*128},\qquad
 \mathcal Z(\xi)=n^{-1}\sum_x Z(x)e(-x\xi).
\]
La convolución usa suma. $0\le Z\le1$, y $Z=1$ salvo $O(H)$ sitios de los dos extremos de $I$. Por dos sumas geométricas
\[
 |\mathcal Z(\xi)|\le \min(1,C/(n\|\xi\|))
               \min(1,C/(H\|\xi\|))^{128},                            \tag{10}
\]
tomando uno en cero. En particular para $\|\xi\|>n^{-0{,}75}$ el coste por coeficiente es $O(n^{-6{,}4})$.

Defino las matrices espaciales
\[
 R_A(y)=T_q(D_A Z v_xv_x^*)(y),\qquad M(y)=T_q(Zv_xv_x^*)(y).
\]
En estas expresiones $T_q$ se aplica en $x$ entrada por entrada. Para la etiqueta $p$ quiero $T_q((X_p-1/p)Zv_xv_x^*)$. Uso su expansión recortada siguiente. Para las coordenadas $0\le i,i'<k$, pongo $w=i-i'$ y
\[
 C_p(l)_{ii'}=\frac1p e_p(h a_p\bar q)
       \mathcal Z\left(\frac h{pq}-\frac wn\right),
 \quad h=lp-cq,\quad 1\le c<p,\qquad
 \left|\frac h{pq}-\frac wn\right|\le n^{-0{,}75}.                    \tag{11}
\]
Si no hay tal $c$, la entrada es cero. Se usa $0\le l<q$. Llamo $X_p^{\,\circ}(y)$ a la síntesis de $C_p$ en $y$ y $X(y)=\sum_{p\in A}X_p^{\,\circ}(y)$. Las letras $X_p$ sin círculo siguen siendo los indicadores.

**Comprobación de (11).** La expansión sin recortar es la suma sobre $1\le c<p$ de $e_p(-c a_p)\mathcal Z(l/q-c/p-w/n)/p$. Como $|w|/n\le\kappa/q$ y $n^{-0{,}75}=o(1/q)$, no hay proximidad por el otro lado del círculo a un $c/p$ en los extremos. Solo hay un posible $c$ y $-c\equiv h\bar q\bmod p$. Se cumple $0<|h|\le p(\kappa+q n^{-0{,}75})<p/2$ y $p\nmid h$. De (10), el error por entrada de cada etiqueta tras sintetizar es $\ll q n^{-6{,}4}$, uniforme en $y$. Por tanto
\[
 \sup_y\|X(y)-R_A(y)+s_A M(y)\|_*\ll k q n^{v-6{,}4}=o(1).             \tag{12}
\]
Se ha usado la cota más holgada $k$ por el máximo de las entradas. El mismo error dominante sirve para la norma de operador. Los signos de (11) y de la traslación se pueden seguir en la identidad
\[
 e_p(h a_p\bar q)e_q(lz)
       =e(h a_p/(pq))e_q(h(z-a_p)\bar p),
\]
deducida de $p\bar p+q\bar q\equiv1\bmod pq$. La elección de representantes en las dos fases de la derecha debe ser coherente.

**Energía.** Para cada $l,w$ aparece a lo sumo un $p$ en (11). En efecto las fracciones reducidas $c/p$ distan entre sí al menos $n^{-2v}>2n^{-0{,}75}$ para $n$ grande. Para un $p,w$ fijos los enteros $h$ son distintos al variar $l$ e introducen un mayorante cuadrático
\[
 \sum_l |C_p(l)_{ii'}|^2
 \ll p^{-2}\sum_{h\in\mathbb Z}
       \min\left(1,\frac{pq/n}{|h-wpq/n|}\right)^2
 \ll \frac{1}{pK}.
\]
En la última cuenta se separa el intervalo central de radio $pq/n>1$ y se suman los inversos de los cuadrados fuera. En consecuencia
\[
             \mathbb E_y\|X(y)\|_*^2\ll k/K\le\kappa.                  \tag{13}
\]
El recorte no descarta una zona del espacio de las filas y no se toma media en $q$.

**Media y sitios ocupados.** Para la matriz $M$ solo actúa $c=0$ y el modo $l=0$ da $M_0=n^{-1}\sum_x Z(x)v_xv_x^*$. Para $l\ne0$, $\|l/q-w/n\|\ge(1-\kappa)/q>n^{-0{,}75}$, de modo que $\|M(y)-M_0\|_{\rm op}\ll kq n^{-6{,}4}$. Por ortogonalidad en $I$, $0\preceq M_0\preceq \mathrm{Id}$ y $\operatorname{tr}(\mathrm{Id}-M_0)/k=O(H/n)$. Esto implica $\|M(y)-\mathrm{Id}\|_*=o(1)$ uniformemente, sin requerir que toda la diferencia tienda a cero en norma de operador.

En particular, con $Y(y)=T_q(U_A Z v_xv_x^*)(y)$ se tiene
\[
\begin{gathered}
 0\preceq Y(y)\preceq R_A(y),\qquad
 0\preceq Y(y)\preceq M(y)\preceq(1+o(1))\mathrm{Id},\\
 \operatorname{tr}Y(y)/k=L_A(y)+O(H/n+1/K),\qquad
 \operatorname{rango}R_A(y)\le K L_A(y).
\end{gathered}                                                         \tag{14}
\]
El coste de borde en la traza cuenta $O(1+H/q)$ posiciones de la fila. Cada sitio ocupado da una matriz de rango uno incluso si lo visitan todos los primos. Aquí se distingue la concentración de incidencias del número real de visitas.

## 5. La segunda mitad y las frecuencias que se leen

Sea $H_1=n^{0{,}65}$, $L_r=\lfloor rq/H_1\rfloor$ para $r\in B$, y
\[
 T_r(m)=\frac{(1-|h'|/L_r)_+}{rL_r}1_{h'\ne0},\qquad
 h'\equiv mr\bmod q,\quad |h'|<q/2 .
\]
Para $n$ grande $1\ll n^{u+a-0{,}65}\ll L_r\le r n^{-0{,}016}<r/2$. Es un triángulo sin su modo central. Necesitaré el control uniforme siguiente de $T(m)=\sum_{r\in B} T_r(m)$,
\[
           q\sum_m |T(m)-s_B/q|^2\ll n^{-0{,}068}.                   \tag{15}
\]

Para probarlo, la síntesis del triángulo, añadiendo primero el modo central y quitándolo después, vale
\[
 \sum_m T_r(m)e_q(mt)
    =\frac{1}{rL_r^2}\left|\sum_{j=0}^{L_r-1}e_q(j\bar r t)\right|^2
       -\frac1{rL_r}.
\]
En $t=0$ se obtiene $1/r-1/(rL_r)$. Las constantes sustraídas suman $\ll n^{0{,}65-a-u}$. Para $t\ne0$ tómese el representante $x$ centrado de $t\bar r$. El primer término es
$\ll r^{-1}(1+|rx/H_1|^2)^{-1}$ por suma geométrica. Cada $y=rx$ es no nulo, congruente con $t$ módulo $q$, y tiene a lo sumo dos divisores primos de $B$, pues $|y|\le n^{v+b}<n^{3u}$. Por comparación con la integral a ambos lados de cero, la suma sobre $r$ es $\ll n^{-u}(1+H_1/q)$. Así la síntesis de $T-s_B/q$ en todos los $t$ es $O(n^{-0{,}351})$. Parseval da (15), ya que $b-2\cdot0{,}351=-0{,}068$.

Fijado $q,z$, elijo **antes de consultar los pasos y la frecuencia de salida** un conjunto $\Omega\subset\mathbb F_q$ de tamaño entre $\alpha q$ y $2\alpha q$, donde $\alpha=\sqrt\kappa$. También admitiré $\alpha=n^{-0{,}06}$ en §7.3. Esta vez $\Omega$ son los modos que se usan. Puede depender de todas las clases, de $q$ y de $z$, o se puede fijar una vez por módulo sin conocer $z$.

Para $m\in\Omega$ considero los términos con $T_r(m)>0$ y las fases de las clases genuinas. Tanto $a_r$ como $z$ son los mismos que en la consulta original. Escribo
\[
                 \xi_{r,m}=e_r(h'a_r\bar q)e_q(mz).
\]
Los coeficientes $T_r(m)\xi_{r,m}$ provienen de una ventana común a todas las filas de cada $r$. En efecto sea $c_r=L_r/(qr)$ y sea $W_r(x)=n c_r\operatorname{sinc}(c_r x)^2$. Su transformada normalizada es $(1-\|\xi\|/c_r)_+$, por convolución de dos intervalos y la justificación de series del §2. La transformada en $t$ de $T_q((X_r-1/r)W_r)(z+t)/L_r$ es $T_r(m)\xi_{r,m}$ por la expansión de (11) sin recorte. Aquí $c_r<1/(2q)$, $|h'|<L_r<r/2$ y el modo cero se excluye.

Parto el círculo en cuatro sectores semiabiertos de ángulo $\pi/2$, empezando en el argumento cero. Retengo el de mayor masa $\sum T_r(m)$, con desempate por el primero. Es una selección determinista por el signo y argumento de las fases antes de los pasos. Pongo
\[
 B_{r,z}(m)=1_{\Omega}(m)1_{\{\xi_{r,m}\ \text{en el sector}\}}T_r(m)\xi_{r,m},
 \quad G_r(t)=\sum_m B_{r,z}(m)e_q(mt),\quad G=\sum_{r\in B}G_r .
\]
Para $g=G(0)$, que puede ser complejo, se tiene
\[
 |g|\asymp\alpha,\qquad \sum_t |G(t)|^2\ll\alpha,\qquad
 \sum_{r,t}|G_r(t)|^2\ll n^{-0{,}085},\qquad
                 \sum_r |G_r(0)|^2\ll n^{-u}.                         \tag{16}
\]
En efecto, por (15) y Cauchy, $\sum_{\Omega}T(m)=s_B|\Omega|/q+O(\sqrt\alpha\,n^{-0{,}034})$ y $q\sum_{\Omega}T(m)^2\ll\alpha+n^{-0{,}068}$. Se usa $n^{-0{,}068}=o(\alpha)$ en ambos casos. El sector conserva al menos una cuarta parte del peso y la proyección sobre su bisectriz conserva al menos $1/\sqrt2$ de ese peso. El módulo de la suma de coeficientes retenidos en cada $m$ no supera $T(m)$. Parseval da la segunda estimación y para la tercera da $\ll q\sum_r1/(r^2 L_r)\ll n^{b+0{,}65-a-2u}$. Para la última se usa $\sum_m T_r(m)\le1/r$ y $\sum_r1/r^2\le n^{-u}s_B$.

## 6. La prueba de signo y su inversa

En las mismas dos mitades $A,B$, para $(d,f)\in\mathcal D_q$ y $j\in\mathbb F_q$ formo
\[
 \mathcal D_{pr,j}=\sum_{dl+fm=j}C_p(l)e_q(lz) B_{r,z}(m),\qquad
 \mathcal H_{d,f,j}(z)=\operatorname{Herm}\left(
             \frac qg\sum_{p\in A,r\in B}\mathcal D_{pr,j}\right),
 \quad \operatorname{Herm} T=(T+T^*)/2.                              \tag{17}
\]
Las matrices de la primera entrada tienen tamaño $k$ y no usan $z$ antes del giro. Todos los modos en (11) se calculan con los $a_p$ verdaderos. El signo se normaliza dividiendo por la misma suma compleja $g\ne0$ en todos los ensayos.

**Proposición.** Para cada $q,z,\Omega$ y cualquier elección inferior, salvo proporción $o(1)$ de las ternas $(d,f,j)$, simultáneamente para cada umbral fijo $\lambda>0$ se cumple
\[
 \boxed{\quad L_A(z)-\lambda-o(1)
 \ \le\ \frac{1}{k}\#\{\text{autovalores de }\mathcal H_{d,f,j}(z)
                           >-s_A+\lambda\}
 \ \le\ \frac{K L_A(z)}k+o_\lambda(1).\quad}                           \tag{18}
\]
Los autovalores se cuentan con multiplicidad. La cota del tamaño excepcional es uniforme, y el conjunto excepcional se puede tomar independiente de $\lambda$. Los pasos y el modo de salida se promedian con sus medidas uniformes, sin ningún sorteo de signos de las etiquetas. En particular si $L_A(z)=o(\kappa)$, todos salvo $o(k)$ autovalores están en $-s_A+o(1)$ para casi todas las ternas. Si $L_A(z)\ge\delta>0$ una proporción al menos $\delta/2-o(1)$ excede $-s_A+\delta/2$. La última conclusión detecta también los picos en que se ocupan muchos sitios distintos.

**Prueba.** La suma en (17) antes de normalizar es el coeficiente $j$ de $X(z+dt)G(ft)$. Aplicando (8) con la norma $\|\cdot\|_*$, (13) y (16), el error cuadrático medio entre $q\sum\mathcal D_{pr,j}/g$ y $X(z)$ es
\[
 O\left(\frac{q\kappa\,\alpha}{|\mathcal D_q|\alpha^2}\right)
                 =O(\kappa/\alpha)=o(1).
\]
Se puede exigir error en norma $\le(\kappa/\alpha)^{1/4}$, salvo proporción $O((\kappa/\alpha)^{1/2})$. Por (12), (14) y la contracción de la parte hermítica,
\[
 T=s_A\mathrm{Id}+\mathcal H_{d,f,j}(z)=R_A(z)+E,\qquad \|E\|_*=o(1).
                                                                         \tag{19}
\]
El subespacio espectral de $T$ con $|\lambda_i|>\lambda$ tiene dimensión a lo sumo $\operatorname{rango}R_A+\|E\|_{\rm F}^2/\lambda^2$. En efecto su intersección con el núcleo de $R_A$ tiene codimensión en él a lo sumo $\operatorname{rango} R_A$, y cada vector unitario de una base ortonormal de la intersección tiene imagen por $E$ de norma al menos $\lambda$. Esto da la cota derecha y la conclusión bilateral, tomando si hace falta $\lambda=\sqrt{\|E\|_*}+1/\log n$.

Para la cota izquierda sea $P_+$ la proyección sobre los autovectores de $T$ con autovalor $>\lambda$. En su imagen la traza de $Y(z)$ es $\le(1+o(1))\operatorname{rango} P_+$. En el complemento es a lo sumo la de $R_A$, luego $\le k\lambda+k\|E\|_*$ por Cauchy en la traza. Se concluye por (14). Esta estimación no pide una cota superior para $D_A(z+jq)$ en los sitios de grado alto.

### 6.1. Una sola escala fija basta para un margen

También se puede fijar una constante $\kappa$ pequeña sin conocer la tasa de $w$. Para $1/\log n\le\kappa\le1/16$ y $\alpha=\sqrt\kappa$, defino $h_{A,q,z,\Omega}(\lambda)$ como la esperanza uniforme en $(d,f,j)$ del cociente de autovalores en (18). Para todo $\lambda>0$ fijo se tiene
\[
 L_A(z)-\lambda-8\kappa^{1/4}-o(1)
 \ \le\ h_{A,q,z,\Omega}(\lambda)
 \ \le\ \frac{K L_A(z)}k+\frac{60\sqrt\kappa+o(1)}{\lambda^2}.          \tag{19a}
\]
En particular, no hay que exigir una cota sobre todas las escalas a la vez.

En efecto las estimaciones de recorte y separación siguen siendo uniformes en ese intervalo. En (10) se puede tomar $C=1/2$ en el primer mínimo por la suma geométrica. Para $R=pq/n>1$ hay a lo sumo $3R$ enteros $h$ con $|h-wR|\le R$. Para los de distancia entre $2^j R$ y $2^{j+1}R$, $j\ge0$, el coste en la suma cuadrática antes de dividir por $p^2$ es a lo sumo $5\cdot2^jR\cdot2^{-2j-2}$. La suma, incluida la parte central, es $\le6R$, luego (13) vale con $6s_A\kappa$. También $|\mathcal D_q|\ge q/5$ para $n$ grande, por $\sum_{j\ge2}j^{-2}\le1/4+1/2$. En (16) se pueden usar $|g|\ge s_B\alpha/(8\sqrt2)$ y $\sum_t|G(t)|^2\le5\alpha s_B^2$ por (15), usando $|\Omega|\le2\alpha q$ y $(x+y)^2\le2x^2+2y^2$. Así (8) da error cuadrático a lo sumo
\[
           5\cdot6s_A\kappa\cdot 5\alpha s_B^2
                      \frac{128}{s_B^2\alpha^2}\le57{,}6\sqrt\kappa .
\]
Al sumar las diferencias deterministas de norma $o(1)$ de §4 y tomar parte hermítica se obtiene $\mathbb E\|E\|_*^2\le60\sqrt\kappa+o(1)$ en (19). Las dos desigualdades de traza y rango de §6 dan (19a) por Cauchy.

## 7. Cuatro etiquetas, niveles y divisibilidad de los términos

### 7.1. Contraste escalar con signo opuesto al de (7)

Supongo ahora $L_A(z)=o(\kappa)$. Sea $P_0$ la proyección sobre el complemento del espacio generado por los $v_x$ con $x\in I$, $x\equiv z\bmod q$, $U_A(x)=1$. Tiene rango $k-o(k)$ por el número de sitios. Se escoge antes de los pasos y del modo de salida. Aplico (5) con entradas escalares
\[
        D_{pr,j}=\frac1{gk}\operatorname{tr}(P_0\mathcal D_{pr,j}),
 \qquad X_p'(y)=k^{-1}\operatorname{tr}(P_0 X_p^{\,\circ}(y)),
 \qquad X'=\sum_{p\in A} X_p'.
\]
Es decir, el producto en $t$ es $X_p'(z+dt)G_r(ft)/g$. Esta proyección es solo para leer el contraste escalar. La prueba de autovalores (18) no la necesita.

Por (12)–(14), $X'(z)=-s_A+o(1)$, $\mathbb E_y|X'(y)|^2\ll\kappa$. El recorte de (11) cuesta $\ll kq n^{-6{,}4}$ por etiqueta en esta traza. Antes de recortar se usa $0\le v_x^*P_0 v_x/k\le1$ y una sola visita de cada primo en toda la fila. Por tanto
\[
 \sup_y |X_p'(y)|\ll1/K,\qquad
 \sup_y\sum_{p\in A}|X_p'(y)|^2\ll n^v/K^2\le n^{-0{,}363}.           \tag{20}
\]
Por (8) para $X',G/g$ se obtiene $qM_j=-s_A+o(1)$ salvo proporción $o(1)$ de las ternas. Afirmo que, simultáneamente con esa conclusión, se puede exigir
\[
 \boxed{\quad q^2N_j=s_A^2+o(1),\qquad
 \frac{s_A^2}{4}\,n^{-2v}\le q^2E_j\le n^{-0{,}44},\qquad
      \operatorname{Re}(q M_j)=-s_A+o(1).\quad}                       \tag{21}
\]
En particular, se reconoce el signo antes de pedir el exceso de tamaño. Para cualquier par de pasos salvo una proporción $o(1)$, al menos $(1-o(1))q$ modos cumplen (21), por Markov en las fracciones de fallo. Dentro de ese conjunto, alguna franja diádica de $E_j$ contiene $\gg q/\log n$ de los modos.

Para demostrar (21), Parseval, (20) y (16) dan, incluso a pasos fijos,
\[
 \mathbb E_j q^2 E_j
   =g^{-2}\sum_t\sum_p|X_p'(z+dt)|^2\sum_r|G_r(ft)|^2
   \ll \alpha^{-2}n^{-0{,}448}.
\]
Análogamente la primera resta en (5), con $q^2$ y la media en $j$, cuesta $\ll\alpha^{-1}n^{-0{,}363}$. Para la segunda, en $t=0$ el coste es $\ll\alpha^{-2}n^{-u}$, y al promediar en los pasos el resto es $\ll\alpha^{-2}\kappa n^{-0{,}085}$ por la inyección de (8). Como $\alpha^{-2}\le\log n$, Markov prueba que ambas restas son $o(1)$ para casi todas las ternas y que $q^2E_j\le n^{-0{,}44}$ allí salvo un coste $o(1)$. Cauchy con $|A||B|\le n^{2v}$ da la cota inferior. Ninguna de las cuentas supone independencia entre las fases.

### 7.2. Un solo divisor alto en cada ecuación

Para cada $j$ elijo $1\le c_0\le\lfloor n^{0{,}11}\rfloor$ y $J\equiv c_0j\bmod q$ con $|J|\ll n^{b-0{,}11}$. Basta agrupar $0,j,\ldots,\lfloor n^{0{,}11}\rfloor j$ en $\lfloor n^{0{,}11}\rfloor$ arcos iguales y restar dos que caen juntos. Para $j=0$ se admite $c_0=1,J=0$.

En cada sumando de (17), o tras tomar la traza, con $h$ de (11) y $h'$ del §5, se tiene
\[
 dl+fm=j\bmod q\quad\Longleftrightarrow\quad
 q\mid N=c_0 d h r+c_0 f h' p-Jpr,\qquad \gcd(N,pr)=1.                 \tag{22}
\]
La equivalencia usa $l=h\bar p$, $m=h'\bar r$ en el cuerpo. Módulo $p$ queda $c_0 d h r\ne0$ pues cada uno de $c_0,d$ es menor que $p$ y $p\nmid h$. Lo mismo vale en $r$ para el segundo término. Por las cotas de los pasos, de $h,h'$ y de $J$,
\[
 0<|N|\ll n^{0{,}11+b/2+2v}
             +n^{0{,}11+b/2+2v+b-0{,}65}
             +n^{b-0{,}11+2v}
       \ll n^{1{,}262}<n^{2a}
\]
eventualmente. Cada tupla fija de enteros $c_0,d,f,J,h,h',p,r$ admite a lo sumo un primo de $Q$. Para las cuatro etiquetas en $N_j$ se usan dos enteros (22), con los mismos $c_0,d,f,J$ y **el mismo** primo divisor de ambos. No se descuenta ningún término de la suma por la existencia de otro divisor de la ecuación homogénea obtenida al eliminar $J$. En la ecuación original de B-291 (7) la cota $4n^{b+3v}$ solo excluye tres divisores. El cambio aquí es conservar la frecuencia de salida y las dos ecuaciones afines con su centro $z$. La unicidad no produce por sí sola la cancelación requerida.

### 7.3. Mantener sin cambios la primera mitad de B-291

Esta variante sirve si se prefiere atacar una suma escalar fija en la entrada de $A$. Se usan exactamente $f_p,F_A$ de (2) o de (4) en los módulos buenos de §2. No se hace la proyección de §7.1. En $B$ se toma el §5 con $\alpha=n^{-0{,}06}$, incluso con $\Omega$ elegido en función de la primera mitad y de $z$. Reemplazo $\mathcal D_q$ por las parejas coprimas
\[
                  1\le d\le n^{0{,}14},\qquad 1\le f\le n^{0{,}36}.
\]
Hay $\gg n^{0{,}50}$ razones distintas por el mismo recuento, pues $0{,}50<a$. Defino
\[
  D_{pr,j}=g^{-1}\sum_{dl+fm=j}\widehat f_p(l)e_q(lz)B_{r,z}(m)
\]
y $M_j,E_j,N_j$ como en (5). Para cada $z$ y elección previa de $\Omega$, en una proporción $1-o(1)$ de las ternas,
\[
 qM_j=F_A(z)+o(1),\qquad q^2N_j=|F_A(z)|^2+o(1),\qquad
                 q^2E_j\le n^{-0{,}32}.                               \tag{22a}
\]
En efecto, (8) y (16) dan error cuadrático $\ll n^{b-0{,}363-0{,}50}/\alpha=n^{-0{,}169}$. Por (3) el coste medio de $q^2E_j$ es $\ll(\log n)^2 n^{-0{,}366-0{,}085}/\alpha^2$, de exponente $-0{,}331$ salvo logaritmos. La primera resta con $q^2$ cuesta $\ll(\log n)^2n^{-0{,}366}/\alpha$. En la segunda, $t=0$ cuesta $\ll n^{-u}/\alpha^2$ usando $F_A(z)=O(1)$ por (2) o (4), y el promedio del resto cuesta
$\ll n^{b-0{,}363-0{,}50-0{,}085}/\alpha^2=n^{-0{,}194}$. Se concluye por Markov como en §7.1. En (22) ahora se permite $|h|<q/2$, pero las potencias de las tres partes del numerador son a lo sumo $1{,}253$, $1{,}192$ y $1{,}262$, respectivamente. Ambos pasos siguen siendo menores que todas las etiquetas.

En particular, bajo $w_P=o(1)$ y $L_P(z)=o(1)$, se fuerza $\operatorname{Re}(qM_j)=-s_A+o(1)$ en las dos versiones. Un exceso positivo de visitas de la magnitud de (23) da el signo contrario en la versión exacta. La conclusión (22a) conserva las fases de todas las etiquetas que se usan en la segunda mitad, pero cambia su ventana, restringe sus modos y permite dos pasos. No se atribuye la unicidad de (22) a las cuaternas originales de (7).

### 7.4. Selección después de ver la salida

En §7.3 se puede hacer una consulta **después** de conocer $(d,f,j)$, pagando su complejidad. Fijo un orden cualquiera de los pares $(r,m)$ con $T_r(m)>0$ antes de conocer esa terna, permitiendo que dependa de $q,z$ y de todas las clases. Puedo elegir luego cualquier unión $U$ de hasta $n^{0{,}09}$ intervalos del orden con
\[
                        \sum_{(r,m)\in U}T_r(m)\ge c\, n^{-0{,}06}
\]
para $c>0$ fijo. Uso el sector del §5 en esa unión en lugar de la condición $m\in\Omega$ y renormalizo por su propio $g$. En casi todas las ternas (22a) vale **simultáneamente para todas esas consultas**, con exponente $-0{,}23$ en lugar de $-0{,}32$. Se puede ordenar primero por $m$ y luego por $r$ para consultar intervalos de modos de cualquier orden previo. También se puede ordenar primero por etiqueta. No se permite adaptar el orden a la terna.

**Prueba.** Añado pares vacíos hasta una potencia de dos y tomo los bloques diádicos alineados. Fijo uno de los cuatro sectores y para cada bloque $C$ tomo todos sus términos de ese sector, de momento sin dividir por $g_C$. Denoto sus funciones por $G^C_r,G^C$ y su suma en cero por $g_C$. A cada escala, por Parseval, (15) y la desigualdad triangular antes de elevar al cuadrado,
\[
 \sum_{C,t}|G^C(t)|^2\ll1,\qquad
 \sum_{C,r,t}|G^C_r(t)|^2\ll n^{-0{,}085},\qquad
 \sum_{C,r}|G^C_r(0)|^2\ll n^{-u}.
\]
En la primera suma se usa en cada $m$ que, sumados sobre los bloques, los módulos de sus coeficientes no superan $T(m)$. Las otras dos usan la misma cuenta etiqueta por etiqueta.

Considérense cuatro cantidades lineales en la selección, sin el divisor $g_C$. Son el error $qM_j^C-g_C F_A(z)$, el vector de $qD^C_{pr,j}$ y los dos vectores que se obtienen sumándolo en una sola etiqueta. En ese orden, la prueba de §7.3, sumando en los bloques de una escala antes de estimar, da las siguientes cotas para las esperanzas de la suma de normas al cuadrado.
\[
         O\big((1+\log n)^2 n^{-h}\big),\qquad
                h=0{,}229,\ 0{,}451,\ 0{,}366,\ 0{,}314.
\]
En la última, el término en $t=0$ cuesta $O(n^{-u})$ y el resto $O(n^{b-0{,}363-0{,}50-0{,}085})$. Estos límites no presuponen que $g_C$ sea grande ni no nulo.

Toda consulta es la unión de $O(n^{0{,}09}\log n)$ bloques, por descomposición maximal de cada intervalo con a lo sumo dos bloques por escala. Por Cauchy, el cuadrado de la norma de cada suma se acota por ese número de bloques multiplicado por la suma de los cuadrados **sobre todos los bloques**. Cobro las $O(\log n)$ escalas y los cuatro sectores. El sector ganador de una consulta admisible tiene $|g|\ge c\,n^{-0{,}06}/(4\sqrt2)$. Tras dividir por $|g|^2$, la esperanza del máximo en cada una de las cuatro pruebas queda acotada por
\[
                  O_c\big((1+\log n)^4 n^{0{,}21-h}\big).
\]
Los cuatro exponentes son negativos y el segundo es $-0{,}241$. Por Markov se obtiene la afirmación con $-0{,}23$, deduciendo $N_j$ de las tres últimas pruebas. El paso a consultas posteriores en esta variante escalar no requiere sortear fases ni volver a elegir el residuo.

## 8. Picos positivos formados en muchos sitios

Es falso el paso que identifica en el reparto exacto la alineación (7) por sí sola con un déficit en el centro. El ejemplo difiere del pico de B-291 §8, en que muchos primos visitan un único sitio. En el que sigue la clase alta tiene una **proporción fija de sitios ocupados diferentes** de cada parte del reparto.

**Proposición.** Para todo $n$ suficientemente grande, partiendo de cualquier elección inferior, se pueden cambiar $O(n^{1-a})$ etiquetas, fijar un reparto y obtener un $q\in(n^a,n^{0{,}6335}]$, $z\bmod q$, tales que
\[
 V_A(z),V_B(z)\ge 0{,}005,\qquad
 \mathbb E_t|V_C(t)-\rho_C|^2\le n^{-0{,}363}\quad (C=A,B).            \tag{23}
\]
Luego $F_A(z),F_B(z)>\eta$ en (2) pues $\rho_C\le s_C+O(n^{v-1})$. Así (7) vale con los pasos originales y (9) con los dos pasos. El número de incidencias movidas, antiguas y nuevas, es $O(n^{1-a}(1+n^{1-u}))=o(n)$, por lo que cualquier condición previa $w_P=o(1)$ o $w_{P\cup Q}=o(1)$ se conserva, dejando intactas las clases altas. El $z$ del ejemplo es una consulta y no tiene por qué ser la clase alta de una hipotética casi cobertura. No se presupone que tales casi coberturas existan.

**Elección del módulo y del reparto inicial.** Parto el intervalo superior indicado en $O(\log n)$ tramos de razón a lo sumo $1{,}02$. En cada tramo, si $Q_1$ es su extremo derecho, reservo $m=\lfloor n/(64Q_1)\rfloor$ etiquetas por mitad, con el mismo conjunto reservado en todo el tramo. Existen porque hay al menos $s_C n^u$ etiquetas en cada mitad. Para cualquiera de sus módulos,
\[
                     K/66\le m\le K/64
\]
eventualmente. Reparto primero los sitios de todas las etiquetas no reservadas, sin consultar las reservadas. Sea $U_0$ la unión de las primeras y $Y^0_C$ su reparto en mitades. Para cada tramo aplico (1) a $1_{Y^0_C}$, exigiendo varianza de $T_q1_{Y^0_C}$ a lo sumo $n^{-0{,}364}$. Se pierde masa $O(n^{-0{,}001}\log n)$ en total. El intervalo superior usado tiene masa límite positiva. Fijo uno de los módulos restantes y un $z$ con $T_q U_0(z)\le0{,}003$ por la media y $s_P\to\log(v/u)<0{,}003$.

**Plantación.** En cada etiqueta reservada $p$ se elige la clase de $z+q i_p$, con $0\le z<q$ e índices independientes. Cada $i_p$ es uno más la suma de dieciséis uniformes independientes entre $0$ y $L-1$, con $L=\lfloor K/16\rfloor$. Así $1\le i_p\le K-15$ y cada probabilidad individual es $\le 1/L\le17/K$. En el reparto final se conservan todos los propietarios previos, después se dan los sitios libres a las reservas de $A$ y después a las de $B$, con orden fijo dentro de cada una. Esta es una sola elección de clases y propietarios para todo $I$.

En el centro, al insertar una etiqueta, la probabilidad condicional de un nuevo sitio es al menos $1-17(0{,}003+2/64)$. El número esperado de sitios nuevos por $K$ en cada mitad es por tanto al menos
\[
 \big(1-17(0{,}003+2/64)\big)/66>0{,}006.
\]
En cualquier fila $t$ cambiar un $i_p$ altera $V_C(t)$ a lo sumo en $2/K$, porque se elimina a lo sumo una visita y se añade a lo sumo otra. En particular la varianza de $V_C(t)$ es $O(1/K)$, uniformemente en $t$. Para verlo, al revelar los índices sucesivamente los incrementos de la esperanza condicionada tienen media condicional cero y módulo $\le2/K$ por acoplamiento. Sus productos cruzados tienen media cero. Sumando sus segundos momentos se obtiene la cota. Por Chebyshev la primera parte de (23) se cumple con probabilidad $1-o(1)$.

**Por qué la fila elegida aún pasa la prueba de varianza.** Fijado un índice de fila $j$, para $x=t+qj$ la probabilidad de que $p$ acierte es
\[
 \lambda_{p,j}(t)=\Pr\{i_p\equiv j+(t-z)\bar q\bmod p\}.
\]
Es $\le17/K$ pues el soporte de $i_p$ tiene longitud menor que $p$. Escribo $R_C$ para las etiquetas reservadas de una mitad. Se tiene, uniformemente en $j$,
\[
 \mathbb E_{0\le t<q}\left|\sum_{p\in R_C}(\lambda_{p,j}(t)-1/p)\right|^2
                           \ll 1/K .                                   \tag{24}
\]
En efecto, al expandir la ley del índice módulo $p$, el modo cero da $1/p$ y cada $h\ne0$, $|h|\le p/2$, tiene coeficiente de módulo a lo sumo
\[
           \frac1p\min(1,p/(2L|h|))^{16}.
\]
Esto se sigue por suma geométrica en cada una de las uniformes. La cola de $|h|>n^{0{,}020}$, sumada en $p$, tiene supremo $O(n^{15(v-(1-b)-0{,}020)})=O(n^{-0{,}255})$ por la integral de $t^{-16}$ y $m\le K$. En el resto, las frecuencias $h\bar q/p$ de $t$ satisfacen
\[
          h\bar q/p\equiv -h\bar p/q+h/(pq)\pmod1 .
\]
Los residuos $h\bar p\bmod q$ son distintos. Para etiquetas diferentes la igualdad implicaría que $q$ divide $hr-h'p$, de módulo $<q$, no nulo al reducir módulo $p$. Para la misma etiqueta basta $|h-h'|<q$. Los desplazamientos $h/(pq)$ son $o(1/q)$. Queda separación $\ge1/(2q)$ y se aplica la cota adjunta demostrada tras (1) con $N=q$. Por Parseval en cada $p$ la suma de cuadrados de los coeficientes es a lo sumo $17/(Kp)$, pues la ley del índice tiene masa uno y máximo $\le17/K$. Sumando y añadiendo la cola se prueba (24).

Para $t,j$ dados, la probabilidad de que ninguna reserva de $C$ visite $t+qj$ es $\prod_{p\in R_C}(1-\lambda_{p,j}(t))$. Se separa de $\exp(-\sum_{p\in R_C}\lambda_{p,j}(t))$ a lo sumo en $\sum_p\lambda_{p,j}^2/2=O(1/K)$, por telescopado. Por (24) y la constante de Lipschitz uno de $e^{-t}$ en $t\ge0$, la distancia en norma cuadrática en $t$ al valor constante $c_C=\exp(-s_{R_C})$ es $O(K^{-1/2})$. Por independencia de las dos reservas, en cada sitio libre las probabilidades de propietario de $A,B$ se aproximan con el mismo error a $1-c_A$ y $c_A(1-c_B)$, respectivamente.

Se multiplica por la indicadora de sitio libre en $I$ y se suma en $j=0,\ldots,\lfloor K\rfloor$, dividiendo por $K$. Por la desigualdad triangular en norma cuadrática, la esperanza de $V_C$ está a distancia $O(K^{-1/2})$ de
\[
 T_q1_{Y^0_C}+b_C\big(T_q1_I-T_qU_0\big),\qquad
 b_A=1-c_A,\quad b_B=c_A(1-c_B).
\]
Esta última señal tiene varianza $O(n^{-0{,}364})$ por la elección previa del módulo y $T_q1_I=1+O(1/K)$. La varianza puntual $O(1/K)$ de la plantación da
\[
      \mathbb E_{\rm índices}\,\mathbb E_t |V_C(t)-\rho_C|^2
                                      \ll n^{-0{,}364}.
\]
Aquí se puede comparar con la media espacial de la esperanza, ya que cada realización se aproxima mejor por su propia media. Markov da la segunda mitad de (23) con probabilidad $1-o(1)$. Así se cumplen las dos a la vez.

No se puede repetir este argumento de coste fijo independientemente para cada módulo. El pico se planta en un módulo, de peso $1/q=o(1)$. El ejemplo separa la orientación del producto y el sentido de las visitas en la versión exacta. Para imponer los ceros de (4) habría que controlar además los pesos en los sitios plantados.

## 9. Deducción condicional y primer ensayo pendiente

Si existiera una sucesión con $w=w_{P\cup Q}\to0$, entonces $w_P\le w$ y
\[
          \sum_{q\in Q}\frac{L_P(b_q)}q
                 =n^{-1}\sum_{x\in I}U_P(x)D_Q(x)\le w                \tag{25}
\]
por la desigualdad puntual. Elíjase $\kappa=\max(1/\log n,w^{1/4})$. Para todos los módulos excepto masa recíproca $o(1)$ se tiene $L_A(b_q),L_B(b_q)\le L_P(b_q)\le\sqrt w$ por Markov, entendiendo cero si $w=0$. En particular las dos visitas son $o(\kappa)$. En esas filas hacen falta (18) con la mayoría de los autovalores cerca de $-s_A$ y (21), en ambas orientaciones de las mitades y para cualquier consulta previa admisible del §5. La elección de $\Omega$ puede ser distinta para cada $q,z$ y mitad. El coste excepcional en $(d,f,j)$ no se multiplica por el número de $\Omega$ posibles porque el enunciado es para **cada** elección antes de promediar, sin prometer ternas buenas comunes a todas ellas.

Bastaría probar lo siguiente para **cada** sucesión de elecciones inferiores con $w_P\to0$ y cada $\kappa\to0$ admisible, al menos sobre una subsucesión. Para algún $\epsilon>0$ fijo y un conjunto de $q$ de masa recíproca $\ge\epsilon$, para todo $z$ se puede elegir el orden de las mitades y una consulta $\Omega$ del §5 para los que, en al menos una fracción $\epsilon$ de las ternas $(d,f,j)$, haya $\ge\epsilon k$ autovalores de (17) mayores que $-s_A+\epsilon$. Solo se pide una fracción positiva y se pueden ignorar las otras ternas, aunque sus momentos sean grandes. El signo contrario para un número pequeño de autovalores no bastaría.

Se puede usar alternativamente un **criterio a escala fija**. Bastaría encontrar $0<\epsilon<1$, $\rho>0$ y un único
\[
                0<\kappa\le(\epsilon^3/240)^2
\]
para los que, para todo $n$ grande y clases inferiores con $w_P\le\rho$, se cumpla
\[
 \sum_{\substack{q\in Q:\\
   \min_z\ \max_{A,\Omega} h_{A,q,z,\Omega}(\epsilon)\ \ge\epsilon}}
                                    \frac1q\ge\epsilon .              \tag{26}
\]
El máximo compara las dos mitades y las consultas de §5, no elige una consulta distinta por terna. Por (19a) la corrección superior es a lo sumo $\epsilon/4+o(1)$, así que para cada $z$ en esos módulos alguna de las mitades cumple $L_A(z)\ge\epsilon k/(2K)\ge\epsilon\kappa/4$. Luego (25) da
$w_{P\cup Q}\ge\gamma=\min(\rho,\epsilon^2\kappa/4)$, distinguiendo también el caso $w_P>\rho$.

Para delimitar el objetivo, (26) con esas constantes existenciales es **equivalente** a
\[
 \liminf_n\inf_{(a_p)}\left(w_P+\sum_{q\in Q}\frac{\min_z L_P(z)}q\right)>0.
                                                                         \tag{27}
\]
La dirección desde (26) usa la misma cuenta. Para la otra dirección sea $0<c<1$ una cota inferior eventual del paréntesis. Tomo $\rho=c/2$. Si $w_P\le\rho$, la suma sobre $q$ es $\ge c/2$. Como $s_Q<1$ eventualmente y $L_P\le1+1/K\le2$, los $q$ con $\min_z L_P(z)\ge c/4$ tienen masa $\ge c/8$. Para cada $z$ en esos $q$, una mitad tiene $L_A(z)\ge c/8$ porque $U_P\le U_A+U_B$. Con $\epsilon=c/64$ y $\kappa$ suficientemente pequeño para que además $8\kappa^{1/4}\le c/64$, la izquierda de (19a) da (26), incluso para cualquier $\Omega$ previo admisible. El coste de (27) no contiene $w_Q$. Podría ser más exigente que excluir la pérdida conjunta decreciente, que también cobra las repeticiones dentro de $Q$.

Cualquiera de los criterios excluiría la sucesión de (25). Por extracción existiría $\gamma>0$ con $w_{P\cup Q}\ge\gamma$ para toda elección y todo $n$ grande. El corte $c_0=\exp(-1-\gamma/2)<1/e<u$ incluye ambas franjas. Por el §1 las clases de todos los primos de $(n^{c_0},n]$ suman a lo sumo $(1+\gamma/2+o(1))n$ incidencias, contando el redondeo por $\pi(n)=o(n)$. El exceso no disminuye al añadir clases. Quedarían al menos $(\gamma/2-o(1))n$ huecos y por monotonía $\limsup\varepsilon_n\le c_0$.

### 9.1. Solo un número logarítmico de ternas por primo

Se puede sustituir el cálculo sobre todas las ternas por el siguiente ensayo. Manténganse fijos $\rho,\epsilon,\kappa$ con las restricciones de (26). Fijo de antemano $\Omega_q=\{m:|m|_q\le\lfloor3\alpha q/4\rfloor\}$, admisible para todo $n$ grande, y escribo $h_{A,q,z}=h_{A,q,z,\Omega_q}(\epsilon)$. El sector del §5 se calcula con las clases de cada consulta. Para cada $q$ tomo independientemente, **antes de elegir las clases**, una lista de
\[
            m_*=\left\lceil32\xi^{-2}\log n\right\rceil,\qquad
                               \xi=\epsilon^2/8
\]
ternas uniformes independientes de $\mathcal D_q\times\mathbb F_q$, con reposición. Se usa la misma lista para todos los $z$, las dos mitades y todas las asignaciones. Sea $\widetilde h_{A,q,z}$ la media del cociente de (18) en esa lista.

**Control uniforme.** Con probabilidad $1-o(1)$ se cumple
\[
 \sup_{(a_p)}\sum_{q\in Q}\frac1q
          \max_{A,z}|\widetilde h_{A,q,z}-h_{A,q,z}|\le\xi .            \tag{28}
\]
Para verlo, un sumando centrado de módulo $\le1$ tiene momento exponencial a parámetro $t$ a lo sumo $\cosh(t)\le\exp(t^2/2)$, por la cuerda en $[-1,1]$ y comparación de series. Para sumandos independientes centrados de módulos $\le c_i$ la misma prueba, multiplicando y optimizando $t$, da cola superior $\le\exp(-x^2/(2\sum c_i^2))$ a distancia $x>0$. También vale para la cola inferior por cambio de signo.

Para una asignación fija sea $Z_q$ el máximo de (28) en ese $q$. Por las dos colas con $c_i=1/m_*$ y unión sobre $2q$ consultas,
\[
              \Pr(Z_q>\xi/2)\le4q\exp(-m_*\xi^2/8)=o(1).
\]
Como $Z_q\le1$ y $s_Q<1$, la esperanza de la suma ponderada es $\le 2\xi/3$ eventualmente. Los $Z_q$ para la asignación fija son independientes entre módulos, pese al máximo en todos los residuos. Aplicando la cola con $c_q=1/q$, el fallo para esa asignación cuesta a lo sumo
\[
        \exp\left(-\xi^2/(18\sum_q q^{-2})\right)
                                \le \exp(-\xi^2 n^a/18).
\]
Hay a lo sumo $\exp(n^v\log n)$ asignaciones inferiores. Se puede hacer la unión porque $a>v$. Este cálculo explica por qué no se cobra una vez por cada elección simultánea de las clases altas.

**Criterio con listas.** Otra condición equivalente a (27) es que existan $\rho,\epsilon,\kappa$ como arriba y una probabilidad separada de cero, para todo $n$ suficientemente grande, de que
\[
       \sum_{q\in Q:\ \min_z\max_A\widetilde h_{A,q,z}\ge\epsilon}
                 \frac1q\ge\epsilon
       \quad\text{para todas las asignaciones con }w_P\le\rho .        \tag{29}
\]
En ese caso existe una lista que satisface a la vez (28) y (29). Para cada asignación se pierden a lo sumo $2\xi/\epsilon=\epsilon/4$ de masa al excluir los $q$ con $Z_q>\epsilon/2$. En los restantes módulos de (29) para cada $z$ alguna mitad cumple $h_{A,q,z}\ge\epsilon/2$. Por (19a), $K L_A(z)/k\ge\epsilon/8$ para $n$ grande, luego $L_A(z)\ge\epsilon\kappa/16$. Se obtiene (27) y se puede usar $\gamma=\min(\rho,\epsilon^2\kappa/32)$ en el argumento del corte. Recíprocamente, con los parámetros de la deducción de (26) desde (27), se tenía masa $\ge c/8=8\epsilon$ con $L_P(z)\ge c/4$ para todo $z$. Allí para cada $z$ una mitad tiene $h_{A,q,z}\ge c/8-2\epsilon-o(1)\ge 5\epsilon$ por la izquierda de (19a). Así (28) da (29) con probabilidad $1-o(1)$. Un ejemplo aislado de listas que pasen (29) sin (28) no justifica la conclusión.

### 9.2. Límite y siguiente ensayo

**Dónde se detiene el argumento.** La cuenta por niveles del §2 no da una cota superior dentro de la franja restante. Tras (22) no sirve pasar a módulos para pretender probar que la suma de (17) es pequeña para todas las elecciones. Por ejemplo, sin la restricción $w_P\to0$, las clases de $P$ con centro común $-n$ dejan $L_A(-n)=0$ en todos los $q$ grandes, ya que $pq>2n$. Entonces incluso (21) con divisor único se cumple para casi todas las ternas en todos los módulos. La pérdida pequeña excluye esa explicación común. Si $C\subset P$ comparte un centro racional $c/d$ de altura $\le n^J$ con $J$ fijo y $p\nmid d$, salvo en $dx=c$ sus visitantes dividen un entero no nulo de módulo $\le2n^{J+1}$. Entonces $D_C(D_C-1)\ll_J(D_P-1)_+$ allí. En la única posible excepción cuesta $O(n^{2v})$. Por el teorema chino en las parejas distintas y su error de redondeo a lo sumo uno,
\[
               s_C^2\ll_J w_P+n^{2v-1}+n^{-u}.
\]
No hay en (22) un argumento que obligue a que las fases provengan de un centro de ese tipo.

**Siguiente ensayo.** Fijar primero $\Omega$ en un par de intervalos de frecuencias opuestas. En (11), con $l$ y $w$ fijos, hay a lo sumo una etiqueta. Para cada modo de salida en (17) se consulta la progresión afín $l=(j-fm)/d$, $m\in\Omega$. Se puede estudiar la suma de las diagonales de desplazamiento $w$ de (17) contra los vectores $v_x$ de (14), conservando ambos signos en (22). Un objetivo suficiente es encontrar, para una fracción fija de las ternas y de los módulos del criterio anterior, un subespacio de dimensión proporcional a $k$ donde la forma hermítica desplazada por $s_A\mathrm{Id}$ sea $\ge\epsilon\mathrm{Id}$. Por el principio de dimensión esto fuerza la cuota de autovalores. Como primer contraste, buscarlo en el espacio generado por una familia de $v_x$ con índices de fila separados al menos $2K/k$, y comprobar la cota de la forma completa, incluidas las entradas fuera de la diagonal. La mera traza positiva permite que unos pocos sitios de mucho grado paguen todas las incidencias. No he probado la cuota ni el margen estricto.

## 10. Procedencia, controles y relevo

Trabajé en la copia del encabezado, sin remoto, sin modificar las fuentes, la coordinación o Lean. Leí las instrucciones de entrada, el procedimiento, el estado v107, la ficha B-296, sus fuentes y los relevos pertinentes. La consulta del diario, de la tabla de intentos y de otras investigaciones fue parcial. En el cotejo de las 10:49 UTC, `main` había avanzado hasta `bb960b51c570640e6e2503d1f5d1a1c09c21fd9e`, versiones 109/13/222. Cotejé los nombres de archivos, los cambios de estado y la igualdad de la ficha B-296. Las fuentes y verificadores pertinentes no cambiaron. Las decisiones sobre B-292 y B-289 no son premisas de este envío.

El punto de partida es [B-291, §§3, 4 y 8–10](../pendiente_alta/informe.md), de `pendiente_alta`, cuyo dictamen no presupongo. El ejemplo del centro exterior procede de [pendientes, §5](../../../concentracion/ronda5/pendientes.md). La cuenta del signo y los divisores sigue el antecedente de [determinantes](../determinantes/informe.md) y el recorte de [momento de filas](../momento_filas/informe.md). Para la distinción entre sitios, etiquetas y orden de elección contrasté los alcances de [B-284](../ley_opciones/alcance.md), [B-280](../ofertas_reales/alcance.md) y [B-266](../operador_filas/alcance.md). Las pruebas usadas se reconstruyen en esta nota. No se aplica una cota externa para curvas ni el resultado de un experimento como premisa asintótica.

Huellas SHA-256 de las ocho fuentes de la ficha, los seis controles previos y el control propio.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
530b1f144e2071182d9af805f6574c36135a2a492ca57e2779add1dd7f8fcdd8  research/packets/pendiente_alta/informe.md
c6ab564027f058d8281463b956d3f39dbda435ad7f930621739fc864c4376c39  concentracion/ronda5/pendientes.md
02d22488d9f26df6fe6e29a51b40106163c379c8d85ffa7497eb2e62d65c3f7c  research/packets/momento_filas/informe.md
2839754cb539a79a87e99279c9546f99d59a8ca9d2b8ffd0c8064da9d6b5fc87  research/packets/ley_opciones/alcance.md
99cfa1dbb14f9e1faf4b8cc80729bcbfb48007ce9e426e7a6e8cafe6d5b2ea41  research/packets/ofertas_reales/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
dcadc0f798abd3c033305a0401dde6b8e4a1960b9b51037c035b1c83b55ac24f  research/packets/determinantes/informe.md
b05e1ac9493e27c315d0783ed491286889c1baf5852ae3b0b16669fa9306af33  research/packets/pendiente_alta/verificar.py
fef3837ef57ee5bdf471eb861d49e40332a1a449db28c6aecb190b6a5f7c18fe  research/packets/momento_filas/verificar.py
aec9ecfb4a242830dda25921c1702fd06c7a351f61b700d2ef2b52ef37920ccd  research/packets/ley_opciones/verificar.py
71c594da574b753bdccb0fac4c0d92a70f700d293af5ba698b05cbceee86c42c  research/packets/ofertas_reales/verificar.py
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
330cdc22ee8a6c5166d3e4f0059cacfb4d5a516433cb5befe8093066fb5ad286  research/packets/determinantes/verificar.py
a08b93e800575a8600eb04b886e07d9ffb5e944219c5ba9016c9114435f7bba5  research/packets/cuentas_signo/verificar.py
~~~

En Linux x86_64, CPython 3.12.14 y Git 2.56.1, ejecuté cada proceso con límite individual de ocho segundos y `RLIMIT_AS=2000000000`. Para reproducir las variantes, sustituir `DIR` por la carpeta de la tabla.

~~~sh
python3 -B research/packets/DIR/verificar.py
python3 -B -O research/packets/DIR/verificar.py
python3 -B research/packets/DIR/verificar.py --self-test
python3 -B -O research/packets/DIR/verificar.py --self-test
~~~

Las 14 ejecuciones normales dieron código 0 y `CONTROL_OK`. Las 14 de fallo dieron 10 y `VIOLATION:`. No hubo salida de error. Las salidas coincidieron byte por byte al activar `-O`. Primeros dieciséis dígitos del SHA-256 de cada salida estándar, incluidas las líneas informativas de `determinantes`.

| Carpeta | Normal | Fallo |
|---|---|---|
| `pendiente_alta` | `1d2be6404a891cfa` | `e05ad8d4c0140f71` |
| `momento_filas` | `87abd70c3645aec0` | `8aea3e170c58ef66` |
| `ley_opciones` | `0fa19b8a63d30db6` | `378fc8eafcace513` |
| `ofertas_reales` | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` |
| `operador_filas` | `f9b7bba501f5d32a` | `c17582845a4e99a2` |
| `determinantes` | `8821c019394b6594` | `c81ac2bd31576df0` |
| `cuentas_signo` | `ffae4734e1251c6f` | `4cd733e4a4cc75d3` |

En la pasada de la versión final del verificador propio los tiempos respectivos fueron 1,004, 1,128, 0,327 y 0,396 segundos. Invertir el signo del giro de la primera mitad sin tocar la cuenta por sitios produjo `VIOLATION: orientación 3 1 1 -2 5 11 0 5819809 6655457`. El control normal incluye los contrastes siguientes.

* En el cuerpo de 6 846 841 elementos se verifican el orden del generador, la transformada de la ventana con todos sus modos, el sector por peso racional, la expansión del triángulo por diferencias, 25 080 coeficientes del producto y 1 254 sumas con cuatro etiquetas distintas, incluida la conjugación de la segunda entrada compleja. No se usa un orden en el cuerpo finito.
* En las cuentas de denominadores, 5 376 coincidencias, la mitad con cada signo. Hubo 214 con un segundo divisor alto fuera del rango de la cota de tamaño. Una primera ejecución arrojó `VIOLATION: numerador 5 11 29 -125`. Allí $d=5$ coincidía con $p$, violando la hipótesis usada en (22). Se excluyeron y contaron las 480 elecciones previas a los armónicos con $d\ge p$ o $f\ge r$. En las bandas asintóticas ambas desigualdades son imposibles. Para las pendientes se comprueban 159 462 imágenes de $(d,f,t)$ fuera del centro, la inyección y la cota de energía.
* En un ciclo de cuatro sitios se contrasta el rango con los sitios de grado positivo y se hacen 972 pruebas de (18) con el resto de perturbación explícito, por inercia racional de la matriz real asociada. Hay 16 pruebas de rango con un único sitio repetido y cuatro con soporte vacío. Para la plantación se contrasta la regla de propietarios por enumeración de 13 608 casos. Para la consulta posterior se recorren las 4 095 selecciones no vacías de doce pares, la cobertura por bloques, el mejor sector y el coste cuadrático. Las desigualdades de potencias se verifican en milésimas y las constantes de (19a) y (26) con fracciones.

Controles sin recibo.

~~~sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/cuentas_signo --allow-no-receipt --strict-warnings
~~~

El primer comando no dio diagnósticos. El segundo informó 2651 archivos, 482 módulos, 279 lemas y objetivos, 155 investigaciones y 4 reservas, control local correcto. La compuerta devolvió `RESULT: PASS (0 error(s), 0 warning(s))`, sin recibo ni manifiesto de constantes. Comprobé también los dos archivos nuevos directamente en busca de espacios finales y línea extra al final. No hubo proceso Lean ni auditoría global.

**Relevo.** Para el reparto exacto, (23) descarta leer el signo individual del producto incluso con el recuento de (7). La prueba de matrices (18) y la variante de escala fija (19a) eliminan la necesidad de acotar las repeticiones por sitio. En (21) y (22a) hay una restricción de signo antes del cuadrado con divisor alto único por ecuación. Quedan abiertos (26) y el criterio de listas (29). El primer paso siguiente es la prueba de subespacios del final del §9. El límite general permanece en $1/e$.
