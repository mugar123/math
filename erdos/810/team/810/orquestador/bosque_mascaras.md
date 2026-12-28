# Bosques del cubo asociados a un color

28 de diciembre de 2026. Argumento de investigación sobre la información que se necesita para reconstruir una palabra fuera del perfil opuesto. Se permite que el decodificador conozca la fila verdadera, ampliando [la cota para una reconstrucción común](listas_mascara.md). También se permiten codificadores aleatorios con memoria de la palabra entera. Se obtiene una dependencia explícita sin recurrir a eliminación de triángulos.

## Un lema combinatorio

Sea $S\subseteq[n]$. Para cada $x\in S$ se tiene $x\in E_x\subseteq[n]$ y para $x,u\in S$ distintos se cumple
$$
                      u\notin E_x\quad\text{o}\quad x\notin E_u.    \tag{1}
$$
Para cada $x\in S$ elijamos una palabra $r_x$ de $n$ bits sin exigir coherencia entre las palabras escogidas. Las aristas de dirección $x$ del cubo binario unen $w$ y $w\oplus e_x$. A tal arista se le asigna el coste
$$
                   b(w,x)=|\{j\notin E_x:w_j\ne (r_x)_j\}|.
$$
No importa el extremo en que se evalúa el coste. Se ignoran las direcciones fuera de $S$.

**Lema.** Para todo $U\subseteq\{0,1\}^n$ y todo entero $s\ge0$, el número de aristas internas de $U$ de coste a lo sumo $s$ es a lo sumo $(2s+1)|U|$. Si $s=0$ y $U$ no es vacío, la cota mejora a $|U|-1$. En particular las aristas de coste cero forman un bosque. Para $0\le t<1$, con la convención $0^0=1$, se cumple además
$$
               \sum_{\{w,w\oplus e_x\}\subseteq U} t^{b(w,x)}
                  \ \le\ \frac{|U|}{1-t}.                         \tag{2}
$$
Cada arista se cuenta una vez.

**Compresión.** Para una coordenada $j$ sustituimos en $U$ todo vértice con $j$ igual a uno cuyo vecino en esa dirección no pertenezca a $U$ por dicho vecino. Simultáneamente ponemos $(r_x)_j=0$ para todas las $x$. El número de aristas internas de coste a lo sumo $s$ no disminuye para ningún $s$ ni para ninguna dirección. En la dirección $j$ no cambia nada. En la dirección $x\ne j$ se fijan las coordenadas distintas de $x,j$. Antes de comprimir, para cada valor de $x$ hay un conjunto de posibles bits en $j$ para que el vértice esté en $U$. Hay un tercer conjunto de posibles bits en $j$ para que el coste sea a lo sumo $s$, pues $x\in E_x$. La cantidad de aristas contadas es el tamaño de la intersección de los tres conjuntos. Tras el paso los tres se han convertido en segmentos iniciales de $\{0,1\}$ de los mismos tamaños, por lo que su intersección tiene tamaño máximo. Esto también demuestra monotonía para la suma de (2), pues el peso $t^b$ es decreciente en $b$.

Tras pasar una vez por cada coordenada todas las palabras $r_x$ son cero. El conjunto resultante tiene el mismo tamaño y, si era no vacío, contiene la palabra cero. Identifiquemos ahora cada vértice con el conjunto $T$ de sus unos. Cobramos una arista al extremo que contiene a $x$. El coste es $b_x=|T\setminus E_x|$. Para todo subconjunto de $k$ direcciones candidatas de $S\cap T$ la suma de sus costes es al menos $\binom{k}{2}$ por (1). Por tanto a lo sumo $2s+1$ de las direcciones tienen coste a lo sumo $s$. La palabra cero no recibe ningún cobro.

Para demostrar (2), si $m$ es un entero positivo se tiene
$$
  \sum_{x\in S\cap T} (m-b_x)_+
      \le \max_{k\ge0}\left(km-\binom{k}{2}\right)=\frac{m(m+1)}2 ,
$$
tomando en la suma precisamente las direcciones con $b_x<m$. Por la identidad
$t^b=(1-t)^2\sum_{m\ge1}t^{m-1}(m-b)_+$ se obtiene $\sum_{x\in S\cap T} t^{b_x}\le1/(1-t)$. Esto prueba la cota tras la compresión y por tanto antes de ella.

## Dos estimaciones de información

Todos los logaritmos tienen base dos. Sea $I$ una etiqueta con una familia como en (1) para cada $i$ de su soporte. Condicionado a $I=i$, la variable $X$ tiene cualquier ley en $S_i$. La palabra $W$ es uniforme independiente de $(X,I)$ y $V=W\oplus e_X$. Para un mensaje finito $D$ sin condiciones de independencia se decodifica una palabra $r(I,X,D)$. Si se equivoca en a lo sumo $s$ bits de $W$ fuera de $E_{IX}$ en toda realización, pongamos $L=\log(2s+1)$. Si sólo se exige un número medio de errores a lo sumo $s$, pongamos $L=\log(s+1)+s\log(1+1/s)$, con $L=0$ para $s=0$. En ambos casos
$$
\begin{aligned}
 H(D\mid I,W)+H(D\mid I,V)-H(D\mid I,W,X)
      &\ge H(X\mid I)-1-L,                                          \tag{3}\\
 I(X;D\mid I,W)+I(X;D\mid I,V)
      &\ge H(X\mid I)-2-L.                                          \tag{4}
\end{aligned}
$$
En particular (4) restringe la información sobre la fila aun cuando el codificador utilice mucha aleatoriedad privada.

**Prueba.** Fijemos $i$ y omitámoslo de la notación. Escribamos $p_x=\Pr(X=x)$, $m_w(d)=\Pr(D=d\mid W=w)$, $n_v(d)=\Pr(D=d\mid V=v)$, $h_{wx}(d)=\Pr(D=d\mid W=w,X=x)$. Para cada $d$ aplicamos el lema con $r_x=r(i,x,d)$. Tomemos $a(w,x,d)=1_{b(w,x)\le s}$, $K=2s+1$ en el caso uniforme, y $a(w,x,d)=t^{b(w,x)}$, $K=(1-t)^{-1}$ en el promedio, inicialmente para $0<t<1$.

El cubo con una copia izquierda y una derecha de sus vértices, uniendo cada $w$ izquierdo con los $v=w\oplus e_x$ derechos, es la unión disjunta de dos cubos por paridad. Cualquier subconjunto de vértices de esta unión induce aristas de peso total a lo sumo $K$ veces su tamaño. Aplicando esta cota a los vértices izquierdos de peso $m_w(d)\ge z$ y a los derechos de peso $n_v(d)\ge z$, integrando $0<z<1$ y sumando en $d$, se obtiene
$$
 \sum_{w,x,d}2^{-n}a(w,x,d)\min(m_w(d),n_{w\oplus e_x}(d))\le2K.     \tag{5}
$$
El producto $m_w(d)n_v(d)$ se puede usar igualmente en lugar del mínimo. Descartemos los sumandos con $p_x h_{wx}(d)=0$. La concavidad del logaritmo, bajo la ley real $2^{-n}p_x h_{wx}(d)$, da
$$
 \mathbb E\log\frac{a(W,X,D)m_W(D)n_V(D)}{p_X h_{WX}(D)}\le\log(2K).
$$
Al restar sumandos se obtiene (3) con $L$ sustituido por $\log K-\mathbb E\log a$.

Para (4), apliquemos lo mismo usando el mínimo en (5). Resulta
$$
 \mathbb E\max\left(\log\frac{h_{WX}(D)}{m_W(D)},\log\frac{h_{WX}(D)}{n_V(D)}\right)
      \ge H(X)-1-\log K+\mathbb E\log a.
$$
El mínimo de los dos logaritmos tiene esperanza al menos $-1$. En efecto es el opuesto del logaritmo de $\max(m_W(D),n_V(D))/h_{WX}(D)$, cociente cuya esperanza es a lo sumo dos por la cota del máximo por la suma y la definición de $h$. Sumando se obtiene la afirmación para la etiqueta fija.

En el caso uniforme $a=1$ en la ley real. En el caso de media se promedia primero sobre $i$ y se toma $t=s/(1+s)$ si $s>0$. Entonces $\mathbb E\log a\ge s\log t$, dando el valor indicado de $L$. El caso de media nula es el uniforme con $s=0$. Esto termina la prueba.

## Caso de una tabla arcoíris

Si $p_i$ es el emparejamiento parcial del color $i$ en el soporte $A$, tomamos $S_i$ su dominio y $E_{ix}=\{u\in S_i:A(x,p_i u)=1\}$. La ausencia de rectángulos completos con diagonal de color $i$ es exactamente (1). En particular $X$ y $I$ juntos especifican además la columna $Y=p_I X$. Si una de al menos $\delta n^2$ celdas se elige uniformemente en un tablero con $\le Cn$ colores, $H(X\mid I)\ge\log(\delta n/C)$. Cualquier decodificación con $s=o(n)$ obliga a que ambas sumas de (3) y (4) crezcan sin cota.

Las estimaciones no imponen una contradicción en la tabla. El mensaje literal que da las restricciones de la palabra fuera de $E_{IX}$ puede usar la fila $X$, con coste de orden $\log n$ condicionado a $I,W$ y a $I,V$. Además una palabra decodificada a partir de otro mensaje dependiente de $W$, sin cargar ese mensaje en $D$, en general no es una predicción fija $r(i,x,d)$ para el argumento de compresión. La [cota cualitativa con dos mensajes](entropia_vecino.md) aborda esa otra situación con supuestos de información diferentes.

## Comprobación finita

El [verificador](verifica_bosque.py), ejecutado como `python3 -B verifica_bosque.py`, recorre todas las orientaciones parciales en tres direcciones, todas las predicciones relevantes y todos los subconjuntos de vértices. También incluye 750 pruebas aleatorias con semilla fija en dimensiones cuatro a ocho. Comprueba con enteros la monotonía de las compresiones para cada umbral, la cota del bosque y (2) en tres valores racionales de $t$. La [salida](verifica_bosque.out) corresponde al lema combinatorio, sin comprobación numérica de las desigualdades de información.
