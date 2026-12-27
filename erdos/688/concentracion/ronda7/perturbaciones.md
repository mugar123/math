# Coberturas con desplazamientos relativos que tienden a cero

## 1. Resultado

Sea $L=\log n$. Para $n$ suficientemente grande, uniformemente en
$$
 9/25\le c\le 1/e-L^{-1/8},
$$
hay una clase $R_p$ por primo $n^c<p\le n$, restringida a $[1,n]$, y una biyección creciente de cada $R_p$ con un conjunto $A_p\subset[1,n]$ tal que

* Los $A_p$ cubren todo $[1,n]$. El grado máximo es $O(L^{0,48})$.
* Para los activos $p\le P=n^{1-c}$ cada acierto se mueve a distancia $\le 2p/L^{1/20}$ de su lugar en la clase. Para los finales $p>P$ se mueve a distancia $\le2\lceil L^2\rceil$. En particular todos los pasos consecutivos son $(1+o(1))p$ uniformemente, sin acumulación de errores en la fase. En cualquier intervalo $I$, $||A_p\cap I|-|I|/p|\le3$.
* Para cualesquiera dos primos distintos con $pq\le n$ hay exactamente $\lfloor n/(pq)\rfloor$ encuentros. Para $pq>n$ hay cero o uno. Para tres etiquetas distintas hay a lo sumo un encuentro.
* Ningún activo se encuentra con un final. Entre los finales el grado es a lo sumo dos. La redundancia de los activos solos es $o(n)$.

Por tanto ni siquiera estos datos, con control del desplazamiento de **cada término** frente a una clase auténtica, fuerzan un descenso estricto de la barrera asintótica $1/e$. La familia $A_p$ no es en general aritmética. No se resuelve así el problema original. La mejora frente a [casi_clases](casi_clases.md) es pasar a perturbaciones relativas evanescentes también en la parte activa. A cambio se aproxima el extremo con un margen algo mayor.

La prueba funciona con variantes de los exponentes. Por claridad usaremos
$$ T=L^{0,48},\quad \eta=L^{-0,05},\quad \delta=T^{-1/2}=L^{-0,24},
 \quad H=\lceil L^2\rceil.
$$
Serán útiles $T^2\log L=o(L)$ y $\delta/\eta^2=L^{-0,14}=o(L^{-1/8})$. Todas las constantes implícitas son uniformes para los cortes indicados. La suma recíproca activa $s$ es $\log((1-c)/c)+O(1/L)\le0,576$, y la final $v=\log(1/c)-s+O(1/L)$ es $\ge0,43$.

## 2. Zonas y herramientas de concentración

Partimos $[1,n]$ en celdas consecutivas $I$ de longitud entre $H$ y $2H$. Escogemos independientemente una clase uniforme para cada activo. Cada acierto original $x\in R_p$ tendrá un único destino. Su zona es $[x-r_p,x+r_p]\cap[1,n]$, con $r_p=\lfloor\eta p\rfloor$, $w_p=2r_p+1\asymp\eta p$. Para la asignación final de los aciertos no reservados usaremos la distribución $K_p(x,y)$ de elegir un desplazamiento uniforme en $[-r_p,r_p]$ y reflejar a la izquierda según $z\mapsto1-z$ o a la derecha según $z\mapsto2n+1-z$ si se sale del intervalo. El núcleo es simétrico, pues
$$
 w_pK_p(x,y)=1_{|x-y|\le r_p}+1_{x+y-1\le r_p}+1_{2n+1-x-y\le r_p}.
$$
Así se soporta en la zona y las sumas por columnas son uno. Para un mismo $p$ las zonas son disjuntas.

Por independencia en los primos podemos fijar las clases de modo que simultáneamente en todos los $y$
$$
 F(y)=\sum_{p\text{ activo}}\sum_{x\in R_p}K_p(x,y)=s+O(1/T).\tag{1}
$$
En efecto la esperanza es $s$ y cada término por primo está entre cero y $2/w_p$. La suma de los cuadrados de esas cotas es $O(\eta^{-2}n^{-c})$, de modo que Hoeffding y la unión sobre $n$ posiciones bastan. En el interior $J=[1+2\lceil P\rceil,n-2\lceil P\rceil]$, la suma es exactamente $\sum_{p:\ y\text{ en zona de }p} 1/w_p$.

Usaremos la siguiente forma elemental de concentración condicional. Si $0\le X_i\le b$ y la suma de las cotas deterministas de sus esperanzas condicionales sucesivas es $\le M$, se tiene
$$
 \Pr\{\sum X_i>(e-1)M+t\}\le e^{-t/b}\qquad(t>0).\tag{2}
$$
Basta iterar la desigualdad $e^{X_i/b}\le1+(e-1)X_i/b$. Al reservar un acierto perderemos su contribución $K_p(x,y)$ a (1). Siempre controlaremos la pérdida total **uniformemente en $y$** y el número de posiciones reservadas por celda. Una reserva consiste en un grupo de etiquetas en zonas que se solapan y un lugar provisional común en $J$. En el paso final recibirá una posición individual de esa misma celda. Los lugares provisionales pueden repetirse, pero un acierto original de una etiqueta solo se puede reservar una vez.

## 3. Muestreo condicionado a las zonas

Con las clases de (1) ya fijadas tomamos $M_0=\lfloor n/T^2\rfloor$ muestras independientes. En cada muestra elegimos $z$ uniforme en $[1,n]$. Fuera de $J$ no hacemos nada. Para $z\in J$, por cada $p$ cuya zona contiene a $z$ incluimos independientemente la etiqueta $p$ con probabilidad $T/w_p$. Estas probabilidades son menores que uno. El grupo resultante usa las zonas correspondientes y su lugar provisional es $z$.

Para un par de activos $p,q$, sea $Z_{pq}$ su número de apariciones conjuntas y $\lambda=n/(pq)$. Es una binomial. En todo el intervalo, si se prolongan las zonas periódicamente, el número de posiciones comunes entre dos zonas periódicas está entre
$w_pw_q\lfloor\lambda\rfloor$ y $w_pw_q\lceil\lambda\rceil$ por CRT aplicado a cada par de residuos. En $J$ la prolongación coincide con las zonas reales y se pierden $O(P)$ posiciones como máximo. Por tanto su media $\mu$ cumple
$$
 \mu\le\lceil\lambda\rceil,\qquad
 \mu\ge \lfloor\lambda\rfloor-O(P/(w_pw_q)+T^2/(pq)).
$$
El término de error es $o(1)$ uniformemente, por $1-c<2c$. Así para $pq\le n$ la esperanza del defecto absoluto respecto de $\lfloor\lambda\rfloor$ es $O(\sqrt\lambda)$ sumando la desviación típica y el error de la media. Para $pq>n$ tenemos también $\mu\ll\lambda/\eta^2$ contando trivialmente todos los $n$ lugares. La esperanza del exceso sobre una aparición es $\le \mu^2/2\ll\min(1,\lambda^2/\eta^4)$. Esta última cota sola perdería demasiado al sumar. La mejoramos ahora, aprovechando que las clases de (1) pueden elegirse aleatoriamente al comienzo de la construcción.

Con clases uniformes sin condicionar a (1), $\mathbb E\mu\le\lambda$ porque en cada lugar de $J$ la probabilidad de estar en zona es $w_p/p$ por etiqueta independiente. Las dos cotas superiores de $\mu$ son deterministas. Para $pq>n$ se sigue que
$$
 \mathbb E (Z_{pq}-1)_+\ll \lambda\min(1,\lambda/\eta^2),\tag{3}
$$
donde se promedia también en las clases. Esta esperanza y la de los defectos obligatorios suman $O(n\log L/L)$. Para cada activo $p$, con $X=n/p\ge n^c$, usamos
$$
 \sum_{q\le X}\sqrt{X/q}\ll X/L,\quad
 \sum_{X<q\le X/\eta^2} X/q\ll X\log L/L,\quad
 \sum_{q>X/\eta^2} X^2/(\eta^2 q^2)\ll X/L
$$
sobre primos, por Chebyshev y sumación parcial. Después se suma usando $s=O(1)$. Por Markov podemos fijar las clases para que se cumpla (1) y, condicionalmente a esas clases, la esperanza sumada de los defectos de pares sea $O(n\log L/L)$. En adelante se usan estas clases.

Para tres etiquetas la media condicional de apariciones es $O(nT/(\eta^3pqr))$ tomando todos los lugares. Los excesos sobre uno tienen por ello esperanza total $O(n^{2-3c}T^2\eta^{-6})=o(n/L)$ por el segundo momento factorial. Para cada acierto original de $p$ la media condicional de veces que se usa su zona es a lo sumo $1/T$ por su longitud. Los excesos sobre un uso por zona suman en esperanza $O(n/T^2)$ pues hay $O(n)$ zonas. Por (1) el tamaño esperado de cada grupo dado $z$ es $O(T)$. Por independencia de las etiquetas y la función generadora exponencial, la suma esperada de los cuadrados de los tamaños por encima de $C_0T$ es $O(ne^{-T})$ para $C_0$ fijo grande. El tamaño total esperado de los grupos es $O(n/T)$.

Se pueden exigir simultáneamente las siguientes dos precauciones. En cada celda hay $O(|I|/T)$ grupos, por (2) sobre los indicadores de que el lugar elegido cae allí, de media sumada $\le |I|/T^2$. Para cada $y$ el coste en (1) de todas las etiquetas muestreadas, contando repeticiones pero omitiendo los grupos mayores que $C_0T$, es $O(1/T)$. En efecto por muestra el coste es $O(T/(\eta n^c))$ y su media a lo sumo $TF(y)/n$, porque para cada acierto la probabilidad de usar su zona es $\le T/n$. La estimación (2) y unión sobre celdas o posiciones garantizan ambas condiciones con probabilidad $1-o(1)$. Por Markov sobre los presupuestos anteriores normalizados se puede fijar una realización con todas esas cotas simultáneas.

## 4. Reparaciones pequeñas

Quitamos los grupos de tamaño mayor que $C_0T$. Mientras haya alguna infracción de los máximos de pares, triples o usos por zona, quitamos una etiqueta responsable de una de las apariciones infractoras. Cada eliminación disminuye la suma de excesos y no aumenta ningún exceso. Bastan
$$ O(n\log L/L+n/T^2)=O(n/T^2) $$
eliminaciones. Como cada una pierde a lo sumo $C_0T$ pares, ahora faltan $O(n/T)$ encuentros de pares **obligatorios**, aquellos con $pq\le n$. Descartamos los grupos de tamaño menor que dos.

Llamemos excepcional a una etiqueta si sus apariciones restantes más los encuentros obligatorios que le faltan superan $\delta n/p$. La suma recíproca $\beta$ de las excepcionales es $O(1/(T\delta))=O(\delta)$ por el presupuesto global. Retiramos las etiquetas excepcionales de todos los grupos. No se pierde ningún encuentro entre normales. Quitamos de nuevo los grupos de tamaño menor que dos.

Reparamos primero los encuentros pendientes de dos normales y todos los obligatorios entre dos excepcionales. Cada reparación es una reserva nueva de exactamente dos etiquetas con lugar común. Durante esta etapa cada normal usará a lo sumo $\delta n/p$ zonas y cada excepcional a lo sumo $\beta n/p$, pues para ese último recuento solo se usan las parejas obligatorias entre excepcionales. Para un par obligatorio $p,q$, el conjunto de lugares en $J$ comunes a ambas zonas periódicas tiene tamaño al menos
$$ w_pw_q\lfloor n/(pq)\rfloor-O(P)\gg\eta^2 n.$$
Descartar todos los lugares de zonas ya usadas de cualquiera de los dos cuesta $O(\eta\delta n)=o(\eta^2n)$. Elegimos uniformemente entre los lugares restantes y reservamos ambas zonas.

Hay $O(\delta n)$ reparaciones en esta etapa. Para cada celda el número de nuevas reservas tiene esperanza condicional sumada $O(|I|\delta/\eta^2)$, pues la probabilidad por paso es $O(|I|/(\eta^2n))$. Para cada $y$ el coste de un paso en (1) tiene esperanza condicional $O(1/(\eta^2 n))$, porque para cada una de las dos etiquetas solo una zona puede contribuir, de anchura $w_p$ y coste $\le2/w_p$. La cota puntual del paso es $O(1/(\eta n^c))$. Por (2) fijamos las elecciones preservando simultáneamente $O(|I|\delta/\eta^2)$ reservas nuevas por celda y $O(\delta/\eta^2)$ de coste en (1) por posición.

## 5. Reparación por flujo de cada etiqueta excepcional

Se procesan una por una las etiquetas excepcionales. Para la etiqueta excepcional actual $p$ hay que asignar exactamente $l_q=\lfloor n/(pq)\rfloor$ encuentros con cada normal $q$ tal que $pq\le n$. Las zonas de $p$ ocupadas antes de su etapa son solo las utilizadas entre excepcionales, a lo sumo $\beta n/p$. Las de cada normal $q$ son a lo sumo $(\delta+\beta)n/q$, pues en todas las etapas de excepcionales juntas no se pueden usar más de $\sum_{p\text{ excepcional}}n/(pq)=\beta n/q$ adicionales.

Para cada $q$ sea $E_{pq}$ el conjunto de lugares de $J$ comunes a zonas de $p,q$ aún libres. Uniformemente en los datos previos
$$ |E_{pq}|\ge w_pw_q l_q-O(P+\delta\eta n)\ge (1-o(1))w_pw_q l_q $$
por CRT y $w_pw_q l_q\gg\eta^2 n$. La red de flujo tiene arcos de capacidad $l_q$ de la fuente a cada $q$, arcos de capacidad uno de $q$ a sus zonas disponibles, arcos de capacidad uno de cada zona libre de $p$ al sumidero y un arco de capacidad uno por cada $z\in E_{pq}$ desde la zona de $q$ en $z$ hasta la de $p$ en $z$. Los arcos paralelos se distinguen por el lugar.

En cada arco de lugar para $q$ colocamos $l_q/|E_{pq}|\le (1+o(1))/(w_pw_q)$. Se saturan los arcos de la fuente. En una zona de $q$ se consume a lo sumo $(1+o(1))/w_p<1$. En cada zona de $p$ se consume a lo sumo
$$
 \frac{1+o(1)}{w_p}\sum_{z\in J\cap\mathrm{zona}}\sum_{q\text{ normal con zona en }z}\frac1{w_q}
 \le(1+o(1))(s+O(1/T))<1
$$
por (1). Esto demuestra la existencia de flujo fraccionario saturante.

Elegimos un flujo entero saturante conservando en esperanza cada valor fraccionario. Para justificarlo sin supuestos probabilísticos, fijamos los arcos de la fuente y el valor total. En un flujo no entero, el grafo no orientado de los arcos fraccionarios tiene al menos dos arcos en cada vértice no aislado por conservación e integralidad de las demandas. En un ciclo de esos arcos, incluso de longitud dos si son paralelos, podemos aumentar o disminuir la circulación hasta topar en cada sentido con una cota entera. Se toma una mezcla de los dos extremos con media igual al flujo anterior. Cada rama disminuye estrictamente el número de arcos fraccionarios, así que iterando obtenemos la distribución requerida.

Cada arco de lugar activo en el flujo entero reserva un encuentro en ese lugar. Para una celda $I$ la esperanza condicional de la cantidad de reservas en esta etapa es
$$
 \le\frac{1+o(1)}{w_p}\sum_{z\in I\cap J}F(z)\ll |I|/(\eta p).
$$
La cantidad es a lo sumo uno porque las zonas de $p$ están separadas por más de $2H$ y cada una se usa a lo sumo una vez. Al sumar en $p$ la cota de expectativas es $O(|I|\beta/\eta)$.

La pérdida en (1) debida a todas las excepcionales es al final $O(\beta/\eta)$, aun eliminándolas enteras, por la cota de cada núcleo. Para los normales, en la etapa de $p$, la probabilidad condicional de consumir una zona concreta de $q$ es $\le(1+o(1))/w_p$ por el flujo fraccionario. Por tanto el coste en (1) para un $y$ fijo tiene esperanza condicional $O(F(y)/w_p)$ y en suma $O(\beta/\eta)$. Para aplicar (2) necesitamos también una cota uniforme pequeña del coste **por etapa**. En una franja $Q<q\le2Q$ solo pueden contribuir reservas cuyo lugar esté a distancia $\le4\eta Q$ de $y$, por pertenecer a la misma zona de $q$ que $y$. Son a lo sumo $O(1+\eta Q/p)$ porque los lugares de una etapa están en zonas distintas de $p$ con separación $\gg p$. Cada una cuesta $O(1/(\eta Q))$. Sumando $O(L)$ franjas diádicas resulta $O(L/(\eta n^c))$ por etapa.

Por (2) elegimos los flujos de todas las etapas de modo que simultáneamente haya $O(|I|\delta/\eta^2)$ encuentros adicionales por celda y un coste en (1) de $O(\delta/\eta^2)$ por posición. En las aplicaciones a celdas, la cola de probabilidad es sumable sobre las $\le n$ celdas porque $H\delta/\eta^2\gg L^{1,8}$. En las aplicaciones a posiciones, la cota pequeña de cada incremento da un exponente de potencia positiva de $n$.

## 6. Cierre

Cada perfil y cada nueva reparación tiene una celda de destino. El total de posiciones que requieren es $O(|I|\delta/\eta^2)$ en cada celda. La contribución a (1) de las zonas originales no usadas sigue siendo $s+O(\delta/\eta^2)$ uniformemente. Para cada una de estas zonas sorteamos independientemente según su núcleo y guardamos la celda. Por Chernoff y unión sobre celdas, la cantidad de estos aciertos unitarios por celda se puede fijar en $(s+O(\delta/\eta^2))|I|$ pues $H(\delta/\eta^2)^2\gg L^{1,7}$. Asignamos a todos los perfiles y aciertos unitarios activos posiciones distintas dentro de su celda. El desplazamiento final para el primo activo $p$ es $\le r_p+2H\le2\eta p$. Por separación entre aciertos originales y porque cada zona se utilizó exactamente una vez, las biyecciones son crecientes y los pares y triples activos cumplen lo exigido. Los perfiles originales tenían tamaño total $O(n/T)$, y todas las reparaciones consumen $O(\delta n)$ pares adicionales. De ahí la redundancia activa $o(n)$.

Queda una proporción $1-s+O(\delta/\eta^2)$ de posiciones vacías en cada celda. Usamos el procedimiento final de [casi_clases §5](casi_clases.md). Con clases finales uniformes independientes hay con probabilidad $1-o(1)$ en cada celda $(v+O(1/T))|I|$ aciertos y a lo sumo nueve compañeros incompatibles por primo de esa celda. Recordamos que dos finales $q,r$ son incompatibles si $|iq-jr|\le4H$ para algunos $1\le i\le n/q$, $1\le j\le n/r$. Cada $q$ tiene $O(H n/q)$ compañeros posibles por divisores de $iq+d$, $|d|\le4H$. El número presente en una celda es suma de indicadores independientes de esperanza $O(H^2n/P^2)$. El décimo momento factorial da la cota simultánea porque $n^2(H^2n/P^2)^{10}=o(1)$. Una pareja compatible solo puede aparecer en una celda.

Como $s+v=\log(1/c)+O(1/L)\ge 1+e L^{-1/8}+O(1/L)$ y $\delta/\eta^2=o(L^{-1/8})$, los aciertos finales bastan para llenar todas las posiciones vacías. Su exceso por celda es menor que $0,03|I|$ y hay más de $0,4|I|$ finales, todos distintos en esa celda. Elegimos tantas parejas disjuntas compatibles como unidades de exceso, lo que es posible ávidamente porque cada primo excluye menos de diez compañeros. Asignamos esas parejas y los demás aciertos individualmente a las posiciones vacías. No se repiten pares finales, no hay cruces con los activos y los desplazamientos son $\le2H$. Todos los encuentros nuevos tienen producto de etiquetas mayor que $n$.

## 7. La restricción que se ha relajado

Las clases iniciales se eligieron al azar. Las modificaciones posteriores son específicas de cada acierto y no se realizan por traslaciones rígidas. Para el problema original, si dos aciertos tienen etiqueta común $p$, su diferencia debe ser múltiplo **exacto** de $p$. El modelo solo asegura proximidad a ese conjunto de diferencias y discrepancia de conteos en intervalos. Tampoco determina el orden exacto del resto chino al seguir los índices de encuentros de dos etiquetas. Una prueba basada en la geometría discreta de esos índices podría distinguir ambos problemas. La conclusión aquí es que incluso error relativo evanescente en la fase de todos los términos y las restricciones simultáneas de pares y triples indicadas en §1 todavía permiten el límite $1/e$.
