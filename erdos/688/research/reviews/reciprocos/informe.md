# B-183 · Cuatro frecuencias para las listas de la banda inferior

Dictamen matemático independiente de Codex, `lectura_reciprocos`, 26 de diciembre de 2026, sobre [B-176 §6](../../packets/listas_intervalo/informe.md), de `listas_intervalo`.

## 1. Pregunta y prueba de falsación

Para cada entero $n\ge2$ fijo $I=[1,n]\cap\mathbb Z$, $u=37/100$, $v=79/200$, $Q=n^v$, $P=\{p\text{ primo}:n^u<p\le Q\}$, $N=|P|$ y $\alpha=n^{-1/300}$. Cada primo tiene una sola clase libre $b_p$. Las ofertas son $c_p+[0,m_p)\bmod p$ sobre enteros, con $m_p=\lfloor\alpha p\rfloor$ y rotaciones arbitrarias fijadas antes de trasladar. Para $A\subseteq P$ con una clase por primo sean $s_A=\sum_{p\in A}1/p$, $D_A(y)$ el número de aciertos, $B(d)=\binom{\max(d-1,0)}2$, $Z(A)=\sum_{y\in I} B(D_A(y))$ y $w_A=n^{-1}\sum_{y\in I}(D_A(y)-1)_+$.

Reviso la afirmación de que, para **cada** perfil libre de $P$ y cada $L\ge3$ fijo,
$$
 M_n:=\max_A\frac{Z(A)}{n\alpha^3}
 \ \ge\ \frac{1}{3n}\sum_{y\in I}\min(D_P(y),L)B(D_P(y))-o_L(1).
 \tag{16}
$$
El máximo recorre todas las partes de masa $s_A\le (33/500)\alpha$ y todas las elecciones ofrecidas con coordenadas enteras en sus intervalos iniciales a distancia mutua $\ge\sqrt{\log n}$. Incluye la parte vacía. La pregunta para el #688 es si un tope fijo de $M_n$ en cada tamaño grande bastaría para mejorar $1/e$.

Mi primer ensayo es reconstruir (17) admitiendo índices repetidos y comparar después el núcleo obtenido con la ley de la **suma** de dos traslaciones. Intento refutar la extensión a frecuencias de signos diferentes, el cómputo de los modos cero y el paso de ternas a posiciones tras los borrados. El criterio de parada es aislar un primer fallo o verificar la cadena hasta la cota condicional de capacidad, sin suponer el tope buscado.

**Dictamen favorable con el alcance literal de (16).** Reobtengo (17)–(20), (16) y la aplicación de (15). El tope $M_n=O(1)$ sigue siendo una hipótesis. Las propuestas posteriores al dictamen requieren otra lectura. No se usa la cola de §3, la poda de §4, la retención independiente de §5.2 ni §7. De B-176 tomo las definiciones, el recuento (1), la criba aditiva de §2.1, las traslaciones y (12)–(14) de §5.1, la orientación hacia el primo mayor de §5.2 y la comparación de §5.3. Reconstruyo a continuación todos esos pasos para esta subbanda.

## 2. Entradas y escala de los errores

Para $0<a<b$ fijos se tiene
$$
 \sum_{n^a<p\le n^b}\frac1p=\log(b/a)+O_{a,b}(1/\log n),
 \qquad \pi(t)\ll t/\log t\quad(t\ge2).
$$
Verifiqué la cuenta elemental de [B-166 §1](../../packets/poisson_minimo/informe.md), [B-162 §1](../ley_grado/informe.md) y [B-72 §1](../../packets/adversaria/informe.md). En $(m,2m]$ cada potencia prima aporta $\log p$ a $\log\binom{2m}m\le 2m\log 2$, por la diferencia de suelos en los factoriales. Sumar en potencias de dos da $\sum_{p^j\le t}\log p=O(t)$ y separar en $\sqrt t$ da la estimación de $\pi$. Al factorizar $\lfloor t\rfloor!$, el redondeo de $t/p^j$ cuesta $O(t)$, y por comparación integral el logaritmo del factorial es $t\log t+O(t)$. Las potencias con $j\ge2$ cuestan $O(1)$ en la suma ponderada por $1/p^j$, por convergencia de $\sum_{m\ge2}\log m/(m(m-1))$. Así $\sum_{p\le t}(\log p)/p=\log t+O(1)$. La sumación parcial contra $1/\log t$ da la fórmula incluso con el extremo inferior estricto. En particular $N\ll Q/\log n$ y $s_P\to s=\log(79/74)$.

Para cualquier intervalo de $r$ enteros la suma de $\binom{D_A}2$ difiere de $r\sum_{p,q\in A,\ p<q}1/(pq)$ a lo sumo en $\binom{|A|}2$, por el resto chino. Como $\sum_{p\in P}p^{-2}\le n^{-u}s_P$, la identidad $B(d)=\binom d2-(d-1)_+$ da
$$
 Z(A)/n=s_A^2/2-w_A+O(n^{-u}+N^2/n).
$$
Además una terna de primos distintos acierta en a lo sumo un $y\in I$, pues su producto excede $n^{3u}>n$. Esto vale también para las cuaternas. En todo el argumento se mantiene la misma clase por primo.

Para puntos del círculo $\xi_j$ separados por $\delta$ y un tramo $J$ de enteros consecutivos, la criba aditiva da
$$
 \sum_j\left|\sum_{k\in J} z_k e(k\xi_j)\right|^2
 \ll (|J|+\delta^{-1})\sum_{k\in J}|z_k|^2,\qquad e(t)=\exp(2\pi i t).
 \tag{A}
$$
Tras trasladar el soporte de frecuencias a $[0,|J|-1]$, el valor de $|F|^2$ en el centro de un arco de longitud $\delta$ es a lo sumo su media más $2\int|F F'|$ en ese arco. Al sumar sobre arcos disjuntos se usa Cauchy, Parseval y $\|F'\|_2\le2\pi |J|\|F\|_2$. La matriz adjunta tiene la misma norma por dualidad euclídea. Esta es la parte de [B-81 §1](../../packets/maximal/informe.md) que interviene. La densidad de primos en intervalos cortos y la criba de caracteres multiplicativos no son premisas de este dictamen.

## 3. Energía de enteros y cuartas potencias

### 3.1. Comprobación de (17)

Sean $Y$ real grande, $X=[Y,2Y]\cap\mathbb Z$, $T=\lfloor Y^{5/2}/4\rfloor$ y
$$
 K_T(t)=\left|\frac1T\sum_{j=0}^{T-1}e(jt)\right|^2
 =\sum_{|k|<T}\frac{T-|k|}{T^2}e(kt).
$$
Los coeficientes son probabilidades de diferencias. Para $|t|\le Y^{-5/2}$, $T|t|\le1/4$ y el cociente de senos da $K_T(t)\ge4/\pi^2$, también en cero por continuidad. Para $S(k)=\sum_{i\in X}e(k/i)$, la suma del núcleo sobre **todas** las cuaternas ordenadas con argumento $1/i+1/j-1/r-1/l$ es $\sum_{|k|<T}(T-|k|)|S(k)|^4/T^2$. No se quita la diagonal, incluido $i=j=r=l$. Por (A) dual, con separación circular $\ge1/(4Y^2)$ para los recíprocos de $X$,
$$
 \sum_{|k|\le U}|S(k)|^2\ll (U+Y^2)Y\qquad(U\ge1).
$$
Usar $|S|\ll Y$ en $|k|\le Y^2$, incluido cero, cuesta $O(Y^5/T)=O(Y^{5/2})$ en la media de cuartas potencias.

Para $Y^2<k\le T$ escribo $f(t)=k/t$, $\lambda=k/Y^3$, $\eta=\sqrt\lambda$. Se tiene $\lambda/4\le f''\le2\lambda$, $1/Y<\lambda\le1/(4\sqrt Y)$ y $\eta<1/2$. La imagen de $f'$ tiene longitud $O(Y\lambda)$. Las preimágenes de las franjas cerradas $[a-\eta,a+\eta]$, $a\in\mathbb Z$, forman $O(1+Y\lambda)$ intervalos de longitud $\le8\eta/\lambda$. Los enteros en ellos y los extremos de las componentes complementarias cuestan $O((1+Y\lambda)/\eta)$. Sobre cada componente restante se agrupan los enteros consecutivos. Solo se usan pasos $[j,j+1]$ enteramente contenidos en la componente. Entonces $\Delta_j=f(j+1)-f(j)$ es creciente y queda entre $a+\eta$ y $a+1-\eta$ para un único $a$ en ese grupo. La sucesión
$$
 (e(\Delta_j)-1)^{-1}=-\tfrac12-\tfrac i2\cot(\pi\Delta_j)
$$
tiene supremo y variación total $O(1/\eta)$ por monotonía de la cotangente entre polos. Sumar por partes contra $e(f(j+1))-e(f(j))$ cuesta $O(1/\eta)$ por grupo. Un último entero sin paso interior cuesta uno. Se obtiene
$$
 |S(k)|\ll \sqrt{k/Y}+\sqrt{Y^3/k}\ll Y^{3/4}.
$$
Para $k<0$ basta conjugar. El coste restante es $O(Y^{3/2}(T+Y^2)Y/T)=O(Y^{5/2})$. Por la minoración puntual de $K_T$ se prueba (17) con el signo y la tolerancia del autor, sin requerir que $Y$ sea entero.

### 3.2. Comprobación de (18) y de la suma de cuatro modos

Sea $H=\lfloor n^{199/200}\rfloor$ y $h=h_1+h_2$ con $h_i$ uniformes independientes entre $0$ y $H-1$. La identidad exacta es
$$
 \mathbb E e(h t)=e((H-1)t)K_H(t).
$$
En particular su módulo es $K_H$. Para $H=3$, $t=1/4$, la esperanza vale $-1/9$ y el núcleo $1/9$. Esta distinción se respeta en la prueba del autor.

Fijo $a\ne0$ entero, $V_a=\{p\in P:2|a|\le p\}$. Para $X'\subseteq V_a\cap[Y,2Y]$ y $S_{a,X'}(k)=\sum_{p\in X'}e(ka/p)$ se expande su cuarta potencia absoluta con pesos $\mu(k)=(H-|k|)/H^2$ para $|k|<H$. Es la suma de $K_H$ en las diferencias entre dos valores de $a/p+a/q$ con $(p,q)\in (X')^2$. Cuento con multiplicidad. Si $m_b$ es la ocupación de la casilla $[b/H,(b+1)/H)$ módulo uno, dos casillas con distancia circular $r$ en índices dan $H\|t\|\ge\max(0,r-1)$ para la diferencia. Por suma geométrica,
$$
 K_H(t)\le\min\{1,(2H\|t\|)^{-2}\}\ll(1+r)^{-2},
$$
con valor uno en los enteros. Cada correlación $\sum_b m_bm_{b+r}\le\sum_b m_b^2$ por Cauchy y los pesos de los desplazamientos son sumables con constante absoluta.

Las casillas **en la recta** tienen ocupaciones $m'_j$ con $-H\le j\le H$, pues $|a/p+a/q|\le1$. Por tanto $\sum_bm_b^2\le3\sum_j(m'_j)^2$, aun en los extremos y para $a<0$. En una misma casilla real, quitar $a$ deja una diferencia de recíprocos $\le1/(H|a|)\le Y^{-5/2}$ para $Y\le Q$ y $n$ grande, ya que $Q^{5/2}=n^{79/80}=o(H)$. La cota (17) se aplica a la suma de los cuadrados reales. La norma $L^4(\mu)$ de $S_{a,X'}$ queda en $O(Y^{5/8})$. Partiendo $P$ en bloques diádicos disjuntos desde $Q$ hacia abajo, la suma geométrica de estas normas da $O(Q^{5/8})$ también para $S_{a,V_a}$. Así queda (18), incluida la frecuencia $k=0$ del núcleo.

Para $a_i\ne0$ de signos y tamaños cualesquiera,
$$
 \sum_{p_i\in V_{a_i}}K_H\left(\sum_{i=1}^4a_i/p_i\right)
 =\sum_k\mu(k)\prod_{i=1}^4 S_{a_i,V_{a_i}}(k)\ll Q^{5/2}.
 \tag{B}
$$
Basta tomar módulos a la derecha y aplicar Hölder a cuatro factores con exponente cuatro. La suma izquierda contiene posibles repeticiones de primos y coincidencias de modos. Su positividad permite restringirla **después** a cuaternas de primos distintos que efectivamente aciertan. La frecuencia $k$ se distingue de cada modo $a_i$.

## 4. Cuaternas con posición común

Para $y\le n-2H$ de grado libre $d=D_P(y)\ge3$ doy a cada terna peso $\lambda_d=\min(1,L/d)$ y a cada cuaterna $\lambda_d^2$. En estos grados
$$
 \lambda_d\binom d3=\tfrac13\min(d,L) B(d),\qquad
 \lambda_d^2\binom d4=\frac{\lambda_d^2 d(d-3)}{12} B(d)\le\frac{L^2}{12}B(d).
$$
Ambas masas suman $O_L(n)$ por §2. Una terna se ubica en a lo sumo un $y$, por lo que todas sus extensiones a cuaterna tienen peso total $\le(d-3)\lambda_d^2\le L$. El coste de la franja omitida para las ternas **antes** de multiplicar por $\alpha^3$ es $O_L(H+N^2)=o_L(n)$.

Escribo $z_p=(b_p+h-c_p)\bmod p$ en $[0,p)$, $F_p=1_{z_p<m_p}$ y $D'_h(y)=\sum_{p\text{ acierta en }y}F_p$. Expando $F_p$ en $e(ah/p)$ con $|a|\le(p-1)/2$ para $n$ grande. El coeficiente cero es $\theta_p=m_p/p\le\alpha$ y los demás son de módulo $\le1/(2|a|)$ por la progresión geométrica y $|\sin(\pi a/p)|\ge2|a|/p$. Todas las rotaciones y clases libres entran en fases de módulo uno. Para
$$
 R=\sum_{y\le n-2H,\ d\ge3}\lambda_d^2\,\mathbb E\binom{D'_h(y)}4
$$
se ordena cada cuaterna una vez. Al tomar módulos de las esperanzas interviene $K_H$. Los costes por número de modos $a\ne0$ son los siguientes.

| Número | Mayorante para la contribución, con constante dependiente a lo sumo de $L$ | Potencia de $n$ sin logaritmos |
|---|---|---|
| 0 | $n\alpha^4$ | $74/75$ |
| 1 o 2 | $n Q^4 H^{-2}\log^2(2n)$ | $59/100$ |
| 3 | $Q^2\log^3(2n)$ | $79/100$ |
| 4 | $Q^{5/2}\log^4(2n)$ | $79/80$ |

Con cero, uno o dos modos no nulos se usa la masa real de cuaternas. Para uno o dos no nulos, al llevar a denominador común, el numerador es una unidad módulo cada primo activo, de modo que la distancia a un entero es $\ge Q^{-2}$. La afirmación sería falsa para un mismo primo con modos opuestos. Con tres, primero se suman las extensiones del primo cuyo modo es cero al coste $L$ por terna. Fijados los tres modos y los dos primeros primos, las fracciones $a/r$ del tercero están separadas módulo uno por $Q^{-2}$ porque $0<|a|<r$ y los denominadores son primos distintos. Tras sumar una constante, en cada dirección circular se paga a lo sumo un punto cercano más $O((Q^2/H)^2\sum_{j\ge1}j^{-2})=O(1)$. Hay $O(Q^2)$ parejas iniciales. Con cuatro se aplica (B) usando la unicidad de la posición, el peso $\le1$ y la no negatividad. La suma de los mayorantes de coeficientes sobre los modos no nulos cuesta $O(\log(2n))$ por etiqueta.

Todas las potencias son estrictamente menores que $99/100$. La menor holgura es $1/400$ en los cuatro modos. Esto prueba $R=o_L(n\alpha^3)$, la ecuación (19). Usar el número formal de cuaternas en el término de cuatro ceros habría perdido la estimación.

## 5. Las ternas y los borrados

### 5.1. La criba sigue siendo válida con la ley triangular

Para $p\ne q$, condicionado $h_2$ y prescrito un par de coordenadas, la probabilidad en $h_1$ es $1/(pq)+O(1/H)$ por el resto chino. Así $\mathbb E F_p F_q=(1+o(1))\alpha^2$, pues $Q^2/H=o(1)$ y $\theta_p=\alpha+O(n^{-u})$ uniformemente. Por Parseval periódico los coeficientes no constantes de $F_r$ tienen suma de cuadrados $\theta_r(1-\theta_r)\le\alpha$. Sus frecuencias para todos los $r$ están separadas por $Q^{-2}$. Con $h_2$ fijo, Cauchy por primo y (A) en $h_1$ dan, para toda función real $f$,
$$
 \sum_r |\mathbb E f(h)(F_r-\theta_r)|^2\ll \alpha\,\mathbb E|f(h)|^2.
 \tag{C}
$$
Se ha promediado en $h_2$ con Jensen para el cuadrado. El factor de (A) tras la normalización es $O(1+Q^2/H)$. La dual de (C) da $\mathbb E|\sum_r a_r(F_r-\theta_r)|^2\ll\alpha\sum_r|a_r|^2$. Coincide con (12) y basta la versión con constantes absolutas de [B-171, (7)–(8)](../../packets/ofertas_fijas/informe.md). No se invoca la ley auxiliar pendiente de su §6, según su [alcance](../../packets/ofertas_fijas/alcance.md).

Sea $w_{pqr}$ el peso de una terna con orden fijo, cero si está ausente. Entonces $0\le w_{pqr}\le1$ y $\sum w_{pqr}=O_L(n)$. Para $0\le Y_{pq}\le F_p F_q$ común a todos los terceros primos de la pareja, Cauchy en las ternas y (C) dan
$$
 \left|\sum_{p,q,r}w_{pqr}\mathbb E Y_{pq}(F_r-\theta_r)\right|
 \ll_L\sqrt n\left(\alpha\sum_{p,q}\mathbb E Y_{pq}^2\right)^{1/2}
 \ll_L\sqrt n N\alpha^{3/2}=o_L(n\alpha^3).
$$
El redondeo de $\theta_r$ a $\alpha$ cuesta $O_L(n^{1-u}\alpha^2)$. Se recupera (13a), y con $Y_{pq}=F_p F_q$ la media de todas las ternas ofrecidas es $\alpha^3\sum w_{pqr}+o_L(n\alpha^3)$.

Sea ahora $0\le G_p(h)\le F_p$ con $\sup_p\mathbb E G_p=o(\alpha)$. Se admite dependencia de todas las ofertas. Aplico (13a) con $Y_{pq}=G_p F_q$. Si $d_{pq}=\sum_r w_{pqr}$, entonces $d_{pq}\le N$ y $\sum d_{pq}^2=O_L(nN)$. Al reemplazar $F_q$ por $\theta_q$ en el término restante el error es
$$
 \alpha\left|\sum_{p,q}d_{pq}\mathbb E G_p(F_q-\theta_q)\right|
 \ll_L \alpha\sqrt{nN}\left(\alpha\sum_p\mathbb E G_p^2\right)^{1/2}
 \ll_L\alpha^2N\sqrt n=o_L(n\alpha^3).
$$
El término principal es $\le\alpha^2\sup_p\mathbb E G_p\sum w_{pqr}=o_L(n\alpha^3)$. Esta es (14). Basta que $N^2=o(n\alpha^3)$, lo cual implica también $N=o(\sqrt n\alpha)$. Se puede reordenar una vez por cada una de las tres etiquetas al aplicar la cota de unión. No se ha condicionado un suceso de borrado en los éxitos de la terna.

### 5.2. Masa y coordenadas

Escribo $S_h=\sum_p F_p/p$. La criba dual y el redondeo de las medias dan
$$
 \mathbb E(S_h-\alpha s_P)^2\ll \alpha n^{-u}+n^{-2u}\ll\alpha n^{-u}.
$$
Con $t=5/74$, $s< t-t^2/2+t^3/3=39745/607836<33/500$. Hay un margen constante entre $s_P$ y $33/500$ para todo $n$ suficientemente grande. Así $\mathbb P(S_h>(33/500)\alpha)\ll n^{-u}/\alpha=o(\alpha)$. Descartar en ese suceso todas las ofertas está cubierto por (14) con $G_p=F_p1_{\{S_h>(33/500)\alpha\}}$.

Pongo $R_n=\sqrt{\log n}$. Se borra simultáneamente cada $p$ ofrecido si también se ofrece algún primo $q<p$ con $|z_p-z_q|<R_n$. Para la indicadora $G_p$ de ese borrado, una pareja $q<p$ admite a lo sumo $m_q(2\lceil R_n\rceil+1)$ pares de coordenadas en conflicto. La cota del resto chino da
$$
 \mathbb E G_p\ll\sum_{q<p}\frac{\alpha q R_n}{pq}
 \ll\alpha R_n\pi(p)/p\ll\alpha/\sqrt{\log n}=o(\alpha).
$$
Se usó $\log p\ge u\log n$. La orientación es hacia el primo mayor. Funciona aunque el competidor se borre a su vez o sea parte de la misma terna, porque (14) admite la indicadora completa. Toda pareja superviviente satisface la separación exigida en las coordenadas de las ofertas. Cada primo superviviente lleva la única clase $b_p+h\bmod p$.

## 6. Del grado retenido al problema original

Sea $k$ el grado final en $y+h$ para un $y$ contado, igual al número de aciertos originales conservados allí. Para $0\le\lambda\le1$,
$$
 B(k)\ge\lambda\binom k3-\lambda^2\binom k4.
$$
Para $k<3$ ambos lados son cero. Para $k\ge3$, el cociente derecho entre $B(k)$ vale $\lambda k/3-\lambda^2k(k-3)/12$. Para $k=3,4$ alcanza máximo uno en $\lambda=1$. Para $k\ge5$ el máximo se da en $2/(k-3)$ y vale $k/(3(k-3))\le5/6$. La resta es esencial ya para $k=4$, $\lambda=1$.

Con $\lambda=\lambda_d$ se suman las desigualdades. Las posiciones $y+h$ son distintas y pertenecen a $I$, pues $0\le h\le2H-2$. El término cúbico medio tras los borrados vale $\alpha^3\sum w_{pqr}+o_L(n\alpha^3)$ por §5. El término restado se acota superiormente antes de borrar por (19). Incluir de nuevo el tramo final en la suma original cuesta $o_L(n\alpha^3)$ tras la multiplicación. Como toda selección producida es admisible, tomar el máximo y dividir por $n\alpha^3$ prueba (16), con error uniforme en rotaciones y clases.

**Aplicación condicional.** Para cada $n$ suficientemente grande bastaría una familia de rotaciones tal que $M_n\le C+o(1)$ con una misma constante $C\ge0$. Es indispensable el tope en **todas** las partes y elecciones del máximo. Para un perfil libre que minimiza $w_P$, escribo $w_*=\min w_P$. En $d<L$, $B(d)\le (L/2)(d-1)_+$. Conservar solo los $d\ge L$ de (16) y aplicar el recuento de parejas de §2 da
$$
 C+o_L(1)\ge \frac L3\left(\frac{s_P^2}{2}-(1+L/2)w_*\right)-o_L(1).
$$
Por tanto
$$
 \liminf_n w_*\ge w_0:=\frac{s^2/2-3C/L}{1+L/2}.
$$
Se fija $L\ge3$ con $L>6C/s^2$ **antes** del límite. Así $w_0>0$. Para $0<c<u$, una cobertura por una clase de cada primo $n^c<p\le n$ incluye la banda $P$. Su exceso normalizado es al menos $w_*$ por monotonía de $(d-1)_+$ y a lo sumo $-\log c-1+o(1)$ por la masa de los primos y un error de redondeo $\le\pi(n)/n$. Como $1/e<u$ por $e>65/24>100/37$, ningún $c\in(\exp(-1-w_0),u)$ autoriza coberturas en infinitos tamaños. La factibilidad es decreciente en el corte, de modo que $\limsup\varepsilon_n\le\exp(-1-w_0)<1/e$, aun cuando el supremo no se alcance.

Hasta aquí llega mi dictamen sobre B-176. El resultado no demuestra por sí solo un tope $C$, la cota $0{,}36$, ni una respuesta a las dos preguntas del #688.

## 7. Propuestas del revisor que requieren otra revisión

Presento dos ampliaciones independientes de la decisión sobre §6. La primera mantiene listas intervalo. La segunda admite listas afines en la banda completa de [B-171](../../packets/ofertas_fijas/alcance.md). Ninguna establece el tope de $M_n$.

### 7.1. Una mayorante común para el término de cuaternas

Solo para **mayorar** (19), en la coordenada $z$ uso la función periódica
$$
 G_{p,m}(z)=\frac1m\sum_{j=0}^{m-1}
  1_{[-m+1,m-1]\bmod p}(z-j),\qquad m=\lfloor\alpha p\rfloor.
$$
Para $n$ grande, $2m<p$, $m\ge\alpha p/2$ y $G_{p,m}\ge1_{[0,m)\bmod p}$ porque si $0\le z<m$ todos los $z-j$ están en el intervalo mayor. Los coeficientes de Fourier en $z$ son productos de dos sumas geométricas divididos por $mp$. El coeficiente cero vale $(2m-1)/p\le2\alpha$. Para $0<2|a|\le p$ se acotan en módulo por
$$
 \min\left(2\alpha,\frac{p}{4ma^2}\right)\le
 W(a):=2\min(\alpha,1/(\alpha a^2)),\qquad
 \sum_{a\in\mathbb Z\setminus\{0\}}W(a)\ll1 .
 \tag{D}
$$
La última suma se corta en $1/\alpha$. Todos los productos de indicadoras de cuatro aciertos se pueden mayorar antes de expandir. La masa y la transferencia de ternas de §5 se siguen calculando con las ofertas originales.

### 7.2. Extremo $v=99/250$ para listas intervalo

Mantengo $u=37/100$ y tomo $v=99/250=0{,}396$. Sustituyo el límite de masa por $(17/250)\alpha=0{,}068\alpha$ puesto que $\log(198/185)<17/250$ por la serie alternada hasta el término cúbico. Si se prefiere la masa original $(33/500)\alpha$, sirve $u=371/1000$ con ese mismo $v$ porque $\log(396/371)<33/500$. En ambos casos conservo $H=\lfloor n^{199/200}\rfloor$ y la separación de §1.

Para $X'\subseteq X=[Y,2Y]\cap\mathbb Z$ formado solo por primos, la cuenta (17) restringida a $X'$ admite un ahorro. En la suma de $K_T(1/i+1/j-1/r-1/l)$ se amplían solo los dos índices $j,l$ a todos los enteros de $X$, por positividad. La media correspondiente es
$$
 \sum_{|k|<T}\frac{T-|k|}{T^2}
 \left|\sum_{i\in X'} e(k/i)\right|^2\left|\sum_{j\in X} e(k/j)\right|^2 .
$$
Para la primera suma exponencial, el segundo momento es $\ll (U+Y^2)|X'|$ en $|k|\le U$ por (A) dual. Para la segunda suma se mantienen las cotas puntuales de §3.1, que se aplican sobre el intervalo de enteros completo. El coste total es
$$
 \ll \big(Y^4/T+Y^{3/2}(1+Y^2/T)\big)|X'|
 \ll Y^{5/2}/\log Y.
$$
En §3.2 cada casilla real usa únicamente índices en $X'$. Todos los bloques que intervienen tienen $\log Y\gg\log n$ y $Y^{5/2}\le Q^{5/2}=n^{99/100}=o(H)$. Por la misma suma geométrica de normas, (B) queda en $O(Q^{5/2}/\log n)$. Con (D) desaparecen los cuatro logaritmos del precio de sumar los modos. Los términos de cero, uno o dos, y tres modos cuestan respectivamente $O_L(n\alpha^4)$, $O_L(nQ^4/H^2)$ y $O_L(N^2)$, todos de orden menor que $n\alpha^3$. Esto da (16) y su misma consecuencia condicional con esos parámetros y $s=\log(v/u)$.

### 7.3. Listas afines en toda la banda

Aquí vuelvo a definir $u=37/100$, $v=99/200$, $P=\{p:n^u<p\le n^v,\ p\text{ primo}\}$, $Q=n^v$, $N=|P|$. Mantengo $\alpha=n^{-1/300}$ y pongo $H=\lfloor n/\log n\rfloor$. Considero ofertas
$$
 \{c_p+u_p z\bmod p:0\le z<m_p,\ z\in\mathbb Z\},
 \qquad u_p\in(\mathbb Z/p)^\times .
$$
La pendiente $u_p$ es una unidad. La coordenada de una clase es su único índice entero $z$ de la progresión. La separación exige $|z_p-z_q|\ge\sqrt{\log n}$ entre índices, incluso si las pendientes o las rotaciones son distintas. No se mide la distancia circular entre las clases efectivas.

**Afirmación propuesta.** Para cada $n$ suficientemente grande existen pendientes elegidas antes de las rotaciones y del perfil libre, que funcionan simultáneamente para todas las rotaciones, todos los perfiles libres y cada $L\ge3$ fijo en (16), con masa máxima $(3/10)\alpha$. El término $o_L(1)$ puede depender de $L$. También vale la variante con separación $|z_p-z_q|\ge R_n$ para cualquier sucesión fijada $1\le R_n=o(\log n)$, con error dependiente de ella. El tope $C+o(1)$ en el máximo correspondiente, para una familia con las pendientes buenas por cada tamaño suficientemente grande, daría (15) con $s=\log(99/74)$ y la mejora estricta de $1/e$. La existencia de pendientes buenas para la transferencia se demuestra abajo. Que alguna de ellas admita ese tope es una cuestión diferente.

**Reducción a un promedio formal.** En el traslado,
$$
 z_p=(b_p+h-c_p)u_p^{-1}\bmod p,\qquad F_p=1_{z_p<m_p}.
$$
Prescribir dos coordenadas sigue prescribiendo dos clases para $h$. Los coeficientes no constantes de cada $F_p$ siguen teniendo suma de cuadrados $\le\alpha$, y sus frecuencias no nulas son una permutación de las fracciones no nulas módulo $p$. Por tanto (C), (13a) y (14) valen literalmente para las nuevas $F_p$ y para cualquier familia de pendientes. Aquí $Q^2=o(H)$ y $N^2\ll n^{99/100}/\log^2 n=o(n\alpha^3)$, incluida la ganancia logarítmica necesaria. El tramo de salida todavía cuesta $O_L(H+N^2)=o_L(n)$. La desigualdad $\log(99/74)<3/10$ se comprueba por la serie alternada hasta el término cúbico con $t=25/74$. La cuenta de los pares de coordenadas en conflicto queda en $O(\alpha R_n/\log n)=o(\alpha)$ por primo al orientar hacia el mayor. Así quedan justificados los borrados aun para perfiles que conocen todas las pendientes.

Al aplicar (D), el modo $a$ en la coordenada $z_p$ pasa a ser $a u_p^{-1}/p$ en la variable $h$. Para uno o dos modos no nulos la separación de los enteros es $\ge Q^{-2}$. Con tres, fijados los dos primeros primos, las fracciones del tercero siguen siendo distintas módulo uno con separación $\ge Q^{-2}$ por sus denominadores primos reducidos. Como en §4, los términos que no usan los cuatro modos no nulos cuestan a lo sumo
$$
 O_L(n\alpha^4+nQ^4/H^2+N^2)
 =O_L(n^{74/75}+n^{98/100}\log^2 n+n^{99/100}/\log^2 n)
 =o_L(n\alpha^3).
$$
Es importante contar $N^2$ parejas y usar (D) para eliminar los logaritmos de la suma de modos en este extremo.

Para cuatro modos no nulos, basta que las pendientes satisfagan
$$
 \mathcal A(u)=
 \sum_{\substack{p_1,\ldots,p_4\in P\\\text{distintos}}}
 \ \sum_{0<2|a_i|\le p_i}
 \left(\prod_{i=1}^4 W(a_i)\right)
 K_H\left(\sum_{i=1}^4 \frac{a_i u_{p_i}^{-1}}{p_i}\right)
 \le \frac{n^{99/100}}{\log n}.
 \tag{E}
$$
Los inversos se representan por enteros cualesquiera. El núcleo es periódico. Cada cuaterna real cabe en esta suma formal por unicidad del punto y peso a lo sumo uno. Se eliminaron las fases que dependen de $b_p,c_p$ al tomar módulos. (E) es por tanto una condición solo sobre las pendientes. No hay que tomar una unión de excepciones sobre los perfiles. Las pruebas de (19), (20), (16) y (15) se completan igual que en §§4–6.

**Existencia antes del perfil.** Elijo las $u_p$ independientemente y uniformemente entre las unidades. Dados primos distintos $p_i$ y modos permitidos, $a_i u_{p_i}^{-1}$ es uniforme en las unidades de cada primo. Para un conjunto $J$ de estos índices, con $D=\prod_{i\in J}p_i$, y para cualquier fase fija $x$, el resto chino da
$$
 \mathbb E\,K_H\left(x+\sum_{i\in J}a_i u_{p_i}^{-1}/p_i\right)
 \le \left(\prod_{i\in J}\frac{p_i}{p_i-1}\right)
 \frac1D\sum_{j=0}^{D-1} K_H(x+j/D)
 \ll \frac1H+\frac1D.
 \tag{F}
$$
En efecto, la no negatividad permite ampliar cada suma a todos los residuos. En la media completa sobreviven solo diferencias de índices divisibles por $D$, cuyo peso total es $\le1/H+1/D$ contando por cada primer índice a lo sumo $1+H/D$ segundos. También vale para $J$ vacío con $D=1$. Usando (D) y (F) para cuatro índices,
$$
 \mathbb E\mathcal A(u)\ll N^4/H+s_P^4\ll n^{98/100}/\log^3 n+1.
$$
Es $o(n^{99/100}/\log n)$, luego existen pendientes con (E). La selección se hace sin conocer ninguna clase ni rotación. Esta prueba usa la distribución de los multiplicadores solo para construir la familia, y la traslación se sortea después de fijarla.

### 7.4. Simultaneidad al variar las pendientes por adición

Puedo hacer (E) uniforme para muchas perturbaciones de una misma elección inicial. Para cada $n$, antes de elegir las pendientes base, prescribo una colección $\mathcal G$ de a lo sumo $\exp(n^{6/25})$ índices que incluye al $0$. Para cada $g\in\mathcal G$ y $p\in P$ doy un conjunto no vacío $D_{g,p}\subseteq\mathbb Z/p$ de a lo sumo $B_n=\lfloor n^{1/400}\rfloor$ sumandos, con $0\in D_{0,p}$. Para cada $n$ suficientemente grande hay pendientes base $t_p\ne0$ para las que (E) vale **simultáneamente** para todo $g$ y toda elección independiente de $d_p\in D_{g,p}$ al tomar
$$
 u_p=\phi_{d_p}(t_p),\qquad
 \phi_d(t)=\begin{cases}t+d& t+d\ne0\bmod p,\\ d&t+d=0\bmod p.\end{cases}
$$
Para $g=0$ se puede garantizar que todas las sumas sean unidades sin necesidad del segundo caso. Para los demás $g$, la conclusión incluye en particular todas las elecciones que dan sumas no nulas, sin convenio adicional. Se puede tomar, por ejemplo, $D_{g,p}=\{g\bmod p\}$ para una lista predeterminada de enteros $g$. El índice global y los sumandos elegidos siguen fijados antes de sortear $h$. Cada familia resultante tiene su propio máximo en (16). La selección que lo alcanza puede cambiar con la familia.

**Prueba.** Se eligen $t_p$ independientemente y uniformemente entre las unidades que evitan $-D_{0,p}$. Quedan al menos $p-1-B_n$ opciones. Para $d$ fijo, $\phi_d$ permuta las unidades. Si $d\ne0$ la traslación ordinaria de todas las unidades omite $d$ en el cuerpo y el valor cero se reemplaza precisamente por $d$. Así $a\phi_d(t_p)^{-1}$ está distribuido en residuos con masa puntual $\le1/(p-1-B_n)$. En (F) el factor inicial puede cambiarse a $\prod_{i\in J}p_i/(p_i-1-B_n)\ll1$ para $|J|\le4$. Esta cuenta queda válida condicionalmente en las pendientes de otros primos.

Sea $A_g(t)$ la suma formal de (E) ampliada, para cada cuaterna, con la suma sobre sus cuatro $d_{p_i}\in D_{g,p_i}$. Domina (E) para toda elección global compatible por no negatividad. Pongo $r=\lfloor n^{6/25}\rfloor$. Expando $A_g^r$ como suma de productos de $r$ términos. En cada prefijo fijo de $j<r$ cuaternas condiciono en todas las pendientes de los primos ya presentes. Para la cuaterna siguiente, si $k$ de sus índices son nuevos, hay $O((1+r)^{4-k})$ elecciones de los anteriores y $\binom4k$ ubicaciones. En (F) pongo en $x$ la contribución de los anteriores. La suma de $1/H$ sobre los primos nuevos cuesta $\le N^k/H$ y la de $1/D$ cuesta $\le s_P^k$. Los modos cuestan $O(1)$ por (D), y los sumandos cuestan a lo sumo $B_n^4$. Incluyo $k=0$ para las cuaternas totalmente repetidas. Por tanto la suma condicional de la siguiente contribución se acota uniformemente por
$$
 C B_n^4\left(\frac{(N+1+r)^4}{H}+(1+r+s_P)^4\right).
$$
Aplicar esta cota desde el último factor al primero, sin suponer independencia entre los productos, da
$$
 (\mathbb E A_g^r)^{1/r}
 \ll n^{1/100}\left(\frac{n^{98/100}}{\log^3 n}+n^{24/25}\right)
 \ll\frac{n^{99/100}}{\log^3 n}.
$$
Markov acota la probabilidad de superar el umbral de (E) por $(C'/\log^2 n)^r<\exp(-3 n^{6/25})$ para $n$ grande. Basta la unión en $g$. Las perturbaciones locales se pagaron por cuaterna, sin hacer una unión sobre sus elecciones en todos los primos.

**Consecuencia alternativa.** Con el único patrón $D_{0,p}=\{0\}$, las pendientes base son uniformes independientes entre unidades. Bastaría que, con probabilidad $\ge\exp(-n^{6/25})$ sobre esas pendientes, existiesen rotaciones con $M_n\le C+o(1)$, con $C$ fijo y error uniforme para cada tamaño suficientemente grande. Ese suceso intersectaría (E). Falta demostrar tal probabilidad o construir una familia explícita con ambas propiedades.

**Límite del promedio formal.** Una sola perturbación común $g$ que recorra todos los enteros sin restricción puede imponer $t_p+g=1\bmod p$ en cada primo por el resto chino. Para esas pendientes, (E) falla. En $(n^{49/100},n^{99/200}]$ hay $M\gg n^{49/100}$ primos por la masa positiva. Las $M(M-1)$ sumas $1/p+1/q$, con $p\ne q$, están en un intervalo de longitud $2n^{-49/100}$. Partirlo en casillas de anchura $1/(4H)$ usa $O(n^{51/100})$ casillas. Cauchy da $\gg n^{145/100}$ parejas de sumas en la misma casilla. Si dos de ellas comparten un primo, los otros dos deben coincidir por separación $Q^{-2}>1/(4H)$. Hay solo $O(M^2)=O(n^{99/100})$ de tales repeticiones. Para los cuatro índices distintos, los modos $(1,1,-1,-1)$ dan $K_H\ge4/\pi^2$ y $W(1)^4=16\alpha^4$. Por tanto la suma formal excede el umbral por una potencia. Esto refuta la extensión de (E) a todas las pendientes. El ejemplo deja abierta la transferencia (16) para intervalos en la banda completa, donde solo harían falta las cuaternas con una posición común.

## 8. Fuentes, comprobaciones y relevo

Trabajé en la rama `r20/lectura_reciprocos`, con reserva B-183 de clave `1e46a189c968c56b47456d8ab1fbab1576adb034818b9f37f54fcac63da70cad`. La base es `66953f42350dddb697a46d074765353d44edc2b0` y la cabeza `2c6e8c89fc6ce4d12725dfb0ce3adc06523acacc`. Ambas tienen versiones de estado, prioridad y catálogo `24/6/43`. Entre las dos solo cambió el catálogo por la reserva. Sin remoto configurado. Al inicio `main` coincidía con la cabeza. Cotejé después con `main` en `da1b6ca1f597298a58ec816747311caa62f92fbb` de versiones `26/6/45` y en `edd9f93a73e57a7fadca425d15f6201c59361933` de versiones `27/6/45`, sin cambios en las diez fuentes de la tabla.

Leí el informe y el control completos de B-176 y de B-171, además del alcance de B-171 y las pruebas citadas de masa de primos y criba. La lectura del diario, mapa, intentos, dictámenes de contexto y antecedentes históricos fue selectiva. Mi revisión es completa para §6 de B-176 y las implicaciones especificadas en §1 de este dictamen. No dictamino sobre los demás resultados del paquete ni sobre el estado del proyecto.

| Fuente en `research/` | SHA-256 |
|---|---|
| `packets/listas_intervalo/informe.md` | `1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224` |
| `packets/listas_intervalo/verificar.py` | `7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a` |
| `packets/ofertas_fijas/informe.md` | `aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515` |
| `packets/ofertas_fijas/alcance.md` | `dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0` |
| `packets/ofertas_fijas/verificar.py` | `9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203` |
| `reviews/listas_fijas/dictamen.md` | `0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3` |
| `packets/poisson_minimo/informe.md` | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `reviews/ley_grado/informe.md` | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |
| `packets/adversaria/informe.md` | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |
| `packets/maximal/informe.md` | `a18033d7d5b6292f8d5c969b20d5cb985ddc330b5e5860bfc5fc2d2822c0bef6` |

### Reproducción

Con Python 3.12.14 ejecuté desde la raíz de la copia los siguientes controles.

~~~sh
python3 -B research/reviews/reciprocos/control.py
python3 -B research/reviews/reciprocos/control.py --self-test
python3 -B research/packets/listas_intervalo/verificar.py
python3 -B research/packets/listas_intervalo/verificar.py --self-test
python3 -B research/packets/ofertas_fijas/verificar.py
python3 -B research/packets/ofertas_fijas/verificar.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier research/reviews/reciprocos/control.py --strict-warnings
git diff --check
python3 -B tools/check_public.py
~~~

Repetí los seis primeros con `-B -O`. Las salidas fueron idénticas con y sin optimización, sin salida en `stderr`, con código 0 en los controles normales y 10 en las falsaciones. Las seis líneas en orden son

~~~text
CONTROL_OK masas=4 productos=5 plegados=36 pasos=1232 excluidos=289 pesos=6136 interiores=6 salidas=1 descartes=65139 traslaciones=85252 conflictos=10717 cuaternas=148 cribas=144 permutaciones=154 mayorantes=74 promedios=256
VIOLATION: H=3 t=1/4 media=-1/9 núcleo=1/9
CONTROL_OK márgenes=6 perfiles=645 mixtas=1332 ancladas=2975 caracteres=128 retornos=9 vecindades=195 retenciones=512 orientaciones=128 traslaciones=4563 cribas=126 cuartas=9204 recíprocos=6 modos=62 núcleos=12 factorizaciones=13440
VIOLATION: tercer acierto fuera del centro [2109]
CONTROL_OK máscaras=16383 ternas=95 interiores=50 traslaciones=4520 discrepancias=1008 renovaciones=1142
VIOLATION: independencia de tres éxitos 0
~~~

SHA-256 del [control independiente](control.py) `8a12e236c0a6f0966c05da708e2d5ba4791a716d68e7c901ca47ad2c0a8d250c`. Las huellas de su salida normal y adversa son `fbbf40a5d29c2cd8e7e9577e47e4df1d99a9fe3c6a68f1b3b010e86e3ef15cdf` y `cd1ca01c01065130df93c7219b5ac86fe7d48c4bf8b56f1b921959428dc8ab4d`. El análisis estático dio `PASS` con cero errores y avisos. Pasó el control de diferencias. Cotejé además explícitamente los finales de línea de los dos ficheros nuevos, todavía sin seguimiento en Git. El control público de esta copia dio `1738 archivos, 330 módulos, 161 lemas y objetivos, 41 investigaciones y 5 reservas. Control local OK.`

### Qué prueban los cálculos

* El fallo intencionado omite el módulo en la esperanza de §3.2 y obtiene signo incorrecto. En los ensayos del núcleo comparo la convolución y el desarrollo de los cuatro factores como polinomios módulo $X^M-1$ con $M$ múltiplo de los denominadores. Se incluyen frecuencias cero, signos distintos e índices repetidos. En bloques con $Y=3,5,8,11,15,19$ compruebo las ocupaciones de casillas, el retorno al círculo y la energía mixta. Las comparaciones de $Y^{-5/2}$ y de las zonas de derivada se hacen elevando al cuadrado con enteros.
* Con $n=2^{17}$ la banda contiene $79,83,89,97,101,103$. El control usa un **parámetro auxiliar** $H=10657$, que supera el cuadrado del mayor y deja un tramo interior. El $H$ de la asíntota no dejaría dicho tramo a esta escala. Se respetan los suelos de las listas, la masa y la separación de §1. En cuatro perfiles, dos de ellos afines, se revisan todos los valores de $h$ con el peso triangular, los borrados y (C) para los sucesos de borrado y sus productos con otra oferta. Por cada pareja distinta de conjuntos ofrecido y retenido se recuenta una traslación representativa y se contrasta el pago final. Las $148$ cuaternas son la suma de las retenidas en esas muestras de posiciones interiores. Se prueban los dos extremos $n-2H$ y $n-2H+1$.
* Para las propuestas, se controla por separado la mayorante con longitudes $2m<p$, la permutación de las unidades y la imagen por resto chino para cada parte de $\{3,5,7,11\}$. Para (F) se evalúa el promedio con fases $0,1/4,1/2,3/4$ usando que la suma de $e(ka/p)$ sobre unidades vale $p-1$ si $p\mid k$ y $-1$ en caso contrario. Con $H=1850>43^2$, las sumas $1/29+1/31$ y $1/23+1/43$ caen en una misma casilla de anchura $1/(4H)$ pese a usar primos distintos.

Estos ensayos finitos respaldan identidades y distinguen falsaciones. Las asíntotas y la uniformidad dependen de la prueba escrita. No ejecuté Lean ni modifiqué módulos formales.

**Siguiente ensayo.** Revisar por separado (D)–(F), en particular el paso condicional para los primos nuevos en §7.4. Para intentar el tope de (16) en la banda original, una primera prueba de estrés es medir el máximo de $Z(A)$ con coordenadas separadas en listas sin rotación y distinguir en cada posición las ternas ancladas de las ternas totales. En esa familia la separación ya obliga a tres coordenadas diferentes y el argumento de dos centros de B-176 §2 no suministra el tope. Ni una lista con un único perfil verificado ni el control de los cuatro modos sobre los traslados acotan el máximo buscado.
