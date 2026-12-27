# B-239 · Cuatro sitios, un solo primo común y productos sin repetir

**Autoría.** Codex, agente `listas_dobles`, rama `r20/listas_dobles`. Encargo en `59455226e9e005e89328e47fad294c603346567f`, copia `d6d2e43016e97cae1102102735f77ab200256e66`, versiones 70/10/117. Prueba escrita de autor. Se usan el determinante de B-218, las listas del orquestador en B-232, las precisiones de sus revisores y una entrada externa de Rudnev.

**Resultado.** En el régimen crítico, tras trasladar todas las clases por un mismo entero, se puede excluir el segundo primo común incluso **dentro** de las listas dobles. Los dos sitios de una lista cumplen además una restricción de coprimalidad cuantitativa en sus cocientes. Para casi todas las direcciones se conservan muchos pares de listas en los grupos de B-232. Las cuatro parejas de productos entre esas dos listas se pueden contar sin ninguna repetición, simultáneamente en todo el intervalo de direcciones. Con pérdidas arbitrariamente pequeñas se obtienen $n^{4u-o(1)}$ parejas distintas de productos olvidando las marcas.

La prueba no mejora por ahora la potencia incondicional del exceso. Hay un ahorro de potencia para los productos muy repetidos de un sitio y para las coincidencias que comparten un primo adicional en la población y el promedio precisados abajo. Queda abierta la cota para las coincidencias supervivientes.

**Pregunta y ensayo inicial.** Intenté retirar las marcas de las raíces de §5 de B-232 y contar las parejas de productos una sola vez. Las dos apariciones del ejemplo de 825 primos del revisor impiden la inyectividad literal. Conservé entonces las dos progresiones de cada lista y varié el origen del intervalo. El criterio de cierre era ahorrar en la potencia de $W_S$ o encontrar una restricción aritmética que descarte una parte identificable de las coincidencias de B-232.

## 1. Enunciado preciso

Fijemos $1/e\le u\le0{,}37$, $1<b<2$ y $0<\beta\le\delta/1000$. Defino
$$
 P=n^u,\quad \delta=(3u-1)/2,\quad S=(P,bP]\cap\mathbb P,\quad
 s=|S|,\quad N=\binom{s}{2},\quad K=\lceil n/P^2\rceil,
$$
$$
 D=\sqrt{s/K},\qquad B=KD=\sqrt{sK},\qquad M_*=NB,\qquad
 A=D n^\beta,\qquad Q=\lceil D^{6/5}\rceil .
$$
Por el teorema de los números primos $s\asymp P/\log n$ y $D\asymp n^\delta/\sqrt{\log n}$. Los costes implícitos pueden depender de $b,u,\beta$. Para una clase $a_p$ por primo de $S$, sean $L_y=\{p\in S:y\equiv a_p\bmod p\}$, $d(y)=|L_y|$, $W_S=\sum_{y=1}^n(d(y)-1)_+$. No se supone cobertura.

Para $e=\{p,q\}$ escribo $M_e=pq$, $S_e=p+q$ y $z_e\in[1,M_e]$ para el origen de su progresión común. Una marca $(e,r,y)$ tiene $\{p,q,r\}\subseteq L_y$, con tres primos distintos. Usaré sitios $n/2\le y\le3n/4$. Tras trasladar las clases por $\tau\in[0,\lfloor n/4\rfloor]\cap\mathbb Z$, el sitio es $y+\tau$, con los mismos primos. Su índice ordinario y el origen de su fila son
$$
 t_e^\tau=t_e+j_e(\tau),\qquad t_e=\lfloor(y-1)/M_e\rfloor,\quad
 j_e(\tau)=\lfloor(z_e+\tau-1)/M_e\rfloor,\quad
 z_e^\tau=z_e+\tau-j_e(\tau)M_e .
 \tag{1}
$$
El índice depende de la marca. Se mantiene $1\le z_e^\tau\le M_e$, incluso en el residuo cero.

**Teorema.** Si $n$ es suficientemente grande y
$$
 W_S\le n^{1-\delta+\beta},                                      \tag{2}
$$
para todos salvo $O(n^{1-\beta})$ de esos $\tau$ se cumplen los apartados siguientes.

1. Hay $\gg M_* n^{-2\beta}$ listas de dos marcas que no repiten ninguna marca, con las propiedades 1 y 2 de [B-232, §1](../cinco_primos/informe.md) para $J_1=J_2=1$ en las clases trasladadas. En particular fijan $r$, el índice $t=t_e^\tau$, la celda $\lfloor M_e/P^2\rfloor$ y $M_e\bmod r$. Sus dos sitios distintos satisfacen **$L_y\cap L_{y'}=\{r\}$** y $|M_e-M_f|>P^2/Q$. El recuento $R_{3\beta}(1,1)$ usa las multiplicidades originales de las clases trasladadas antes de cualquier retirada.
2. Elegidas las raíces antes de consultar direcciones, en cualquier intervalo $\Theta$ de $\lfloor P\rfloor$ enteros consecutivos, para todos salvo $O(Pn^{-\beta})$ valores $\theta$, se agrupan todas salvo una fracción $O(n^{-\beta})$ de las listas como en B-232, en tamaños al menos $D n^{-10\beta}/4$. En un grupo se fijan $r,t$ y celda. Las raíces tienen productos originales distintos módulo $r$ y coinciden en
$$
 ((p+\theta)(q+\theta),\ z_e^\tau-t\theta S_e)\pmod r.
$$
   Cualesquiera dos sitios distintos del grupo comparten exactamente $r$, incluso si son de la misma lista.
3. En cada una de esas direcciones se pueden seleccionar $\gg Ns n^{-52\beta}$ pares no ordenados de listas del mismo grupo. Si sus filas son $e,f$ y $g,h$, se registran las **cuatro** parejas no ordenadas de productos, una fila de cada lado. Ninguna de esas parejas se repite en toda la selección a lo largo de $\Theta$. Para cada una se tiene $|M_i-M_j|\ge P^2 n^{-20\beta}$. La selección de pares puede depender del intervalo. No se exige que una lista intervenga una sola vez en esos pares.
4. Para dos marcas $i,j$ de la misma lista, o una de cada lista de un par seleccionado, pongo
$$
 \epsilon_{ij}=\begin{cases}r&\text{en la misma lista},\\
                         1&\text{entre listas},\end{cases}
 \quad
 h=\frac{M_i-M_j}{\epsilon_{ij}},\quad
 k=\frac{z_i^\tau-z_j^\tau}{\epsilon_{ij}},\quad
 \nu=\frac{y_i-y_j}{r}.
$$
   Los tres son enteros y $\epsilon_{ij}(th+k)=r\nu$. En la misma lista $\epsilon_{ij}=r$ por definición y entre listas $r\nmid h$ por los residuos distintos. Así $g=\gcd(|h|,|\nu|)=\gcd(|h|,|k|)$, y simultáneamente
$$
 \frac{\max(|h|,|k|)}{g}>
 \begin{cases}
 \sqrt D\,n^{-8\beta}&\text{en la misma lista},\\
 P\sqrt D\,n^{-24\beta}&\text{entre listas seleccionadas}.
 \end{cases}                                                     \tag{3}
$$
   En particular las seis comparaciones de un par seleccionado tienen $g\ll P D^{-1/2}n^{24\beta}$. En (3) se usa la altura de la fracción reducida. No se exige por separado que numerador y denominador sean grandes.

El traslado solo transporta la zona indicada del intervalo original. No se presupone que (2) valga en las clases trasladadas ni que el origen $\tau=0$ sea bueno. Las listas, los cuatro sitios y las congruencias siguen siendo de clases enteras verdaderas, con una sola clase por primo.

## 2. Un ahorro local por rectángulos de productos

Sea $A_0\subseteq S$ de tamaño $d\le2\sqrt s$. Para $r\in A_0$ y $m\in\mathbb F_r^*$ sea $w_{r,m}$ el número de parejas no ordenadas de $A_0\setminus\{r\}$ con producto congruente con $m$. Con $\eta=1/50$ se tiene uniformemente
$$
 \sum_{r\in A_0}\sum_{m:\ w_{r,m}\ge d^{1-\eta}} w_{r,m}
 \ll d^{3-\eta}.                                                 \tag{4}
$$
Solo hace falta tratar $d$ grande. Sea $Y_r$ el conjunto de esos residuos populares y $X_r$ el conjunto de sus productos **enteros** entre las parejas de $A_0\setminus\{r\}$. Se tiene $|Y_r|\le d^{1+\eta}$. Cada residuo lleva a lo sumo $d$ productos, porque fijar un extremo determina el otro módulo $r$ y los primos son distintos módulo $r$ en la banda. Los productos enteros distinguen las parejas.

Supongamos $\sum_r|X_r|\ge d^{3-\eta}$. Si $f(M)$ cuenta los $X_r$ que contienen $M$, la suma de $f^3$ es al menos $d^{5-3\eta}$ por Hölder sobre a lo sumo $d^2$ productos. Existe $r_0$ tal que
$$
 \sum_{r,s'\ \mathrm{distintos\ entre\ sí\ y\ de}\ r_0}
 |X_{r_0}\cap X_r\cap X_{s'}|\gg d^{4-3\eta}.
$$
Los términos descartados cuestan $O(d^3)$ después de fijar $r_0$.

Para cada $r,s'$ de la suma guardamos la parte mayor de esa intersección en una sola celda $\lfloor2M/P^2\rfloor$. Hay a lo sumo ocho celdas. Escribamos $z_{r,s'}$ para su tamaño. Los productos de esa parte dan aristas distintas en $Y_r\times Y_{s'}$ por el resto chino y la anchura de la celda. Contando rectángulos ordenados, incluso degenerados, dos aplicaciones de Cauchy dan al menos $z_{r,s'}^4/d^{4+4\eta}$. Los degenerados tienen un coste $O(z_{r,s'}d^{1+\eta})$, por elegir una arista y luego otra de la misma fila o columna. La suma de los no degenerados es por tanto
$$
 \gg d^{6-16\eta}-O(d^{5+\eta}),
$$
pues $\sum z^4\ge(\sum z)^4/d^6$.

Sean $x,y,z,w$ los productos del rectángulo en orden de lectura por filas. Entonces $r\mid x-y$, $s'\mid x-z$ y $rs'\mid x+w-y-z$. La diferencia de sumas tiene módulo menor que $P^2$ por la **media** celda escogida. Se deduce
$$
 x+w=y+z\quad\text{en los enteros}.
$$
Además $x-y,x-z$ son no nulos, de módulo menor que $P^2$, y determinan cada uno su único divisor primo mayor que $P$ si existe. De ahí que una misma cuaterna ordenada cuente a lo sumo una vez. Con $E^+$ para el número de soluciones ordenadas de una igualdad de dos sumas de dos elementos, queda
$$
 d^{6-16\eta}\ll E^+_{\mathbb Z}(X_{r_0})
              \le d^3 E^+_{\mathbb F_{r_0}}(Y_{r_0}).             \tag{5}
$$
En la última desigualdad se eligen tres elevaciones. La cuarta queda determinada en los enteros.

Pongamos $C=(A_0\setminus\{r_0\})\bmod r_0$, $Y=Y_{r_0}$. Cada solución $x+y=x'+y'$ en $Y$ da al menos $d^{2-2\eta}$ soluciones de
$$
 p q+y=p'q'+y',\qquad p,q,p',q'\in C,\quad y,y'\in Y.
$$
En efecto, para cada uno de $x,x'$ se pueden escoger independientemente al menos $d^{1-\eta}$ parejas y orientarlas por orden creciente de sus representantes. Se permiten extremos comunes entre las dos, y cada elección recupera $x,x'$.

Aplicamos [Rudnev, teorema 3, p. 4](https://arxiv.org/pdf/1407.0426v5#page=4) a los puntos $(q,p',y)$ y planos $pX-q'Y_1+Z=y'$ en la carta afín de $\mathbb P^3$. Hay $m=|C|^2|Y|$ objetos distintos de cada tipo. Es característica impar, $m\le d^{3+\eta}\ll r_0^2$. Los planos son puntos de una caja cartesiana en la carta dual con coeficiente de $Z$ igual a uno. Cualquier recta contiene a lo sumo $d^{1+\eta}$ de ellos, proyectando en una coordenada no constante. Por el teorema, las incidencias son $O(m^{3/2}+m d^{1+\eta})$, y así
$$
 E^+_{\mathbb F_{r_0}}(Y)\ll d^{5/2+7\eta/2}.
$$
Esto contradice (5) para $d$ grande, pues $6-16\eta>11/2+7\eta/2$ y $6-16\eta>5+\eta$. Queda probado (4). El argumento usa productos antes de fijar el índice. Aplicarlo solo a los de un índice no justificaría el paso que sigue.

## 3. Población original y una única retirada de filas

Trabajamos primero con los sitios de $[n/2,3n/4]$ que satisfacen
$$
 D n^{-2\beta}\le d(y)\le A,\qquad
 |p-q|>8b^4 P/K\ \text{para }p\ne q\text{ en }L_y .
 \tag{6}
$$
Estos sitios ya satisfacen $d(y)\le2\sqrt s$. Los resultados (1) y (8) de [B-218](../incidencias_altas/informe.md) dan
$$
 \sum_{d>2\sqrt s}d^2\le2s^2,\qquad
 \sum_{d\le2\sqrt s}d(d-1)(d-2)\ll M_* .
 \tag{7}
$$
La segunda usa todas las filas y pesos uno. Para comprobar la escala de la aplicación, al usar $(M_e:z_e:1)$ el dato modular del tercero es $t_e\in[0,K)$ pues $K<P$. La cota de norma de B-218 (7) antes de devolver las marcas apartadas y Cauchy en $sK$ coordenadas dan para la media $m$ por fila
$$
 m/B\le O(1)+O\big(\sqrt{m\,n^\xi/\sqrt N}\big)+O(K/B)
$$
con $\xi>0$ arbitrariamente pequeño. Como $B n^\xi/\sqrt N=o(1)$ resulta $m=O(B)$. Aquí la retirada de coste $O(K)$ por fila se paga una sola vez. Las marcas de grado mayor que $2\sqrt s$ nunca entran en la media. En el centro común sin recortar esa conclusión sería falsa.

Cada pareja tiene $\gg K$ términos en el cuarto de intervalo elegido. Por (2) los grados bajos cuestan en parejas $\ll D n^{-2\beta} W_S=o(NK)$. Por (7) los altos cuestan $O(s^2+M_*/A)=o(NK)$. Los sitios con primos cercanos, una vez recortados los grados, cuestan $O(sP A^2)=o(NK)$, al contar $O(sP/K)$ parejas cercanas y hasta $K$ sitios por pareja. Quedan $\gg NK$ parejas con sitio y, llamando $m_0$ al número de marcas,
$$
 M_* n^{-2\beta}\ll m_0\ll M_* .                                 \tag{8}
$$

Aplicamos (4) en cada sitio con $A_0=L_y$ y retiramos las marcas de los residuos populares allí. La pérdida es $O(m_0 (D n^{-2\beta})^{-\eta})=o(m_0)$. Para cada $r,m$ y sitio quedan, aun juntando todos los índices, a lo sumo
$$
 V=A^{49/50}                                                      \tag{9}
$$
marcas con tercero $r$ y producto reducido $m$.

### Centros racionales en intervalos de primos

Se necesita una retirada independiente de los orígenes, común para los §§4–6. Un centro $c$ será un racional de altura, máximo del módulo del numerador y denominador reducidos, a lo sumo $n^{C_0}$ con $C_0$ fijo suficientemente grande. Escribo $S_c=\{p\in S:c\equiv a_p\bmod p\}$, exigiendo que la reducción esté definida. Para $c\ne c'$ se tiene $|S_c\cap S_{c'}|\le C_1=3(2C_0+1)$ por el numerador de $c-c'$.

Tomamos primero $U=S$, y luego por separado cada uno de los subconjuntos $U$ de la partición de $S$ en intervalos de anchura $P/Q$ iniciados en $P$. Se permiten los últimos intervalos incompletos. Si
$$
 |S_c\cap U|> C_2\sqrt{s}\quad(U=S),\qquad
 |S_c\cap U|> C_2\sqrt{2P/Q}\quad(\text{intervalos}),
$$
con $C_2>2+\sqrt{2C_1}$, se quitan las filas con ambos extremos en $S_c$ y al menos uno en $U$. Para cada $U$ la suma de $|S_c\cap U|$ de los centros indicados es $\le2|U|$. En efecto, si $j$ centros tienen suma $v$, Cauchy da $v^2/|U|\le v+C_1 j^2\le v+v^2/(2|U|)$ porque cada umbral domina $C_2\sqrt{|U|}$. Se omiten los $U$ vacíos.

El tamaño de cualquiera de estos centros supera $A$, así que en (6) se tiene $y\ne c$. El numerador de $y-c$ limita a $O_{C_0}(1)$ los primos de $L_y\cap S_c$. En consecuencia el coste para $U,c$ en marcas está dominado por una constante por
$$
 \sum_y |L_y\cap S_c\cap U|\,(d(y)-1)_+
 \ \le |S_c\cap U|\,sK ,
$$
por contar encuentros de dos primos. La retirada conjunta cuesta $O(NK)=o(m_0)$. Se descartan las filas completas respecto a las marcas de (6). Los centros retirados se definen en las clases originales.

Para la elección de $C_0$, bastan los grados fijos de los dos argumentos de determinante que siguen. Se eligen antes, según $\beta$, por el apéndice de B-218 con altura $\le n^2$ y pérdida a lo sumo $n^\beta$. Si $k_*$ es el mayor de esos grados de corte y 2, sirve $C_0=100(k_*+1)^3$. Los menores en grado $d_0\le k_*$ de la matriz de monomios en puntos enteros de esa altura tienen módulo $\le l! n^{2d_0 l}$ con $l\le\binom{d_0+2}2$. Esto cubre las raíces de las restricciones lineales que aparecen abajo, la resta de $\tau$ y las rectas por dos puntos.

Finalmente agrupamos las marcas disponibles por
$$
 \gamma=(r,M_e\bmod r,\lfloor M_e/P^2\rfloor),\qquad
 L_\gamma=\#\{\text{marcas del grupo}\}.
$$
Retiramos los grupos con $L_\gamma<B n^{-3\beta}$, de coste $O(s P B n^{-3\beta})=o(m_0)$. Llamo $\mathcal M$ a la población restante, $m_* =|\mathcal M|=(1-o(1))m_0$. Se fija **antes** de trasladar. Para cada $e,r$ hay como máximo un sitio porque $P^3>n$. En cada $\gamma$ las parejas forman un emparejamiento, aun con índices diferentes, por la determinación del otro extremo módulo $r$. Los tamaños $L_\gamma$ se siguen midiendo en $\mathcal M$.

## 4. Dos consecuencias del determinante

Detallo las variantes necesarias porque la retirada por término de B-218 (2), si se repitiera para cada anclaje, no daría por sí sola el segundo momento que se usa aquí.

### 4.1. Energía simultánea sin nuevas retiradas

Sea $\mathcal E$ una subfamilia de filas de $\mathcal M$ de cardinal $F\ge F_0=\lceil B^2 n^{12\beta}\rceil$. Elíjanse enteros $Y_e=z_e+j_e M_e$, $|Y_e|\le 2n$, incluso dependiendo de todas las clases. Etiquetamos cualquier subconjunto de las marcas de esas filas por $(r,\lambda)$ con $\lambda=(a_r-Y_e)/M_e\bmod r$. Si las multiplicidades son $f_{r,\lambda}$, entonces
$$
 \sum_{r,\lambda} f_{r,\lambda}^2\ll F^2 .                        \tag{10}
$$
Las marcas de $\mathcal M$ se pueden usar todas, con los mismos recortes previos para cada consulta.

Para verlo aplico §§2–4 de B-218 a los puntos distintos $(M_e:Y_e:1)$. Hay margen para la hipótesis $F\ge n^{1-u+11\beta}$. En su (7) se admite $\xi=\beta$ porque $F\le N$ y el margen es $11\beta$. Cada fila tiene a lo sumo $K A=B n^\beta$ marcas, de modo que $(B n^\beta)n^\xi/\sqrt F=o(1)$. Recuerdo el paso que da (7). En un bloque con determinante no nulo, de grado $R$, cada grupo de $v$ filas sobre una recta modular válida da a cualquier menor de esas filas valoración al menos $v^2/(2D')-v$, con $D'=R+1$ en el plano y $D'=d_0$ en curva de grado fijo $d_0$. Se filtra por potencias de la recta, inyectivas al multiplicar módulo la curva si la recta no la divide. Los menores se combinan por Laplace. En cada etapa con $F_i$ filas se toma $R_i=\lfloor\sqrt{F_i}\,n^{-\xi}\rfloor$, hasta $F_i\le n^{0{,}39}$. El resto de cada etapa tiene $O(F_i n^{-\xi})$ puntos por B-218 (6). La suma de $F_i/(F R_i)$ es $O(n^\xi/\sqrt F)$ y el último resto cuesta en norma normalizada a lo sumo $n^{0{,}39}\sqrt{s}/F=o(1)$. Así la parte válida tiene norma $O(F)$ sin normalizar. Los divisores excepcionales de componentes no lineales de grado fijo cuestan $O(1)$ por fila por el resultante de B-218 §3, por tanto también $O(F)$ en norma. No hay divisores de $M_e$ entre los terceros.

Falta el caso de las rectas. Asigno cada fila de esa parte a la recta de su bloque y junto todas las copias de una misma recta. Las verticales no dan excepciones. En una recta $Y=c+aX$ los divisores de los denominadores cuestan $O(1)$ por fila. Fuera de ellos, una etiqueta excepcional requiere simultáneamente
$$
 c\equiv a_r,\qquad a\equiv-\lambda\pmod r.
$$
Dos rectas racionales distintas comparten $O(1)$ de esas etiquetas por la diferencia no nula de una de sus coordenadas, de altura polinómica. Una misma recta lleva $O(s)$ filas. En efecto, salvo los $O(1)$ primos de los denominadores, cada extremo está en $S_c$ por reducir $Y_e$ módulo ese extremo. O se quitaron todas las parejas de $S_c$ o $|S_c|\ll\sqrt s$, y los extremos excepcionales solo aportan $O(s)$ filas. Para una fila hay $O(K)$ etiquetas excepcionales, pues en el sitio real $y\ne c$ se exige $r\mid\operatorname{num}(y-c)$, y en $y=c$ hay a lo sumo $A=o(K)$ marcas. Esto se aplica a los orígenes $Y_e$ aunque no sean el sitio real.

Por tanto el cuadrado de la norma de las excepciones lineales, contando parejas de filas, es $O(F^2+FsK)=O(F^2)$. Sumando las normas queda (10). Para $F<F_0$ podemos completar hasta $F_0$ con filas de $\mathcal M$ sin asignarles marcas. Hay suficientes por (8) y la cota $B n^\beta$ por fila. En general se usará la cota $O(F^2+F_0^2)$.

### 4.2. Puntos en celdas estrechas de producto

Para cada $\tau$ fijado se pueden retirar $o(m_0)$ marcas de $\mathcal M$ para que cada marca restante tenga a lo sumo $3 D n^{-5\beta}$ compañeras con los mismos $r,t^\tau,M\bmod r$ y
$$
 |M-M'|\le P^2/Q.                                                \tag{11}
$$
La retirada aquí sí puede cambiar con $\tau$.

Dividimos los productos en celdas $I_j$ por $\lfloor Q M/P^2\rfloor$. En una celda trabajo con los puntos enteros $(M_e,z_e^\tau)$ de sus filas. Afirmo que toda componente irreducible compleja de grado fijo $d_0\le k_*$ contiene $O((P/\sqrt Q)n^\beta)$ de esos puntos.

* Si el grado en la segunda coordenada es al menos dos, trasladamos la primera por el entero inferior al extremo izquierdo de $I_j$. Queda una caja de escalas $O(P^2/Q),O(P^2)$. En la variante entera del apéndice de B-218 los pesos son $\alpha=\log_n(P^2/Q)$ y $v=2u$. El peso principal $w$ es al menos $2v$ y la cota es $O(n^{\alpha v/w+\beta})$. Para aplicar literalmente allí el primer peso $2u$, basta tomar como parámetro $n'=n^{\alpha/(2u)}$ y como segundo peso $2uv/\alpha$, acotado y al menos $2u$. La traslación no afecta al grado en la segunda variable.
* En otro caso, con más de $d_0^2$ puntos, Bézout y los menores de evaluación dan una ecuación primitiva entera $G$ de altura polinómica en las coordenadas sin trasladar la primera. $G(0,Y)$ es no nulo, salvo la vertical $X=0$, vacía aquí. Cada extremo $p$ exige $G(0,a_p+\tau)=0\bmod p$. Si es constante, sus divisores grandes dan $O(1)$ extremos. Si es lineal, los divisores grandes de su coeficiente principal cuestan $O(P/Q)$ filas por la ventana de productos. Los otros extremos pertenecen a $S_c$, para $c$ igual a la raíz racional menos $\tau$. Por la retirada del §3 hay $O(\sqrt s)$ primeros extremos posibles en parejas supervivientes de este tipo. Para cada uno el otro está en un intervalo de longitud $\le P/Q$, que toca un número acotado de los intervalos del §3. La retirada local da $O(\sqrt{P/Q})$ posibilidades. Esto prueba la afirmación.

Tomamos $R=\lfloor (P/\sqrt Q)n^{-8\beta}\rfloor$ y agotamos bloques de $\binom{R+2}2$ puntos con determinante no nulo en el plano. Al perder rango queda una curva de grado $\le R$. La cota anterior y la de componentes grandes de B-218 §3 y apéndice dan por celda
$$
 O\big((R P/\sqrt Q+R^2)n^\beta\big)
$$
filas sobrantes. En todas las celdas juntas son $O(P^2 n^{-7\beta})$, de coste $o(m_0)$ al multiplicar por $B n^\beta$. Los puntos de estos restos se dejan fuera.

En un bloque de tamaño $J_R=\binom{R+2}2$, cada grupo de $h$ puntos con la misma reducción módulo $r$ aporta valoración $\ge (2\sqrt2/3)h^{3/2}-2h$ a los menores, por los monomios trasladados de B-218 §6.1. Para cada $r$ se usa una sola marca por fila. Se suman por Laplace y se compara con el logaritmo en base $n$ del determinante, $O(R J_R)$ por la altura. El coste lineal es $O(J_R B n^\beta)=o(RJ_R)$ pues $R/(B n^\beta)\gg D^{2/5} n^{-9\beta}$ para $n$ grande. Así la suma de $h^{3/2}$ del bloque es $O(J_R^{3/2})$. Por desigualdad triangular en norma $\ell^{3/2}$, para las multiplicidades $g_{j,r,t,m}$ de las marcas de los bloques vale
$$
 \sum_{j,r,t,m} g_{j,r,t,m}^{3/2}
 \ll\sum_j F_j^{3/2}\ll N P/\sqrt Q,                             \tag{12}
$$
donde $F_j\ll P^2/Q$ es el número de filas en la celda. La reducción de un punto equivale a $m=M\bmod r$ y $t=t_e^\tau$, porque $z_e^\tau+tM_e\equiv a_r+\tau$ y $K<r$.

Borramos los grupos de (12) con $g\ge D n^{-5\beta}$. Su coste es
$$
 \ll \frac{N P n^{5\beta/2}}{\sqrt{D Q}}
 \ll M_* (\log n)D^{-1/10} n^{5\beta/2}=o(m_0).
$$
Una ventana de radio $P^2/Q$ en torno al primer producto solo alcanza la celda propia y las dos contiguas. Esto prueba (11).

## 5. Qué se gana al trasladar

En este apartado $\tau$ es uniforme en $[0,\lfloor n/4\rfloor]\cap\mathbb Z$. La exigencia de un mismo índice tiene dos consecuencias diferentes.

**Dos productos separados.** Para $\Delta M=M_e-M_f\ne0$ e índices originales dados, la igualdad de los índices de (1) tiene probabilidad
$$
 \ll \min\left(1,\frac{P^2}{K|\Delta M|}\right).                 \tag{13}
$$
En efecto $j_f(\tau)-j_e(\tau)$ ha de tomar un valor entero prefijado. Difiere en menos de uno de una función afín con pendiente $1/M_f-1/M_e$. Queda un intervalo de longitud a lo sumo $2 M_e M_f/|\Delta M|$, más una unidad al contar enteros. También, pedir que un índice ordinario tome alguno de $z$ valores prefijados cuesta $O(z/K)$ en probabilidad porque cada valor cubre como máximo $b^2 P^2$ traslaciones.

**Direcciones racionales.** Usaré esta forma elemental de Szemerédi–Trotter. Para $L$ puntos distintos del plano real, a lo sumo $U_*$ en una recta, las parejas con pendiente en un conjunto de $R_*$ direcciones son
$$
 O(L^{3/2}\sqrt{R_*}+L U_*).                                    \tag{14}
$$
Para recordar la prueba, las rectas con al menos $j\ge2$ puntos son $O(L^2/j^3+L/j)$. En efecto, unir consecutivos en esas $l$ rectas da un grafo simple de $E\ge lj/2$ aristas. Hay como máximo $l^2$ pares de aristas que se cruzan interiormente. Si $E\ge4L$, retener vértices al azar con probabilidad $p=4L/E$ y eliminar una arista por cruce da $p^2E\le3pL+p^4 l^2$ por planaridad. Si $E<4L$ basta la cota trivial de $l$. Para (14) las líneas con menos de $\max(2,\sqrt{L/R_*})$ puntos cuestan $O(L^{3/2}\sqrt{R_*})$ sumando por direcciones. Las demás se suman por niveles diádicos hasta $U_*$. Para $R_*=0$ no hay parejas.

### 5.1. Eliminar el otro primo en las listas

Trabajamos en un $\gamma$ con $L=L_\gamma\ge B n^{-3\beta}$. Para cada primo auxiliar $s'\ne r$ sea $E_{s'}$ el subconjunto de las marcas de $\gamma$ cuyo sitio lleva también $s'$, aunque sea uno de sus extremos. Dos de estos subconjuntos se intersecan en a lo sumo $V$ marcas, pues tres primos determinan un único sitio y se aplica (9). Las incidencias totales son $\le A L$. Los subconjuntos con más de $\sqrt{2VL}$ marcas suman a lo sumo $2L$ incidencias por Cauchy, aplicado como en el §3 con intersección $V$ y universo de tamaño $L$.

Contemos parejas con algún $s'$ compartido, índice trasladado común y $|\Delta M|>P^2/Q$. En una escala
$$
 P^2/(2J)<|\Delta M|\le P^2/J,\qquad J=1,2,4,\dots,\quad J\le Q,
$$
la igualdad de índices implica $|y-y'|\le K P^2/J+b^2 P^2\ll n/J$. Para la primera marca y un auxiliar compartido, los sitios de la segunda están en la verdadera progresión de paso $rs'>P^2$. Hay $O(K/J)$ opciones, pues $Q=o(K)$, y en cada una no más de $V$ segundas marcas. Para los subconjuntos grandes se obtiene así $O(L K V/J)$ parejas candidatas. Para los demás usamos $\sum |E_{s'}|^2\le AL\sqrt{2VL}$, sumando aquí solo sobre los pequeños.

Cada candidata pasa la igualdad de índices con probabilidad $O(J/K)$ por (13). Si $B_\gamma^{(1)}$ cuenta estas parejas supervivientes, la suma sobre escalas da
$$
 \frac{K}{L^2}\mathbb E B_\gamma^{(1)}
 \ll \frac{K V\log n}{L}+\frac{Q A\sqrt V}{\sqrt L}
 \ll D^{-1/50} n^{3{,}98\beta}\log n
   +\frac{D^{2{,}19}}{\sqrt K}n^{2{,}99\beta}
 \ll n^{-8\beta}.                                                \tag{15}
$$
Los márgenes se comprueban en $u=11/30$ y $37/100$, con $\beta=\delta/1000$. Los exponentes de $n$ son afines entre esos extremos y mejoran al disminuir $\beta$. La parte de productos más próximos se cubre por (11). Sin (4) el primer término de (15) no ahorraría una potencia.

### 5.2. Altura en la misma lista

En $\gamma$ representamos las marcas por los puntos enteros
$$
 \left(\frac{M_e-m}{r},\frac{y-a_r}{r}\right),
 \quad m\text{ representante común de }M_e\bmod r.
$$
Son $L$ puntos de abscisas distintas. Toda recta contiene $O(\sqrt s)$ de ellos. En efecto dos puntos de una recta determinan en las coordenadas originales una ecuación $y=c+aM$ de altura polinómica cubierta por el §3. Los extremos de las parejas pertenecen a $S_c$ salvo los divisores de los denominadores. La retirada de centros y el emparejamiento de $\gamma$ dejan $O(\sqrt s)$ parejas, incluidas $O(1)$ con un extremo excepcional.

Para una pareja de esos puntos escribimos la pendiente reducida $v/w$ con $w>0$. Si se alinean en $t$, la altura del primer caso de (3) es $\max(w,|v-tw|)$ por la identidad de los cocientes. Sea $H=\sqrt D n^{-8\beta}$. Con $U\le w<2U$, $U$ diádico hasta $H$, la altura $\le H$ permite $O(K U^2)$ direcciones pues $|v|\le2 K U+H$ y $H<K$. Para una dirección fija hay $O(H/U)$ índices admisibles. Por (14) y el coste por índice del §5, el número $B_\gamma^{(2)}$ de parejas alineadas de altura $\le H$ satisface
$$
 \frac K{L^2}\mathbb E B_\gamma^{(2)}
 \ll \left(H\sqrt{K/L}+H\sqrt s/L\right)\log n
 \ll n^{-6\beta}.                                                \tag{16}
$$
Aquí el factor grande del número de direcciones se compensa con la brevedad del intervalo de índices. Las pendientes se toman en el plano real de cocientes enteros.

### 5.3. Extraer las listas

De (15)–(16) y Markov, salvo una fracción $O(n^{-\beta})$ de los $\tau$,
$$
 \sum_\gamma \frac{K}{L_\gamma}
         (B_\gamma^{(1)}+B_\gamma^{(2)})\ll m_* n^{-5\beta}.
 \tag{17}
$$
Usamos (11) tras fijar $\tau$. Aplicamos también el filtro de multiplicidad de B-218 §6.5 con parámetro $3\beta$, calculado **antes de las retiradas** sobre la población de las clases trasladadas, en $[n/2,n]$, con grados $[D n^{-3\beta}, D n^{3\beta/2}]$ y la separación de (6). Todos nuestros sitios están en ese dominio. El umbral inferior es $(s-1)D n^{-3\beta}/(2P)$ y el superior $D^2 n^{6\beta}$. Por el número $O(sPK)$ de grupos los pequeños cuestan $O(M_*n^{-3\beta})$. Para los grandes usamos B-218 (16) con $Y_e=z_e^\tau$ en las clases trasladadas y exponente $6\beta$. Una terna sin celda tiene multiplicidad mayor o igual, y se cobra su unión una sola vez. El coste es $O(NK+M_*n^{-3\beta})=o(m_*)$. Esta aplicación es uniforme en las clases trasladadas, sin hipótesis sobre su exceso.

En cada $\gamma$ e índice $t$ extraemos sucesivamente pares que cumplan la separación $|\Delta M|>P^2/Q$, la cota de altura (3) y la ausencia de todo auxiliar común. Dos marcas en el mismo sitio compartirían otro primo y son incompatibles. Si quedan $h_t$ marcas sin par admisible, cada una tiene a lo sumo $3D n^{-5\beta}$ vecinas próximas por (11) y cada otra pareja restante se cobró en (15) o (16). Poniendo $H_\gamma=\sum_t h_t$, se tiene
$$
 H_\gamma^2/K\le\sum_t h_t^2
 \le (1+3D n^{-5\beta}) H_\gamma+2(B_\gamma^{(1)}+B_\gamma^{(2)}).
$$
Por tanto se descartan a lo sumo
$$
 O\left(K(1+D n^{-5\beta})+\sqrt{K(B_\gamma^{(1)}+B_\gamma^{(2)})}\right)
$$
por grupo. El primer término es $O(L_\gamma n^{-2\beta})$, el segundo suma $O(m_* n^{-5\beta/2})$ por Cauchy y (17). Obtenemos $\gg m_*$ listas dobles. La segunda coordenada de la celda de B-232 es siempre cero porque $1\le z_e^\tau\le M_e<b^2P^2$. Quedan satisfechas sus propiedades 1 y 2, con la mejora del apartado 1 de nuestro teorema.

En particular se excluye el segundo primo aun cuando no sea extremo activo. No bastaría con usar el emparejamiento de los extremos de las parejas.

## 6. Repeticiones entre las dos listas

En este apartado se vuelve a la población fija $\mathcal M$, sin usar la elección de listas del §5.3. Denotaré por $R_e$ los terceros de la fila $e$ en esa población y por $t_e(r),y_e(r)$ sus índices y sitios. Sean
$$
 N_r=\#\{e:r\in R_e\},\qquad
 C_d(e,f)=\#\{r\in R_e\cap R_f:t_e(r)-t_f(r)=d\}.
$$
Se permiten las diagonales. Afirmo que
$$
 \sum_{e,f,d} C_d(e,f)^2\ll K N^2.                               \tag{18}
$$
Aplicamos (10) con $Y_e=z_e$ y Cauchy en los $K$ índices para obtener $\sum_r N_r^2\ll K N^2$. Para cada $r$ elegimos las $N_r$ filas que lo llevan y en ellas $Y_e=y_e(r)$. Entonces para $s'\in R_e$ se registra la diferencia $t_e(s')-t_e(r)$, incluso para $s'=r$. Como $2K<P$ para $n$ grande, la igualdad en el cuerpo equivale a igualdad de estos enteros. Al desarrollar el cuadrado de (18), el mismo par de filas aparece para $r,s'$ precisamente cuando esas diferencias coinciden en ambas filas. Así, con $F_{r,s',v}$ contando las filas de esa subfamilia con segundo tercero $s'$ y diferencia $v$, se tiene
$$
 \sum_{e,f,d} C_d(e,f)^2
 =\sum_{r,s',v} F_{r,s',v}^2
 \ll\sum_r(N_r^2+F_0^2)\ll K N^2.
$$
Se usó $sF_0^2/(K N^2)\ll n^{24\beta}/D^2=o(1)$. Esta es la razón para mantener todas las marcas a la vez en (10).

### 6.1. Multiplicidad después de trasladar

Sea $C^\tau(e,f)$ el número de terceros comunes con el mismo índice trasladado. Por (1)
$$
 C^\tau(e,f)=C_{j_f(\tau)-j_e(\tau)}(e,f).
$$
Para $|\Delta M|\ge P^2 n^{-20\beta}$, cada diferencia concreta de los $j$ tiene probabilidad $O(n^{20\beta}/K)$ como en (13). Al sumar (18) obtenemos
$$
 \mathbb E_\tau\sum_{\rm separados} C^\tau(e,f)^2\ll N^2 n^{20\beta}.
 \tag{19}
$$
Por Markov, fuera de una fracción $O(n^{-\beta})$ de los $\tau$, la suma de $C^\tau$ en parejas separadas con $C^\tau>n^{40\beta}$ es $O(N^2 n^{-19\beta})$.

Para los productos más próximos, particionamos en intervalos de anchura $P^2 n^{-20\beta}$. En cada uno usamos (10) con $Y_e=z_e-j_e(\tau)M_e$, que registra el índice trasladado mediante las clases originales. Dos intervalos vecinos se controlan por dos veces la suma de sus energías. Si $F_i$ son los números de filas en los intervalos, se obtiene para **todo** $\tau$
$$
 \sum_{|\Delta M|<P^2 n^{-20\beta}} C^\tau(e,f)
 \ll \sum_i F_i^2 + n^{20\beta} F_0^2
 \ll N P^2 n^{-20\beta}+n^{20\beta}F_0^2
 \ll N^2 n^{-19\beta},                                         \tag{20}
$$
usando la unicidad de los productos como enteros y $F_0/N\ll n^{12\beta}/D^2$.

### 6.2. Alturas entre listas

Para cada $r$ se toman los $N_r$ puntos $(M_e,y_e(r))$. Toda recta tiene $O(s)$ de esos puntos por el argumento del §4.1 sobre los extremos de una fila. Contamos solo coincidencias de índices con $M_e\not\equiv M_f\bmod r$ y sitios diferentes. En la pendiente reducida $v/w$ de los dos puntos se cumple $r\mid v$ y $v\ne0$, pues el denominador antes de reducir era primo con $r$. La altura de (3) entre listas es $\max(w,|v-tw|)$. Ponemos ahora $H=P\sqrt D n^{-24\beta}$.

Para $U\le w<2U$ con $U\le H$ diádico, la cantidad de direcciones que pueden dar altura $\le H$ es $O(U(KU+H)/P)$, al contar los múltiplos **no nulos** de $r$. El coste en probabilidad por dirección es $O(\min(1,H/(KU)))$. El producto de ese coste por la raíz del número de direcciones es $O(H/\sqrt{PK})$, separando $KU\le H$ y $KU>H$. Aplicando (14), la esperanza del número de esas coincidencias en todos los terceros y escalas es
$$
 \ll (\log n)\left(\frac{H}{\sqrt{PK}}\sum_r N_r^{3/2}
                      +s\sum_r N_r\right)
 \ll N^2 n^{-23\beta}.                                           \tag{21}
$$
En efecto $\sum N_r\le O(M_*)$, $\sum N_r^{3/2}\ll\sqrt{M_* K N^2}$ por Cauchy. Tras dividir por $N^2$, la primera parte cuesta $O(n^{-24\beta}\log n\sqrt{Ps/N})$ por $BD=s$ y la segunda $O((\log n)/D)$. A excepción de una fracción $O(n^{-\beta})$ de los $\tau$, la cuenta de (21) es $O(N^2 n^{-22\beta})$.

## 7. Las cuatro comparaciones a la vez

Escogemos un $\tau$ que sirva en (17), (19) y (21). La unión de las excepciones sigue teniendo fracción $O(n^{-\beta})$. Construimos las listas del §5.3 y designamos la raíz de cada una. Se puede aplicar [B-232, §4](../cinco_primos/informe.md) porque solo requiere las propiedades de las listas, su número y el coste de los conflictos. Su (7), si se desea para estas listas, se sigue de (10) con el origen de (20). Verifico los costes para no introducir una dirección dependiente de cada primo.

Sean $T\gg M_* n^{-2\beta}$ las listas. Las clases de $(r,t,\text{celda})$ con menos de $P D n^{-4\beta}/2$ listas cuestan juntas $O(T(\log n)n^{-2\beta})$. Se pueden omitir definitivamente. En una clase de tamaño $G$ todas las parejas raíz son distintas. Dos expresiones $M_e+\theta S_e$ módulo $r$ coinciden para a lo sumo un $\theta\in\Theta$. Si coincidieran idénticamente las parejas serían iguales por el polinomio cuadrático con esa suma y producto. El término $\theta^2$ es común y la segunda coordenada del apartado 2 se recupera de la primera y de la congruencia del sitio.

Para las frecuencias $g_{\theta,x}$ de esos valores en una clase,
$$
 \sum_{\theta\in\Theta}\sum_{x\bmod r}
       (g_{\theta,x}-G/r)^2\le(r-1)G,
$$
por extender al cuerpo y contar las colisiones. Salvo $O(P n^{-\beta})$ direcciones, la varianza sumada sobre las clases es $O(T n^\beta)$. Las fibras con $g<G/(2r)$ cuestan $O(T n^{5\beta}/D)$ listas al usar $g(G/r)\le 2(g-G/r)^2$ allí. Cada lista ve $\theta\equiv0\bmod r$ a lo sumo una vez, por lo que también se pueden retirar esas listas, de coste $O(Tn^{-\beta})$ salvo $O(n^\beta)$ direcciones. Esto cubre intervalos arbitrariamente alejados del cero. Ahora en una fibra las raíces tienen productos originales diferentes módulo $r$, y sus segundas marcas conservan esos productos.

Para cada lista hay $O(A^2 K)=O(s n^{2\beta})$ listas de su clase con alguna etiqueta común distinta de $r$ en cualquiera de los sitios. Elegimos un sitio y esa etiqueta allí. Los sitios posibles de la otra lista están en la progresión conjunta de longitud a lo sumo $K$. Fijados sitio e índice $t$, las parejas que aportan marcas forman un emparejamiento por (6). En efecto, el producto está entre $(y+\tau-1)/(t+1)$ y $(y+\tau-1)/t$, en un intervalo de longitud $\le8 b^4P^2/K$ al estar en la mitad superior. Fijado un extremo, el intervalo para el otro tiene longitud menor que el espaciado. Hay por tanto $O(A)$ marcas en ese sitio con $r,t$ fijados. Ninguna marca se reutiliza.

Cada conflicto sobrevive en una misma fibra para a lo sumo una dirección del intervalo. Salvo $O(Pn^{-\beta})$ direcciones se tienen $O(T n^{3\beta})$ conflictos. Se quitan los vértices de grado mayor que $2 n^{4\beta}$, a lo sumo $O(Tn^{-\beta})$ listas, y se colorea cada fibra con $\le4 n^{4\beta}$ colores. Omitir los colores con menos de $D n^{-10\beta}/4$ listas cuesta una fracción $O(n^{-2\beta})$ del tamaño inicial de cada fibra conservada. Se obtiene el apartado 2. La ausencia de etiquetas auxiliares dentro de cada lista y entre listas da ahora la misma conclusión para todos los sitios del grupo.

Cada dirección buena reúne dentro de los grupos
$$
 \gg T D n^{-10\beta}\gg N s n^{-12\beta}                         \tag{22}
$$
pares no ordenados de listas. Los cuatro productos son distintos por la separación de las etiquetas. Para dos filas dadas en listas distintas con el mismo $r,t$, la marca de cada fila determina su lista. Las raíces de estas listas fijan a lo sumo una dirección de $\Theta$, incluso si las dos filas dadas son las segundas marcas. Este orden de recuperación evita suponer una segunda congruencia desplazada entre las marcas interiores.

Quitamos pares de listas si **cualquiera** de sus cuatro comparaciones está en las excepciones de (19), (20) o (21). Sumando en todo $\Theta$ el coste es $O(N^2 n^{-19\beta})$ por la recuperación anterior. Solo $O(P n^{-7\beta})$ direcciones pueden perder más de la mitad de la garantía de (22), porque $N/s\ll P$. Para cada pareja no ordenada de productos la multiplicidad restante en todas las direcciones juntas es $\le n^{40\beta}$, por (19).

Para asegurar el recuento **en cada dirección buena** a la vez, unimos dos pares de listas si comparten alguna de sus cuatro parejas de productos. Este grafo tiene grado máximo $\Delta\le4 n^{40\beta}$. Damos prioridades uniformes continuas independientes a sus vértices y guardamos los mínimos de sus vecindades cerradas. Para los $J_\theta\gg Ns n^{-12\beta}$ vértices de una dirección, el número guardado tiene media al menos $J_\theta/(\Delta+1)$ y varianza $\le J_\theta(1+\Delta^2)$, pues a distancia mayor que dos los indicadores son independientes. Por Chebyshev la probabilidad de fallar la mitad de esa cota inferior de la media en alguna dirección es
$$
 \ll P(1+\Delta)^4/(Ns n^{-12\beta})
 \le n^{-2u+172\beta+o(1)}=o(1).
$$
Alguna selección sirve simultáneamente. Esto termina la prueba del teorema.

## 8. Consecuencia y frontera

La elección inicial de marcas se hace en las clases originales. En casi todas las traslaciones se escogen las listas antes de $\Theta$. Para cada intervalo se eligen los grupos y, sobre todo el intervalo, los pares de listas. La prueba de (22) por sí sola cuenta parejas con marcas. Los §§4.1 y 6 permiten finalmente **olvidar las marcas** para las cuatro comparaciones entre las dos listas a la vez. A lo largo de un intervalo el número de parejas distintas de productos es
$$
 \gg PNs n^{-52\beta} = n^{4u-52\beta+o(1)} .
$$
En el régimen $W_S\le n^{1-\delta+o(1)}$ se puede tomar primero cualquier pérdida fija admisible y después diagonalizar. No se afirma que todas las coincidencias iniciales tengan productos distintos ni que los pares interiores de una lista sean nuevos cada vez que se reutiliza la lista.

Para ganar la potencia $\beta$ en el problema original sería suficiente, por ejemplo, que para toda asignación y todo $n$ grande en una fracción fija positiva de las traslaciones hubiese un intervalo donde cualquier selección del apartado 3, con el resto de las condiciones, tuviese menos de $n^{4u-53\beta}$ parejas distintas de productos. Se contradice la cota anterior. Como $W$ domina $W_S$ si el corte es $\le u$, esto daría $W>n^{1-\delta+\beta}$ en ese dominio. La cota trivial de las parejas distintas es $\binom N2=n^{4u+o(1)}$. **No se ha ganado todavía esa potencia en $W$**, ni se ha mejorado la separación de exponentes de B-228. Ninguna de las dos preguntas de Erdős 688 queda resuelta.

**Primer paso pendiente.** En vez de imponer de nuevo una coincidencia de raíces por varianza, fijar los dos productos de listas distintas de una comparación superviviente. Para sus filas $e,g$, posibles terceros $r$ e índice $t$, el entero $\nu=(y_e-y_g)/r$ satisface $t(M_e-M_g)+z_e^\tau-z_g^\tau=r\nu$, con $r\nmid M_e-M_g$. Hay que acotar la disponibilidad simultánea de $f,h$ en los dos residuos diferentes módulo $r$ que aportan las dos listas. Ya se puede exigir que los conjuntos de primos de los cuatro sitios sean disjuntos fuera de $r$ y que las seis reducciones sean de altura grande. Un ensayo concreto es acotar el número de parejas $\{e,g\}$ que admiten algún par $\{f,h\}$ así, usando para ambas listas las progresiones $y_i+jM_i$ y los dos cocientes interiores tras dividir por $r$. Alcanzar el tope del párrafo anterior en la unión de direcciones bastaría. El coste aún abierto es el de los sitios **sin** segundo primo común. El ahorro (15) no se extiende a ellos sustituyendo $rs'$ por $r$, pues se perdería un factor de orden $P$ en el número de sitios.

## 9. Fuentes, comprobaciones y relevo

La ficha y las seis huellas de su lista se cotejaron en la base de reserva, la copia, los archivos y `main` en `9781dc5e95be6511a0d42cffa23e1083a9fa6b7c`, con versiones 73/10/119. No varían. Sin remoto configurado. Leí las pruebas de B-218 y B-232 incluidas las secciones de las que dependen los determinantes. Para B-228 solo usé el alcance como contexto. La revisión de B-218 se consultó en los bloques pertinentes. La entrada externa es el teorema 3 de Rudnev, versión 5 del 4 de diciembre de 2015. Contrasté su enunciado y consulté las secciones 4 y 5 de su demostración. Se invoca como resultado publicado, sin volver a demostrar sus dependencias geométricas.

| Fuente | SHA-256 |
|---|---|
| [B-232, alcance](../cinco_primos/alcance.md) | `3fb1c503f3f6b895bf05e2836280e9f631f1ad1acdabb504c33d9dbf4284f538` |
| [B-232, informe](../cinco_primos/informe.md) | `a5637dc77b3974987423157b3b75556abb27d86c94b8be6c0701144c2e414419` |
| [Lectura de los grupos](../../reviews/lectura_grupos/informe.md) | `c3e5a2fa77e3b20426aa008744efcd89b97d1c7648e2c7c2b9be15cef73a9854` |
| [B-218, alcance](../incidencias_altas/alcance.md) | `696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4` |
| [B-218, informe](../incidencias_altas/informe.md) | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| [B-228, alcance](../brecha_entera/alcance.md) | `9302eaba012ea6bde7c2f29eb5bf404c852864096bf27af34ea5897fbc45eea0` |
| [Lectura de las incidencias](../../reviews/lectura_incidencias/informe.md) | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| [Rudnev, PDF](https://arxiv.org/pdf/1407.0426v5) | `4b979249ef851d95e8c4dc45418ffaec8f6437e13e1518ebfdfbd063db624d70` |
| [Verificador local](verificar.py) | `10435f59604c6c16d588d2a82138f60f7972504cbbfd53ec131cae94a2f89091` |

El verificador solo usa la biblioteca estándar. Con Python 3.12.14 ejecuté desde la raíz y desde el directorio del programa los recorridos positivo y negativo, también con `-O`. Las salidas y códigos fueron idénticos entre ubicaciones y modos. Las órdenes desde la raíz son

```sh
python3 -B research/packets/listas_dobles/verificar.py
python3 -B research/packets/listas_dobles/verificar.py --self-test
python3 -B -O research/packets/listas_dobles/verificar.py
python3 -B -O research/packets/listas_dobles/verificar.py --self-test
```

* Los márgenes lineales se evaluaron con racionales en los extremos del intervalo ampliado y con $\beta=\delta/1000$. Los mínimos ensayados fueron $401/10^6$ y $4411/10^7$.
* Para los 23 primos de $(128,256)$ y umbral finito de dos representaciones se hallaron seis rectángulos con celdas admisibles al recorrer los terceros fijos. En la prueba de incidencias con 15 primos se contaron 2 940 puntos, 2 940 planos, 63 036 incidencias y energía modular 683. Se comprobó el número mínimo de representaciones, incluidas las dos orientaciones, y la pérdida de solo tres elevaciones en (5).
* Se reconstruyeron desde las clases las dos apariciones de la pareja de productos del revisor con 825 primos, terceros 16 411 y 16 603, índices 480 y 500 y direcciones 411 y 10 568. El barrido exacto, por 899 tramos de traslaciones, detectó multiplicidad máxima dos. El caso del auxiliar 17 077 da $(h,k,\nu,g)=(-2258,-9088,-1092928,2)$. El centro común queda fuera del recorte de grado.
* El nuevo caso de diez marcas, con $n=4^{19}$, usa $r=16411$, $m=3066$, $s'=17077$, $t=470$ y $y=rs'(\lfloor tM/(rs')\rfloor+1)$ en las diez filas del programa. Los diez sitios son distintos, con cuatro primos espaciados cada uno. Todas las parejas de marcas comparten el auxiliar inactivo. Al sumar sobre los $1+\lfloor n/4\rfloor$ traslados por dos procedimientos, dan 452 171 728 364 alineaciones. Las alturas primitivas van de 28 a 23 897. Este ejemplo impide suprimir el auxiliar solo por mirar la separación y las dos congruencias en un grupo. Tiene $D<1$ y no se le atribuyen las escalas asintóticas del teorema.
* En doce asignaciones adicionales se cotejó la expansión de (18), incluidas las diagonales, y el cambio común de índices de (19). Las sumas de los controles fueron 3 991 y 2 275 248 respectivamente. El recorrido normal da `CONTROL_OK`, código 0, SHA-256 de la salida `0d1a580a2e5376e299690a78d25d2a5567b2dd7219808cd69ab5846559a0375c`.
* La mutación suprime la celda de anchura $P^2/2$ del §2. Da `VIOLATION: suma entera 131 137 151 (51959, 32231, 35953, 57599) diferencia 41374`, código 10, SHA-256 de la salida `80760f8e34748bf7c8168184af54c6697c2d76642054c50e48a63ae0b56ffd3f`. La diferencia es $2\cdot137\cdot151$. La congruencia sola no asegura la igualdad entera.

También ejecuté `python3 -B` sobre `research/packets/incidencias_altas/verificar.py`, `research/packets/cinco_primos/verificar.py` y `research/reviews/lectura_grupos/control.py`, cada uno en recorrido normal y con `--self-test`. Todos devolvieron `CONTROL_OK` con 0 y `VIOLATION:` con 10 respectivamente. Se reprodujeron los fallos de valoración, varianza y multiplicidad de sus relevos.

```sh
python3 tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/listas_dobles/verificar.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/listas_dobles --allow-no-receipt --strict-warnings
git diff --check
git diff --no-index --check /dev/null research/packets/listas_dobles/informe.md
git diff --no-index --check /dev/null research/packets/listas_dobles/verificar.py
python3 tools/check_public.py
```

Ambos análisis estáticos dieron `PASS` sin avisos ni errores, sin recibo. La comprobación de blancos dio código 0 en el árbol y 1 por diferencia frente al vacío sin diagnóstico de blancos. El control público dio `Control local OK` con 2 287 archivos, 436 módulos, 227 lemas y objetivos, 97 investigaciones y 4 reservas. Sin Lean, commits ni publicación. La revisión matemática independiente queda pendiente.
