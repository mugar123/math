# Simetría y anticonmutación en ventanas arbitrarias

28 de diciembre de 2026. Barrera para una prueba de brecha uniforme en el
problema 810. El ejemplo usa involuciones y una máscara simétrica, y permite
sumas de productos de filas pequeñas **uniformemente en cada pareja**. Una
perturbación elimina las relaciones lineales cortas sobre cualquier cuerpo y
todos los bicliques con más de $n$ aristas. La condición exacta de 810 falla.

## Qué se obtiene

Hay grafos simples sobre $n\to\infty$ vértices, con $(1/4+o(1))n^2$
aristas, coloración propia en a lo sumo $n/2$ colores y las siguientes
propiedades. Escribamos $A$ para la adyacencia y $H=2A-J$.

* Cada emparejamiento es la restricción de una involución sin puntos fijos
  $p_z$ a un dominio de tamaño $(1-o(1))n$. Uniformemente en $z$ y en el
  vértice $u$ hay $o(n)$ vértices $v$ que incumplen
  $H(p_z u,p_z v)=-H(u,v)$. Equivale a que la suma $H P_z+P_z H$ tenga
  $o(n)$ entradas no nulas por fila para cada matriz de permutación $P_z$.
  En particular, para cada arista de un color, todas salvo $o(n)$ de las
  otras aristas de ese color tienen con ella exactamente dos aristas
  cruzadas, con un extremo común.
* Uniformemente en $u\ne v$ se tiene
  $|\langle H_u,H_v\rangle|=o(n)$ para las filas. Así, en cualquier
  ventana $S\times V$ con $|S|\to\infty$, donde $V$ es el conjunto de
  todos los vértices, la máscara tiende a $1/2$ en corte al normalizar
  por $|S|n$. En efecto
  $$
     \sup_{U\subset S,\ T\subset V}
      \frac{|\sum_{u\in U,v\in T}H(u,v)|}{|S|n}
           \le (1/|S|+o(1))^{1/2}
  $$
  por Cauchy. La misma conclusión vale para ventanas de columnas.
* No hay conjuntos $S,T$ con $S\times T$ entero ocupado y $|S||T|>n$.
  Esta última cota es necesaria en 810. Si ambas partes tienen al menos
  dos vértices, cada par de aristas del biclique está contenido en un
  mismo cuadrilátero y por tanto las aristas tienen colores distintos.
  Si una parte tiene un vértice, la otra tiene menos de $n$ por la
  ausencia de lazos.
* Sobre cualquier cuerpo, toda familia de $s$ columnas de $A$ tiene rango
  al menos $s/32$, y las familias de hasta cuatro columnas son linealmente
  independientes para $n$ grande incluso tras borrar $n^{2/3}$ filas
  cualesquiera. Se cumplen los tests de [energía aditiva](../orquestador/energia_por_cocientes.md)
  y [discrepancias](../orquestador/energia_hamming.md) en toda subfamilia.
  Lo mismo vale para las filas.
* En el recubrimiento bipartito, la cuenta global de
  [octaedros ordinarios](../../../notes/octahedra.md) es $o(n^5)$.
  En cambio, hay subtablas de tamaño creciente que no cumplen esa cota
  en su propia escala. Con los colores dados, todo subgrafo que satisfaga
  exactamente la condición de 810 tiene $o(n^2)$ aristas.

La idea de usar signos dependientes de dos índices procede de los
[giros por bits](../../../notes/signed-rotations.md). En el
[ejemplo de dos niveles](defecto_hereditario.md) se imponía la cota
hereditaria de octaedros. Aquí se desea separar uniformemente las filas,
trabajar con aristas no orientadas y tener casi todos los vértices en
cada dominio.

## Elección de las funciones lineales

Tomemos $E=\mathbb F_2^d$, $m=2^d$, $l=\lceil 4m/d\rceil$,
$V_0=\mathbb F_2^l$, $K=2^l$, $n=mK$, con $d\to\infty$. Elegimos
independientemente vectores $g_k$ uniformes en $V_0$ para $0\ne k\in E$.
Salvo probabilidad $o(1)$ son no nulos, distintos dos a dos, y
$$
     \left|\sum_{k\ne0}(-1)^{a\cdot g_k}\right|
                \le 3\sqrt{lm}\qquad (0\ne a\in V_0).             \tag{1}
$$
La última afirmación se sigue de Hoeffding y la unión sobre $2^l-1$
vectores $a$.

Para cada $i\ne0$ necesitamos una aplicación lineal $h_i:E\to V_0$ tal que
$$
 h_i(i)=0,\qquad \operatorname{im} h_i\subseteq g_i^\perp,\qquad
 h_i(k)\cdot g_k=1 \quad(k\notin\{0,i\}).                           \tag{2}
$$
Justificamos que es posible imponer aún más condiciones. Tomemos $i\ne0$ y un
subespacio $U\subset E$ de dimensión uno o dos que contenga a $i$.
Fijado $g_i\ne0$, las formas lineales
$$
           h\longmapsto h(k+U)\cdot g_k,\qquad k\notin U,
 \quad h\in\operatorname{Hom}(E/U,g_i^\perp)
$$
son linealmente independientes con probabilidad $1-o(1)$ simultáneamente
para todas las elecciones. En efecto, para un subconjunto no vacío de índices
$k$ cuyas imágenes generan dimensión $a$, la probabilidad de que las formas
correspondientes sumen cero es $2^{-(l-1)a}$. Basta condicionar todas las
$g_k$ salvo las de $a$ imágenes independientes. Sus restricciones al dual de
$g_i^\perp$ deben tomar valores prescritos. Hay a lo sumo $2^{da}$ maneras
de escoger un subespacio de dimensión $a$ en $E/U$ y dentro de su preimagen
a lo sumo $2^{4\cdot 2^a}$ subconjuntos. Otra cota para este último número
es $2^m$. La unión cuesta por pareja $(i,U)$ a lo sumo
$$
       \sum_{a=1}^{d}2^{da+\min(m,4\cdot2^a)-(l-1)a}.
$$
Para $a\le d/2$ los sumandos son a lo sumo $2^{-\Omega(m/d)}$ y para
$a>d/2$ son a lo sumo $2^{-\Omega(m)}$. Hay a lo sumo $m^2$
elecciones de $(i,U)$.

Fijamos $g$ con estas propiedades. El caso $U=\langle i\rangle$ da la
solvencia de (2). Elijamos las $h_i$ uniformes e independientes dentro de
sus respectivos conjuntos de soluciones. Si $x\notin\{0,i\}$, la imagen
$h_i(x)$ es uniforme sobre los $b\in g_i^\perp$ con
$b\cdot g_x=b\cdot g_{x+i}=1$. Para ver que todos se realizan, se prescribe
$h_i$ en $U=\langle i,x\rangle$ y se extiende linealmente a $E$ con valores
en $g_i^\perp$. Las condiciones restantes de (2) se ajustan sumando una
aplicación que factoriza por $E/U$ y usando la independencia ya demostrada.
La uniformidad se sigue de que todas las fibras no vacías tienen igual
tamaño. Cada átomo tiene masa a lo sumo $2^{3-l}$. Para todo cuarteto
de índices no nulos distintos $i,j,k,r$, y todo $x\ne0$, uno de los
cuatro índices difiere de $x$. Por independencia la probabilidad de que
$(h_i+h_j+h_k+h_r)(x)=0$ es a lo sumo $2^{3-l}$. Sumando sobre a lo sumo
$m^5$ elecciones fijamos también
$$
    \ker(h_i+h_j+h_k+h_r)=\{0\}
                     \quad(i,j,k,r\text{ distintos no nulos}).      \tag{3}
$$

## El grafo de partida

Sobre $E\times V_0$ ponemos una arista entre $(x,a)$ e $(y,b)$ cuando
$k=x+y\ne0$ y $(a+b)\cdot g_k=0$. El grafo es simétrico y su grado
es $(m-1)K/2$. Llamemos $A_0,H_0$ a las matrices antes de la perturbación.
Para cada $i\ne0$ y $c\in g_i^\perp$ tomamos la permutación
$$
         p_{i,c}(x,a)=(x+i,a+h_i(x)+c).
$$
Por (2) es una involución sin puntos fijos y empareja aristas del grafo.
Recíprocamente una arista como la anterior fija $i=k$ y $c=a+b+h_i(x)$,
la misma elección al intercambiar los extremos. Queda una factorización
en $(m-1)K/2$ emparejamientos perfectos.

Si $x+y=k\notin\{0,i\}$, aplicar $p_{i,c}$ a ambos extremos cambia la
paridad de $(a+b)\cdot g_k$ en $h_i(k)\cdot g_k=1$. Por fila hay a lo sumo
$2K$ excepciones a la inversión del signo. Para dos aristas distintas
$\{u,p_{i,c}u\}$ y $\{v,p_{i,c}v\}$ de un color, si los dos pares de signos
opuestos se invierten, en la matriz $2\times2$ de los cruces queda un uno
por cada diagonal. Los dos unos comparten una fila o una columna.

Las filas de $H_0$ en vértices de primeras coordenadas distintas son
ortogonales. En una fibra de columnas con primera coordenada $y$ basta
sumar sobre $b$ el carácter no constante de frecuencia $g_{x+y}+g_{x'+y}$
cuando $y\notin\{x,x'\}$. Si $y=x$ o $y=x'$ queda un único carácter no
constante multiplicado por el signo $-1$. Para dos vértices con primera
coordenada $x$ y segundos índices $a\ne a'$, el producto interno es
$$
           K\left(1+\sum_{k\ne0}(-1)^{(a+a')\cdot g_k}\right).
$$
Por (1) su módulo no supera $\eta n$, con
$\eta=m^{-1}+3\sqrt{l/m}=O(d^{-1/2})$.

Para contar octaedros de la tabla simétrica, sumamos sobre cada palabra
de cuatro colores el cuadrado del número de puntos fijos del producto de
las cuatro involuciones. En efecto las traspuestas son iguales a las
originales, de modo que se cuentan las dos realizaciones del mismo patrón
de colores en rectángulos ordenados. Se requiere $\sum_{j=1}^4 i_j=0$ y
para un $x$ dado el desplazamiento de la segunda coordenada tiene forma
$\sum_j h_{i_j}(x)+b+\sum_j c_j$, donde $b$ sólo depende de los $i_j$
y del orden. Para fijar dos puntos de primeras coordenadas $x,y$ se
requiere $(\sum_j h_{i_j})(x+y)=0$. Los tres primeros $c_j$ dejan a lo
sumo una elección del cuarto. Hay $K^2$ opciones de las segundas
coordenadas de los puntos. Si los cuatro índices son distintos, (3) deja
sólo $m$ elecciones para $(x,y)$, y hay a lo sumo $m^3$ palabras de
primeros índices. Si alguno se repite, la suma cero obliga a dos parejas,
de modo que hay a lo sumo $3m^2$ palabras con a lo sumo $m^2$ elecciones
de $(x,y)$. En total hay a lo sumo $4m^4K^5=4n^5/m$ octaedros.

## Una perturbación de densidad evanescente

Sea $\rho=d^{-1/16}$. Borramos independientemente cada arista con
probabilidad $\rho$, manteniendo el color de las que quedan. Con
probabilidad tendente a uno cada vértice pierde a lo sumo $2\rho n$
aristas y cada color omite a lo sumo $2\rho n$ vértices, por Chernoff y
una unión sobre vértices y colores. Para un color y una fila dados,
la cota $2K$ de excepciones a la inversión de signo aumenta a lo sumo
en $4\rho n$, por las dos filas implicadas. El producto interno de dos
filas de signos cambia en valor absoluto a lo sumo en $8\rho n$. La
cuenta de octaedros sólo puede bajar.

**Bicliques.** En el grafo inicial, si $S$ tiene $t$ vértices, la suma
de las $t$ filas de signos, en una columna uniforme, tiene media no
positiva y varianza a lo sumo $t+\eta t^2$. Un vecino común da el valor
$t$. Por la desigualdad unilateral de Chebyshev,
$$
        \frac{|N(S)|}{n}\le
            \frac{1+\eta t}{t+1+\eta t}\le\frac1t
                          \quad(1\le t\le d^{1/8})
$$
para $d$ grande, pues $\eta t(t-1)\le1$. Para
$d^{1/8}< t\le\lceil\sqrt n\rceil$, la probabilidad de algún biclique
con una parte de $t$ vértices y la otra de $u=\lceil n/t\rceil$ es
a lo sumo
$$
     \binom nt\binom nu e^{-\rho tu}
       \le \exp\big(t\log(en/t)+u\log(et)-\rho tu\big).
$$
Las dos partes deben ser disjuntas por la ausencia de lazos. El exponente
es a lo sumo $-\rho n/2$ para $d$ grande, ya que
$\log(et)/t=o(\rho)$ uniformemente en el intervalo y
$t\log(en/t)=o(\rho n)$. Podemos sumar en $t$. Un biclique de área
mayor que $n$ con ambas partes más grandes contendría ya uno de los
excluidos.

**Rangos.** Para $s$ columnas prefijadas con $1\le s\le n/8$, usamos
sólo las filas fuera de esos $s$ vértices. Incluso si se quitan de
antemano $n^{2/3}$ filas, quedan en cada columna al menos $n/3$ posiciones
originalmente ocupadas para $d$ grande, y todos los ensayos de borrado son
independientes. Fijado un cuerpo, revelamos las columnas sucesivamente.
La probabilidad condicional de que una caiga en el espacio generado por
las anteriores es a lo sumo $(1-\rho)^{n/3-s}$, para $d$ suficientemente
grande como para que $\rho<1/2$. Se eligen a lo sumo $s$ coordenadas que
determinan cada vector del espacio, se revelan y se exige acertar las
demás. Por tanto la probabilidad de rango menor que $s/2$ es a lo sumo
$2^s\exp(-\rho ns/10)$. Para $s\le4$ la probabilidad de cualquier
dependencia se acota por $s\exp(-\rho n/5)$.

Basta comprobar los racionales y los cuerpos primos de característica
a lo sumo $s^{s/2}$, por la cota de Hadamard de cualquier menor entero
no nulo de orden a lo sumo $s$. El logaritmo del número de elecciones
de $s$ columnas, filas retiradas y cuerpo es $O((s+n^{2/3})\log n)$,
así que las probabilidades anteriores se pueden sumar también en $s$.
Si $s>n/8$, basta la cota de rango sobre $\lfloor n/8\rfloor$ de las
columnas. Obtenemos las afirmaciones de rango e independencia y elegimos
una realización que satisfaga todos los requisitos simultáneamente.

**Discrepancias de cuatro columnas.** En una familia de $s$ columnas,
para $0\le h<n^{2/3}$ sólo hay $O(s^2)$ cuádruplas ordenadas con
$\|v_1+v_2-v_3-v_4\|_0\le h$ sobre un cuerpo cualquiera, por la
independencia tras retirar las filas de la discrepancia. Aquí
$\|\cdot\|_0$ cuenta coordenadas no nulas. Para $n^{2/3}\le h<n/8$,
dadas tres columnas hay a lo sumo una cuarta posible, pues las distancias
entre columnas distintas son $(1/2+o(1))n$. Por tanto la cuenta es
a lo sumo $s^3\le h^2s^2$. Para $h\ge n/8$ basta la cota trivial
$s^4\le 64h^2s^2$. Todo ello satisface la
[cota de discrepancias](../orquestador/energia_hamming.md) con paleta
comparable con $n$.

## Qué falla en el ejemplo

En una pareja de fibras $x\ne y$ las aristas originales son una unión
de dos bicliques según el bit $a\cdot g_{x+y}=b\cdot g_{x+y}$. Los colores
en ese bloque equivalen a la suma $a+b$ en $V_0$. En cada biclique
inicial de lado $K/2$ hay $(K/2)^5$ octaedros. De hecho se eligen tres
colores que determinan el cuarto y luego una fila inicial para cada
rectángulo. Borrar $o(K^2)$ aristas en el biclique elimina sólo $o(K^5)$
octaedros, pues cada arista aparece en $O(K^3)$ por traslación. En media
sobre los bicliques se borra esa fracción evanescente.

Toda selección de densidad fija positiva en $V_0\times V_0$ contiene un
cuadrado de esquinas $(a,b),(a+h,b),(a,b+h),(a+h,b+h)$ con $h\ne0$,
para $l$ suficientemente grande. Es la aplicación del
[teorema de Hales–Jewett en densidad](https://arxiv.org/abs/0910.3926)
a las palabras de longitud $l$ sobre las cuatro parejas de bits. Una
recta combinatoria da el mismo conjunto no vacío de coordenadas variables
en ambos argumentos. Dos diagonales de ese cuadrado repiten el color por
la característica dos. La cota es uniforme, así que sumando en los bloques
cualquier subgrafo arcoíris con los colores dados tiene $o(n^2)$ aristas.
Las pruebas de corte en ventanas y de rango de la máscara global no ven
esa concentración local de colores.

## Control finito

El [verificador](verifica_simetria_ventanas.py), con
[salida](verificacion_simetria_ventanas.txt), se ejecuta en esta carpeta con
`python3 -B verifica_simetria_ventanas.py`. Usa semilla 810281019. Para dos
pares pequeños de parámetros, elegidos sin imponer la fórmula asintótica
de $l$, resuelve (2), comprueba (3), la factorización y los productos
internos exactos. Contrasta los signos para todos los argumentos de orden
32 y para una muestra de orden 512. En la primera instancia compara la
cuenta por núcleos con la suma directa sobre las palabras de longitud
cuatro. Los controles no prueban (1) ni las estimaciones probabilísticas
en la perturbación.
