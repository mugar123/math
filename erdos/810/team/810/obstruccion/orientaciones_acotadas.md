# Esperanzas condicionales acotadas que conservan la diagonal de cada color

28 de diciembre de 2026. Argumento de investigación para el problema 810. El ingrediente de norma nuclear es la [proyección de pruebas sobre una etiqueta](../orquestador/rango_caja.md), con los papeles de dos de las partes intercambiados. No se recorta una truncación singular, que puede presentar [picos de energía](picos_singulares.md). La aproximación usa matrices distintas en los diferentes colores, obtenidas de una misma lista de matrices comunes.

## 1. Resultado

Sean $X,I,Y$ tres partes de tamaño $n$, tras añadir índices vacíos. Un color $i\in I$ es una biyección parcial $p_i:S_i\to T_i$ de filas de $X$ en columnas de $Y$. Sus gráficos son disjuntos y $A$ indica su unión. Se supone que cada rectángulo completo no degenerado tiene cuatro colores. Para $x,u\in X$ escribimos
$$
   U_i(x,u)=1_{x,u\in S_i} A(x,p_i u),
$$
con valor cero si no está definido el segundo factor. En el dominio $S_i^2$ la diagonal vale uno y las posiciones $(x,u),(u,x)$ con $x\ne u$ no están ambas ocupadas.

**Proposición.** Existen una partición $\chi:X\times I\to[k]$, que distingue si $x\in S_i$, y matrices $B_i$ con las propiedades siguientes. Se puede hacer que $k$ crezca tan despacio como se quiera, dentro de una cota que tienda a infinito.

* Para cada $i$, $0\le B_i\le1$, y se anula fuera de $S_i^2$. Se conservan exactamente las condiciones
$$
 B_i(x,x)=1 \ (x\in S_i),\qquad B_i(x,u)+B_i(u,x)\le1 \ (x\ne u).       \tag{1}
$$
* Existen $k^2$ matrices comunes $B_{ab}$ en $X\times X$ con
$$
             B_i(x,u)=B_{\chi(x,i),\chi(u,i)}(x,u).                  \tag{2}
$$
Su fórmula es el promedio de $U_j(x,u)$ entre los $j$ con la misma pareja de clases que $i$ en esos dos puntos.
* Se tiene
$$
    \mathbb E_i \|B_i\|_*=o(n^{3/2}),\qquad
    \|U-B\|_{\Box^3}=o(1),                                        \tag{3}
$$
donde $\|\cdot\|_*$ es la norma nuclear y la norma de caja usa las variables $x,u,i$ con medias uniformes. En consecuencia, salvo en una fracción $o(1)$ de los colores, cada $B_i$ está a distancia $o(n)$ en norma de Frobenius de una matriz de rango $o(n)$.
* Para cualquier $t$ fijo, se toman $t$ colores independientes uniformes. En cada pareja de filas del dominio común se pide en cada capa uno de los tres estados $10,01,00$ de las dos orientaciones. El indicador del patrón difiere en norma de corte esperada $o(1)$ del producto de las probabilidades
$$
            B_i(x,u),\quad B_i(u,x),\quad 1-B_i(x,u)-B_i(u,x)        \tag{4}
$$
correspondientes a cada capa. Se pone a cero la diagonal y todo lo exterior al dominio común. La norma de corte se normaliza por $n^2$.

La regla (1) es lineal en las probabilidades. No se afirma $B_i(x,u) B_i(u,x)=0$ fuera de la diagonal. La parte de rango pequeño aproximada en (3) tampoco tiene por qué mantener la diagonal exacta. La matriz **acotada de (2)** sí la mantiene.

## 2. La partición con la pareja de filas sin comprimir

Fijemos $0<\epsilon<1$. Se parte de la partición de $X\times I$ en los dos estados de incidencia. Se puede incorporar cualquier partición adicional de tamaño fijo. Tomamos
$$
 B(x,u,i)=\mathbb E[U(x,u,i)\mid x,u,\chi(x,i),\chi(u,i)] .
$$
Esto prueba (1) y (2) para cualquier elección de $\chi$, pues el conjunto de colores usado al intercambiar $x,u$ es exactamente el mismo. En particular la diagonal se condiciona en un conjunto que contiene al propio $i$.

Sea $R=U-B$. Usamos la convención
$$
 \|R\|_{\Box^3}^8 =
 \mathbb E_{x_0,x_1,u_0,u_1,i_0,i_1}
     \prod_{\alpha,\beta,\gamma\in\{0,1\}}
                   R(x_\alpha,u_\beta,i_\gamma).
$$
Esta media es no negativa por Cauchy–Schwarz o por agrupación respecto de dos copias de una de las variables. Si supera $\epsilon^8$, fijar $x_1,u_1,i_1$ en el producto muestra que hay funciones $f(x,u),g(x,i),h(u,i)$, acotadas en valor absoluto por uno, tales que
$$
          \mathbb E R(x,u,i) f(x,u)g(x,i)h(u,i)>\epsilon^8.
$$
En efecto, cada uno de los otros siete factores depende a lo sumo de dos variables libres y se puede asignar a una de las tres parejas.

Aproximamos $g,h$ uniformemente a distancia $\epsilon^8/4$ por funciones con un número acotado de valores en $[-1,1]$. Refinamos $\chi$ por **ambas** particiones de $X\times I$ que dan estas funciones. En la nueva esperanza condicional $B'$ el producto de prueba redondeado ya es medible, pues se habían retenido todas las funciones de $x,u$. Se obtiene $\|B'-B\|_2\ge\epsilon^8/2$ en medida de probabilidad. Por ortogonalidad la media de $B^2$ aumenta al menos $\epsilon^{16}/4$. Tras a lo sumo $4/\epsilon^{16}$ refinamientos se tiene $\|R\|_{\Box^3}\le\epsilon$, con un número de clases acotado sólo en función de $\epsilon$ y de la partición inicial.

## 3. Cota nuclear tras condicionar

Fijamos $k$ y cualquier partición con $k$ clases como antes. Escribamos $D_{a,j}$ para la matriz diagonal con entradas $1_{\chi(x,j)=a}$ y pongamos
$$
\begin{aligned}
 V_{ab}(x,u)&=\mathbb E_j 1_{\chi(x,j)=a}1_{\chi(u,j)=b} U_j(x,u),\\
 W_{ab}(x,u)&=\mathbb E_j 1_{\chi(x,j)=a}1_{\chi(u,j)=b}.
\end{aligned}
$$
Tenemos $0\le V_{ab}\le W_{ab}\le1$ y $B_{ab}=V_{ab}/W_{ab}$, con el cociente nulo en los ceros del denominador.

La matriz $V_{ab}$ cumple uniformemente
$$
                       \|V_{ab}\|_*=o(n^{3/2}).                         \tag{5}
$$
En efecto, tratamos $u$ como etiqueta y las parejas $(j,y)$ como posiciones de una tabla latina parcial mediante $y=p_j u$. La expresión en (5) es la [proyección de una prueba de parejas](../orquestador/rango_caja.md) pues
$$
 V_{ab}(x,u)=\frac1n \sum_{j,y:\ p_j u=y}
       A(x,y)\,
       (1_{\chi(x,j)=a}1_{x\in S_j})\,
       1_{\chi(p_j^{-1}y,j)=b}.
$$
Cada factor depende sólo de una pareja de $x,j,y$. El último se hace cero fuera de la tabla. El recuento de octaedros ordinarios es $o(n^5)$ por la [cota revisada](../../../notes/octahedra.md) y es [simétrico en las tres partes](../../../notes/unbalanced-octahedra.md). Aquí no se cambia el papel de los colores al exigir la condición arcoíris.

Multiplicar entrada a entrada por $W_{ab}$ no aumenta la norma nuclear de ninguna matriz $C$. De hecho
$$
                 W_{ab}\circ C=\mathbb E_j D_{a,j} C D_{b,j}.
$$
Lo mismo vale para las potencias entrada a entrada de $W_{ab}$. Para todo $\eta>0$ fijo se sigue
$$
                  \left\|\frac{V_{ab}}{W_{ab}+\eta}\right\|_*
                  =o_\eta(n^{3/2}).                                   \tag{6}
$$
Para ello se aproxima uniformemente $t\mapsto1/(t+\eta)$ en $[0,1]$ por un polinomio con error $\xi>0$. El polinomio cuesta a lo sumo la suma de valores absolutos de sus coeficientes por (5). El resto tiene norma nuclear a lo sumo $\sqrt n$ veces su norma de Frobenius, es decir, a lo sumo $\xi n^{3/2}$. Se deja tender $\xi$ a cero.

Sea $B'_i$ la matriz obtenida de (2) con esos cocientes de (6). Es suma de $k^2$ términos de la forma $D_{a,i}(V_{ab}/(W_{ab}+\eta))D_{b,i}$, de modo que $\|B'_i\|_*=o_{k,\eta}(n^{3/2})$ uniformemente. Además
$$
 \mathbb E_i\mathbb E_{x,u}|B_i(x,u)-B'_i(x,u)|^2
 \le \mathbb E_{x,u}\sum_{a,b} W_{ab}(x,u)
                \left(\frac{\eta}{W_{ab}(x,u)+\eta}\right)^2
 \le k^2\eta.
$$
Por Cauchy–Schwarz, $\mathbb E_i\|B_i-B'_i\|_*\le k\sqrt\eta\,n^{3/2}$. Se deja tender $\eta$ a cero para $k$ fijo. Esto demuestra la primera afirmación de (3) para cualquier partición de tamaño fijo. Al hacer $\epsilon$ tender a cero lentamente en el apartado anterior, las dos afirmaciones de (3) valen a la vez. Para la afirmación de aproximación en rango basta la desigualdad $\sum_{j>r}\sigma_j(B_i)^2\le\|B_i\|_*^2/r$ y Markov.

## 4. Patrones de varias capas independientes

Para una capa se desarrolla el indicador de $00$ fuera de la diagonal como $1-U_i(x,u)-U_i(u,x)$ en el dominio. En cada estado la diferencia al sustituir $U$ por $B$ es $R$, su traspuesta o la suma de ambas cambiada de signo. Al multiplicar y telescopar hay un solo factor residual en cada sumando. Fijadas las otras capas, todos los demás factores se agrupan en una matriz fija $C(x,u)$ de entradas acotadas por uno. Se puede imponer el dominio del color residual mediante restricción del corte en filas y columnas, y se quita la diagonal con coste $O(1/n)$.

Para cualquier tal $C$ la cuarta potencia de la norma de corte de $C\circ R_i$ se acota por la media del producto en las cuatro esquinas de un rectángulo ordenado, por dos aplicaciones de Cauchy–Schwarz. Promediando en $i$ y aplicando otra vez Cauchy–Schwarz en las cuatro filas se obtiene
$$
 \mathbb E_i\|C\circ R_i\|_\square^4
 \le \left(\mathbb E_{x,x',u,u'}
   [\mathbb E_i R_i(x,u)R_i(x',u)R_i(x,u')R_i(x',u')]^2\right)^{1/2}
 =\|R\|_{\Box^3}^4 .
$$
El mismo argumento sirve para la traspuesta. La cota es uniforme en $C$, así que se pueden promediar las demás capas. Esto prueba (4) en el sentido indicado.

## 5. Límite del paso

En (2) se mantiene toda la información de la pareja de filas y se comprime únicamente la información del color que llega a cada fila. Un paso posterior debe usar que en la diagonal el índice de la etiqueta viene dado por una única celda del tablero. Una identidad entre los promedios de los tres estados fuera de la diagonal no basta por sí sola para recuperar esa información.

## 6. Otros gráficos y comprobaciones

Para cualquier familia prefijada de aplicaciones $\phi:X\to X$ se puede exigir que $B_i(x,\phi(x))=U_i(x,\phi(x))$ y $B_i(\phi(x),x)=U_i(\phi(x),x)$ para toda $x,i$. Basta añadir a la partición inicial de $(x,i)$ los dos bits indicados por cada aplicación. El enunciado de (3) se mantiene cuando la cantidad de aplicaciones es fija o crece suficientemente despacio por diagonalización. Las aplicaciones pueden depender de la tabla.

El programa [verifica_orientaciones_acotadas.py](verifica_orientaciones_acotadas.py) prueba las identidades de la esperanza condicional, el cálculo de $V_{ab}$ al cambiar de etiqueta, las restricciones en la diagonal y en una permutación, la cota del error de denominador regularizado y el incremento de energía por refinamiento de la partición. Se usan restricciones y reetiquetados del [ejemplo de orden siete](../../../notes/operator.md), con semilla 81028195. La [salida](verificacion_orientaciones_acotadas.txt) de *python3 -B verifica_orientaciones_acotadas.py* muestra las medias de energía y de la octava potencia de la norma de caja. Las comprobaciones con fracciones exactas no intervienen en el argumento asintótico.
