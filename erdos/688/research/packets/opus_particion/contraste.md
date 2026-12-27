# B-256 · Qué se puede deducir de los vecinos de un color único

27 de diciembre de 2026 UTC. Orquestador. Base `1763456d7ac9d6ebb4321264523d1ebaf5b90473`, copia `ecac594b63c4bbe0283b3f9934cb1e50ac011c30`, versiones 82/13/143. El [original](informe.md), SHA-256 `ba4be14fa7a620a453e2cef543ee0d38940cc08fbacff2092e4e69e47e19b0ca`, se conserva sin alterar. El [primer intento](limite_salida.json) agotó su salida. El [registro del turno completado](registro.json) identifica la selección de Opus 5.6 y toda la salida de Opus 5. Las once [huellas de entrada](informe.sha256) coinciden en la copia de reserva.

**Resultado del contraste.** En el problema real sí hay una cota en la otra dirección para los vecinos del §4 del original. Se deduce de [B-211](../ecos_traslados/alcance.md). Al corte crítico hay al menos $0{,}022659$ pares de colores vecinos de producto admisible por sitio, si la pérdida es sublineal. La cota superior es $0{,}172575$. No se conoce la igualdad con el valor del modelo producto en ese desplazamiento concreto.

El §3 de esta nota demuestra además una ley para **todos salvo un número acotado de desplazamientos a cada tolerancia fija**, incluidos los productos que cruzan la raíz. Los sitios que se observan son los de grado exactamente uno de la asignación original. No se usa un segundo momento de las clases superiores. Las dos afirmaciones son condicionales a una pérdida que tiende a cero. No hay mejora demostrada de $1/e$.

## 1. Escenario

Sea $1/3<c_n<1/2$ con $c_n\to 1/e$. En $I=\{1,\ldots,n\}$ se elige una clase por primo $n^{c_n}<p\le n$. Usamos $X_p$ para su indicador, $D=\sum_p X_p$, $Y_p=X_p 1_{D=1}$ y $w=\mathbb E(D-1)_+$, siendo $\mathbb E$ la media uniforme. $X_A,Y_A$ denotan sumas sobre etiquetas de $A$, $s_A=\sum_{p\in A}1/p$, $\theta_A=\mathbb E(X_A-Y_A)$. Se cumple para todo subconjunto y para toda asignación
$$
 \mathbb E X_A=s_A+O(|A|/n),\qquad \sum_p\theta_{\{p\}}=\mathbb E D1_{D\ge2}\le 2w.
$$
Para una sucesión de casi coberturas en esos cortes se tendría $w=o(1)$ por el balance exacto de incidencias y Mertens. Llamamos $L$ a los primos de la selección hasta $\sqrt n$ y $R$ a los que están entre $\sqrt n$ y $n^{1-c_n}$. Escribimos
$$
 \mathcal C=\{(p,q): p\ne q,\ pq\le n\},\qquad
 \kappa_n=\sum_{(p,q)\in\mathcal C}\frac1{pq}.
$$
Siempre se cuentan pares **ordenados** de las etiquetas seleccionadas. La estimación $\pi(x)\ll x/\log x$ da $|\mathcal C|\ll n/\log n$, sumando $\pi(n/p)$ para $p\le n^{1-c_n}$ de masa recíproca acotada. Los primos de los pares compatibles son de $L\cup R$ y uno al menos es de $L$. Por Mertens y aproximación por escalones,
$$
 s_L\to s_0=1-\log 2,\quad
 \kappa_n\to\kappa=s_0^2+2\int_{1/e}^{1/2}\log(2-2t)\frac{dt}t
 \in(0{,}17257450784,0{,}17257450786).
$$
En efecto, para cada $p\in L$ se suma sobre $\sqrt n<q\le n/p$, con error uniforme $O(1/\log n)$ en la masa recíproca. La contribución inferior descuenta la diagonal $\sum_{p\in L}p^{-2}=o(1)$. El [control](verificar.py) usa una serie racional con resto para los decimales. El valor de Simpson del original está dentro de la tolerancia declarada.

## 2. Un solo desplazamiento

Para $h=1$, en el intervalo sin vuelta, tenemos
$$
 0{,}022659<
 \sum_{(p,q)\in\mathcal C}\mathbb E Y_p(x)Y_q(x+1)
 <0{,}172575                                                        \tag{1}
$$
eventualmente si $w=o(1)$. Aquí extendemos los indicadores por cero. La parte de arriba se deduce de $Y_p\le X_p$ y del recuento en un intervalo para dos primos, con error agregado $O(1/\log n)$.

Para la parte de abajo basta $L$. Trabajamos por un momento en el ciclo de tamaño $n$. Al final se pierde a lo sumo $1/n$ en una suma de productos de $Y$. Pongamos $U=1_{X_L>0}$ y $g=X_L-U$. Como $Y_L\le U$ y $\mathbb E(U-Y_L)\le2w$, la correlación de dos $Y_L$ difiere de la de dos $U$ en $O(w)$. Para toda traslación cíclica $h$ distinta de cero, representada entre 1 y $n-1$, se cumple
$$
 \mathbb E Y_L(x)Y_L(x+h)=s_L^2-\mathbb E g(x)g(x+h)
              +O\left(w+1/\log^2 n+n^{-c_n}\right).                  \tag{2}
$$
En efecto la diagonal de $X_L$ solo contribuye si $p\mid h$ o $p\mid n-h$, lo que afecta a lo sumo a cuatro primos por $c_n>1/3$. Los no diagonales tienen a lo sumo dos errores de redondeo por pareja al cortar donde se vuelve al principio. Los términos $U g$ cruzados tienen media a lo sumo $w$. Eliminar los productos de $Y_p$ por la misma etiqueta cuesta también $O(n^{-c_n})$.

Se aplica [B-211 §4, (13)](../ecos_traslados/informe.md) al conjunto $L$. Se cumple $n^{u_0}<p\le\sqrt n$ con un $u_0>1/3$ fijo para $n$ grande, $|L|^2/n=o(1)$, $s_L\to s_0\in[0{,}30685281,0{,}30685282]$ y $\mathbb E g\le w\to0$. La traslación de uno tiene orden $n\ge3297$ eventualmente. Ese resultado revisado da $\limsup \mathbb E[g(x)g(x+1)]/s_L^2<0{,}75935$. Por (2) el límite inferior del término de interés en (1) es al menos $s_0^2(1-0{,}75935)>0{,}022659$. Vale de igual forma para $0<|h|=o(n)$, pues el orden cíclico es entonces al menos $n/|h|$ y se pierden $o(n)$ parejas de colores únicos al retirar la vuelta.

**Comprobación independiente de la existencia de un margen.** Se puede prescindir de la constante de B-211. Para un $h$ de orden creciente sea $r_j=\mathbb E g(x)g(x+jh)$. Se tiene $r_0=s_L^2+o(1)$ por el segundo momento factorial y $\mathbb E g\le w=o(1)$. El promedio cuadrático de $X_L-s_L$ a lo largo de $m$ traslaciones consecutivas, con $m$ fijo, satisface
$$
 \mathbb E\left(\sum_{i=1}^{m}(X_L(x+ih)-s_L)\right)^2=m s_0+o(1).
$$
Esto sale de los mismos recuentos de pares. Al sustituir $X_L=U+g$, el término de $U-s_L$ al cuadrado es no negativo y los productos cruzados son $O(m^2 w)$. Por tanto
$$
 r_0+2\sum_{j=1}^{m-1}(1-j/m)r_j\le s_0+o(1).
$$
Como $r_j\ge0$, dejando $m$ crecer tras tomar límite superior se obtiene $\limsup(r_1+r_2)\le(s_0-s_0^2)/2$. La desigualdad triangular de la norma dos para $g(x)-g(x+2h)$ da $r_0-r_2\le4(r_0-r_1)$. Combinadas, dan $\liminf(r_0-r_1)\ge(5s_0^2-s_0)/10>0{,}016$. Así se refuta, incluso sin la cota más fina, que los datos aritméticos y la casi partición permitan que **todos** los vecinos sean incompatibles.

## 3. Una condición simultánea para todos los desplazamientos y todos los pares compatibles

### 3.1. Enunciado

Sean $\mathcal K\subset\{1-n,\ldots,n-1\}$, $K=|\mathcal K|\ge1$, elegidos **después** de las clases, y $R_*=\min(\sqrt K,\log n)$. Definimos las cantidades en el intervalo ordinario, sin vuelta,
$$
 \Delta(h)=\sum_{(p,q)\in\mathcal C}
 \left|\mathbb E Y_p(x)Y_q(x+h)-\frac{1-|h|/n}{pq}\right|.
$$
Para toda elección de las clases y $n$ suficientemente grande se tiene
$$
 \boxed{\quad \frac1K\sum_{h\in\mathcal K}\Delta(h)
       \ll w+\frac{1+\log R_*}{R_*}.\quad}                              \tag{3}
$$
La constante es uniforme si $c_n$ recorre un compacto de $(1/3,1/2)$. No es necesario cubrir. Si $w\to0$, a cada $\epsilon>0$ fijo hay a lo sumo $O(\epsilon^{-2}\log^2(2/\epsilon))$ desplazamientos con $\Delta(h)\ge\epsilon$, para $0<\epsilon<1$ y $n$ suficientemente grande en función de la sucesión y la tolerancia. En particular para **cualquier** $K\to\infty$ la media de (3) tiende a cero. No se afirma que $h=1$ quede siempre fuera del conjunto excepcional.

En (3) el valor absoluto se toma por pareja de etiquetas. Por tanto se permiten sucesos diferentes en las parejas para cada desplazamiento, incluso escogidos después de las clases. El mismo enunciado vale si se conserva un solo color arbitrario por sitio no vacío en lugar de exigir que haya uno solo, porque disminuye cada pérdida frente al recuento de las incidencias. No hay un supuesto de grado máximo en $R$.

### 3.2. Reducción a pérdidas positivas

Con $X$ en lugar de $Y$, la discrepancia del intervalo sin vuelta es $O(1/\log n)$, pues cada pareja distinta aporta un error de a lo sumo $1/n$. La diferencia de productos $X_p X_q-Y_pY_q$ es no negativa. Por ello se puede acotar su suma por la del ciclo de tamaño $n$, donde también se incluye el tramo que vuelve al comienzo. En el ciclo hay a lo sumo dos desfases que dan el mismo resto para $h\in\mathcal K$. Trabajaremos allí con la media sobre la lista de $K$ traslaciones, repeticiones incluidas.

Sea $\mathcal B$ cualquier unión disjunta de rectángulos $A_i\times B_i$ con $A_i\subseteq L$, $B_i\subseteq R$, $pq\le n$ en cada rectángulo. Denotamos por $F_{\mathcal B}(h)$ la suma de $\mathbb E(X_p(x)X_q(x+h)-Y_p(x)Y_q(x+h))$ sobre $\mathcal B$ en el ciclo. Por los recuentos en dos intervalos,
$$
 \sum_{(p,q)\in\mathcal B}\mathbb E X_p(x)X_q(x+h)
   \le \sum_i s_{A_i}s_{B_i}+O(1/\log n).
$$
En la suma con $Y_pY_q$ podemos sustituir el primer $Y$ por $X$ con un coste total a lo sumo $2w$. En efecto, para cada $p$ todos los $Y_q(x+h)$ suman a lo sumo uno. Este coste se paga **una sola vez** aunque se descomponga la región en muchas escalas. También
$$
 \sum_i s_{A_i}|s_{B_i}-\mathbb E Y_{B_i}|
 \le s_L\left(2w+|R|/n\right)
$$
por disjunción de los rectángulos y la cota de redondeo por primo. Con
$$
 U_A(z)=K^{-1}\sum_{h\in\mathcal K}X_A(z-h)-s_A
$$
obtenemos por traslado de $x$
$$
 K^{-1}\sum_{h\in\mathcal K}F_{\mathcal B}(h)
 \ll w+1/\log n+\sum_i|\mathbb E U_{A_i}Y_{B_i}|.                       \tag{4}
$$
En esta sección $U_A$ denota un promedio centrado y no un indicador de unión.

### 3.3. Segundo momento solo del lado de los primos pequeños

Si $A_i$ son disjuntos en $L$, entonces
$$
 \sum_i\mathbb E U_{A_i}^2\ll K^{-1}+(\log n)^{-2}.                     \tag{5}
$$
Para verlo, expandimos los dos promedios en $h,h'$. Para $p\ne q$ y una pareja de traslaciones, el error de $1/(pq)$ en la media es a lo sumo $2/n$. Se suman a lo sumo $|L|^2$ parejas sobre todos los bloques. Si $h=h'\bmod n$, la suma de las diagonales es a lo sumo $s_L+O(|L|/n)$ y hay a lo sumo $2K$ elecciones ordenadas. En caso contrario, si $a\in[1,n-1]$ es la diferencia reducida, solo importan los primos que dividen $a$ o $n-a$. Su coste conjunto es $O(n^{-c_n})$. Los términos negativos de las diagonales al centrar se pueden omitir en una cota por arriba. Los errores en la media de $X_{A_i}$ cuestan a lo sumo $O(s_L|L|/n)$. Todo ello da (5), pues $|L|\ll\sqrt n/\log n$.

Si en una sublista de rectángulos son disjuntos los $A_i$ entre sí y los $B_i$ entre sí, Cauchy y (5) dan
$$
 \sum_{i\text{ en la sublista}}|\mathbb E U_{A_i}Y_{B_i}|
 \le \left(\sum_i\mathbb E U_{A_i}^2\right)^{1/2}
      \left(\sum_i\mathbb E Y_{B_i}^2\right)^{1/2}
 \ll K^{-1/2}+1/\log n .
$$
En esta fórmula ambas sumas del lado derecho se restringen a la sublista. El segundo factor es a lo sumo uno por la exclusividad de los colores. Es aquí donde no se podría sustituir $Y_{B_i}$ por $X_{B_i}$ sin aportar una estimación adicional.

### 3.4. Frontera del producto

Para cada $p\in L$ se usa la coordenada $(\log_n p-c_n)/(1/2-c_n)$ y para $q\in R$ la coordenada $(1-\log_n q-c_n)/(1/2-c_n)$. Ambas pertenecen a $[0,1]$ y $pq\le n$ equivale a que la primera no supere a la segunda. Se divide el intervalo en mitades, asignando los puntos frontera siempre a la mitad derecha y dejando incluido el extremo uno. El producto entre etiquetas de la mitad izquierda para $p$ y de la derecha para $q$ es un rectángulo admisible. Repetimos en las dos mitades para las parejas que sigan juntas, hasta profundidad $m=\lfloor\log_2 R_*\rfloor$.

Los rectángulos son disjuntos como conjuntos de pares en todas las escalas. Dentro de cada nivel se cumple la doble disjunción de §3.3. En los bloques finales no separados, la masa recíproca de un lado por bloque es $O(2^{-m}+1/\log n)$ por Mertens, uniformemente en los extremos. La masa de los pares compatibles que quedan allí es por tanto $O(2^{-m}+1/\log n)$ en total. Su pérdida se acota por esa masa más $O(1/\log n)$ de redondeos. En (4) se pagan $m$ veces las cotas del §3.3. Para el triángulo con el primo alto en el primer sitio se sustituye $\mathcal K$ por $-\mathcal K$ y se cambian los índices.

Finalmente en $L\times L$ se usa un rectángulo. Al quitar la diagonal la pérdida solo disminuye. Al contar los productos de $X$ en él, la diagonal cuesta $O(1/K+n^{-c_n})$ en media, separando el desplazamiento cero, de la misma manera que en (5). Los demás pasos de (4)–(5) valen sin cambio. Así se obtiene (3), incluida la retirada de la vuelta de §3.2. Su consecuencia sobre el número de excepciones resulta tomando una lista de $\lceil C\epsilon^{-2}\log^2(2/\epsilon)\rceil$ de ellas, primero con $C$ fijo suficientemente grande y después $n$ grande, de modo que $w$ sea pequeño y $\log n\ge\sqrt K$.

**Vínculo con el problema.** Si para alguna tolerancia fija se demostrase que toda casi cobertura crítica exige una cantidad no acotada de esos desplazamientos excepcionales, (3) la excluiría. El desplazamiento cero siempre es excepcional para un umbral suficientemente pequeño y solo da una excepción. Para concluir una mejora de $1/e$ bastaría excluir toda sucesión con $c_n\to1/e$ y $o(n)$ huecos. De lo contrario podrían elegirse cortes $1/e-1/j$ en tamaños crecientes con menos de $n/j$ huecos. Esta implicación usa la monotonía al añadir primos y no requiere que se alcance el supremo.

## 4. Otras precisiones sobre el informe

### 4.1. El alcance real de la prueba lineal

Para $a_p\in\{1,\ldots,p\}$ el número de sitios de la clase es $1+\lfloor(n-a_p)/p\rfloor$. La fórmula del lema 1 exige este convenio o uno equivalente. Los dos primeros momentos del lema 2 tienen los términos de error allí indicados, así que la comparación con Poisson es asintótica. El lema 3 solo demuestra que la intersección de tres clases tiene a lo sumo un sitio. Incluso la variación con las clases se verifica aparte. Con todos los residuos cero no hay ternas, y con todos los residuos uno en $[1,n]$ hay una en cada triple de primos de la franja. Esto no demuestra libertad para prescribir la distribución del tercer momento.

Para la prueba lineal escribimos $s=\sum_{p\in\mathcal P}1/p$ a tamaño finito. Los puntos 1 y 2 del teorema A son válidos en sus dominios. La primera desigualdad del punto 3, $\Gamma(\varphi)\le(s-1)\sum_x\varphi(x)$, es correcta. La segunda solo da $n(s-1)$ si $s\ge1$ y $\varphi\le1$. Para $s<1$ el signo cambia y la sola cota superior para $\varphi$ no controla la suma. Por ejemplo para $c=2/5$ fijo y $n$ grande, $\varphi=0$ da $\Gamma=0>\eta n$. Incluso tomando $\varphi=-M$ constante se obtiene $\Gamma=M(n-\sum_p\lceil n/p\rceil)$ arbitrariamente grande al crecer $M$, pues la capacidad máxima es menor que $n$ en ese caso. Para $|\varphi|\le1$ siempre se tiene $\Gamma\le n|s-1|$. Este es $o(n)$ si $c_n\to1/e$, sin exigir el signo de $s-1$.

Hay una descripción exacta de esta última prueba. Para cada primo se permiten pesos de probabilidad en sus residuos y se denota por $d_x$ la carga resultante. Sea $\mathcal D$ el compacto convexo de esos vectores. Para todo $M\ge0$,
$$
 \max_{-M\le\varphi\le1}\Gamma(\varphi)
   = \min_{d\in\mathcal D}\sum_x \big((d_x-1)_+ + M(1-d_x)_+\big).       \tag{6}
$$
En efecto $\Gamma(\varphi)=\min_{d\in\mathcal D}\langle d-1,\varphi\rangle$, por elección separada en cada primo. El minimax bilineal finito en productos de politopos compactos permite intercambiar mínimo y máximo, y el máximo para $d$ fijo es coordenada a coordenada. Puede verse directamente por dualidad lineal tomando como estrategias puras las elecciones de clases y los vértices de la caja de pruebas. Para $M=1$ el coste es la norma uno del error fraccionario. Para $M\to\infty$ se obtiene el mínimo del exceso fraccionario sujeto a cubrir, o $+\infty$ si es imposible. En efecto un coste uniformemente acotado fuerza un déficit total que tiende a cero y, por compacidad, un límite factible de los minimizadores a lo largo de una subsucesión. La cota contraria se obtiene probando con cualquier cobertura fraccionaria. Esto precisa la restricción del argumento lineal. Con residuos uniformes se tiene $d_x=s$ exactamente, mientras que $s=1+\eta+o(1)$ en general.

### 4.2. Extremos, cruces y tamaño del soporte

* El lema B controla sumas de **contribuciones uniformemente acotadas** por incidencia de extremo, no toda estadística que dependa de ellos. El coeficiente $1/2$ en la fórmula fina del original es incorrecto. Se tiene $\sum_p\{n/p\}=(1-\gamma+o(1))n/\log n$ con $\gamma$ de Euler, por [B-220 §2 y su nota](../todas_bandas/nota.md). El mismo término se obtiene con cualquier corte que tienda a $1/e$ al cambiar $o(n/\log n)$ sumandos acotados. La identidad de las cantidades de sitios de grado cero y uno solo describe sus cardinales, no sus posiciones.
* El primer enunciado del lema C es válido con numerador $(\sigma^2+o(1))n$ y denominador $W$. Si $c$ es fijo con $\eta>0$ y hay $o(n)$ huecos, entonces $W\sim\eta n$. En $c=0{,}36$, el cociente límite está entre $4{,}9842$ y $4{,}9843$ y fuerza un grado inferior de al menos cinco. Cuando $\eta\to0$, sustituir $W/n$ por $\eta$ exige controlar el error en relación con $\eta$. En el régimen crítico se obtiene $\max D'\to\infty$ sin esa sustitución, pues $W=o(n)$, y no se obtiene esa tasa en $\eta$.
* En C′ si $D'$ en $H=\{D'\ge2\}$ es comparable a $d\ge2$ y su segundo factorial tiene masa $\sim\sigma^2 n$, entonces $|H|\asymp\sigma^2n/d^2$ y $W'\asymp\sigma^2 n/d$. Pero $W'\le W$ solo da una **cota inferior** para $d$. No hay comparabilidad de $W'$ y $W$ demostrada. Para el recuento mixto, si hay $a$ primos inferiores y $b$ superiores, el número de pares compatibles ordenados por sitio es a lo sumo $a(a-1)+2ab\le2a(a+b-1)$ si $a+b>0$. El factor dos falta en la desigualdad local del original. Se recupera en su conclusión más débil.
* La sustitución de un perfil exactamente equilibrado en $(\ast)$ de la proposición D da la fórmula allí indicada para $d\ge2$. Su segundo término ya es $\ge1/\sqrt{\sigma}>1$ en el rango estudiado. Esto comprueba una limitación de esa cota, sin excluir todos los usos de información de Fourier. Por ejemplo, las estimaciones [B-227](../energia_espectral/alcance.md) y [B-231](../marca_alta/alcance.md) incorporan máscaras y familias disjuntas.
* La afirmación S para la banda del límite $c=1/e$ sería suficiente si hubiera una sola tolerancia menor que $s_0^2/2$ con su $\delta$ fijo. Si $w$ en esa banda fuera menor que $\delta$, todo su segundo factorial estaría en menos de $\delta n$ sitios. Al bajar el corte se conservan las clases de esa banda y su exceso no disminuye. La afirmación S para **cada** tolerancia exige más. Su negación para una tolerancia pequeña no implica que casi toda la masa esté en el conjunto excepcional ni que se pueda cubrir. Por tanto no se justifica tratarla como una reformulación exacta del objetivo.

### 4.3. La prueba de estrés propuesta con el cuerpo finito

En el [modelo de la ronda 8](../../../concentracion/ronda8/campoTernas.md), $n=q^{19}$, $P=q^7$ y hay $m=(q-1)q^6$ etiquetas. A partir de $q\ge5$, antes de la reparación, hay $n/q^2$ sitios de grado $q-1$ y los demás son simples o vacíos. En efecto, para cada parámetro no nulo la primera ecuación determina la etiqueta restante y la segunda queda como una ecuación lineal en el parámetro. Se anulan ambos coeficientes con probabilidad $q^{-2}$ por las dos coordenadas libres $Y,Z$. La reparación añade $B=(q-1)\binom{q^6}2q^5$ sitios de grado dos, cambiando también simples a vacíos, sin tocar las coincidencias anteriores. Por tanto para el conjunto $H$ de **todos** los sitios múltiples de la versión reparada,
$$
 |H|=n/q^2+B,\quad A=(q-1)n/q^2+2B,\quad
 W=(q-2)n/q^2+B,\quad
 \sum_{H}\binom D2=\binom{q-1}2 n/q^2+B=\binom m2 q^5.
$$
Así $|H|\sim n/(2q)$, $A\sim2n/q$, $W\sim3n/(2q)$ y la masa de parejas es $\sim n/2$. La primera densidad propuesta por el original, $1/q^2$, es la del núcleo anterior, que aún soporta por sí solo $\sim n/2$ parejas. Con $\sigma=m/P$, para el conjunto reparado la razón $A/\sqrt{2\sigma n|H|}$ tiende a cero. Sobre el núcleo anterior la razón tiende a $1/\sqrt2$. Por eso importa qué conjunto se usa al comparar con $(\ast)$. La desigualdad del tamiz grande para primos no se aplica automáticamente a este modelo. Estos cálculos comparan solo sus dos lados numéricos. El modelo viola el análogo abstracto de S, sin ser una elección de clases de primos en el intervalo.

## 5. Evidencia y límites de la nota

El [control](verificar.py) usa aritmética entera y racional. Para la integral del §1 se evalúa
$$
 \log(2)(1-\log 2)+\operatorname{Li}_2(1/e)-\operatorname{Li}_2(1/2)
$$
integrando $\log(1-t)=-\sum_{j\ge1}t^j/j$ en un compacto de $[0,1)$, después de dividir por $t$. El resto de $\operatorname{Li}_2(x)=\sum_{j\ge1}x^j/j^2$ tras 51 términos es a lo sumo $x^{52}/(52^2(1-x))$. Para el logaritmo se usa la serie impar de $2\operatorname{arctanh}((x-1)/(x+1))$ y una cola geométrica. El intervalo de $1/e$ se certifica con dos sumas alternadas. El recuento en el cuerpo finito se contrasta para seis tamaños en sus fórmulas cerradas.

Se verificaron 1.701 pruebas lineales por minimización explícita en tres ejemplos, la partición de pares compatibles con 39 rectángulos y 91 pares residuales contando las distintas profundidades, 3.834 comparaciones de desplazamientos en clases reales y 180 estimaciones cuadráticas de (5). En la descomposición finita, para ejercitar también los casos frontera se corta por una mediana en las coordenadas $p,n/q$ en vez de por el centro de un intervalo logarítmico. Se prueba el reparto y la disjunción, no la tasa sobre la masa final. En 1.204 comparaciones la vuelta cíclica aporta una pérdida adicional. La mutación que omite la vuelta da 1 en vez de 2 para $n=143$, $p=7$, $q=11$, $h=-11$.

```sh
d=research/packets/opus_particion
python3 "$d/verificar.py"
python3 -O "$d/verificar.py"
python3 "$d/verificar.py" --self-test
python3 -O "$d/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$d" --allow-no-receipt --strict-warnings
```

Los controles positivos devolvieron cero y los mutantes diez. El filtro estático pasó sin advertencias. El primer cotejo de enlaces se efectuó antes de incorporar el control y se repitió con el fichero presente. La nota contiene pruebas escritas del orquestador, pendientes de revisión independiente. El §2 usa el resultado revisado de B-211 para la constante más fuerte. Los programas no sustituyen esa prueba.

**Ensayo siguiente.** A cada desplazamiento con pérdida de masa de pares compatibles se le pueden asociar las filas en que esa pérdida es grande. El §3 controla los desplazamientos comunes. Para un desplazamiento arbitrario distinto por cada fila, el propio paso de la fila puede conservar la etiqueta, de modo que no se puede extrapolar (3) sin más. Buscar una familia de desplazamientos comunes creciente sobre la que la cobertura y la coherencia de las fases fuercen una pérdida media fija, o descartar esa estrategia por un modelo que conserve la colocación local.
