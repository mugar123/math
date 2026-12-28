# Recurrencia recíproca en productos de grupos

28-XII-2026. Argumento de investigación sobre Erdős 810. Se estudia un modelo para construir una matriz de soporte con cada columna definida por sus propias coordenadas en un grupo compacto, sin exigir las mismas coordenadas en las distintas columnas. Un lema de Ramsey da una obstrucción incluso para errores pequeños. Ningún paso necesita que el grupo de partida sea abeliano.

## Recurrencia

Sea $G$ un grupo finito de orden $n$, $D\subseteq G$ de tamaño al menos $\delta n$, con $\delta>0$. Para cada $x\in D$ pintamos con $k$ colores los elementos de $x^{-1}D$ distintos del neutro. Escribimos $Z_x$ para los elementos $g$ de ese dominio que **no** son producto $h\ell$ de dos elementos del mismo color que $g$. Se permiten los dos órdenes de los factores y se permite $h=\ell$. Decimos que $g$ es bueno en $x$ si $g\notin Z_x$.

**Lema.** Hay $c=c(\delta,k)>0$ tal que, para $n$ suficientemente grande en función sólo de $\delta,k$, al menos $cn^2$ parejas ordenadas de puntos distintos de $D$ satisfacen a la vez
$$
      x^{-1}y\text{ es bueno en }x,\qquad
      y^{-1}x\text{ es bueno en }y .
$$
En particular, si en cada $x$ se señala un conjunto $E_x\subseteq x^{-1}D$ y su complemento se puede partir en a lo sumo $k$ partes libres de productos, el lema da $cn^2$ parejas con $x^{-1}y\in E_x$ e $y^{-1}x\in E_y$. Para esta versión basta pintar aparte el propio $E_x$.

### Preparación finita

Se usan dos formas elementales de Ramsey en productos de conjuntos ordenados. Para $d,L$ fijos y $M$ suficientemente grande, un subconjunto de $[M]^d$ de densidad al menos $\delta/2$ contiene una caja $I_1\times\cdots\times I_d$ con $|I_j|=L$ para todo $j$. Por inducción, en una proporción positiva de las fibras paralelas al último eje hay al menos $\delta M/4$ puntos. Una elección uniforme de $L$ posiciones en ese eje queda dentro de una proporción positiva de las fibras en esperanza. Se aplica la inducción a las fibras que las contienen todas.

Para $d,k$ fijos se puede elegir $L$ de manera que, dada cualquier pintura con $k^2$ colores de las parejas distintas comparables $u<v$ de la caja ordenada coordenada a coordenada, haya dos índices por eje formando una subcaja donde el color de $(u,v)$ sólo dependa de $\{j:u_j<v_j\}$. Para cada conjunto no vacío de índices que crecen se colorea un producto de familias de subconjuntos, de tamaño dos en los ejes que crecen y uno en los demás. En ese producto basta aplicar Ramsey finito eje por eje, recogiendo como color el vector de los colores para todas las elecciones en los ejes aún no reducidos y, si hace falta, en los ya reducidos. Más explícitamente, para una sola pintura, se fija primero el tamaño inicial que hace falta en los $d-1$ primeros ejes por inducción. Luego se toma el último eje bastante grande para reducirlo por Ramsey al tamaño deseado con un color vectorial constante frente a esos primeros ejes. Se aplica la inducción a la pintura común resultante. Se itera el argumento para los $2^d-1$ conjuntos de índices, fijando los tamaños intermedios en orden inverso.

### Muestreo y prueba

Tomemos $d$ tal que toda pintura con $k^2$ colores de las parejas de $[d+1]$ contenga un triángulo monocromático. Fijemos $L,M$ por la preparación anterior. Sorteamos $a_{j,t}$ independientes uniformes en $G$, para $1\le j\le d$ y $1\le t\le M$, y ponemos
$$
       X_u=a_{1,u_1}\cdots a_{d,u_d},\qquad u\in[M]^d.
$$
Para $u\ne v$, $X_u$ y $X_v$ son uniformes independientes, como se ve condicionando fuera de un eje en que difieren. En consecuencia, con probabilidad al menos $\delta/3$ para $n$ grande, todos los puntos muestreados son distintos y al menos $\delta M^d/2$ caen en $D$. En efecto la fracción en $D$ tiene media al menos $\delta$, y la probabilidad de alguna colisión es a lo sumo $M^{2d}/n$.

En este evento tomamos la caja de lado $L$ dentro de la preimagen de $D$. A cada pareja comparable $u<v$ le asignamos el par de colores de $X_u^{-1}X_v$ en $X_u$ y de $X_v^{-1}X_u$ en $X_v$. En la subcaja de lado dos podemos escribir el color como $C(S)$, donde $S$ es el conjunto no vacío de coordenadas que aumentan. Coloreamos las parejas $i<j$ de $[d+1]$ por $C([i,j))$. Un triángulo da dos intervalos consecutivos no vacíos $H,K$ tales que
$$
               C(H)=C(K)=C(H\cup K).
$$
Tomamos $x$ en la esquina inferior de la subcaja y $y$ subiendo sólo los ejes de $H\cup K$. Sean $u,v$ los puntos intermedios obtenidos subiendo sólo $H$ o sólo $K$, respectivamente. Por ser $H$ anterior a $K$, hay elementos $b,b',c,c'$ de $G$ tales que
$$
       x=bc,\qquad u=b'c,\qquad v=bc',\qquad y=b'c'.
$$
Basta cortar el producto de los factores entre $H$ y $K$. Así,
$$
       x^{-1}y=(x^{-1}u)(x^{-1}v),\qquad
       y^{-1}x=(y^{-1}v)(y^{-1}u).
$$
En cada identidad los tres elementos tienen el mismo color en el punto de referencia. La pareja $(x,y)$ satisface el lema. La probabilidad de encontrar una pareja válida es a lo sumo $M^{2d}$ veces la densidad de parejas válidas por la independencia de dos puntos distintos de la caja de índices. Se puede tomar $c=\delta/(3M^{2d})$. $\square$

## Aplicación a 810

Identifiquemos las filas con $G$. No se impone estructura en las columnas ni en los colores originales. Dado el soporte $A$, a una marca $(x,y)$ le asociamos el conjunto de desplazamientos a huecos de su columna,
$$
             F_{x,y}=\{g\in G:A(xg,y)=0\}.
$$
Fijado $k$, llamemos aquí sencilla a una marca para la cual $F_{x,y}$ se puede partir en a lo sumo $k$ conjuntos libres de productos. Si el soporte admite una coloración propia en $O(n)$ colores con todos los rectángulos completos arcoíris, el número de marcas sencillas es $o(n^2)$, uniformemente en todas las identificaciones de las filas con grupos.

En efecto, si hay una proporción positiva de tales marcas, alguna clase de color contiene un emparejamiento $(x,p x)$ de marcas sencillas con dominio $D$ de tamaño al menos $\delta n$. Para cada $x$ aplíquese el lema con $E_x$ formado por los desplazamientos de $x^{-1}D$ que van a entradas activas en la columna $p x$. Cada pareja obtenida da dos cruces presentes entre marcas del mismo color, imposible. El mismo argumento se aplica intercambiando filas y columnas.

La cota admite errores. Si hay $\epsilon n^2$ marcas seleccionadas y $Cn$ colores, al eliminar las clases con menos de $\delta n$ marcas seleccionadas, $\delta=\epsilon/(2C)$, quedan al menos $\epsilon n/2$ clases. Si para cada marca seleccionada basta exceptuar $\eta n$ desplazamientos para poder partir sus desplazamientos a huecos en $k$ partes libres de productos, el lema da en cada clase al menos $(c-2\eta)n^2$ parejas que tienen los dos cruces ocupados. Aquí se pinta aparte el conjunto que incluye las excepciones y $c=c(\delta,k+1)$. Por tanto para $\eta<c/4$ tampoco es posible tener sólo $o(n^3)$ infracciones totales.

### Vecindades dadas por representaciones

Un caso particular consiste en que para cada marca seleccionada, con parámetros $q,\rho>0$ fijos, exista un homomorfismo $\phi_{x,y}:G\to U(q)$ tal que
$$
       \|\phi_{x,y}(g)-I\|_{op}<\rho\quad\Longrightarrow\quad A(xg,y)=1.
$$
Los homomorfismos pueden ser distintos incluso dentro de una columna. Se cubre $U(q)$ por un número fijo de conjuntos de diámetro menor que $\rho$. Se pintan los huecos por el conjunto que contiene su imagen, desempatando arbitrariamente. Si $g=h\ell$ y los tres caen en la misma parte, entonces
$$
       \|\phi_{x,y}(h)-I\|_{op}
         =\|\phi_{x,y}(g)-\phi_{x,y}(\ell)\|_{op}<\rho ,
$$
lo cual contradice que $h$ va a un hueco. En particular se excluyen vecindades de Bohr de rango acotado y radio separado de cero aun elegidas separadamente en cada marca. Funciona igual para un grupo compacto fijo con métrica invariante a derecha.

Si $G$ es abeliano, también son sencillas las entradas activas de columnas determinadas por una condición continua sobre un número acotado de caracteres cuando se restringe a las entradas con distancia uniforme positiva de la frontera en el toro de valores. En el caso de intervalos de fases sobre $\mathbb Z/p\mathbb Z$ con $p$ primo creciente, cada carácter no trivial es uniforme en las raíces $p$-ésimas de la unidad, así que los márgenes de un número acotado de intervalos por columna descartan una fracción arbitrariamente pequeña. Los caracteres triviales se toman como constantes.

## Qué se obtiene para una tabla general

Para cualquier grupo sobre las filas y cada $k$ fijo, solo $o(n^2)$ marcas admiten la partición de los huecos trasladados en $k$ partes libres de productos. Si $|A|=\Omega(n^2)$, esto significa que la proporción de tales marcas tiende a cero. Aun si se elige un grupo distinto para cada emparejamiento, en un emparejamiento de tamaño lineal falla la partición con $k$ partes en todas salvo $o(n)$ marcas. Esta propiedad es compatible con columnas aleatorias densas. La recurrencia por sí sola no produce las particiones en una tabla arbitraria.

El uso de la caja sólo requiere que sus distintos puntos tengan distribuciones por parejas dominadas por una constante veces la uniforme, que haya masa positiva de cajas con suficiente densidad de $D$, y que la identidad del rectángulo sea válida para los dos intervalos de ejes finales. Esto deja abierta la posibilidad de usar operaciones específicas de una tabla en lugar de una ley de grupo global.

En cuanto a las columnas aleatorias, para una identificación de grupo fijada de antemano y una máscara Bernoulli independiente de parámetro $p\in(0,1)$, la condición necesaria de no ser sencilla se cumple con alta probabilidad en todas las marcas. Para verlo, tomemos $s$ tal que toda pintura con $k$ colores de las parejas de $[s]$ tenga un triángulo monocromático. Para $s$ puntos distintos $a_i$, el conjunto de los $a_i^{-1}a_j$ con $i<j$ no se puede partir en $k$ partes libres de productos, por el triángulo. Hay $\Omega_s(n)$ conjuntos de esta forma disjuntos dos a dos. Mientras la unión de los usados tenga menos de $n/(3s^2)$ elementos, un muestreo independiente de los $s$ puntos evita con probabilidad positiva tanto coincidencias como diferencias ya usadas, por la cota de unión. Cada conjunto tiene probabilidad al menos $(1-p)^{\binom{s}{2}}$ de estar íntegramente en $F_{x,y}$. Los sucesos para los distintos conjuntos son independientes incluso condicionando a que $(x,y)$ sea una marca. La cota exponencial para el fallo permite sumar sobre las $n^2$ posiciones.

## Comprobaciones finitas

El [verificador](verifica_diamantes.py) recorre las dos identidades de producto en todas las cuádruplas de los grupos simétricos de grados tres y cuatro. También comprueba el paso de intervalos para todas las pinturas binarias de las parejas de seis puntos. Se reproduce la [salida](verifica_diamantes.txt) ejecutando `python3 -B verifica_diamantes.py`, sin sorteo. Este control no es necesario para la prueba.
