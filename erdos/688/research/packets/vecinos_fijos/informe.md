# B-330 · Compañeros de dos filas y realización simultánea de ternas

Codex, producción matemática `vecinos_fijos`, lote 220, 27 de diciembre de 2026 UTC. Base de selección `f5548431e6b74f8ae929bb0e056dbff785f78280`, copia `314d3927bac8ea333e4d12bb9b9debf5a71db90f`, rama `r20/vecinos_fijos`, versiones 133/14/270. Prueba escrita de autor, pendiente de revisión independiente.

**Resultado y límite.** Obtengo la expansión de sumas desde **ambas** filas de partida con una misma lista de compañeros, al tamaño que garantiza el recuento de caminos de longitud dos. La cota cúbica de [B-324 §6](../descuento_general/informe.md) pedía demasiados compañeros para ese recuento. La sustituyo por un sexto momento en un módulo fijo, usando los sitios de cruce.

Hay una obstrucción al paso siguiente. Se pueden elegir clases en el intervalo de enteros para que $M^{0.16}$ filas señaladas, salvo redondeo, tengan grado creciente en casi todos sus sitios. **Cada** par tiene más compañeros comunes que el umbral de expansión, incluso exigiendo que los sitios se usen una sola vez en cada lado del par. Es posible imponerlo a la vez en distintas filas del #688 con las mismas clases. La construcción hace que casi todos los visitantes toquen exactamente tres de las filas señaladas, y escapa también a los presupuestos de B-324. La unión de las clases construidas tiene la densidad límite de la elección aleatoria independiente. El grado alto deja de cumplirse en la mayor parte de la masa visitante. No se resuelve si puede haber una unión de densidad decreciente ni se mejora aquí la cota general $1/e$.

El §7 reduce la meta a un tope de pérdida en muestras de orden $M^{0.165}/\log M$ primos, con el máximo sobre todas sus clases **después** del muestreo. Basta que las elecciones de rangos sean independientes de tres en tres. Un segundo contraste en (25) solo pide independencia de dos en dos y deja optimizar por separado cada fila exterior a la muestra. Doy la constante que produciría ese tope y un ejemplo con una elección por bloque que impide exigirlo para todas las muestras.

**Pregunta y falsación.** Busqué una franja admisible en la que toda unión cueste una proporción fija. El primer ensayo fue fijar dos de las filas que sobreviven al borrado del [dictamen de B-324 §3](../../reviews/lectura_descuento324/informe.md). Para dos sitios distintos la diferencia determina a lo sumo un primo visitante. Intenté deducir de esto un límite al número de compañeros con sitios disjuntos y contrastarlo con la expansión de sus sumas. La prueba adversa debe respetar una clase completa por primo y evitar que el número grande se deba a un solo centro de cruce. El criterio de parada era obtener el margen, eliminar una premisa necesaria o aislar con una construcción el primer paso que falla. En §§3–6 se distingue la exigencia sobre muchas filas fijadas de la exigencia recursiva sobre las supervivientes.

## 1. El descuento y las escalas

Fijo
$$
 a=0.5821,\qquad b=0.5825,\qquad
 I=[1,M]\cap\mathbb Z,\qquad \mathcal P=\{p\text{ primo}: M^a<p\le M^b\}.
$$
Aquí y en las potencias siguientes los decimales son racionales exactos. Tomo $M$ entero tendiendo a infinito. Elijo $z_p\bmod p$ arbitrarias, y llamo $X_p$ a sus clases en $I$, $U$ a la unión y $D(x)$ al número de aciertos. Escribo $s=\log(b/a)$. Para toda franja fija $0<u<v\le1$ uso
$$
 \sum_{p\le x}\frac{\log p}p=\log x+O(1),\qquad
 \sum_{n^u<p\le n^v}\frac1p=\log(v/u)+O_u(1/\log n).                 \tag{1}
$$
En efecto, $\prod_{j<p\le2j}p\le\binom{2j}{j}\le4^j$ implica $\sum_{p\le x}\log p\ll x$ por escalas diádicas, y $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En la factorización de $\lfloor x\rfloor!$ se pierde $O(x)$ al quitar los suelos de las primeras potencias y otro tanto al suprimir las potencias superiores por convergencia de $\sum_{k\ge2}\log k/(k(k-1))$. Comparar con la integral de $\log t$ y sumar por partes da (1). Admitir factores constantes en ambos extremos de una franja cambia la suma en $O(1/\log n)$.

En el #688, en $[1,n]$ y con una clase por primo $n^t<p\le n$, recorro los primos en orden decreciente. Uso peso uno en el criterio de [David Balsa y Juan Beltran](../../prior_work/parciales-27.md) y la asignación al primer primo de [B-308 §3](../testigos_once/informe.md) con el orden indicado. Descuento de cada fila los sitios alcanzados por los anteriores. La suma de los descuentos es $W=\sum_x(D_{\rm total}(x)-1)_+$. Si el primer sitio de $p$ es $r_p\in[1,p]$, los índices $i$ de $r_p+(i-1)p$ recorren $[1,M_p]$, $M_p=n/p+O(1)$. Un primo anterior $q$ de clase $a_q$ quita exactamente los índices
$$
 i\equiv 1+(a_q-r_p)p^{-1}\pmod q.
$$
Para $1/e<c<d<a/(1+a)$, por ejemplo $c=0.367885$, $d=0.36791$, se tiene $M_p^a>n^d$ uniformemente si $n^c<p\le n^d$ y $n$ es grande. Las desigualdades estrictas se verifican incluso con la suma de $1/j!$ hasta $j=9$ como cota inferior de $e$. Si $f(M)=\min |U|/M$, entonces en todo corte $t<1/e$ fijo o tendente a $1/e$,
$$
 \frac Wn\ge \sum_{n^c<p\le n^d}\frac{f(M_p)}p-O(n^{d-1}).             \tag{2}
$$
Es el paso de B-324 (2). Si $\liminf f\ge\delta>0$, escribiendo $\omega=\delta\log(d/c)$, la proporción de huecos sería al menos $1+\log t+\omega-o(1)$ por (1) y el error total $\le\pi(n)$ de los extremos. Para $\exp(-1-\omega)<t<1/e$ fijo sería positiva. Cualquier cobertura en un corte mayor se extendería a este y el supremo estricto cumpliría $\limsup\varepsilon_n\le\exp(-1-\omega)$. También bastaría excluir todas las sucesiones de casi coberturas con $t\to1/e$ y $o(n)$ huecos, pues una sucesión de supremos tendiendo a $1/e$ permitiría cortes con cobertura tendiendo al mismo número. En una casi cobertura así se tiene $W=o(n)$, y en (2) se pueden usar las uniones reales de índices. Las deducciones de una mejora siguen siendo condicionales.

## 2. Expansión con los compañeros comunes

### 2.1. La cantidad garantizada

Supongo $|U|=o(M)$. Sea $T$ entero tendiendo a infinito con $\rho=(T+1)|U|/M\to0$. Borro una fila mientras más de una fracción $\sqrt\rho$ de sus sitios tengan grado actual $\le T$. Cada sitio solo puede justificar $T$ borrados. Se pierden a lo sumo $\sqrt\rho M$ incidencias, que por redondeo corresponden a masa recíproca $o(1)$. Entre las filas restantes pongo $Z_p=\{x\in X_p:D_{\rm restante}(x)>T\}$. Se tiene $|Z_p|=(1-o(1))M/p$ uniformemente. En cada sitio con grado restante mayor que $T$ ordeno cíclicamente las etiquetas restantes y trazo flechas de cada una a las $T$ siguientes. Como $p q>M$ para primos distintos, una misma flecha $p\to q$ no se repite en dos sitios.

Para $p,r$ restantes y distintos tomo los $q$ que reciben $p\to q$ y $r\to q$ en **sitios distintos**. Sea $J_{pr}$ su número. En cada $p$,
$$
 \sum_{r\ne p} J_{pr}
   =\sum_{q:p\to q} T(|Z_q|-1)
   \ge (1-o(1))T^2 |Z_p| M^{1-b}.                                    \tag{3}
$$
En efecto el sitio de la flecha que parte de $p$ es el único de $X_q$ donde puede reaparecer $p$. El lado derecho de (3) es al menos $(1-o(1))T^2 M^{2-2b}$. Los $r$ con $J_{pr}<M^{0.2523}$ cuestan juntos a lo sumo $M^{b+0.2523}=M^{0.8348}$, frente a $2-2b=0.835$. Puesto que $J_{pr}\le T |Z_p|$, para cada $p$ hay al menos $(1-o(1))T M^{1-b}$ terminaciones $r$ que superan o igualan el umbral. Esta cota es por número de terminaciones. No se deduce una masa recíproca fija de ellas.

### 2.2. Distribución desde una de las dos filas

Fijo ahora $p$ cualquiera y $J\ge M^{0.2523}$ primos distintos $q\ne p$ de la franja, con una clase por primo que corta $X_p$. Ya no supongo pequeña la unión. Pongo $d_0=\lfloor M^{0.0002}\rfloor$, $h=\lfloor M^{0.4171}\rfloor$ y divido $I$ en $d_0$ intervalos $H_j=((j-1)M/d_0,jM/d_0]$ de enteros. Para cualesquiera conjuntos $B_j$ de residuos módulo $p$ obtengo
$$
 \frac1J\sum_q\frac1{|X_q|}\sum_j
      \#\{y\in X_q\cap H_j:y\bmod p\in B_j\}
    =\frac1{d_0}\sum_j\frac{|B_j|}p+O(M^{-0.0002}).                   \tag{4}
$$
El mismo argumento sirve con factores constantes en los extremos de la franja y en el umbral de $J$.

**Sexto momento.** Trabajo con los caracteres multiplicativos de $\mathbb F_p^\times$, extendidos por cero en el origen. Para un intervalo de $h$ enteros cualesquiera $L$,
$$
 \frac1{p-1}\sum_{\chi\ne1}\left|\sum_{t\in L}\chi(t)\right|^6
          \le h^3 M^{o(1)} .                                         \tag{5}
$$
Es esencial que $p^2\le h^3$ para $M$ grande. Doy la prueba. Uso la ortogonalidad de caracteres de un grupo abeliano finito, que también se obtiene diagonalizando a la vez las traslaciones unitarias. Cada vector propio común es proporcional a un carácter, por evaluación en la identidad. Con $e_p(x)=\exp(2\pi\mathrm i x/p)$, la transformada aditiva de $\chi\ne1$ vale cero en frecuencia cero y en $u\ne0$ es la de frecuencia uno multiplicada por $\overline{\chi(u)}$. Su módulo allí es $\sqrt p$ por Parseval. Por inversión, el intervalo da, salvo fase, $p^{-1/2}$ veces la suma de $\overline{\chi(u)}$ con coeficientes de módulo $\ll\min(h,p/|u|)$ por la serie geométrica, usando representantes centrados.

Para $D\le |u|<2D$ la media de sextas potencias de la suma de caracteres sin el factor $p^{-1/2}$ se acota por
$$
 M^{o(1)}\min(h,p/D)^6 D^3(1+D^3/p).
$$
En efecto se amplía a todos los caracteres y se cuentan productos de tres enteros congruentes a otros tres. Cada producto no nulo, de módulo $O(D^3)$, tiene $M^{o(1)}$ representaciones. Basta la cota del divisor de orden tres, pues $\binom{l+2}2\le 3^l$ se absorbe en $\ell^{\epsilon l}$ en primos grandes y con una constante en los otros. Se pagan aparte los signos. Por producto hay $O(1+D^3/p)$ valores congruentes. Dividiendo por $p^3$, el término con $D^3$ cuesta a lo sumo $h^3$ salvo el factor subpolinómico, separando en $p/h$, y el de $D^6$ a lo sumo $p^2$. La suma de los $O(\log M)$ bloques por la desigualdad triangular en norma seis da (5).

**Aplicación de (5).** En $X_q$ escribo $y=x_q+t q$ desde su cruce con $X_p$. En particular $y\equiv z_p+t q\bmod p$ sin un desplazamiento libre por $q$. Para cualquier función $f$ de media cero en las unidades y módulo $\le1$, y $C=1+M^b/p$, se tiene
$$
 \frac1{Jh}\sum_q\left|\sum_{t\in L,\ t\ne0\bmod p} f(tq)\right|
 \ll M^{o(1)}\sqrt{p/h}\,(C/J)^{1/3}\le M^{-0.0014+o(1)} .            \tag{6}
$$
En efecto se introducen signos de módulo a lo sumo uno por $q$ para quitar el valor absoluto. Sea $A$ su suma por resto $q\bmod p$ y $V$ la cuenta de $L$ en las unidades. Entonces $\|A\|_1\le J$, $\|A\|_2^2\le CJ$ con sumas sin normalizar. La media de $|\widehat A|^3$ es a lo sumo $CJ^2$ por Parseval y $\|\widehat A\|_\infty\le J$. La norma cuadrática de la convolución multiplicativa $A*V$ sin su componente constante es a lo sumo
$$
 (CJ^2)^{1/3}h^{1/2}M^{o(1)}
$$
por Hölder en la media de $|\widehat A|^2|\widehat V|^2$ y (5). Cauchy con $f$ cuesta $\sqrt p$. Para la potencia en (6) uso $p^{1/2} C^{1/3}\ll M^{b/2}$.

Para cada $j$ tomo como $f$ la marca $1_{B_j}(z_p+\cdot)$ centrada en las unidades. Reponer el residuo cero y la media de todo el cuerpo cuesta $O(1+h/p)$ por intervalo de $h$ términos. Divido los enteros $|t|\le 2M^{1-a}$ en bloques de esa longitud, con malla fija. Si varía el extremo inferior de la franja por un factor constante, ajusto el 2 a una constante suficiente. En cada $X_q\cap H_j$ se usan solo los bloques completos contenidos en su recorrido de $t$ y se pierden $O(h)$ extremos. En (6) se admiten pesos cero, así que los bloques completos pueden variar con $q$. Hay $O(M^{1-a}/h)$ bloques posibles. Tras normalizar por $|X_q|\gg M^{1-b}$ y sumar en $j$, el coste de (6) es
$$
 O\big(d_0 M^{b-a-0.0014+o(1)}\big)=O(M^{-0.0008+o(1)}).
$$
El de los extremos es $O(d_0 h M^{b-1})=O(M^{-0.0002})$ y el de la media y el cero es menor. La proporción de $X_q$ en cada $H_j$ es $1/d_0+O(M^{b-1})$. Esto prueba (4).

### 2.3. Las dos expansiones

Sean $p,r$ fijos y $J\ge M^{0.2523}$ compañeros que encuentran a ambos. Se admite cualquier sublista que respete esta cantidad. En las mismas clases elijo cualesquiera $Y_q\subseteq X_q$, $Z_p\subseteq X_p$, $Z_r\subseteq X_r$ y pongo $\alpha=J^{-1}\sum_q |Y_q|/|X_q|$, $\beta_v=1-|Z_v|/|X_v|$ para $v=p,r$. Para todo entero $k$ con $1\le |k|\le M^{0.0001}$,
$$
 \frac{|\bigcup_q(kY_q+Z_v)|}{(1+|k|)M}
       \ge \alpha-2\beta_v-O(M^{-0.0001})\qquad(v=p,r).               \tag{7}
$$
Para reconstruir el paso de (4) a (7), en cada $H_j$ uso los residuos alcanzados por los $Y_q$ módulo $v$. Si $V_c$ es la fracción de intervalos alcanzados en el residuo $c$, (4) implica $\sum V_c\ge v(\alpha-O(M^{-0.0002}))$. En cada $c$ activo elijo un representante $y$ de cada intervalo alcanzado. La unión de $ky+[1,M]$ contiene la suma de los intervalos reales alcanzados multiplicados por $k$ con $[1+\delta,M-\delta]$, $\delta=|k|M/d_0$. Tiene longitud al menos $|k| M V_c+M-1-2\delta$, pues sumar un intervalo no vacío a un conjunto finito de intervalos no vacío añade al menos su longitud por el extremo derecho. Los enteros de clase $kc+z_v$ en esa unión vienen de $ky+X_v$ y son al menos la longitud dividida por $v$ menos $d_0$. Los residuos de salida son distintos.

Una subfamilia mínima para la misma unión en $c$ tiene a lo sumo $2(1+|k|)$ intervalos. Ningún punto pertenece a tres, pues entre tres de igual longitud con un punto común sobraría el intermedio. Se puede por tanto descontar $X_v\setminus Z_v$ perdiendo a lo sumo $2(1+|k|)\beta_v |X_v|$ por $c$. Usando que el número de residuos activos está entre $\sum V_c$ y $v$ queda (7). Se pueden quitar de $Y_q$ los dos sitios propios de cruce. También se puede excluir en el segundo sumando, para cada visitante por separado, el cruce propio de ese visitante con la fila $v$. En la subfamilia mínima se pierde a lo sumo un término adicional por intervalo retenido, con coste normalizado $O(M^{b-1})$ en total.

En (3) se puede tomar para $Y_q$ la parte de grado restante $>T$. Así (7) da densidad uno en ambas sumas normalizadas. La conclusión es simultánea para las dos proyecciones por separado. De (4) no se deduce independencia de los residuos módulo $p$ y $r$. El umbral de [B-324 (18)](../descuento_general/informe.md) era mayor que $M^{4b-2}=M^{0.33}$ y (3) por sí sola no lo garantiza. Aquí se trabaja en una fila con dos direcciones fijadas y se conserva la fracción $\alpha$ de los primeros términos. La elección de un único representante arbitrario por bloque de [B-260 (18)](../segmentos_crt/informe.md) tiene otras hipótesis.

## 3. Qué no se puede descartar con dos filas fijas

Para $x\in X_p$, $y\in X_r$, $x\ne y$, un visitante que encuentra ambas allí debe dividir $x-y$. Hay a lo sumo uno. Pero **cada visitante tiene muchas clases posibles antes de fijar la suya**. Incluso con tres filas siguen quedando muchas. Doy una realización en el intervalo que incluye como caso particular el problema libre de $I$.

### 3.1. Enunciado de la construcción

Pongo $\sigma=0.5820$ y tomo enteros $n\asymp M^{1+\sigma}$ y un conjunto no vacío de primos $P\asymp M^\sigma$, a los que llamo anclajes. Supongo que toda clase de cada $P$ en $[1,n]$ tiene longitud entre $c_0 M$ y $M$, con $0<c_0\le1$ fijo. Elijo de antemano y arbitrariamente una clase $L_P$ por anclaje. Valen las dos situaciones siguientes.

* Para un solo $P$ se puede tomar $n=PM$, $c_0=1$. Al indexar $L_P$ se recupera exactamente $I$.
* Para muchos anclajes sirven $n=\lfloor M^{1+\sigma}\rfloor$, $M^\sigma<P\le C M^\sigma$, $c_0=1/(2C)$, con $C$ fijo suficientemente grande. Hay $\gg M^\sigma/\log M$ primos disponibles por diferencia de las primeras sumas de (1) tomando $\log C$ mayor que dos veces la cota del error más uno. Esto justifica también la elección de un solo $P$.

Todos los anclajes caen en $(n^c,n^d]$ para $M$ grande, pues $1/e<c<\sigma/(1+\sigma)<d$, como se comprueba con la misma suma finita de §1. Sea
$$
 \mathcal V=\{q\text{ primo}: M^a<q\le(c_0 M)^b\},\qquad
 l=\lfloor M^{0.16}\rfloor .
$$
Se prescribe arbitrariamente una lista $P_1,\ldots,P_l$ de anclajes, **con repeticiones permitidas**. Hay $l$ primos distintos $p_i\in\mathcal V$ y una clase $L_q$ por cada $q\in\mathcal V$ en $[1,n]$ con las propiedades siguientes. Las filas señaladas son
$$
 Y_i=L_{P_i}\cap L_{p_i},\qquad N_i=|Y_i|=\frac{m_i}{p_i}+O(1),\qquad
 m_i=|L_{P_i}|.
$$
En este apartado $Y_i$ designa la progresión completa, de paso $d_i=P_i p_i$. Llamo visitantes a los $q\in\mathcal V$ distintos de los $p_i$. Su clase puede cortar a cada $Y_i$ a lo sumo una vez, por $q>N_i$ para $M$ grande.

1. Cada visitante toca exactamente tres filas señaladas, en tres sitios distintos, o no toca ninguna. Los de la segunda clase tienen masa $\sum 1/q=o(1)$. **Cada** terna de filas recibe $\gg M^{0.1021}$ visitantes.
2. En **cada** fila señalada, salvo una fracción $o(1)$ de sus sitios, cada sitio tiene al menos $M^{0.0025}$ etiquetas visitantes. Todos los errores son uniformes en el índice de la fila.
3. En **cada** par $i,j$ hay $\gg M^{0.2621}$ visitantes comunes. Ningún sitio de un lado aparece en más de cinco de esos cruces comunes. En particular se pueden conservar $\gg M^{0.2621}$ con los sitios de cada lado distintos entre sí. Si $P_i=P_j$, las dos filas en los índices del anclaje cumplen (7) con esta lista y con toda sublista del tamaño exigido. En los índices de un solo anclaje se conserva además la unicidad del visitante a partir de dos sitios distintos.
4. Si $V=\bigcup_{q\in\mathcal V} L_q$, para **toda** clase $B$ de todo anclaje, elegida o no,
$$
             |V\cap B|/|B|=1-e^{-s}+o(1).                            \tag{8}
$$
También se cumple en $[1,n]$ entero. Se puede usar en $B$ toda la franja de $|B|$ en lugar de $\mathcal V$ por estar la diferencia de masa en $O(1/\log M)$ y el redondeo en $O(M^{b-1})$. En cada $B$ la masa explicable por las listas de B-324 §§2, 7 y 8 con los presupuestos allí fijados es $o(1)$ para cada elección previa de las constantes admisibles.

Para un solo anclaje se obtiene una asignación de **una clase por primo de $\mathcal P$** en $I$, con todas estas propiedades. Para varios, las clases son simultáneas en $[1,n]$ y los demás primos disponibles del #688 pueden recibir clases arbitrarias. No afirmo que se pueda fijar de antemano el valor de los $p_i$ ni que haya densidad positiva de etiquetas señaladas. De hecho su masa recíproca es $o(1)$.

### 3.2. La escala del contraejemplo

El promedio elemental de (3) sugiere un posible tope de orden $M^{2-3b}$, salvo las pérdidas por las escalas. Aquí se supera incluso $M^{2-3a}=M^{0.2537}$ con una potencia de margen en **todos los pares señalados y con inyectividad en ambos lados**. Si solo se exige alto grado en las señaladas y se limita a tres el número de ellas tocadas por visitante, necesariamente
$$
 (\#\text{señaladas})\cdot(\text{grado exigido})\ll M^{2b-1}=M^{0.165}
$$
por contar las incidencias, cuando se exige el grado en al menos la mitad de cada una. En el ejemplo el producto alcanza el orden $M^{0.1625}$. Así se distingue cuantitativamente el problema de filas fijadas del de imponer la misma exigencia a toda una familia retenida.

## 4. Número de clases disponibles para una terna

Sea $A$ una lista de $k=2,3$ o $4$ índices distintos. Por ahora los $p_i$ son distintos y sus clases arbitrarias. Para $q$ distinto de los $p_i$ de la lista, sea $F_{A,q}$ el número de residuos módulo $q$ que cortan todos los $Y_i$ de la lista. Pongo $G_{A,q}=\prod_{i\in A}N_i/q^{k-1}$. Entonces
$$
 \boxed{\quad \sum_q |F_{A,q}-G_{A,q}|\ll M^b\log^k(2M).\quad}         \tag{9}
$$
Aquí y en adelante se suma en $\mathcal V$ con las exclusiones correspondientes. La estimación sigue valiendo si se exigen sitios de cruce distintos. Al retirar una coincidencia de dos filas se pierde a lo sumo un residuo por pareja y $q$. En efecto dos $Y_i$ distintas tienen a lo sumo un sitio común, porque el mínimo común múltiplo de sus pasos es al menos $P_i p_i p_j>n$.

**Prueba.** Los $N_i$ sitios de cada fila tienen residuos distintos módulo $q$. Despliego sus indicadores de residuos en caracteres aditivos y sumo el producto en el residuo de visita. Cambiando cada frecuencia por su producto $u_i$ con $d_i\bmod q$ quedan tuplas de representantes centrados sujetas a
$$
       q\mid B(\mathbf u),\qquad
       B(\mathbf u)=\sum_{i\in A}u_i\prod_{j\in A\setminus\{i\}}d_j.    \tag{10}
$$
El término sin frecuencias no nulas es $G_{A,q}$. Por la suma geométrica, cada término restante tiene módulo a lo sumo
$$
 q^{1-k}\prod_i H_{i,q}(u_i),\qquad
 H_{i,q}(0)=N_i,\qquad H_{i,q}(u)=\min(N_i,q/|u|)\quad(u\ne0).
$$
Si $B(\mathbf u)\ne0$, tiene altura polinómica en $M$ y por ello $O(1)$ divisores primos de la franja. En cada bloque $Q<q\le 2Q$ se puede usar $Q^{1-k}$ y extender los $u_i$ a $[-Q,Q]$ con $2Q$ en las cotas de los factores. Las sumas de cada factor son $O(Q\log(2Q))$. El bloque cuesta $O(Q\log^k(2Q))$ y se suman los bloques diádicos geométricamente.

Si $B(\mathbf u)=0$ en los enteros y la tupla no es nula, entonces $p_i\mid u_i$ para cada $i$, reduciendo (10) módulo $p_i$. Los $p_i$ son distintos entre sí y de **todos** los $P_j$, aunque los $P_j$ coincidan. Para los múltiplos no nulos de $p_i$ la suma del factor es $O(M^{b-a}\log(2M))$. Hay al menos uno de esos factores y los restantes se acotan tras sumar por $O(M^{1-a})$ cada uno. El coste por $q$ es
$$
 O\big(M^{b-a+(k-1)(1-2a)}\log(2M)\big)=o(1).
$$
Esto prueba (9), sin necesitar que los productos de paso sean coprimos dos a dos.

Para una terna $A$ se tiene
$$
   M^{0.0875}\ll G_{A,q}\ll M^{0.0895},\qquad
   M^{0.6700}\ll\sum_q G_{A,q}\ll M^{0.6716}.                        \tag{11}
$$
Se usa $\sum_q1/q=s+o(1)$ y se pueden quitar los $l$ primos señalados. Así, incluso para fases arbitrarias, casi todo visitante en masa recíproca admite muchas clases para una terna prefijada. Para cuatro, $G_{A,q}\ll M^{4-7a}=M^{-0.0747}$ y el error de (9) ya no da eso. De hecho para clases independientes uniformes en los cuatro $p_i$, fijado un residuo de $q$, la probabilidad de tocar la fila $i$ es $\ll M^{1-2a}$ por la longitud de su intersección con el anclaje antes de imponer $p_i$. Por unión en $q$ residuos, la probabilidad de que exista alguno que toque las cuatro es $\ll M^{b+4(1-2a)}=o(1)$. Esto discrimina la extensión de la disponibilidad uniforme a cuatro.

### 4.1. Evitar todas las filas no pedidas

Elijo ahora los restos en los $p_i$ independientemente y uniformemente. Las cotas de este apartado y de §5 son uniformes para cualesquiera primos señalados distintos. Para una terna $A$ y un visitante $q$, sea $C_{A,q}$ la cuenta de residuos que tocan las tres filas en sitios distintos y no tocan ninguna otra señalada. Con probabilidad $1-o(1)$, para **todas** las ternas,
$$
          \sum_{q\ \mathrm{visitante}}|C_{A,q}-G_{A,q}|
                     \ll M^{0.6680}.                                 \tag{12}
$$
En efecto, condicionalmente a las tres clases, por cada $j\notin A$ cuento en $R_j$ los residuos candidatos de todas las $q$ que también tocan $Y_j$. Se tiene
$$
 0\le R_j\le\sum_q F_{A\cup\{j\},q}\ll M^b\log^4(2M),\qquad
 \sum_{j\notin A}\mathbb E R_j\ll l M^{1-2a} M^{0.6716}=O(M^{0.6674}).
$$
La primera usa (9) para cuatro. La segunda usa el coste por residuo de imponer una nueva etiqueta y (9)–(11) para tres. Los $R_j$ son independientes al fijar las tres clases. Si $0\le R_j\le B_0$ independientes, $\mathbb E\exp(\sum R_j/B_0)\le\exp((e-1)\sum\mathbb E R_j/B_0)$ por la cuerda de la exponencial. Aquí $B_0\ll M^b\log^4(2M)$ y $0.6680>b$. Por Markov la probabilidad de superar $M^{0.6680}$ decrece más deprisa que cualquier potencia. La unión sobre menos de $M^{0.48}$ ternas, y la cota de sitios repetidos de (9), dan (12).

Pongo $\epsilon=M^{-0.0002}$. Un visitante es apto para $A$ si $|C_{A,q}-G_{A,q}|\le\epsilon G_{A,q}$. Por (11)–(12), para cada terna, los no aptos satisfacen
$$
 \sum_{q\ {\rm no\ apto}}G_{A,q}\ll M^{0.6682},\qquad
 \#\{q\ {\rm no\ apto}\}\ll M^{0.5807},\qquad
 \sum_{q\ {\rm no\ apto}}1/q\ll M^{-0.0014}.                         \tag{13}
$$
La excepción puede cambiar con la terna. No se toma la intersección de las listas aptas.

## 5. Distribución sobre los sitios y elección efectiva

### 5.1. Opciones en un sitio de una de las tres filas

Para $x\in Y_i$ y $A=\{i,j,k\}$ cuento en $D_A(x)$ los visitantes $q$ cuyo residuo de $x$ encuentra a $Y_j,Y_k$, admitiendo aquí coincidencias y filas adicionales. Condiciono a la clase de $p_i$. Para una de las dos filas, por ejemplo $j$, los residuos de $p_j$ que sirven son los del segmento
$$
             L_{P_j}\cap\{v\in[1,n]:v\equiv x\bmod q\}.
$$
Su longitud $h_{jq}=m_j/q+O(1)$ es menor que $p_j$ y su paso es $P_j q$. Los residuos son todos distintos. Para $q,q'$ sean $c_j(q,q')$ los tamaños de las intersecciones de estos dos conjuntos de residuos. Las definiciones dependen de $x$. Por independencia,
$$
 \mu=\mathbb E D_A(x)=\sum_q\frac{h_{jq}h_{kq}}{p_j p_k}
          \gg M^{2-3b}=M^{0.2525},\qquad
 \mathbb E D_A(x)^2=\sum_{q,q'}\frac{c_j(q,q')c_k(q,q')}{p_j p_k}.    \tag{14}
$$

Para cada $q$ fijo,
$$
 \sum_{q'}\left|c_j(q,q')-\frac{h_{jq}h_{jq'}}{p_j}\right|
                         \ll M^b\log^2(2M).                           \tag{15}
$$
En el producto de las dos series aditivas módulo $p_j$ la frecuencia cero da el término sustraído. Para las demás, al multiplicar la frecuencia y su opuesta por los pasos respectivos, quedan residuos centrados no nulos $u,v$ con $q'u+qv\equiv0\bmod p_j$ (el mismo $P_j$ se cancela). Sus pesos en módulo se acotan por $p_j/(|u v|)$. Fijados $u,v$ hay a lo sumo $1+M^b/p_j$ posibilidades para $q'$. Sumando se obtiene (15), incluida la diagonal. Las traslaciones de los segmentos solo intervienen en fases de módulo uno.

En (14) resto el cuadrado de $\mu$ cambiando un factor cada vez. Tanto $c_j$ como su término de referencia son $O(M^{1-a})$. Por (15),
$$
 {\rm Var}\,D_A(x)\ll M^{1-3a+2b}\log^2(2M)=M^{0.4187+o(1)}.
$$
Así pues la probabilidad de $D_A(x)<\mu/2$ es $O(M^{-0.0863+o(1)})$ uniformemente, incluso si se condiciona a la clase de $p_i$.

Necesito esta conclusión para cada $i$, promediando en los otros dos índices. Para cada pareja $\{j,k\}$ tomo la fracción de $x\in Y_i$ que falla y llamo $B_i$ a su media sobre las parejas. Condicionalmente a la clase de $p_i$, dos fracciones de parejas disjuntas son independientes. Las covarianzas restantes se acotan superiormente por la mayor esperanza de las fracciones, pues están en $[0,1]$. Hay $O(l^3)$ pares de parejas con intersección. Se tiene por tanto
$$
 \mathbb E B_i\le M^{-0.0863+o(1)},\qquad
 {\rm Var}(B_i\mid L_{p_i})\le l^{-1}M^{-0.0863+o(1)}.
$$
La misma cota para la media vale condicionalmente. Chebyshev y la unión en $i$ dan $B_i\le M^{-0.02}$ para todo $i$ con probabilidad $1-o(1)$.

Limito ahora $D_A(x)$ a los $q$ aptos con el residuo de $x$ entre los $C_{A,q}$, obteniendo $D'_A(x)$. Para cada $i\in A$,
$$
 \sum_{x\in Y_i}(D_A(x)-D'_A(x))
        =\sum_q(F_{A,q}-1_{\{q\ {\rm apto}\}} C_{A,q})\ll M^{0.6682}  \tag{16}
$$
por (9), (12) y (13). Aquí $F_{A,q}$ incluye coincidencias y se suma en visitantes. La igualdad usa que en una clase de $q$ hay a lo sumo un sitio de $Y_i$. Como $N_i M^{0.2525}\gg M^{0.6700}$, esta corrección cuesta a lo sumo una fracción $O(M^{-0.0018})$ de fallos adicionales al pedir $D'_A(x)\ge c_1 M^{0.2525}$ con $c_1>0$ suficientemente pequeño. En cada $i$, salvo una fracción $o(1)$ de los $x$, al menos la mitad de las ternas que contienen $i$ cumplen esa petición, por Markov sobre los sitios.

### 5.2. Una sola clase en cada visitante

Condiciono a los datos anteriores que satisfacen (12) y la conclusión de §5.1. Independientemente en cada visitante $q$ elijo una terna uniforme entre las $K=\binom l3$ posibles. Si es apto elijo un residuo uniforme entre los $C_{A,q}$. Si no lo es omito de momento el visitante. La masa esperada omitida es $O(M^{-0.0014})$ por (13), y con probabilidad $1-o(1)$ la masa omitida es $o(1)$. A cada omitido se le puede dar un residuo que evita todas las filas señaladas, pues $\sum_i N_i\ll M^{0.16+1-a}=o(M^a)$.

* Cada terna recibe en esperanza al menos una constante por $M^a/K\gg M^{0.1021}$ visitantes, por (13) y (1). Cada par pertenece a $l-2$ ternas. Un mismo visitante aceptado realiza exactamente una terna.
* En un sitio $x$ que pasó §5.1 el grado recibido tiene esperanza al menos una constante por
$$
   \frac{\binom{l-1}2}{K} M^{0.2525-0.0895}\gg M^{0.0030}.
$$
Se suman las probabilidades de elecciones disjuntas de la terna para cada $q$.
* Una suma $Z$ de indicadoras independientes con media $m$ cumple $\Pr(Z<m/2)\le\exp(-(1/2-e^{-1})m)$ aplicando Markov a $e^{-Z}$. Por tanto las dos garantías inferiores se obtienen simultáneamente con probabilidad $1-o(1)$, incluido el grado solicitado $M^{0.0025}$.
* Para cualquier $x$ fijo, la probabilidad de asignar a $q$ con aceptación el residuo de $x$ es
$$
                 \ll 1/(K M^{0.0875})\ll M^{-0.5675}.               \tag{17}
$$
En efecto ese residuo solo puede servir para una terna exacta. Para un par $i,j$ y un $x\in Y_i$ hay a lo sumo $2N_j$ posibles $q$ con un cruce en $x$ y otro en $y\in Y_j$ distinto. Para cada $y$ se usa $q\mid x-y\ne0$ y $q_1q_2q_3>n$. Si $P_i=P_j$ incluso hay a lo sumo uno por $y$ por el factor común $P_i$ de la diferencia. La media del número de esos cruces realizados en $x$ es $O(M^{1-a-0.5675})=O(M^{-0.1496})$. La probabilidad de seis o más se acota por la sexta potencia de la media dividida por $6!$, sumando sobre sextetos distintos. Hay $O(l^2 M^{1-a})=O(M^{0.7379})$ pruebas, y $6\cdot0.1496>0.7379$. De ahí el límite cinco con probabilidad $1-o(1)$. Un emparejamiento codicioso conserva al menos una de cada nueve aristas entre los dos conjuntos de sitios.

Con esto quedan demostradas las tres primeras propiedades de §3.1.

## 6. Densidad y ausencia de explicaciones de bajo coste

### 6.1. Una ley auxiliar antes de retirar las visitas adicionales

Para probar (8) elijo inicialmente los $p_i$ al azar en $\mathcal V$ con reposición, independientemente, y sus clases independientes uniformes. La probabilidad de una repetición es $O(l^2/|\mathcal V|)=o(1)$ y se descartarán todas las realizaciones con alguna repetición. Para la concentración de este apartado defino la ley auxiliar incluso con repeticiones.

En una terna $A$ con sus tres primos distintos y ajenos a $q$, sea $F^\circ_{A,q}$ la cuenta de (9) con sitios distintos. Si $|F^\circ_{A,q}-G_{A,q}|\le\epsilon G_{A,q}$ uso la distribución uniforme en esos residuos, sin mirar las otras filas señaladas. En cualquier otro caso, incluidos los conflictos de primos dentro de la terna o con $q$, uso la medida cero. Denoto la subprobabilidad correspondiente por $w_{q,A}$ y su media uniforme sobre todas las ternas por $w_q$. Se define para cada $q\in\mathcal V$, aunque sea uno de los primos señalados fuera de $A$. La masa que falta representa omisión. Para $x\in[1,n]$ pongo
$$
     \Lambda(x)=\sum_{q\in\mathcal V} w_q(x\bmod q),\qquad
     s_M=\sum_{q\in\mathcal V}1/q.
$$
Para todo $x$ y $q\ne q'$ afirmo
$$
  \mathbb E w_q(x)\le(1+o(1))/q,\qquad
  \mathbb E[w_q(x) w_{q'}(x)]\le(1+o(1))/(q q'),                       \tag{18}
$$
con error uniforme y la esperanza sobre las etiquetas y clases señaladas. El argumento de solapamiento entre dos ternas es importante aquí.

Fijado $x$, sean $E_{iq}$ el suceso de que el residuo de $x$ en $q$ alcance $Y_i$, con indicador cero si $p_i=q$, y $h_{iq}$ el tamaño de $L_{P_i}\cap\{v:v\equiv x\bmod q\}$ sin imponer $p_i$. Entonces, al estimar la subprobabilidad por arriba,
$$
 w_{q,A}(x)\le(1+o(1))q^2\prod_{i\in A}
                          \frac{p_i}{m_i}1_{E_{iq}}.
$$
Por cada índice simple la esperanza del factor es $\le h_{iq}/m_i=(1+o(1))/q$. Para uno compartido por dos ternas se requiere
$$
 \mathbb E \frac{p_i^2}{m_i^2}1_{E_{iq}}1_{E_{iq'}}
 \le (1+o(1))\,\frac{h_{iq}h_{iq'}}{m_i^2}.                           \tag{19}
$$
Condicionalmente al primo $p_i=p\ne q,q'$ la probabilidad conjunta es $c_p/p$ con $c_p$ la intersección de los dos segmentos de pasos $P_i q,P_i q'$ reducidos módulo $p$. El recuento por frecuencias de (15), ahora variando $p$, da
$$
 \sum_{p\in\mathcal V\setminus\{q,q'\}}
       |c_p-h_{iq}h_{iq'}/p|\ll M^b\log^2(2M).
$$
En efecto los enteros $u,v$ centrados no nulos dan un peso $\le p/(|uv|)$ y satisfacen $p\mid q'u+qv$. Para $q'u+qv\ne0$ hay $O(1)$ divisores posibles. Si se anula exactamente, los dos primos distintos obligan a $u=t q,\ v=-t q'$, y los pesos de esos términos suman $O(p/(q q'))$ por $p$. En total esto añade $O(M^{2b-2a})$, absorbible. Por tanto el promedio de $p c_p$ con los dos primos prohibidos puestos a cero es a lo sumo
$$
       h_{iq}h_{iq'}+O(M^{2b-a}\log^2(2M)).
$$
El error es $o(h_{iq}h_{iq'})$ por $2b-a=0.5829<2-2b=0.835$. Esto demuestra (19). La independencia de los datos por índice en el muestreo con reposición permite multiplicar estas estimaciones, también si se repiten uno, dos o los tres **índices** entre las dos ternas. Al promediar en las ternas queda (18).

### 6.2. Todas las filas de todos los anclajes

Sea $B$ cualquiera de las clases que se ensayan en (8) y escriba $\langle\cdot\rangle_B$ para la media allí. Aun condicionando a los datos señalados, si sus primos son distintos se tiene
$$
                    \langle\Lambda\rangle_B=s_M+o(1).
$$
Para cada terna, (9) y (11) excluyen a lo sumo $O(M^{b-0.0875+0.0002}\log^3(2M))$ primos por fallo del umbral auxiliar y otros tres por conflicto de etiqueta. Su masa es $o(1)$. Al promediar en $B$ una clase de $q$ cuesta $1/q+O(1/M)$ uniformemente, de modo que el redondeo agregado es $O(M^{b-1})$. Al permitir repeticiones la media sigue acotada y se conserva la igualdad en esperanza.

La diagonal de la segunda potencia se acota usando $\max_z w_q(z)\ll M^{-0.0875}$ por (11). Junto con (18) se obtiene
$$
 \mathbb E \left\langle(\Lambda-s_M)^2\right\rangle_B=o(1).
$$
Si se sortean independientemente las clases de cada $q$ según las subprobabilidades auxiliares, el valor esperado de la densidad de la unión en $B$ dados los datos señalados es
$$
     F(B)=\left\langle 1-\prod_{q\in\mathcal V}(1-w_q(x))\right\rangle_B .
$$
En esta función se trata cada $w_q(x)$ como el peso del residuo de $x$. Por la diferencia telescópica de los productos, sustituir el producto por $e^{-\Lambda(x)}$ cuesta a lo sumo $\sum_q w_q(x)^2$, de media $o(1)$ en esperanza. Como $e^{-t}$ es 1-Lipschitz para $t\ge0$, resulta $\mathbb E F(B)=1-e^{-s_M}+o(1)$ uniformemente.

Para pasar a la simultaneidad uso la siguiente forma elemental de diferencias acotadas. Si una función de variables independientes cambia a lo sumo $c_i$ al variar la coordenada $i$, su probabilidad de desviarse de la esperanza en más de $t$ es a lo sumo $2\exp(-t^2/(2\sum c_i^2))$. En efecto, revelando las coordenadas, cada diferencia de esperanzas condicionales sucesivas tiene media condicional cero y está en $[-c_i,c_i]$. La cuerda de la exponencial da una media condicional de la exponencial de $\lambda$ veces la diferencia a lo sumo $\cosh(\lambda c_i)\le e^{\lambda^2 c_i^2/2}$. Se itera, se aplica Markov y se toma $\lambda=t/\sum c_i^2$ en cada signo.

En $F(B)$ cambiar un dato $(p_i,L_{p_i})$ afecta a fracción $3/l$ de las ternas y solo a ellas. Es aquí donde conviene la ley auxiliar. Por la diferencia telescópica, la variación de $F(B)$ se acota por
$$
              (6/l)\sum_{q\in\mathcal V} (1/q+1/|B|)=O(1/l).
$$
Con $t=l^{-1/4}$ la anterior desigualdad permite reunir las excepciones de **todas** las clases de todos los anclajes, que son en número polinómico. Con probabilidad $1-o(1)$ se satisfacen esta aproximación, la distinción de los primos señalados, (12) y §5.1.

Fijo tales datos. Al pasar para una terna de la ley auxiliar a la de §5.2 se suprimen los $p_i$ de la lista completa y los primos no aptos. La masa recíproca de los primos que fallan cualquiera de los dos umbrales es $o(1)$ uniformemente por (9), (11) y (13). Para los que pasan ambos, el nuevo conjunto está incluido en el anterior y ambos cardinales difieren de $G_{A,q}$ a lo sumo en $\epsilon G_{A,q}$. Las medidas uniformes difieren en norma uno a lo sumo en $4\epsilon/(1-\epsilon)$. Por la misma estimación telescópica y promediando en las ternas, varía en $o(1)$ el valor esperado de la densidad en cada $B$. En la elección independiente definitiva de los visitantes, cambiar la salida en $q$ varía la densidad de su unión en $B$ en a lo sumo $2(1/q+1/|B|)$. La suma de los cuadrados de esas cotas es $O(M^{-a}+M^{b-2})$. Por diferencias acotadas, la densidad se concentra simultáneamente en todos los ensayos, por ejemplo a tolerancia $M^{-0.01}$. Completar los omitidos y añadir los primos señalados cuesta $o(1)$ de densidad a la vez en todas las clases, por la masa y el redondeo. La unión de las excepciones con las de §5.2 conserva probabilidad $1-o(1)$. Queda (8).

### 6.3. Comprobación frente a las listas de B-324

Con los datos señalados fijos, (17) se aplica también tras el cambio afín de índices en cualquier $B$, pues es biyectivo sobre los restos de $q$. Para una regla que prescribe como mucho $O(M^{0.001})$ restos por primo, la media de visitantes aceptados que la siguen es $\ll M^{b+0.001-0.5675}=O(M^{0.016})$. Por la cota exponencial de §4.1 aplicada a indicadoras, la probabilidad de más de $M^{0.02}$ aciertos es menor que cualquier potencia inversa.

Esto se puede exigir para todas las entradas de §§2, 7 y 8 de B-324 en todas las filas $B$ simultáneamente. Justifico que los patrones de una entrada en los primos en cuestión son en número polinómico.

* Un intervalo de primos tiene solo dos extremos discretos. Los restos y módulos tienen altura polinómica. Para los centros racionales de §2 se pueden incluir todos los numeradores de módulo $\le M^3$ y denominadores positivos $\le M$, por (4) de esa fuente y para altura de constante fija.
* Para $\lfloor c+\theta q\rfloor$ basta $0\le\theta<1$, $|c|\le M^2$. Los valores simultáneos de los suelos son constantes en las caras, de cualquier dimensión, del arreglo de rectas $c+\theta q=j$ de enteros $|j|\le 2M^2+2$. Hay polinómicamente muchas, pues cada recta corta a cada otra a lo sumo una vez, y se suman también las caras abiertas de dimensión dos creadas al añadir rectas. Incluyo todos los errores enteros de módulo $\le M^{0.001}$ como opciones para cada primo, de modo que no hace falta enumerar las selecciones de error.

En el coste de una entrada, uso $R$ para su escala de primos, $\rho$ para su ancho relativo con el mínimo prescrito, y $r$ para su módulo (uno en §7). Siempre $\rho R/r\gg M^{1-a}$. En §2 de B-324 esto viene de $\rho R\ge |B|^{a-\eta}$, $r\le |B|^\lambda$ y $\eta+\lambda<2a-1$. En §§7–8 viene de la escala completa o de las cotas sobre $\delta$ y el módulo. Como $q\ge R$, la masa de visitantes aceptados explicada por esa entrada es a lo sumo
$$
          \frac{M^{0.02}}R\ll M^{0.02-(1-a)}\,\frac{\rho}{\varphi(r)} .
$$
La suma ponderada es $o(1)$ incluso con listas elegidas al final, pues el presupuesto es $O(\log M)$. Para los demás primos se usa el tope de uno en la masa explicada por primo. Sus masas suman $o(1)$, también si se añaden los extremos de la franja de $|B|$. Se ha aplicado esta cuenta a las condiciones de las listas, sin suponer el resultado sobre descuento del anexo A del lector de B-324.

## 7. El primer fallo y un contraste que conserva las dos direcciones

La inyección $q\mapsto(x_q,y_q)$ para un par de filas en $I$ tiene un recíproco parcial. Para una diferencia no nula hay a lo sumo un divisor primo en la franja, pero, por (9), **antes de elegir la clase de ese primo** hay del orden de $N_iN_j/q$ parejas disponibles para casi todo $q$ de la franja. Aquí «casi todo» vale en masa recíproca, pues $N_iN_j/q\gg M^{2-3b}$ y por (9) la masa con desviación relativa mayor que $1/2$ es $O(M^{b-a-(2-3b)}\log^2 M)$. La elección posterior sigue permitiendo una lista de emparejamientos grande por par, incluso exigiendo muchas filas señaladas a la vez, tres cruces distintos por visitante y (7) desde los dos lados. Por tanto sería falso acotar los compañeros comunes de un par por $O(M^{2-3a})$ a partir de esas restricciones y del alto grado en las señaladas. El recuento anterior tampoco permite pasar de una suma grande a una unión densa de sus sumandos. Por ejemplo, de cada lista se pueden conservar $\lceil M^{0.2523}\rceil$ visitantes y tomar sus clases completas. Sus sumandos ocupan a lo sumo $O(M^{0.2523+1-a})=o(M)$ aun con (7) a densidad uno.

En cambio, la construcción paga **pérdida fija** en la banda original $\mathcal V$. Por (8) y (1) es $(s-1+e^{-s}+o(1))n$. Dentro de cada anclaje se tiene la misma proporción en índices. Allí las incidencias en sitios no simples son a lo sumo dos veces la pérdida. Por consiguiente, en masa recíproca, las filas con al menos la mitad de sus sitios no simples cuestan a lo sumo $4(s-1+e^{-s})+o(1)<s/2$ para este $s$, usando $e^{-s}\le1-s+s^2/2$. En la retirada de §2.1 se necesita justamente poder continuar en **la propia familia superviviente**. El ejemplo no proporciona esa continuación. Tampoco refuta una cota que se pida en promedio sobre masa recíproca fija de filas, ni una que solo se pida en un núcleo con alto grado en todas ellas. Los $p_i$ de la construcción tienen masa decreciente incluso cuando se fijan en común todas las clases del intervalo original.

### 7.1. Una prueba suficiente con una muestra común a todas las filas

Para obligar a que las mismas etiquetas sirvan también como filas de partida propongo el siguiente contraste. Cada muestra solo ensaya su propia **pérdida de incidencias**, sin dar valor adicional a tener muchos cruces diferentes en un mismo sitio de una fila.

Tomo un primo $L$ con $M^{1-b}<L\le C_0 M^{1-b}$, con $C_0$ fijo suficientemente grande como en §3.1. Pongo $\tau=1/L$. Ordeno $\mathcal P$ de menor a mayor y formo bloques consecutivos de $L$ primos, completando el último con etiquetas vacías si hace falta. Se toma una etiqueta uniforme por bloque y se descartan las vacías. Las elecciones de cada grupo de a lo sumo tres bloques serán independientes. Vale la independencia completa, y basta incluso el siguiente sorteo de tres residuos. Numero los bloques con elementos distintos de $\mathbb F_L$ y tomo como rango en cada bloque el valor allí de un polinomio de grado a lo sumo dos con tres coeficientes independientes uniformes. La independencia triple se sigue del determinante de Vandermonde. Por (1) y el argumento con el factor constante de §3.1,
$$
 |\mathcal P|\asymp M^b/\log M,\qquad
 k=\lceil|\mathcal P|/L\rceil\asymp M^{2b-1}/\log M=o(L).
$$
Para la muestra $S$ defino
$$
     A(S)=\max_{(z_p\bmod p)_{p\in S}}
        \left(\sum_{p\in S}|X_p|-\left|\bigcup_{p\in S} X_p\right|\right).
$$
Los $X_p$ siguen siendo clases **enteras** en $[1,M]$. Se permite cambiar las clases entre muestras. La hipótesis suficiente, abierta, es la siguiente.

> Hay constantes $B>0$, $\xi>0$ tales que para cada $M$ grande se pueden elegir $L$ y una ley como las anteriores con
> $$
>        \Pr\big[A(S)\le B M/L^2\big]\ge\xi .                         \tag{20}
> $$

Si se demuestra (20), para todo entero fijo $T>B/s$ resulta
$$
     \liminf_{M\to\infty} f(M)\ \ge\ \frac{2(Ts-B)}{T(T+1)}>0.         \tag{21}
$$
Ese valor de $\delta$ en (2) daría la mejora de $1/e$. La muestra tiene $k$ o $k-1$ etiquetas, frente a una pérdida que se quiere acotar por $O(M^{0.165})$, del orden de $k\log M$.

**Demostración de la reducción.** Fijo las clases de **toda** $\mathcal P$ antes del sorteo. Para cada sitio $x$ ordeno de mayor a menor los primos que lo alcanzan. De cada $q$ tomo como testigos los primeros $\min(T,j)$ de los $j$ anteriores en ese orden. La suma de los números de testigos en $x$ es al menos $T D(x)-T(T+1)/2$ si el sitio no está vacío. Elimino los testigos del mismo bloque que $q$, a lo sumo $L$ en toda la fila de $q$ puesto que $p q>M$ impide reutilizar testigos en dos sitios. Se pierden $\le L|\mathcal P|\ll M/\log M$. Sean $A_{qx}$ las listas restantes, $e_q=\sum_x|A_{qx}|$, $E=\sum_q e_q$. Así
$$
 E\ \ge\ T s M-\tfrac12 T(T+1)|U|-o(M),\qquad
 E=O_T(M),\qquad e_q\ll_T M/q.                                        \tag{22}
$$

Condiciono a $q\in S$. En $Z_q=\sum_x|A_{qx}\cap S|$ los testigos son todos distintos. Se tiene $\mathbb E[Z_q\mid q\in S]=\tau e_q$ y varianza condicional a lo sumo $\tau e_q$, pues dos testigos del mismo bloque son incompatibles y los de bloques distintos tienen independencia condicional. Si $R_q=\sum_x\binom{|A_{qx}\cap S|}2$, entonces $\mathbb E[R_q\mid q\in S]\le T\tau^2 e_q$. Es aquí donde entran los **dos** testigos en una misma fila y la independencia en tres bloques. Para las clases ya fijadas, descontando de mayor a menor se obtiene
$$
 A(S)\ \ge\ \sum_{q\in S}(Z_q-R_q).
$$
En efecto, cada sitio con algún testigo de la muestra se descuenta una vez en esa fila y $1_{\{i>0\}}\ge i-\binom i2$.

En esperanza, el coste de sustituir cada $Z_q$ por $\tau e_q$ en esta última suma se acota por
$$
 \tau^{3/2}\sum_q\sqrt{e_q}\le \tau^{3/2}\sqrt{|\mathcal P|E}
       =O_T(\tau^2 M/\sqrt{\log M}).
$$
El coste de los $R_q$ es $O_T(\tau^3 M)$. A su vez $\tau\sum_{q\in S} e_q$ tiene media $\tau^2 E$ y varianza a lo sumo $\tau^3\sum_q e_q^2\ll_T\tau^3 M^{2-a}=o(\tau^4 M^2)$, por la misma incompatibilidad y $1-b<a$. Por Markov y Chebyshev, con probabilidad $1-o(1)$,
$$
 \frac{A(S)}{\tau^2 M}\ \ge\ Ts-\frac{T(T+1)}2\frac{|U|}{M}-o(1).
$$
Basta una tolerancia de $(\log M)^{-1/4}$ en cada error normalizado. La probabilidad es uniforme para clases fijadas antes de elegir $S$. La prueba de (21) también funciona con cualquier partición previa en bloques del mismo tamaño, con etiquetas vacías si faltan en el último. Puedo por ello fijar una asignación que minimice $|U|$ y usar la intersección con el suceso de (20). Queda (21).

### 7.2. Dos cambios de cuantificador que alteran el contraste

**Clases aleatorias.** Si las clases, una por primo, se eligen uniformes independientes, el valor esperado de la pérdida en la muestra es a lo sumo
$$
 M\tau^2\sum_{p<q\ \mathrm{en}\ \mathcal P} \frac1{p q}
      \le (s^2/2+o(1))M/L^2
$$
por contar parejas en cada sitio. Esto acota la media en clases sin poder trasladar la cota al máximo de (20).

**Muestra peor elegida.** Para los mismos bloques consecutivos se puede elegir un primo por bloque completo y conseguir
$$
                 A(S)\gg \frac{M^{0.265}}{(\log M)^6}.                \tag{23}
$$
Así, aunque cualquier muestra tenga a lo sumo dos primos en cada intervalo de longitud $L-1$, esa dispersión permite una potencia más de pérdida que en (20). Aquí el problema no lo produce un sitio con un número muy alto de etiquetas.

Para probarlo pongo $D_0=\lfloor M^{0.10}\rfloor$ y corto la franja en $J=O(M^b/(D_0 L))=O(M^{0.065})$ intervalos de longitud a lo sumo $D_0 L/(10C_0)$, siendo el último posiblemente más corto. Suprimo para la cuenta el último bloque si es incompleto, los bloques que cruzan algún corte y los de diámetro mayor que $L\log^2 M$. Se suprimen $O(1+J+M^b/(L\log^2 M))=o(k)$ bloques por disjunción de los interiores.

En cada bloque restante hay al menos $D_0/(2\log^2 M)$ restos distintos módulo $D_0$, pues cada resto aparece a lo sumo $1+L\log^2 M/D_0$ veces. Por promedio, en cada intervalo $j$ hay un resto $u_j$ presente en al menos la fracción $1/(2\log^2 M)$ de sus bloques restantes, si los hay. En cada uno de esos bloques elijo un primo de ese resto. Llamo $h_j$ a la cantidad elegida en el intervalo. En los demás bloques se completa la muestra arbitrariamente. Sea $v_j$ el extremo superior del intervalo y elíjase un entero
$$
 v_j^2<C_j\le v_j^2+D_0,\qquad C_j\equiv u_j^2\bmod D_0 .
$$
A los $h_j$ primos elegidos así les doy el resto $C_j D_0^{-1}\bmod p$. Para cada pareja $p,q$ de ellos el entero
$$
                x_{pq}=(C_j-pq)/D_0
$$
está en ambas clases y en $[1,M]$. En efecto es positivo y a lo sumo $1+2 M^b L/(10C_0)\le M$. Las parejas de un mismo intervalo dan sitios diferentes por factorización única. Para familias disjuntas de etiquetas la pérdida de la reunión es al menos la suma de las pérdidas respectivas, incluso si hay sitios comunes. Por tanto
$$
 A(S)\ \ge\ \sum_j\binom{h_j}2
 \ \ge\ \frac{(\sum_j h_j)^2}{2J}-\frac12\sum_j h_j
 \ \gg\ \frac{k^2}{J\log^4 M}
$$
pues $\sum_j h_j\gg k/\log^2 M$. Queda (23).

### 7.3. Qué parte de la pérdida sí se controla para las muestras

Para las muestras con elecciones independientes, la regla concreta que produjo (23) solo explica una pérdida del orden admitido en (20). La estimación sirve para una familia mayor de reglas de cruce. Supongo ahora las elecciones de rangos entre primos **independientes en todos los bloques**. Sean $r,d$ enteros positivos fijos. Una vez conocida la muestra y elegidas sus clases, por cada $q\in S$ se pueden dar hasta $r$ funciones racionales reales $F_{qi}$ no constantes, con numerador y denominador de grado $\le d$, sin cota de altura de los coeficientes. Cuento en $A_{r,d}$ los descuentos en que, para algún $p>q$ de la muestra y algún $i$, el sitio descontado $x\in X_p\cap X_q$ cumple $x=F_{qi}(p)$. Se cobra una vez por sitio de $X_q$ y tomo el máximo sobre clases y funciones. Entonces con probabilidad $1-o(1)$
$$
                      A_{r,d}(S)\ll_{r,d} M/L^2.                     \tag{24}
$$
La regla de (23) está incluida con $r=d=1$ para los cruces dentro de cada grupo construido. Aquí la regla actúa sobre el sitio común, sin exigir ninguna lista de fases de los primos individuales.

En efecto para $q,z_q,F$ fijos hay a lo sumo $d|X_q|$ primos $p$ que puedan dar $F(p)\in X_q$, por las raíces de cada ecuación de nivel. Como $p q>M$, cada uno puede contribuir un solo sitio. Para las funciones que dan más de $2d$ primos candidatos hay solo un número polinómico de conjuntos de candidatos. Los valores en $2d+1$ argumentos distintos determinan la función racional reducida, pues la diferencia tras quitar denominadores tiene grado $\le 2d$. Los argumentos y valores relevantes están en $[1,M]\cap\mathbb Z$. Se toma la función en su dominio reducido, lo cual también mayora la cuenta si se suprimieran singularidades removibles. Los $q,z_q$ implican asimismo un número polinómico de elecciones.

Cada conjunto fijo de candidatos tiene en la muestra una cuenta $Z$ de media $\mu\le d\tau |X_q|$ y es suma de indicadoras independientes por bloque. Como $\Pr(Z>(e-1)\mu+C\log M)\le M^{-C}$ por la exponencial, basta tomar $C$ grande en función de $d$ para todas las pruebas a la vez. Se incluyen directamente los conjuntos con $\le2d$ candidatos. En cualquier muestra,
$$
             \sum_{q\in S}1/q\le M^{-a}+\tau\sum_{p\in\mathcal P}1/p
                                  =O(\tau),
$$
usando para cada bloque desde el segundo el promedio del anterior. Al sumar el coste de los $r$ conjuntos por cada $q\in S$ obtenemos $O_{r,d}(M\tau^2+k\log M)$, como se quería.

Si hay uniones de tamaño $o(M)$, para sus clases fijadas antes de la muestra la **propia** pérdida al restringirlas a $S$, normalizada por $M/L^2$, tiene que tender a infinito en probabilidad. En §7.1 la minoración usó esas clases y vale para todo $T$ fijo. Por tanto, para cualesquiera $r,d$ fijos, en ese caso quedaría **una fracción $1-o(1)$ de los descuentos de la muestra** fuera de todas las reglas simultáneas de (24), en probabilidad. El recorte de (24) por sí solo no implica (20).

### 7.4. Un contraste con las clases de la muestra en común y las demás optimizadas por separado

Hay otra forma de ensayar la coherencia que evita tener que explicar la pérdida de una muestra por sus cruces internos. Aquí bastan rangos uniformes independientes de dos en dos, por ejemplo el polinomio de grado a lo sumo uno en el sorteo de §7.1 con dos coeficientes uniformes independientes.

Para las clases de $S$ fijadas, y **cada** $q\in\mathcal P$, pongo
$$
     m_q=\max_{z\bmod q}\left| X_q(z)\cap
                  \bigcup_{p\in S,\ p>q} X_p(z_p)\right|,\qquad
     H_T(S)=\max_{(z_p)_{p\in S}}\sum_{q\in\mathcal P}
            \min\left(m_q,T\tau\lceil M/q\rceil\right).
$$
Aquí $X_q(z)$ es la fila de resto $z$. Incluso para $q\in S$ se permite optimizar su resto en $m_q$ por separado. La coherencia se exige en el segundo miembro de la intersección, compartido entre todas las pruebas. Los parámetros $L,\tau,k$ son los de §7.1.

Para cualesquiera $T\ge1$ entero fijo y $0<\eta<s$, bastaría que con probabilidad acotada inferiormente por una constante positiva para todo $M$ grande se cumpliese
$$
                 H_T(S)\le (s-\eta)T\tau M .                          \tag{25}
$$
En efecto, repito la cuenta de (22) para una asignación que minimice la unión, esta vez sin eliminar testigos del mismo bloque. En cada $q$ uso $Z_q,R_q$ **sin** condicionar a $q\in S$. Por independencia de dos bloques cualesquiera e incompatibilidad en cada uno se tiene
$$
 \mathbb E Z_q=\tau e_q,\qquad
 {\rm Var}\,Z_q\le\tau e_q,\qquad
 \mathbb E R_q\le T\tau^2 e_q .
$$
Como $m_q\ge Z_q-R_q$ para las clases fijadas y $\tau e_q\le T\tau\lceil M/q\rceil$, después del tope aún se conserva al menos $\tau e_q-|Z_q-\tau e_q|-R_q$. El error total esperado es $O_T(\sqrt{\tau |\mathcal P| M}+\tau^2 M)=o(\tau M)$. Resulta con probabilidad $1-o(1)$
$$
       \frac{H_T(S)}{T\tau M}\ge s-\frac{T+1}{2}f(M)-o(1).
$$
Por intersección con (25) se obtendría $\liminf f(M)\ge2\eta/(T+1)$. Así se puede buscar solo un déficit fijo respecto a la suma de los topes, que normalizada tiende a $s$.

**Siguiente ensayo.** Para el muestreo independiente, con probabilidad $1-o(1)$ la parte de los $m_q$ que explica una regla por fila de §7.3 cuesta en total $O_d(\tau M)$, aun dejando que cada $q$ pruebe su mejor clase. En efecto el control de los conjuntos de candidatos era simultáneo en todos los $q,z_q$ y ahora se suma $O_d(\tau |X_q|+\log M)$ sobre todos los primos de la franja. Esto admite aprovechar (25) con $T$ fijo grande. Intentaría primero forzar un déficit en los $q$ de la mitad inferior de la franja en escala logarítmica, retirando por fila la mejor regla afín. Para esos $q$, $\tau M/q\gg M^{(b-a)/2}$ y no se pierde el contraste por un único cruce en cada fila. La cuestión pendiente es si, fuera de tales reglas y para las mismas clases de $S$, pueden casi todas esas filas alcanzar su tope en alguna clase. Las elecciones de los primos de la muestra tendrían que servir al mismo tiempo para todos esos máximos.

## 8. Evidencia y relevo del autor

**Procedencia.** Clave de alcance de B-330 en `docs/research/priority-state.json` de la copia indicada al inicio, `e053ab8ed7b5195d97afbc7eb5a8154c9c86990919c10ea1926234a6070aa110`. Prueba escrita y cálculos de Codex. La lectura de los certificados finitos de David Balsa y Juan Beltran viene del registro local de 27 de diciembre. La asignación de los sitios al primer primo viene de B-308 §3. La aplicación en índices, los presupuestos y la conversión de reparto en expansión proceden de B-324 §§1, 2, 6, 7 y 8. El borrado iterado viene de §3 de su lector. B-260 §§3–5 y B-81 §1 motivan el uso de productos en los momentos de caracteres. Las estimaciones necesarias en un módulo fijo se han demostrado aquí. No se reivindica prioridad en la literatura.

Consulté las instrucciones de `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, el estado, la ficha, los relevos y las reservas. Leí las siete fuentes de la ficha y cotejé los SHA-256 con la copia y la referencia local. En el cotejo de entrega `main` estaba en `9720931722863f842f2735b55e8bad63a8d09907`, versiones 134/15/276. Coincidieron esas fuentes, los dos controles anteriores de la ficha, el del lector, las dos fuentes complementarias de abajo y las tres instrucciones. Sin remoto configurado. No se presume haber revisado todo lo incorporado a esa rama durante el trabajo.

| Fuente de B-330 | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/descuento_general/alcance.md` | `c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed` |
| `research/packets/descuento_general/informe.md` | `f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349` |
| `research/reviews/lectura_descuento324/informe.md` | `a4f03bbbf7d3046f60fc7127de74cb910e5de3ab42e769a59228151380e12b9b` |
| `research/packets/segmentos_crt/alcance.md` | `9590e3736106cd76ecf2616d6c5640597cdcedac007e10cb2eb310eeee759130` |
| `research/packets/segmentos_crt/informe.md` | `9689132968ba93d2984f281783fdf28f3b4d6dc93ebd15aa108002f1535fd1b8` |
| `research/prior_work/parciales-27.md` | `1ac4563911f7555763ea439ccdd47bab71b735403ba92d1e8bbb73ff8cb512f8` |

Lecturas complementarias parciales de `research/packets/testigos_once/informe.md` §3 (`79188ab1f253ab08ada3389953426b73563ac3de843dbb9394319e0b68274648`) y `research/packets/maximal/informe.md` §1 (`a18033d7d5b6292f8d5c969b20d5cb985ddc330b5e5860bfc5fc2d2822c0bef6`). También fueron parciales las consultas de contexto al diario, al registro de intentos y a otros informes, entre ellos el resumen de B-328 en la referencia de entrega. No se usan sus resultados como premisas. No hubo consulta bibliográfica externa, cambios en el estado ni ejecución de Lean.

**Reproducción.** Linux x86_64, Python 3.12.14, Git 2.56.1. Desde la raíz de la copia ejecuté en serie los cuatro comandos siguientes para cada ruta `R`. Usé `subprocess.run` con captura de salidas, límite de 7 segundos de espera, 7 segundos de CPU y 2 000 000 000 bytes de espacio de direcciones por ejecución.

~~~text
python3 -B R
python3 -B -O R
python3 -B R --self-test
python3 -B -O R --self-test
~~~

| R | SHA-256 | Prefijo SHA-256 de stdout ordinario | Prefijo SHA-256 de stdout adverso |
|---|---|---|---|
| `research/packets/vecinos_fijos/verificar.py` | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` | `3441b72c94807a1e` | `1ab22e14e88b034a` |
| `research/packets/descuento_general/verificar.py` | `0a867dce319e9d72748b9781f23ed1438d1b693609c075fe5437b78b5b9a0f06` | `029e2245a1d19cdf` | `83cff0b2521c7fee` |
| `research/packets/segmentos_crt/verificar.py` | `facdc97f16f8eb5849a3eadbddc7b11dc561c880fa872d6659cfb04d23a79c47` | `9db86efe1d528841` | `f004b04fff6221e8` |
| `research/reviews/lectura_descuento324/control.py` | `51861b23c8b2429dacb8f9e49096d6589033d64f295ccaa15038213345d3fd80` | `5641ca819a2ad34a` | `83359035bcdfb683` |

Las 16 ejecuciones dieron el estado esperado. En ordinario, `CONTROL_OK` con código 0. En adverso, `VIOLATION:` con código 10. En cada pareja la salida fue idéntica con y sin optimización. Todos los errores estándar estaban vacíos. Las dos ejecuciones ordinarias propias tardaron 2,819 y 2,381 segundos. El máximo residente registrado para los hijos en las cuatro ejecuciones propias fue 20 384 KiB. Las dos salidas propias fueron

~~~text
CONTROL_OK holguras (863, 36, 2, 1642, 1638, 875, 747, 743, 6, 18, 14, 463, 5, 84, 1597, 2521, 40) frecuencias (55, 281151, 24, 4, 20) caracteres (710, 14430, 1420) sitios (120, 40544, 36) ocupación (12, 12, 12, 12, 12) caminos (61, 892, 307, 351) intervalos 216 ejemplo (3358588928, 1601, 3586, 1108, [268, 267, 258, 264], [227, 234, 223, 223, 233, 223], [(1048576, 42209, 1939902, 1939200), (1046616, 41527, 1930597, 1928149)]) muestras (23, 125, 2000, 463, 4144) exterior ([9, 15], 141, 148) respuestas (9200, 2623, 200, 593)
VIOLATION: frecuencias de las filas (0, 1) 29 6 7
~~~

**Qué se contrasta.**

* Se comprueban los exponentes por enteros y el corte por una suma racional. Para (5)–(6) se cotejan la identidad del sexto momento por productos, la compleción de intervalos y la identidad de Gauss mediante raíces de la unidad en cuerpos finitos auxiliares. La desigualdad de Hölder para las convoluciones probadas se coteja en enteros. Las comprobaciones modulares discriminan errores algebraicos, sin simular la cota asintótica de números complejos.
* En (9)–(10) se comparan las cuentas directas de cruces y la expansión en frecuencias en un cuerpo auxiliar de característica mayor que cada cuenta. Se incluyen 24 términos con $B(\mathbf u)=0$ y tupla no nula, sitios repetidos, visitas extra y una diferencia entre anclajes con dos divisores visitantes. El fallo deliberado usa los pasos en lugar de sus inversos en la congruencia de frecuencias. Para $q=29$ en las dos primeras filas predice 6 contra 7. Para (14) se recorren 40 544 asignaciones de las dos clases restantes. También se comprueban las pérdidas por sitio y la identidad del producto de probabilidades por enumeración exacta de asignaciones, con omisión.
* Se contrasta (3) con la cuenta directa de caminos ordenados y se compara la suma por intervalos de cocientes con la suma por pares, incluidos multiplicadores negativos. En el ejemplo grande, $n=3\,358\,588\,928$, se toman 3203 y 3209 como anclajes, dos filas señaladas en cada uno y los 1601 primos entre 3300 y 18000 como visitantes. Todos los primos usados superan $n^{1/e}$. La banda se ha ensanchado para el ensayo finito y no se exigen los exponentes de §§1–3. Se realizan 1108 ternas de cruces, verificadas otra vez por recorrido de los sitios. Cada par da un emparejamiento de al menos 223 visitantes. En los dos pares de un solo anclaje los primeros sumandos ocupan menos del 5 % de los índices y la suma con cualquiera de las dos filas supera el 90 % del intervalo de sumas.
* En §7 se recorren todos los polinomios del muestreo sobre cinco bloques, con el último incompleto. Se cotejan independencia triple, pérdidas, medias y varianzas condicionales, incluidos 463 pares de testigos coincidentes en sitio. En otro ejemplo se eligen 31 primos de 31 bloques consecutivos. Dos grupos de tamaños 9 y 15 dan 141 descuentos por la regla de (23), frente a 148 descuentos totales. Se comprueba la predicción afín desde dos sitios por fila. En (25) se prueban los 25 polinomios afines sobre cinco elementos. Se verifican 9200 recortes con 2623 topes activos. En 200 pruebas de fila se mejora la respuesta de un primo de la muestra permitiéndole elegir su resto por separado.

**Controles de entrega.** Desde la raíz de la copia y con `PYTHONDONTWRITEBYTECODE=1` ejecuté

~~~text
git diff --check
git diff --no-index --check /dev/null research/packets/vecinos_fijos/informe.md
git diff --no-index --check /dev/null research/packets/vecinos_fijos/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/vecinos_fijos --allow-no-receipt --strict-warnings
~~~

El primer control de Git salió con código 0 sin mensajes. Los dos cotejos independientes de los ficheros nuevos quedaron sin diagnósticos, con código 1 por la diferencia contra el fichero vacío. El control local dio `2930 archivos, 515 módulos, 305 lemas y objetivos, 188 investigaciones y 7 reservas. Control local OK.` La compuerta dio `RESULT: PASS (0 error(s), 0 warning(s))` para el único verificador, sin recibo ni manifiesto de constantes. Las comprobaciones de programa y formato dejan pendientes la revisión matemática independiente y la decisión de integración. El margen fijo en (2) sigue condicionado a un resultado como (20) o (25).
