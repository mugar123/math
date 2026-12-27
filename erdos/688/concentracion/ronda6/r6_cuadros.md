# Sexta ronda. Cuádruplas de dos primos bajos y dos altos

## 1. Resultado

Sean $c=9/25$, una clase por primo $n^c<p\le n$, y $U\le 0,00002n$ huecos. Fijemos parámetros de una fila de la tabla. Usamos el exponente $x_p=\log_n p$. Los primos bajos satisfacen $a<x_p\le z-b$ y los altos $b<x_q\le z-a$. Un cruce permitido entre ellos exige $x_p+x_q\le z$. En todos los casos $a\ge c$, $b\ge1/2$ y $a+b<z<1$.

| $a$ | $b$ | $z$ | $7/2-3z$ | margen bruto mínimo |
|---:|---:|---:|---:|---:|
|0,36|0,50|0,955|0,635|0,000100|
|0,36|0,53|0,988|0,536|0,000167|
|0,36|0,54|0,999|0,503|0,000195|
|0,40|0,50|0,99995|0,50015|0,000037|

Consideramos una cuádrupla formada por dos primos bajos distintos y dos altos distintos que aciertan todos en una misma posición, donde los cuatro cruces son permitidos. La posición es única porque los dos primos altos tienen producto mayor que $n$. Para cada $\gamma<7/2-3z$, incluso borrando por adelantado un conjunto arbitrario de a lo sumo $n^\gamma$ posiciones, se pueden elegir $\gg n$ cuádruplas con las siguientes propiedades simultáneas.

* Ningún par de primos altos se repite. Ningún cruce bajo-alto se repite en la misma posición.
* Cada primo $p$ que participa lo hace en entre $\delta n/p$ y $2n/p$ cuádruplas para alguna constante $\delta>0$ independiente de $n$. Los primos utilizados a cada lado tienen masa recíproca separada de cero.
* La proyección a los pares altos es un grafo simple con $\gg n$ aristas. Se pueden elegir $\gg n^b$ aristas sin repetir primos altos. Para las filas con $b<7/2-3z$ se puede exigir que tampoco se repita la posición.
* En las cuatro filas se pueden elegir $\gg n^a$ cuádruplas sin repetir **ninguno de los cuatro primos ni la posición**. En particular la segunda fila da $\gg n^{0,53}$ con altos y posiciones distintos, y la cuarta $\gg n^{0,4}$ con todos los primos y las posiciones distintos.

La primera fila exige más de $n^\gamma$ posiciones con dos altos y dos bajos para todo $\gamma<0,635$. La tercera obliga a que los primos superiores a $n^{0,54}$ produzcan $\gg n$ encuentros mutuos sobre posiciones con al menos dos bajos. Excluye, por ejemplo, que todas las intersecciones entre esos altos estén en $O(n^{0,5})$ posiciones. La cantidad lineal se refiere a cuádruplas, no a posiciones ni a la redundancia.

## 2. Presión de los cruces

Sea $A(m)$ el número de cruces permitidos en $m$, $t(m)$ el número total de etiquetas y $W=\sum_m(t(m)-1)_+$. Por CRT y Mertens
$$
 \sum_m A(m)=n\left(\int_a^{z-b}\log\left(\frac{z-x}{b}\right)\frac{dx}{x}+o(1)\right),
 \qquad W=n(\log(1/c)-1+o(1))+U.
$$
Para el error de redondeo basta contar los pares con producto $\le n^z$, a lo sumo $O(n^z\log n)$. El margen bruto es la integral menos $\log(1/c)-1$. La identidad
$$
 \int_a^{z-b}\log\left(\frac{z-x}{b}\right)\frac{dx}{x}
 =\log((z-b)/a)\log(z/b)+\operatorname{Li}_2(a/z)-\operatorname{Li}_2(1-b/z)
$$
permite certificar las cuatro cotas por series racionales en [r6_cuadros.py](r6_cuadros.py). El resto tras 150 términos de $\sum_{j\ge1}t^j/j^k$ se acota superiormente por $t^{151}/(151^k(1-t))$.

Usamos el segundo momento recortado de [presionalta §1](presionalta.md) y el tercero de [momentobanda](momentobanda.md). Para cualquier $E$ de tamaño $\le n^\gamma$ con $\gamma<7/2-3z$ se tiene
$$
 \sum_{m\in E}A(m)=o(n).\tag{1}
$$
Para comprobar la extensión a $z$ cercano a uno, partimos los bajos en franjas diádicas de extremo inicial $n^u$ con $a\le u\le z-b<1/2$, y acotamos los altos correspondientes por $n^v$ con $v=z-u$. Esos $v$ están en $[1/2,0,64]$. Sean $d,D$ los grados respectivos. Por las estimaciones citadas se escribe $d=g+h,D=G+H$ con
$$
 \sum g^3\ll n^{(1+3u)/2},\quad \sum h\ll n^u,
 \qquad \sum G^2\ll n^{v+1/2}(\log n)^{O(1)},\quad \sum H\ll n^v.
$$
Para $h$ se usa el argumento de dos divisores por diferencia en la franja diádica, aun completando los primos ausentes. Para la parte alta se suman las normas cuadráticas por Minkowski. Las constantes admiten uniformidad porque $u$ está en un compacto de $(1/3,1/2)$. Los términos con alguna cola cuestan $O(n^{u+v})=O(n^z)$. Hölder da para el resto
$$
 \sum_E gG\ll n^{(1+3u)/6+(v+1/2)/2+\gamma/6}(\log n)^{O(1)}
 =n^{(5/2+3z+\gamma)/6}(\log n)^{O(1)}.
$$
El exponente es estrictamente menor que uno y podemos sumar todas las franjas. Esto prueba (1).

En particular fuera de $E$ tenemos
$$
 \sum_{m\notin E} (A(m)-(t(m)-1)_+)_+\ge \varepsilon n\tag{2}
$$
con $\varepsilon=10^{-5}$ y $n$ suficientemente grande en cada una de las cuatro filas.

## 3. Empaquetamiento local

En cada posición fijamos los $j$ bajos incidentes ordenados por tamaño. Los altos incidentes se ordenan también por tamaño. Los vecinos permitidos del bajo de índice $i$ son los primeros $k_i$ altos, con $k_1\ge\cdots\ge k_j$. Si $j=0$ no hay presión. Para $j\ge1$ se tiene $t\ge j+k_1$, de donde
$$
 (A-(t-1)_+)_+\le\sum_{i=2}^j(k_i-1)_+
 \le2\sum_{2\mid i,\ 2\le i\le j}(k_i-1)_+.\tag{3}
$$
La segunda cota agrupa cada índice par con el impar siguiente. Además $\sum_m j(m)^2\le 2n$ para $n$ suficientemente grande por Mertens y CRT hasta $\sqrt n$.

Sea $B=10^6$ fijo. Omitimos los índices pares con $k_i<j/B$. En el lado derecho de (3) se pierde en cada posición a lo sumo $j^2/B$ y por tanto $\le 2n/B$ en total. Para cada índice par retenido con $k_i\ge2$ usamos los primos bajos $i-1,i$. Buscamos parejas entre los primeros $k_i$ altos. Procesamos los índices por orden creciente y prohibimos los pares altos empleados ya $2B$ veces en la misma posición. Como en cada etapa anterior se usó un emparejamiento, cada alto participa hasta ahora en a lo sumo $j/2$ parejas contando repeticiones. El grafo prohibido tiene por ello grado máximo $\le j/(4B)\le k_i/4$. Un emparejamiento maximal en el grafo permitido deja a lo sumo $1+k_i/4$ vértices sin cubrir, puesto que estos forman una clique prohibida. Su tamaño es al menos $(3k_i/4-1)/2\ge(k_i-1)/4$. Cada pareja aporta una cuádrupla con los dos bajos del índice actual.

De (2) y (3) se han obtenido al menos $(\varepsilon-2/B)n/8$ cuádruplas. Los cruces individuales no se repiten en una misma posición, pues los bajos están emparejados de forma disjunta y en cada etapa las parejas altas también lo son. Cada par alto aparece en a lo sumo $2B$ cuádruplas, todas en su única posición de encuentro. Guardando una sola por cada par alto sobreviven al menos $\kappa n$ con $\kappa=(\varepsilon-2/B)/(16B)>0$.

## 4. Grados y emparejamientos

Para una etiqueta $p$, la cantidad de cuádruplas en que participa está acotada por el número total de cruces que la contienen con posición, ya que cada cuádrupla requiere dos de esos cruces y no se reutilizan. Cada pareja permitida $(p,q)$ aporta a lo sumo $n/(pq)+1\le2n/(pq)$ por CRT. La masa recíproca del lado opuesto es inferior a uno en las cuatro filas, por lo que la cota $2n/p$ anunciada vale para todo primo participante.

Borramos sucesivamente los primos con menos de $\delta n/p$ incidencias en las cuádruplas restantes, eliminando a la vez sus cuádruplas. El coste total es a lo sumo $2\delta n$ porque la masa de todos los primos admisibles es menor que dos. Con $\delta=\kappa/4$ quedan al menos $\kappa n/2$ cuádruplas, y la cota superior de grado da la masa recíproca positiva de ambos lados.

Para exigir posiciones distintas en un emparejamiento de tamaño $\gg n^r$ con $r<7/2-3z$, podemos eliminar de antemano las posiciones con $A(m)>n^{1-r}$. Son $O(n^r)$ por la suma de $A$. Su unión con el conjunto borrado inicial sigue satisfaciendo (1) usando un exponente ligeramente mayor que $\max(r,\gamma)$ y menor que $7/2-3z$. En cada posición quedan entonces a lo sumo $n^{1-r}$ cuádruplas. Para $r=b$, una elección y el borrado de todas las cuádruplas que compartan un alto o la posición cuesta a lo sumo $5n^{1-b}$. Si no se exige posición distinta se omite ese recorte y basta $4n^{1-b}$ sin condición adicional sobre $b$. Para $r=a$ podemos prohibir también los dos bajos y se pierden a lo sumo $9n^{1-a}$ por elección. Esto da los tamaños indicados.

## 5. Qué restricción sigue faltando

Un coste lineal de parejas altas no basta para cargar linealmente a la redundancia. En una posición con $k$ altos pueden utilizarse $\binom{k}{2}$ pares distintos pagando solo $k-1$ de redundancia alta. El [modelo entero sin orden](r6_perfiles.md) realiza la parte puramente combinatoria de esta presión, con grados de orden a lo sumo $\sqrt{\log n}$ y sin necesidad de compartir una fracción positiva de posiciones. La estructura aritmética que aquí no se ha explotado es que las posiciones de todas las aristas incidentes en un alto $q$ deben alinearse con paso $q$, y al mismo tiempo cada cruce con un bajo $p$ tiene paso $pq$ en el intervalo global. No se deduce una contradicción para las clases arbitrarias.
