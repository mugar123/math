# B-344 · Auditoría de la recuperación de las dos familias de ternas

**Dictamen favorable como prueba escrita a los §§1–7, (1)–(34), con los dominios que se precisan abajo.** Las $M^{0.180+o(1)}$ consultas bastan para ambos grados bajo $A=o(M)$ y para producir otras clases si la unión es pequeña. La versión entera (13) con $M^{0.385+o(1)}$ consultas cobra los cambios de opción con peso inverso al grado más uno. Las configuraciones alteradas del §5 respetan los encuentros exigidos con las filas verdaderas y pierden el paso exacto. El margen $10^{-5}$ y su transferencia a (34) conservan la hipótesis condicional de menús. No encontré un error que exija modificar la fuente.

**Sigue abierto el máximo para clases libres.** No se demuestra (11), no se excluye la unión de densidad cero en los enteros y no cambia la cota general $1/e$ del #688. El anexo A es una propuesta independiente del lector sobre los mismos menús, separada del dictamen de B-344.

Revisión de Codex, lector independiente `lectura_ternas344`, lote 245, 28 de diciembre de 2026 UTC. La autoría corresponde a `ternas_bidireccionales` y a su relevo `cierre_ternas344`. Fuente de lectura `cddf5efc4a543c211dea69c0f535c1ad71a93076`. Cotejé los dos ficheros con la copia de revisión.

| Fichero de autor | SHA-256 |
| --- | --- |
| [informe.md](../../packets/ternas_bidireccionales/informe.md) | `0bc4b49db31b381a82ba25b5f5c3d7a526fa2f17d75893c538a5c0ef5912ad7d` |
| [verificar.py](../../packets/ternas_bidireccionales/verificar.py) | `8c19cb61706a7c686277ca3c8b69896256fa312cfabd6f66e2c9bedcd919eef4` |

Base de reserva `ed4ddec1b2fa59e111625fe6cf5a0ab84a3789fe`. Cabeza de lectura `382d111035cf044388ca4353af89e9b687cfeb78` en `r20/lectura_ternas344`, versiones 143/15/306. Entre ambas solo cambia la reserva. Sin remoto configurado. Leí instrucciones, estado, obstáculo, ficha, relevos y entradas pertinentes del diario y de los intentos.

**Pregunta de contraste.** En $I=[1,M]\cap\mathbb Z$ se elige una clase entera con un lado por cada primo $M^{0.583}<q\le M^{0.590}$. Si sobran $A=o(M)$ incidencias en los emparejamientos máximos entre lados, ¿puede una palabra de muestras compartida recuperar ambos grados con error total $o(M)$ y después producir una única asignación entera? Si la unión tiene densidad cero, ¿se recuperan las cuotas dirigidas con las mismas clases en las dos direcciones? Para el #688 importa distinguir esa implicación de una pérdida fija para **toda** elección de clases.

Empecé por intentar romper la prueba con una fila corta, un grado grande subestimado, un cambio solo de lado y muestras correlacionadas entre consultas. Las otras falsaciones buscadas fueron dos encuentros tras mover sitios, una decisión de menú que utilice el futuro y una pérdida de uniformidad al volver a los índices de cada primo. El criterio de cierre es reconstruir los §§1–7 y sus entradas, o aislar el primer fallo y conservar su alcance válido. La numeración (1)–(34) sigue la fuente de B-344.

## 1. Escala y cuotas de B-340

Rehice (1) de [B-340](../../packets/ciclos_cubos/informe.md). Para $m$ entero el producto de los primos de $(m,2m]$ divide $\binom{2m}{m}$. La suma diádica y la separación en $\sqrt z$ dan $\sum_{p\le z}\log p=O(z)$ y $\pi(z)\ll z/\log z$. En $\log(\lfloor z\rfloor!)$ se pueden quitar los pisos en la primera potencia con error $O(z)$ y descartar las superiores con error $\le z\sum_{j\ge2}\log(j)/(j(j-1))=O(z)$. Integrar el logaritmo y luego sumar por partes contra $1/\log z$ da
$$
 \sum_{p\le z}\frac{\log p}{p}=\log z+O(1),\qquad
 \sum_{M^a<q\le M^b}\frac1q=\log(b/a)+O_a(1/\log M)
$$
para extremos fijos $0<a<b\le1$. En lo sucesivo $a=0.583$, $b=0.590$, $s=\log(b/a)$ y $F$ es la franja de primos de la segunda suma. Con $R=|F|$, $L_q=\lceil M/q\rceil$, $H=\sum L_q$, $E$ masa de las incidencias reales, se tiene $R\ll M^b/\log M$, $H-R\le E\le H=(s+o(1))M$. Cada clase $X_{qc}$, $1\le c\le q$, tiene $L_q$ o $L_q-1$ sitios. Dos clases de distintos primos se cortan como máximo una vez porque el producto supera $M$.

En cada sitio $x$ son emparejables $2m(x)$ incidencias, con $m=\min(D_P,D_Q)$. Por tanto $E-2\sum m=A$. Una terna de B-340 une las incidencias de un centro en dos sitios diferentes a dos incidencias del otro lado, con etiquetas distintas por la unicidad del encuentro. Una lista disjunta de $N$ ternas en un sentido da $A\le E-4N$ tras completar los primos ausentes. Si $N\ge(s/4-o(1))M$, esos ausentes solo pueden costar $o(M)$. Recíprocamente, con $A_P,A_Q$ incidencias sueltas y $E'$ incidencias disponibles, el lado $Q$ cuenta exactamente $(E'-A_P+A_Q)/2$. Al emparejar índices consecutivos en cada centro de $Q$ se pierden a lo sumo $R$ restos y $A_Q$ parejas. Quedan al menos $E'/4-A_P/4-3A_Q/4-O(R)$ ternas. Sirve el mismo emparejamiento para el sentido opuesto. Con $E'=E$ y $A=o(M)$ esto da las dos cuotas globales. La disjunción vale **por lista**. Un solo centro podría perder todos sus pares sin afectar el orden del error global.

## 2. La primera tasa y la reconstrucción de grados

Condicioné cada tanda al historial, manteniendo fija la asignación oculta. Las dos opciones de lado y todas las clases de cada primo se prueban con las mismas $K$ lecturas independientes y uniformes con reposición. El peso total en las $2q$ opciones es uno. Los $B_i$ de la tanda son anteriores a ella. Al retirar siempre $p=q$, incluso para el lado incorrecto, queda a lo sumo un sitio en (2). Así $0\le Y\le C=R/(\eta\min L_q)$, $\mathbb E Z=z$ como en (3) y $\operatorname{Var}Z\le Cz/K$. Si se admitiera el propio primo en el lado incorrecto, podría entrar la fila completa en vez de un solo sitio.

La suma de los normalizadores menos uno, en esperanza con pesos $L_q$, no excede
$$
 \sum_{i,x}\frac{B_iD_{\bar i}}{\eta+B_i}\le E\le H .
$$
Se ha repuesto en la cota superior la incidencia omitida. Jensen con los pesos $L_q/H$ y la medida de la muestra da (4). Para la verdadera opción se usa la identidad
$$
 1-\frac{1+z}{1+Z}=\frac{Z-z}{1+z}
                 -\frac{(Z-z)^2}{(1+z)(1+Z)} .
$$
El logaritmo de $(1+Z)/(1+z)$ domina el lado izquierdo, lo que da (5) aun con $z=0$. No se necesita independencia entre opciones.

En (6) la verdadera opción no descuenta a nadie en el lado opuesto. Para el logaritmo de la media se completa hasta $L_q$ con una puntuación cero si la fila es corta. Al sumar se puede bajar ambos grados a $m$. Aplicar $\log t\ge 1-1/t$ a $t=(m+y)/(2y)$, $y=\eta+B_i$, da el excedente $m(m-y)/(m+y)=(m-y)/2+(m-y)^2/(2(m+y))$ sobre $m\log2$. Como $\sum_{i,x}m=E-A$ y $\sum_{i,x}y\le H+2\eta M$, Cauchy da (7), incluido el divisor $4(H+\eta M)$ del término en $V^2$. El potencial de las opciones verdaderas parte de $-\sum L_q\log(2q)\ge-H\log(2M)$ y termina a lo sumo en cero. Telescopar su incremento condicional da (8) con los signos indicados. Promediar las leyes previas produce error a lo sumo $A+2\eta M+\sum_t V_t/J$ por triangular.

En (9) sea $l=\lceil\log_2(2M)\rceil$, $h$ entero positivo y $L=\min L_q\ge M^{1-b}$. Se tiene
$$
 C/K\le 1/h,\qquad
 JK\le hl+h^3lR/L=O(hl+h^3M^{2b-1}).
$$
Para $h=l$ se obtiene $o(M)$ de error esperado si $A=o(M)$ y se usan $M^{0.180+o(1)}$ lecturas. El orden, los lados y las clases de los consultados caben en $O(JK\log M)$ bits. A precisión fija $h$ puede quedar fijo. Esta es una garantía para cada asignación elegida **antes** del calendario. La media del error no da un calendario universal.

## 3. De la máscara a las clases y a los caminos

Con $S=\{B_P+B_Q\ge1/2\}$, los falsos positivos $S\setminus U$ cuestan al menos $1/2$ cada uno en $e_B$. Fuera de $S$ el coste es al menos la mitad del grado real, por integridad. Son zonas disjuntas. Elegir en cada primo la clase con menos sitios exteriores da (10), incluyendo el caso de igualdad en el umbral. Esta salida permite cambiar las clases de la muestra.

Con signos simétricos independientes dos a dos, la suma de signos en un sitio de grado $D$ tiene segundo momento $D$. Por Cauchy $\mathbb E A\le\sqrt{|U|E}$. Los bits afines sobre las etiquetas binarias tienen esa independencia porque las dos etiquetas distintas producen dos formas independientes al anexarles un uno. Para (11) se fija un minimizador de $g_M$ y se sortean esos signos independientemente de las tandas. Sus datos válidos compiten en el mínimo que define $g'_M$, de donde también $g_M\le g'_M$. Si $g_M\le h^{-2}$, entonces $\mathbb E A\le M/h$ para $M$ grande. En (8), usando $R\le M/h$, el factor es $\le8M$ y el paréntesis medio $\le6M/h$, con holgura por $\log2<0.7$. Por tanto
$$
 \mathbb E g'_M\le h^{-2}+6/h+2\sqrt{48/h}<21/\sqrt h\le0.21\,\delta\rho .
$$
Esto contradice (11) para el $h$ allí fijado. El mismo cálculo con $h=l$ y $g_M\to0$ da $g'_M\to0$ en probabilidad. Probar (11) sigue requiriendo separar **todas** las salidas de una fracción de calendarios.

### Mínimo por centro y recorte

Para $0<\xi<s/4$, $T=\lceil16/\xi^2\rceil$ y $|U'|\le \xi^2M/T$, rehice la poda de [B-330 §2.1](../../packets/vecinos_fijos/informe.md) en las clases reconstruidas. Cada sitio de grado actual $\le T$ se usa en la justificación de a lo sumo $T$ borrados. Si se retira una fila solo cuando la fracción de esos sitios supera $\xi$, el coste es $\le T|U'|/\xi\le\xi M$ incidencias. Aquí se vuelven a asignar lados, ahora con independencia completa. Para una fila fija, dado su lado, la probabilidad de quedar suelta en un sitio de grado $d$ es $\mathbb E|\sum_{j=1}^d\sigma_j|/d\le1/\sqrt d$, usando emparejamiento máximo uniforme, simetría por permutación e inversión de todos los signos. Los demás visitantes de dos sitios distintos de la fila son disjuntos. Los sorteos independientes por sitio dan independencia de los fallos en esa fila. Para $m_q$ sitios, el momento exponencial a parámetro uno de la cuenta en grado $>T$ es $\le\exp((e-1)m_q/\sqrt T)$. En el umbral $(2/\sqrt T+M^{-0.1})m_q$ el fallo tiene probabilidad $\le\exp(-M^{-0.1}m_q)$, sumable sobre las filas pues $m_q\ge M^{0.41}-1$.

Queda una fracción suelta $\le2\xi$ por fila. Para $1\le d_q\le t=\lfloor M^{0.010}\rfloor$, cada comienzo en los índices por resto módulo $d_q$ deja a lo sumo $2d_q$ sitios. Se conservan al menos $(1/2-2\xi)m_q-d_q$ pares por centro, suficientes para $\lfloor M^{0.41}/3\rfloor$ **antes** de agrupar. La cuenta del §1 de esta lectura con $E'\ge(s-\xi-o(1))M$ y $A_P+A_Q\le2\xi E'$ da (12) en ambos sentidos, pagando ahora $O(Rt)=o(M)$ por restos.

Para comprobar que sigue habiendo margen después del recorte, reconstruí B-340 §4.3 y el [dictamen previo](../lectura_ciclos340/informe.md). Las ventanas de $\lceil M^{0.910}\rceil$ cuestan $O(M^{0.090}Rt)$ ternas de borde. Dentro de cada una, las filas extremas en bloques de $\lceil M^{0.320}\rceil$ índices dan $V\ll M^{0.590}$ vértices, $O(M^{0.007})$ por etiqueta. Cada terna da una arista con un centro y dos sitios. En un bloque no se repiten ni centro ni sitio de ese extremo. Con $t+2$ paralelas se pueden extraer $t$ con sitios disjuntos eliminando las que tocan el posible encuentro de las filas extremas. Tras agotar estos grupos y los de $t$ caminos compatibles de longitud dos quedan $e'$ aristas de multiplicidad $\le t+1$. Si $V>0$, los caminos de longitud dos con etiquetas extremas distintas son al menos
$$
 \tfrac12\sum_w\big(\deg(w)^2-\sum_p m_{wp}^2\big)
 \ge2(e')^2/V-O(e'M^{0.017}).
$$
Aquí $m_{wp}\ll M^{0.007}(t+1)$ cuenta las aristas del bloque $w$ a toda la etiqueta $p$.

Para extremos fijos, los cinco primos sucesivos son distintos por la separación en lados y la unicidad del centro en el bloque medio. Entre sus cuatro sitios solo pueden coincidir el primero y el último, pues una colisión a distancia dos repetiría un cruce y los consecutivos son distintos. Esa excepción cuesta $O(t)$ caminos por la multiplicidad tras fijar la primera arista. En la familia válida maximal de menos de $t$ caminos compatibles, cada camino impide $O(M^{0.007}t^2)$ por etiqueta media, $O(t)$ por centro y $O((1+tM^{b-a})t)$ por sitio. En el último caso se cuenta en la fila extrema lo que cabe a distancia $tM^b$ y se paga la continuación. Resultan $O(M^{0.037})$ caminos por pareja extrema. Al comparar, $e'\ll V M^{0.017}+V^{3/2}M^{0.0185}\ll M^{0.9035}$. El caso $V=0$ es vacío. En todas las ventanas la pérdida es $O(M^{0.9935})$. Si se emparejan caminos para formar ciclos se puede perder otro $O(M/t)$.

Estas estimaciones son uniformes en listas disjuntas y diferencias indicadas. Como $1/4+2s<1$, las dos cuotas agrupadas superan $(s/4-\xi)M$ para $M$ grande. Las clases son las nuevas de (10), comunes a ambos sentidos. Para $|U'|=o(M)$ se puede disminuir $\xi$ por etapas. Se retiene masa recíproca $s-o(1)$ porque el redondeo cuesta $R$. Un tope de B-340 §6.3 solo sobre estas salidas y todas sus subfamilias y listas válidas bastaría para (11) con $\delta=\xi^2/T$, $\rho=1$. No se ha establecido tal tope.

## 4. La segunda tasa y las dos operaciones de redondeo

### Consultas y atenuación, (14)–(17)

En una opción de prueba se omite su propia etiqueta. Cada visitante verdadero aporta a lo sumo en un sitio de esa opción. Al marcar las etiquetas con Bernoulli independientes de parámetro $\theta$, las cuentas $J_x$ son por tanto independientes **dentro de la fila**. La expansión en variables independientes centradas $Y_p=1_{\{p\ \mathrm{marcado}\}}/\theta-1$ da
$$
 \frac{J_x}{\theta}-d=\sum Y_p,\qquad
 \frac{J_x}{\theta}+\frac{J_x(J_x-1)}{\theta^2}-d^2
 =(2d-1)\sum Y_p+2\sum_{p<p'}Y_pY_{p'} .
$$
Por ortogonalidad se obtienen las varianzas de autor, incluido $2d(d-1)v^2$ con $v=(1-\theta)/\theta$. Para $r=1,2$ defino $Q_r=L_q^{-1}\sum_{x\in X_{qc}}G(x)d(x)^r$ con $0\le G\le1$ fijado antes de la muestra. Al dividir por $(1+Q_r)^2$ la varianza lineal cuesta a lo sumo $v/L_q$. Para el término cuadrático se usan
$\sum G^2d^3\le\sum(Gd^2)^{3/2}\le(L_qQ_2)^{3/2}$ y $\sum G^2d^2\le L_qQ_2$. Sale (15). Son válidos grados nulos, una fila de longitud $L_q-1$ y $\theta=1$.

Con $\theta=\min(1,l^3/\lceil\sqrt L\rceil)$ la varianza relativa es $O(l^{-3})$. Para solo $r=1$ sirve $\min(1,l^3/L)$. Chebyshev al nivel $(1+Q_r)/l$ y mayoría en $2l+1$ réplicas independientes dan fallo $\le 2^{2l+1}(O(1/l))^{l+1}$ por entrada. Se suma sobre tablas polinómicas y consultas adaptativas polilogarítmicas condicionando al pasado cada vez. Las tablas de todos los $\lambda$ pueden compartir marcas y elegirse luego un $\lambda$ porque se calculan sobre opciones y pesos definidos antes de la tanda. Reusar las marcas para construir el siguiente peso y evaluarlo sin garantía simultánea perdería ese argumento.

Rehice el método de [B-203 §§2–3](../../packets/etapas_potencia/informe.md) con $D$ grado total, $d=D_{-q}$ y masa por opción $L_q$. Cada etapa empieza con $Q_2\le4T$ en toda clase por la anterior o por $D\le R$. Al sumar sobre las clases verdaderas sale $\sum GD(D-1)^2\le4TH$. En particular,
$$
 Z(G)=\sum GD^2\le H+\sqrt{H\sum GD(D-1)^2}\le3H\sqrt T,
$$
lo que basta para el factor cinco de la fuente. Con $T\ge4$ y error relativo sobre $1+Q_2$ a lo sumo $1/32$, una estimación $\ge T$ fuerza $Q_2\ge T/2$ y una $<T$ da $Q_2\le2T$ en adelante si el peso decrece. Para el conteo $C$ de las clases listadas se tiene $C\le R$ aunque entren muchas clases de la misma etiqueta. En $\lambda=0,1/(4R)$ queda al menos $3/4$ de cada peso y cada estimación supera $T/4$ porque $(31/32)(3T/8)-1/32>T/4$. En $\lambda=1$ dan cero.

En el primer $\lambda$ con masa estimada sobre el umbral $T/4$ de a lo sumo $m/2$ se tiene $\lambda'=\lambda-1/(4R)\ge\lambda/2$. Basta la definición de **primero**, incluso si las estimaciones no fueran monótonas. En $\lambda'$ queda masa $>m/2$ con $Q_2\ge T/8$. La desigualdad
$$
 \lambda' C(1-\lambda')^C\le1-(1-\lambda)^C\le\lambda C
$$
da (17) porque $\sum C\le m$ y $\sum G_{\lambda'}CD^2$ domina la suma de $L_qQ_2(G_{\lambda'})$ sobre la lista. Cada paso conserva a lo sumo media masa, que partía de $\le2MR$ y si es positiva es $\ge1$. Hay $O(l)$ pasos por etapa y $O(l)$ etapas. La pérdida de peso por etapa es $\le32 Z(G_{\rm entrada})/T\le160H/\sqrt T$. La suma de $160\cdot2^{-j/2}$ es menor que $600$. Al final $\sum GD(D-1)^2\le2k^2H$, y $D^3\le4D(D-1)^2$ para $D\ge2$ prueba el resto de (16). Retirar sitios de grado alto sin esta cuenta no justificaría (19) a partir de un error solo en norma uno.

### Omisión, optimización y elección entera, (18)–(23)

La parte lineal de (18) es una consulta con peso $G/(1+B_i)$ y el resto pertenece a $[-1,1]$. Para un valor lineal $r\le3$ el error es $\le4/l$ tras recortar. Si $r>3$, su estimación supera dos para $l\ge32$ y ambos precios son uno. En la verdadera opción la unidad repone exactamente al propio primo, y en **cualquier** opción falsa subsiste. Esto incluye invertir solo el lado o mantenerlo y cambiar el resto, pues dos restos del mismo primo son disjuntos.

Para $\delta_i=(D_i-B_i)_+$, $\delta_i^2\le D_i\delta_i$. Se deduce
$$
 \sum_{i,x}GD_i\delta_i
 \le\sqrt{\left(\sum_{i,x}GD_i^3\right)\left(\sum_{i,x}G\delta_i\right)}
 \le\sqrt{(1+8k^2)H e_B}.
$$
Así (19) vale aun si la estimación de un grado grande fue muy pequeña. Para leyes $u$ por etiqueta sea $P(u)$ el coste estimado de (20). La ley concentrada en la verdad da un objetivo $\le e_B+\sqrt{(1+8k^2)He_B}+4H/l$. Para cada $k$ fijo es $o(M)$ en probabilidad. El algoritmo prueba todos los $k$ de $2$ a $l$ y toma el mayor que entra en $M/k$ con el valor **calculado**. Para todo $k_0$ fijo la probabilidad de tomar $k<k_0$ tiende a cero. No se presupone una tasa de $e_B=o(M)$ ni se pide que el ensayo $k=l$ pase.

La minimización aproximada admite el algoritmo de la fuente. Para $g_t=C_t-B$ de un vértice minimizante, paso $\gamma=M^{-3}$, $N=M^4$ y cualquier $y\in[-1,1]^{2M}$, expandir la distancia cuadrada al proyectar coordenada a coordenada da
$$
 N^{-1}\sum_t\langle y-z_t,g_t\rangle
 \le\frac{\|y\|_2^2}{2\gamma N}+\frac{\gamma}{2N}\sum_t\|g_t\|_2^2
 \le1+R^2/M^2\le2 .
$$
Cada minimización con $z_t$ es lineal por primo y su valor es a lo sumo el mínimo de (20). Con $y$ el signo de la desviación media y por linealidad de $P$, el promedio de vértices está a lo sumo dos unidades por encima del mínimo.

Para un falso $(i,c)$, después del recorte inferior y superior su coste real sigue dominando
$$
 L_q^{-1}\sum_{X_{qc}}\frac{G}{1+B_i}
 -L_q^{-1}\sum_{X_{qc}}\frac{G(B_i-D_i)_+}{1+B_i}
$$
porque el primer término es $\le1$. Sumando con los pesos $L_qu_{qj}$ y usando $C_i^-\le C_i\le B_i+|C_i-B_i|$, el segundo término cuesta a lo sumo $e_B+\|C-B\|_1$ y quitar $G$ del primero cuesta a lo sumo $2\sum(1-G)+\|C-B\|_1$. La sustitución por el precio calculado cuesta $4H/l$. Esto prueba (21) para toda propuesta, incluida la elegida al final. Para (22) se añade a la masa falsa a lo sumo $\|D-C\|_1$ entendiendo aquí $D=(D_P,D_Q)$. El numerador exacto es la suma de los indicadores verdaderos multiplicados por $1-u_{qj_q}$, por tanto no negativo.

En (23) se mantiene fijo el centro $C$ de la ley producto original al condicionar sucesivamente. Por coordenada las varianzas se suman por independencia entre primos. Cada una está acotada por el error cuadrático contra el indicador verdadero fijo. La suma ponderada de estos errores es exactamente la masa falsa de (21) más la omitida de (22), pues a punto y lado dados solo hay una opción del primo que acierta. El precio esperado es $P(u)$. En una elección parcial la esperanza del cuadrado se calcula sumando la varianza restante y el cuadrado de la diferencia entre la media condicional y el centro fijo. Alguna opción en el soporte no aumenta esa esperanza total incluyendo el precio. Se llega así a **una misma** asignación $Y$ con (23) de orden $o(M)$.

Cauchy con $\sum(1+B_i)\le2M+H$ da $\|D^Y-C\|_1=o(M)$. Se vuelven a aplicar (21) y (22) con la masa puntual en $Y$ para controlar también los cambios de opción. Si $0\le r\le D_i$, entonces
$r\,|(1+B_i)^{-1}-(1+D_i)^{-1}|\le |B_i-D_i|$.
Se obtiene (13). La diferencia simétrica de uniones está acotada por el error entero en los grados y $A'\le A+\|D^Y-D\|_1$. Para grado acotado por $T_0$, cada cambio paga al menos $1/(1+T_0)$ por incidencia verdadera. Si todos los grados son acotados, $G=1$ ya da $\sum D^3=O(M)$ y se prescinde de las tablas cuadráticas. Para grados que crecen, el coste ponderado puede ocultar cambios en una proporción fija de las incidencias.

### Longitud y aritmética, §4.5

Cada una de las $O(l^3)$ tablas usa $O(l)$ réplicas. Si $N$ es el número de marcas por réplica, $\mathbb E e^N\le\exp((e-1)R\theta)$, así que superar $l^2(1+R\theta)$ en cualquiera tiene probabilidad $o(1)$. Se puede abortar al exceder el límite, sin condicionar el análisis de varianza a un tamaño truncado de muestra. El gasto total en semillas, incluidas las de (9), es a lo sumo $M^{b-(1-b)/2+o(1)}=M^{0.385+o(1)}$ o $M^{2b-1+o(1)}=M^{0.180+o(1)}$ en la variante lineal. La descripción de los tamaños de las muestras y las etiquetas marcadas determina las consultas siguientes bajo desempates fijos. El segundo exponente en el caso acotado usa la hipótesis al elegir la variante.

El otro redondeo, después de cada tanda de (2), es numérico. Con $B_0=2(1+hR)$ la menor probabilidad exacta, justo antes del redondeo $t$, es al menos $(2M)^{-1}B_0^{-t}$ por inducción. El normalizador es $\le1+hR$ y cada redondeo anterior retuvo al menos la mitad. El error absoluto $\le1/(4M^3 B_0^J)$ es por eso a lo sumo $1/(2M^2)$ relativo. Los restos enteros a distribuir suman menos que el número de opciones y se preserva la masa uno. La pérdida en logaritmo es $\le 2/M^2$ por paso, por lo que a (8) se añade $2H/M^2$ en el paréntesis. Se analiza cada tanda con el estado ya redondeado, sin acumular errores de estabilidad de trayectorias. Subsiste la holgura de (11).

Con $h$ fijo o $l$, el denominador de redondeo usa $O(\log M+J\log(2+hR))$ bits. Dentro de una tanda se suman y multiplican cantidades racionales de longitud polinómica con un número polinómico de sumandos. Los factores de $G$ son potencias de racionales con denominador $4R$, exponente a lo sumo $R$ y polilogarítmicamente muchos pasos. En el procedimiento dual se puede fijar un denominador común de $B$ y del paso. El promedio de vértices tiene denominador $M^4$ y en (23) bastan los marginales y los costes ya calculados. Todo esto da tiempo polinómico en $M$ **por palabra** para (10) y (13). Quedan fuera la enumeración de palabras y la eventual búsqueda exhaustiva de emparejamientos.

## 5. Falsaciones con pasos alterados y con pasos exactos

### Dos reservas por intervalo, (24)–(25)

Las dos primeras clases tienen longitud común si el resto de dividir $M$ por $q$ es al menos dos. En otro caso sirven las dos últimas, también si el resto es cero. Los $J_*=\lceil M^{0.420}\rceil$ intervalos equilibrados tienen longitud de orden $M^{0.580}$ inferior a todo paso. Hay un primo $g\in(M^{0.429},M^{0.430}]$ eventualmente por la masa asintótica positiva de la franja. Caben dos reservas disjuntas de $g$ sitios en cada intervalo y $R<g^2$, $J_*<g$.

En cada copia de la reserva, cada función afín sobre $\mathbb F_g$ se asigna a lo sumo a una etiqueta y en cada pendiente hay a lo sumo una recta por punto. Se mueve un sitio solo si existía en el intervalo. Dos filas de una copia coinciden a lo sumo una vez, y las de copias distintas nunca. Las pendientes se agotan por ordenadas, de modo que como máximo $\lceil R/g\rceil$ distinguidas están en una posición. Al completar una etiqueta se excluyen las clases ya usadas allí, incluidas las distinguidas que tuviesen sitio, y aquellas que hayan encontrado anteriormente alguna distinguida presente en el sitio a llenar. Se excluyen a lo sumo
$$
 2g+\lceil R/g\rceil\lceil M^{1-a}\rceil
 \ll M^{0.430}+M^{0.590-0.429+0.417}=o(M^{0.580}).
$$
Los demás sitios de fuera de la reserva se completan sin restricción de cruce. Así se conservan todas las longitudes y el desplazamiento por sitio es $\le\lceil M^{0.580}\rceil$. La intersección única se exige entre candidata y distinguida ajena. Dos candidatas no distinguidas pueden coincidir más. Las pruebas de (1), (10) y (13) solo precisan la primera propiedad cuando las verdaderas son distinguidas. Para volver a extraer ternas en ese modelo conviene mantener las distinguidas como opciones de salida. Se puede imponer esa restricción al minimizar en (10) o (20) porque sigue compitiendo la opción verdadera. Una salida arbitraria con celdas no distinguidas carece de esa garantía de intersección mutua.

La unión de todas las distinguidas cabe en $2gJ_*\ll M^{0.850}$. El orden de los índices se preserva dentro de cada fila porque antes y después hay a lo sumo un sitio de ella por intervalo. El recuento en una ventana cambia en $O(1)$ por fila al ensanchar o contraer los extremos en el máximo desplazamiento. Un salto de índice $d_q$ sigue cruzando un borde en a lo sumo $d_q$ pares y la cota métrica de conflicto en §3 usa ahora $tM^b+2\lceil M^{0.580}\rceil=O(M^{0.600})$. Se mantienen la poda y los exponentes de la extracción para las verdaderas distinguidas. Un cierre de sitios no tiene por qué sumar cero en los múltiplos de los primos.

Sea $H_*=\sum m_q=(s+o(1))M$ la masa de una elección de distinguidas. Para una predicción fija se pueden mayorar los aciertos por una suma de Bernoulli justas independientes con pesos $m_q$. El momento exponencial centrado queda acotado por $\exp(t^2\sum m_q^2/8)$. Markov en $t=H_*/\sum m_q^2$ da (25), pues $\sum m_q^2\le H_*\lceil M^{0.417}\rceil$. La unión sobre $\exp(o(M^{0.583}))$ predicciones deja una elección que falla en al menos $H_*/4$ incidencias en cada predicción. El número de palabras de $M^{0.385+o(1)}$ bits satisface esa restricción. Es compatible con (13). Para cada $T_0$ fijo hay a lo sumo $T_0|U|=o(M)$ incidencias de grado total bajo y, por lado, $\sum_{i,x} D_i/(1+D_i)\le2|U|$.

**Precisión de información.** Para el argumento sobre descodificadores la familia de predicciones se fija antes de los bits. Las particiones geométricas de $I$ ya están construidas. Se pueden elegir después las semillas y los lados ocultos, con el dato visible limitado a la palabra. Dar externamente una partición dependiente de los bits al descodificador podría revelarlos todos. La aplicación de (25) a la lectura de la fuente no requiere ese dato.

### Movimientos lentos, (26)

Para $H_0\to\infty$ entero subpolinómico, dos presencias conjuntas de las mismas filas en intervalos distintos dan $|jq-kr|\le2H_0$, $0<|j|\le M/q$, $k\ne0$. Fijados $q,j$ y un error entero admisible, $jq$ menos el error es no nulo y tiene módulo $\le M+2H_0<M^{2a}$ eventualmente. Hay a lo sumo un divisor primo en $F$. Por ello hay $O(H_0M^{1-a})$ posibles $r$. Cada uno aparece en el intervalo con probabilidad $\le4H_0/r$ al sortear dos clases de entre al menos $r/2$. Los indicadores por etiqueta son independientes. Su suma tiene media $O(H_0^2M^{-0.166})$. La cola en doce se acota por el momento binomial de orden doce, y $1+b-12(2a-1)=-0.402<0$ permite unión en $q$ e intervalo.

En cada intervalo hay a lo sumo once etiquetas peligrosas por etiqueta, cada una con hasta dos filas, y un posible conflicto dentro de la propia. Veinticuatro colores bastan y caben en cada intervalo completo eventualmente. Si quedasen dos encuentros de las mismas filas, (26) los habría hecho incompatibles en al menos un intervalo completo. Dejar inmóvil el resto final no rompe esto. Queda unión $\le24M/H_0+H_0=O(M/H_0)$.

Para completar las particiones, el número total de etiquetas presentes en un intervalo tiene media $O(H_0)$ y cola exponencial por independencia entre primos. Tomando un múltiplo suficientemente grande de $H_0+\log M$ y uniendo en intervalos se impone el tope a la vez que la cota de once. En el grafo de sitios que comparten distinguida, el grado es $\Delta\ll(H_0+\log M)\lceil M^{0.417}\rceil$. Al intercambiar $x$ conflictivo con $y$ se evitan la propia celda de $x$, las que contienen un vecino suyo y los vecinos de sus compañeros y de $x$. El número excluido es $\le(1+2\Delta)\lceil M^{0.417}\rceil=o(M)$. Un intercambio así quita una arista interna al menos y no añade ninguna. Se alcanza una partición sin conflictos en las celdas restantes, con las longitudes debidas. El movimiento de esas otras celdas queda libre. La nueva cota de desplazamiento solo vale para las dos distinguidas.

### Un único desplazamiento por fila, (27)–(29)

Tomé las dos alternativas en el orden de extracción sin reposición, con los sorteos independientes entre primos. Cada posición individual del par tiene probabilidad puntual $\le2/q$, también con un desplazamiento prescrito. Para la unión de ambas posiciones se puede pagar $4/q$. El límite individual no se condiciona en la otra posición. Ante un pasado fijo $W$, con $f=1_W-|W|/M$, ortogonalidad da
$$
 \mathbb E_c |Z(q,c)|^2
 =\frac{q}{M^2}\sum_c\left|\sum_{X_{qc}} f\right|^2
 =\frac1{M^2}\sum_{j=1}^{q-1}\left|\sum_x f(x)e(jx/q)\right|^2 .
$$
En $(Q,2Q]$ los puntos $j/q$ son distintos y separados en el círculo por al menos $1/(4Q^2)$. El producto de la matriz de caracteres con su adjunta tiene diagonal $M$. A cada lado las distancias ordenadas son $\ge k/(4Q^2)$, luego la suma de módulos fuera de la diagonal es $O(Q^2\log M)$ por la serie geométrica. Por simetría y $2|uv|\le |u|^2+|v|^2$ se controla la norma cuadrática, también en el orden inverso por dualidad. Esto prueba (28) con el factor adicional $\sum f^2/M\le|W|/M$ y vale para cualquier función centrada usando su propia norma.

Con $\alpha^4=\log(10+10H_0)/\log M$, los bloques pequeños tienen masa total $O(\alpha)$ por haber $O(\log M)$ bloques. En uno de $K\ge\alpha Q/\log M$ primos, salvo los últimos $\lceil\alpha K\rceil$, el próximo primo se sortea entre al menos $\alpha K$ posibilidades. Para un prefijo de decisiones fijado **por etiquetas**, $W$ solo usa los ya revelados. La suma sobre posiciones del par y desplazamientos, Markov y (28) dan
$$
 \Pr(\text{fallo}\mid\text{pasado})
 \ll H_0\alpha^{-2}\log^3 M\,(Q^{-1}+Q\log M/M)
 \le M^{-0.410+o(1)}.
$$
Iterar sobre cualquier subconjunto de pasos y sumar cuesta a lo sumo $2^KM^{-0.4\alpha K}\le\exp(-0.3\alpha^2Q)$ para tener $\ge\alpha K$ fallos. Esto usa $\alpha\log M\to\infty$. Todos los prefijos hasta $2Q$ cuestan $\exp(O(\alpha^4Q))$ porque por etiqueta hay una omisión y $2(2H_0+1)$ decisiones. La unión sobre prefijos y bloques conserva probabilidad de fallo $o(1)$.

La masa no controlada, incluidas las colas de los bloques, es $O(\alpha)+o(1)$. Si se añade la clase, la fracción libre $r$ pasa exactamente a
$$
 r(1-1/q)+Z(q,c)/q+r(1/q-|X_{qc}|/M).
$$
La suma de los errores es $o(1)$, cobrando $O(1/q)$ en los fallos. El producto difiere de $\exp(-\sum_{q\in C}1/q)$ en $o(1)$ uniformemente por $\sum1/q^2=o(1)$. Esta conclusión ya no menciona el orden y se transfiere a los pares solos. La franja completa ocupa $1-e^{-s}=7/590$ en el límite. Truncar los traslados en los extremos cuesta $O(R)$ sitios. Es legítima la intersección con el suceso favorable de §5.1. El contraste usa las mismas parejas, pero la libertad de mover individualmente los sitios en §5.1 es decisiva.

## 6. Margen condicionado y enlace con el problema

### Máscaras pequeñas, (30)–(31)

Al variar todas las palabras de (9) con $h=10^6$, el número de máscaras se acota por $\exp(O(M^{0.180}\log M))$ incluyendo nombres de etiquetas, clases, lados y orden. Se retienen solo las de tamaño $\le M/100$. La serie alternada de $\log(1+7/583)$ da $0.0119<s<0.012$. Eventualmente $0.0119M\le E\le H\le0.012M$ y $R\le10^{-6}M$. Con $|U|\le10^{-5}M$ se fijan signos tales que $A/M\le\sqrt{0.012\cdot10^{-5}}<0.000347$. En el paréntesis medio de (8), dividido por $M$, los términos de tiempo y varianza suman a lo sumo $0.000000024$. Se tiene
$$
 4(0.012001)\big(0.000000024+1.2\cdot0.000348+0.000001\big)
 <(0.0049-0.000349)^2 .
$$
Queda holgura para el redondeo de §4.5. Existe una palabra con $e_B<0.0049M$. La máscara cumple el corte de tamaño y deja menos de $0.0098M$ incidencias reales fuera. Dentro, los primos cuya clase verdadera no llega a $0.1M/q$ aportan en total a lo sumo $0.0012M$. Quedan al menos $0.0009M$ en clases previstas. Pasar de sus longitudes a recíprocos cuesta como máximo $R/M$, dejando más de $0.0008$.

En cada clase de la lista, $Z(q,c)\ge0.1-0.01(1+q/M)>0.08$ eventualmente. La versión de (28) con factor $|S|/M$ da (31). Si $|U|=o(M)$, elegir $h=l$ da una máscara $o(M)$ con $o(M)$ incidencias fuera. Con umbral $1-\epsilon$ las opciones verdaderas ausentes tienen masa recíproca $\le(o(M)+R)/(\epsilon M)$, que tiende a cero para $\epsilon$ fijo y permite diagonalizar. La suma sobre bloques de (31) es $O(M^{0.180}\log M)$, suficiente para el descarte de listas mayores que $M^{0.180+\zeta}$ por peso recíproco. A este coste, una lista de tamaño uno en cada etiqueta sigue siendo posible.

### Ofertas, (32)–(33)

Para cada sistema son fijos los grupos de masa $\le M^{-\sigma}$ y la cota puntual de inclusión es $C_0M^\lambda/q$ dados todos los demás grupos. Se requiere $\lambda<0.410$, $0.180<\sigma<0.583$, $0<\nu<\sigma$ y a lo sumo $\exp(M^\nu)$ sistemas. Fijada una máscara antes de las ofertas, la suma $Y_G$ de recíprocos cuyos menús tocan sus listas en un grupo tiene media condicional a lo sumo $b_G=C_0M^\lambda\sum_{q\in G}|\mathcal C_q|/q^2$. De (31), en diádicos,
$$
 \sum_G b_G\ll M^\lambda\sum_Q(1/Q+Q\log M/M)
 \ll M^{\lambda-a}+M^{\lambda+b-1}\log M=o(1).
$$
Como $0\le M^\sigma Y_G\le1$, la cuerda da $\mathbb E[\exp(M^\sigma Y_G)\mid\text{otros grupos}]\le\exp(2M^\sigma b_G)$. Los demás factores son medibles en ese condicionamiento. Se retira un factor por vez, aunque los grupos sean dependientes. Markov al nivel $0.0004$ deja fallo $\le\exp(-0.0002M^\sigma)$ eventualmente. El coste logarítmico de unir sistemas y máscaras es $o(M^\sigma)$. La máscara, el sistema y la selección se pueden escoger al final. Para $|U|\le10^{-5}M$ se alcanza masa prevista $\ge0.0008$, por lo que queda al menos $0.0004$ de clases no ofrecidas.

Cada par de §5.1 más todos los desplazamientos de módulo $\le M^{0.409}$ cuesta $O(M^{0.409}/q)$ en probabilidad puntual de inclusión por unión. Una traslación adicional prescrita por una palabra fija no altera la cota. Se paga un sistema por palabra, con logaritmo $\le M^{0.5}$ eventualmente y $\sigma=0.55$ para grupos unitarios. Para $\sigma=0.19$, los grupos de hasta $\lfloor M^{0.393}\rfloor$ primos tienen masa $\le M^{-0.19}$. La condición entre grupos permanece necesaria en la prueba.

### Vuelta a $[1,n]$ en §§3 y 6.3

Rehice el cobro de [B-336 §1](../../packets/umbral_filas/informe.md) sin completar ninguna etiqueta auxiliar. Para $u=0.3679$, $v=0.3682$ se tiene $1/e<u<v$ y
$$
 a(1-v)-v=0.0001394,\qquad 3/8-b(1-u)=0.002061.
$$
Para todo $n^u<p\le n^v$ y $1\le c_p\le p$, $M=1+\lfloor(n-c_p)/p\rfloor=n/p+O(1)$. Luego $F$ cae en $F_n^*=(n^v,n^{3/8}]\cap\mathbb P$ uniformemente. El mapa $c\mapsto 1+(c-c_p)p^{-1}\pmod q$ es biyectivo sobre los restos y describe el índice en $[1,M]$ contando desde uno. Fijados **antes** $p,c_p$, las ofertas de los otros grupos restringidas a $F$ son funciones de sus ofertas completas, por lo que la cota condicional se mantiene por esperanza iterada. Se usan
$$
 0.393(1-v)-0.24=0.0082974,\qquad
 0.409(1-v)-0.258=0.0004062 .
$$
Así, grupos globales de cardinal $\le n^{0.24}$ satisfacen la cota local con $\sigma=0.19$ y la tasa puntual $C_0n^{0.258}/q$ sirve para $\lambda=0.409$. El fallo por fila y origen es $\le\exp(-c'M^{0.19})$ con $c'>0$ fijo. Se pueden unir hasta $n^2$ elecciones por $M\ge n^{1-v}/2$. Este orden evita condicionar en un origen elegido a la vista de las ofertas.

Ahora, con masa global de excepciones $<0.0004$, cada fila paga más de $dM$, $d=10^{-5}$. Se cobra **una** incidencia del primo $p$ por sitio ya ocupado al recorrer en orden decreciente. Incluso si varios $q$ ocuparon el mismo sitio, basta la unión de sus índices. La cuenta total es $W=\sum_x(D_{\rm total}(x)-1)_+$, por tanto $W/n\ge d\log(v/u)-o(1)$. Para $c_*=\exp(-1-d\log(v/u)/2)$ la masa total de incidencias por sitio es $-\log c_*+o(1)$ con error uniforme de redondeos $O(\pi(n)/n)$. La proporción de huecos resulta $\ge d\log(v/u)/2-o(1)>d\log(v/u)/4$ eventualmente. El extremo inferior del corte es estricto. Una cobertura en él exigiría excepciones de masa al menos $0.0004$ en esa franja. Esto **no** excluye una cobertura libre.

Para la aplicación distinta de §3, una minoración eventual de $g_M$ por $d>0$ sin hipótesis de menús daría el mismo cálculo para toda elección. Por monotonía del conjunto de cortes que admiten cobertura se obtendría $\limsup\varepsilon_n\le \exp(-1-d\log(v/u)/2)<1/e$, sin suponer alcanzado ningún supremo. Esa minoración sigue abierta. Una traslación común entre $1$ y $n$ de clases fijas no simula (32) en (34). Tres ofertas de fuera de un grupo bastan para identificar el traslado pues $3v>1$, y sobran etiquetas ajenas por la masa de la franja. La oferta trasladada en el grupo queda determinada.

## 7. Aportación, controles y relevo

**Novedad y límites.** La propagación de B-340 §5.2 usa las ternas dirigidas antes del recorte. Con esas reglas, dos clases determinan la tercera porque los productos de primos exceden la longitud. Para $n'$ etiquetas con al menos $k$ parejas disjuntas por etiqueta, al cerrar las reglas las incógnitas se agrupan por aristas en que ya se conoce el tercer valor. Si quedan $m>4n'/k$ componentes, al menos $m/2$ tienen tamaño $\le k/2$. En un representante de cada una hay $\ge k/2$ parejas externas desconocidas. Una semilla uniforme las toca con probabilidad $\ge k/n'$ y la componente se recupera o fusiona. Cada fusión de $j\ge2$ ahorra $j-1\ge j/2$. El descenso medio es $\ge mk/(4n')$. Esto da $O((n'/k)\log(2n'))=O(M^{0.180})$ semillas al usar el mínimo por centro y luego una semilla por componente final.

B-344 §2 alcanza la misma potencia salvo factores subpolinómicos para otro objetivo. Calcula grados aproximados sin recibir la lista ni la división completa en lados. El §3 da otras clases de unión pequeña y recupera las cuotas sobre ellas. El §4 garantiza también coincidencia de las opciones originales medida como en (13), con mayor coste en general. La predicción de §6.1 es sobre los propios restos originales. La familia de §5 separa esa garantía de una determinación de los nombres en masa $s-o(1)$ en el modelo alterado. El ejemplo de B-330 §3.1 exige grado alto en las filas señaladas y deja sin esa exigencia a las visitantes. B-345 trabaja con pérdida pequeña en la banda global inferior, distinta de la unión local pequeña de B-344.

El caso de un sistema con grupos unitarios de (32) en la franja fija ya encaja en [B-163](../../packets/poisson_altos/alcance.md), pues $C_0M^\lambda/q\le\beta_M M/q^2$ con $\beta_M=C_0M^{\lambda+b-1}=o(1)$ y se puede condicionar en el pasado por torre. También (27) es compatible con esa ley, usando $\beta_M=O((1+H_0)M^{b-1})$. La prueba directa de (27) es suficiente. Para grupos grandes, la cota de inclusión dados **otros grupos** no da una cota después de ver otras etiquetas del mismo grupo. Por ejemplo, con $\lambda=0.409$ y $C_0=1$, dos primos de un grupo que usan como resto el mismo índice uniforme en $1,\ldots,\lfloor M^{0.583}\rfloor$ tienen esa dependencia. El avance de §6.2 incluye simultaneidad en muchos sistemas y grupos grandes, con margen fijo. El [anexo A](#anexo-a-contraste-adicional-del-lector) presenta una comparación que no usa la reconstrucción bidireccional.

**Primer ensayo pendiente.** Para la sugerencia final del autor sobre dos tandas sin etiquetas comunes hay que distinguir la independencia de los calendarios de la elección posterior de los restos. Si $g_M\to0$, al fijar el mismo minimizador antes de dos sorteos independientes con $h=l$ se obtendrían dos máscaras $o(M)$ que contienen casi todas las incidencias verdaderas y, por unión de errores, lo mismo para su intersección. El riesgo de una etiqueta compartida entre las tandas es a lo sumo $(JK)^2/R=o(1)$ porque $R\ge(s-o(1))M^a$ y $2\cdot0.180<a$. Probaría primero un déficit fijo para la masa de etiquetas con un resto común de alta ocupación en ambas máscaras, maximizando sobre las **dos** palabras de restos tras fijar los calendarios y los signos. El ensayo debe fallar para la construcción de §5 con una elección distinguida prefijada, pues allí se aplica el mismo argumento pese al movimiento de los sitios. Una prueba que solo emplee intersecciones únicas con las verdaderas no distinguiría este caso. La separación aritmética pendiente requiere usar los pasos exactos.

### Alcance de la lectura y huellas

Leí íntegros el informe y el verificador de B-344, el informe de B-340 y el dictamen de su lector. De los antecedentes reconstruí la poda de B-330 §2.1, el cobro de B-336 §1, la estimación y atenuación de B-203 §§2–3 y el paso por grupos de B-343 §8.2. Para comparar la novedad consulté también B-330 §§3.1, 7.1 y 7.4, la nota de B-333, B-345 §1 y B-163 §§1–5, en especial §4.1 para el anexo. Esas lecturas complementarias son parciales. Las implicaciones que se usan en B-344 se justifican arriba sin asumir resultados sobre la séptima parte en cubos.

Confronté los ficheros de autor en su revisión original, la reserva, la copia y la referencia local `main` en `06b174aab2d3ba0a21a0b798e5f66e494070f4bb` (147/15/309). Coinciden los bytes. También permanecen iguales la ficha B-344, la reserva de lectura, el relevo de productor y las fuentes de la tabla en los tres últimos puntos de comparación. Los cambios de estado de B-345, B-343, B-342 y B-346 no se usan como premisas.

| Fichero | SHA-256 |
| --- | --- |
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/ciclos_cubos/alcance.md` | `b7523ff8cdfe6c808782da74ed6c49f9cb315a5376a4d416b627c95466960495` |
| `research/packets/ciclos_cubos/informe.md` | `00f7143f57e5bd7be66e976d932cc5b372717268340cd2debc487a95b4993967` |
| `research/reviews/lectura_ciclos340/informe.md` | `d1db2c8f1ae6de9b28a325756341bfe93fd020942d06a0d46c725aad1870c295` |
| `research/packets/vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/packets/umbral_filas/alcance.md` | `da8092bc68112237c3491c71073de6ec606d1faa36501ce6d869bd79b1356d22` |
| `research/packets/umbral_filas/informe.md` | `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756` |
| `research/packets/etapas_potencia/informe.md` | `a3ee959b41bf608ec7fdc31dd999c498d0dd4a626bc795d8dffad7ffd3326aaf` |
| `research/packets/patrones_cubos/informe.md` | `4d60bfb75e7b79745148c75e7cd3a23f0258cb7c2ccea9715c677e0667608165` |
| `research/packets/poisson_altos/informe.md` | `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` |
| `research/packets/semilla_global/informe.md` | `38e0da39773461a4211e630dbd5eca7643c7b69d8d22198a8076680c8f072d02` |

### Ejecuciones y casos de frontera

Desde la raíz de la copia, con Python 3.12.14 y Git 2.56.1, ejecuté las siguientes llamadas para cada programa de la tabla.

~~~sh
python3 -B "$p"
python3 -B -O "$p"
python3 -B "$p" --self-test
python3 -B -O "$p" --self-test
~~~

Impuse por proceso un máximo de siete segundos de pared, siete de CPU y $2\,000\,000\,000$ bytes de espacio de direcciones. En las 32 ejecuciones la salida ordinaria dio `CONTROL_OK` y código 0, la adversa dio `VIOLATION:` en salida estándar y código 10. Los bytes coincidieron con y sin optimización en cada caso, sin mensajes en la salida de error. El máximo de la serie final fue menor de 2.2 s, el del control de esta lectura menor de 1.4 s y el pico de los hijos 23 700 KiB. Las dos últimas columnas son prefijos SHA-256 de la salida estándar.

| Programa | SHA-256 | Ordinaria | Adversa |
| --- | --- | --- | --- |
| `research/packets/poisson_altos/verificar.py` | `af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9` | `4daff635718e683a` | `8b0d0268b42e2221` |
| `research/packets/patrones_cubos/verificar.py` | `1bcfb2692108e235ede19bb6c2410b056d0647e3c1978cf7bf05123b6275003e` | `886914f139485b1c` | `79d6e8c2ab1259bc` |
| `research/packets/ciclos_cubos/verificar.py` | `d8d0bf170906191395a8f275c1b39ebd8f5f11ce09a9b4f2cc6fce9a9e7b8970` | `6c8958432698508f` | `a5d6f2db3dd596c0` |
| `research/packets/vecinos_fijos/verificar.py` | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` | `3441b72c94807a1e` | `1ab22e14e88b034a` |
| `research/packets/etapas_potencia/verificar.py` | `4b7c6640fc5091fca7132728fe8da68a5f5a789aec2df864da92f3eab25d1385` | `5ff2ebdd527523c6` | `44539418e00dd1fc` |
| `research/packets/ternas_bidireccionales/verificar.py` | `8c19cb61706a7c686277ca3c8b69896256fa312cfabd6f66e2c9bedcd919eef4` | `8c086814db6f12fa` | `eed7543a6bbe45ca` |
| `research/reviews/lectura_ciclos340/control.py` | `04af8ef907dc7f5c552800eba6dbe229176a0a5520333a9c22f65d554951c80e` | `9464f5a9a1b8f863` | `ff6e1dbc89bf25e5` |
| `research/reviews/lectura_ternas344/control.py` | `d34142503df404b48b6880cfd159b09a07987768dcdbc82f6f20efaee0b5bcc8` | `122567c70501c6bc` | `d0d33b410a4b7303` |

Reproduje las dos salidas del §7 de autor y los prefijos de los tres antecedentes allí tabulados. El SHA-256 completo de la salida positiva coincide con el recibo. Sus ejemplos finitos comprueban identidades y pasos, con parámetros de prueba. En particular las 24 tandas con cuatro lecturas no implementan todos los parámetros asintóticos de (9) y el cuerpo de orden 83 en $M=2^{15}$ cumple las condiciones combinatorias de ese ensayo aunque $83<M^{0.429}$. No afecta al argumento de existencia para tamaños grandes.

El [control nuevo](control.py) usa enteros y racionales, sin importar el código del productor. Estas son sus salidas.

~~~text
CONTROL_OK ((1394, 20610, 82974, 4062), '76996813/125') (1536, 56, 1322, 9, 10) (1024, '9290/2401') [(32, 13), (16, 11), (8, 20), (4, 31)] (6, '6/2401', '3') (4, 256, '959/65', '748/65', 3) ([(11048, 42720), (11048, 26585)], 107, 261) (36, 4, 103, 6) 16807 (243, 20169, 4425, 110) (206944, 912)
VIOLATION: varianza de (23) para marginales iguales 2679/130 > 787/65
~~~

* Las cuatro primeras holguras se expresan en diezmillonésimas. La siguiente es el margen cuadrático de (30) en unidades de $10^{-12}$. En $M=41$ se comprueban 1536 comparaciones con tandas de dos lecturas para (3)–(5). En el ensayo separado con (9) se usan calendarios con repeticiones, incluidas dos tandas constantes. Admitir al propio primo rompería el rango en 56 entradas. En 1322 probabilidades el redondeo numérico es efectivo.
* En $M=145$, la fila del 13 tiene diez visitantes en cuatro sitios, con multiplicidades $4,3,2,1$. Se enumeran las 1024 muestras de marcas con $\theta=2/7$. Si se elige $G=1_{\{J>0\}}$ con esas mismas marcas, el sesgo lineal esperado sin dividir por la longitud es $9290/2401$. En $M=240$ se fuerza la atenuación con errores alternantes dentro de la tolerancia. Se comprueba (17) en cuatro pasos a umbrales $32,16,8,4$.
* Para (20) se usan los $7^4$ pasos en un ejemplo de mínimo fraccional cero. Se visitan seis vértices, todos con discrepancia al menos tres. El promedio da valor $6/2401$. En $M=150$ se emplean dos cuadrados de clases de primos distintos con un sitio común de grado cuatro. En ambos emparejamientos y ambos sentidos se recuperan las mismas 16 incidencias. Se verifican (18)–(23) sobre 256 asignaciones con un grado subestimado, otro sobreestimado y un peso no constante. La elección por esperanzas condicionadas pasa de $959/65$ a $748/65$ en (23) y cambia tres opciones.
* El caso adverso de este lector acopla los ocho cambios de opción por un solo bit justo. Se mantienen **todas** las probabilidades marginales. Se dispara la violación real del tope de varianza por (21) y (22), $2679/130>787/65$. La ley de la fuente es producto y supera el control positivo.
* En $M=14331$, la franja tiene exactamente $269,271,277,281,283$ e incluye el divisor 281 de $M$. Se comprueban los 56 intervalos y el cuerpo de orden 61 dentro de sus márgenes. Con una pendiente y en un ensayo adicional con dos se hacen 11 048 cotejos de intersección por versión al completar las particiones. Frente a tres predicciones se enumeran las 32 elecciones y la mejor separación mínima es 107 de 261 incidencias. En la variante de movimiento lento se toma $H_0=25$ y se añade el primo 4091 fuera de la franja para obtener encuentros permitidos. Hay 36 parejas repetidas de presencias y cuatro encuentros finales, incluidos los del resto sin mover. El grado del grafo de sitios es 103 y se fuerzan seis intercambios al completar. Se contrasta la acumulación de errores en (27) en 16 807 decisiones con omisiones y traslados en la franja real.
* El contraste del anexo recorre 243 perfiles, 20 169 consultas y 4425 marcas. Se comprueban la transmisión en ambos sentidos, la cota de Gram y el descuento de la selección con su error de redondeo. Los 110 descartes se cuentan entre todos los perfiles. En $n=2405820$ el primo $223$ pertenece a la banda de cobro de (34). Sus dos tamaños $10788,10789$ dan los mismos primos locales $227,229,233,239$. Se cotejan 206 944 imágenes de clases y sus extremos para todos los orígenes, además de 912 comprobaciones condicionales con tres grupos dependientes antes y después de olvidar el del 241. Las ternas de índices de menú $i,j,t$ entre 0 y 11 reciben pesos $1+1_{\{i=j=t\}}$. La media del producto de las mayorantes lineales supera el producto de las medias marginales y queda dentro del producto de topes condicionales.

También ejecuté estos cotejos locales.

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_ternas344/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_ternas344/control.py
python3 -B tools/check_public.py
~~~

Sin diagnósticos de espacios. El primer cotejo devolvió cero y los dos de archivos nuevos devolvieron uno por la diferencia con el vacío. El control local dio `3060 archivos, 522 módulos, 315 lemas y objetivos, 204 investigaciones y 4 reservas. Control local OK.` con código cero. No ejecuté Lean ni cambié la fuente, el catálogo o el estado. Las pruebas asintóticas son escritas. Los controles finitos delimitan los pasos probados en los ejemplos.

## Anexo A. Contraste adicional del lector

**Propuesta independiente, pendiente de otra revisión.** Para evaluar qué parte de §6.2 requiere la recuperación bidireccional, probé una vía por perfiles parciales. Conserva todas las hipótesis de (32), incluidos los grupos, $\lambda<0.410$, $0.180<\sigma<0.583$, $0<\nu<\sigma$ y hasta $\exp(M^\nu)$ sistemas. El argumento da, con probabilidad tendente a uno y simultáneamente para cualquier sistema, cualquier $C\subseteq F$ y una clase ofrecida por etiqueta de $C$,
$$
 \frac{|U_C|}{M}\ \ge\ s_C-\frac{s_C^2}{2}-o(1),
 \qquad s_C=\sum_{q\in C}1/q .                                      \tag{A1}
$$
La idea es tomar una subfamilia que crece mientras el coste de sus cruces con la fila nueva no supere la media más una tolerancia. Esto acota de antemano el segundo momento en **los perfiles que se consultan**. Basta un solo umbral para acotar la masa que queda fuera. La prueba adapta la muestra de [B-163 §4.1](../../packets/poisson_altos/informe.md) y el argumento por grupos de [B-343 §8.2](../../packets/patrones_cubos/informe.md).

### A.1. Listas que se fijan antes de conocer las ofertas

Fijo $0<\epsilon<1$ y $\delta=\epsilon/16$. Para todo perfil $A$ de una clase **libre** por primo de un subconjunto cualquiera de $F$, sean $D_A$ su grado, $\mu_A=M^{-1}\sum_xD_A(x)$ y
$$
 y_{qc}=\frac qM\sum_{x\in X_{qc}} D_{A\setminus\{q\}}(x).
$$
Limito los perfiles a $M^{-1}\sum_xD_A^2\le1$. En particular $\mu_A\le1$. Para muestrear $y_{qc}$ se sortea $p$ uniforme en $F$ con reposición. Se registra un vacío si $p$ está ausente o su nombre y resto si está en $A$. La observación vale cero en el vacío o en $p=q$. En otro caso es $Rq/M$ multiplicado por el tamaño de la intersección. Tiene media $y_{qc}$ y está en $[0,L_*]$, $L_*=\max(1,RM^{b-1})$. El primo propio se omite para garantizar ese rango.

Hay una palabra de $K=\lceil 40 L_* \delta^{-2}\log(2M)\rceil$ lecturas cuya media empírica satisface
$$
 |\widehat y_{qc}-y_{qc}|\le\delta(1+y_{qc})\quad\text{para todos los }q,c. \tag{A2}
$$
En efecto, para una observación $V$ de media $y$, por la cuerda en $[0,L_*]$,
$\mathbb E\exp(t(V-y)/L_*)\le\exp(yt^2/L_*)$ si $|t|\le1/2$, usando $e^t-1-t\le t^2$. Tomando $t=\pm\delta/2$, la probabilidad de fallo por entrada es $\le2\exp(-K\delta^2/(2L_*))$. Se suma sobre a lo sumo $M^2$ entradas. Se incluye en el registro $\mu_0=\delta\lfloor\mu_A/\delta\rfloor$. Se conservan los registros que tienen alguna realización con ese nivel de media, el tope de segundo momento y (A2). El conjunto de registros es determinista, sin usar menús. El logaritmo de su tamaño es $O_\epsilon(M^{0.180}\log M)$ por $R\ll M^b/\log M$.

Para un registro marco en $q$ las clases con $\widehat y_{qc}>\mu_0+\epsilon/2$. En **cualquier** realización válida de ese registro se tiene
$$
 y_{qc}>\mu_A+\epsilon
 \quad\Longrightarrow\quad c\text{ marcada}
 \quad\Longrightarrow\quad y_{qc}>\mu_A+\epsilon/4 .                \tag{A3}
$$
Para la ida basta $(1-\delta)(\mu_A+\epsilon)-\delta>\mu_0+\epsilon/2$. Para la vuelta $(1+\delta)(\mu_A+\epsilon/4)+\delta<\mu_0+\epsilon/2$ porque $\mu_A-\mu_0<\delta$ y $\mu_A\le1$. Restituir la etiqueta $q$ solo puede aumentar el grado. Por tanto, en una clase marcada
$$
 \frac qM\sum_{x\in X_{qc}}(D_A(x)-\mu_A)>\epsilon/4-q/M>\epsilon/8
$$
eventualmente, uniformemente en el perfil. La prueba de (28) para $f=D_A-\mu_A$ con $\sum f^2\le M$ acota la suma de las longitudes de las listas divididas por $q$ en cada bloque por $O_\epsilon(1+Q^2\log M/M)$. Basta una realización del registro para probar esta cota.

Se puede aplicar (32) a estas listas fijas. Como en §6 de esta revisión, la suma de las cotas condicionales de masa por grupo es $O_\epsilon(M^{\lambda-a}+M^{\lambda+b-1}\log M)=o(1)$. La probabilidad de que los menús toquen las listas en masa $\ge\epsilon$ es a lo sumo $\exp(-\epsilon M^\sigma/2)$ para $M$ grande. El coste logarítmico de unir todos los registros y sistemas es $o_\epsilon(M^\sigma)$. Por (A3) queda probado simultáneamente para **todo** perfil permitido $A$ que los primos con alguna clase ofrecida de $y_{qc}>\mu_A+\epsilon$ tienen masa recíproca $<\epsilon$. El perfil puede ahora depender de las ofertas.

### A.2. Selección de una subfamilia

Tras ver los menús se fija $C$ con sus clases elegidas. Desde el vacío se añade a $A$ cualquier $q\in C\setminus A$ con $y_{q c_q}\le\mu_A+\epsilon$, manteniendo su clase elegida. En cada adición el segundo momento medio aumenta en
$$
 |X_{qc_q}|/M+2y_{qc_q}/q
 \le (1+2\mu_A+2\epsilon)/q+1/M .
$$
Como $\mu_A\le H/M\le0.012$ eventualmente, el segundo momento en cualquier prefijo es $\le(1+0.024+2\epsilon)\cdot0.012+R/M<1$. La propiedad simultánea de A.1 se puede usar al detenerse. Todas las etiquetas de $C\setminus A$ tienen un valor demasiado grande, así que $s_C-s_A<\epsilon$.

En cada paso la fracción cubierta aumenta al menos en
$$
 |X_{q c_q}|/M-y_{q c_q}/q
 \ge (1-s_{\rm previo}-\epsilon)/q-O\big(1/M+R/(Mq)\big)
$$
por contar los cruces con multiplicidad como cota superior de lo ya ocupado. Aquí $s_{\rm previo}$ es la masa de los primos de $A$ antes de añadir $q$ y $|\mu_A-s_{\rm previo}|\le R/M$. Al sumar se usa
$\sum s_{\rm previo}/q=(s_A^2-\sum_{q\in A}q^{-2})/2$.
Se llega a
$$
 |U_C|/M\ge |U_A|/M\ge s_A-s_A^2/2-\epsilon s_A-o(1)
 \ge s_C-s_C^2/2-2\epsilon-o(1).
$$
El último paso usa $0\le s_A\le s_C<1$. Tomar $\epsilon$ arbitrariamente pequeño da (A1) en probabilidad. Para cada tolerancia fija se conserva fallo exponencial en $M^\sigma$ tras la unión sobre registros y sistemas.

En particular, bajo las hipótesis de §6.3 con excepciones de masa $<0.0004$, la parte ofrecida de cada franja local tiene masa $\ge0.0119-0.0004=0.0115$ eventualmente. Como $0.0115-0.0115^2/2=0.011433875$, basta una tolerancia fija pequeña para usar $d=0.0114$ en el mismo argumento por filas, incluida la unión sobre $p,c_p$. El corte correspondiente sería $\exp(-1-0.0114\log(v/u)/2)$, **todavía sujeto a los menús de (34)** y al límite de excepciones. (A1) no identifica clases ni demuestra una ley de Poisson para grupos. Tampoco ofrece una cota para las asignaciones libres. Este anexo no interviene en la validación del resultado de autor.
