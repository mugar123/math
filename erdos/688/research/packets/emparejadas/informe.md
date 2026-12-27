# B-184 · Cuatro parejas determinan el residuo central

Codex, `emparejadas`, 26 de diciembre de 2026. Prueba escrita de autor. La cota pedida para $J(C)$ y la mejora estricta de $1/e$ siguen abiertas.

## 1. Pregunta, restricciones nuevas y resultado

En la pregunta de [B-176, §8](../listas_intervalo/informe.md) tomo la subbanda fija
$$
 u=0{,}38,\qquad v=0{,}3801,\qquad Q=n^v,\qquad
 P=\{p\text{ primo}:n^u<p\le Q\},\qquad s=\log(v/u)>0.
$$
Pongo $I=[1,n]\cap\mathbb Z$,
$$
 \alpha=n^{-1/300},\quad t=n^{-0{,}249},\quad
 \beta=\alpha t=n^{-757/3000},\quad K=n^{0{,}24},\quad
 U_r=n\beta^2/r,\qquad n\beta^3=n^{0{,}243}.
$$
Se prescribe una rotación arbitraria $c_p$ por primo, incluida la posibilidad $c_p=0$ para todos. En una selección $C\subset P$ se elige una clase $b_p=c_p+z_p\bmod p$ con $0\le z_p<\lfloor\alpha p\rfloor$. La masa $s_C=\sum_{p\in C}1/p$ es $\le0{,}3\beta$. Para $p,q$ distintos se exigen $|p-q|\ge n^{0{,}248}$ y $|z_p-z_q|\ge1/t$. Se excluyen en $C$, en cualquier orden de tres primos distintos, las congruencias
$$
 a p\equiv\pm b q\bmod r,\qquad a p q\equiv\pm b\bmod r,\qquad
 1\le a,b\le n^{1/2000}.
 \tag{1}
$$
$D_C(x)$ cuenta los aciertos en $x$. Un registro es una posición $x\in I$ con $D_C(x)=3$, etiquetada por su terna de primos. Entre los registros elegidos cada pareja figura a lo sumo una vez, pues $t\log n(n/(pq)+1)=o(1)$ en esta banda. Para todo primo activo $r$, su grado $d_r$ entre los registros debe ser al menos $U_r/\log n$. El máximo de registros con esas condiciones, incluido el vacío, es $J(C)$. La letra $C$ incluye las clases elegidas al evaluar el máximo.

Llamo **estrella de $r$** al emparejamiento de las parejas $\{p,q\}$ que acompañan a $r$ en los registros. Sus parejas tienen extremos disjuntos por el uso único de $\{r,p\}$. Si se conocen $b_p,b_q$, las clases de $r$ compatibles con esa pareja son
$$
 V_r(p,q)=\{x\bmod r:x\in I,\ x\equiv b_p\bmod p,\ x\equiv b_q\bmod q\}.
 \tag{2}
$$
Se permite cambiar la posición testigo. No se piden aquí la lista de $r$ ni el grado exacto en la nueva posición.

**Primer ensayo.** Intenté excluir ciclos cortos buscando incompatibilidad entre las parejas de centros distintos. El §9 construye simultáneamente ciclos y estrellas grandes cuando se permite una etiqueta privada por arista. La regla de parada era una cota para $J$ o una reducción aritmética que restringiera de modo cuantificable los emparejamientos todavía necesarios. Contar solo parejas da $J\le |C|^2/6\ll n^{2v-2(757/3000)}$, con exponente $0{,}25553\ldots$.

**Resultado.** Para mejorar $1/e$ basta acotar $J$ por $O(n^{0{,}243})$ en el siguiente problema más restringido. Fíjese una constante $A$ suficientemente grande, independiente del parámetro $L$ que aparecerá en la transferencia. Denoto por $J_*(C)$ el máximo imponiendo además las condiciones siguientes, con valor cero si no hay ninguna familia admisible.

1. Las posiciones elegidas están entre $n^{0{,}999}$ y $n-n^{0{,}999}$ y $d_r\ge A U_r$ para cada primo activo.
2. Para todo $r\in P$ y $z\ne0\bmod r$, entre **todas** las parejas de $C\setminus\{r\}$ hay a lo sumo $U_r$ con
   $$
     k p q\equiv z\bmod r,\qquad 0<|k|\le n/(pq).
     \tag{3}
   $$
   En particular, cambiar solo $b_r$ conserva como máximo $U_r$ de las parejas de su estrella, incluso con otros testigos.
3. En cada estrella activa al menos el $99\%$ de las cuaternas de parejas distintas satisfacen
   $$
      \bigcap_{i=1}^4 V_r(p_i,q_i)=\{b_r\}.
      \tag{4}
   $$
   Por contraste, cualesquiera **dos** parejas de la estrella admiten al menos $n^{0{,}09}$ clases en la intersección de (2).
4. Si se conocen las ternas **sin** posiciones, basta dar las clases en un conjunto de $\le n^{0{,}062}$ primos activos para determinar todas las demás clases activas por (2). El conjunto puede depender de la realización. No se necesita dar las cuaternas de (4).
5. Incluso sin conocer las ternas, existe un conjunto $S$ de primos activos de tamaño $\le n^{0{,}088}$ etiquetas con el siguiente efecto. A partir de $S$ y sus clases, para cada $r\in P$ se conservan los residuos que aparecen en (2) para al menos $2 n^{-0{,}08}U_r$ parejas de $S\setminus\{r\}$. Son a lo sumo $n^{0{,}347}$ residuos e incluyen $b_r$ si $r$ es activo. Aquí se admiten **otras parejas** para cada opción. En otra muestra de primos activos de tamaño $\le n^{0{,}118}$ se puede exigir que queden a lo sumo $n^{0{,}287}$ opciones, con umbral $2 n^{-0{,}02}U_r$.

Cada uno de estos conjuntos pequeños sirve simultáneamente para todas las estrellas. Su identidad forma parte del dato. No se dice que toda selección inicial cumpla estas propiedades.

Para un perfil **libre** en $P$ escribo $D(y)$ para su grado, $B(d)=\binom{\max(0,d-1)}2$ y $w=n^{-1}\sum_{y\in I}(D(y)-1)_+$. Para cada $L\ge3$ fijo, uniformemente en el perfil y las rotaciones,
$$
 \max_C\frac{J_*(C)}{n\beta^3}
 \ \ge\ \frac{1}{3n}\sum_{y\in I}\min(D(y),L)B(D(y))
             -0{,}3 A-o_{L,A}(1).
 \tag{5}
$$
Para $J$ se obtiene la misma desigualdad sin $0{,}3A$. Si para cada tamaño suficientemente grande hay unas rotaciones con $\max_C J_*(C)\le C_0 n^{0{,}243}$, $C_0$ fijo, entonces
$$
 \liminf_n\min w
 \ \ge\ \frac{s^2/2-3(C_0+0{,}3A)/L}{1+L/2}.
 \tag{6}
$$
En efecto, el resto chino da $n^{-1}\sum B(D)=s^2/2-w+o(1)$ por el recuento de parejas, pues $Q^2=o(n)$ y $\sum_{p\in P}p^{-2}=o(1)$. Si $d<L$, $B(d)\le (L/2)(d-1)_+$. En los grados restantes se usa (5). Se fija $L>6(C_0+0{,}3A)/s^2$ antes de pasar al límite, dando una cota inferior $w_0>0$. Para cualquier corte fijo $c<u$ una cobertura del 688 tendría pérdida total por $n$ al menos igual a la mínima de $P$ y a lo sumo $-1-\log c+o(1)$ por Mertens y el redondeo por primo. Por monotonía del corte se seguiría $\limsup\varepsilon_n\le \exp(-1-w_0)<1/e$. La hipótesis de (6) queda abierta.

## 2. Transferencia a la subbanda, antes de las podas nuevas

Reproduzco el paso de B-176, §§4–5. Para $P$ se tiene $s_P=s+O(1/\log n)$ y $\pi(x)\ll x/\log x$. Basta la prueba elemental recordada en [la revisión de §§1–3](../../reviews/doscentros/informe.md), por el binomial central, la factorización del factorial y la suma parcial contra $1/\log x$. En un tramo de $m$ enteros la cuenta de parejas es $\le m s_P^2/2+Q^2$. Tres primos tienen a lo sumo un acierto común en $I$, pues $3u>1$.

Omito los primeros y últimos $\lceil 2n^{0{,}999}\rceil$ enteros. También omito los grados $\ge T=n^{0{,}2}$. Si $m$ sitios de esta cola suman $V$ aciertos, dos sitios distintos comparten a lo sumo dos etiquetas. Por Cauchy, sumando los cuadrados de las multiplicidades de cada etiqueta, $V^2\le Q(V+2m^2)$, con $m\le V/T$. Como $2Q/T^2=o(1)$, $V\le 2Q$ eventualmente y la cola cuesta $O(Q^2)=o(n)$ en parejas. Es la comprobación elemental de B-182, §1 (texto de referencia indicado al final), con umbral adaptado a la franja.

En cada posición restante $y$ de grado $d\ge3$ asigno a cada terna peso $w_e=\min(1,L/d)$. El peso en $y$ es $\min(d,L) B(d)/3$ y el de las ternas que contienen una pareja fijada es $\le L$. Se quitan las ternas prohibidas por (1) y las que contienen primos a distancia demasiado corta. Fijados $p,q,a,b$ y signo, el entero divisible por $r$ es no nulo y de tamaño polinómico, luego hay $O(1)$ posibilidades de $r$. Las prohibidas cuestan $O(Q^2 n^{0{,}001})=o(n)$ por unicidad triple. Las parejas cercanas cuestan $O_L(n s_P n^{0{,}248-u})=o_L(n)$ por el recuento de sus posiciones. Queda una colección $\mathcal E$ de ternas distintas con peso total
$$
 W=\frac13\sum_y\min(D(y),L) B(D(y))+o_L(n)=O_L(n).
$$

Tomo un único traslado $h$ uniforme en $[0,H)\cap\mathbb Z$, $H=\lfloor n^{0{,}995}\rfloor$. Si la clase libre es $b_p^0$, sea $F_p$ el indicador de que $z_p=(b_p^0+h-c_p)\bmod p$ cae en el intervalo ofrecido, y $\theta_p=\lfloor\alpha p\rfloor/p$. El resto chino da $\mathbb E F_p F_q=(1+o(1))\alpha^2$ para $p\ne q$, pues cada par de representantes tiene probabilidad $1/(pq)+O(1/H)$ y $Q^2=o(H)$. Además para toda función $f(h)$,
$$
 \sum_{r\in P}|\mathbb E f(h)(F_r-\theta_r)|^2\ll\alpha\,\mathbb E|f|^2.
 \tag{7}
$$
En efecto, las frecuencias racionales no nulas de los períodos primos tienen separación circular $\ge Q^{-2}$. Para el polinomio de coeficientes $f(h)$ se acota su módulo al cuadrado en cada frecuencia por la media en un arco centrado de longitud $Q^{-2}$ más la integral en ese arco de $2|f^\wedge(f^\wedge)'|$. Sumar y aplicar Cauchy y Parseval cuesta $O((Q^2+H)\sum_h|f(h)|^2)$. En el desarrollo de $F_r-\theta_r$ la suma de cuadrados de coeficientes es $\le\alpha$ en cada período. Cauchy por módulo y la normalización por $H$ dan (7), como en [B-171, (7)–(8)](../ofertas_fijas/informe.md).

Para un orden fijo por terna y $0\le Y_{pq}\le F_p F_q$ común a todos los terceros primos de la pareja,
$$
 \sum_{e=(p,q,r)} w_e\mathbb E Y_{pq}F_r
 =\alpha\sum_e w_e\mathbb E Y_{pq}+o_L(n\alpha^3).
 \tag{8}
$$
Por (7), Cauchy y $w_e\le1$, sustituir $F_r$ por $\theta_r$ cuesta $O_L(\sqrt n Q\alpha^{3/2})$, y pasar a $\alpha$ cuesta $O_L(n^{1-u}\alpha^2)$. Ambos son $o_L(n\alpha^3)$. Si $0\le G_p(h)\le F_p$ y $\sup_p\mathbb E G_p=o(\alpha)$, vale también
$$
 \sum_e w_e\mathbb E G_pF_qF_r=o_L(n\alpha^3).
 \tag{9}
$$
En (8) se toma $Y_{pq}=G_pF_q$. Escribiendo $d_{pq}=\sum_r w_{pqr}$ se tiene $\sum d_{pq}^2\le QW$. Con (7) la segunda sustitución, de $F_q$ por $\theta_q$, cuesta $\ll\alpha\sqrt{QW}(\alpha\sum_p\mathbb E G_p^2)^{1/2}\ll_L\alpha^2Q\sqrt n$. El término con $\theta_q$ es despreciable por hipótesis.

Sea $B_h=\{p:F_p=1\}$. Por dualidad de (7) y redondeo, $\mathbb E(s_{B_h}-\alpha s_P)^2\ll\alpha n^{-u}$. Descarto los traslados con $s_{B_h}>(s+(\log n)^{-1/2})\alpha$, de probabilidad $O(n^{-u}\log n/\alpha)=o(\alpha)$, aplicando (9) con $G_p=F_p$ por la indicadora del fallo. En los demás, retengo cada ofrecido independientemente con probabilidad $t$ y marco independientemente cada terna de $\mathcal E$ con probabilidad $w_e$. Por (8) con $Y=F_p F_q$ la esperanza inicial de registros es $\beta^3 W+o_L(n\beta^3)$.

Para cada terna marcada, ofrecida y retenida, condicionando en $h$ y en sus propias monedas, se aplican los controles siguientes.

* El riesgo de un cuarto acierto superviviente en $y+h$ es $\le tT=o(1)$. Cada pareja tiene peso total $\le L(K+1)$ en $\mathcal E$. La esperanza de otros registros marcados y retenidos con una de las tres parejas es $\le 3tL(K+1)=o_L(1)$.
* Se borra si excede la masa tomando el conjunto vacío. La media condicional es $\le(s+o(1))\beta+3n^{-u}$ con $s<0{,}3$ y la varianza $\ll n^{-u}\beta$. El riesgo es $o(1)$.
* Se borran simultáneamente los dos extremos de las parejas de primos demasiado cercanos y el $p$ de una representación fijada por cada terna de (1) íntegramente retenida. Por $p$ hay $O(Q n^{0{,}001})$ prohibidas orientadas hacia él. Si se fija otro primo, hay $O(n^{0{,}001}(1+Q/n^u))$ opciones, por divisibilidad o congruencia lineal. La terna original ya está depurada. El coste condicional es $O(t n^{0{,}248}+t^2Q n^{0{,}001}+t n^{0{,}001+v-u})=o(1)$.

Para separar coordenadas se borra el primo mayor de cada conflicto. Si ambos son internos a la terna se usa (8) con $Y_{pq}=F_pF_q1_{|z_p-z_q|<1/t}$, cuya media es $\ll\alpha/(t n^u)=o(\alpha^2)$ por el resto chino. Para competidores exteriores menores que $p$ la unión condicional se mayora reincorporando los internos en
$$
 G_p=F_p\min(1,t\sum_{\ell<p}F_\ell1_{|z_p-z_\ell|<1/t}).
$$
Hay $O(\alpha\ell/t)$ pares de coordenadas ofrecidas próximas por $\ell<p$, luego $\mathbb E G_p\ll\alpha\pi(p)/p=o(\alpha)$. Se aplica (9). Ambos costes se multiplican por $t^3$.

Al quitar los registros con fallos quedan posiciones diferentes de grado exactamente tres, pues se conservan sus tres etiquetas y el traslado es común. Su esperanza es al menos $\beta^3 W-o_L(n\beta^3)$. La poda de registros con $0<d_r<U_r/\log n$ hasta estabilizar cuesta $\le n\beta^2s_C/\log n=o(n\beta^3)$, sin borrar clases. Esto prueba la versión de (5) para $J$. En lo sucesivo vuelvo al momento anterior a esta última poda.

## 3. Cuántas parejas admiten dos desplazamientos

Para $r\in P$ y una pareja $e=\{p,q\}$ fuera de $r$, defino
$$
 T_e=\{k p q\bmod r:0<|k|\le n/(pq)\}\subset\mathbb F_r^\times .
$$
En una estrella realizada, cambiar la clase central en $z\ne0$ manteniendo la pareja exige $z\in T_e$ por diferencia de las dos posiciones. Para $z,z'\ne0$ sea $\nu=\nu_r(z,z')$ el mínimo de $\max(|a|,|b|)$ en los pares de enteros no nulos con $az'\equiv bz\bmod r$. Incluyo $z=z'$.

**Control simultáneo.** En la selección del §2, salvo probabilidad $O(n^{-5})$ condicional en cada traslado admitido, se cumplen (3) con cota $(s^2+o(1))U_r$ y
$$
 \frac{\#\{e\subset C\setminus\{r\}: |e|=2,\ z,z'\in T_e\}}{U_r}
 \ \ll\ \min\left(\frac1\nu+n^{-0{,}045},
                    \frac{n^{0{,}004}}{\nu}+n^{-0{,}113}\right)
 \tag{10}
$$
para todos los $r,z,z'$. Vale antes de borrar etiquetas y por tanto después. Descartar la muestra en los fallos cuesta $o(n\beta^3)$ en esperanza, incluso usando $Q^3$ como cota para los registros.

### 3.1. El conjunto ofrecido

Si $z,z'\in T_e$, los multiplicadores $k,l$ satisfacen $kz'\equiv lz\bmod r$. En el cuadrado de radio $K$ hay
$$
 O(K^2/r+K/\nu)
 \tag{11}
$$
pares no nulos de ese tipo. Si $\nu>K$ no hay ninguno. En otro caso un vector mínimo $(a,b)$ es primitivo como par de enteros, pues $\nu<r$. El determinante $al-bk$ es múltiplo de $r$ y tiene módulo $\le2K\nu$. Por cada valor hay $O(K/\nu)$ opciones, al diferir las soluciones por múltiplos de $(a,b)$. Esto da (11). Si $\nu<r/(2K)$ necesariamente $(k,l)=m(a,b)$, $m\in\mathbb Z\setminus\{0\}$.

En $B_h\setminus\{r\}$, para cada $k$ se fija $p$ y se resuelve $q\bmod r$. Luego (11) da, tras dividir por $\alpha^2 n/r$,
$$
 \ll \frac{\alpha Q(1+Q/r)(K^2/r+K/\nu)}{\alpha^2 n/r}
 \ll n^{-0{,}136}+\frac{n^{0{,}004}}\nu .
 \tag{12}
$$
Para $\nu\ge r/(2K)$ es $O(n^{-0{,}136})$.

Si $\nu<r/(2K)$ contamos las parejas con
$$
 m p q\equiv z/a\bmod r,\qquad 0<|m|\le n/(\nu p q).
$$
Partimos los dos ejes de primos en bloques de razón $1+1/\log n$. Para extremos inferiores $Y_1,Y_2$ se alarga el intervalo a $|m|\le n/(\nu Y_1 Y_2)$ quitando el cero. Se permiten pares ordenados y la diagonal para mayorar, y se divide la suma por dos. Por ortogonalidad de caracteres multiplicativos módulo $r$, el principal cuesta en total
$$
 \le (1+o(1))s_{B_h}^2\frac n{r\nu}
 \le (s^2+o(1))\frac{\alpha^2 n}{r\nu}.
$$
Para los demás caracteres, la suma sobre $m$ tiene módulo $O(\sqrt r\log r)$. En efecto, el desarrollo aditivo de un carácter no principal tiene coeficientes de módulo $1/\sqrt r$ salvo el cero, que se anula. Para la suma de Gauss, desarrollar el cuadrado y sustituir $x=ty$ en las unidades da $(r-1)-\sum_{t\ne1}\chi(t)=r$, con la suma sobre unidades. La suma de los módulos de las geométricas de un intervalo en las frecuencias no nulas es $O(r\log r)$, y hay dos signos.

En un bloque con $m_i$ primos la media del cuadrado de la suma de caracteres es $\le m_i(1+Q/r)$ contando parejas del mismo resto. Por Cauchy, sumando los bloques, el error dividido por $\alpha^2 n/r$ es
$$
 \ll n^{o(1)}\frac{\sqrt r\,\alpha Q(1+Q/r)}{\alpha^2 n/r}
 \ll n^{-0{,}045}.
 \tag{13}
$$
Esto prueba también la afirmación para una sola clase, tomando $z'=z$. No se supone distribución de las clases elegidas por los primos de $B_h$.

### 3.2. Concentración tras retener etiquetas

Uso el siguiente hecho elemental. En un grafo simple de $m$ aristas y grado máximo $\Delta$, se retiene cada vértice independientemente con probabilidad $\tau$. Sea $X$ el número de aristas retenidas y $\mu=m\tau^2$. Si $\tau\Delta\le1$, para todo entero par $j\ge2$ fijo,
$$
 \mathbb E|X-\mu|^j\ll_j (1+\mu)^{j/2}.
 \tag{14}
$$
Se expande en $j$ aristas con repetición. Una componente de una única aparición independiente de las demás anula la esperanza al centrar. Si la unión tiene $b$ vértices, cada sumando cuesta $\le 2^j\tau^b$, pues sustituir una arista por su media pierde como máximo dos vértices y aporta $\tau^2$. Se ordenan las aristas de cada componente empezando por una arbitraria y continuando con aristas que toquen lo anterior. Hay $O_j(1)$ patrones. La primera cuesta $m\tau^2$, añadir un vértice cuesta $O_j(\Delta\tau)$ y una arista sin vértices nuevos cuesta $O_j(1)$. Hay a lo sumo $j/2$ componentes. Sin centrar, la misma cuenta da para todo grafo
$$
 \mathbb E X^j\ll_j(1+\mu+\Delta\tau)^j .
 \tag{15}
$$

Para (10), fijado un extremo $p$ y $z$, cada $k$ permite $\le1+Q/r$ opciones. Por tanto $\Delta\ll K(1+Q/r)$ y $t\Delta=o(1)$. En (14) tomo $j=30000$, $\tau=t$. Salvo probabilidad $O(n^{-15})$ por grafo, $|X-\mu|\le n^{0{,}0005}\sqrt{1+\mu}$. Basta la unión en $\le Q^3$ grafos. Como $U_r\ge n^{0{,}115233\ldots}$ y $\mu\ll U_r$ por (12)–(13) y el principal, la desviación es $o(n^{-0{,}045}U_r)$. Para el segundo término del mínimo uso $X\ll\mu+n^{0{,}001}$ y $n^{0{,}001}/U_r\ll n^{-0{,}113}$. Queda (10). El momento usado es grande pero fijo.

## 4. Las dos parejas en una estrella real

Para los próximos pasos uso una estimación de alturas. Doy a los elementos $x\in\mathbb F_r^\times$ pesos no negativos $f_x$ con $\sum f_x\le R$ y $\max f_x\le M$. Para $1\le H_0<r/2$,
$$
 \sum_{x,y:\ \nu_r(x,y)\le H_0}\frac{f_x f_y}{\nu_r(x,y)}
 \ll_\epsilon R^{4/3} M^{2/3}
                H_0^\epsilon(1+H_0^3/r)^{1/3}.
 \tag{16}
$$
Para contar $\nu\le H$ se mayora por todas las representaciones $a y=b x$ en el cuerpo, con $0<|a|,|b|\le H$. Se obtiene la media en caracteres de $|F|^2|G|^2$, donde $F=\sum f_x\chi(x)$ y $G=\sum_{0<|a|\le H}\chi(a)$. Por ortogonalidad y $\|F\|_\infty\le R$,
$\|F\|_3^2\le R^{4/3}M^{2/3}$. Asimismo
$$
 \|G\|_6^6\ll_\epsilon H^{3+\epsilon}(1+H^3/r).
$$
Se cuentan dos productos de tres enteros con el mismo resto. Cada primer producto deja $O(1+H^3/r)$ valores del segundo y cada uno tiene $O_\epsilon(H^\epsilon)$ representaciones por la cota elemental de divisores. Para una potencia prima $\ell^a$ el número de repartos $\binom{a+2}2\le3^a$ se absorbe en $\ell^{\epsilon' a}$ salvo constantes para los pocos primos pequeños, y los signos cuestan un factor fijo. Hölder con $3/2,3$ para los cuadrados y suma diádica tras dividir por la altura dan (16), ajustando $\epsilon$. El factor depende de $H_0$, detalle que se usará con $H_0$ acotado.

**Poda nueva.** Se puede exigir en cada estrella final de grado positivo, además de (10),
$$
 \sum_{e\ne e'} |T_e\cap T_{e'}|\le n^{0{,}102} d_r^2 ,
 \tag{17}
$$
donde se cuentan pares ordenados de parejas de la estrella. Esta condición se impone sobre las parejas que realmente aciertan. La prueba usa la tabla antes de la selección aleatoria.

Fijado un traslado admitido y un $r\in B_h$, tomo las parejas $e$ de $B_h\setminus\{r\}$ con $e\cup\{r\}\in\mathcal E$, con los pesos originales de esas ternas. Sea $S_r$ la suma de sus pesos, $R_r=\max(S_r,\alpha^2 n/r)$. Al agrupar por $x=pq\bmod r$ se obtienen pesos $f_x$ de máximo
$$
 M\ll\alpha Q(1+Q/r),\qquad M/R_r\ll n^{-0{,}236}.
$$
Para dos productos $x,y$ los multiplicadores de un desplazamiento común satisfacen $k x=l y$, por lo que se aplica (11) a su cociente. Para $\nu_r(x,y)>r/K$ el término $K/\nu$ ya cabe en $K^2/r$. Para las demás alturas aplico (16) hasta $H_0=r/K\le n^{0{,}1401}$. Así
$$
 \frac1{R_r^2}\sum_{e,e'} w_{e\cup\{r\}} w_{e'\cup\{r\}} |T_e\cap T_{e'}|
 \ll K^2/r+K n^{o(1)}(M/R_r)^{2/3}(1+H_0^3/r)^{1/3}
 \ll n^{0{,}1}.
 \tag{18}
$$
En el último término vale $0{,}24-2(0{,}236)/3+(3(0{,}1401)-0{,}38)/3<0{,}1$. Se incluye incluso $e=e'$ en el mayorante.

Condiciono ahora en retener $r$. Sea $Y_r$ el número de sus ternas marcadas y retenidas antes de fallos, y $Z_r$ la suma de las intersecciones de (17) para las parejas marcadas y retenidas **con extremos disjuntos**. Por (18),
$$
 \mathbb E Z_r\ll t^4 R_r^2 n^{0{,}1},\qquad
 \mathbb E Y_r^2\ll_L(t^2R_r)^2 .
 \tag{19}
$$
Para el segundo momento las parejas disjuntas cuestan $\le t^4 S_r^2$, la diagonal $t^2 S_r$ y las que comparten un extremo $O_L(t^3 S_r(K+1))$ por el peso total permitido a la pareja de ese extremo con $r$. Se tiene $tK=o(1)$ y $t^2R_r\ge U_r$. En la primera cuenta es esencial el emparejamiento final para no tener que controlar los solapamientos.

Si $Z_r>n^{0{,}101}t^4R_r^2$ quito sus registros. El coste condicional esperado, por (19), Markov y Cauchy, es $\ll_L n^{-0{,}0005}t^2R_r$. Repito luego el borrado de registros en vértices activos con
$$
 d_r<\max\{A U_r,\ n^{-0{,}0005}t^2 R_r\}
$$
hasta estabilizar. Cada etiqueta se cobra una vez como máximo en esta poda. El primer término cuesta $\le A n\beta^2s_C\le0{,}3A n\beta^3$. Para los demás costes se reincorpora el factor $t$ de retener $r$ y se usa
$$
 \mathbb E_h\sum_{r\in B_h}R_r\ll_L n\alpha^3 .
$$
En efecto la suma de $S_r$ es tres veces la suma de pesos ofrecidos, controlada por (8), y $\mathbb E_h s_{B_h}=O(\alpha)$. Se puede poner cero en los traslados descartados. Así todos los costes nuevos salvo $0{,}3A n\beta^3$ son $o_L(n\beta^3)$. Para las estrellas supervivientes $Z_r$ domina la suma de (17) y $n^{0{,}101}t^4R_r^2\le n^{0{,}102}d_r^2$, como se quería.

## 5. Identificación por cuatro parejas y ambigüedad con dos

Fijo una estrella final de $r$, escribo $d=d_r$ y pongo
$$
 E_z=\{e\text{ de la estrella}: z\in T_e\},\qquad y_z=|E_z|/d
 \quad (z\ne0).
$$
Si cuatro parejas distintas admiten una segunda clase en (2), para algún $z\ne0$ todas pertenecen a $E_z$. Con $(a)_j=a(a-1)\cdots(a-j+1)$ basta acotar
$$
 \sum_{z\ne0}\frac{(|E_z|)_4}{(d)_4}.
 \tag{20}
$$

Para $y_z\le n^{-0{,}054}$ la contribución es $O(n^{-0{,}108+0{,}102})$ por (17), pues $\sum_z(|E_z|)_2=\sum_{e\ne e'}|T_e\cap T_{e'}|$. El uso de factoriales descendentes evita el término de la diagonal.

Sea $Z=\{z:y_z\ge\lambda\}$, $N=|Z|$. Por Cauchy sobre las $d$ parejas,
$$
 \lambda^2N^2 d\le\sum_{z,z'\in Z}|E_z\cap E_{z'}|.
 \tag{21}
$$
Aplicamos (10) con $d\ge A U_r$.

* Para $n^{-0{,}054}\le\lambda\le1$ uso el segundo término de (10). Las alturas mayores que $n^{0{,}12}$ y el error cuestan $O(U_r N^2 n^{-0{,}113})$, absorbible en (21). Para las restantes uso (16) con la indicadora de $Z$, $H_0=n^{0{,}12}$ y $H_0^3<r$. Resulta
  $$
    N\ll A^{-3/2} n^{0{,}006+o(1)}\lambda^{-3}.
  $$
  En el tramo $n^{-0{,}054}<y_z\le n^{-0{,}015}$, sumando por niveles diádicos, la contribución a (20) es $O(n^{0{,}006-0{,}015+o(1)})$.
* Para $\lambda\ge n^{-0{,}015}$ uso el primer término de (10). Tomo $H_0=B_0\lambda^{-2}$ con $B_0$ fijo suficientemente grande para absorber el coste de las alturas superiores en (21), pues $A\ge1$. El error $n^{-0{,}045}=o(\lambda^2)$ también se absorbe. Como $H_0^3=o(r)$, se aplica (16) con $\epsilon=1/12$ y resulta
  $$
    N\ll A^{-3/2}\lambda^{-13/4}.
  $$
  Ahora no hay pérdida $n^{o(1)}$ en la constante. La suma diádica de las contribuciones a (20) en el tramo alto es $\ll A^{-3/2}$ por convergencia de la serie de razón $2^{-3/4}$.

Fijando $A$ suficientemente grande, (20) queda por debajo de $1/100$ para todo $n$ suficientemente grande. Las constantes que fijan $A$ en este paso no dependen de $L$. Se prueba (4) aun buscando la alternativa en **todas** las clases de $r$.

Para dos parejas con productos $m_1,m_2$ y posiciones $x_1,x_2$, sea $J_0=\lfloor n^{0{,}999}/(2Q^2)\rfloor$. Entre $0\le i,j\le J_0$ alguna clase de $i m_1-j m_2\bmod r$ aparece al menos $(J_0+1)^2/r$ veces. Restando una solución fija de esa clase se obtienen desplazamientos comunes $k m_1\equiv l m_2\bmod r$ con $|k|,|l|\le J_0$, distintos módulo $r$ porque $J_0<r$ y los dos productos son unidades. Todos conservan posiciones en $I$ por el recorte de los extremos. Hay al menos $n^{2(0{,}999-2v)-v}/4=n^{0{,}0975}/4\ge n^{0{,}09}$ clases posibles en (2). El argumento no asegura que esas alternativas también sirvan para otras parejas.

## 6. Reconstrucción si se dan las ternas

Se entrega la familia de ternas elegidas, sin las posiciones ni los residuos. Conocidos los de algunas etiquetas, si para un $r$ se conocen los ocho extremos de cuatro parejas suyas y la intersección (2) es unitaria, queda determinado $b_r$. La clase verdadera necesariamente pertenece a la intersección. Se prueban todas las cuaternas disponibles y se repite hasta estabilizar. No se necesita un certificado de cuáles son buenas.

Demuestro que existe un conjunto inicial de tamaño $\le n^{0{,}062}$ que permite recuperar simultáneamente todas las clases activas. Pongo $d_{\min}=\min d_r$ entre los activos, omitiendo el caso vacío. Desde una raíz activa construyo un árbol de profundidad $j=4$. En cada nodo interior elijo una cuaterna ordenada de parejas de su estrella que cumpla (4), con un orden fijo de los dos hijos en cada pareja. Prohíbo que se reutilice una etiqueta del árbol. El número total de etiquetas del árbol depende solo de $j$. Por la propiedad de emparejamiento, descartar parejas que toquen cualquiera de las etiquetas ya usadas quita $O_j(1)$ parejas por nodo. Por (4) quedan $\gg d_r^4$ cuaternas en el nodo $r$. Elijo uniformemente de ellas, en orden de construcción desde la raíz. Que se prescriban hijos concretos en $a$ de las cuatro parejas cuesta en probabilidad $O_j(d_{\min}^{-a})$ condicionalmente en toda la historia, pues un solo hijo prescrito determina la pareja en esa estrella.

La clave es contar también las restricciones que suben por el árbol. Si se fijan en lugares dados $k$ de sus $8^j$ hojas, marco esas hojas y marco un nodo cuando alguna pareja de sus hijos esté marcada por completo. Por unicidad de la pareja en las ternas, la etiqueta prima de cada nodo así marcado queda determinada por las prescripciones, o hay contradicción. Sea $c$ el número de parejas de hijos con alguna marca. Entonces
$$
 c\ge \gamma_j k,\qquad
 \gamma_j=\frac47(1-8^{-j}).
 \tag{22}
$$
En efecto, si hay $D$ marcas interiores, $\rho\in\{0,1\}$ indica la marca de la raíz y $b$ parejas tienen dos marcas, entonces $k+D-\rho=c+b$, $b\le c$ y $b\le4D$. Así $7c-4(k-\rho)=3(c-b)+(4D-b)\ge0$. En particular, si la raíz no está marcada se tiene el coeficiente $4/7$. Para la cota general se procede por inducción en la profundidad empezando por $\gamma_0=0$. En cada pareja desde la raíz, si ninguno de los dos hijos está marcado, ambos subárboles tienen el coeficiente $4/7$. Si hay al menos una marca se gana una pareja en el recuento y debajo hay a lo sumo $2\cdot8^{j-1}$ hojas, lo cual permite pasar de $\gamma_{j-1}$ a $\gamma_{j-1}+1/(2\cdot8^{j-1})=\gamma_j$. Esto prueba (22).

Se toma una muestra $S_0$ de las etiquetas activas con probabilidad independiente $\xi=n^{-0{,}0658}$. Dada la muestra, sea $X$ la probabilidad en el árbol aleatorio de que todas sus $m=8^4$ hojas pertenezcan a $S_0$. Se tiene $\mathbb E X=\xi^m$. Dados dos árboles independientes de la misma raíz, condicionalmente en el primero, la probabilidad de que el segundo tenga al menos $k$ hojas comunes con el primero es $O_j(d_{\min}^{-\gamma_j k})$. En efecto hay un número acotado de prescripciones de lugares y valores desde las hojas del primero. Cada una fuerza por (22) al menos $\gamma_j k$ parejas con algún hijo determinado en el segundo árbol. Se usa el coste condicional anterior, multiplicado nodo por nodo.

Por tanto
$$
 \frac{\mathbb E X^2}{(\mathbb E X)^2}
 \le 1+O_j\left(\sum_{k=1}^m(\xi^{-1}d_{\min}^{-\gamma_j})^k\right)
 =1+o(1),
$$
pues $(1-2(757/3000)-v)\gamma_4>0{,}0658$. Por Cauchy, $\mathbb P(X>0)=1-o(1)$, uniformemente en la raíz. Si $X>0$, las hojas de algún árbol bastan para reconstruirla de abajo arriba. La unión de $\lceil 3\log_2 n\rceil$ muestras independientes sirve simultáneamente para todas las raíces con probabilidad $1-o(1)$, pues eventualmente cada fallo individual tiene probabilidad menor que $1/2$. El tamaño esperado de esa unión es
$$
 O(\xi |C|\log n)\ll n^{v-757/3000-0{,}0658}\log n=o(n^{0{,}062}).
$$
Por Markov hay una unión como se afirmó. La reconstrucción sigue siendo válida frente a otra realización que solo mantenga en $I$ un testigo para cada terna, sin exigirle el grado exacto.

## 7. Listas simultáneas sin conocer las ternas

La reducción siguiente admite que una nueva clase de $r$ forme parejas nuevas. Lo pruebo para $\sigma=n^{-\eta}$ con $\eta\in\{0{,}04,0{,}01\}$. Para cada valor tomo monedas adicionales de probabilidad $\sigma$ para todos los primos. $S$ consta de los activos con moneda favorable en la muestra correspondiente. Para $r\in P$, $1\le a<r$ y $0\le j\le\lceil\log_2 K\rceil$, impongo
$$
 N_{r,a,j}=\#\{\{p,q\}\subset S\setminus\{r\}:
       \|a p q/r\|\le 2^j/K\}\le n^{0{,}001}2^j .
 \tag{23}
$$
Las dobles barras dan la distancia al entero más próximo. Se puede exigir esto en (5) sin coste adicional de primer orden.

Para verlo, sorteamos las monedas de probabilidad $t$ del §2 incluso fuera de $B_h$. Fijado un traslado admitido, antes de las podas la intersección de las dos muestras en $B_h$ tiene probabilidad independiente $\tau=t\sigma$ por primo. El grafo de (23) en $B_h$ tiene grado máximo $\ll 2^j Q/K$, por las $O(2^j r/K)$ clases posibles del otro primo y las $\le1+Q/r$ repeticiones por clase. Como $|B_h|\ll\alpha Q$, tiene $\ll 2^j \alpha Q^2/K$ aristas. Con esta $\tau$, tanto $\tau\Delta$ como $\mu$ son $O(2^j)$, ya que $2v-0{,}24-1/300-2(0{,}249+0{,}01)<0$. El momento (15) de orden $10000$ y la unión en $O(Q^2\log n)$ grafos dan probabilidad de fallo $O(n^{-8})$. Descarto las primeras muestras para las cuales, condicionando en ellas, la probabilidad de fallo en las monedas adicionales exceda $1/4$ para alguno de los dos valores de $\eta$. Por Markov cuestan $O(n^{-8})$ en probabilidad, despreciable aun contando $Q^3$ registros. El paso a $S$ solo quita etiquetas.

Fijado ya el resultado de las podas, para cada valor de $\eta$, con probabilidad al menos $0{,}7$ se cumple $s_S\le\beta\sigma$ por Markov, lo que implica $|S|\le n^{b(\eta)}$ con $b(0{,}04)=0{,}088$ y $b(0{,}01)=0{,}118$. En cada estrella activa el número de sus parejas en $S$ es binomial de media $\sigma^2 d_r$, por disjunción de los extremos. Es al menos la mitad de su media simultáneamente con probabilidad $1-o(1)$, pues $\sigma^2 U_r\ge n^{0{,}035233\ldots}$. Aquí basta la cota $\mathbb P(X\le\mu/2)\le\exp(-\mu/8)$ para una binomial, por Markov aplicado a $e^{-X/2}$ y $1-x\le e^{-x}$. Para cada $\eta$ la suma de las probabilidades de fallo es $\le 1/4+0{,}3+o(1)<1$, luego podemos escoger ambas muestras. Si $A\ge4$, cada muestra conserva la clase real de cada activo en el test del §1.

Para toda elección de las clases de $S$, sea $W_r(z)$ el número de parejas de $S\setminus\{r\}$ con $z\in V_r(p,q)$. En una pareja el recorrido en $I$ es una progresión de paso $pq$ de longitud $\le K+1<r$, sin repeticiones módulo $r$. La media $\bar W_r$ es $\le(n s_S^2/2+|S|^2)/r\le(1/2+o(1))\sigma^2U_r$. Para $\widehat W_r(a)=\sum_z W_r(z)\exp(2\pi i a z/r)$, la suma geométrica da
$$
 \max_{a\ne0}|\widehat W_r(a)|\ll
 K\max_{a\ne0}\sum_j 2^{-j}N_{r,a,j}\ll K n^{0{,}001}\log n .
$$
Por otra parte $\sum_{a\ne0}|\widehat W_r(a)|\ll r |S|^2\log n$, sumando por pareja y permutando las frecuencias por $pq$. Parseval da
$$
 \sum_z |W_r(z)-\bar W_r|^2\ll K n^{0{,}001}|S|^2\log^2 n .
$$
Por tanto para $W_r(z)\ge 2\sigma^2 U_r$ el número de opciones es $\le n^{c(\eta)}$ eventualmente, donde $c(0{,}04)=0{,}347$, $c(0{,}01)=0{,}287$. En ambos casos
$$
 0{,}24+0{,}001+2b(\eta)-2(1-2(757/3000)-v-2\eta)<c(\eta).
$$
No se exige que las parejas contadas en $W_r$ formen un emparejamiento. Esto completa la prueba de (5) y sus cinco restricciones.

**Número de perfiles.** Al terminar se pueden quitar los primos inactivos. Cada posición elegida conserva exactamente sus tres aciertos, (3) solo disminuye y las muestras emplean exclusivamente etiquetas activas. En un conjunto activo fijo de $M$ primos, si se conocen las ternas, el §6 da $\exp(O(n^{0{,}062}\log n))$ posibles perfiles activos. Se cuentan tanto las identidades como los residuos del conjunto inicial. Sin conocer las ternas, para $M\ge n^{0{,}1215}$ la segunda muestra de este apartado da a lo sumo
$$
 \exp(O(n^{0{,}118}\log n)) n^{0{,}287M}=n^{(0{,}287+o(1))M}
$$
perfiles activos. Para una familia admisible de $J\ge n^{0{,}243}$ registros la cota inferior de $M$ se sigue de $6J\le M^2$. Sin estos filtros el número de elecciones en las listas sobre ese soporte, antes de imponer las separaciones, es al menos $n^{(u-1/300+o(1))M}$. La comparación no acota el máximo de registros de un solo perfil.

## 8. Un test aritmético simultáneo sobre ciclos forzados

Hay una consecuencia adicional para los registros que salen de la prueba de (5). En realidad se puede añadir a las restricciones de $J_*$ la conclusión de este apartado cuando el número de registros es $\ge n^{0{,}243}$. Para aplicarla se conservan (10) y (17) de la prueba.

**Tres parejas privadas.** En cada estrella, salvo una proporción $o(1)$ de sus ternas de parejas, la intersección de las tres listas (2) tiene tamaño $\le n^{0{,}05}$. En efecto, el número medio de alternativas está mayorado por la suma de (20) cambiando el subíndice $4$ a $3$. Hasta $y_z\le n^{-0{,}054}$ se paga $O(n^{0{,}102-0{,}054})$ por (17). Por encima, la primera cota de niveles después de (21) da $O(n^{0{,}006+o(1)})$ tras sumar $O(\log n)$ niveles. Se aplica Markov.

**El ciclo.** Si hay $J\ge n^{0{,}243}$ registros, se tienen más de $n^{0{,}46}$ ciclos de cuatro vértices $r_1,\ldots,r_4$ con colores $a_1,\ldots,a_4$, todos los ocho primos distintos. Sus ternas son $\{r_i,r_{i+1},a_i\}$ en orden cíclico. Cada ciclo tiene $\gg d_{\min}^{12}$ extensiones del tipo siguiente.

* Se dan para cada $r_i$ tres parejas privadas de su estrella, con los 24 extremos nuevos distintos entre sí y de los ocho primos. Su lista conjunta de (2) tiene tamaño $\le n^{0{,}05}$.
* Al añadir la pareja $\{r_{i+1},a_i\}$ a las tres del centro $r_i$, la intersección se hace unitaria. En particular, **dados los residuos de los 28 primos exteriores**, hay a lo sumo $n^{0{,}05}$ vectores de cuatro residuos centrales que pasan estos tests. Se enumera la primera lista privada y, para cada valor de $r_1$, se resuelven sucesivamente $r_4,r_3,r_2$ y se comprueba de nuevo $r_1$. Se descarta una rama si una intersección exigida no es unitaria.

En cada vector aceptado se puede verificar por el resto chino el único entero $x_i\in I$ del arco $i$ y las doce posiciones privadas. Para los registros reales son todos distintos y $x_i-x_{i-1}=r_i h_i$ con $0<|h_i|\le n/r_i$ y $\sum r_i h_i=0$. El número de vectores se refiere al test de las listas unitarias. No acota todas las soluciones de la última ecuación.

**Cuenta.** En la estrella de $r$ descarto como enlace del ciclo cada pareja para la que menos de $3/4$ de las ternas de parejas restantes completen (4). Por promedio con (4) se descartan a lo sumo $0{,}04d_r$. En el grafo de primos se pone una arista por cada pareja de cada registro, coloreada por el tercer primo. Es simple y tiene colores distintos en aristas incidentes. Quito una arista si en cualquiera de sus extremos falla el requisito de enlace, que en $r$ se comprueba con la pareja de los otros dos primos del registro. Se pierden a lo sumo $2\cdot 0{,}04\sum_r d_r=0{,}24J$ aristas de las $3J$ iniciales.

Con $M\le0{,}3 Q\beta$ vértices la traza de la cuarta potencia de la matriz de adyacencia es $\gg(J/M)^4$ por el cociente de Rayleigh del vector constante. Los paseos con vértice repetido cuestan $O(M^3)$. Igual coste tienen las coincidencias de colores opuestos, pues dados tres vértices fijar el color de la arista que falta en uno de ellos determina el cuarto. Si un color coincide con un vértice ajeno a la arista, los dos extremos ya determinan ese vértice. No coincide con un extremo por definición. Quedan los ciclos afirmados aun dividiendo entre ocho escrituras, pues
$$
 4(0{,}243-v+757/3000)>0{,}46>3(v-757/3000).
$$
En cada centro, entre las $\gg d_r^3$ opciones de completar el enlace se pueden quitar las de lista privada demasiado grande, $o(d_r^3)$, y las que usan una etiqueta ya ocupada, $O(d_r^2)$ por el emparejamiento. Sucesivamente en los cuatro centros queda el número de extensiones anunciado.

## 9. Por qué el ciclo sin las otras estrellas no basta

Pruebo un contraste asintótico con clases simultáneas. Para todo grafo simple con suma de números de vértices y aristas $\le n^{0{,}126}$ se puede elegir un primo de $P$ por vértice y otro **privado por arista**, todos distintos, y realizar cada arista por una posición de grado exactamente tres de esas etiquetas, con la pareja de sus extremos y su primo privado. Se cumplen la masa, las dos separaciones, (1) y la unicidad de la pareja en los registros. No se impone el mínimo de grados. Así se pueden realizar estrellas de grado $\gg n^{0{,}125}$ o ciclos con grandes estrellas alrededor de sus centros. Las etiquetas privadas de esas realizaciones tienen grado uno.

### 9.1. Elección de las etiquetas y de los extremos del grafo

Por Mertens, $|P|\ge(s+o(1))n^u$. Se eligen etiquetas sucesivamente, primero los vértices y luego las aristas. La separación de primos cuesta $O(n^{0{,}126+0{,}248})$ exclusiones. Para (1), fijadas las dos etiquetas anteriores y el papel de la nueva, hay $O(n^{0{,}001}(1+Q/n^u))$ opciones excluidas, por divisores o congruencia lineal. Multiplicando por $O(n^{2(0{,}126)})$ siguen siendo $o(n^u)$. Para el privado $r$ de una arista $p,q$ evito además
$$
  a p q\equiv b\bmod r,\qquad
  1\le a\le n^{0{,}14},\quad |b|\le n^{0{,}20}.
 \tag{24}
$$
Hay $O(n^{0{,}34})$ posibilidades excluidas por divisores del entero no nulo $apq-b$. La masa total es $\le n^{0{,}126-u}=o(\beta)$. Se pueden elegir de antemano coordenadas en las listas de los vértices del grafo, pues cada opción anterior veta $O(1/t)$ enteros y $n^{0{,}126}/t=o(\alpha n^u)$.

### 9.2. Realización simultánea

Para la arista $p,q$ recorro en $[n/4,n/2]$ la progresión de sus dos clases. Tiene longitud $N\asymp n/(pq)\gg n^{1-2v}$. Las fracciones $(x-c_r)/r$ de sus puntos siguen una progresión módulo uno de paso $pq/r$. Escribo $S_a$ para su suma exponencial en frecuencia $a$ y $H_1=\lfloor n^{0{,}14}\rfloor$. Por (24) los múltiplos $a pq/r$, $0\le a\le H_1$, están separados entre sí en el círculo por al menos $n^{0{,}20}/r$. Por la geométrica y ordenando las distancias al cero,
$$
 \sum_{1\le a\le H_1}|S_a|\ll r n^{-0{,}20}\log n=o(N).
 \tag{25}
$$

Al menos $\gg\alpha N$ puntos dan una coordenada ofrecida. Para verlo sea $F_H(z)=H^{-1}|\sum_{0\le j<H}\exp(2\pi i jz)|^2$. Tiene integral uno, coeficientes de módulo $\le1$ y es $\ll1/(H\|z\|^2)$ fuera del cero. Convoluciono $F_{H_1}$ con la indicadora de la mitad central del arco $[0,\lfloor\alpha r\rfloor/r)$. La función resultante está entre cero y uno, tiene media $\sim\alpha/2$ y los demás coeficientes son $O(\alpha)$, nulos para $|a|\ge H_1$. Fuera del arco completo es $O(1/(H_1\alpha))=o(\alpha)$. Al sumar sobre la progresión se obtiene la afirmación por (25).

Cada coordenada anterior prohíbe un intervalo de longitud $\le 2/t$ en las coordenadas del nuevo primo $r$. La cantidad de puntos de la progresión dentro de este intervalo es $O(N/(tr))$. En efecto, se centra allí $F_{H_2}$ con $H_2=\lfloor tr/8\rfloor\le H_1$. En todo el intervalo es $\gg H_2$ por la razón de senos y la suma del núcleo es $O(N)$ por (25). En conjunto se pierden $O(n^{0{,}126} N/(t n^u))=o(\alpha N)$ puntos.

Cada otra etiqueta ya asignada distinta de $p,q$ excluye a lo sumo un punto porque $N<r'$ para todo $r'\in P$ y el paso es invertible. Para que el nuevo primo tampoco acierte en una posición ya elegida, cada una de éstas excluye a lo sumo un punto por la misma razón módulo $r$. Ambas cuentas son $O(n^{0{,}126})=o(\alpha N)$. Se puede escoger el punto y fijar la clase del privado, y continuar hasta el final. El orden preserva exactamente los tres aciertos. La distinción entre aristas de un grafo y colores privados es esencial. Una pareja no se repite porque el grafo es simple y cada color se reserva a una sola arista.

El antecedente [B-116, §§2–4](../ciclosprimos/informe.md) también separa ciclos y controla colores, allí con aristas de diferencia prima en la mitad superior. Aquí cada testigo es una posición común a tres clases de esta subbanda, y el argumento usa (24)–(25) en lugar de las etiquetas de divisores de B-116.

## 10. Alcance y siguiente ensayo

La reconstrucción del §6 supone dadas las ternas. Sin ellas, el §7 deja muchas clases posibles y el §8 solo controla las soluciones centrales de una configuración **fijados** los residuos exteriores. No hay cota suficiente para el número de configuraciones que se pueden sostener a la vez. El §9 no es un contraejemplo a (5) ni a la pregunta inicial. Tampoco una sola familia de Steiner parcial con las incidencias necesarias decide si los residuos son simultáneos.

El siguiente ensayo es contar por parejas de centros los caminos de dos arcos del §8 que comparten los extremos y admiten las listas privadas cortas en ambos sentidos. Para una sola elección global de clases, acotar por $O(n^{4\cdot0{,}243}/M^4)$ los ciclos orientados con enlaces admisibles del grafo de $M$ vértices del §8, después de la poda y en el régimen $J\ge n^{0{,}243}$, bastaría por su cota inferior. Hay que sumar las posibilidades exteriores sin reiniciar su elección en cada camino. La mera ecuación de cierre en $h_i$ y los grados de los centros permiten los ejemplos del §9.

## 11. Procedencia y reproducción

Autor de B-184 en `r20/emparejadas`, base `76f7722eb5b5cf1ab07d1466d0597e501f8aab62`, cabeza `695a9f71ef4a7055b01f498abcf3091e0a9428ac`, estado, prioridad y catálogo `25/6/44`. Sin remoto. La reserva es `d9da64ff6d8f41309fb25326a3b0141369a12d3c91eec374c4f5d405f4e5fbb3`. Cotejé luego `main` en `51e44119ea6a306809b8ede0927fb99162f61296`, `29/6/50`. Los antecedentes de la ficha no cambiaron. Las dos últimas referencias de la tabla son posteriores a la reserva.

Leí las tres fuentes de la ficha, las pruebas correspondientes y el control de B-176. El §2 reproduce la transferencia de B-171 y B-176 en esta banda y usa el recorte elemental de B-182. El §9 contrasta con B-116 sin depender de las entradas sobre progresiones de esa construcción. La lectura del archivo histórico, mapa, diario e intentos fue parcial, como también la de las ampliaciones de los revisores. Consulté en particular el [control de vías](../../pathways/control-2648.md) y partes de los argumentos anteriores sobre [ciclos de un primo común](../comun/informe.md) y [sincronización](../hexagonos/informe.md). Los ciclos del §8 usan emparejamientos en todos los primos y un test sobre clases compartidas.

| Fuente en `research/` | SHA-256 |
|---|---|
| `packets/listas_intervalo/informe.md` | `1bf6ffa6246bd25d9efb473415b98baacd29466a03309ea325270e04a62c7224` |
| `packets/listas_intervalo/verificar.py` | `7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a` |
| `packets/ofertas_fijas/alcance.md` | `dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0` |
| `packets/ofertas_fijas/informe.md` | `aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515` |
| `packets/ciclosprimos/alcance.md` | `6f58bdb1e60e11eb21b2c5cb51cb9c745fcbbafc772bd8f62fe6fcdf1e70a5f2` |
| `packets/ciclosprimos/informe.md` | `b459799caa176aaa3a1a50154fdccd20bd4ab9995e5716fb2764fa02ed83f334` |
| `reviews/listas_fijas/dictamen.md` | `0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3` |
| `reviews/doscentros/informe.md` | `1463751ddb9b8c85bbde23115752c16376b649bc1cb7f56200f41207f3f0e1f0` |
| `packets/listas_intervalo/alcance.md` | `2f4a66ab6b8157d92521255014b6bad263a2386b0aef6a1fbb05e0c0b73a1571` |
| `reviews/separadas/informe.md` | `27190f18b7273427c92b5d40536d23c3211ac6cc5fa3fc60815083aaa0792958` |

Con Python 3.12.14 ejecuté desde la raíz de la copia los siguientes controles.

~~~sh
python3 -B research/packets/emparejadas/verificar.py
python3 -B research/packets/emparejadas/verificar.py --self-test
python3 -B research/packets/listas_intervalo/verificar.py
python3 -B research/packets/listas_intervalo/verificar.py --self-test
python3 -B tools/verification/packet_gate.py lint-verifier research/packets/emparejadas/verificar.py --strict-warnings --json
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/emparejadas --allow-no-receipt --strict-warnings --json
git diff --check
git diff --no-index --check /dev/null research/packets/emparejadas/informe.md
git diff --no-index --check /dev/null research/packets/emparejadas/verificar.py
python3 -B tools/check_public.py
~~~

Repetí los cuatro primeros con `-O`. Con y sin optimización los códigos fueron `0, 10, 0, 10`. Las salidas propias fueron

~~~text
CONTROL_OK momentos=3 ternas_ambiguas=4 extremos=2 semillas=2 rectas=538 alturas=1514 energías=176 grafos=1024 árboles=1076 filtros=12 sitios=16 vectores=80 soluciones=1
VIOLATION: tres parejas fijan la clase [1, 140, 172]
~~~

El [programa](verificar.py) tiene SHA-256 `92c20ee1d589e1c5b4b385c573be53b1c03bf261d397d4af27e5f6d3af83e055`. Las salidas tienen huellas `0743808c52d1fd4a0ab9f65de03acc4b7df178d73681776a7b6b9267a516ce5b` y `a16bb527d201cb87f819e2ee96bb22ee5943f3e64c766a5c986481a5bec35144`. Para B-176 se reprodujeron `efa495957d2025b2e80a07c566b8363b5fed7aa9bd77a3ffafb926a553c7376a` y `06d1e82606a9204b877a906d5b4b631581853a553cff7934a818ace2bfcc91bb`, con su fallo en `2109`. El control estático pasó sin avisos, sin exigir recibo ni manifiesto de constantes. Las diferencias no dieron diagnósticos de espacios en la entrega final. En `--no-index` el código 1 refleja la diferencia con el fichero vacío. Pasó el control público local.

El fallo provocado usa $n=2500000$, centro $211$ y cuatro parejas. Cada una de las cuatro elecciones de tres parejas conserva más de una clase mientras que las cuatro juntas dejan solo $172$. En $n=3800000$ se contrastó el recorrido del ciclo del §8 con las 80 combinaciones de las cuatro listas privadas y las 16 posiciones de grado tres. También se controlaron las cuentas de alturas, los momentos, la recurrencia de las marcas y la consecuencia de Parseval para las listas. Las instancias pequeñas sirven para esas cuentas locales. No se afirma que sus primos estén en la estrecha banda asintótica ni que satisfagan el grado mínimo. Las pruebas escritas necesitan revisión independiente. No se ejecutó Lean.
