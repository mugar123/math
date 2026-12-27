# B-217 · Un prefijo congelado hasta el corte polilogarítmico

Revisión de Codex, agente `lectura_frontera`, independiente de `lectura_mensaje`. El objeto es la [propuesta](../coste_mensaje/frontera.md) sobre B-215. El autor acredita al orquestador la fórmula del corte cuadrático.

## Plan de contraste inicial

Fijo $0<u<1$, $A\ge1$ y $\kappa>0$. Para enteros $n\to\infty$, pongo $L=\log n$, $\ell=\log L$ y $S=n/L$. Sea $K\sim\kappa L^A$ real. Congelo clases independientes uniformes de los primos en $(n^u,n/K]$. En $(n/K,n]$ cada palabra elige una clase entera por primo. Fijado de antemano un libro de una a $2^b$ palabras, se lee el prefijo y se elige una sola palabra para cubrir huecos distintos del prefijo en $[1,n]$.

Revisaré si (I) acierta hasta $o(S)$ en el máximo de la esperanza para todo presupuesto entero $b\ge0$, así como las dos afirmaciones probabilísticas. El primer ensayo será reconstruir por separado la suma de filas, la transición binomial y el pago de cruces. Intentaré refutar los márgenes con cortes no enteros y divisores de $n$, $A$ grande, supervivencia próxima a uno y presupuestos extremos. El criterio de parada es un dictamen por pasos o exhibir la primera implicación falsa con el tramo válido. El efecto en el #688 exige distinguir el orden de las elecciones en [B-206](../../packets/precision_alta/alcance.md), que permite optimizar también las clases inferiores.

## 1. Dictamen y versión

**Favorable a (I), (II) y sus consecuencias en el dominio declarado.** La cota de fallo de la cola superior en el §3 de la propuesta se usa **por primo**. Elevarla a un suceso sobre todos los primos sería falso, como muestro en §4. Se pasa a la unión por esperanza y concentración del máximo agregado. La [extensión propia](centro.md) para cortes mayores queda separada y pendiente de lectura independiente.

Reserva B-217 del 26 de diciembre de 2026, clave `d4f605ba20d861c3b8c52382f4f35efca11c94d907762246b0b3a8d0a8fbfa5a`, base `b81c7463d7c896fa1b36cb570940fb94e4adb5cf`, rama `r20/lectura_frontera`, copia `ed8654886fd104af173be3df69ae87719f291e0e`, versiones 55/8/90. La copia coincidía al inicio con `main` local, sin cambios ni remoto. Entre la base y la copia cambió solo el catálogo. Las siete huellas de la ficha coinciden. El texto exacto de `lectura_mensaje` examinado es `f513727a09be0b200301edced9939ec4de586da8de20e53a38d2cf66cd59648a`. Se usa la [prueba corregida de B-215](../../packets/coste_mensaje/prueba.md), conjunta de Opus y el orquestador, con las retiradas de su §6.

Llamo $P$ y $Q$ a los dos conjuntos de primos del plan. Para $w\in(0,1)$, sea
$$
 D(t\Vert w)=t\log(t/w)+(1-t)\log((1-t)/(1-w)),\qquad
 r(c,w)=\max\{t\in[w,1]:cD(t\Vert w)\le1\}.
$$
Se usa el límite en $t=1$ y $r(c,1)=1$. Defino
$$
 J_T(w)=\int_0^T(1-r(c,w))\,dc/c,\quad
 F(w)=\int_1^\infty(r(c,w)-w)\,dc/c,\quad
 C(w)=\gamma-J_1(w)+F(w),
$$
con la constante de Euler $\gamma$. Para $d=\min(1,\max(u,\log(\max(1,b))/L))$, $z=u/d$, el valor de referencia es
$$
 f_{n,b}=
 \begin{cases}
 d(\ell+\log\kappa+\gamma-J_\kappa(z)),&A=1,\\
 (d+(A-1)u)\ell+u\log\kappa+d C(z),&A>1.
 \end{cases}
$$
Para un libro fijo $\mathcal B$ sea $X_{\mathcal B}$ el mejor valor tras ver $P$. Existen $\eta_n,\delta_n\to0$, independientes de $b$ y del libro, tales que
$$
 \mathbb E X_{\mathcal B}/S\le f_{n,b}+\eta_n,\qquad
 \Pr(X_{\mathcal B}/S>f_{n,b}+\eta_n)\le\delta_n.
$$
Para cada $b$ existe un libro con $\mathbb E X_{\mathcal B}/S\ge f_{n,b}-\eta_n$ y $\Pr(X_{\mathcal B}/S<f_{n,b}-\eta_n)\le\delta_n$. En particular $T_b=\max_{\mathcal B}\mathbb E X_{\mathcal B}=(f_{n,b}+o(1))S$. Las cotas pueden depender de $u,A,\kappa$ y de la sucesión $K$. Tampoco se reclama un único suceso válido a la vez para todos los libros.

## 2. Reconstrucción de la suma para un prefijo parcial

Sea $R\subseteq P$ determinista, $w=\prod_{p\in R}(1-1/p)$ y $B_R$ el máximo de la unión de filas altas sobre los huecos de $R$, sin límite de información. Con los productos de §5, eventualmente $u/2\le w\le1$. Se requiere
$$
 \mathbb E B_R/S=\log K+\gamma-J_{K/L}(w)+o(1) \tag{II}
$$
uniformemente en $R$. Aquí y en la nota separada utilizo el teorema clásico de los números primos (TNP) en la forma $\pi(x)=\operatorname{Li}(x)+O_B(x/\log^B x)$ para cada $B$ fijo. Integrar $d\pi(x)/x$ por partes en $n^u\le a\le b'\le n$ da $\sum_{a<p\le b'}1/p=\log(\log b'/\log a)+O_{u,B}(L^{1-B})$ para $B>1$. Los términos cuadráticos de los productos cuestan $O(n^{-u})$.

**Continuidad y cola, §2 de la fuente. Favorable.** En $w<t<1$, $D'$ es positivo y $D''=1/(t(1-t))\ge4$. Por tanto $D(b'\Vert w)-D(a\Vert w)\ge2(b'-a)^2$ si $w\le a\le b'\le1$, incluido el límite. La raíz se satura en uno si $c\log(1/w)\le1$. La monotonía estricta impone continuidad en el contacto y en $w=1$ hay saturación en cada intervalo acotado de $c$ para $w$ suficientemente próximo a uno. Se obtiene $0\le r-w\le(2c)^{-1/2}$ y la cola de $F$ después de $T\ge1$ cuesta $\le\sqrt{2/T}$. Para todo $w\in[u/2,1]$ se puede tomar un mismo $c_0\in(0,1)$ con $c_0\log(2/u)<1$ y $1-r=0$ para $c\le c_0$. Resultan continuidad uniforme de $C$ y de $J_T$ con $T$ fijo. Integrando en el nivel $t\in(w,1)$, la condición $r(c,w)\ge t$ es $c\le1/D(t\Vert w)$. Los dos integrandos no negativos de $F$ y $J_1$ dan respectivamente las partes positiva y negativa en valor absoluto de $-\log D(t\Vert w)$. Así
$$
 C(w)=\gamma-\int_w^1\log D(t\Vert w)\,dt.
$$
La singularidad en $w$ está dominada por $-\log(2(t-w)^2)$ en una vecindad.

**Longitudes, §3. Favorable para $K$ real.** Si $q\in Q$, $m=\lfloor n/q\rfloor<K$, $s=n-mq$ y $M=\lceil n/q\rceil$. Hay $s$ clases de longitud $m+1$ y $q-s$ de longitud $m$. No se precisa $M\le K$. Con $H=\lceil K\rceil-1$,
$$
 \sum_{q\in Q}M=\sum_{j=1}^H\pi(n/j)-H\pi(n/K)+|Q|-\#\{q\in Q:q\mid n\}.
$$
Es el recuento de las capas $m\ge j$ más la última unidad cuando $s>0$. El extremo $q=n/K$, si es primo, queda excluido. Eventualmente $n/K>\sqrt n$, luego hay a lo sumo un divisor. El TNP y $\log(n/j)=L+O_{A,\kappa}(1+\ell)$ dan en el primer sumando, tras dividir por $S$, $\log K+\gamma+O(1/K+(1+\ell)^2/L)$. Los dos siguientes dan $-1+o(1)$ y $1+o(1)$.

Para cada $m$, los primos con $s<\tau q$, $\tau=L^{-1/4}$, se encuentran en $(n/(m+\tau),n/m]$. Al integrar y pagar ambos restos por el TNP, su coste ponderado por $m+1$ es $O(\tau S/m+n/L^B)$. En el intervalo entero $(n/(m+1),n/m]$ el recuento ponderado es
$$
 \frac{S}{m}+O\left(\frac{S(1+\ell)}{mL}+\frac n{L^B}\right).
$$
Tomando $B>A+3$, todos los restos y descartes suman $o(S)$, pues $K L^{1-B}\to0$ y $\tau\log K\to0$. Si $K$ no es entero, basta incluir su tramo final en el intervalo entero de $m=H$, de coste $O(S/K+n/L^B)$. El cambio de $M$ a $m+1$ para el eventual divisor cuesta una unidad.

Para $g(c)=1-r(c,w)$ queda evaluar $\sum_{m=1}^H g(m/L)/m$. El factor $g$ crece de cero a lo sumo hasta uno. El producto $g(c)/c$, prolongado por cero hasta $c_0$, tiene variación total $\le2/c_0$ por la desigualdad del producto de funciones de variación acotada. En cada intervalo de malla $1/L$ el error es a lo sumo la variación local dividida por $L$. El segmento de $H/L$ a $K/L$ cuesta $\le1/(c_0L)$ incluso para $K$ entero. Así se obtiene $J_{K/L}(w)+O(1/(c_0L))$ en todo el intervalo creciente. En particular
$$
 \sum_{q\in Q} M r(m/L,w)=S(\log K+\gamma-J_{K/L}(w)+o(1)).
$$

## 3. De una fila al máximo de la unión

**Sustitución, §3 y B-215 §2. Favorable.** En $k\le2(K+1)$ puntos distintos sustituyo, para cada $p\in R$, los impactos de una clase uniforme por impactos independientes de probabilidad $1/p$. Condicionadas las demás máscaras, el indicador de un suceso creciente en los sitios libres es máximo si no hay impacto. Si ese máximo es cero, ambas medias son cero. Si vale uno, ambas medias son $\ge1-k/p$, eventualmente $\ge1/2$. Una distancia de variación total $\nu_p$ entre las leyes cambia la media por un factor a lo sumo $1+\nu_p/(1-k/p)$ en ambos sentidos, también tras descondicionar. Entre los divisores primos de alguna diferencia no nula hay a lo sumo $\binom{k}{2}/u$ mayores que $n^u$. Para ellos $\nu_p\le k/p$ por la masa común sin impacto. En los demás, el único exceso positivo de la ley original ocurre en los impactos simples y
$$
 \nu_p=(k/p)\big(1-(1-1/p)^{k-1}\big)\le k(k-1)/p^2 .
$$
El producto de comparaciones es $1+O_u(\Delta)$, $\Delta=K^3 n^{-u}$, suficientemente pequeño para cualquier $A$ fijo. En el modelo final los sitios libres son independientes de parámetro $w$. El error es relativo incluso para éxitos de probabilidad diminuta.

Dos filas de un primo son disjuntas si son distintas. Para $q\ne q'$ dos filas comparten a lo sumo un punto porque $qq'>n$. En el modelo de sitios independientes, dado el indicador de libertad del punto común, los éxitos de las filas son independientes. Las probabilidades condicionales $a_i,b_i$ son crecientes en dicho indicador $i$, de modo que $\mathbb E(a_i b_i)\le b_1\mathbb E a_i\le(\mathbb E b_i)(\mathbb E a_i)/w$. Para $w=1$ todo está libre.

**Márgenes binomiales. Favorable por primo.** Para los primos retenidos $s\ge\tau q$ y $M=m+1$. Si $m<c_0L$, la tasa binomial $p_q$ de éxito pleno satisface
$$
 s p_q=s w^M\ge(\tau n/K)(u/2)^{c_0L+1}\ge n^\beta
$$
para algún $\beta>0$ fijo y $n$ suficientemente grande. Para $m\ge c_0L$ escribo $r=r(m/L,w)$ y $\epsilon=L^{-1/4}$. Pido al menos $k=\max(0,\lceil M(r-\epsilon)\rceil)$ sitios libres. Si $k\le Mw$, la cola contiene una moda y $p_q\ge1/(M+1)$, también en $w=1$. Si $k>Mw$, se tiene $k/M\le r-\epsilon/2$ porque $1/M\le\epsilon/2$ eventualmente. Al restar las divergencias con la cota de §2 y usar $MD(r\Vert w)\le L+1/c_0$ obtengo
$$
 MD(k/M\Vert w)\le L+1/c_0-c_0\sqrt L/2 .
$$
La masa de $k$ se obtiene multiplicando su masa con parámetro $k/M$, en que es moda, por $\exp(-MD(k/M\Vert w))$. Por tanto $s p_q$ domina cualquier potencia fija de $L$ uniformemente, incluso si $K$ crece como una potencia fija muy grande de $L$.

Cuando $r+\epsilon\le1$, la raíz no está saturada y $MD(r+\epsilon\Vert w)\ge L+2c_0\sqrt L$. Optimizar $(1-w+w e^\lambda)^M e^{-\lambda M(r+\epsilon)}$ en $\lambda\ge0$ da la cota $\exp(-MD(r+\epsilon\Vert w))$ para la cola, por límite si el umbral es uno. En el modelo independiente la longitud $M$ domina las filas cortas. Tras la comparación relativa y la suma sobre las $q\le n$ filas **del mismo primo**, la probabilidad de superar $M(r+\epsilon)$ es $O(\exp(-2c_0\sqrt L))$. En los restantes casos basta la cota por longitud. Cobrar $M$ veces el fallo de cada primo en esperanza y añadir el margen $\epsilon\sum M=O(\epsilon S(1+\ell))=o(S)$ da la cota superior de (II).

**Elección y cruces. Favorable.** Para el número $N_q$ de filas largas exitosas, la sustitución en una fila y en dos filas disjuntas da
$$
 \mu_q=\mathbb E N_q=(1+O_u(\Delta))s p_q,\qquad
 \mathbb E[N_q(N_q-1)]\le(1+O_u(\Delta))s(s-1)p_q^2 .
$$
Por Chebyshev la probabilidad de $N_q<\mu_q/2$ es $O_u(1/\mu_q+\Delta)$, de coste total esperado $o(S)$ al pagar $M$ por primo omitido. Entre los éxitos de cada primo restante sorteo una fila, con sorteos independientes dados los datos de $R$. Llamo $H_q(x)$ al indicador de que la fila de $x$ es larga y exitosa. Dado $R$ y sus etiquetas, la probabilidad de que dos elecciones contadas toquen $x$ es cero si hay omisión y, en otro caso, $H_q(x)H_{q'}(x)/(N_qN_{q'})$. Acotando los denominadores y promediando sobre las etiquetas se obtiene
$$
 \Pr(\text{ambas tocan }x)\le
 \frac{4\,\mathbb E[H_q(x)H_{q'}(x)]}{\mu_q\mu_{q'}}
 \ll_u\frac1{s_qs_{q'}}\le\frac1{\tau^2qq'}\cdot O_u(1).
$$
Aquí $s_q=n-mq$. Se paga el punto común con el factor $1/w$. No se supone concentración de $N_q$ tras condicionar a un éxito. La suma de los cruces vale en esperanza a lo sumo
$$
 O_u\left(n\tau^{-2}\left(\sum_{q\in Q}q^{-1}\right)^2\right)
 =O_{u,A,\kappa}\left(S\frac{(1+\ell)^2}{\sqrt L}\right)=o(S).
$$
En cada sitio de grado $j$ se tiene $1_{j>0}\ge j-\binom j2$. Así, después del margen y los dos descartes, se puede restar el coste de todas las parejas. Completar cualquier primo omitido con una sola clase solo aumenta la unión. El máximo determinista domina la media de este sorteo. Queda probada la inferior de (II).

## 4. Falsación de la lectura simultánea

Tomo $u=1/4$, $K=L^2$, $R=P$, $m=\lfloor L\rfloor$ y los primos
$$
 \frac n{m+1}<q\le\frac n{m+1/2}.
$$
Hay $N\asymp n/L^3$ por el TNP, cada uno con $s_q\ge q/2$. En total hay $H'\asymp n^2/L^4$ filas largas. La supervivencia $w\to1/4$ y $r(m/L,w)\to r(1,1/4)<1$ pues $\log 4>1$. Pongo $k=\lfloor M(r+\epsilon)\rfloor+1$, eventualmente $\le M$. Por continuidad,
$$
 MD(k/M\Vert w)=(1+o(1))L.
$$
La masa del tipo y la cota exponencial dan $p=\Pr(\operatorname{Bin}(M,w)\ge k)=n^{-1+o(1)}$. Sea $Z$ el número de filas que llegan a ese umbral en el modelo aritmético real. La sustitución da $\mathbb E Z=(1+O_u(\Delta))H'p=n^{1+o(1)}$. Por par ordenado de primos distintos, a lo sumo $n$ parejas de filas se tocan, pues cada sitio especifica una pareja. Entre las parejas de filas distintas, las que no se tocan cuestan a lo sumo $(1+O_u(\Delta))p^2$, las demás $O_u(p^2)$. En consecuencia
$$
 \frac{\operatorname{Var}Z}{(\mathbb E Z)^2}
 \ll_u\frac1{\mathbb E Z}+\Delta+\frac{nN^2}{(H')^2}=o(1).
$$
Con probabilidad tendente a uno algún primo excede el tope. Es compatible con que cada primo por separado falle con probabilidad $O(\exp(-2c_0\sqrt L))$ y con la suma esperada de excesos $o(S)$ del §3. La fuente habla de hasta $n$ filas y su argumento es válido en esa lectura individual.

## 5. Información, constantes y comparación

**Mensajes, §4 de la propuesta. Favorable.** Escribo $B=\max(1,b)$, $y_\pm=B L^{\pm6}$ y proyecto $y_\pm$ sobre $[n^u,n/K]$ para obtener $Y_\pm$. Fijo uno de estos extremos y pongo $R=\{p\in P:p\le Y\}$, $w$ su supervivencia y $v$ la de los primos restantes de $P$. Al truncar el logaritmo normalizado se pierde a lo sumo $(6\ell+\log K)/L$ respecto a $d$. La suma parcial del §2 y la expansión de $\log(1-1/p)$ dan
$$
 v=\frac{\log Y}{L-\log K}+O_u(L^{-2})=d+O_{u,A,\kappa}((1+\ell)/L),\qquad
 w=\frac{uL}{\log Y}+O_u(L^{-2})=z+O_{u,A,\kappa}((1+\ell)/L).
$$
Los productos vacíos valen uno, también en los casos en que $b$ queda fuera de ambas escalas.

Cambiar una etiqueta $p$ altera la puntuación de cualquier palabra y de todo máximo sobre una familia fija en a lo sumo $2\lceil n/p\rceil$. Sobre $p>y\ge2$ la suma de cuadrados cuesta $O(n^2/y)$. En la martingala de medias condicionales al revelar las etiquetas, cada incremento tiene rango de longitud a lo sumo la diferencia correspondiente. La segunda derivada del logaritmo de su generatriz es una varianza bajo cambio exponencial de peso y está acotada por un cuarto de esa longitud al cuadrado. Integrar dos veces, iterar y optimizar en el parámetro da fallo $\le2\exp(-c'y/L^4)$ a tolerancia $S/L$ con $c'>0$ absoluto. Sin etiquetas el fallo es cero.

* En $y_-$ se fija de antemano una palabra por vector revelado, eligiendo un maximizador de $B_R$ con desempate lexicográfico. Si $R$ es vacío basta una. En caso contrario hay a lo sumo $n^{y_-}$ vectores y para codificarlos bastan $\lceil y_-\log_2 n\rceil\le b$ bits eventualmente. Dada la parte revelada, la media de la palabra correspondiente es $vB_R$ por linealidad sitio a sitio. Se concentra $B_R$ y, condicionando, el pago de esa palabra con $y=n^u$. El mejor mensaje logra al menos ese pago.
* En $y_+$ se revelan gratis las etiquetas de $R$. Cada palabra del libro original tiene media condicional a lo sumo $v B_R$. Si quedan etiquetas ocultas, la probabilidad de superar esta cota en $S/L$ para alguna palabra es a lo sumo $2\exp(b\log 2-c'B L^2)=o(L^{-2})$. Si todas se revelan, rige la cota sin error. Se concentra de nuevo $B_R$ con $y=n^u$.

Los costes de fallo en esperanza son $o(S)$ porque la puntuación es $\le n$. Esto permite usar $v\mathbb E B_R$ a ambos extremos con errores uniformes.

**Paso al corte cuadrático. Favorable.** Si $A=1$, entonces $|J_{K/L}(w)-J_\kappa(w)|\le|\log(K/(\kappa L))|=o(1)$. Si $A>1$ fijo, para $T=K/L\to\infty$ se obtiene
$$
 J_T(w)=J_1(w)+(1-w)\log T-F(w)+O(T^{-1/2}),
 \qquad
 v\mathbb E B_R/S=v\ell+vw\log T+vC(w)+o(1).
$$
El producto $vw=\prod_{p\in P}(1-1/p)$ es común a ambos extremos del mensaje. Se puede reemplazar por $u$ y $v$ por $d$ en los términos crecientes, a coste $O_{u,A,\kappa}((1+\ell)^2/L)=o(1)$. Para los términos acotados basta la continuidad uniforme. Sale $f_{n,b}$ del §1. Usar la misma simplificación sin $T\to\infty$ puede perder una constante.

* En $K=L^2$ el valor es $(d+u)\ell+dC(z)+o(1)$ en unidades de $S$. En $K=\lceil\log_2(n+1)\rceil^2$, se tiene $\kappa=(\log 2)^{-2}$ y se añade $-2u\log(\log 2)$, positivo. Para potencia fija $A>1$ el sumando pasa a $-Au\log(\log 2)$. Para $A=1$ cambia asimismo el extremo de $J_\kappa$. Con $u=9/25$, $d=1$ y $A=2$, el control de §6 encierra la constante natural en el intervalo entre $1{,}940$ y $1{,}952$ y la binaria entre $2{,}204$ y $2{,}216$.
* Con $b=0$ se tiene $d=u$, $z=1$ y $f_{n,0}=u(A\ell+\log\kappa+\gamma)$. Si se puede describir todo el prefijo, se alcanza el máximo completo. Aunque el valor truncado $d$ al primer presupuesto suficiente pudiera ser menor que uno, el óptimo ya coincide con el de presupuestos arbitrariamente grandes. Con $b=\lfloor n^{1-a/\ell}\rfloor$, $a>0$ fijo, $d=1-a/\ell+o(1/\ell)$, de modo que la pérdida es $(a+o(1))S$ por continuidad. En general es $o(S)$ exactamente cuando $(1-d)\ell\to0$. Si $d$ se aleja de uno por una subsucesión domina el término creciente. Si tiende a uno la pérdida dividida por $S$ es $(1-d)\ell+o(1)$.
* Un suceso superior común a todos los libros de una palabra daría esa misma cota para el máximo completo. Pero la diferencia entre acceso pleno y cero bits es $((1-u)\ell+O(1))S$ con alta probabilidad. El orden de los cuantificadores es necesario también aquí.

**Alcance para el #688.** En [B-212](../../packets/prueba_extremo/alcance.md) se optimizan puntuaciones separadas en una distribución y una observación distintas. Aquí cada punto cuenta una vez. En [B-206 §6.2](../../packets/precision_alta/informe.md), para comparar con un óptimo global, se conservan sus clases altas y las elegidas hasta $n/L_2^4$, con $L_2=\lceil\log_2(n+1)\rceil$. El resto de la palabra inferior se interpreta con sus pesos comunes. La coincidencia del extremo $n/L_2^2$ no invierte este orden ni obliga a un óptimo a poseer un prefijo típico. En B-217 el número de huecos iniciales es $(u+o(1))n$ con alta probabilidad por la media del producto y las diferencias acotadas. La capacidad total de $Q$ es $O(S(1+\ell))=o(n)$, así que los huecos finales siguen siendo $(u+o(1))n$. Sigue abierta la optimización con todos los primos libres y la cota $1/e$ no cambia.

El siguiente contraste que propongo es revisar la [nota sobre filas largas](centro.md), en particular el paso desde un centro promediado a un solo libro fijo y la separación entre la pérdida aleatoria y la corrección del óptimo. Es una propuesta aparte de este dictamen.

## 6. Fuentes, comprobaciones y relevo

Leí íntegramente las siete fuentes de B-217, las pruebas aplicables de B-215 y el informe de B-206. Revisé el procedimiento, estado, obstáculo, fichas, reservas y relevos, y consulté selectivamente el diario, los antecedentes de intentos y la descripción de B-212. Los resultados sobre mensajes usan las entradas clásicas precisadas en §§2–5. La comparación con B-206 y B-212 acota el alcance. No volví a auditar su cadena general de resultados ni ejecuté Lean. Esta revisión es matemática escrita. La nota de §1 contiene una nueva propuesta, separada del dictamen.

Las huellas SHA-256 de las siete fuentes de la ficha y cuatro referencias adicionales son

~~~text
cd69eee4a32738881739b254981e1fa823c4ad400f3d0e34e7506c98086b234d  research/packets/precision_alta/alcance.md
1accca8ede54b3e0cf8333ef64c994ba4514b5b489fdfe46d7578148c37358d6  research/packets/coste_mensaje/prueba.md
046f8c3eff2104362049bf23af51c77f396e6013d7d61a038a5dcfc494577d25  research/packets/coste_mensaje/alcance.md
8edc5487b21780a4bb3fc540a7c5445e5e77a31a382db97ef2dc5eb31492142c  research/packets/coste_mensaje/verificar.py
aa6f79eb03e3205526e6dc01d48d24d962a0a70dab610f45ff79bac9687c7b75  research/reviews/coste_mensaje/informe.md
f513727a09be0b200301edced9939ec4de586da8de20e53a38d2cf66cd59648a  research/reviews/coste_mensaje/frontera.md
8ea807c9ac78975c322ccf7c8f4212c96521ae668f6a5ab1b44da30bc042d288  research/reviews/coste_mensaje/control.py
f96367735d4d4c3b2468f391318a4e636f2c3247b8d5e6c3d1c03941a25ad826  research/packets/precision_alta/informe.md
c0e333131eef67bb9987f9fe0523800a860e223ad83b43f02e21c785eabb6d8a  research/packets/precision_alta/verificar.py
6575dcce58b57a25ded56f136de33a7fe6afb0d33011fb3abc6f2bbb784837e5  research/reviews/precision_alta/contraste.py
ac7727c0fe497ebe2d23fd0960a1517a0037c5eb31a0b1efacca334a9ec9f937  research/packets/prueba_extremo/alcance.md
~~~

Con Python 3.12.14 ejecuté desde la raíz de la copia estas órdenes, contrastando los códigos de salida, la salida ordinaria y la ausencia de errores en ambos modos.

~~~sh
sha256sum --check research/packets/coste_mensaje/informe.sha256
for f in research/packets/{coste_mensaje,precision_alta}/verificar.py \
         research/reviews/precision_alta/contraste.py \
         research/reviews/{coste_mensaje,frontera_mensaje}/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/frontera_mensaje/control.py
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Los cinco programas dieron 0 con `CONTROL_OK` en el recorrido ordinario y 10 con `VIOLATION:` ante sus mutaciones, con idéntica salida en ambos modos de Python. El manifiesto de B-215 pasó. Su productor reprodujo 246 redondeos, 100 umbrales, seis separaciones estrictas y 38 930 puntuaciones. El control de su revisión reprodujo 3140 colisiones examinadas, 192 casos de sustitución y 1375 casos binomiales. Las mutaciones detectaron el divisor omitido en $n=5$ y las filas escasas en $n=60$. B-206 y su contraste dieron 144 identidades, 625 combinaciones, siete parámetros, 384 conteos, 8190 rangos y 245 comparaciones con 31 fallos de la elección ávida. Sus controles negativos reutilizan una muestra o quitan correcciones a la etiqueta propia y al tope.

El [control nuevo](control.py), SHA-256 `f825c835b48a1baf8ad91dc97c9a63940a009dd4746cd3c53b326d07d5b7bba1`, pasó la inspección estática sin advertencias. Sus salidas son

~~~text
CONTROL_OK extremos (7191, 790, 1686, 2371) márgenes (15, 51, 19, 18) cuadratura (25, 1, 15) centros (167, 7) sucesos (245, 13828511, 82, 932) constantes (1940, 1952, 2204, 2216)
VIOLATION: malla creciente 1/8 125 suma x1000 111 integral x1000 1423
~~~

* El recuento directo se coteja con las capas y los descartes en 2397 cortes, con tres valores de $\tau$ cada uno. Hay 790 contactos $Kq=n$, 1686 divisores contados con repeticiones y 2371 cortes no enteros. Incluye cortes de longitud binaria al cuadrado. Los casos con $K>\sqrt n$ solo verifican las identidades exactas, que descuentan todos los divisores.
* Los logaritmos se encierran con enteros en escala $2^{192}$. Tras extraer potencias de dos, se usa $2\operatorname{atanh}((y-1)/(y+1))$ para $1\le y\le2$. Con $a=(y-1)/(y+1)\le1/3$, la cola desde el término 131 es $\le2a^{131}/(131(1-a^2))\le a^{131}$. Se redondea hacia fuera. Los márgenes usan $L=mD(r\Vert w)$ o $2mD(1\Vert w)$ en saturación, con $m$ hasta $2^{80}$ y $w$ hasta $1-2^{-16}$. Son ensayos locales para $L$ real. Hay 15 casos de moda, 51 del margen inferior y 19 del superior, incluidos 18 contactos con $r=1$ en el umbral exacto entre los casos ensayados.
* Para $n=2^{16}$ se discretiza **el nivel** $t=i/64>w$ con peso $1/64$. En la malla de $m$ se determina hasta qué entero se cumple $mD(t\Vert w)\le L$ mediante la razón racional $(t/w)^i((1-t)/(1-w))^{64-i}$, comprobando la igualdad por potencias si es necesario. Para la integral se usa por separado $(\log(KD(t\Vert w)/L))_+$ y el límite de variación del §2 con $c_0=1/4$. Se prueba también la cola de $F$ con niveles de la derecha. Hay 25 comparaciones hasta $K=65536$. El mutante detiene solo la suma en $m\le L$ como en el intervalo compacto de B-215. En $w=1/8$, $K=125$, la suma truncada y la integral de la misma escalera difieren más de $12/L$. Los enteros impresos son milésimas truncadas.
* Para la nota sobre centros se enumeran 167 sitios y siete parejas de primos, con los centros y los productos cartesianos de clases. Aparte, en $n=2^{20}$ y $w=3/8$ el modelo de sitios independientes tiene 13 828 511 filas largas en los 245 primos del intervalo de §4. La unión de sucesos de libertad total por primo da probabilidad $<0{,}082$ para cada uno, mientras el segundo momento da $>0{,}932$ de que alguno tenga éxito. Es una prueba finita de la distinción de sucesos. La falsación aritmética para el umbral de la propuesta está en §4.
* Para las constantes de §5 se divide $[9/25,1]$ en 1024 intervalos. Se acota la integral de la función decreciente $-\log D$ por los extremos de cada celda. La primera celda de longitud $a$ usa como cota superior $a(2-\log(2a^2))$. Se encierra $\gamma$ entre $H_{1024}-\log 1024-1/1024$ y $H_{1024}-\log 1024$, con $H_j$ la suma armónica. Se evalúa aparte el desplazamiento de base. Estos intervalos certifican constantes, mientras que los límites requieren el argumento escrito.

**Cierre local.** A las 20:17 UTC la referencia local `main` era `d72d0486e8a8ce119f53ffce937433b1ca201409`, versiones 56/8/91. Comparé las once fuentes anteriores entre la base de reserva, mi copia y esa referencia. Las once coinciden byte a byte. El control de diferencias no produjo diagnósticos de espacios, tampoco al contrastar por separado los tres archivos nuevos con `git diff --no-index --check`. El control público de la copia dio «2059 archivos, 383 módulos, 208 lemas y objetivos, 78 investigaciones y 5 reservas. Control local OK.». Dejo al orquestador la integración, el cierre y cualquier decisión de estado.
