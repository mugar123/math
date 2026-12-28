# Dos rectángulos complementarios por bloque

28 de diciembre de 2026. Argumento candidato para 810. La analogía con el modelo por bits de
[giros con signo](../../../notes/signed-rotations.md) consiste en que el bit
leído puede cambiar según el bloque. Las dimensiones de los dos modelos
difieren. En esta nota se admiten todas las particiones en dos de las filas y
de las columnas internas de un bloque, y no se restringen las aplicaciones que
dan los colores. Es esencial exigir la condición exacta
incluso en el rectángulo complementario.

## 1. Enunciado

Sean $m,n\to\infty$, sin condición de comparabilidad, y $N=mn$. Las filas
son $(x,r)$ con $x\in[m]$, $r\in[n]$, y las columnas son $(y,t)$ con
$y\in[n]$, $t\in[m]$. En cada bloque $(x,y)$ se pueden elegir
$R_{xy}\subset[n]$ y $T_{xy}\subset[m]$. Se define el soporte
$$
 H((x,r),(y,t))=1[1_{r\in R_{xy}}=1_{t\in T_{xy}}].
$$
Es la unión de $R_{xy}\times T_{xy}$ y
$R_{xy}^c\times T_{xy}^c$ dentro de ese bloque.

**Proposición.** Sean $M_z$ emparejamientos disjuntos en celdas, con
$z\in[\lceil CN\rceil]$, $C$ fijo. Cada uno consta de posiciones de $H$ y,
para cualesquiera dos marcas distintas de un mismo $M_z$, al menos uno de
los dos cruces está fuera de $H$. Entonces
$$
                           \sum_z |M_z|=o_C(N^2).
$$
No se exige que todas las posiciones de $H$ estén marcadas.
En particular, en una tabla propia admisible del 810, la unión de todos los
bloques en los que están presentes los dos rectángulos complementarios
elegidos sólo puede tener $o_C(N^2)$ marcas de esos rectángulos. Para esta
aplicación, en los bloques en los que no haya tal elección se pone
$R_{xy}=\varnothing$, $T_{xy}=[m]$, y se guardan las marcas en $H$.

La prueba usa la [localización de patrones](patrones_orientados.md),
aplicada a las tablas locales de cada columna gruesa $y$. No invoca la
cota general de la mitad.

## 2. Proyección por bloques

Supongamos que en una subsucesión hay al menos $\delta N^2$ marcas. Podemos
retener al menos $\delta N^2/2$ del tipo $r\in R_{xy},t\in T_{xy}$, tras
intercambiar, si hace falta, los dos conjuntos de cada bloque con sus
complementos. A partir de ahora sólo usamos marcas de ese tipo, sin retirar
ninguna celda de $H$. Suponemos $C\ge1$ ampliando la constante si hace falta.

Para un $z$ fijo hay a lo sumo una marca por bloque, ya que el bloque de
ese tipo es un rectángulo completo. Sea $E_z$ el conjunto de bloques con
marca. Para $(x,y)\in E_z$ escribimos $r_z(x,y)$ y $t_z(x,y)$ para sus
índices internos.

Usamos las tablas locales
$$
        B_x(r,y)=1[r\in R_{xy}],\qquad D_y(x,t)=1[t\in T_{xy}].
$$
En una fila gruesa $x$, las marcas de color $z$ proyectan a un emparejamiento
$y\mapsto r_z(x,y)$ en $B_x$. Se tiene inyectividad porque las marcas no
repiten la fila $(x,r)$. Entre dos marcas de este emparejamiento no pueden
estar presentes los dos cruces de $B_x$. El otro extremo de cada cruce ya
está en el $T$ correcto porque no se cambia $x$. Por tanto ambos cruces
de $H$ estarían presentes. De modo simétrico obtenemos un emparejamiento
$x\mapsto t_z(x,y)$ en $D_y$ sin ambos cruces.

Usamos las notaciones
$$
 L_{z,x}(y,y')=B_x(r_z(x,y),y'),\qquad
 J_{z,y}(x,x')=D_y(x',t_z(x,y)).
$$
Para definir cada prueba entre dos índices pedimos que ambos bloques estén
en $E_z$. Cada prueba define una orientación, con los lazos y con posibles
parejas sin flecha.

Un par $(r,y)$ fijo en $B_x$ puede aparecer para a lo sumo $m$ colores $z$,
pues hay $m$ opciones para $t$ y las marcas son disjuntas. Análogamente
cada $(x,t)$ de $D_y$ puede aparecer para a lo sumo $n$ colores.

## 3. La restricción en un rectángulo de bloques

Sean $x_1,\ldots,x_k$ distintos y $Y_z$ un conjunto de columnas gruesas
tales que $(x_i,y)\in E_z$ para todo $i$ y todo $y\in Y_z$, y además
$$
 J_{z,y}(x_i,x_j)=1
        \quad(i<j,\ y\in Y_z).
$$
Para $y,y'\in Y_z$ distintos se cumple
$$
                      \sum_{i=1}^k L_{z,x_i}(y,y')\le 1.         \tag{1}
$$
En efecto, si dos términos $i<j$ son uno, tomamos las marcas de los bloques
$(x_i,y')$ y $(x_j,y)$. Su cruce en $(x_j,y')$ pertenece a
$R_{x_j y'}\times T_{x_j y'}$ por $L_{z,x_j}(y,y')=1$ y
$J_{z,y'}(x_i,x_j)=1$. En el otro cruce, situado en $(x_i,y)$, las dos
pruebas inversas $L_{z,x_i}(y',y)$ y $J_{z,y}(x_j,x_i)$ dan cero. Por tanto
se pertenece a $R_{x_i y}^c\times T_{x_i y}^c$. Esto contradice la hipótesis.

## 4. Parámetros y torneos comunes

Fijemos $a=\delta/8$ y un entero $k>4/a$. Los argumentos siguientes
son uniformes en cualquier selección de al menos $\delta N^2/4$ de
las marcas de tipo positivo hecha antes de buscarlos. Hay una constante
$c=c(\delta,C,k)>0$ y una tupla fija $x_1,\ldots,x_k$ de índices distintos
que satisface las condiciones de la sección 3 sobre conjuntos $Y_z$ con
$$
                     \mathbb E_z |Y_z|/n\ge c .                   \tag{2}
$$
Sólo se usan en las pruebas las marcas seleccionadas y $z$ es uniforme
entre los $\lceil CN\rceil$ colores.

Para justificarlo, en cada $D_y$ hay una lista de emparejamientos parciales
con multiplicidad a lo sumo $n$ por celda. Los $y$ con al menos
$\delta m^2 n/8$ marcas en la lista son una proporción acotada inferiormente
en función de $\delta$ porque cada $y$ tiene a lo sumo $m^2 n$ marcas.
Para uno de esos $y$, retenemos cada color independientemente con
probabilidad $1/n$. Si una celda aparece varias veces, se escoge una
sola aparición entre las retenidas. La esperanza del total de celdas
resultantes es al menos $(1-e^{-1})\delta m^2/8$, ya que para multiplicidad
$h\le n$ vale $1-(1-1/n)^h\ge(1-e^{-1})h/n$. El número de colores retenidos
tiene media a lo sumo $(C+1)m$. Descartando las muestras con más de $C'm$
colores, para $C'$ suficientemente grande en función de $C,\delta$, se
conserva una esperanza de al menos $d m^2$ con $d>0$ fijo por Markov y
la cota trivial de $m^2$ celdas. Por tanto con probabilidad acotada
inferiormente se obtienen al menos $dm^2/2$ marcas con a lo sumo $C'm$
colores.

La [localización](patrones_orientados.md) sobre las marcas conservadas
da $\Omega_{d,C',k}(m^{k+1})$ realizaciones ordenadas inyectivas de un
torneo transitivo entre marcas de un color. Para aplicar esa nota
literalmente se toma como matriz de prueba la unión de las marcas
conservadas. Toda flecha de dicha matriz es también una flecha de $D_y$
y no puede aparecer la opuesta. Se invierte el orden de la tupla en
caso necesario según la convención de los cruces.
Cada realización del torneo en la lista inicial sobrevive con probabilidad
a lo sumo $1/n$, por la retención del color. Luego en la lista hay
$\Omega(nm^{k+1})$ realizaciones. Sumamos en los $\Omega(n)$ valores de
$y$ y promediamos entre las $\le m^k$ tuplas de índices distintos y los
$\lceil CN\rceil$ colores. Esto da (2).

## 5. Una partición común de las columnas gruesas

La constante $c$ de (2) se fija **antes** de hacer las particiones.
Dados $\gamma>0$ y una función positiva decreciente $\Delta$, aplicamos
la [doble partición](patrones_orientados.md) a la familia de matrices $B_x$.
Usamos la energía media, para que el parámetro de error de corte dependa de
una cota común de los tamaños gruesos. Las normas usan medida normalizada
en $[n]^2$.

Se empieza para todos los $x$ con particiones triviales de las filas y
columnas. En cada etapa hay una cota común $h$ para las clases gruesas.
Para cada $x$ se refina hasta error de corte a lo sumo $\Delta(h)$,
dividiendo por los dos subconjuntos de un corte testigo cada vez que
no se cumpla. La energía, el cuadrado de la norma dos de la matriz de
medias, aumenta en más de $\Delta(h)^2$ por proyección ortogonal. Por tanto
se alcanzan a lo sumo $h2^{\lceil 1/\Delta(h)^2\rceil+1}$ clases en cada
parte. Llamamos $P_x,Q_x$ a las matrices de medias sobre las particiones
gruesas y finas respectivamente. Si
$\mathbb E_x\|P_x-Q_x\|_1>\gamma$, se toman como nuevas particiones gruesas
todas las finas, se actualiza $h$ a esa nueva cota y se repite. La energía
media aumenta en más de $\gamma^2$ por Cauchy. Tras un número acotado de
etapas hay un $h$ acotado en función de $\gamma,\Delta$ tal que
$$
     \mathbb E_x\|P_x-Q_x\|_1\le\gamma,\qquad
     \|B_x-Q_x\|_{\square}\le\Delta(h)\quad\text{para todo }x.
$$
Descartamos las marcas de las filas gruesas donde
$\|P_x-Q_x\|_1>\sqrt\gamma$. El coste es a lo sumo $\sqrt\gamma N^2$.
Descartamos también las marcas con $P_x(r_z(x,y),y)<a$. Como cada posición
de $B_x$ se usa a lo sumo $m$ veces y esos promedios se toman por celdas
de la partición, el coste es a lo sumo $a N^2$. Si $\sqrt\gamma\le\delta/8$
quedan al menos $\delta N^2/4$ marcas.

Aplicamos a esa selección (2), con los conjuntos $Y_z$ allí obtenidos,
vacíos si procede. Formamos la partición $\Pi$ de $[n]$ por el refinamiento
común de las particiones gruesas de columna de $B_{x_1},\ldots,B_{x_k}$.
Tiene a lo sumo $H_0=h^k$ clases. Es crucial que no dependa de $z$.

Para cualquier familia $F_z(y,y')$ escribimos
$$
 \mathcal M(F)=\mathbb E_z\frac1n
       \sum_{W\in\Pi}\frac1{|W|}
              \sum_{y,y'\in W\cap Y_z} F_z(y,y').
$$
Por Jensen, $s=\mathcal M(1)\ge c^2$. Los términos con $y=y'$ pesan a lo
sumo $H_0/n$. Por (1) se tiene
$$
                 \sum_{i=1}^k\mathcal M(L_{z,x_i})\le s+kH_0/n .   \tag{3}
$$

## 6. Comparación con las medias de bloque

Fijemos $i$ y escribamos $x=x_i$. Por construcción,
$P_x(r_z(x,y),y')=P_x(r_z(x,y),y)\ge a$ siempre que $y,y'$ pertenezcan a
$Y_z$ y a la misma clase de $\Pi$. En la funcional $\mathcal M$ el coste de
cambiar $P_x$ por $Q_x$ en esos argumentos es a lo sumo
$\sqrt\gamma/C$. En efecto, para
$y$ fijo la probabilidad en $z$ de tener $y\in Y_z$ y $r_z(x,y)=r$ es a
lo sumo $m/\lceil CN\rceil\le1/(Cn)$, uniformemente en $r$. Al sumar sobre
$y\in W$ se cancela el denominador $|W|$ y queda a lo sumo
$\|P_x-Q_x\|_1/C$.

El cambio siguiente, de $Q_x$ a $B_x$, cuesta a lo sumo
$\lambda+H_0^2\Delta(h)/\lambda$ para $0<\lambda<1$. Las clases de tamaño
menor que $\lambda n/H_0$ tienen masa total menor que $\lambda$. En las
demás, para cada $z$, el numerador interior del error es la suma en un
corte de $B_x-Q_x$, porque $y\mapsto r_z(x,y)$ es inyectiva donde se usa.
Su módulo es a lo sumo $n^2\Delta(h)$. Sumamos con los denominadores y
obtenemos la cota indicada. En particular
$$
          \mathcal M(L_{z,x_i})\ \ge                    a s-\sqrt\gamma-\lambda-h^{2k}\Delta(h)/\lambda .
$$
Escogemos al principio $\sqrt\gamma,\lambda\le ac^2/8$ y
$\Delta(h)=\lambda ac^2/(8h^{2k})$, manteniendo la condición anterior
sobre $\gamma$. La cota es entonces al menos $as/2$. Al sumar en $i$ se
contradice (3), pues $ka/2>2$, $s\ge c^2$ y $h$ está acotado. Esto prueba
la proposición.

## 7. Alcance y contraejemplo a un paso más fuerte

Un solo rectángulo por bloque, sin exigir el complementario ni su uso
para probar los cruces, sería ya tan difícil como 810. La [reducción a tablas propias](../../../review/columns.md#1-reducción-y-ampliación) conserva una proporción positiva de las marcas y una paleta de tamaño lineal. Partiendo por tanto de una
tabla propia admisible $A$ de lado $n$ se forma su producto directo consigo misma,
con filas $(x,r)$ y columnas $(y,t)$, soporte $A(r,y)A(x,t)$ y color la
pareja de los colores originales. Es una tabla admisible porque, si
dos marcas del mismo color difieren en alguna coordenada de la pareja de
aristas, los cruces proyectados en esa coordenada no pueden estar ambos
presentes. Se usa aquí que en esa coordenada las aristas de igual color, si son distintas, tienen ambas extremidades distintas. Sin coloración propia, una L monocromática de lado dos ya tiene en su producto un rectángulo monocromático usando la fila de dos marcas del primer factor y la columna de dos marcas del segundo. En cada bloque $(x,y)$ el soporte es precisamente un rectángulo.
Si $A$ tiene densidad $d$ y paleta
$Cn$, el producto tiene densidad $d^2$ y paleta $C^2 n^2$. Esta observación la aportó también
el investigador de Obstrucción. Al introducir el complementario, la sección
3 hace esencial el nuevo tipo de cruce.

La prueba no proporciona estas particiones y rectángulos en una tabla
arbitraria de densidad positiva. Tampoco se ha probado aquí una extensión
a aproximaciones con un pequeño número de celdas de error en cada bloque.

## 8. Comprobaciones finitas

El programa [verifica_rectangulos.py](verifica_rectangulos.py) se ejecuta
en este directorio mediante `python3 -B verifica_rectangulos.py`. En el
cuadrado de dos por dos bloques, normalizando las cuatro marcas positivas
en bloques distintos de un solo color y con dos filas y columnas internas,
quedan ocho bits libres. Se ensayan los 256 casos. En los 38 compatibles
con los dos rectángulos se verifica la sección 3. Si se permite un solo
rectángulo por bloque quedan 79 casos, de los que cuatro permiten las
flechas alineadas. Las cotas de media se prueban con fracciones en 231
ejemplos de inyecciones cíclicas y subconjuntos, con semilla 8102811.
Se verifica también el producto directo de dos copias de la tabla de orden
siete de [la nota del operador](../../../notes/operator.md), restringida a
las diferencias 1, 2 y 4. Hay 441 marcas en 49 colores y se cuentan 882
incompatibilidades nuevas entre dos marcas del mismo color al incluir
los complementarios para la prueba de los cruces. Se conserva
[la salida](verifica_rectangulos.txt). El argumento asintótico es
independiente de estos ensayos.
