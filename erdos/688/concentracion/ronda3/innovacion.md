# Un extremo liso y un extremo retirado

Propuesta escrita para la dirección de existencia, sin formalización Lean. La [transferencia de grados](../../research/packets/aristasmixtas/alcance.md) pasó revisión independiente con precisiones. El [paso al emparejamiento](../../research/packets/seleccion/informe.md) cuenta con un control interno y [sigue pendiente de revisión independiente](../../research/briefs/opinion/consumo.json). Usamos las referencias y convenciones de [parejas](parejas.md), [ternas](ternas.md), [margen](margen.md) y [octavo](octavo.md). Se adjuntan [los datos racionales](innovacion.json) y el [verificador exacto en Python](verificar_innovacion.py).

## Umbral en la clase centrada hasta un cuarto

Fijados $L=\log n$, $b=\lceil n/2\rceil$, $y=n^{1/\rho^{-1}(\kappa/L)}$ para $\kappa>0$ constante y $n$ suficientemente grande, exigimos que todo primo $y<p\le n/4$ use la clase del centro.

* Para $\kappa<1$ el argumento que sigue propone una cobertura.
* Para $\kappa>1$ no la hay con esta restricción. Para $\kappa=1$ tampoco, por la [cuenta de segundo orden](../../research/packets/frontera_centro/alcance.md).

En efecto, hay $(\kappa/2+o(1))n/L$ huecos lisos de distancia impar al centro, por (9) de margen, y otros dos puntos de distancia impar por cada primo $p\in J=(n/4,n/2]$, salvo un posible punto de borde. Todos están descubiertos. Cada primo de $J$ alcanza a lo sumo dos puntos de esa paridad, pues los consecutivos de igual paridad distan $2p$. Cada primo mayor que $n/2$ alcanza a lo sumo uno. El teorema de los números primos prueba la necesidad. Para la igualdad en enteros hace falta conservar el segundo término de la cuenta.

## Aristas y contabilidad

Las distancias continuas se expresan en unidades de $n$ y las masas en unidades de $n/L$. Seleccionamos un conjunto $A$ de primos de $J$, de densidad relativa $a(p/n)$ a determinar. Para $y<p\le n/2$ fuera de $A$ mantenemos la clase del centro. Incluimos en la lista de obligaciones los lisos en ambos lados del centro y los dos puntos de distancias $q$ para cada $q\in A$. Un punto ficticio de borde es inocuo. El centro mismo está cubierto. Cada primo de $J$ solo cubría los dos puntos de distancia igual a ese primo además del centro.

Habrá tres clases de aristas. Al reflejar todos los signos obtenemos la otra orientación, con igual peso.

* Mixta. Sean $p,q\in A$, $d=\pm1$, $h>0$ liso par, $q=p+dh$, $u=p-dh>0$ liso impar. Con la clase de $b+h$ módulo $p$ cubrimos $b+h,b+dq,b-du$. La arista consume una clase y tres obligaciones, con beneficio 3.
* Libre con dos lisos. Sean $x$ liso par, $z$ liso impar y $P=x+z>n/2$ primo. Cubrimos $b-x,b+z$ con $P$.
* Libre con extremo retirado. Igual que la anterior con $z=q\in A$. En ambas clases libres el beneficio es 1, pues se consume un primo libre.

Un emparejamiento usa como vértices independientes los primos disponibles como clase y cada obligación con su signo. Si las masas de $A$, las mixtas y las libres son $a_*,T,F$, el número total de primos libres suficiente tiene coeficiente a lo sumo
$$\kappa+2a_*-3T-F+o(1).$$
Las obligaciones restantes usan un primo libre distinto cada una. Los primos sin uso pueden volver al centro.

## Certificado continuo

En el primer cálculo ponemos $\kappa=1$. Agrupamos los lisos según las clases módulo 6 de su distancia positiva, en tipos $0,1,2,3$ que designan respectivamente $\{0\},\{1,5\},\{2,4\},\{3\}$. Las capacidades conjuntas de los dos signos son $1/3,2/3,2/3,1/3$. Las obligaciones de distancia en $A$ tienen capacidad $2a$, las clases de $A$ capacidad $a$ y los primos libres capacidad 1. Dentro de cada tipo los residuos y los signos se usarán con márgenes uniformes.

La malla tiene paso $1/40$. Los registros de los datos se interpretan así, escribiendo $v$ para la última entrada, racional positiva.

* `a,i,v` fija $a=v$ en la celda $i$ de extremos $i/40,(i+1)/40$.
* `mixed,p,h,d,i,j,r,v` pone masa $v/40$ en el segmento $(p+it,h+jt)/40$, con $0<t<1$ uniforme. Las coordenadas son el primo de clase y el liso par. Los tipos de $h,u$ son $r,r+1$.
* `free,i,j,r,s,v` pone masa $v/40$ en $(i+t,j+t)/40$ con tipos $r,s$ de $x,z$. La letra A indica el extremo retirado.

Cada proyección de un segmento entre los nodos $i,j$ tiene densidad $v/|i-j|$ en las celdas que recorre. El verificador comprueba que las proyecciones son no constantes, están en los rangos debidos y cumplen todas las capacidades al sumarse. Se ejecuta con `python3 verificar_innovacion.py` sin dependencias externas. En las 94 filas se obtiene exactamente
$$a_*=T=450719/2540712,\qquad F=819637/2540712,\qquad T+F=1/2.$$

Ahora multiplicamos $a$ y las masas de las aristas por el verdadero $\kappa<1$. Las capacidades se cumplen y el coste pasa a $\kappa/2<1/2$. Se puede perder una masa suficientemente pequeña y fija. Interrumpimos cada segmento cerca de cada cruce de cualquiera de sus proyecciones con la malla, incluidos los extremos y los cruces con 0 y 1. Los segmentos restantes son compactos y todas sus proyecciones quedan a distancia positiva de las fronteras. Se usa el mínimo de esas distancias dividido por el doble del máximo de las normas de proyección como cota superior estricta para el radio. En el soporte final, cada forma toma valores entre $cn$ y $n$ con una constante $c>0$ fijada antes de hacer crecer $n$. Engrosamos cada resto por convolución en sus dos coordenadas con un núcleo continuo de probabilidad en un disco suficientemente pequeño. Ninguna proyección cambia de celda. Dentro de cada celda cada segmento aportaba una densidad constante y ahora aporta como máximo esa constante, pues la convolución proyectada tiene masa uno. Aproximamos por debajo las densidades continuas por funciones escalonadas rectangulares, con pérdida arbitrariamente pequeña. Llamaremos $W$ a cada densidad de aristas, repartida ya entre ambas orientaciones. En la forma prima que se sustituye, el indicador de su residuo se expande en las seis fases lineales $e(jm/6)$, que preservan la norma $U^3$ en los enteros por cancelación en cada cubo. Los cortes de intervalo se tratan directamente por piezas. Los soportes se mantienen a distancia positiva de las fronteras de todas las celdas relevantes. En las celdas utilizadas para primos de $A$ la función $a$ es positiva.

## Distribución local exacta

Usamos $w=L^{512}$ y pesos $\Lambda'(p)=1_{p\text{ primo}}\log p$ y $S(x)=L1_{x\text{ liso}}/\kappa$ para enteros positivos. Por ahora no seleccionamos $A$. Se pesan todas las formas primas con $\Lambda'$ y todas las lisas con $S$. En las dos variables de cada arista se elige un par admisible fijo de residuos módulo 6, promediando sobre los admisibles. En mixtas, con $h$ de tipo 0, $p$ puede ser cualquiera de las dos unidades y $u$ es de tipo 1. Con $h$ de tipo 2 hay una sola unidad $p$ tal que $q$ sea unidad y entonces $u$ es de tipo 3. En las libres los pares de tipos son $(0,1),(2,1),(2,3),(0,A),(2,A)$ y se exige suma unidad, con $A$ unidad. En cada caso el cambio de signo simultáneo muestra que cada forma se reparte uniformemente en su tipo. Para cada par fijado multiplicamos el producto por $36/3^k$ con $k$ el número de formas primas. Así se compensa la restricción de las dos variables y la densidad local 3 de cada peso primo en su clase unidad.

Para cada primo $5\le\ell\le w$ añadimos la siguiente corrección.

* En mixtas tomamos $p,q$ como coordenadas. El peso local de primos es $(\ell/(\ell-1))^2$ en las parejas de unidades y cero fuera. Para la razón $q/p$ damos multiplicador $(\ell-1)/\ell$ si vale 1 o 2, y $(\ell-1)(\ell-2)/(\ell(\ell-3))$ en otro caso.
* En las libres con extremo retirado las dos unidades son $P,q$. Para $P/q=1$ damos $(\ell-1)/\ell$ y para el resto $(\ell-1)^2/(\ell(\ell-2))$.
* En las libres con dos lisos no se corrige.

En los dos primeros casos el multiplicador se implementa en **todos** los enteros como la constante del caso ordinario por un factor $1-1/(\ell-2)$ por cada forma lisa divisible por $\ell$ en mixtas, o $1-1/(\ell-1)$ por la forma lisa divisible en libres. En efecto las excepciones en mixtas son $h=0$ o $u=0$ módulo $\ell$, que no coinciden con $p,q$ unidades. El producto de las constantes del caso ordinario es acotado pues son $1+O(\ell^{-2})$. El resto factoriza por formas lisas y es acotado por uno.

Para cada $\ell\ge5$ el modelo local corregido tiene masa media uno. Los primos dos y tres se incluyen mediante la normalización separada de módulo seis. Cada primo se distribuye uniformemente en unidades y cada liso uniformemente en todos los residuos. En efecto, cada razón excepcional tiene probabilidad $1/\ell$, y la homotecia simultánea distribuye los valores no nulos por igual. Con una sola forma prima las afirmaciones siguen de la independencia de dos formas cualesquiera. En particular, fijada una forma en una clase admisible, la media sobre la otra coordenada de todos los factores locales, omitiendo únicamente el peso primo de la forma fijada si lo tiene, vale exactamente uno.

## Lema de Fourier en progresiones

Para cada $D>0$ fijo, $m\le L^D$, $a\bmod m$, $X=n/m$ y un intervalo fijo $I\subset[0,1]$ se tiene
$$
\left\|\sum_{a+mt\in nI,\ a+mt>0}(S(a+mt)-1)e(t\theta)\right\|_3
\le X^{2/3}L^{-1+o(1)}. \tag{1}
$$
La norma se toma en el círculo. Verificamos el aumento del módulo en la prueba de parejas. Basta hacerlo para un prefijo hasta $x=cn$ con $c>0$ fijo. Escribamos $G(\beta)$ para la suma de $S-1$ en el prefijo completo con fase $e(j\beta)$.

Para cualquier $B>D+10$ fijo, tomemos $R=L^{10(B+1)}$. Fuera de los arcos $\beta=b/r+\delta$, $r\le R$, $|\delta|\le R/x$, con fracción reducida, se tiene $G\ll n L^{-B}$. En efecto, en la prueba de la proposición 5 de [Harper](https://arxiv.org/abs/1408.1662), págs. 32–33, se reemplaza el corte $\log^{20}x$ por $R$. Para el aproximante de Dirichlet con denominador entre $x^{0.48}$ y $x^{0.55}$ la cota allí ahorra una potencia de $n$ pues $y=x^{o(1)}$ y $\Psi(x,y)\asymp n/L$. Para denominador menor se conserva $r^2y^3(1+|x\delta|)^2\le x/4$ por la misma aproximación $|\delta|\le 1/(rx^{0.55})$, y el teorema 1 da ahorro $R^{-0.45}\log^{7/2} x$. Para la suma completa basta la cota geométrica.

Dentro de los arcos las dos estimaciones de arcos mayores de Harper, pp. 15–16, dan
$$|G(\beta)|\ll n L^{-1+o(1)}r^{-1}(1+|x\delta|)^{-1}+O(nL^{-B}).$$
Se aplica la primera con potencia de logaritmo mayor que $B+10(B+1)+5$, tanto a los lisos como a la suma completa con $y=x$ para identificar $V(x,x;r,\delta)$. Se aplica la segunda a los lisos, absorbiendo los factores $r^{1-\alpha},(1+|x\delta|)^{1-\alpha},r/\varphi(r)$, los divisores y los logaritmos en $L^{o(1)}$. Los cortes son potencias fijas de $L$, mucho menores que las cotas de esas estimaciones. El ajuste $L\Psi(x,y)/(\kappa x)=1+O(L^{-1+o(1)})$ de parejas se multiplica por la suma geométrica, de tamaño $O(r)$ si $r>1$ y $O(x/(1+|x\delta|))$ si $r=1$.

La suma de (1) es, salvo fases de módulo uno en los sumandos, un promedio de $G((\theta+j)/m)$ para $0\le j<m$. Si alguno de esos términos está en un arco, $\theta$ queda a distancia $\le mR/x$ de una única fracción reducida $b'/q$, $q\le R$, pues los arcos proyectados de centros distintos son disjuntos. Escribimos $\theta=b'/q+\eta$ en el círculo. Los denominadores $r$ de las preimágenes racionales verifican $r/(r,m)=q$. Para cada $g\mid m$ hay a lo sumo $g$ preimágenes de denominador $qg$, pues su numerador queda fijado módulo $q$. Por tanto la suma de $1/r$ es a lo sumo $\tau(m)/q$. Todos los términos de arco tienen $|\delta|=|\eta|/m$. Obtenemos la cota
$$
O\big(XL^{-1+o(1)}q^{-1}(1+X|\eta|)^{-1}\big)+O(nL^{-B})
$$
con primer término cero fuera de los arcos proyectados. El cubo del primer término tiene integral $O(X^2 L^{-3+o(1)})$ por $\sum_q \varphi(q)/q^3<\infty$. Para el segundo se usa $\min(|\text{suma}|,CnL^{-B})$ además del primer término, y Parseval con (9) de margen, que da norma cuadrática al cuadrado $O(XL)$. Esto prueba (1).

En las mismas progresiones cualquier peso dominado por $S$, por $1$ o por $\Lambda'$ tiene norma de Fourier $L^3$ a lo sumo $X^{2/3}L^{1/3+o(1)}$. En efecto la suma de valores absolutos es $O(XL^{o(1)})$ por (9) de margen y Brun–Titchmarsh para progresiones de módulo polilogarítmico (en una clase no coprima solo puede intervenir un primo divisor del módulo), y los valores son $O(L)$. Por consiguiente en una correlación de tres formas en progresiones fijadas, ligadas por una ecuación lineal de coeficientes enteros no nulos fijos, puede sustituirse un factor liso completo por 1 con error $O(X^2 L^{-1/3+o(1)})$. Se aplica ortogonalidad y Hölder en el parámetro de la ecuación tras escribir cada variable como $a+mt$. El término independiente puede ser arbitrario.

## Transferencia de los grados

Denotemos por $B$ el producto de todos los pesos corregidos de una arista para un par de residuos módulo 6 fijo, incluida su restricción a dichos residuos. Si $v$ es cualquiera de las formas, $r$ su residuo y $B_v$ su peso individual $S$ o $\Lambda'$, escribimos $d_v=1$ o $3$ respectivamente. Sea $W_v(s)$ la densidad marginal de $W$ sobre esa forma. Probaremos para cualquier máscara $|f|\le1$
$$
\frac1{n^2}\sum W B f(v)
=\frac{6}{d_v n}\sum_{v\equiv r\ (6)} B_v(v) f(v)W_v(v/n)+o(1). \tag{2}
$$
En la izquierda sumamos sobre las dos coordenadas enteras, con $W$ evaluado a escala $1/n$. Las formas son primitivas, luego la densidad de sección se calcula integrando en la otra coordenada de un cambio unimodular. No se restringe la máscara.

Primero se reemplazan por $B_w$ de ternas todas las formas primas distintas de $v$. Es lícito por la sección 3 de ternas, con error $o(n^2)$ antes de normalizar. Los rectángulos y las restricciones módulo 6 se incorporan a las formas correspondientes, igual que las correcciones factorizadas. En la forma prima que se sustituye, el indicador de su residuo se expande en las seis fases lineales $e(jm/6)$, que preservan la norma $U^3$ en los enteros por cancelación en cada cubo. Los cortes de intervalo se tratan directamente por piezas. Los soportes se mantienen en intervalos fijos positivos a escala $n$, particionables para aplicar el teorema 1.1 de Teräväinen. Hay a lo sumo cuatro formas, dos a dos independientes, y las dos variables de cada rectángulo son formas del sistema. Con el grupo cíclico de tamaño primo mayor que $10n$ la elevación es unívoca. Solo se usa uniformidad de orden tres de las formas primas.

Para evitar cuestiones sobre secciones variables podemos trabajar con $f\ge0$, descomponiendo después por signos. En coordenadas $(v,t)$ tomamos $t=p$ si $v=h,u$ en mixtas y $t=h$ si $v=p,q$. En libres tomamos como segunda coordenada cualquiera de $x,z$ independiente de $v$. En las mixtas cuando $v=q$, también se tiene determinante de valor absoluto 1. Aproximamos los paralelogramos resultantes por rectángulos interiores y exteriores en $(v,t)$, en una malla fija arbitrariamente fina. Se hace por separado para cada rectángulo original, con márgenes positivos para que las formas sigan en los intervalos permitidos. Las dos aproximaciones tienen diferencia arbitrariamente pequeña de área. Una vez probada (2) en esos rectángulos, sus términos principales con máscara uno difieren en lo mismo por (9) de margen o el teorema de los números primos en clases fijas. El encaje funciona por positividad. La condición módulo 6 fija ahora una clase para cada coordenada.

En un rectángulo de $(v,t)$ extraemos de $B_w$ los factores en 2 y 3, que aportan $3^{k-1_{v\text{ primo}}}$. Para cada $\ell\ge5$ hasta $w$ queda, además de los pesos lisos y del de $v$, un factor
$$C_\ell(v)(1-r_\ell(v,t)).$$
Aquí $C_\ell$ reúne las normalizaciones de los primos sustituidos, la constante ordinaria de corrección y, si $v$ es liso, su propia corrección de divisibilidad. El producto $1-r_\ell$ se forma con las exclusiones de raíces en $t$ de los otros primos y las correcciones de divisibilidad de los otros lisos. Así $0\le r_\ell\le1$ y solo puede ser no nulo en a lo sumo tres clases módulo $\ell$, pues los determinantes entre formas dividen 2. Por el cálculo local
$$g_\ell(v):=\mathbb E_{t\bmod\ell} r_\ell(v,t)=1-1/C_\ell(v),\qquad 0\le g_\ell\le3/\ell.$$
Cuando $v$ es primo está en un intervalo proporcional a $n$, de modo que nunca es cero módulo $\ell$ para $n$ grande.

Explicamos el promedio para un término de criba $\prod_{\ell\mid d}r_\ell$ con $d$ libre de cuadrados, de primos entre 5 y $w$, y $d\le L^D$ para $D$ fijo. Conservamos $B_v f$ y cualquier multiplicador de $v$ de tamaño $L^{o(1)}$, en particular $\prod C_\ell$. Si no hay otro liso, el promedio en $t$ se calcula contando clases módulo $6d$. Si hay un solo liso adicional, su coeficiente en $t$ es de valor absoluto uno en estos casos (formas libres o mixtas con $v=h,u$). Se aplica (9) de margen en cada clase. Para el intervalo trasladado dependiente de $v$ se necesita un error cuantitativo uniforme. Se obtiene para prefijos $x\in[c_1 n,c_2 n]$, $0<c_1<c_2$ fijos, por la misma prueba de (9), pues las estimaciones de Harper y el paso por suavizado de parejas con $H=\lfloor n/L^2\rfloor$ tienen constantes uniformes en tal compacto. El error absoluto por clase es $O((n/d)L^{-1+o(1)})$. En consecuencia el término tras sumar en $v,t$ es el correspondiente a
$$\frac{n|I_t|}{6}\prod_{\ell\mid d} g_\ell(v) \tag{3}$$
en la suma de $t$ para $t/n\in I_t$, con error total $O(n^2 d^{-1} L^{-1+o(1)})$, usando $3^{\omega(d)}=L^{o(1)}$.

Queda el caso crítico de dos lisos adicionales. Si se fija $v=P$ en una arista libre $P=x+z$ con ambos sumandos lisos, no queda otro primo que sustituir. Para todo $\ell\ge5$ se tiene $C_\ell=1$, $r_\ell=0$ y solo contribuye $d=1$. Tomamos $t=x$ y sustituimos por turno los dos lisos $x,P-x$ módulo 6 conservando el peso y la máscara de $P$, con error total $O(n^2L^{-1/3+o(1)})$ por la [justificación de C-13](../../research/packets/aristasmixtas/informe.md). Contar $x$ da $n|I_t|/6+O(1)$. El otro caso ocurre en mixtas con $v=p,q$ y $t=h$. Para cada clase de $v$ módulo $6d$ hay a lo sumo $3^{\omega(d)}$ clases de $h$ con peso no nulo. La clase de $u$ queda fijada. Las tres formas están ligadas por $u=v-d' h$ o $u=v-2d'h$, donde $d'=\pm1$ es el signo de la arista. En la suma de cada par de clases sustituimos $S(u)$ y luego $S(h)$ por 1 mediante (1), manteniendo la máscara y los pesos de $v$. Basta restringir $u$ a un intervalo fijo que contenga todas sus posibles posiciones dentro del rectángulo. Los factores $r_\ell$ del término son constantes en el par de clases. El coste total de ambas sustituciones es
$$O\big(d\,3^{\omega(d)}(n/d)^2L^{-1/3+o(1)}\big)=O(n^2d^{-1}L^{-1/3+o(1)}).$$
Contar ahora $h$ por clases da (3) con ese error agregado. No se ha supuesto independencia entre dos indicadores de lisos en cuatro formas.

Para concluir aplicamos la criba por bloques de la sección 4 de octavo. En $w^{2^{-j-1}}<\ell\le w^{2^{-j}}$ el producto de $1-r_\ell$ se acota superiormente por la suma alternada $U_j$ hasta orden $2(K+j)$, con diferencia a lo sumo el simétrico elemental $E_j$ de orden siguiente. El producto global está entre $\prod U_j-\sum_j E_j\prod_{i\ne j}U_i$ y $\prod U_j$. Cada término de las expansiones tiene $d\le w^{\sum_j(2(K+j)+1)2^{-j}}$. Para $K$ fijo el coste agregado dividido por $n^2$ es
$$\ll L^{-1/3+o(1)}(1+\log\log w)\prod_{5\le\ell\le w}(1+1/\ell)=o(1).$$
Los términos principales son las mismas sumas con $r_\ell$ reemplazado por $g_\ell(v)$. Por Mertens, en cada bloque $\sum g_\ell$ es acotada por una constante absoluta $C$ y $\prod(1-g_\ell)$ está acotado inferiormente por una constante positiva. La suma sobre bloques de $C^{2(K+j)+1}/(2(K+j)+1)!$ tiende a cero con $K$, uniformemente en $v,w$. Por ello tras multiplicar por $\prod C_\ell(v)$ ambos extremos tienden a 1, tomando primero $n\to\infty$ y luego $K\to\infty$. El factor total restante es $(36/3^k)3^{k-1_{v\text{ primo}}}/6=6/d_v$, como en (2).

## Del certificado al emparejamiento

Para los residuos módulo 6 promediamos (2) como se indicó. Dada la orientación de un vértice, un tipo liso con $s$ clases tiene capacidad $c_v=\kappa s/6$ en ese lado. Una forma prima tiene capacidad $c_v=1$ antes de seleccionar $A$. Denotemos por $D_v$ la suma de las densidades marginales de todas las aristas que utilizan ese papel de vértice, según su coordenada continua y su lado. En las formas lisas la agrupación de tipos pares e impares es disjunta. La distribución uniforme dentro del tipo y $\log v/L=1+O(1/L)$ en los primos muestran por (2) que, dando peso $WB/L$ a cada arista y sumando los pesos de las mismas aristas si aparecen varias veces, el grado ponderado de un vértice es
$$n D_v(v/n)/c_v$$
salvo discrepancia absoluta total $o(n^2/L)$ en todos los vértices. En efecto, se elige como máscara el signo del error. Las densidades de ambos lados se reparten por mitad. El certificado da $D_v\le c_v$ para lisos y primos libres, y $D_v\le a$ para primos de $J$ en cualquiera de sus tres papeles. Con máscara constante se obtiene masa total ponderada $(T+o(1))n^2/L$ en mixtas y $(F+o(1))n^2/L$ en libres. Aquí $T,F$ designan las masas ya escaladas y aproximadas.

Seleccionamos cada primo de $J$ para $A$ independientemente con probabilidad $a(p/n)$. Solo retenemos aristas que tengan seleccionados todos sus primos de $J$. Dividimos su peso por el producto de las probabilidades correspondientes. Son positivas y acotadas inferiormente en los soportes del certificado. En mixtas los primos $p,q$ son distintos. Así el grado esperado de cada vértice sin selección es el anterior, y en cualquiera de los tres papeles de un primo de $J$, condicionado a su selección, es el anterior dividido por $a$. Las aristas de peso positivo en cada vértice son $O(n)$ y sus pesos son $O(L^3)$. Condicionando cuando haga falta, cada término aleatorio depende de otros $O(1)$ términos, pues si se especifica un segundo primo compartido y su papel se determinan las dos coordenadas por independencia de las formas. Los términos deterministas no contribuyen a la varianza. Como en la sección 5 de octavo, el error absoluto total esperado respecto de las esperanzas condicionales reales es $O((n/L)\sqrt n L^3)=o(n^2/L)$. Para pasar a los objetivos continuos añadimos la discrepancia total de (2), que sigue siendo $o(n^2/L)$ al dividir por probabilidades con mínimo positivo fijo. Las sumas de objetivos de grado sobre los primos seleccionados difieren de su esperanza en $o(n^2/L)$ con probabilidad tendente a uno, por varianza $O((n/L)n^2)$ para los objetivos continuos acotados por $n$. El total de mixtas se puede leer de los grados de clase de $A$ y el de libres de las clases libres. Existe una selección de tamaño $(a_*+o(1))n/L$ que conserva ambas masas ponderadas y tiene exceso total de grado sobre $n$ de tamaño $o(n^2/L)$.

Seleccionamos independientemente las aristas con probabilidad igual a su peso dividido por $CL^3$ para una constante fija suficientemente grande. Escribamos $D=n/(CL^3)$. Por la estimación de desviaciones de parejas, sección 6, se obtiene exceso total sobre $\lceil D\rceil$ de orden $o(Dn/L)$ y beneficio total $(3T+F+o(1))Dn/L$. Se elimina ese exceso perdiendo a lo sumo tres unidades por arista eliminada. Completamos las aristas libres con un vértice privado. El hipergrafo es 4-uniforme y su codegrado es $O(1)$, pues dos vértices en papeles fijos determinan los parámetros y hay un número acotado de asignaciones de papeles. Se aplica la regularización de octavo, sección 5, en $4B'$ copias con $B'>\lceil D\rceil$ primo grande, que aumenta el codegrado a lo sumo en uno. El teorema de Pippenger–Spencer da una coloración con $(1+o(1))D$ colores. Promediando el beneficio de las aristas originales en una copia resulta un emparejamiento de beneficio al menos $(3T+F-o(1))n/L$.

Por tanto el coste en primos libres es como máximo $(\kappa/2+\delta+o(1))n/L$, si se exige $3(\kappa T_0-T)+(\kappa F_0-F)<\delta$, donde $T_0,F_0$ son las masas iniciales para la normalización a uno. Esto se logra con pérdidas menores que $\delta/6$ y $\delta/2$, respectivamente, para cualquier tolerancia prefijada $\delta>0$ en el paso de segmentos a rectángulos. Tomando $\delta<(1-\kappa)/2$ basta la oferta de primos mayores que $n/2$. Se deduce
$$\boxed{\displaystyle \varepsilon_n\ge\frac1{\rho^{-1}(\kappa/\log n)}\quad(0<\kappa<1\text{ fijo},\ n\text{ suficientemente grande}).}$$
El orden de la cota es el mismo que en parejas y octavo. La obstrucción superior aquí probada depende de mantener el centro hasta $n/4$.
