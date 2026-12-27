# B-223 · Qué gana un centro común con un prefijo aleatorio congelado

**Dictamen favorable a (1)–(11) y a la implicación del §7 de [centro.md](../frontera_mensaje/centro.md).** La existencia de las listas de ese criterio sigue abierta. Para $\log K\sim\lambda\sqrt{\log n}$ con $0<\lambda<\infty$, el mejor centro común en el bloque largo gana $(u\lambda^2/2+o(1))n/\log n$ frente al sorteo independiente de las clases de ese bloque. Las desigualdades admiten el mismo término para el óptimo sin restricción de centro. El signo de la comparación con el centro en tamaños finitos puede variar.

Lectura independiente de Codex, agente `lectura_centro`, 26 de diciembre de 2026. La nota es de `lectura_frontera`. Se apoya en [B-217](../frontera_mensaje/informe.md), que revisó la [extensión de lectura_mensaje](../coste_mensaje/frontera.md) de la [prueba corregida de B-215](../../packets/coste_mensaje/prueba.md), de Opus y el orquestador. He usado las retiradas de su §6. La geometría del centro aparece también en [B-209, bloque III](../../packets/cola_exacta/alcance.md). Aquí basta contar sus puntos fuera del centro.

## 1. Pregunta de contraste y orden de las decisiones

Fijo $0<u<1$ y dejo crecer el entero $n$. Escribo $L=\log n$, $\ell=\log L$, $S=n/L$, $H=L^4$, $K\ge H$ real, $t=\log K$, $x=t/L=o(1)$, $h=4\ell/L$. Todos los logaritmos son naturales salvo indicación. Se trabaja en $[1,n]\cap\mathbb Z$ con los primos
$$
 P=(n^u,n/K],\quad Q_1=(n/K,n/H],\quad Q_0=(n/H,n],\quad Q=Q_1\cup Q_0 .
$$
En $P$ las clases son uniformes, independientes y quedan congeladas. Llamo $Z$ al conjunto de sus huecos y $\omega=\prod_{p\in P}(1-1/p)$, de modo que $\mathbb E|Z|=\omega n$. Cada palabra prescribe exactamente una clase por primo disponible. Un libro no vacío de hasta $2^b$ palabras, con $b\ge0$ entero, se fija antes de sortear $P$. Una vez conocido $P$ se elige una sola palabra y cada punto cubierto de $Z$ cuenta una vez.

Para un libro corto $\mathcal B$ sobre $Q_0$ y un conjunto de clases largas de unión $U$ escribo
$$
 X(\mathcal B,U,Z)=\max_{\sigma\in\mathcal B}|Z\cap(U\cup U_\sigma)|,
 \qquad G_b(U)=\max_{\mathcal B}\mathbb E_P X(\mathcal B,U,Z),
$$
donde $U_\sigma$ es la unión corta. Así $T_b^0=G_b(\varnothing)$. Para precisar la comparación, sea $T_b^c=\max_{1\le a\le n}G_b(U_a)$, con $U_a$ la unión de las clases de $a$ en $Q_1$. Cada candidato tiene un centro común a todas las palabras. En (2) y (9), $T_b^{\rm al}=\mathbb E_U G_b(U)$ para clases de $Q_1$ independientes, uniformes, comunes al libro e independientes de $P$. La preparación del libro corto puede usar $U$. En $T_b$ se optimiza el libro sobre $Q$ y las clases de $Q_1$ pueden variar entre sus palabras. Por inclusión, $T_b^c,T_b^{\rm al}\le T_b$. Los errores asintóticos son uniformes en el entero $b$ para cada $u$ y sucesión admisible $K$. Se permiten oscilaciones de $K$ con esas restricciones.

Mi primer ensayo fue recomponer las pérdidas al proyectar y al extender el libro óptimo corto. Intenté refutar la uniformidad con presupuestos extremos, $K$ oscilante, $Q_1$ vacío o de masa muy pequeña y el intercambio de esperanza y máximo en $G_b$. El criterio de parada era reconstruir ambas cotas a las escalas propuestas y la implicación condicional, o aislar la primera desigualdad que falla. La escala $S$ importa en [B-119](../../packets/reparar/alcance.md), donde la optimización también alcanza las clases inferiores.

## 2. Productos, longitudes y máximo corto

**(4), favorable incluso sin una cota inferior para la masa de $Q_1$.** Uso el teorema clásico de los números primos en la forma $\pi(y)=\operatorname{Li}(y)+O_A(y/\log^A y)$ para cada $A>1$ fijo. Integrando $d\pi(y)/y$ por partes en $(l,r]$ con $n^u\le l\le r\le n$, el error es $O_{u,A}(L^{1-A})$ y el término principal es $\log(\log r/\log l)$. La suma de $1/p^2$ cuesta $O(n^{-u})$ incluso sobre todos los enteros mayores que $n^u$. Con $A=5$ basta el error más débil de la fuente. Poniendo $\rho=\sum_{Q_1}1/q$, $\nu=1-\prod_{Q_1}(1-1/q)$ y $D_1=|Q_1|$, obtengo
$$
 D_1\ll S/H,\qquad
 \rho=\log\frac{1-h}{1-x}+O_u(L^{-3}),\qquad
 \nu=\frac{x-h}{1-h}+O_u(L^{-3}),\qquad
 \omega=\frac{u}{1-x}+O_u(L^{-3}).
$$
Estos errores son absolutos. Como $h\le x$, se tiene $0\le\nu\le\rho\ll x$. Si $K=H$, ambas masas son cero exactamente. Un primo en $n/K$ pertenece a $P$ y uno en $n/H$ queda fuera de $Q_0$. Eventualmente $n/K>\max(\sqrt n,n^u)$ y $2(K+1)<n^u$, pues $t=o(L)$.

**Extremizador binomial.** Para $0<w<1$ uso
$$
 D(s\Vert w)=s\log(s/w)+(1-s)\log((1-s)/(1-w)),\qquad
 r(c,w)=\max\{s\in[w,1]:cD(s\Vert w)\le1\}.
$$
Se prolonga en $s=1$, y $r(c,1)=1$. Defino $J_T(w)=\int_0^T(1-r(c,w))\,dc/c$ y $C(w)=\gamma-J_1(w)+\int_1^\infty(r(c,w)-w)\,dc/c$, con $\gamma$ de Euler. La derivada de $D$ en $s=w$ es cero y la segunda es $\ge4$. Luego
$$
 D(s'\Vert w)-D(s\Vert w)\ge2(s'-s)^2\quad(w\le s\le s'\le1).
$$
La raíz se satura en uno exactamente para $c\log(1/w)\le1$. En el resto hay una sola raíz a la derecha de $w$. Se obtiene continuidad en el contacto y, para $c$ acotado, saturación uniforme al tender $w$ a uno. En $w\in[u/2,1]$ se puede fijar $0<c_0<1$ con $c_0\log(2/u)<1$ y $r=1$ hasta $c_0$. Además
$$
 0\le r(c,w)-w\le(2c)^{-1/2},\qquad
 0\le E_T(w):=\int_T^\infty(r(c,w)-w)\frac{dc}{c}\le\sqrt{2/T}.
$$
Así $C$ es uniformemente continua, $C(1)=\gamma$ y para $T\ge1$
$$
 \log T+\gamma-J_T(w)=w\log T+C(w)-E_T(w).
$$

**Antecedente (II) de B-217.** Reconstruyo la parte usada para $V=H$ o $V=BL$ con $B>1$ fijo. Ahora las filas cortas corresponden a $q>n/V$ y $R\subseteq P$ es determinista, con $w=\prod_R(1-1/p)\ge u/2$ eventualmente. En $m=\lfloor n/q\rfloor<V$, $s_q=n-mq$ y $M=\lceil n/q\rceil$ hay $s_q$ filas de longitud $m+1$ y las otras tienen longitud $m$. Puede ser $M>V$. Para $j_0=\lceil V\rceil-1$ la capacidad es
$$
 \sum_{n/V<q\le n}M=
 \sum_{j=1}^{j_0}\pi(n/j)-j_0\pi(n/V)+\pi(n)-\pi(n/V)
 -\#\{q>n/V:q\mid n,\ q\ {\rm primo}\}.
$$
La última corrección incluye $q=n$ y cuesta a lo sumo uno. Con $\log(n/j)=L+O(1+\ell)$ y la suma armónica resulta, en unidades de $S$,
$$
 \log V+\gamma+O\left(V^{-1}+(1+\ell)^2/L\right).
$$
Esto vale también para $1\ll V\le L$ con $V\to\infty$. El coste en longitud de $s_q<\tau q$, $\tau=L^{-1/4}$, se obtiene en $(n/(m+\tau),n/m]$. Sumando la integral y los dos restos del teorema con $A=9$ se paga $O(\tau S(1+\ell)+nV/L^9)=o(S)$. En la banda completa $(n/(m+1),n/m]$ el conteo ponderado por $m+1$ es $S/m+O(S(1+\ell)/(mL)+n/L^9)$, y la última banda parcial cuesta $O(S/V+n/L^9)$. La función $(1-r(c,w))/c$ tiene variación total $\le2/c_0$, pues el numerador crece de cero a lo sumo a uno y $1/c$ decrece desde $1/c_0$ en el soporte. La suma de malla $1/L$ aproxima la integral con error $O_u(1/L)$ incluso con extremo variable. Queda
$$
 \sum_{n/V<q\le n} M r(m/L,w)/S=\log V+\gamma-J_{V/L}(w)+o(1). \tag{A}
$$

Para justificar que (A) mide una unión, considero un suceso creciente en los indicadores de libertad de $k\le2(V+1)$ sitios distintos. Sustituyo una máscara de impactos de $p\in R$ por elecciones independientes de probabilidad $1/p$ en los sitios, condicionando a las restantes máscaras. Si sin impactos el suceso falla, las dos medias son cero. En otro caso ambas son $\ge1-k/p$, de modo que la distancia de variación total $\delta_p$ cuesta a lo sumo un factor $1+\delta_p/(1-k/p)$ en ambos sentidos, también al promediar. A lo sumo $\binom k2/u$ primos dividen alguna diferencia y para ellos basta $\delta_p\le k/p$. En los demás solo hay exceso positivo de la ley real en los impactos simples, de total $(k/p)(1-(1-1/p)^{k-1})$. Así la comparación con libertades independientes de parámetro $w$ tiene error relativo $O_u(V^3 n^{-u})$ para una o dos filas. Dos filas de un primo son disjuntas si difieren. Para dos de primos distintos hay a lo sumo un sitio común. En el modelo independiente se condiciona al indicador de libertad del sitio común y las probabilidades de éxito se multiplican. Por monotonía la segunda es máxima cuando ese sitio está libre y por tanto es a lo sumo su marginal dividida por $w$ en ambos estados de probabilidad positiva. La conjunta cuesta a lo sumo $1/w$ veces el producto.

En las filas máximas retenidas exijo libertad total para $m<c_0L$, y para $m\ge c_0L$ exijo $k_q=\max(0,\lceil M(r(m/L,w)-\epsilon)\rceil)$ libertades con $\epsilon=L^{-1/4}$. Sea $p_q$ la probabilidad binomial. En el primer tramo $p_q\ge(u/2)^{c_0L+1}$. En el segundo, si $k_q\le Mw$ la cola incluye una moda, con masa $\ge1/(M+1)$, también en $w=1$. En caso contrario $k_q/M\le r-\epsilon/2$ eventualmente, y la convexidad anterior con $m\le M\le m+1$ da
$$
 MD(k_q/M\Vert w)\le L+1/c_0-c_0\epsilon^2 L/2 .
$$
La masa de $k_q$ a parámetro $k_q/M$ es $\ge1/(M+1)$ por ser moda. El cambio a parámetro $w$ la multiplica por $\exp(-MD(k_q/M\Vert w))$. Por tanto $\tau(n/V)p_q$ supera cualquier potencia fija de $L$. En la superior, si $r+\epsilon\le1$, entonces $MD(r+\epsilon\Vert w)\ge L+2c_0\sqrt L$. En el modelo independiente cada fila de longitud menor que $M$ queda dominada al añadirle los indicadores que faltan hasta $M$. Optimizar la generatriz binomial da probabilidad $\le\exp(-L-2c_0\sqrt L)$, antes de la comparación relativa. Se unen las $\le n$ filas de **un primo** y se cobra el exceso esperado pagando $M$ por fallo. La suma total de ese coste es $O(S(1+\ell)\exp(-2c_0\sqrt L))=o(S)$. Si $r+\epsilon>1$ basta $M$. El margen cuesta $O(\epsilon S(1+\ell))=o(S)$.

Para una lista prefijada de $s$ clases máximas en un primo, el número $N_q$ de éxitos tiene media $\mu_q=(1+O_u(V^3 n^{-u}))s p_q$ y segundo momento factorial $\le(1+O_u(V^3 n^{-u}))s(s-1)p_q^2$ por disjunción. Omitir los casos $2N_q<\mu_q$ cuesta como probabilidad $O_u(1/\mu_q+V^3 n^{-u})$. Entre los éxitos restantes se sortea una clase por primo, independientemente dados los datos de $R$. En un sitio $y$ la probabilidad de selección doble se acota por cuatro veces la probabilidad de éxito de ambas filas de $y$, si están en las listas, dividida por $\mu_q\mu_{q'}$. Se acotan primero los denominadores y después se olvida la condición de retención. Por tanto el coste por sitio es $\ll_u 1/(ss')$. En (A) se usan $s=s_q\ge\tau q$. Así el coste esperado de cruces es
$$
 O_u\left(n\tau^{-2}\Big(\sum_{q>n/V,\ q\le n}1/q\Big)^2\right)
 =O_{u,B}\left(S(1+\ell)^2/\sqrt L\right)=o(S)
$$
con suma sobre primos. Las omisiones cuestan $o(S)$ al pagar $M$ por primo. Restar todas las parejas basta por $1_{j>0}\ge j-\binom j2$ en cada grado $j$. El máximo domina la media de la selección y se completa cada primo omitido sin perder puntuación. Concluyo que el máximo $B_R$ de unión nueva sobre los huecos de $R$ cumple $\mathbb E B_R/S=\log V+\gamma-J_{V/L}(w)+o(1)$ uniformemente en $R$. La prueba permite $R$ vacío y no exige que todos los primos alcancen su umbral en la misma realización.

**(5), favorable para presupuestos arbitrarios.** Pongo
$$
 d=\min(1,\max(u,\log(\max(1,b))/L)),\quad
 \bar d=\min(d,1-x),\quad z=u/d,\quad\bar z=u/\bar d .
$$
Para $y_\pm=\max(1,b)L^{\pm6}$ sea $Y_\pm$ su proyección sobre $[n^u,n/K]$. Por la contracción al proyectar, $|\log Y_\pm/L-\bar d|\le 6\ell/L$ incluso si $b$ excede toda descripción. En $R_\pm=\{p\in P:p\le Y_\pm\}$ las supervivencias revelada $w_\pm$ y oculta $v_\pm$ satisfacen por la misma suma parcial
$$
 w_\pm=\bar z+O_u(\ell/L),\qquad v_\pm=\bar d/(1-x)+O_u(\ell/L),\qquad w_\pm v_\pm=\omega .
$$
El extremo superior de la proyección es $1-x$ en la escala logarítmica. Reemplazarlo aquí por uno podría perder un término de orden $x\ell$.

En $y_-$ se almacena una palabra maximizadora por vector de etiquetas reveladas, con desempate fijo. Si $R_-$ es vacío basta una palabra. En otro caso $\lceil y_-\log_2 n\rceil\le b$ eventualmente, suficiente para los $\le n^{y_-}$ vectores. La esperanza condicionada de la palabra transmitida es $v_- B_{R_-}$ por linealidad. En $y_+$ se revelan gratis las etiquetas de $R_+$. Para cada palabra prefijada la esperanza condicionada es $\le v_+B_{R_+}$. Para acotar el máximo, cambiar una etiqueta $p$ mueve a lo sumo $2\lceil n/p\rceil$ sitios, también al maximizar sobre una familia fija. Sobre $p>y\ge2$ la suma de cuadrados es $O(n^2/y)$. Las diferencias acotadas dan, a tolerancia $S/L$, fallo $\le2\exp(-c y/L^4)$ con $c>0$ absoluto. En efecto al revelar las etiquetas independientes cada incremento de la martingala tiene rango de longitud a lo sumo la diferencia correspondiente. La segunda derivada de su logaritmo de generatriz es una varianza bajo cambio exponencial de pesos y se acota por un cuarto del cuadrado de esa longitud. Integrar, iterar y optimizar da dicha cota. Si quedan etiquetas ocultas, sus primos exceden $y_+$ incluso si $y_+<n^u$. Unir sobre el libro en $y_+$ cuesta $\le2\exp(b\log 2-c\max(1,b)L^2)=o(L^{-2})$. Si no queda ninguna, la cota condicional es exacta.

Usando que la puntuación nunca supera $n$, resulta
$$
 v_-\mathbb E B_{R_-}\le T_b^0\le v_+\mathbb E B_{R_+}+o(S)
$$
con $V=H$. Como $H/L=L^3$, la derecha normalizada de (A) es $\ell+3w\ell+C(w)+o(1)$. Los errores en $w_\pm,v_\pm$ multiplicados por $\ell$ son $o(1)$ y $C$ es uniformemente continua. Recupero
$$
 \frac{T_b^0}S=\frac{(\bar d+3u)\ell+\bar d C(\bar z)}{1-x}+o(1).
$$
El uso de (II) es lícito porque todo $R\subseteq P$ es también un subconjunto determinista de la banda inferior de aquel lema para $V=H$. En (5) los primos de $Q_1$ quedan fuera tanto de la optimización corta como del prefijo oculto.

## 3. Bloque largo y cruces

**(6) y (7), favorables.** La comparación relativa anterior admite $V=K$ para el paso de sustitución, pues $K^3 n^{-u}=n^{-u+o(1)}$. Hay una comprobación directa de la cola requerida. Para una fila de longitud $a\in[\lfloor H\rfloor,K+1]$ y un primo $p\in P$, los sitios tienen residuos distintos módulo $p$ porque el paso es primo distinto de $p$ y $a<p$. Para cada subconjunto de $j$ sitios la probabilidad de libertad simultánea es
$$
 \prod_{p\in P}(1-j/p)\le\prod_{p\in P}(1-1/p)^j=\omega^j.
$$
Si $N$ cuenta las libertades de la fila, expandir $\prod_y(1+(e^s-1)1_{y\in Z})$ para $s\ge0$ da $\mathbb E e^{sN}\le(1-\omega+\omega e^s)^a$. Al optimizar se obtiene $\Pr(N>a(\omega+\delta))\le\exp(-2a\delta^2)$ por convexidad, con fallo cero si $\omega+\delta\ge1$. Para $\delta=L^{-5/4}$, $a\delta^2\gg L^{3/2}$. La suma sobre **todas** las filas largas, a lo sumo $n^2$, es $o(1/L)$. Es una escala distinta de la cola por primo de (A).

Sea $A_1$ la suma de los máximos individuales largos. La suma de longitudes máximas es $n\rho+O(D_1)=O(n)$. El coste del margen es $O(n\delta)=o(S)$ y el de fallo $o(S)$. Luego $\mathbb E A_1\le\omega n\rho+o(S)$. Para cada prefijo, puntuar la proyección corta del libro y sumar $A_1$ domina el valor ganador original. La proyección sigue prefijada y tiene a lo sumo $2^b$ palabras. Esto da $T_b\le T_b^0+\omega n\rho+o(S)$ incluso si a la parte larga se le concede el máximo individual en cada primo.

**(8), favorable con centro anterior al prefijo.** Fijo un libro corto óptimo y elijo su palabra ganadora con desempate independiente del centro. Si $W$ es el conjunto residual de huecos, $\mathbb E|W|=\omega n-T_b^0$. Para $a$ uniforme independiente y $y$ fijo, la condición $qq'>n$ excluye que dos primos largos dividan la misma diferencia no nula $y-a$. Así
$$
 \Pr_a(y\in U_a\setminus\{a\})
 =\frac1n\sum_{q\in Q_1}
 \left(\left\lfloor\frac{y-1}{q}\right\rfloor+
       \left\lfloor\frac{n-y}{q}\right\rfloor\right)
 \in[\rho-2D_1/n,\rho].
$$
Cada sumando cuenta la clase de $y$ menos uno, de ahí ambos extremos, incluso si $q\mid n$. Sumando en $W$ y tomando ambas esperanzas,
$$
 T_b^0+\rho(\omega n-T_b^0)-2D_1
 \le T_b^0+\mathbb E_a\mathbb E_P|W\cap(U_a\setminus\{a\})|
 \le T_b^c\le T_b.
$$
Algún $a$ fijo alcanza al menos el promedio de la esperanza en $P$. Se puede agregar la misma elección larga a todas las palabras. Ese centro puede depender de $n,b$ y del libro. Las parejas incidentes al centro no se restan una por una.

**(9), favorable con el orden del §1.** Para el mismo $W$ independiente de $U$, $\mathbb E_U |W\cap U|=\nu|W|$, que da la inferior. Fijado $U$, el mejor libro corto permite a lo sumo $T_b^0$ de puntuación corta media y la unión larga aporta a lo sumo $\omega|U|$ en media sobre $P$. Como $\mathbb E_U|U|=n\nu$,
$$
 T_b^0+\nu(\omega n-T_b^0)\le T_b^{\rm al}\le T_b^0+\omega n\nu.
$$
El exceso esperado de incidencias largas sobre la unión larga en los huecos de $P$ es exactamente $\omega n(\rho-\nu)$. Es una cantidad distinta del coste total de restringir el libro. Los cruces con las clases cortas aún pueden intervenir.

## 4. Precisión de las fórmulas

**(10), (1) y (2), favorables en sus respectivos dominios.** Denoto $g(v)=-\log(1-v)$ y
$$
 M_b=\frac{(\bar d-u)\ell+\bar d C(\bar z)+uL g(x)}{1-x}.
$$
Sustituyendo (4) y (5) en (7) se obtiene $M_b+o(1)$ como superior en unidades de $S$, porque $0\le g(h)-h\le h^2/(2(1-h))$ y $Lh=4\ell$. El extremo inferior de (8) pierde a lo sumo $\rho T_b^0/S+2D_1/S=O_u(x\ell)+o(1)$. Así se precisa el signo del error de (10),
$$
 M_b-O_u(x\ell)-o(1)\le T_b^c/S\le T_b/S\le M_b+o(1). \tag{B}
$$
En (9) se sustituye $g(x)-g(h)$ por $v=(x-h)/(1-h)$. La identidad $v+h-x=hv$ limita el error adicional en la superior por $O_u(x\ell)$, y la anchura es $\nu T_b^0/S=O_u(x\ell)$. Resulta la expresión de (10) con $L g(x)$ sustituido por $t$ y error bilateral $O_u(x\ell)+o(1)$ para $T_b^{\rm al}/S$. No se divide por $x-h$ en ningún caso.

En el primer término de $M_b$, reemplazar $(\bar d-u)/(1-x)$ por $d-u$ cuesta $O_u(x)$ antes de multiplicar por $\ell$. En el segundo, $\bar d C(\bar z)/(1-x)=dC(z)+o(1)$ uniformemente por $|\bar d-d|\le x$. Si $t=o(L/\ell)$ queda
$$
 \frac{T_b}S=(d-u)\ell+dC(z)+\frac{uL g(x)}{1-x}+o(1),\qquad
 \frac{T_b^{\rm al}}S=(d-u)\ell+dC(z)+\frac{ut}{1-x}+o(1).
$$
La primera fórmula vale asimismo para $T_b^c$. Para $K\sim\kappa L^A$ dentro del dominio, $t=A\ell+\log\kappa+o(1)$ y se recupera (I) de B-217.

Para cada $u$ y sucesión admisible $K$ del régimen de (1) hay errores $\eta_n,\delta_n\to0$, independientes de $b$, tales que la probabilidad de superar su término principal en $\eta_n$ es $\le\delta_n$ para cada libro prefijado. Para cada $b$ existe uno con probabilidad $\le\delta_n$ de quedar por debajo en $\eta_n$. Basta concentrar el valor ganador del libro fijo, incluido el de (8), usando $y=n^u$ y tolerancia $S/L$ en las diferencias acotadas. Esto añade $1/L$ al error normalizado y fallo $\le2\exp(-c n^u/L^4)$. Un suceso superior común a todos los libros de una palabra daría la misma superior para el libro de todas las palabras, que con alta probabilidad gana $((1-u)\ell+O_u(1))S$ respecto de cero bits en ese régimen. En (2) se afirma la media del óptimo condicional.

**(3), favorable para todo $t=o(L)$.** Para $0<x\le1/2$ el coeficiente de $x^k$ en $g(x)/(1-x)$ es el número armónico $H_k\le k$. Esto da
$$
 0\le\frac{g(x)}{1-x}-x-\frac32x^2\le8x^3,\qquad
 \frac{x}{1-x}-x-x^2=\frac{x^3}{1-x}.
$$
Basta que $Lx^3=o(t^2/L)$ y $x\ell/(1+t^2/L)\le\ell/(2\sqrt L)\to0$. Con $G_0=(d-u)\ell+dC(z)+ut$, se obtiene $G_0+3ut^2/(2L)+o(1+t^2/L)$ para $T_b/S$ y $T_b^c/S$, y $G_0+ut^2/L+o(1+t^2/L)$ para $T_b^{\rm al}/S$. La corrección común $ut^2/L$ procede de $\omega$. La diferencia adicional se debe al paso de $\rho$ a $\nu$. Si $t=o(\sqrt L)$, la diferencia normalizada es $o(1)$ sin un signo deducible para el centro frente al sorteo. Si $t\sim\lambda\sqrt L$ se obtiene la constante del encabezamiento. Extrapolar (I) con $A=t/\ell$ y $\kappa=1$ daría solo $G_0$, inferior al óptimo en $3u\lambda^2/2+o(1)$ en unidades de $S$. Si $t/\sqrt L\to\infty$ la diferencia normalizada es equivalente a $ut^2/(2L)$. Los restos permiten alternar regímenes en una misma sucesión.

**(11), favorable en todo $t=o(L)$.** Con una sola palabra la media es $\omega$ multiplicado por el tamaño de su unión. Para $J=\exp(\min(\ell,1/\sqrt x))$, $J\to\infty$, $J\le L$ y $x\log J\le\sqrt x$. En $(n/J,n]$ la capacidad es $(\log J+\gamma+o(1))S$ por las capas de §2. Tras descartar a coste $o(S)$ los $s_q<\tau q$, elijo independientemente una clase máxima por primo retenido. Su probabilidad de tocar un sitio es $\le1/(\tau q)$ y las parejas cuestan $O(S(1+\ell)^2/\sqrt L)=o(S)$ en esperanza. Alguna palabra corta, completada en los descartes, pierde $o(S)$ frente a esa capacidad.

En $(n/K,n/J]$ la cantidad de primos es $O(S/J)$ y la masa recíproca es $g(x)-g((\log J)/L)+O_u(L^{-3})=O(x)$. La capacidad difiere de $n$ veces esa masa en $o(S)$. Añadir las clases de un centro como en (8), ahora con la palabra corta fija y antes de considerar $P$, cuesta a lo sumo $O(S/J+Sx(1+\log J))=o(S)$ frente a dicha capacidad. Puesto que $L g((\log J)/L)=\log J+o(1)$, la unión sin prefijo alcanza $(L g(x)+\gamma+o(1))S$ y la suma de capacidades da la misma superior. Al multiplicar por $\omega$ queda
$$
 T_0/S=\frac{u}{1-x}(L g(x)+\gamma)+o(1).
$$
La elección centrada incluye todo $Q_1$. Para $(d-u)\ell=o(1)$, la misma inferior vale por monotonía y la superior de (B) coincide hasta $o(1)$ porque $\bar d\to u$ y $C(\bar z)\to\gamma$. Se usa aquí únicamente el extremo superior de (B). Para $t\asymp L/\ell$, $\rho\asymp1/\ell$ y $T_b^0/S\asymp_u\ell$, así que el producto que se descuenta en (8) tiene orden uno. Si $d$ se separa de $u$ la prueba sin hipótesis de (11) no resuelve ese margen.

## 5. Criterio final con listas fuera de la unión larga

**Favorable como condición suficiente.** Para cada $B>1$ fijo de una sucesión no acotada, supongo que existen datos deterministas para todo $n$ suficientemente grande en función de $B$, antes de conocer $P$. Sea $U$ la unión de las clases que pasan por un solo centro de $[1,n]$ en $(n/K,n/(BL)]$. Para $q\in(n/(BL),n]$, salvo excepciones de **suma de longitudes máximas** $o(S)$, se requieren listas $\mathcal A_q$ de clases distintas de longitud máxima disjuntas de $U$, con $s_q^*=|\mathcal A_q|\ge n^{1-\delta_{n,B}}$ para una misma $\delta_{n,B}\to0$ en todos los primos incluidos. Con $I_q(y)$ indicador de pertenencia de la fila de $y$ a la lista, se requiere
$$
 \sum_{y=1}^n\left(\sum_{q\ \mathrm{incluido}}I_q(y)/s_q^*\right)^2=o(S). \tag{12}
$$

Para verificar la implicación, aplico (A) con $V=BL$, ahora buscando una inferior sobre las listas. Las excepciones se pagan por su longitud. El margen para $m\ge c_0L$ es $0<\epsilon<1$ **fijo**. El cálculo de §2 solo necesita $1/M\le\epsilon/2$ para dar
$$
 MD(k_q/M\Vert w)\le L+1/c_0-c_0\epsilon^2 L/2
$$
cuando $k_q>Mw$, y se dispone de una moda en el resto de ese tramo. En $m<c_0L$ queda el exponente positivo $1-c_0\log(2/u)$ al pedir libertad total. De aquí $s_q^*p_q\ge n^\beta$ para algún $\beta>0$ con $B,\epsilon,u$ fijos, uniformemente en $R$ y en $q$. Tomar $\epsilon=L^{-1/4}$ sin conocer la tasa de $\delta_{n,B}$ no justificaría ese paso. En caso de $q\mid n$ todas las filas son de longitud $M=m$ y se conserva $m\le M\le m+1$.

La cota de omisiones de §2 da coste esperado $o(S)$ porque la suma de longitudes es $O_B(S(1+\ell))$. La probabilidad de selección doble se acota por
$$
 O_u\left(\frac{I_q(y) I_{q'}(y)}{s_q^*s_{q'}^*}\right).
$$
La suma sobre parejas distintas es $o(S)$ por (12), donde la diagonal es no negativa. El coste del margen es $O_{B,u}(\epsilon S)$, ya que las longitudes en $m\ge c_0L$ suman $O_{B,u}(S)$ por el recuento en bandas del §2. Tomo primero el límite inferior en $n$, luego $\epsilon\downarrow0$. Puedo completar los primos omitidos que tienen lista dentro de su propia lista y los exceptuados con cualquier clase, sin atribuirles ganancia. Esto permite maximizar la contribución corta sobre un dominio fijo para cada vector de etiquetas reveladas. La selección aleatoria solo acreditó una inferior para ese máximo.

En $y_-$ se usa una palabra maximizadora por vector como en (5), con el mismo $U$ agregado a todas. Solo se puntúan en el bloque corto las clases incluidas en las listas. Sus sitios son disjuntos de $U$ y sobreviven a la parte oculta con probabilidad $v_-$. La contribución larga en esperanza es $\omega |U|$. Para $B$ fijo se tiene eventualmente $BL<H\le K$. Hay $O_B(S/L)$ primos centrados. Al quitar el centro de las filas, los demás puntos son disjuntos y la diferencia entre $|U|$ y $n$ veces la suma recíproca es $O_B(S/L)$. Por el teorema de los números primos
$$
 |U|/S=L g(x)-\ell-\log B+o(1).
$$
La contribución corta normalizada es al menos
$$
 \begin{aligned}
 \frac{\bar d}{1-x}\{\ell+\log B+\gamma-J_B(\bar z)\}+o(1)
 &=\frac{\bar d}{1-x}\{\ell+\bar z\log B+C(\bar z)-E_B(\bar z)\}+o(1).
 \end{aligned}
$$
Al sumar se cancela $\log B$ porque $\bar d\bar z=u$. El error al sustituir $\omega$ en el término de tamaño $O(L)$ es $o(1)$. Así
$$
 \limsup_{n\to\infty}\ \sup_{b\ge0}\left(M_b-T_b^c/S\right)
 \le\sqrt{2/B}
$$
por $\bar d/(1-x)\le1$. La superior de (B) usa el corte original $H$. Dejar crecer $B$ a lo largo de la sucesión da el error bilateral $o(1)$ para (10). No se intercambian límites ni se exige un mismo centro para distintos $B$.

## 6. Límites y primer paso pendiente

Para todo el dominio, $\sum_{Q} \lceil n/q\rceil\le n\sum_Q1/q+\pi(n)=o(n)$ por (4) y la misma suma parcial. Las diferencias acotadas aplicadas a $|Z|$ dan $|Z|=(u+o(1))n$ con alta probabilidad. En consecuencia las clases altas dejan todavía $(u+o(1))n$ huecos con alta probabilidad incluso con toda la información. Los $O(S)$ huecos que permitirían la reparación de [B-119](../../packets/reparar/informe.md) se refieren a una asignación elegible, y para excluirlos habría que tratar **todos** los prefijos. En [B-206 §6.2](../../packets/precision_alta/informe.md) se conservan las clases altas de un óptimo global y su parte inferior inicial al aproximar la franja intermedia con pesos comunes. La congelación aleatoria de B-223 no impone ese comportamiento a un óptimo. Ambas preguntas de Erdős 688 siguen abiertas y la cota $1/e$ se mantiene.

El primer paso pendiente del §7 de la fuente es justificar, ya para el centro $1$ y $m$ proporcional a $L$, cuántas clases máximas evitan toda la unión centrada. Habría que controlar además la suma de las longitudes de los primos excluidos y el segundo momento (12) para las listas retenidas. El lema de [B-209 §6](../../packets/cola_exacta/informe.md) se formula para longitudes acotadas con $J_0$ fijo y bajo sus entradas analíticas. Aquí la longitud crece y se necesita abundancia por primo. El dictamen no da por satisfecho el criterio.

## 7. Ensayos exactos y falsación

El [control independiente](control.py) usa enteros y fracciones. Para los libros se ensayan las desigualdades finitas con el corte intermedio $H$ libre, $u=1/5$, $n/K=3$, $P=\{2,3\}$ y los primos altos partidos en $n/H$. En los ocho tamaños $9\le n\le17$ indicados en el programa, todos los primos altos satisfacen $q^2>n$. Incluyo $Q_1$ vacío, contactos con los dos extremos y divisores de $n$. El cálculo finito no exige $H=L^4$.

En cada subconjunto de las seis configuraciones de $P$ se optimiza primero una palabra común. Para añadir un bit se maximiza la suma de dos de los óptimos anteriores sobre todas las biparticiones de ese subconjunto, permitiendo una parte vacía. Esto agota los codificadores porque el primer bit elige una de las dos partes. El programa recupera las palabras y vuelve a puntuar el libro en todos los prefijos. Cuando se fija la unión larga se puede reutilizar un mismo cálculo si se repite esa unión, pero al promediar se conserva cada repetición. Para $n/H=7$ y cero bits los resultados son

| $n$ | $T_0^0$ | Libro corto fijado antes del sorteo largo | $T_0^{\rm al}$ | $T_0^c$ | $T_0$ |
|---|---|---|---|---|---|
| 11 | $1/3$ | $29/21$ | $52/35$ | $5/3$ | $2$ |
| 12 | $2/3$ | $12/7$ | $26/15$ | $5/3$ | $2$ |

En $n=11$, la clase módulo $11$ cubre un solo punto. Si se fija antes de sortear las clases módulo $5,7$, el valor es $1/3+(11/3-1/3)(11/35)=29/21$. Si se conoce su unión larga siempre se puede añadir un punto fuera de ella, lo que da $(11\cdot11/35+1)/3=52/35$. **La mutación cambia el orden de la esperanza y del máximo en cero bits** y exige la igualdad falsa entre esas cifras. En $n=12$ el mejor centro paga el cruce obligado en el propio centro y queda por debajo de $T_0^{\rm al}$. Los dos sentidos de comparación observados son compatibles con (B).

* En los 32 casos de presupuesto se examinan ocho tamaños y $b=0,1,2,3$. Hay 635460 puntuaciones palabra–prefijo al recorrer una vez los productos completos. A cero bits conocer las clases largas ayuda estrictamente en siete tamaños y el sorteo con libro condicional supera al mejor centro en tres.
* Para una fila con $a<p$ y $j$ sitios libres, exactamente $j$ de las $p$ clases reducen la cuenta a $j-1$. El control itera esta ley entera en cuatro ejemplos, comprueba la media y contrasta 478 colas con la comparación relativa del §2. En 458 la probabilidad real supera a la de sitios independientes. La dominación de la generatriz del §3 no implica dominación de todas las colas.
* En las listas, $n=69,71,91$, el centro es $1$, el punto medio o $n$ y se revelan cero, una o dos etiquetas. Se ensayan filas máximas fuera de las clases centradas de $17,19$ y se exige libertad total. Se cuentan 339 listas no vacías, 7005 parejas de filas que se tocan y 1528 omisiones por pocos éxitos, con repeticiones según la prueba. En cada pareja se calcula la probabilidad conjunta por los residuos prohibidos en cada primo revelado y también enumerando las etiquetas. Los 27 casos registran cruces de las elegidas y en 18 hay alguna pareja de probabilidad conjunta mayor que el producto de las marginales. Se contrasta el pago tras truncar los denominadores y la identidad de (12) con diagonal $\sum M/s_q^*$ y el doble de los cruces medios al elegir independientemente una fila por lista.
* En 25 pares racionales $h,x$ se comprueban las cancelaciones y restos de §4, incluidos $x=h$, $x=h+h^2$ y $h$ tan pequeño como $2^{-80}$. Para encerrar $g(v)$ se usa $z=v/(2-v)$ y se suman los términos $2z^k/k$ de índice impar hasta 39, con resto entre cero y $2z^{41}/(41(1-z^2))$. Estos controles prueban identidades y márgenes en ejemplos. Las afirmaciones asintóticas dependen de la prueba escrita.

## 8. Fuentes, comprobaciones y relevo

Trabajé en la rama `r20/lectura_centro`, lote 79, reserva `184750c9680966798e3c850ba8d35abd43e134cdb1bad281d544f8e88bbf97da`. Entre la asignación y la copia solo cambió el catálogo. La copia coincidía al inicio con `main`, sin cambios ni remoto. Leí íntegramente las siete fuentes de B-223 y las siete de B-217, con sus controles. Leí también el informe de B-206, la reparación de B-119 y el enunciado de [RepairLimit](../../../RepairLimit.lean). De B-209 consulté el alcance y las secciones del bloque III. Cotejé procedimiento, estado, obstáculo, fichas, reservas y relevos pertinentes. Consulté selectivamente el diario y los intentos. Los antecedentes sobre optimización libre se usan para delimitar el alcance. No volví a auditar su cadena general ni ejecuté Lean.

Las tres primeras líneas indican respectivamente la asignación, la copia y el cotejo local de `main` a las 20:37 UTC, con las versiones de estado, prioridad y catálogo. Comparé los 17 archivos entre las tres referencias y la copia de trabajo, byte a byte, mediante `git show` y SHA-256. Las once fuentes distintas de las dos fichas concuerdan con las huellas previstas.

~~~text
407ab18861449b91d8cf9b4450ed138cf65acf7c 57 8 93
c9c707f76dd8b17ad68e9520c3195c226df48076 57 8 93
fe4c74c310314c53c58697f95072fa6310ebe350 57 8 96
ef2e447dff201ea5c05a95eaee8fd4c19c5a2fa2dc1b1dcf8d5aafa748d749e6 RepairLimit.lean
c4a1ec7e9d2d7bc681e80e039092aaeed25f888f87d5ba3dbaa1484011768b84 research/packets/cola_exacta/alcance.md
9eb173ed8aff02377de9fab0a9b172ccdf566a3652ab17b5a7a5cf41ff2d629b research/packets/cola_exacta/informe.md
046f8c3eff2104362049bf23af51c77f396e6013d7d61a038a5dcfc494577d25 research/packets/coste_mensaje/alcance.md
1accca8ede54b3e0cf8333ef64c994ba4514b5b489fdfe46d7578148c37358d6 research/packets/coste_mensaje/prueba.md
8edc5487b21780a4bb3fc540a7c5445e5e77a31a382db97ef2dc5eb31492142c research/packets/coste_mensaje/verificar.py
cd69eee4a32738881739b254981e1fa823c4ad400f3d0e34e7506c98086b234d research/packets/precision_alta/alcance.md
f96367735d4d4c3b2468f391318a4e636f2c3247b8d5e6c3d1c03941a25ad826 research/packets/precision_alta/informe.md
1846dfbdff551fdfc3ca89db12e6627479b8780ceb9986a19e92b455dc835a3d research/packets/reparar/alcance.md
545816f639c29732e7cd5a4d172ed600912fe9be3e20714b01ea78717def796f research/packets/reparar/informe.md
8ea807c9ac78975c322ccf7c8f4212c96521ae668f6a5ab1b44da30bc042d288 research/reviews/coste_mensaje/control.py
f513727a09be0b200301edced9939ec4de586da8de20e53a38d2cf66cd59648a research/reviews/coste_mensaje/frontera.md
aa6f79eb03e3205526e6dc01d48d24d962a0a70dab610f45ff79bac9687c7b75 research/reviews/coste_mensaje/informe.md
57284734807e61bd750e38ade23b5518c4986e7b7e30e30ee03474bab0c81f96 research/reviews/frontera_mensaje/alcance.md
7c68b4f7ef8cd71dc4a4ff53e124a00e20f6c7156ec5bd0893f841e900972d4b research/reviews/frontera_mensaje/centro.md
f825c835b48a1baf8ad91dc97c9a63940a009dd4746cd3c53b326d07d5b7bba1 research/reviews/frontera_mensaje/control.py
5f4f9d5e1656ac281ca52ee5598cab4f45ab55b17e24a99e09d4312b5af5e4ab research/reviews/frontera_mensaje/informe.md
~~~

Con Git 2.56.1 y Python 3.12.14 ejecuté desde la raíz de la copia estas órdenes, contrastando automáticamente las salidas y los códigos en ambos modos.

~~~sh
git status --short
git remote -v
git rev-parse HEAD
git rev-parse main
git diff --stat 407ab18861449b91d8cf9b4450ed138cf65acf7c..HEAD
sha256sum --check research/packets/coste_mensaje/informe.sha256
python3 -B - <<'PY'
from subprocess import run
from hashlib import sha256
for f in ('research/packets/coste_mensaje/verificar.py',
          'research/reviews/coste_mensaje/control.py',
          'research/reviews/frontera_mensaje/control.py',
          'research/reviews/lectura_centro/control.py'):
    print(f)
    for args, code, word in (([], 0, 'CONTROL_OK'), (['--self-test'], 10, 'VIOLATION:')):
        a, b = [run(['python3', '-B', *opt, f, *args], capture_output=True)
                for opt in ([], ['-O'])]
        if (a.returncode != code or b.returncode != code or a.stdout != b.stdout
                or a.stderr or b.stderr or word.encode() not in a.stdout):
            raise SystemExit((a,b))
        print(code, sha256(a.stdout).hexdigest())
        print(a.stdout.decode(), end='')
PY
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_centro/control.py
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_centro/control.py
git diff --no-index --check /dev/null research/reviews/lectura_centro/informe.md
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El manifiesto de B-215 coincide. Los cuatro programas dieron salida 0 con `CONTROL_OK` y salida 10 con `VIOLATION:` en las mutaciones, sin errores por el otro canal ni diferencias con optimización. Se reprodujeron los 246 redondeos y 38930 puntuaciones del productor de B-215, los 3140 casos de colisiones de su revisión y los 7191 contrastes de extremos de B-217. Las tres mutaciones anteriores detectan respectivamente el divisor en $n=5$, el denominador de las filas escasas en $n=60$ y la malla truncada en $K=125$. El programa nuevo, SHA-256 `bbb1cf099de9ba4c19c94e5d60c0f85f67d10b2aa74f0300143836b06c199449`, pasó la inspección estática sin advertencias. Sus salidas son

~~~text
CONTROL_OK libros (32, 635460, 7, 3, [(11, ['1/3', '29/21', '52/35', '5/3', '2']), (12, ['2/3', '12/7', '26/15', '5/3', '2'])]) filas (478, 458) listas (27, [7005, 1528, 27, 18, 339]) restos (25, 5)
VIOLATION: orden de elección 11 7 29/21 52/35
~~~

La revisión de diferencias no produjo diagnósticos de espacios en la copia ni al contrastar por separado los dos archivos nuevos con el fichero vacío. En estas dos comparaciones el código 1 de `--no-index` indica la diferencia de contenido. El control público de la copia dio «2083 archivos, 398 módulos, 210 lemas y objetivos, 81 investigaciones y 6 reservas. Control local OK.». Dejo la integración, el cierre y cualquier decisión de estado al orquestador.
