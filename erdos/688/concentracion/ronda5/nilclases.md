# Cancelación de clases desplazadas frente a nilsecuencias

Prueba escrita, ronda 5. Usamos T, [J. Teräväinen, arXiv:2610.03707v2](https://arxiv.org/abs/2610.03707v2), §§3 y 7, y el lema elemental de refinamiento de [lisosUk, §2](../ronda3/lisosUk.md). La idea es extender la concatenación de T a progresiones con **desplazamiento arbitrario en cada módulo**. El resultado permite tratar las clases de primos, las intersecciones de dos clases y los grupos de colores de una cobertura casi sin pérdidas.

## 1. Lema general

Sean $\eta>0$ y $d,D$ enteros positivos fijos (la restricción de integralidad se refiere solo a $d,D$). Para cada entero $N$ tomamos cualquier conjunto $\mathcal A$ de enteros $a$ con
$$N^\eta\le a\le N^{1-\eta},\qquad \min_{p\mid a,\ p\text{ primo}}p\ge N^\eta.$$
Para cada $a$ fijamos residuos $b_a$ y pesos complejos $|w_a|\le1$. Ponemos
$$V(m)=\sum_{a\in\mathcal A} w_a (1_{m\equiv b_a\ (a)}-1/a).$$
Existe $\delta=\delta(\eta,d,D)>0$ tal que, para $N$ suficientemente grande,
$$\boxed{\left|\sum_{m\in J} V(m)F(g(m)\Gamma)\right|\le N^{1-\delta}.}\tag{1}$$
Aquí $J$ es cualquier progresión en $[1,N]$ de módulo $\le N^\delta$, $G/\Gamma$ es una nilvariedad filtrada de grado $\le d$, dimensión $\le D$ y complejidad $\le N^\delta$, $g:\mathbb Z\to G$ polinómica adaptada, $|F|\le1$ y la constante de Lipschitz de $F$ es $\le N^\delta$, en las convenciones de T. No se exige que las clases de distintos módulos sean compatibles por el resto chino.

Trabajamos por contradicción en una sucesión en que los parámetros de módulo, complejidad, constante de Lipschitz e inverso de la correlación normalizada son $N^{o(1)}$. Tal sucesión existe si no vale (1), tomando $\delta\to0$ y $N\to\infty$ por diagonalización. Usaremos $Z$ para cantidades positivas al menos dos y de tamaño $N^{o(1)}$, que se pueden aumentar un número acotado de veces. Se admite pasar a subsucesiones. El grado y la dimensión permanecerán acotados, de modo que las pérdidas polinómicas en $Z$ siguen siendo $N^{o(1)}$.

En cualquier progresión $J$ de paso $\le Z$, la coprimalidad da
$$
\left|\sum_{m\in J} V(m)\right|\le N^{1-\eta},\qquad
\sum_{m\in J}|V(m)|\le 2(1+\log N)|J|+N^{1-\eta}.\tag{2}
$$
Por tanto el tamaño de toda progresión con correlación $\ge N/Z$ es $\ge N/Z$ aumentando $Z$, y un test constante queda excluido. Para toda la prueba basta la cota de norma uno en (2). El peso no está acotado puntualmente por un factor subpolinómico.

## 2. Concatenación con desplazamientos independientes

Supongamos dados un intervalo diádico $(A,2A]$, con $A,N/A\ge N^{\eta/2}$, y al menos $A/Z$ enteros $a$ en él. Para cada uno supongamos que en una progresión
$$m=c_a+a t j,\quad 1\le j\le L_a,\qquad
1\le t\le Z,\quad L_a\ge N/(AZ),\quad |c_a|\le 2N,$$
hay un carácter horizontal no nulo $\chi$ común, de altura $\le Z$, con
$$\|\chi(g(c_a+a t\,\cdot))\|_{C^\infty([L_a])}\le Z.$$
El nombre de carácter horizontal se usa en el sentido de T, como homomorfismo real que toma valores enteros en $\Gamma$. El paso $t$ es común. Demostramos que existe $1\le l\le Z$ con
$$\|l\chi\circ g\|_{C^\infty([N])}\le Z.\tag{3}$$

Escribimos $\chi(g(m))=\sum_{i=0}^d\theta_i m^i$. Al pasar de la base binomial a los monomios y multiplicar por $d!$, para cada $1\le i\le d$ se obtiene
$$
\left\|d!\, (at)^i \sum_{j=i}^d \binom ji c_a^{j-i}\theta_j\right\|
\le Z(A/N)^i,
$$
con norma distancia al entero más próximo. Descendemos en $i$. Si ya hemos conseguido un multiplicador común $l_0\le Z$ con $\|l_0\theta_j\|\le Z/N^j$ para $j>i$, al multiplicar la fórmula por $l_0$ esos términos son enteros salvo $O(Z(A/N)^i)$ por $|c_a|\le2N$. Por tanto $\|\alpha a^i\|\le Z(A/N)^i$ para todos los enteros elegidos, con $\alpha=l_0d!t^i\theta_i$. El lema de refinamiento de [lisosUk, §2](../ronda3/lisosUk.md) proporciona $r\le Z$ con
$$\|r\alpha\|\le Z/N^i.$$
La prueba de ese lema por diferencias solo usa que el número de éxitos sea al menos $A/Z$, que $A$ tenga tamaño de potencia positiva, que el error sea menor que una potencia negativa fija y que $Z=N^{o(1)}$. En particular sirve en este régimen subpolinómico general. Tomando $l_0=1$ para empezar y luego $l_0\leftarrow r l_0d!t^i$ en cada paso, obtenemos (3) por conversión de vuelta a la base binomial. La misma conclusión se aplica simultáneamente a cualquier lista fija de caracteres, multiplicando sus denominadores. Solo se usó la cota $O(N)$ de los desplazamientos, sin congruencia alguna entre ellos.

## 3. Descenso en el paso de la nilvariedad

Supongamos una correlación de tamaño $\ge N/Z$ en $J$. Se conserva siempre este formato, aumentando $Z$ cuando haga falta. Si el paso es cero hay contradicción con (2). En paso $s\ge1$ hacemos la reducción vertical de T, lema 3.10, con $k=d+1$, sobre $[1,N]$ y peso $1_J V/(4+4\log N)$. Aunque el enunciado de T pide peso acotado por uno, su demostración en pp. 10–11 vale literalmente para peso de **media de valores absolutos a lo sumo uno**. En efecto usa la cota al emparejar el error uniforme $\|E\|_\infty\le\rho/100$ de la expansión de Fourier vertical, y entonces basta $\mathbb E|1_J V|/(4+4\log N)\le1$. El paso a cocientes y la extracción de una frecuencia por la desigualdad triangular no usan cota puntual del peso.

La frecuencia cero reduce el paso y permite continuar. En frecuencia no nula tenemos, tras pasar al cociente y reutilizar las letras, un nilcarácter vertical de frecuencia no nula de tamaño $\le Z$ con $G_{(s)}$ unidimensional. Conservamos grado, dimensión y costes permitidos en el sentido de cotas superiores. Escribamos $\phi(m)=F(g(m)\Gamma)$, y supongamos que $J$ tiene paso $t$.

Al expandir $V$ ocurre uno de dos casos.

* Si la parte constante en $m$ aporta al menos la mitad en módulo, entonces $|\sum_{m\in J}\phi(m)|\ge N/Z$ porque $\sum_{a\in\mathcal A}1/a\le1+\log N$. Podemos escribir $J=c+t[|J|]$. El argumento siguiente para obtener caracteres locales se aplica una sola vez. La extrapolación a todo $[1,N]$ se hace por el mismo descenso de §2, directamente con $a=1$, $|J|\ge N/Z$ y sin lema de refinamiento, porque ya se tiene el error $Z/N^i$ para cada coeficiente tras retirar los superiores.
* En otro caso, por las cotas triviales de cada progresión y partición diádica, algún intervalo $(A,2A]$ contiene al menos $A/Z$ módulos para los que
$$\left|\sum_{m\in J,\ m\equiv b_a\ (a)}\phi(m)\right|\ge N/(AZ).$$
En detalle, algún bloque aporta $\ge N/Z$ de suma de módulos, cada sumando es $\le N/A+1$ y hay a lo sumo $2A$ sumandos. Cada progresión es de la forma $c_a+at[ L_a ]$ por coprimalidad, con $|c_a|\le2N$, $L_a\ge N/(AZ)$. Se satisfacen las condiciones de tamaño de §2.

En ambas alternativas, el promedio sin peso de $\phi$ en cada progresión retenida es de módulo $\ge1/Z$. Usamos T, teorema 3.13, con una variable, sobre el polinomio compuesto con esa progresión. La alternativa de longitud corta no es posible. Precisamos aquí la información de la **prueba de T en p. 13**, justo antes de su invocación del lema 3.12. El teorema de Leng empleado allí produce una lista linealmente independiente de caracteres horizontales no nulos, de número $\le D$, altura y norma $C^\infty$ sobre el polinomio local $\le Z$, cuyo núcleo común tiene paso a lo sumo $s-1$. Esto último se sigue de (3.10) de T y de que el grupo $G_{(s)}$ es unidimensional con frecuencia no nula. Hay a lo sumo $Z$ listas posibles, porque los caracteres tienen coordenadas enteras de altura $\le Z$ en dimensión acotada. En la segunda alternativa se conserva una lista común para $\ge A/Z$ módulos.

Por §2 o la extrapolación de la primera alternativa, después de multiplicarlos por enteros $\le Z$, los caracteres de la lista tienen norma $C^\infty$ global $\le Z$ sobre $g$. Permanecen independientes con el mismo núcleo común, al entenderlos como homomorfismos reales. T, lema 3.12, da una factorización
$$g=\epsilon g_*\gamma\quad\text{en }[1,N]$$
a través de ese núcleo conectado racional, de paso menor, con parámetros $\le Z$. El factor racional es periódico módulo $\Gamma$ de período $\le Z$ y $\epsilon$ es suave en el sentido de la definición 3.7 de T.

Volvemos a la correlación con $1_J V$. En progresiones obtenidas fijando la clase del período y cortando en intervalos de longitud $\le N/Z$ suficientemente cortos, congelamos $\epsilon$ con error uniforme en el test menor que la correlación dividida por $10N(1+\log N)$. Es posible por la suavidad, el coste Lipschitz y la invariancia a derecha de la métrica. Por (2) el error total es menor que media correlación. Hay $\le Z$ piezas, con módulos $\le Z$. Alguna conserva correlación $\ge N/Z$. En esa pieza usamos el niltest sobre el subgrupo con red conjugada descrito en [lisosUk, §4](../ronda3/lisosUk.md), por el argumento de T en (7.12)–(7.13), pp. 48–49. La complejidad y el coste Lipschitz siguen siendo $\le Z$ porque la dimensión y el grado no crecen y las pérdidas son potencias acotadas de los parámetros anteriores. Esto completa el descenso. Al cabo de a lo sumo $d$ reducciones se contradice (2), probando (1).

## 4. Consecuencias para la cobertura

Supongamos una sucesión de cortes $c_n\to1/e$ y una cobertura salvo $o(n)$ posiciones. Escribamos $P_n$ para los primos admisibles, $R_p$ para su clase elegida y $W=o(n)$ para el exceso de incidencias sobre la unión. Ninguna regla de elección de clases se presupone.

### 4.1. Colores con normas de Gowers pequeñas

En cada sitio cubierto elegimos uno de los primos incidentes, arbitrariamente en caso de empate, y lo llamamos $\pi(m)$. Ponemos $\pi(m)=0$ en los huecos. Para pesos complejos $|w_p|\le1$ cualesquiera y $w_0=0$ se cumple para cada orden fijo $k\ge2$,
$$
\boxed{\left\|w_{\pi(m)}-\sum_{p\in P_n}\frac{w_p}{p}\right\|_{U^k([1,n])}=o(1).}\tag{4}
$$
La estimación es uniforme en todos los pesos, incluso elegidos con conocimiento de la cobertura y de los desempates.

En efecto la diferencia respecto del peso sin desempatar $\sum w_p1_{R_p}$ tiene suma absoluta $\le W$. Fijamos $\eta>0$ arbitrariamente pequeña y omitimos los primos $p>n^{1-\eta}$, pagando $O(\eta)+o(1)$ de error en media por Mertens y $\pi_{\rm primos}(n)=o(n)$. Para los restantes aplicamos (1) con $N=n$, $a=p$. Así la correlación de la función en (4) con cualquier nilsecuencia acotada por uno de grado, dimensión y complejidad fijas es $o(1)$, tomando primero límite superior en $n$ y luego $\eta\to0$. Si fallara (4), la función dividida por tres, acotada por uno, daría por T, lema 3.9, una correlación de tamaño fijo con una de esas nilsecuencias, imposible.

En particular, en cualquier partición finita de los primos en familias, el color que indica la familia de $\pi(m)$ tiene las frecuencias conjuntas esperadas en todo patrón lineal de complejidad finita fijo. Precisamente, sean $L_1,\ldots,L_t$ formas afines enteras fijas en $l$ variables con partes lineales no nulas e independientes dos a dos. Sobre una caja fija dilatada por $n$ en la que todas las imágenes pertenezcan a $[1,n]$ salvo fronteras, la media de $\prod_{i=1}^t w_{i,\pi(L_i)}$ es
$$\prod_{i=1}^t\sum_{p\in P_n}w_{i,p}/p+o(1).$$
Para justificar la localización, basta recortar las cajas por dentro con pérdida de volumen tan pequeña como se quiera y aproximar sus indicadores en un ciclo primo de longitud $Cn$ a $2Cn$ por polinomios trigonométricos de grado fijo con error medio arbitrariamente pequeño. Se toma $C$ fijo suficientemente grande para evitar vueltas en todas las formas sobre las cajas. Extendemos los pesos por cero fuera de $[1,n]$, y el término constante por esa constante multiplicada por el indicador. Los cubos modulares de cada factor se elevan a cubos enteros, pues diferencias paralelas de tamaño $\le n$ iguales módulo el primo ya coinciden como enteros. Al telescopar el producto, cada término con factor centrado se acota por su norma de orden $\max(2,t-1)$ salvo constantes. En efecto una fase lineal en las variables puede incorporarse como producto de caracteres, uno por cada miembro de una base de formas. Si la base extiende las formas presentes usando coordenadas auxiliares, promediar en el núcleo común anula los caracteres no triviales allí. Para los restantes se reparte la fase entre las formas originales y se aplica Cauchy sucesivamente en el núcleo de cada forma no marcada, como en [transferencia, §3](../ronda3/transferencia.md). La independencia de dos en dos asegura incrementos uniformes en la marcada. Para $t=1,2$ basta la cota de coeficientes de Fourier por $U^2$. Esto prueba la fórmula, primero con error fijo arbitrariamente pequeño y luego en el límite. Por aproximación por cajas vale también sobre dominios acotados de frontera de medida cero donde las formas están dentro del intervalo tras dilatar.

### 4.2. Medidas de pares y filas individuales

Sea $S$ cualquier familia de los primos admisibles hasta $n^x$ con $1/e<x<1/2$ fijo y masa $s$ separada de cero. Para $d_S=\sum_{p\in S}1_{R_p}$ ponemos $Y=d_S(d_S-1)/s^2$. Aplicamos (1) con los módulos $a=pq$ de primos distintos de $S$ y pesos arbitrarios de módulo $\le1$ por par no ordenado. Los módulos son distintos por factorización única, las clases son las del resto chino y la condición de tamaño vale con $\eta>0$ suficientemente pequeña en función de $x$. Con todos los pesos iguales a uno resulta
$$
\left|\frac1n\sum_{m=1}^n (Y(m)-1) F(g(m)\Gamma)\right|\ll n^{-\delta}
$$
para algún $\delta>0$ y costes como en §1, reduciendo $\delta$ para absorber $\sum_{p\in S}1/p^2$. La conclusión de cancelación $o(1)$ se transmite por [triples, §5](triples.md) al peso común $f^2$ de los centros de gran multiplicidad y a cualquier recorte de pérdida $o(n)$, sin concluir de ello una cota para las propias normas de Gowers de esos pesos no acotados.

Incluso se puede elegir un test distinto para cada fila. Sea $q\le n^{1-x-\tau}$ un primo con $\tau>0$ fijo y elijamos **cualquier** clase módulo $q$. Enumerando sus $N=n/q+O(1)$ sitios $m_i$ en orden creciente, cada $p\in S\setminus\{q\}$ induce una clase de índices módulo $p$, con $N^\eta\le p\le N^{1-\eta}$ para alguna $\eta>0$ fija. Por (1)
$$
\left|\frac1N\sum_{i=1}^N \left(\sum_{p\in S\setminus\{q\}}w_p(1_{R_p}(m_i)-1/p)\right) F_q(g_q(i)\Gamma_q)\right|\ll N^{-\delta}.
$$
El test y los pesos pueden depender de la fila y de todas las clases. Si se usan las clases elegidas de una subfamilia admisible de tales $q$ y $w_p=1$, la parte de los índices con al menos un acierto de $S\setminus\{q\}$ tiene densidad $o(1)$ en cada fila salvo por una familia de módulos de masa $o(1)$. En efecto la suma de esos índices sobre todas las filas no supera $2W$, pues solo cuentan sitios de grado global al menos dos y en ellos el número de incidencias es a lo sumo dos veces la redundancia. Así, dentro de casi todas esas filas la medida de impactos sería simultáneamente de soporte de densidad evanescente y de media macroscópica frente a los tests indicados.

**Alcance.** No se ha estimado la norma de Gowers de un grado sin desempatar. El resultado para colores describe sistemas fijos de formas y no permite condicionar, por ejemplo, a que la diferencia entre dos posiciones sea un primo específico que acierta en ambas. Por sí solo no rompe la cota $1/e$.

## 5. Un par de colores paralelos también puede entrar como una sola función

En los patrones de §4.1 la independencia de dos en dos impide introducir a la vez dos argumentos que difieran en una constante. En los primos pequeños hay una extensión. Sea $\mathcal P$ el conjunto de primos admisibles hasta $\sqrt n$. Tomemos dos funciones de los primos $\alpha,\beta$, de módulo $\le1$, extendidas por cero fuera de $\mathcal P$, con
$$\sum_{p\in\mathcal P}\frac{\alpha(p)}p=o(1).$$
Para todo entero $h$ con $0<|h|<n$, incluso dependiendo de los datos,
$$
\boxed{\|\alpha(\pi(m))\beta(\pi(m+h))\|_{U^k([1,n])}=o(1),}\tag{5}
$$
poniendo cero si $m+h$ sale del intervalo. Vale también para traslación cíclica, al partir en sus dos intervalos. Así, en cada lugar de un patrón de §4.1 podemos insertar un par desplazado con un color centrado en uno de los dos argumentos. La frecuencia media del producto se anula tan pronto como haya un par de este tipo. La condición de centrado importa porque [afinidad](afinidad.md) no descarta correlaciones negativas de los indicadores sin centrar.

**Prueba.** Escribamos $D_\alpha(m)=\sum_{p\in\mathcal P}\alpha(p)1_{R_p}(m)$ y análogamente para $\beta$. Afirmamos que
$$\|D_\alpha-\alpha(\pi)\|_2=o(1),\qquad \|D_\beta\|_2=O(1).$$
La segunda cota es inmediata por el resto chino. Para la primera aproximamos $\alpha$ por funciones constantes en una partición de su imagen en un número acotado de celdas de diámetro $\epsilon$ fijo. El coste en la norma es $O(\epsilon)$ por la segunda cota. Para cada familia $T$ de la partición su grado es
$$d_T=1_{\pi\in T}+t f+o_{L^2}(1)$$
por (3) de afinidad, pues los indicadores de unión y de asignación difieren en $o(n)$ puntos de multiplicidad al menos dos. Al sumar, el coeficiente de $f$ es $O(\epsilon)+o(1)$ por el centrado. Hacer tender $\epsilon$ a cero demuestra la afirmación. Por Cauchy, el producto en (5) puede sustituirse en media absoluta por $D_\alpha(m)D_\beta(m+h)$ con coste $o(1)$. En efecto primero se sustituye $\beta$ por $D_\beta$ frente al factor acotado, pagando $W/n$, y luego se aplica la primera cota cuadrática.

Cortamos los primos en $n^{1/2-\epsilon}$ con error de media absoluta $O(\sqrt\epsilon)+o(1)$ por la cota cuadrática del tramo eliminado, que es $O(\epsilon)+o(1)$ para el cuadrado de la norma. Las diagonales $p=q$ cuestan $o(1)$ porque deben dividir a $h$. Para cada par ordenado $p\ne q$ queda una clase módulo $pq$ por el resto chino. Aplicamos (1) dos veces separando $p<q$ y $p>q$ sobre el intervalo donde se encuentran ambos argumentos, con parámetro $\eta$ suficientemente pequeño respecto de $\epsilon$. El término principal de los pesos tiene módulo $O(\epsilon)+o(1)$ por la condición de centrado y la suma despreciable de recíprocos cuadrados. Concluimos que toda correlación de (5) con nilsecuencias de complejidad fija tiende a cero. La función inicial es acotada y el teorema inverso da (5).
