# Aproximación cuadrática de la máscara mediante productos de colores

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. El resultado funciona para cualquier aproximante real, con una cota mejor si sus entradas están acotadas. Permite distinguir el rango proporcional a $\log n$ de los rangos superiores en la [dispersión de perfiles](../orquestador/concentracion_mascaras.md). No excluye todos los rangos sublineales.

## 1. Estimación

Sea $A$ la máscara de un tablero propio y arcoíris de orden $n$, con a lo sumo $Cn$ colores y al menos $\delta n^2$ celdas, para $C\ge1$ y $\delta>0$ fijos. Sea $B$ una matriz real de rango $r$ y $e=\|A-B\|_F/n$. Se escribe $p=1$ sin más hipótesis, y $p=2$ si las entradas de $B$ están acotadas en valor absoluto por uno.

Existen $a,b,D>0$ que dependen sólo de $\delta,C$, con $a,b<1$, tales que, para $e$ suficientemente pequeño y **para todo entero $t\ge1$**,

$$
        \binom{r+t-1}{t}^{\!2}
        \ \ge\ b n a^t \left(1-n (D e^p)^t\right).                   \tag{1}
$$

Por ejemplo, si $e\to0$, entonces $r/\log n\to\infty$. Otra consecuencia, para todo $t$ fijo, es que $e=o(n^{-1/(pt)})$ implica $r=\Omega_{\delta,C,t}(n^{1/(2t)})$. Para $t=1$ y error nulo se recupera el orden $\sqrt n$ del argumento de rango de un *fooling set*.

La elección de $t$ en el régimen $e=n^{-o(1)}\to0$ da

$$
    r\ \ge\ \frac{\log n}{\log(1/e)}\ e^{-p/2+o(1)}.                \tag{2}
$$

Aquí $e$ en la potencia es el error cuadrático indicado. El resultado también vale para un aproximante de una submáscara si ésta se obtiene restringiendo la tabla a una porción de las celdas y conserva la densidad $\delta$.

## 2. Productos comunes a todas las filas

Se añade un número de colores vacíos hasta tener $m=\lceil C n\rceil$ colores. Para el color $i$ se denota por $p_i$ la biyección parcial de filas en columnas. Ponemos
$$
      B_i(x,u)= B(x,p_i u)
$$
donde se toma cero si $p_i u$ no está definida. Usamos el mismo convenio para $A_i$. Para dos filas distintas se cumple
$$
                    A_i(x,u) A_i(u,x)=0.                            \tag{3}
$$
La ausencia de un color en una de las filas ya da un factor nulo.

Hay un conjunto $R$ de al menos $b n$ filas con al menos $\delta n/2$ unos y
$$
       \sum_y (B(x,y)-A(x,y))^2 \le K^2 e^2 n
       \qquad(x\in R),
$$
con $b=\delta/4$ y $K^2=4/\delta$. Se sigue contando las filas de grado grande y aplicando Markov. Para $e$ pequeño, al menos $\delta n/4$ de los unos de cada una de esas filas cumplen $|B(x,y)|\ge1/2$. Luego, para $a=\delta/(4(C+1))$ y $i$ uniforme,
$$
        \Pr(|B_i(x,x)|\ge1/2)\ge a \qquad(x\in R).
$$
Para $x,u\in R$ el error $E_i=B_i-A_i$ satisface $\mathbb E_i E_i(x,u)^2\le K^2 e^2$, por la inyectividad de $i\mapsto p_i u$ en su dominio. Si $x\ne u$, por (3) y Cauchy–Schwarz obtenemos
$$
 \mathbb E_i |B_i(x,u)B_i(u,x)|
       \le 2K e +K^2 e^2.
$$
Para $|B|\le1$ también tenemos
$$
 \mathbb E_i |B_i(x,u)B_i(u,x)|^2
       \le 2K^2 e^2
$$
porque al menos una de las dos entradas de $A_i$ es cero. En los dos casos se tiene
$$
 \mathbb E_i |B_i(x,u)B_i(u,x)|^p\le L e^p
$$
con $L=2K+2K^2$ para $e\le1$.

Tomamos $t$ colores $i_1,\ldots,i_t$ uniformes e independientes, comunes a todas las filas. Sobre $R\times R$ ponemos
$$
     W(x,u)=\prod_{j=1}^t B_{i_j}(x,u),\qquad V=W\circ W^\top .
$$
En una factorización de $B$ de rango $r$, las filas se representan por vectores $\alpha_x$ de dimensión $r$. Cada columna de $W$ es la evaluación en $\alpha_x$ de un polinomio homogéneo de grado $t$, producto de $t$ formas lineales dependientes de la columna y los colores. Por ello
$$
      \operatorname{rank} V \le (\operatorname{rank} W)^2
                  \le \binom{r+t-1}{t}^2.                          \tag{4}
$$
El ahorro de un factorial viene de que todas las matrices $B_i$ tienen un mismo espacio de columnas antes de aplicar los productos entrada a entrada.

## 3. La diagonal y los errores

Sea $G\subseteq R$ el conjunto de filas con $|B_{i_j}(x,x)|\ge1/2$ para todo $j$. Entonces $\mathbb E|G|\ge |R|a^t$ y $V(x,x)\ge 4^{-t}$ en $G$. La independencia da
$$
          \mathbb E |V(x,u)|^p\le (L e^p)^t\qquad (x\ne u).
$$
Sobre el menor principal de $G$ se deduce
$$
      \operatorname{rank} V\ge |G|-
               4^{pt}\sum_{\substack{x,u\in R\\x\ne u}} |V(x,u)|^p .  \tag{5}
$$
Para $p=1$ basta borrar las filas de $G$ cuya suma absoluta fuera de la diagonal alcanza $4^{-t}$ y las columnas correspondientes. El menor que sobrevive es estrictamente dominante por filas. Para $p=2$, en un sistema ortonormal de vectores del núcleo del menor inicial de $G$, la matriz sin diagonal actúa como la diagonal con signo contrario, dando norma euclídea al menos $4^{-t}$ en cada vector. La suma de los cuadrados de esas normas está acotada por el cuadrado de la norma de Frobenius sin diagonal.

Combinando las esperanzas en (4) y (5) se obtiene
$$
      \binom{r+t-1}{t}^2
        \ge |R|a^t-|R|n(4^p L e^p)^t .
$$
Esto prueba (1) con $D=16 L/a$ si el segundo miembro de (1) es positivo, y si no lo es resulta inmediato.

Para $0<D e^p<1$ se puede tomar
$t=\lceil\log(2n)/\log(1/(D e^p))\rceil$. Con la estimación $\binom{r+t-1}t\le(\exp(1)(1+r/t))^t$ se deduce
$$
       r\ge t\left( \exp(-1)\sqrt a\ (bn/2)^{1/(2t)}-1\right).        \tag{6}
$$
Si $e\to0$, entonces $t=o(\log n)$ y el cociente del segundo miembro de (6) por $\log n$ tiende a infinito. Para $e=0$ se toma $t=1$. Cuando $e=n^{-o(1)}\to0$ se tiene $t=(1+o(1))\log n/(p\log(1/e))$ y se obtiene (2).

## 4. Alcance

La cota (1) cuantifica la energía que debe permanecer fuera de los primeros modos singulares de $A$ aún si se aproxima por una matriz con picos. No requiere información sobre octaedros. La prohibición de los dos cruces de un mismo color produce (3) y la unicidad de la etiqueta de una celda permite controlar el error en cada pareja de filas, antes de hacer el producto. La estimación deja abierta una aproximación por rangos mucho mayores que $\log n$ con un error que tienda a cero bastante despacio.

## 5. Control finito

El programa [verifica_rango_por_productos.py](verifica_rango_por_productos.py) comprueba las estimaciones de momentos por pareja, las esperanzas de la masa diagonal y de los errores, las cotas de los rangos y (5) para todos los productos de longitudes uno, dos y tres en cuatro restricciones del ejemplo cíclico de orden siete. Los aproximantes tienen filas repetidas, y se añade un pico para $p=1$. Se usa aritmética racional y la semilla 81028236. La [salida](verificacion_rango_por_productos.txt) se obtiene con *python3 -B verifica_rango_por_productos.py*. Los controles finitos no implican las conclusiones de límite.
