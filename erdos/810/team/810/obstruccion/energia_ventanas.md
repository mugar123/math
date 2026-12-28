# Energía aproximada en cualquier familia creciente de máscaras

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. El
[recuento por muestreo de filas](../orquestador/energia_hamming.md)
controla bien las discrepancias pequeñas en familias de tamaño comparable
con el número de filas. Aquí damos una cota que depende del tamaño de la
familia escogida, sin pérdida por su proporción en la tabla. La potencia
obtenida es menor y se usa sólo en el régimen de discrepancia pequeña.

## Resultado

Sea una tabla propia sobre $n$ filas con a lo sumo $Cn$ colores, en que
todo rectángulo completo no degenerado tiene cuatro colores distintos.
Escojamos $s\ge1$ columnas cualesquiera con al menos $\delta n$ marcas
cada una, $C\ge1$ y $0<\delta\le1$ fijos. Escribamos $v_j\in\mathbb F_2^n$
para la máscara de la columna $j$ y $\|v\|$ para su peso relativo de
Hamming. Se cuentan las columnas por sus índices.

**Teorema.** Hay constantes $c,\epsilon_0,K>0$ dependientes sólo de
$C,\delta$ tales que, para $0\le\epsilon\le\epsilon_0$,
$$
  \#\{(j,k,l,m)\in[s]^4:\ \|v_j+v_k+v_l+v_m\|\le\epsilon\}
             \le K s^3(\epsilon+1/s)^c .                           \tag{1}
$$
Por tanto el cociente entre esta cuenta y $s^3$ tiende a cero si
$s\to\infty$ y $\epsilon\to0$, a cualquier velocidad. Se permite
$s=o(n)$, y la prueba también vale para familias de filas al trasponer
todas las hipótesis. No se exige que la tabla esté cerca del extremo de
densidad. En discrepancia cero se dispone de la mejor cota
$O_{\delta,C}(s^2\log^2(2s))$ por
[energía de las máscaras](../orquestador/energia_por_cocientes.md).

La prueba usa una cota de rango aproximado sobre cualquier cuerpo y una
versión para el cubo binario del
[argumento de energía de permutaciones](energia.md). En el paso métrico,
la suma de un número acotado de traslaciones se puede manejar con una
pérdida polinómica en los parámetros por trabajar en exponente dos. La
demostración no requiere un teorema de estructura de grupos aproximados.

## 1. Rango aproximado sobre un cuerpo cualquiera

Sea $A$ la matriz de las $s$ columnas elegidas, vista sobre un cuerpo
$\mathbb K$. Si $F$ tiene rango $r$ y discrepa de $A$ en a lo sumo
$\eta n$ entradas por columna, entonces
$$
     \eta+s^{-1/2}\ \ge\
        c_0\left(1+\frac r{\log(2s)}\right)^{-24},                  \tag{2}
$$
para $c_0>0$ dependiente sólo de $C,\delta$. Con otra constante se puede
suponer la cota de errores en media, retirando a lo sumo la mitad de las
columnas y duplicando el umbral.

Adaptamos el [producto de colores](rango_por_productos.md). Sea $p_i j$
la fila en que la columna $j$ usa el color $i$, dejando la expresión sin
definir si no aparece el color. Tomemos $t$ colores $i_1,\ldots,i_t$
independientes y uniformes sobre la paleta. Formemos
$$
    W(j,k)=\prod_{\nu=1}^t F(p_{i_\nu}j,k),\qquad
    B(j,k)= W(j,k)W(k,j),
$$
con valor cero si falta alguna fila. Cada fila de $W$ es un producto
coordenada a coordenada de $t$ vectores del espacio de filas de $F$ o
es nula. Desarrollando en una base y agrupando por multiplicidades,
$$
             \operatorname{rk} B\le\operatorname{rk}(W)^2
                  \le\binom{r+t-1}{t}^2 .
$$
En la primera desigualdad se multiplican entre sí los términos de dos
descomposiciones de rango uno. Ningún argumento divide por factoriales
dentro del cuerpo.

Supongamos $\eta\le\delta/2$. En cada columna al menos $\delta n/2$
marcas siguen siendo unos en $F$. Por tanto $\Pr[B(j,j)\ne0]\ge a^t$
con $a=\delta/(2C)$. Para $j\ne k$ y un color común a ambas columnas, una
de las dos cruces está vacía. La probabilidad de que ambas sean no nulas
en $F$ es a lo sumo $2\eta/\delta$ sobre un color uniforme de toda la
paleta, interpretando que el suceso es falso si falta una marca. En
efecto, cada cruz requiere mirar una fila que depende inyectivamente del
color, y hay al menos $\delta n$ colores. Para cada realización de $B$ el
rango es al menos la cantidad de entradas no nulas en la diagonal menos
las no nulas fuera de ella, pues se retiran las filas con una entrada no
nula fuera de la diagonal. Tomando esperanza,
$$
     \binom{r+t-1}{t}^2\ \ge\
       s a^t(1-s(b\eta)^t),\qquad b=4C/\delta^2 .                  \tag{3}
$$

Pongamos $\eta'=\max(\eta,s^{-1/2})$. Basta demostrar (2) para $\eta'$
suficientemente pequeña en función de $C,\delta$, pues en otro caso basta
ajustar $c_0$. Con $L=\log(1/(b\eta'))$ tomamos
$t=\lceil 2\log s/L\rceil\le3\log s/L$. Para $L$ suficientemente grande
el lado derecho de (3) es al menos $s^{1/2}$. La cota del binomial por
$(\exp(1)(1+r/t))^t$ da
$$
        \log\big(\exp(1)(1+r/t)\big)
                   \ge (\log s)/(4t)\ge L/12 .
$$
Se deduce $r\gg_{C,\delta}(\eta')^{-1/24}\log s$, absorbiendo el factor
$1/L$. Esto prueba (2).

## 2. De muchas relaciones a sumas con cubiertas pequeñas

Fijemos $\kappa=\delta^2/(8C)$. Cada bola de radio $\kappa$ del cubo
binario contiene a lo sumo $L_0=\lceil 2C/\delta^2\rceil$ de las máscaras,
con multiplicidades. En efecto dos columnas de la bola comparten a lo
sumo $2\kappa n$ colores. Para cada color común, alguna de las dos filas
de las marcas pertenece a la diferencia simétrica de los soportes, y
los cobros a esas filas son inyectivos dentro de cada una de las dos
diferencias. Para $t$ columnas en la bola, sumando los cuadrados de los
números de ocurrencias de cada color se obtiene por Cauchy
$$
      (\delta nt)^2/(Cn)\le nt+2\kappa nt^2 .
$$
En particular, fijados tres índices en (1), hay a lo sumo $L_0$ opciones
para el cuarto si $\epsilon\le\kappa$.

Denotemos por $\theta$ el cociente entre la cuenta en (1) y $s^3$, y
pongamos $B_0=2L_0/\theta\ge2$ y $\xi=\epsilon+1/s$. En la prueba,
$B_0^{O(1)}$ denota una cota por una potencia cuyo exponente sólo depende
de $C,\delta$. Vamos a demostrar que es imposible
$$
                          \xi\le B_0^{-D}                           \tag{4}
$$
para $D$ fijo suficientemente grande en función de $C,\delta$. Podemos
suponer en todo lo que sigue que se cumple (4) y que $D$ supera
cualquier constante necesaria en los pasos anteriores. Así, por ejemplo,
cualquier múltiplo fijo de $\xi$ que usemos es menor que $\kappa$.

Se dan los detalles de la extracción para controlar la dependencia en
$B_0$. Es la versión aditiva de los pasos 1 y 2 de [energía](energia.md),
que siguen el argumento de [Tao, proposición 4.5](https://arxiv.org/abs/math/0601431)
y los productos en grupos métricos de
[Gowers y Long, apéndice A](https://arxiv.org/abs/1904.08732).

Hagamos un grafo bipartito sobre dos copias de $[s]$, con arista $(j,k)$
cuando hay al menos $\theta s/2$ parejas de índices $(l,m)$ tales que
$\|v_j+v_k+v_l+v_m\|\le\xi$. Ninguna pareja $(j,k)$ tiene más de $L_0s$
parejas de este tipo. Luego la densidad del grafo es al menos
$\beta=1/B_0$. En la lista de sumas $v_j+v_k$ de sus aristas tomemos una
sublista maximal con distancias mutuas $>2\xi$. Tiene a lo sumo
$2s/\theta$ elementos, pues las listas de parejas cercanas a distancia
$\xi$ son disjuntas. Etiquetamos cada arista por un elemento de esta
sublista que aproxima su suma con error a lo sumo $2\xi$.

Existe un conjunto $U$ de $B_0^{-O(1)}s$ o más vértices de la primera
parte tal que cada pareja de ellos admite al menos $B_0^{-O(1)}s^3$
recorridos de longitud cuatro entre ambos vértices. En efecto, llamemos
mala a una pareja con menos de $\beta^2s/128$ vecinos comunes. En la
vecindad $W$ de un vértice uniforme de la segunda parte, la esperanza
de $|W|^2$ es al menos $\beta^2s^2$ y la del número de parejas malas
ordenadas en $W^2$ es a lo sumo $\beta^2s^2/128$. Elijamos $W$ con
$|W|^2$ menos 64 veces ese número al menos $\beta^2s^2/2$. Se retiran
los vértices con más de $|W|/8$ parejas malas en $W$. Quedan al menos
$7|W|/8$, y para dos de ellos hay al menos $3|W|/4$ posibilidades de
vértice intermedio en $W$ con las dos parejas buenas. Se elige luego
cada vecino común de manera independiente.

La suma de las cuatro etiquetas de un recorrido aproxima la suma de las
máscaras de sus extremos con error $8\xi$. Para extremos fijados, las
cuatro etiquetas dejan a lo sumo $L_0^3$ recorridos, pues cada siguiente
máscara interior queda en una bola de radio $2\xi$. Las listas de
etiquetas son disjuntas para dos sumas de extremos a distancia $>16\xi$.
Hay a lo sumo $(2s/\theta)^4$ listas en total. Resulta una cubierta de
$U+U$ por $B_0^{O(1)}s$ bolas de radio $16\xi$, donde identificamos
índices con sus máscaras al tomar sumas.

Agrupar las parejas de $U^2$ por esas bolas da por Cauchy al menos
$B_0^{-O(1)}s^3$ cuádruplas de $U$ con norma de su suma a lo sumo $32\xi$.
Como antes, un número al menos $B_0^{-O(1)}s^2$ de parejas de $U$ tienen
una suma $r$ con al menos $\lambda s$ representaciones
$\|r+a+b\|\le32\xi$, $a,b\in U$, para algún
$\lambda\ge B_0^{-O(1)}$. Sea $R$ el conjunto de todas estas sumas
populares. Incluye cero, eligiendo $\lambda\le|U|/s$. Hay una máscara
$u_0\in U$ tal que $R$ contiene $u_0+S_0$ para al menos
$B_0^{-O(1)}s$ índices de $U$ formando un conjunto $S_0$. Por la cota
de las bolas podemos dejar sus máscaras a distancias mutuas $>\kappa$
perdiendo como mucho un factor $L_0$. Escribimos $X=u_0+S_0\subset R$.

Para $k=2,5$, las sumas $kR$ se cubren por $B_0^{O(1)}s$ bolas de
radio $C_k\xi$, con $C_k=2(32k+16(k+1))$. Para cada $k$ se fijan una sola
vez dos extremos $a_0,b_{k+1}\in U$, comunes a todos los objetivos.
Para cada objetivo se fija una expresión $r_1+\cdots+r_k$ y se toman
las al menos $(\lambda s)^k$ listas de representaciones
$\|r_i+a_i+b_i\|\le32\xi$. Aproximamos por centros de $U+U$ los términos
$$
           (a_0+b_1)+(a_1+b_2)+\cdots+(a_k+b_{k+1}).
$$
La lista de centros y los $r_i$ dejan a lo sumo $L_0^{2k}$ listas de
representaciones, avanzando de izquierda a derecha. La suma de los centros
más los extremos aproxima el objetivo con error $C_k\xi/2$. Los objetivos
a distancias mayores que $C_k\xi$ tienen listas de centros disjuntas y
en total hay a lo sumo $B_0^{O(1)}s^{k+1}$ listas. Una familia maximal de
esos objetivos da la cubierta.

## 3. Un cociente de exponente dos con pérdida polinómica

Pongamos $e=2C_5\xi$. Escogemos una familia maximal $Q\subset4R$ en la
que dos traslaciones $q+X$ distintas por sus índices están a distancia
mutua mayor que $e$ en todos sus puntos. La unión está contenida en $5R$
y el interior de cada traslación ya está separado a escala $\kappa$.
Por la cubierta de $5R$ se tiene $|Q|\le B_0^{O(1)}$. Por maximalidad
$$
          4R\subset Q+2R+\mathcal B_e,\qquad
                  \mathcal B_e=\{v:\|v\|\le e\}.
$$
En efecto, si $q'+x'$ está a distancia $\le e$ de $q+x$, la diferencia
entre $q'$ y $q+x+x'$ es pequeña. Para
$$
                 S=\operatorname{span}_{\mathbb F_2} Q+2R
$$
resultan $X\subset S$, $0\in S$, $S+S\subset S+\mathcal B_e$, y
una cubierta de $S$ por $J_0s$ bolas de radio $e$ con
$J_0=2^{|Q|}B_0^{O(1)}$. Sólo el logaritmo de $J_0$ será relevante.

La parte de $S$ en $\mathcal B_{\kappa/4}$ se cubre por
$J=2^{|Q|}B_0^{O(1)}$ bolas de radio $6e$. En efecto, tomamos una
familia maximal $P$ en esa parte con separación estricta $6e$. Los puntos
de $P+X$ quedan separados a la misma escala, pues si los elementos de
$X$ usados son distintos la separación es mayor que $\kappa/2$.
Además $P+X\subset S+\mathcal B_e$, que tiene una cubierta de $J_0s$
bolas de radio $2e$. De aquí $|P||X|\le J_0s$ y se obtiene la cota.

Tomemos $b=\lceil\log_2 J\rceil+2\le B_0^{O(1)}$ con $J\ge1$ y
$\tau=100be$. Por (4) podemos imponer $100b\tau<\kappa$. Construimos
un espacio lineal $L$ eligiendo sucesivamente vectores de
$S\cap\mathcal B_{10\tau}$ a distancia mayor que $\tau$ del espacio
generado por todos los anteriores. Es imposible elegir $b$ vectores.
Sus $2^b$ subsumas estarían separadas por más de $\tau$, mirando el
último término de cada diferencia no vacía, y tendrían norma a lo sumo
$10b\tau$. Por $S+S\subset S+\mathcal B_e$, cada subsuma se aproxima
por un punto de $S$ con error a lo sumo $be$, también la suma vacía.
Los puntos elegidos pertenecen a $\mathcal B_{\kappa/4}$ y siguen
separados por más de $12e$. Esto contradice $2^b>J$.

Sea $L$ el espacio generado al terminar esta elección maximal.
Tiene dimensión menor que $b$ y
$L\subset\mathcal B_{10b\tau}$. Denotemos por $\|z\|_L$ la distancia
de $z$ a $L$. Se cumple el siguiente hueco de distancias
$$
      z\in S+S,\ \ \|z\|_L\le5\tau
                       \quad\Longrightarrow\quad
                    \|z\|_L\le 1.1\tau.                            \tag{5}
$$
En efecto, tomamos $q\in L$ con $\|z+q\|\le5\tau$. Entonces $z+q$
es suma de a lo sumo $b+1$ puntos de $S$ y se aproxima con error a lo
sumo $(b+1)e$ por un punto $w\in S$. En particular $\|w\|<10\tau$,
de modo que $\|w\|_L\le\tau$ por maximalidad. Se sigue (5).

En $S$ hacemos equivalentes $x,y$ si $\|x+y\|_L\le5\tau$. Es una
equivalencia por (5) y la desigualdad triangular. En las clases
definimos $[x]+[y]=[z]$ para cualquier $z\in S$ con
$\|z+x+y\|\le e$. Tal $z$ siempre existe. Es una operación bien definida,
pues cambiando representantes y aproximaciones la distancia módulo $L$
entre los dos resultados es a lo sumo $2.2\tau+2e$. Las dos asociaciones
de tres sumandos tienen representantes a distancia a lo sumo $4e$,
comparando con la suma original. La conmutatividad es inmediata,
$[0]$ es neutro y cada clase es su propia inversa. Resulta un espacio
vectorial binario $G$. La cubierta de $S$ da
$$
                |G|\le J_0s,\qquad
                \dim G\le\log_2s+B_0^{O(1)}.                       \tag{6}
$$
Las clases de $X$ son distintas, pues la equivalencia implica distancia
ordinaria a lo sumo $5\tau+10b\tau<\kappa$.

## 4. Aproximación por una aplicación lineal

Elegimos un representante $w(a)\in S$ por cada $a\in G$, incluyendo
todos los elementos de $X$. Uniformemente para $a,b'\in G$ se tiene
$$
         \|w(a+b')+w(a)+w(b')\|\le
           D_*=e+5\tau+10b\tau\le B_0^{O(1)}\xi .                  \tag{7}
$$
En efecto el representante de la suma está en la clase de una
aproximación a la suma de los otros dos representantes.

Damos el argumento elemental de linealidad aproximada para no perder un
factor en $\dim G$. En la coordenada $j$ consideremos
$f_j(a)=(-1)^{w(a)_j}$ y sea $d_j$ la probabilidad de una discrepancia
en (7) en esa coordenada para $a,b'$ uniformes independientes.
Por ortogonalidad de caracteres de $G$, con coeficientes de Fourier
normalizados como medias,
$$
  1-2d_j=\mathbb E_{a,b'} f_j(a)f_j(b')f_j(a+b')
         =\sum_\chi \widehat f_j(\chi)^3
         \le\max_\chi \widehat f_j(\chi),
$$
pues la suma de cuadrados es uno y los caracteres son reales. Hay por
tanto una forma lineal binaria que discrepa de $w(a)_j$ en una
fracción a lo sumo $d_j$ de $G$. Juntamos las formas en una aplicación
lineal $\Phi:G\to\mathbb F_2^n$. El promedio de $\|w(a)+\Phi(a)\|$
es a lo sumo $D_*$. Para cada $a$ fijo, la desigualdad triangular en (7)
y el promedio sobre $b'$ uniforme dan
$$
                         \|w(a)+\Phi(a)\|\le3D_* .
$$
En consecuencia, deshaciendo la traslación por $u_0$, las $s'=|X|$
columnas correspondientes admiten aproximaciones de error relativo por
columna $\eta\le B_0^{O(1)}\xi$ y rango binario
$r\le1+\log_2s+B_0^{O(1)}$.

Recordemos que $s'\ge B_0^{-O(1)}s$. Bajo (4), para $D$ suficientemente
grande, $\log(2s')\ge\tfrac12\log(2s)$, así que el lado derecho de (2)
para $s'$ columnas es al menos $B_0^{-O(1)}$. El lado izquierdo es a lo
sumo $B_0^{O(1)}\xi^{1/2}\le B_0^{O(1)-D/2}$. Todos los exponentes
implícitos son independientes de $D$, y $B_0\ge2$. Por tanto (4) es
imposible al elegir $D$ suficientemente grande. Se concluye
$\theta\le 2L_0(\epsilon+1/s)^{1/D}$, como se quería.

## 5. Consecuencias y límite

Para $k\ge3$ y un vector prefijado $w\in\mathbb F_2^n$, el número de
$k$-tuplas cuya suma queda a distancia $\le\epsilon$ de $w$ es a lo sumo
$$
          O_{C,\delta}\big((2\epsilon+1/s)^{c/2}\big)s^{k-1}
                           \qquad(2\epsilon\le\epsilon_0).
$$
Fijamos todos salvo tres sumandos. Si hay $T$ posibilidades para los tres,
agrupando por el tercero hay al menos $T^2/s$ parejas de parejas que
con él dan una suma válida, contando el tercero. Cada pareja de parejas
tiene suma a distancia $\le2\epsilon$ de cero, y en ella quedan a lo sumo
$L_0$ posibilidades para el tercero por la cota de las bolas. Basta (1).
La constante no depende de $k$.

La [construcción simétrica de ventanas](simetria_ventanas.md) viola ya (2)
en cada fibra de primera coordenada $x$. Por ello **no hay forma de
recolorear** ese ejemplo permitiendo incluso modificar $o(n^2)$
adyacencias y usar $Cn$ colores. En efecto, una tabla arcoíris tan próxima
estaría también a distancia $o(n^2)$ de la máscara inicial $A_0$ anterior
a la perturbación. Podemos suponerla propia. Para ello retiramos las filas
y columnas que tengan más de $n/32$ cambios respecto de $A_0$, en total
$o(n)$ líneas. Cada pareja de filas distintas de $A_0$ tiene
$(1/4+o(1))n$ vecinos comunes uniformemente, por sus grados y la cota de
los productos internos de signos. Lo mismo vale en columnas. Por tanto
cada pareja de filas o de columnas conservadas sigue teniendo al menos
$(1/4-2/32-o(1))n$ vecinos comunes después del recorte. Cualesquiera dos
marcas incidentes quedan en un rectángulo completo y tienen colores
distintos. Rellenamos con huecos las líneas retiradas conservando la
distancia $o(n^2)$ y la propiedad arcoíris. La tabla de adyacencia de
un grafo simple con todos los cuadriláteros arcoíris cumple esta última
condición, pues la ausencia de lazos fuerza cuatro vértices diferentes
en cada rectángulo completo no degenerado.

En alguna fibra de $K$ filas habría $o(Kn)$
discrepancias, de modo que $(1-o(1))K$ filas tendrían error $o(n)$ por
fila y densidad al menos $1/3$. En esa fibra, como función del segundo
índice $a$ de la fila, cada columna de $A_0$ es una forma afín binaria en
$l=\log_2 K$ variables, pues $x$ está fijo. Así el rango de la aproximación
es a lo sumo $l+1$, en contradicción con (2) aplicada por filas.

De hecho allí la suma de cuatro filas iniciales de la misma fibra con
índices $a+b+c+d=0$ es nula, y tras la perturbación su peso es $o(n)$
uniformemente. Son $K^3$ cuádruplas en una familia de tamaño $K=o(n)$,
incompatibles con (1). Esto explica por qué las cotas globales o la
ausencia de relaciones con mucho menos error no bastan en ese ejemplo.

La demostración no garantiza la existencia de una ventana con relaciones
aditivas abundantes en toda tabla que se acerque al extremo de densidad.
Falta ese paso u otra obstrucción para deducir una brecha uniforme.

## Verificación finita

El [verificador](verifica_energia_ventanas.py), con
[salida](verificacion_energia_ventanas.txt), se ejecuta en esta carpeta con
`python3 -B verifica_energia_ventanas.py`. Usa semilla 810281026.
Contrasta las dos cotas de rango y las probabilidades de no anulación
sobre tablas pequeñas generadas por inserción con rechazo y matrices
perturbadas sobre los cuerpos de dos, tres y cinco elementos. En otros
cuarenta ejemplos de conjuntos casi cerrados del cubo con pesos enteros
por coordenada, comprueba (5), las clases del cociente, la suma y la
aproximación por caracteres. Los pesos enteros equivalen a repetir cada
bit y escalar uniformemente la distancia. El programa no demuestra el
paso asintótico ni intenta medir el mejor exponente de (1).
