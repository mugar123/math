# B-199 · El precio de coincidir en las etiquetas

Codex, `comun_precio`, 26 de diciembre de 2026. Argumento de autor pendiente de revisión independiente. Base `6db8d46227a3bbd9bb1fe2200a5fbfeabc5bb084`, copia `328dc810525c47f7d4a2c080b14b4b66f316b9ed`, versiones 38/6/67. El único cambio de la base a la copia es la reserva del catálogo. La pregunta es la de B-199, clave `9cfe9c13b3a7933a07ad1a4503932f7474fb10bccbd33fb61e0fc5260953d228`.

## 1. Resultado

En $I=\{1,\ldots,n\}$ se elige exactamente una clase por cada primo de $P$, con
$$
 n^{1/3}<\min P\le Q=\max P\le\sqrt n,\qquad
 N=|P|,\quad s=\sum_{p\in P}p^{-1}\le1,\qquad U=N^2/n .
$$
Denoto por $E$ la media en $I$, por $D$ una elección y por $d=D(i)$ su grado en una posición. Escribo $g(d)=(d-1)_+$, $w=w_D=E g(d)$ y $C_D=E[d(d-1)]$. Se normaliza por $n$ en todas las pérdidas. Sea $\delta\in(0,1]$ racional.

Con **las mismas dos listas** de [B-197](../penalizacion/informe.md) se calculan dos salidas alternativas deterministas por palabra. Para cada $D$ y cada una de las dos reglas existe una palabra extraída de $D$ para la que se cumple la garantía correspondiente. Se puede elegir por palabra la salida de menor pérdida entre ambas. El algoritmo desconoce $D$.

* **Coste aditivo** (§4). Cuando $w\le(14s/27)^2$ la primera regla devuelve
$$
 \boxed{w_{\rm sal}\ \le\ \frac{277}{225}w+\frac3{50}s^2+
       4\delta+\left(1+\frac3{50}+\frac4{45}\right)U.}                   \tag{1}
$$
* **Factor** (§5). Para $s\le1/3$ y sin restricción de pérdida, la segunda regla da, con $\lambda=\min\{11w/(100s),3/160\}$,
$$
 \boxed{w_{\rm sal}\ \le\ \frac{39}{25}w-\frac{5-4s}{16}\lambda C_D
       +4\delta+(1+2\lambda)U+\frac3{25}\frac{QsN}{n}.}                 \tag{2}
$$

En una franja fija $(n^u,n^v]$ de primos con $1/3<u<v\le1/2$ el tiempo es polinómico en $n$ **por palabra** para la precisión de §6. El logaritmo del número de palabras es $O(n^{(3v-1)/2}\log^{10}n)$. Para $s_\infty=\log(v/u)<1/3$, (2) sustituye el factor $39/25$ por
$$
 \frac{39}{25}-\frac{11}{1600}s_\infty(5-4s_\infty)
$$
más error aditivo $o(1)$ en la pérdida. La mejora es estricta para cada franja fija. No se reivindica una diferencia independiente de la anchura.

En $(0{,}36,0{,}48]$ el coeficiente anterior es menor que $1{,}55239$. Con (1) y el refinamiento de §4.4 **bastaría** que el límite inferior del mínimo de las pérdidas de salida por palabra fuera al menos $0{,}031542$, frente a $0{,}033776$ en B-197. Se comparan garantías para algoritmos distintos. **Falta probar esa cota inferior.** La cota general del problema 688 no cambia.

El primer ensayo fue exigir que en la tabla de B-197 §7 se pudiera corregir el momento de las etiquetas comunes poniendo una cantidad despreciable de pérdida en grados divergentes. El §2 lo descarta, y a continuación da una falsación de la idea de que los momentos de todas las subfamilias basten para mejorar por sí solos el factor. El criterio de cierre fue conseguir una mejora que resista ese segundo modelo o identificar una obstrucción al certificado ampliado. La pieza que permite seguir es un término cuadrático en las probabilidades del estado. Su derivada distingue un candidato concentrado en clases distintas de las verdaderas de uno que reparte su masa.

## 2. Qué exige la tabla y dónde falla una mejora por momentos

### 2.1. Cuánta cola falta

Para dos perfiles $D,B$, escribo $b=B(i)$ y $c$ para el número de aciertos con la misma etiqueta y la misma clase. El conjunto de primos comunes es $T=\{p:D_p=B_p\}$, de masa $t_B=\sum_{p\in T}1/p$. Aquí los subíndices $D_p,B_p$ designan residuos. Sean $x=d-c$, $y=b-c$. Por el resto chino, cada coordenada de
$$
 E\big(c(c-1),cx,cy,x(x-1),y(y-1),xy\big)
$$
difiere en a lo sumo $U+\sum p^{-2}$ de la correspondiente en
$$
 (t_B^2,t_B(s-t_B),t_B(s-t_B),(s-t_B)^2,(s-t_B)^2,(s-t_B)^2).
$$
Las clases distintas de la misma etiqueta no se cortan. Para etiquetas distintas la cuenta en $I$ difiere de $n/(pq)$ en a lo sumo una unidad.

Reproduzco el ensayo con dos columnas de pesos. Todas las filas tienen holgura cero en (2) de B-197. En particular $(1,2,1)$ da $(b-1)(h_b-1/2)=0$, también al sustituir directamente en la fórmula. El valor $0{,}17$ mencionado al final de §2 del dictamen posterior de B-197 confunde esa cuenta con una diferencia de incrementos.

| $d$ | $b$ | $c$ | Original | Alternativa |
|---:|---:|---:|---:|---:|
| 0 | 5 | 0 | 6 | 6 |
| 0 | 2 | 0 | 0 | 28 |
| 1 | 1 | 0 | 34 | 62 |
| 1 | 2 | 1 | 28 | 0 |
| 4 | 2 | 0 | 3 | 3 |
| 5 | 3 | 0 | 4 | 4 |
| 6 | 4 | 0 | 5 | 5 |
| 1 | 0 | 0 | 34 | 62 |

En ambas columnas las sumas de $d,b$ son iguales, respectivamente $158$ y $186$ por columna. Las de $d(d-1),b(b-1),db-c$ son $266$ y las de $g(d),g(b)$ son $50,78$. Se anulan fila a fila los coeficientes de las pendientes y en la suma los de cada incremento, como puede comprobarse con el [control](verificar.py). El defecto en $c(b-d)$ es $28$ en la primera y cero en la segunda.

Para la primera tómese $u_0=(s-t_B)/s$ y fórmese
$$
 Q_0=u_0^2 b(b-1)+x(x-1)-2u_0 bx .
$$
Se tiene $E Q_0\le4U$. En efecto, el centro incluyendo diagonales sería cero. Al quitarlas se resta $u_0^2\sum_P p^{-2}+\sum_{P\setminus T}p^{-2}-2u_0\sum_{P\setminus T}p^{-2}\ge0$. En $bx$ las diagonales no se cortan. Si la ley de los puntos contiene la primera columna multiplicada por $q\ge0$ como submedida, la contribución de esa parte a $E Q_0$ es
$$
 [266u_0^2+266-476u_0]q
 =\left(266(u_0-17/19)^2+1008/19\right)q .
$$

Puntualmente $Q_0\ge-2x$. Para $b\ge2$ y $x\le b-1$ el mínimo de la cuadrática en $u_0$ vale $-x-x^2/(b-1)\ge-2x$. Para $x\ge b$ el mínimo en $[0,1]$ se alcanza en uno y $Q_0+2x=(x-b)(x-b+1)$. Los casos $b=0,1$ dan lo mismo por sustitución.

Sea $J$ la parte residual con $Q_0<0$, contando su masa residual. Si se quiere colocar toda esa compensación en $d\ge L\ge2$, se necesita, con $m_0=(504q/19-2U)_+$,
$$
 E_J x\ge m_0,\qquad E_J g(d)\ge (1-1/L)m_0,\qquad
 (L-1)m_0\le s^2+U-266q .
$$
Aquí $E_J$ denota integral sin renormalizar. La última desigualdad usa la parte de $C_D$ ya consumida por la tabla. Además, si $m_0>0$, Cauchy y $d^2\le Ld(d-1)/(L-1)$ en $J$ exigen
$$
 \Pr(J)\ \ge\ \frac{(1-1/L)m_0^2}{s^2+U-266q}.
$$
Si el denominador es cero es imposible tener $m_0>0$. Así, para $q$ fijo positivo y $U=o(1)$ la corrección precisa masa y pérdida de orden constante y no puede escapar a grados arbitrariamente grandes. Si $q\to0$, las fórmulas dejan explícito el deterioro. Poner solo filas nulas o de soporte en una incidencia tampoco da $Q_0<0$.

### 2.2. Modelo alternativo con todas las etiquetas

Hay una obstrucción incluso sin cola. Para $0<s\le1/3$ póngase $a=s^2/266$. A la segunda columna multiplicada por $a$ se agregan $s-186a$ de cada una de las filas $(1,0,0)$ y $(0,1,0)$, y masa nula en grados hasta completar probabilidad uno. En efecto la masa usada es $2s-202a$. Los primeros momentos son $s$, los tres segundos momentos factoriales o cruzados son $s^2$ y $c=0$ siempre. La razón de pérdidas se conserva. Los incrementos de índice uno también quedan compensados.

Se puede exigir la estructura de parejas **por etiqueta**. Doy una ley abstracta para los primos reales de una franja fija con $s\le1/3$ y $\min P\to\infty$. Para cada primo dos símbolos distintos son las clases de $D$ y $B$. En cada fila de la segunda columna de peso $a$ veces su multiplicidad se eligen $d+b$ etiquetas independientes con probabilidades $\mu_p=1/(sp)$. Las primeras $d$ son aciertos de $D$ y las restantes de $B$. Se conserva solo la masa de las secuencias sin repetición, sin reescalarla. Se pospone el relleno con aciertos unitarios y con ceros.

Para cada pareja de etiquetas diferentes $p,r$ y elección de uno de los dos símbolos en cada una, su probabilidad es $\le266a\mu_p\mu_r=1/(pr)$. Se completa la diferencia con un átomo de esos dos únicos aciertos. Para cada etiqueta y símbolo se completa luego el marginal a $1/p$ con átomos de un solo acierto. Hay espacio pues, antes de este último paso, el marginal es a lo sumo
$$
 186a\mu_p+\sum_{r\ne p}2/(pr)\le(186/266+2)s/p<1/p.
$$
La masa de configuraciones no vacías es a lo sumo $2s$. Se completa en cero y, condicionalmente a los aciertos, se rellenan los primos restantes de forma independiente y uniforme entre sus otros $p-2$ símbolos. Cada pareja de etiquetas tiene así **todos** sus símbolos uniformes e independientes, primero por las probabilidades de los dos símbolos señalados, luego por complemento y relleno. En particular se satisfacen de forma simultánea los recuentos de todas las subfamilias, con sus diagonales correctas.

Con $\eta=\max\mu_p=o(1)$ el descarte por repeticiones cuesta $O(\eta)$. Incluso fijando una o dos etiquetas distintas en puestos prescritos, la probabilidad condicional de alguna repetición es $O(\eta)$ por unión sobre a lo sumo diez puestos. Por eso cada corrección de pareja es $O(\eta/(pr))$ y el marginal a rellenar difiere de $(s-186a)\mu_p$ en $O(\eta\mu_p)$. Las dos pérdidas se conservan salvo $O(\eta)$ y los grados están acotados.

También se conservan las **direcciones por subconjuntos** al nivel de las consultas ideales, usando la esperanza exacta de las dos listas y el vértice determinista $B$ de B-197. Para cambiar solo la etiqueta $p$ a la verdadera, el coeficiente positivo en una fila con acierto de $D$ en $p$ es $(d-1)(d-2)k_d-h_{b+1}$ si $d\ge2$, y $-h_{b+1}$ si $d=1$. El coeficiente que se resta por un acierto de $B$ en $p$ es $d(d-1)k_d-h_b$. En las filas originales con peso de anclas se cumple $b=d-2$ y ninguna de las dos anclas acierta en $B$. En las correcciones solo se necesita acotación. Al distribuir las incidencias de la tabla entre las etiquetas, las dos puntuaciones en $p$ son por tanto iguales salvo $O(\eta\mu_p)$, por la anulación de las pendientes e incrementos en la suma. Esto sigue siendo $O(\eta)$ tras sumar cualquier subconjunto, incluso elegido después.

De hecho para las pendientes e incrementos concretos de B-197 la puntuación del símbolo de $B$ es $\mu_p a\,3823/300+O(\eta\mu_p)$, sumando $d(d-1)b k_d-bh_b$. Cada símbolo de relleno tiene puntuación
$$
 \frac1p\left(-\frac{5483}{150}a-\frac{s-186a}{2}+O_s(\eta)\right).
$$
En efecto, condicionado a no usar los símbolos señalados de $p$, no hay ancla en $p$ y se promedia $d(d-1)k_d-h_{b+1}$ en las filas de la tabla, con las dos filas unitarias adicionales. El condicionamiento cambia la media en $O_s(\eta)$ y el factor $1/(p-2)$ se cambia a $1/p$ con el mismo error relativo de escala. Así el máximo de la derivada ideal antigua es $o(1)$ aun permitiendo todos los símbolos. Los subíndices $s$ permiten constantes uniformes en una franja cuya masa tiene límite positivo.

Este ejemplo impide obtener un factor estrictamente mejor de solo esas identidades de parejas, la comparación de anclas y la parada ideal antigua con error $o(1)$. No implementa posiciones enteras con sus congruencias, ni el adversario de un algoritmo iniciado en el residuo cero, ni una palabra empírica concreta. En el modelo $V=s$ y $t=0$ con las definiciones siguientes. El nuevo coste de la dirección no se anula.

## 3. Algoritmo y desigualdad maestra

Rehago el argumento necesario de B-197, sin usar como premisa su garantía ni la formalización. Uso incrementos $h_0=h_1=0$ no decrecientes hasta uno como máximo y pendientes $k_0=k_1=0$, $0<k_d\le1/d$ no crecientes desde $d=2$. Se concretan en §§4 y 5. Pongo $H(b)=\sum_{j=1}^b h_j$, $\phi(0)=0$ y defino $\phi'$ por interpolación afín de $\phi'(j)=k_{j+2}$ en enteros no negativos.

### 3.1. Palabras y pruebas uniformes

Sean $L=\lceil10\log_2(2n)\rceil$, $R=Q^3/n>1$ y $m=\lceil256\sqrt R\,L/\delta^2\rceil$. Una palabra tiene dos listas de $m$ primos con su clase, con repeticiones coherentes. Las parejas de índices $\iota$ entre listas, de primos diferentes $p,r$, aportan $F_\iota=s^2prX_pX_r/m^2$ donde $X_p,X_r$ son los indicadores registrados. Pongo $P_\iota=P\setminus\{p,r\}$. Se omiten todos los casos $p=r$. El resto chino da $E\sum_\iota F_\iota\le2$ para toda palabra.

Para $D$ fijo se extrae cada entrada independientemente con probabilidad $1/(sp)$ y el residuo de $D$. En esta extracción $X_p$ denota siempre su clase verdadera, incluso fuera de las listas. En cada pareja activa ambas anclas aciertan en $D$. Existe una palabra con
$$
 E\sum_\iota F_\iota k_d(d-2)\ge E[d(d-1)k_d(d-2)]-\delta,
$$
$$
 qE X_{q,a}\sum_{\iota:q\in P_\iota}F_\iota k_d
 \le qE X_{q,a}(d-X_q)(d-X_q-1)k_d+2\delta                                \tag{3}
$$
para cada $q\in P$ y cada clase $a$, de indicador $X_{q,a}$.

Las medias exactas se obtienen cancelando los factores $sp,sr$ y contando las parejas ordenadas. En la primera estimación cada término antes de promediar en los $m^2$ puestos está en $[0,2]$, pues $(d-2)k_d\le1$ en el soporte. Solo las parejas de términos que comparten algún índice de extracción pueden tener covarianza no nula. Hay a lo sumo $2m^3$ parejas, de donde el fallo cuesta $\le8/(m\delta^2)$ por la varianza.

Para una consulta fija se promedia la matriz $s^2prq E(X_pX_rX_{q,a}k_d)$, con valor cero al repetirse algún primo. El producto de tres primos distintos es mayor que $n$, por lo que las entradas están en $[0,R]$. Cada media ponderada de fila o columna es a lo sumo dos. Al promediar en $r$ queda como máximo $spq E(X_pX_{q,a})\le2$ por $d k_d\le1$ y $pq\le n$, si $p\ne q$.

Para $m$ muestras independientes de una variable en $[0,M_0]$ de media $b_0$, el fallo superior por $y>0$ cuesta a lo sumo $\exp(-my^2/(4M_0(b_0+y)))$. En efecto con $\beta=y/(2M_0(b_0+y))$ la media de la exponencial queda acotada por $\exp(\beta b_0+\beta^2 M_0 b_0)$ usando $e^x\le1+x+x^2$ en $[0,1]$. Se multiplica y se aplica Markov.

En la primera lista se controla el incremento de la media de las medias de fila con $y=\delta$, y el de cada columna con $y=2+8RL/m\ge b_0$. Con coste de fallo $\le e^{-L}$ por prueba quedan la primera media $\le2+\delta$ y cada valor de columna $\le M'=4+8RL/m$. Condicionada la primera lista satisfactoria, la segunda aumenta la media a lo sumo $\delta$ con el mismo coste. Basta $m\delta^2\ge16LM'=64L+128RL^2/m$, cierto por la elección de $m$. Hay a lo sumo $\sum_q q\le n$ consultas y $N$ columnas de primos por consulta. La suma $8/(m\delta^2)+n(N+2)e^{-L}$ es menor que uno. La simultaneidad es sobre consultas para el $D$ fijado, sin unión sobre perfiles.

### 3.2. Término cuadrático y parada

El estado $z$ da una distribución $z_{p,a}$ sobre las clases de cada primo. Sean $f_p(i)=z_{p,i\bmod p}$, $f=\sum_p f_p$, $f^\iota=\sum_{p\in P_\iota}f_p$. El perfil aleatorio $B$ toma las clases con esas leyes independientemente, con esperanza $\mathbb E_z$. Para $0\le\lambda\le1$ racional defino
$$
 V=\sum_{p,a}z_{p,a}^2/p,\qquad
 t=\sum_p z_{p,D_p}/p=\mathbb E_z t_B,\qquad
 \mathcal L=E\sum_\iota F_\iota\phi(f^\iota)
    -E\mathbb E_z H(b)-\frac{\lambda}{2} V .
$$
Se tiene $0\le V\le s$ y $t^2\le sV$ por Cauchy. Solo el análisis usa $t$.

Se empieza con todos los residuos cero. En cada paso se maximiza la derivada hacia un vértice, por separado en cada primo, desempatando con el menor residuo. Se para si la brecha es $\le\delta$, y si es mayor se avanza hacia él con paso $\gamma=\delta/(4N^2)$. Para calcular el gradiente de la parte producto se usa que la derivada respecto a $f_p$ antes del signo es la media de $h_{1+B_{-p}}$. La ley de $B_{-p}$ se calcula con $\prod_{q\ne p}(1-f_q+f_q Z)$.

Sobre el segmento la derivada de la primera parte tiene constante de Lipschitz $\le2N^2$ por la masa total de los $F_\iota$ y la pendiente de módulo $\le N$ de $f^\iota$. La parte producto es multiafín con derivadas mixtas segundas entre cero y uno antes del signo, pues son medias de $h_{j+2}-h_{j+1}$. Aporta $\le N(N-1)$. La parte cuadrática aporta a lo sumo $2\lambda s$ porque dos probabilidades difieren en norma cuadrática al cuadrado a lo sumo dos. La suma es $\le4N^2$ también si $N=1$. Cada actualización gana al menos $\gamma\delta/2$, el recorrido es $\le4N$ al usar $H(b)\le b$, $\phi(y)\le y$ y $V\le s$. Hay a lo sumo $32N^3/\delta^2$ actualizaciones. Fijo la versión que antes del paso de respaldo prueba $1,1/2,1/4,\ldots$ mayores que $\gamma$ y toma el primero que, en el potencial, gane al menos la mitad del paso multiplicada por la derivada inicial. La cota se mantiene.

Los trapecios de la interpolación y los polinomios se calculan con racionales. Tras $j$ pasos un denominador común de las coordenadas divide $(\operatorname{den}(\gamma)2^{\lceil\log_2(1/\gamma)\rceil})^j$. Las evaluaciones de cada paso son sumas de un número polinómico de productos de longitud polinómica, incluidos los coeficientes del polinomio calculados por multiplicación sucesiva, cuyos denominadores dividen el producto de los denominadores de los parámetros. No se arrastran los denominadores de evaluación al estado. Los techos se calculan comparando enteros o cuadrados. Con $P$ dado o calculable, los datos de §§4 y 5 dan tiempo polinómico en $n,1/\delta$ y la longitud binaria de $\delta$ por palabra.

### 3.3. Comparación y salida

Para una palabra de (3), al comparar la derivada con el vértice verdadero, el primer sumando tiene en cada ancla activa la dirección $d-2-f^\iota$. Se usa
$$
 (d-2-f^\iota)\phi'(f^\iota)\ge(d-2-f^\iota)k_d
$$
por monotonía en ambos signos. Multiplicando las consultas de (3) por $z_{q,a}/q$ y sumando, esta parte es al menos la media de
$$
 g(d)k_d\big(d(d-2-b)+2c\big)
$$
menos $(1+2s)\delta$. En efecto $(d-X_q)(d-X_q-1)=d(d-1)-2(d-1)X_q$ y $\sum_q f_q X_q=\mathbb E_z c$. Se conservan ambas exclusiones. Por multiafinidad la derivada de la penalización, con su signo, es la media de $(b-c)h_b-(d-c)h_{b+1}$. Sustituir solo una etiqueta quita un acierto en $b-c$ casos y añade uno en $d-c$. La derivada del último sumando es $\lambda(V-t)$.

Pongo
$$
 J_{k,h}=g(d)k_d\big(d(d-2-b)+2c\big)
 +(b-c)h_b-(d-c)h_{b+1}+\frac{db-c-d(d-1)}2 .
$$
Los dos recuentos en el último término omiten la diagonal completa y tienen el mismo centro. La media del término es a lo sumo $N(N-1)/n$ por el resto chino. Como la brecha al parar es $\le\delta$,
$$
 \boxed{ E\mathbb E_z J_{k,h}+\lambda(V-t)\le4\delta+U .}                    \tag{4}
$$
Esta comparación se usa para la **ley producto**, antes de redondear.

Se fijan las etiquetas en orden creciente minimizando la pérdida esperada condicional entre sus clases de peso positivo, con el mismo desempate. El suplemento por $a$ en $p$ es la suma de $1-\prod_{r\ne p}(1-f_r)$ en esa clase dividida por $n$, usando estados ya deterministas en los primos fijados. El mínimo no aumenta la esperanza. La salida tiene por tanto $w_{\rm sal}\le E\mathbb E_z g(b)$.

## 4. Certificado aditivo mediante la ley producto

Elijo
$$
 K=\frac{33}{25},\qquad A=\frac3{50},\qquad M=\frac4{45},\qquad
 \lambda=Ms,\qquad h_b=1-\frac1b\quad(b\ge1).
$$
Para $d\ge2$ defino $k_d=(d/2-a_d)/(d(d-1))$ según la tabla. Las columnas $\ell_d,r_{dj}$ serán un certificado y la última columna se explica debajo.

| $d$ | $a_d$ | $\ell_d$ | $r_{d1}$ | $r_{d2}$ | $r_{d3}$ | Mínimo |
|---:|---:|---:|---:|---:|---:|---:|
|2| $2/3$ | $4/45$ | 0 | 0 | 0 | $4/225$ |
|3| $1/2$ | 0 | $9/4$ | 0 | 0 | 0 |
|4| $53/100$ | 0 | 2 | $9/5$ | 0 | 0 |
|5| $7/25$ | $21/100$ | 0 | 0 | 4 | $1/125$ |
|6| $1/5$ | $5M$ | 0 | 0 | 0 | $2/225$ |
|7| $1/5$ | $6M$ | 0 | 0 | 0 | $106/525$ |
|8| $1/5$ | $7M$ | 0 | 0 | 0 | $592/1575$ |
|9| $1/5$ | $8M$ | 0 | 0 | 0 | $193/350$ |
|10| $1/5$ | $9M$ | 0 | 0 | 0 | $251/350$ |
|$\ge11$| 0 | $M(d-1)$ | 0 | 0 | 0 | — |

Las primeras pendientes son $1/6,1/6,49/400,111/1000$. En $6\le d\le10$ se tiene $k_d=1/(2d)+3/(10d(d-1))$, y $k_{10}=4/75>1/20=k_{11}$. Desde once vale $1/(2(d-1))$. Así se cumplen las hipótesis de §3, incluida la monotonía no estricta.

### 4.1. Certificado puntual

Sea $S=J_{k,h}+K g(d)-g(b)+A x(x-1)$, **con $x=d-c$**. Si $d=0$ da cero. En $d=1,c=0$ da $b/2-h_{b+1}\ge0$, y en $d=c=1$ da $(b-1)(h_b-1/2)\ge0$. Defino
$$
 T_j(b)=\frac{b-j}{(j+1)(j+2)}+\frac1{b+1}-\frac1{j+1}
       =\frac{(b-j)(b-j-1)}{(b+1)(j+1)(j+2)}\ge0
$$
para $j=1,2,3$ y todo $b$ entero no negativo. Para $d\ge2$ afirmo
$$
 S\ \ge\ \ell_d+\sum_{j=1}^3 r_{dj} T_j(b),\qquad
 \ell_d+\sum_{j=1}^3\frac{j r_{dj}}{(j+1)^2(j+2)}\ge M(d-1).                \tag{5}
$$
La segunda se obtiene por sustitución. Para la primera, desarrollando $S$ resulta
$$
 a_d(b-d+2-2c/d)+\frac d{b+1}-\frac32+
 A[x(x-1)-3(d-1)]+c\left(\frac12+\frac1{b(b+1)}\right),                   \tag{6}
$$
omitiendo el último sumando si $c=0$. En $d\ge11$ se descartan los términos positivos con denominador en $b$ y se obtiene
$$
 S\ge\frac{8d}{25}-\frac{33}{25}+\frac{3x^2-28x}{50}
 \ge \frac{8d}{25}-\frac{131}{50}\ge M(d-1)
$$
por el mínimo entero en $x=5$.

En $2\le d\le10$ la última columna da el mínimo exacto de (6) menos el primer lado derecho de (5), con $0\le b\le10$, $0\le c\le\min(b,d)$. La tabla es un certificado por enumeración de **474** casos racionales. Para reproducirla, por cada $d$ se inicia el mínimo con la diferencia en $(b,c)=(0,0)$ y se actualiza con la menor de la actual y la expresión (6) menos $\ell_d+\sum_j r_{dj}(b-j)(b-j-1)/[(b+1)(j+1)(j+2)]$ para esos dos bucles inclusivos. El programa calcula la misma diferencia directamente desde $J_{k,h}$. No queda truncamiento de grados. A $c$ fijo, desde $b=10$ el incremento de la diferencia es al menos
$$
 a_d-\sum_j\frac{r_{dj}}{(j+1)(j+2)}-\frac{d}{b(b+1)}\ge0 .
$$
En efecto los dos decrementos con denominador en (6) suman a lo sumo $(d+2c/b)/[(b+1)(b+2)]$, y $c\le d$. La última decisión se comprueba en las nueve filas con $d/110$.

### 4.2. Lo que añade la independencia

En una posición fija sean $v=\sum_p f_p^2$ y $f=\sum_p f_p$. Para $0\le r<1$ la generatriz cumple
$$
 \log\mathbb E_z(1-r)^b
 =\sum_p\log(1-r f_p)
 \ \ge\ -r f+v(\log(1-r)+r).
$$
La desigualdad es la serie logarítmica con $\sum f_p^j\le v$ para $j\ge2$. Al linealizar la exponencial inferior en $f=v=j$ se obtiene
$$
 \mathbb E_z(1-r)^b\ge(1-r)^j
 [1-r(f-j)+(v-j)(\log(1-r)+r)].
$$
Integrando de cero a uno se tiene $1/(b+1)$ en esperanza a la izquierda. Los coeficientes de $f-j$ y $v-j$ son $-1/[(j+1)(j+2)]$ y $-1/[(j+1)^2(j+2)]$, respectivamente, por integración directa. Por consiguiente
$$
 \mathbb E_z T_j(b)\ \ge\ \max\left(0,\frac{j-v}{(j+1)^2(j+2)}\right).
$$
Para $v\le1$ se usa $j-v\ge j(1-v)$ y para $v>1$ basta la no negatividad. La consecuencia de (5) es
$$
 \mathbb E_z S\ge M g(d)(1-v)_+ .                                          \tag{7}
$$
En particular se ha usado algo distinto de la comparación de medias entre dos perfiles. Con $d=3$, $c=0$ y dos aciertos posibles de marginal $1/2$ cada uno, si se obliga a que acierte exactamente uno, $b=1$ siempre y $S=0$. El lado derecho de (7) sigue siendo $4/45$. Es el fallo provocado del control.

### 4.3. Pago por las clases compartidas

Para cada clase de cada primo $p$, $g(d)\le d-X_p$ incluso si se consulta otra clase del mismo primo. Por el resto chino $E(g(d) X_{p,a})\le s/p+N/n$. Al sumar con pesos $z_{p,a}^2$ se obtiene
$$
 E[g(d)v]\le sV+U .
$$
Este uso del techo por clase sigue la idea del [§3 de B-194](../recupera_lean/informe.md). Además,
$$
 E\mathbb E_z[x(x-1)]\le(s-t)^2+U .                                      \tag{8}
$$
Para verlo se cuentan los pares distintos de aciertos de $D$ en etiquetas donde $B$ escoge otra clase. Para cada par las probabilidades de no coincidencia se multiplican por independencia, de modo que la suma de los centros es a lo sumo $(\sum_p(1-z_{p,D_p})/p)^2$. El error uniforme de una posición por par es a lo sumo $U$. Sustituir simplemente $t_B$ por su media después de elevar al cuadrado no justificaría esta cota.

Combinando las dos ramas de (7) con $\lambda=Ms$,
$$
 E\mathbb E_z S+\lambda V\ge M\max(w,sV)-MU\ge M\max(w,t^2)-MU .
$$
Ahora (4) y (8) dejan
$$
 E\mathbb E_z g(b)\le K w + A s^2+4\delta+(1+A+M)U
      -\left[M\max(w,t^2)+(2A-M)st-At^2\right].                           \tag{9}
$$
Sea $\alpha=2-M/A=14/27$. Si $\sqrt w\le\alpha s$, el corchete vale al menos $Mw$. Para $t\le\sqrt w$ el suplemento es $At(\alpha s-t)\ge0$. Para $t\ge\sqrt w$ la expresión $(M-A)t^2+(2A-M)st$ es creciente y en el extremo inicial ya basta. Se ha incluido $t=0$ sin dividir por su masa. El redondeo de §3 y $K-M=277/225$ demuestran (1).

### 4.4. Dos precios para la misma salida

En (9) se puede elegir el par de coeficientes **después** de conocer el valor de $t$ en el análisis. No se modifica la regla, las pendientes ni el valor de $M$. También se cumplen (5) y (9) con $S$ recalculada para cada uno de los pares
$$
 (K_1,A_1)=(4/3,1/18),\qquad (K_2,A_2)=(787/600,33/500).
$$
En la tabla de (5) se cambian solo los siguientes valores auxiliares, los mismos para los dos pares.
$$
 (r_{41},r_{42})=(158/75,41/25),\qquad
 (\ell_5,r_{51},r_{52},r_{53})=(9/50,0,1/2,4).
$$
Para verificarlo se añade $(K_i-K)(d-1)+(A_i-A)x(x-1)$ a (6). Para $d=0,1$ se mantiene la prueba directa. En $2\le d\le10$ se lleva el bucle de §4.1 hasta $b=11$ inclusive. El incremento posterior se controla con la misma fórmula y $d/132$, incluso en $d=5$ donde $23/600>5/132$. Los mínimos por orden de $d$ en los 537 casos de cada precio son
$$
 \begin{split}
 &(1/45,0,0,13/900,0,62/315,487/1260,359/630,1891/2520),\\
 &(193/9000,29/1500,0,3/50,353/9000,2351/10500,24541/63000,2923/5250,4999/7000).
 \end{split}
$$
La segunda parte de (5) se comprueba por sustitución. Para $d\ge11$ la cota inferior es
$$
 (K_i-1)d-K_i + A_i x(x-1)-x/2\ \ge\ M(d-1)
$$
por el mínimo entero en $x=5$ para el primer precio y $x=4$ para el segundo. Basta sustituir $d=11$ y observar que $K_i-1>M$.

Para los dos pares se obtiene por tanto la cota
$$
 w_{\rm sal}\le K_i w+A_i(s-t)^2+Mst-M\max(w,t^2)
      +4\delta+(1+A_i+M)U .                                             \tag{9a}
$$
Esto distingue dos regímenes de coincidencias. Si $t\le2s/5$, al usar el primer precio se obtiene como término principal a lo sumo $(K_1-M)w+A_1s^2$, pues $2-M/A_1=2/5$. Para $t\ge2s/5$ se usa el segundo precio. El término principal en (9a) es creciente en $w$ a $t$ fijo, ya que $K_2>M$. Para una cota $w\le w_0$ con $2s/5\le\sqrt{w_0}\le s$, el máximo en $t$ del segundo régimen con $w=w_0$ se alcanza en $\sqrt{w_0}$. En efecto, por debajo de ese punto la derivada es $Ms-2A_2(s-t)\ge (M-6A_2/5)s>0$ y por encima es $(M-2A_2)s+2(A_2-M)t<0$. Luego basta tomar el mayor de
$$
 (K_1-M)w_0+A_1s^2,\qquad
 (K_2-M)w_0+A_2(s-\sqrt{w_0})^2+Ms\sqrt{w_0}.                          \tag{9b}
$$
No se pide al algoritmo que estime $t$, ni se han mezclado estados de distintas ejecuciones.

## 5. Mejora multiplicativa por estabilidad

En este apartado $s\le1/3$. Uso los incrementos de B-197, $h_b=1-1/b$ para $b\ge1$ salvo $h_3=67/100$, y escribo $k^0_d$ para sus pendientes. Para $d=2,3$ son $1/(2d)$ y para $d\ge4$ son $1/(2(d-1))-1/(d-1)^3$.

### 5.1. Holgura de la desigualdad antigua

Sea $S_0=J_{k^0,h}-g(b)+(39/25)g(d)$. Con $0\le c\le\min(d,b)$, $0<\tau\le1$ y $0\le B_0\le1/100$ pruebo
$$
 S_0+B_0g(d)(b-2)+\frac{3}{100\tau}
 [c(c-1)-2\tau c(d-1)+\tau^2 d(d-1)]\ \ge\ \frac{11}{100}\tau g(d).          \tag{10}
$$
También se admite $\tau=c=0$ omitiendo el término entre corchetes. La estimación permite reservar parte de $S_0$ para controlar la correlación.

Para $d=0$ se tiene $S_0=u_b=(1/100)1_{b=3}$. Para $d=1,c=0$ da $b/2+u_b-h_{b+1}\ge0$ y para $d=c=1$ da $(b-1)(h_b-1/2)\ge0$. Eso basta en esos casos. En $d\ge2$ el coeficiente de $c$ en $S_0$ es $2(d-1)k^0_d-1/2+h_{b+1}-h_b\ge0$. Escribo $j=d-1$, $z'=b+1$ y $S_{00}$ para el valor en $c=0$. Al desarrollar,
$$
 S_{00}=
 \begin{cases}
 (z'-j)/2+d/z'+3d/50-39/25+u_b-(d/300)1_{b=2},& d=2,3,\\
 d(z'-j)^2/(j^2z')+1/j+3j/50-1/2+u_b-(d/300)1_{b=2},&d\ge4.
 \end{cases}                                                            \tag{11}
$$
En la segunda fila $1/j+3j/50-1/2$ toma los valores $1/75,-1/100,0$ para $j=3,4,5$ y después crece. Para $b=2,j=3$ el valor final es cero. En $b=2,j\ge4$ el cuadrado aporta $\ge d/48$ y absorbe $d/300+1/100$. En $j=4,b=3$ corrige $u_b$. Para $j=4,z'\ne4$ el cuadrado aporta $\ge1/16$, pues $(z'-4)^2/z'\ge1/5$ en esos enteros. Queda $S_{00}\ge0$. Para $b\le1$ se tiene incluso $S_{00}\ge 7j/100$ en $d\ge4$. En $j=3,b=1$ se obtiene $2/9+1/75$, el valor en $b=0$ es mayor y para $j\ge4$ basta que el cuadrado sea $\ge d/8$.

* En $d=2$, $S_{00}$ vale $0{,}56$, $0{,}06$, $0{,}22$ para $b=0,1,2$ y al menos $0{,}22$ en adelante. Si $c=0$, (10) pide $S_{00}+B_0(b-2)\ge0{,}05\tau$. Si $c\ge1$, $S_0\ge0{,}22$ incluso en $b=1$ por el incremento $h_2$ a $h_3$. El coste necesario es a lo sumo $0{,}06c+0{,}05+0{,}01\le0{,}18$.
* En $d=3$, $S_{00}/j\ge0{,}055$ por los enteros $z'=2,3$ y la monotonía de $z'/2+3/z'$ para $z'\ge3$. El coeficiente de $c$ aporta por lo menos $c/12$ tras dividir por $j$. Para (10) basta $0{,}06c+0{,}02+0{,}02$, menor que esa cota total.
* En $d\ge4,c=0$, el pago $\frac3{100}\tau d j$ y (11) bastan, usando la mejora para $b\le1$. Si $c\ge1$, de (11) y del coeficiente $1/2-2/j^2+h_{b+1}-h_b$ se obtiene
$$
 S_0+B_0 j(b-2)\ge \frac3{50}j+\frac14(c-1).
$$
En efecto, para $b\ge2$ el primer acierto común deja, además de $3j/50$, $1/j-2/j^2\ge0$. La corrección negativa en $b=2$ está cubierta por el cuadrado para $j\ge4$, y por $h_3-h_2$ para $j=3$. Los restantes pagan al menos $1/4$ cada uno. En $b=1$ necesariamente $c=1$ y basta la mejora de (11). Por media aritmética y geométrica
$$
 (d-4)\tau+\frac{c(c-1)}{\tau j}
 \ \ge\ 2(c-1)(1-3/j).
$$
Así, para lograr incluso $12\tau j/100$ en el lado derecho de (10), se necesita a lo sumo $3j/50+18(c-1)/100$ de holgura. Esto prueba (10).

### 5.2. El redondeo cuando apenas hay etiquetas comunes

En cada vértice $B$ tómese $\tau=t_B/s$, que puede depender de $B$. El corchete de (10) es la suma sobre parejas ordenadas de etiquetas distintas de $\xi_p\xi_r X_p X_r$ con $\xi_p=1_{p\in T}-\tau$. Como $\sum_p\xi_p/p=0$, el centro sin diagonal es no positivo. La media del corchete es por tanto a lo sumo $(\sum_p|\xi_p|)^2/n$. Tenemos
$$
 \sum|\xi_p|\le 2N,\qquad
 \sum|\xi_p|\le Q\sum |\xi_p|/p=2Q\tau(1-\tau)s.
$$
Su producto hace que el **error tras dividir por $\tau$** sea a lo sumo $4QsN/n$ sin hipótesis de masa mínima. En $\tau=0$ no se divide. Promediando en los vértices se obtiene
$$
 E\mathbb E_z S_0+B_0(E[g(d)f]-2w)
 \ge \frac{11w}{100s}\,t-\frac3{25}\frac{QsN}{n}.                         \tag{12}
$$
Esto evita descartar una cola de grados en el caso de poca coincidencia.

### 5.3. Cómo elegir las pendientes y la intensidad

Para cada palabra se ejecuta la regla de §3 para los $n+1$ valores
$$
 \lambda=\min\left(\frac{11i}{100ns},\frac3{160}\right),\quad 0\le i\le n,
 \qquad
 \theta=\frac{9-4s}{16}\lambda,\quad
 k_d=k^0_d+\theta/d\quad(d\ge2).
$$
Se conserva la mejor salida, desempatando por el menor índice. Las pendientes siguen siendo no crecientes. Para las antiguas basta derivar $1/(2j)-1/j^3$ para $j\ge3$ y cotejar $k^0_4=7/54<1/6$. También $d k^0_d\le2/3$, de modo que sigue valiendo $d k_d\le1$. Se usa (3) solo para el valor analizado, sin unión sobre ejecuciones. El valor $i=nw$ es un entero de ese rango pues $w\le E d\le s+N/n<1$ bajo las hipótesis.

Sea $B_0=\lambda-\theta$. Es no negativo y $\le(25/48)(3/160)<1/100$. El cambio de pendientes añade a $E\mathbb E_z J$ por lo menos $\theta(C_D-2w-E[g(d)f])$, descartando $2\theta c g(d)/d\ge0$ donde $d\ge2$. Por otro lado,
$$
 V\ge E(f-s)^2-2U
 \ge E[g(d)f]-s w-\frac{C_D-w}{4}-2U .                                  \tag{13}
$$
Para la primera cota se expanden las clases en $E f^2$. Los términos del mismo primo suman $\le V+N/n$, los otros $\le s^2+N(N-1)/n$, y $E f\ge s-N/n$. Queda $U+2sN/n\le2U$. La segunda cota es el cuadrado no negativo de $f-s-g(d)/2$ con $E g(d)^2=C_D-w$.

Sumando (12), la ganancia por $\theta$ y $\lambda$ veces (13), y restando $\lambda t$, desaparece $E[g(d)f]$ porque $B_0=\lambda-\theta$. El coeficiente de $w$ fuera del término en $t$ es $2B_0-2\theta+(1/4-s)\lambda=0$. El de $t$ es $11w/(100s)-\lambda\ge0$. Queda
$$
 E\mathbb E_z[J_{k,h}-g(b)+(39/25)g(d)]+\lambda(V-t)
 \ge \frac{5-4s}{16}\lambda C_D-2\lambda U-\frac3{25}\frac{QsN}{n}.
$$
Con (4) se deduce (2). El hecho de que $t_B$ pueda variar con el perfil sorteado y $t$ sea solo su media es importante en (12), y todavía más en (8).

## 6. Consecuencia condicional y coste

Sea $P$ el conjunto de todos los primos en $(n^u,n^v]$ para $1/3<u<v\le1/2$ fijos. Para la afirmación algorítmica se dan los primos o se usan extremos calculables en tiempo polinómico, por ejemplo racionales fijos. Escribo $R_n$ para la pérdida mínima al enumerar todas las palabras y tomar la mejor de las dos salidas por palabra si se cumplen las hipótesis de ambas reglas. En (1) la condición sobre $w$ solo se usa para la garantía. Se puede ejecutar siempre. Se toma $\delta=L^{-4}$.

Recuerdo la entrada de masa de primos, siguiendo el principio de [B-72 §1](../adversaria/informe.md) y el [dictamen sobre B-190 §5](../../reviews/puntuacion/informe.md). Para $\Lambda(p^j)=\log p$ y $\Lambda=0$ fuera de potencias de primos, $\sum_{\ell\le X}\Lambda(\ell)=O(X)$ por la contribución de las potencias de $(m,2m]$ al logaritmo de $\binom{2m}{m}\le4^m$ y la suma diádica. Se obtiene $\pi(X)=O(X/\log X)$ separando en $\sqrt X$. Al factorizar $\lfloor X\rfloor!$ y comparar la suma de logaritmos con la integral,
$$
 X\sum_{\ell\le X}\Lambda(\ell)/\ell
   = \log(\lfloor X\rfloor!)+O(X)=X\log X+O(X).
$$
Las potencias de orden $\ge2$ contribuyen $O(1)$ a la suma sin $X$, por convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$. La sumación parcial contra $1/\log x$ da $\sum_{Y<p\le Z}1/p=\log(\log Z/\log Y)+O(1/\log Y)$ para $2\le Y<Z$, usando $\int_Y^\infty dx/(x\log^2 x)=1/\log Y$.

Así $s\to s_\infty$, $U+QsN/n=o(1)$ incluso en $v=1/2$, y $C_D=s^2+O(U+s n^{-u})$ uniformemente. Si $s_\infty<1/3$, de $w\le C_D/2$ resulta eventualmente $11w/(100s)\le3/160$ para todo $D$. Aplicando (2) a un minimizante y usando que las salidas son elecciones legítimas se obtiene
$$
 w_*\le R_n\le \left(\frac{39}{25}-
    \frac{11}{1600}s_\infty(5-4s_\infty)\right)w_*+o(1).
$$
Esto incluye todas las franjas fijas con $u>1/e$, y también la que se usa a continuación. El número de palabras es a lo sumo $(\sum_p p)^{2m}$ con $m=O(n^{(3v-1)/2}\log^9 n)$. El barrido de §5 solo aumenta el tiempo por palabra en un factor polinómico. No se afirma tiempo polinómico para el mínimo total.

Para $u=9/25$, $v=12/25$, la potencia es $11/50$. Sea $W=\log(25/9)-1$ y $S_*=\log(4/3)$. El control racional demuestra
$$
 W+2\cdot10^{-7}<(14S_*/27)^2,\qquad
 \frac{277}{225}(W+2\cdot10^{-7})+\frac3{50}S_*^2<0{,}031621.
$$
Con $W$ sin margen el último lado izquierdo está entre $0{,}03162074$ y $0{,}03162076$. Para cada logaritmo se usa $r=(t-1)/(t+1)$ y $2\sum_{j=1,3,\ldots,47}r^j/j$ con resto entre cero y $2r^{49}/(49(1-r^2))$.

Así (1) ya permite usar $0{,}031621$. En (9b) pongo $w_0=W+2\cdot10^{-7}$ y $s=S_*$. Los dos valores son menores que $0{,}031542$. Para el segundo se usa $2S_*/5<\sqrt{w_0}<147145/10^6<S_*$, por cuadrados. Se puede sustituir la raíz por ese extremo superior porque a $w_0$ fijo la expresión $(K_2-M)w_0+A_2(S_*-t)^2+MS_*t$ crece para $t\ge2S_*/5$. Todos estos márgenes se comprueban con las mismas sumas racionales y persisten para $s$ suficientemente próximo a $S_*$.

Si $\liminf R_n\ge0{,}031542$, se tendría $w_*>W+2\cdot10^{-7}$ eventualmente. En caso contrario, en la subsucesión opuesta sería aplicable (9b) a un minimizante con el error de (9a) y se contradiría el límite inferior. Para un corte fijo $0<c_0\le u$, toda asignación de las clases de los primos en $(n^{c_0},n]$ incluye la franja. Su pérdida normalizada es $\ge w_*$ por monotonía. El número total de incidencias dividido por $n$ es a lo sumo $-\log c_0+o(1)$, por la suma anterior y el error de una posición por primo. De ahí que una cobertura exigiría $1+w_*\le-\log c_0+o(1)$. Al excluir cada corte fijo entre $e^{-1-W-2\cdot10^{-7}}$ y $u$ y usar la monotonía de la cobertura, incluso para un supremo no alcanzado, se seguiría
$$
 \limsup\varepsilon_n\le \frac9{25}e^{-2\cdot10^{-7}}
 \le\frac{9/25}{1+2\cdot10^{-7}}<0{,}35999993 .
$$
En el propio corte $9/25$ quedarían más de $h n$ huecos para todo $h<2\cdot10^{-7}$ fijo y todo $n$ suficientemente grande en función de $h$. Todas estas consecuencias requieren la separación sobre **todas** las palabras. Ningún ejemplo numérico la establece.

## 7. Procedencia, controles y relevo

La pregunta, la notación de las anclas, las listas y el gradiente de la penalización vienen de B-197 y B-190. La distinción entre coincidencias de etiqueta y de cobertura procede de [B-102 §3](../distancia/informe.md). El precio cuadrático $V$, la compensación de la tabla y su alternativa etiquetada, los dos certificados nuevos y la aplicación de la tangente de la generatriz son aportaciones de esta investigación. Usé programación lineal con grados acotados para buscar los coeficientes del §4. Las cotas entregadas usan solo desigualdades demostradas y aritmética racional sobre rangos cerrados.

Leí íntegramente las seis fuentes de B-199 y los dos controles de partida. Las huellas SHA-256 de la copia son las siguientes.

| Ruta bajo `research/packets/` | SHA-256 |
|---|---|
| `penalizacion/informe.md` | `40e289824d774c18b8393d0caf386fe15dc535fe3f1cf02456d581c67f4aa71b` |
| `penalizacion/verificar.py` | `19119b951d12f30fea59b450741ac4ceb4fa5f2c78f1e86a3e1c68f93aad8af6` |
| `recuperacion/informe.md` | `1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab` |
| `recuperacion/alcance.md` | `a86884f1e38f9d647e1be0f54d5d358edfe097a5241827f178a3f9c0b837bdd0` |
| `recuperacion/verificar.py` | `eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e` |
| `distancia/informe.md` | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| `recupera_lean/informe.md` | `6d8b8ea2aedaca678f8556d0b7297bd91d09396b56a6d4e6d1df351ef23b992c` |

Leí también el argumento completo `global/logaritmica.md` (`dcc2d0fd2c3e2e9dd4901bc8152748d430cc1f2f79c3384c014b0062302e7390`) y la revisión `research/reviews/puntuacion/informe.md` (`4071ee622e6eafa637e47b713f0dbc628e194d59fe828a4bd59073c56182830d`). Leí selectivamente el diario, los intentos y antecedentes históricos. Para las fuentes indirectas revisé la parte inicial y §5 de `poisson_minimo/informe.md` (`9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c`), el comienzo incluido el argumento de primos de `adversaria/informe.md` (`ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1`), el alcance de B-189 (`081045f353743a51bb0d37ae55d07373f83fb16319430f0b2daf956f3210af41`) y el §6 de su informe (`8f9f72932fe03030b313ce84c184f164663a51807f5cc942c5e13ed23e602598`). No presupongo resultados sobre listas altas, densidad de menús ni ternas.

Tras reconstruir las dos mejoras, consulté en `main`, referencia `6c21a4af0752e268879bccd586f8d697cfe0c873`, versiones 40/6/69, el alcance posterior de B-197 (`18471051003fbb4bd2087fe6bfec5b42cee03c86ca419698a74ed52054746277`), el dictamen de Opus (`a1ffc694d86722d4383eed34436ec5592ca059ea686475b5859ad53b0a87345e`) y el informe de B-198 (`3a009449ea79fac9610130c45514d156d91252825a067fcef67b9252c93534fa`). Las seis fuentes de la ficha permanecían idénticas. El dictamen propone asimismo comprobar los momentos absolutos. No he leído los módulos de Lean como premisas ni he ejecutado Lean. Los nuevos certificados escritos quedan fuera de la formalización anterior.

En el cotejo de entrega, `main` había avanzado a `4a409500e837fcc5f38c8d3289d6d6a132f25c94` (42/6/72). El único cambio bajo los directorios consultados de las fuentes de partida es la incorporación del alcance de B-197 ya leído. Los controles corresponden a la copia asignada, que sigue en 38/6/67.

Trabajé con Python 3.12.14 y Git 2.56.1, sin remoto. El SHA-256 de `verificar.py` es `b8afe1e9e886223452c74f489906f547758d7809e00965c49197d828c23c44d6`. Comandos desde la raíz de la copia, observando por separado el código de cada ejecución.

~~~sh
git status --short
git remote -v
git rev-parse HEAD main
for f in research/packets/{penalizacion,recuperacion,comun_precio}/verificar.py
do
  python3 -B "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f"
  python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/comun_precio/verificar.py
git diff --check
git diff --no-index --check /dev/null research/packets/comun_precio/informe.md
git diff --no-index --check /dev/null research/packets/comun_precio/verificar.py
python3 -B tools/check_public.py
~~~

El control antiguo de penalización dio `CONTROL_OK 10951` con las dos ejecuciones y `VIOLATION: barrera puntual 78 155999/2000` al disminuir su constante. El de recuperación reprodujo los 1001 perfiles y la violación al cambiar el desplazamiento del potencial. Los códigos fueron 0 y 10 respectivamente con y sin optimización.

El control propio verifica los 474 casos del precio inicial y los 1074 casos de los precios de §4.4, 264 parejas de símbolos en el modelo, 3045 comprobaciones de estabilidad minimizando la cuadrática en $\tau$, 1283 leyes producto adicionales y las series del umbral. Prueba cuatro configuraciones modulares con $P=(11,13,17,19,23)$ y $n=601,529$, incluida la frontera $Q^2=n$ y un caso con $w=14/529$ en la rama de (1). Usa la longitud literal de las listas mediante multiplicidades, comprueba los representantes de todas las consultas, y compara la identidad de la derivada con diferencias de un polinomio y enumeración de los aciertos independientes. En esos cuatro casos se conserva la derivada real en vez de imponer una parada ficticia. En $n=239$, $P=(7,11,13)$, se ensaya aparte el ascenso acelerado del §4 hasta la parada en siete actualizaciones y el redondeo a $6/239$. El control de §5 cubre la desigualdad local y la aritmética. No ejecuta la enumeración de todos los parámetros ni de todas las palabras.

La ejecución normal empieza por `CONTROL_OK 474`, código 0. La prueba adversaria de §4.2 conserva las dos marginales de parámetro $1/2$ y viola (7) por $0<4/45$, código 10. Ambas conductas se repiten con `-O`. Pasaron el control estático, el de espacios y el control local. Los dos `diff --no-index --check` no produjeron diagnósticos de espacios y devolvieron 1 por tratarse de ficheros nuevos.

**Siguiente ensayo.** Para el coste a $0{,}36$, localizar en las palabras de salida pequeña la masa que simultáneamente se acerca a igualdad en (7), al techo $E[g(d)v]\le sV+U$ y a $t^2\le sV$. En la segunda región de (9b) la única posibilidad de alcanzar la cota con $w=w_0$ es $t^2=w_0$. La igualdad $t^2=sV$ exige que todas las probabilidades en las clases distintas de la verdadera sean cero y que los pesos sobre las verdaderas sean constantes. De forma cuantitativa,
$$
 V-t^2/s=\sum_{p,a\ne D_p}z_{p,a}^2/p+
 \sum_p(z_{p,D_p}-t/s)^2/p .
$$
En una sucesión el primer sumando puede tender a cero aunque la masa restante se disperse entre muchas clases. Hay que controlar esa dispersión y la otra rama $t\to0$. El objetivo de ese ensayo sería mejorar la garantía de recuperación. Para convertir una garantía en una cota general del 688 sigue haciendo falta una separación uniforme.
