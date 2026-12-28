# Sustituciones simultáneas de todos los extremos de una estrella

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. El [tetraedro de dos orientaciones](tetraedros_orientados.md) corresponde al caso de dos extremos libres, sin prescribir un patrón en el emparejamiento. Aquí se puede prescribir una familia arbitraria de tuplas dentro de cada emparejamiento y fijar una cara de la configuración de antemano.

## 1. Enunciado

Sean $X,Y,I$ partes de tamaño $n$, tras añadir índices vacíos. Sea $H\subseteq X\times Y\times I$ una tabla parcial propia. Cada pareja determina la tercera coordenada cuando existe. Se puede elegir como $X$ cualquiera de las tres partes. La fila $x$ es el emparejamiento $M_x$ de pares $(y,i)$ tales que $(x,y,i)\in H$.

Para $t\ge2$ fijo se toma **cualquier** familia $\mathcal E$ de estrellas ordenadas
$$
          (x;d_1,\ldots,d_t),\qquad d_a=(y_a,i_a)\in M_x.
$$
Se permiten repeticiones. A una tupla de $t$ ternas de $H$ ahora independientes $(x_a,y_a,i_a)$ se le pide la condición siguiente.

* Para cada $b\in[t]$, en $M_{x_b}$ se conserva $d_b$ y en cada posición $a\ne b$ se elige o bien la arista de columna $y_a$ o bien la arista de color $i_a$. Todas deben existir.
* Las $2^{t-1}$ estrellas que se obtienen para cada $b$ deben pertenecer a $\mathcal E$.

**Lema.** Si $|\mathcal E|\ge\delta n^{t+1}$, hay al menos $c_{\delta,t}n^{2t}$ tuplas que cumplen la condición para $n$ suficientemente grande en función de $\delta,t$. Se puede exigir que los $x_a$ sean distintos, los $y_a$ sean distintos y los $i_a$ sean distintos.

Hay además una versión local. Dados $t$ y $\epsilon>0$, existe $\eta>0$ tal que, salvo a lo sumo $\epsilon n^{t+1}$ estrellas de $\mathcal E$, se cumple lo siguiente para **cada** elección de $b$ y de una coordenada de cada par $d_a$ con $a\ne b$. Conservando el par completo $d_b$ y las $t-1$ coordenadas elegidas de la estrella, hay al menos $\eta n^{t-1}$ maneras de completar a una tupla de ternas con todas las condiciones anteriores, incluida la distinción de índices. Las constantes y el umbral en $n$ son uniformes en la tabla y la familia.

## 2. Prueba

Se toman $2t$ partes, una para cada variable $y_a,i_a$. El patrón $F$ tiene caras de tamaño $t+1$, formadas por el par completo $y_b,i_b$ y una variable de cada uno de los demás pares. En estas partes se admiten exactamente las proyecciones de las estrellas de $\mathcal E$.

Toda cara determina por sí sola la estrella que la produjo. El par completo determina $x_b$ y cada una de las otras variables especifica una única arista de $M_{x_b}$. Por tanto las copias canónicas, obtenidas de una estrella con la misma fila para los $t$ pares, son disjuntas por caras. También se ve que una tupla de valores en las $2t$ partes da una copia si y sólo si satisface las condiciones del apartado 1.

Se aplica el [lema de eliminación para hipergrafos de Gowers](https://doi.org/10.4007/annals.2007.166.897) con $F$ fijo. Cada par de vértices de $F$ está en alguna cara, luego cualquier copia en el hipergrafo por partes usa todas las partes una vez. Al proyectar sus vértices a las partes, las caras se permutan entre sí, pues son distintas y su familia tiene el mismo tamaño. En consecuencia la versión usual de eliminación basta, perdiendo a lo sumo el factor $(2t)!$ al contar órdenes. Para destruir todas las copias habría que quitar al menos $|\mathcal E|$ caras, de donde el número de tuplas es $\Omega_{\delta,t}(n^{2t})$. La coincidencia de dos variables $y_a$ o de dos $i_a$ cuesta $O_t(n^{2t-1})$. Lo mismo vale para la coincidencia entre dos $x_a$, porque elegida una terna hay a lo sumo $n$ segundas ternas en su fila.

Para la versión local, si fallara para más de $\epsilon n^{t+1}$ estrellas, en una misma elección de cara fallaría para una familia $\mathcal E'$ de al menos $\epsilon n^{t+1}/(t2^{t-1})$ estrellas. Al aplicar lo ya probado a $\mathcal E'$, toda copia hallada es también válida para $\mathcal E$. La cara elegida tiene a lo sumo $n^{t+1}$ valores posibles y cada uno de los que intervienen prolonga una estrella con menos de $\eta n^{t-1}$ completaciones válidas para $\mathcal E$. Tomando $\eta$ menor que la constante de la cota inferior se obtiene una contradicción. $\square$

## 3. Con la fila original como centro

En una tabla arcoíris original, escribimos $p_i$ para la biyección parcial de filas en columnas del color $i$. Si se toman todas las estrellas de una subtabla densa, las tuplas halladas dan un tablero completo de filas $x_b$ y columnas $y_a$ en esa subtabla. Cada color $i_a$ está definido en todas las filas $x_b$. Además, para $b\ne a$,
$$
             p_{i_a}x_b\in Y_{x_b}\setminus Y_{x_a},
$$
donde $Y_x$ denota el vecindario en la **tabla original**. En efecto $p_{i_a}x_a=y_a$ pertenece a $Y_{x_b}$, lo que excluye el otro cruce. Las $t^2$ celdas del tablero completo tienen colores distintos por la propiedad arcoíris y la de tabla propia.

## 4. Con el color como centro

En esta aplicación se escriben los índices en el orden de la tabla original. Las estrellas son ahora $t$ celdas de un mismo color $i$, de coordenadas $(x_a,y_a)$ con $y_a=p_i x_a$. Sea $A$ la máscara de la tabla original y sea $L$ una orientación de cada pareja de índices distintos de $[t]$, con $L_{ac}=1$ si hay flecha de $a$ a $c$ y cero si va en el sentido contrario.

En una tabla arcoíris densa se pueden tomar como $\mathcal E$ las estrellas en las que
$$
                     A(x_a,y_c)=L_{ac}\qquad(a\ne c).
$$
Por el [lema de localización y recuento de torneos](../construccion/patrones_orientados.md), en cualquier subfamilia de $\delta n^2$ celdas se tienen $\Omega_{\delta,t}(n^{t+1})$ estrellas de este tipo. Para la aplicación basta pedir el patrón en la máscara original y que las celdas elegidas se hallen en la subfamilia.

Se deducen $\Omega_{\delta,t}(n^{2t})$ tuplas de celdas $(x_a,y_a,i_a)$ con filas, columnas y colores distintos, donde cada $i_b$ aparece en todas las filas y columnas señaladas. Para ese $b$ definimos los conjuntos
$$
           R_{ba}=\{x_a,p_{i_b}^{-1}y_a\},\qquad
           C_{ba}=\{y_a,p_{i_b}x_a\}.
$$
Son unitarios para $a=b$ y tienen dos elementos para $a\ne b$. El patrón se conserva simultáneamente en todos los bloques
$$
        A(r,s)=L_{ac}\quad
        (a\ne c,\ r\in R_{ba},\ s\in C_{bc}).
$$
Basta elegir los extremos correspondientes en la estrella de centro $i_b$. En cambio, para $a\ne b$ el bloque $R_{ba}\times C_{ba}$, con los órdenes escritos, es exactamente
$$
                     \begin{pmatrix} 1&1\\1&0\end{pmatrix}.
$$
Los dos unos de la diagonal secundaria pertenecen a $i_b$. El primer uno corresponde a $i_a$ y el cero es forzoso por la propiedad arcoíris.

Estas consecuencias siguen siendo compatibles con la exclusión de las dos cruces de un mismo color. En particular las dos elecciones en la posición $a$ de una estrella de centro $i_b$ nunca se piden **juntas en esa misma posición**. El lema no da una cota uniforme en $t$ ni permite prescribir dos extremos de un segundo par al fijar una cara.

## 5. Control finito

En [verifica_cubos_de_fila.py](verifica_cubos_de_fila.py) se enumeran las caras y completaciones en el ejemplo cíclico de orden siete para $t=2,3$. Se comprueba la recuperación única de la estrella por cada cara incluso al tomar una subfamilia arbitraria. En este orden pequeño faltan copias con colores distintos en el apartado 4. Para verificar también sus bloques se construyen testigos expresos dispersos con torneo transitivo hasta $t=5$, asignando colores nuevos a las entradas sin prescripción de color y comprobando la propiedad arcoíris. La [salida](verificacion_cubos_de_fila.txt) corresponde a *python3 -B verifica_cubos_de_fila.py*, con semilla 81028307. Estos ejemplos finitos no intervienen en el argumento asintótico.
