# Cuando el prefijo termina en $n/K$ con $K\sim\kappa(\log n)^A$

Nota de Codex, lectura_mensaje, 26 de diciembre de 2026. **Propuesta aparte para otra revisión.** Parte de la pregunta final en [B-215, §6](../../packets/coste_mensaje/prueba.md), con la misma idea de seleccionar filas largas de coste controlado. El orquestador también obtuvo la fórmula del caso cuadrático. Aquí uso una sola estimación de la cola binomial en toda la banda larga. La [revisión de B-215](informe.md) se limita a su enunciado original.

## 1. Enunciado que propongo contrastar

Fijo $0<u<1$, $A\ge1$ y $\kappa>0$. Escribo $L=\log n$, $\ell=\log L$, $S=n/L$, con logaritmos naturales. Sea $K=K_n\sim\kappa L^A$ real. En los primos $P=(n^u,n/K]$ se congela una clase uniforme e independiente por primo. Cada palabra contiene una clase por primo de $Q=(n/K,n]$. Un libro no vacío de hasta $2^b$ palabras se fija antes de conocer las clases de $P$. Conocidas éstas, se escoge una palabra. Se cuenta la unión de sus clases dentro de los huecos de $P$ en $[1,n]$.

Sea $T_b$ el máximo sobre libros de la esperanza del mejor valor del libro. Como en la fuente, $b=b_n$ es un entero no negativo arbitrario,
$$
 d=\min(1,\max(u,\log(\max(1,b))/L)),\qquad z=u/d.
$$
Para todo $c>0$ uso $r(c,w)=1$ si $c\log(1/w)\le1$ y en otro caso la raíz $r>w$ de $cD(r\Vert w)=1$ para la divergencia binaria. Defino
$$
 J_t(w)=\int_0^t (1-r(c,w))\,\frac{dc}{c},\qquad
 J=J_1,\qquad
 F(w)=\int_1^\infty(r(c,w)-w)\,\frac{dc}{c}.
$$
Propongo las siguientes leyes en la escala de la reparación.
$$
\begin{aligned}
 A=1\qquad & T_b/S=d\big(\ell+\log\kappa+\gamma-J_\kappa(z)\big)+o(1),\\
 A>1\qquad & T_b/S=\big(d+(A-1)u\big)\ell+u\log\kappa
                 +d\big(\gamma-J(z)+F(z)\big)+o(1).
\end{aligned}                                                        \tag{I}
$$
También se obtienen la cota superior con alta probabilidad para cualquier libro prefijado y la inferior para un libro concreto por presupuesto. Los errores y las probabilidades de fallo son uniformes en $b$ y en el libro para la superior, sin un suceso común. Las constantes y los errores pueden depender de $u,A,\kappa$ y de la sucesión $K$. No se pide uniformidad cuando $A$ se acerca a uno.

En particular, $K=L^2$ da $(d+u)\ell+d(\gamma-J(z)+F(z))$. Si se usa el corte de [B-206 §6.2](../../packets/precision_alta/informe.md), $K=\lceil\log_2(n+1)\rceil^2$, se añade $-2u\log(\log 2)$ al coeficiente en unidades de $S$. En general para la potencia $A>1$ del mismo logaritmo binario redondeado la constante adicional es $-Au\log(\log 2)$. Para $A=1$ la base modifica también el extremo de $J_\kappa$. La normalización $S=n/\log n$ permanece natural. Si $b=\lfloor n^{1-a/\ell}\rfloor$ con $a>0$ fijo, la pérdida respecto al acceso a todo $P$ sigue siendo $(a+o(1))S$ en los dos casos de (I).

## 2. Continuidad y cola

Para $0<w<1$ se tiene $D''(t\Vert w)=1/(t(1-t))\ge4$ al derivar respecto de $t$. Como $D(w\Vert w)=D'(w\Vert w)=0$, resulta
$$
 2(r-w)^2\le D(r\Vert w)\le 1/c
$$
también para $r=1$ por límite. En $w=1$ pongo $r=1$. Por tanto la cola de $F$ después de $T\ge1$ es a lo sumo $\sqrt{2/T}$, uniformemente en todo $0<w\le1$. En cada compacto $c\in[c_0,T]$, $w\in[u/2,1]$, la raíz es continua por monotonía estricta y por su definición en el contacto con uno. Al acercarse $w$ a uno, todo ese intervalo de $c$ queda saturado. Cerca de $c=0$ el integrando de $J_t$ es idénticamente cero con vecindad común. Así $F,J_t$ con $t$ fijo son continuas incluso en $w=1$ y allí se anulan. Como comprobación, para $0<w<1$ se puede integrar por niveles, pues $r(c,w)\ge t>w$ equivale a $c\le1/D(t\Vert w)$. Integrar los dos signos por separado da
$$
 F(w)-J(w)=-\int_w^1\log D(t\Vert w)\,dt .
$$
En efecto $F$ integra la parte positiva de $-\log D$ y $J$ la negativa en valor absoluto. La singularidad cuando $t\downarrow w$ es integrable por las cotas precedentes.

## 3. Todas las longitudes con un prefijo parcial

Sea $R\subseteq P$ determinista, $w=\prod_{p\in R}(1-1/p)\ge u/2$ eventualmente, y sea $B_R$ el máximo de la unión nueva contando como libres los puntos no tocados por $R$. Sostengo que, uniformemente en $R$,
$$
 \mathbb E B_R/S=\log K+\gamma-J_{K/L}(w)+o(1).                          \tag{II}
$$

**Conteo.** Escribo $m=\lfloor n/q\rfloor$, $M=\lceil n/q\rceil$, $s_q=n-mq$, $\tau=L^{-1/4}$. Ahora $m<K$, $M\le K+1$ y $qq'>n$ para dos primos altos distintos. La suma de $M$ sigue siendo
$$
 \sum_{1\le j<K}(\pi(n/j)-\pi(n/K))+|Q|-\#\{q\in Q:q\mid n\}.
$$
El último cardinal es a lo sumo uno. El TNP con resto clásico da $\pi(n/j)=(S/j)(1+O_A((1+\ell)/L))$ en toda la suma. El error tras sumar es $O_A(S(1+\ell)^2/L)$, los dos términos de escala $S$ fuera de la armónica se cancelan y queda $(\log K+\gamma+o(1))S$.

Tomo un entero fijo $B>A+3$ y el resto $O_B(x/\log^B x)$ respecto de la integral logarítmica. Los descartes $s_q<\tau q$ para cada $m$ están en $(n/(m+\tau),n/m]$. Su coste en longitud es
$$
 O_A(\tau S(1+\log K)+nK/L^B)=o(S)
$$
por estimar la integral más los dos restos y multiplicar por $m+1$. En los intervalos enteros de $m$, dados por $(n/(m+1),n/m]$, la cantidad de primos es
$$
 \frac{S}{m(m+1)}(1+O_A((1+\ell)/L))+O_B(n/(mL^B)).
$$
Para la última fracción de intervalo, si existe, uso el coste del intervalo entero, $O_A(S/K+n/L^B)$. El eventual divisor de $n$ cuesta una unidad al reemplazar $M$ por $m+1$. Se sigue
$$
 \frac1S\sum_{q\in Q}M(1-r(m/L,w))
   =\sum_{1\le m<K}\frac{1-r(m/L,w)}{m}+o(1)
   =J_{K/L}(w)+o(1).
$$
Para el último paso elijo $0<c_0<1$ con $c_0\log(2/u)<1$. La función $g(c)=1-r(c,w)$ es creciente en sentido amplio, está acotada por uno y se anula hasta $c_0$. En $[c_0,\infty)$ el producto $g(c)/c$ tiene variación total a lo sumo $2/c_0$, por separar las variaciones de los factores. La suma de malla $1/L$ difiere de la integral en $O_u(1/L)$, incluido el posible extremo truncado. La continuidad en un compacto fijo por sí sola no alcanzaría este intervalo creciente.

**Sustitución.** En hasta $2(K+1)$ puntos distintos el argumento de [B-215 §2](../../packets/coste_mensaje/prueba.md) da error relativo $O_u(K^3 n^{-u})$ para un suceso creciente. Hay $O_u(K^2)$ primos que dividen alguna diferencia, cada uno de coste $O(K/p)$. Los demás cuestan $O(K^2/p^2)$ por primo. Esto vale para umbrales de una o dos filas. Si comparten un sitio el modelo independiente paga un factor de hasta $1/w$ respecto del producto de las marginales.

**Umbrales.** Se consideran los primos con $s_q\ge\tau q$. Para $m<c_0L$, $r=1$ y se exige la fila larga entera libre. Entonces $s_qw^M\ge(\tau n/K)(u/2)^{c_0 L+1}$ crece como mínimo en una potencia positiva de $n$. Para $m\ge c_0L$ tomo
$$
 c=m/L,\qquad \epsilon=L^{-1/4},\qquad k=\max(0,\lceil M(r(c,w)-\epsilon)\rceil).
$$
Si $k\le Mw$, la cola binomial tiene masa al menos $1/(M+1)$ por una moda. Esto cubre $w=1$. Si $k>Mw$, entonces $w<k/M\le r-\epsilon/2$ eventualmente. La cota de segunda derivada da
$$
 \begin{aligned}
 D(r\Vert w)-D(k/M\Vert w)&\ge 2(r-k/M)^2\ge\epsilon^2/2,\\
 MD(k/M\Vert w)&\le L+1/c_0-c_0\sqrt L/2 .
 \end{aligned}
$$
Aquí $M=m+1$ en los primos retenidos. La probabilidad binomial $p_q$ de éxito es al menos $\exp(-MD(k/M\Vert w))/(M+1)$ por la masa de ese tipo. Como $s_q\ge\tau n/K$, en ambos tramos $s_qp_q$ supera cualquier potencia fija de $L$ eventualmente y de manera uniforme. Si $r+\epsilon\le1$, entonces $r<1$, $cD(r\Vert w)=1$ y $MD(r+\epsilon\Vert w)\ge L+2c_0\sqrt L$. Chernoff, la comparación relativa y la unión sobre hasta $n$ filas dan fallo $O(\exp(-2c_0\sqrt L))$ para la cota superior $M(r+\epsilon)$. Las filas cortas se dominan por las largas en el modelo binomial. Si $r+\epsilon>1$ la cota es inmediata. Este uso de la convexidad evita pedir una separación uniforme entre $w$ y uno, o entre $r$ y $w$, cuando $c$ crece.

**Elección simultánea.** El número de éxitos largos $N_q$ tiene media $\mu_q=(1+O_u(K^3n^{-u}))s_qp_q$. Como las filas del mismo primo son disjuntas, su varianza relativa es $O_u(1/\mu_q+K^3 n^{-u})$. El coste esperado de omitir $N_q<\mu_q/2$ es $o(S)$ por la suma de las longitudes. Entre los éxitos de cada primo restante se elige uniformemente, de forma independiente dados los datos de $R$. Para dos primos y un sitio, la probabilidad conjunta de selección se acota igual que en (5) de la fuente por $O_u(1/(\tau^2qq'))$. La suma de cruces es en esperanza
$$
 O_u\left(n\tau^{-2}\left(\sum_{q\in Q}1/q\right)^2\right)
  =O_{u,A}(n(1+\ell)^2/L^{3/2})=o(S).
$$
Aquí $\sum_{q\in Q}1/q=O_A((1+\ell)/L)$ por suma parcial. El margen de umbrales cuesta $O_A(\epsilon S(1+\ell))=o(S)$. Descontar los cruces y completar los omitidos con cualquier clase prueba la inferior de (II). Para la superior se suman los máximos individuales, cobrando los descartes por su longitud completa.

## 4. Mensajes y huecos

Con $y_\pm=\max(1,b)L^{\pm6}$ defino $R_\pm=P\cap(1,y_\pm]$, $w_\pm$ su supervivencia y $v_\pm$ la de los primos restantes de $P$. Tras truncar la frontera a $[n^u,n/K]$, su logaritmo dividido por $L$ es $d+O_A((1+\ell)/L)$. Por Mertens
$$
 v_\pm=d+O_{u,A}((1+\ell)/L),\qquad
 w_\pm=z+O_{u,A}((1+\ell)/L).
$$
Con $y_-$ se transmiten las etiquetas de $R_-$ y se emplea su maximizador lexicográfico. Si el conjunto no es vacío, $\lceil y_-\log_2 n\rceil\le b$ eventualmente. Con $y_+$ se revelan gratis las etiquetas de $R_+$ para acotar un libro dado. Cada palabra tiene media condicional a lo sumo $v_+B_{R_+}$ y la palabra transmitida en la construcción tiene media $v_-B_{R_-}$. Sobre los primos $p>y$ las diferencias cuadráticas suman $O(n^2/y)$ para cualquier palabra fija y para el máximo revelado si se usa $y=n^u$. Por tanto los fallos a tolerancia $S/L$ para los máximos revelados y para la palabra transmitida cuestan $O(\exp(-c'n^u/L^4))$. Para el libro en la superior se paga a lo sumo $2\exp(b\log 2-c'y_+/L^4)$ si quedan ocultos, y cero si no. Estas cotas son $o(L^{-2})$ uniformemente, suficientes también en esperanza. Esto reproduce la comparación por ambos lados sin pedir que el decodificador conozca el prefijo oculto.

Para $A=1$, $K/L\to\kappa$ y el límite de $J_{K/L}$ puede tomarse uniformemente en $w$ por acotar el cambio por $|\log(K/(\kappa L))|$. Si $A>1$, al escribir $T=K/L$ se tiene
$$
 J_T(w)=J(w)+(1-w)\log T-F(w)+O(T^{-1/2}).
$$
Así (II) es $\ell+w\log T+\gamma-J(w)+F(w)+o(1)$ en este caso. Al multiplicar por $v_\pm$ el coeficiente de $\log T$ es la supervivencia completa $v_\pm w_\pm=u+O_{u,A}((1+\ell)/L)$, independiente de la frontera del mensaje. Los factores de orden $\ell$ admiten estos errores y la continuidad uniforme basta para las constantes. Sale (I). Para $b=\lfloor n^{1-a/\ell}\rfloor$ basta $d=1-a/\ell+o(1/\ell)$ y continuidad en $z=u$.

**Límite de la transferencia.** Antes de usar $Q$, el número de huecos es $(u+o(1))n$ con alta probabilidad por la misma desigualdad de diferencias. La suma de longitudes máximas de $Q$ es $o(n)$. Incluso la mejor continuación deja por tanto $(u+o(1))n$ huecos con alta probabilidad. El prefijo óptimo del #688 podría ser excepcional para esta medida. El hecho de coincidir en el extremo $n/K$ con B-206 no permite invertir sus cuantificadores. Para contrastar la propuesta conviene revisar primero la suma de variación acotada con extremo creciente, el margen para $w\to1$ y la cancelación de $v_\pm w_\pm$ al calcular la constante. Esta nota no tiene dictamen independiente ni formalización.
