# Saturación de los intercambios al no mezclar cada columna

28-XII-2026. Argumento de investigación sobre la [condición C](mariposa.md) a densidad límite $1/2$. Se prueban, entre otras propiedades, la equipartición asintótica de las etiquetas y la existencia de una asignación de subconjuntos de columnas que casi determina la paleta incidente en cada celda. La condición C no se ha establecido para tablas generales del 810.

## Enunciado

Sean $A$ máscaras binarias de orden $n\to\infty$ con $|A|=(1/2+o(1))n^2$, propias y arcoíris en los rectángulos completos. Usamos a lo sumo $n$ colores, incluyendo los vacíos hasta tener $n$. El color $i$ aparece sobre $p_i:X_i\to Y_i$, con $s_i=|X_i|=|Y_i|$. Definimos las dos matrices de incidencia

$$
 D(x,i)=1_{x\in X_i},\qquad C(i,y)=1_{y\in Y_i},\qquad
 d_{xy}=(D C)(x,y).
$$

Para dos marcas distintas de un color se unen los dos cruces por una arista si alguno está activo, en cuyo caso el otro es un hueco. Se supone que en cada componente de este grafo $\Gamma$ el bit de $A$ es constante en la intersección con cada columna. Escribamos $c(e)$ para la componente de una celda $e$. Se toma $H=2A-1$ y se escoge una función $h_c$ de las columnas a $\{\pm1\}$ para cada componente, con

$$
                 h_{c(x,v)}(v)=H(x,v).
$$

En las columnas que no contienen la componente se elige el signo arbitrariamente.

**Conclusiones.** Se cumplen

$$
 n^{-1}\sum_i(s_i/n-1/2)^2=o(1),\qquad
 n^{-2}\sum_{x,v}(d_{xv}/n-1/4)^2=o(1).                         \tag{1}
$$

Además, salvo $o(n^3)$ ternas $x,v,i$ con $x\in X_i$,

$$
               2C(i,v)-1=-h_{c(x,v)}(v) h_{c(x,v)}(p_i x).         \tag{2}
$$

Si la componente $c$ se elige con la ley de $c(x,v)$ para $x,v$ uniformes independientes, entonces en probabilidad $|c|/n\to\infty$, la proporción de las columnas que no ven ninguna posición de $c$ tiende a cero y la proporción de aquellas con $h_c=+1$ tiende a $1/2$. Estas afirmaciones no exigen que la componente mezcle o deje de mezclar las filas.

## Recuento de recorridos de tres pasos

Por la [cota local de densidad](../../../paper/rainbow.tex), $\|H\|_\square=o(n^2)$ para la norma de corte sin normalizar. En particular

$$
  \sum_i \#\{(x,u)\in X_i^2:x\ne u,\ A(x,p_i u)=A(u,p_i x)=0\}=o(n^3).
$$

En efecto en $X_i\times Y_i$ hay $s_i^2/2+o(n^2)$ unos uniformemente en $i$. Las parejas de marcas distintas con un cruce activo contribuyen un cruce activo por pareja no ordenada. Al retirar las diagonales el déficit de parejas es $o(n^2)$ uniformemente.

Un paso $i$ en el tablero completo de posiciones se permite si $x\in X_i$, $v\in Y_i$ y lleva $(x,v)$ a $(p_i^{-1}v,p_i x)$. Los pasos que no recorren aristas de $\Gamma$ suman $o(n^3)$, contando lazos. El número de recorridos de tres pasos que acaban en su columna inicial es $o(n^4)$. Si todos fueran aristas de $\Gamma$, el bit de $A$ cambiaría tres veces, contra la condición C. Fijado un paso excepcional, su posición dentro del recorrido y uno de los otros dos colores, queda a lo sumo una posibilidad para el último color. Para justificar esto se reconstruye el tramo conocido en uno u otro sentido. Si falta un paso extremo se prescribe la columna que debe producir desde una fila conocida, lo que fija el color. Si falta el central, con primer y último pasos fijados como colores y una posición inicial determinada, la columna final prescrita fija la fila que entra al paso último. El paso central debe enviar la columna de entrada a esa fila, lo que fija su color. Así cada excepción cuesta a lo sumo $3n$ recorridos.

Para $y$ sea $U_y$ el conjunto de filas activas en la columna $y$ y para $x\in U_y$ sea $i(x,y)$ el color de la celda. Para $j$ y $x,u\in U_y\cap X_j$ consideremos las dos condiciones

$$
          C(i(x,y),p_j u)=1,\qquad C(i(u,y),p_j x)=1.             \tag{3}
$$

La ocurrencia simultánea describe un recorrido de los anteriores. Escribiendo $i=i(x,y)$, $k=i(u,y)$, $v=p_j u$, $w=p_j x$, se empieza en $(p_i^{-1}v,y)$ y se aplican $i,j,k$, obteniendo en orden $(x,v)$, $(u,w)$ y $(p_k^{-1}w,y)$. Los índices se recuperan del recorrido. Por tanto, si $N$ cuenta las cuádruplas $y,j,x,u$ que cumplen la primera condición de (3), la simetría da

$$
      2N\le\sum_{y,j}|U_y\cap X_j|^2+o(n^4)
          =\frac n4\sum_j s_j^2 + o(n^4).                     \tag{4}
$$

La igualdad usa que en cada $X_j$ la suma en $y$ de las desviaciones absolutas de $|U_y\cap X_j|$ respecto de $s_j/2$ es $o(n^2)$ uniformemente, por dos cortes.

Se cuenta ahora $N$ de otra manera. Se extiende $i(x,y)$ con un índice vacío en los huecos, poniendo las incidencias correspondientes a cero. Tenemos

$$
 N=\sum_{x,v}\sum_{y,u}
 A(u,y)\ \big[A(x,y) C(i(x,y),v)\big]\ \big[A(u,v)D(x,i(u,v))\big].
$$

Para cada $x,v$ los factores entre corchetes sólo dependen de $y$ y sólo de $u$, respectivamente. Se puede por tanto sustituir $A(u,y)$ por $1/2$ con error total $o(n^4)$. En esas dos sumas independientes se obtiene en los dos casos $d_{xv}$. De aquí

$$
              2N=\sum_{x,v} d_{xv}^2+o(n^4).
$$

Sea $J=\sum_j s_j^2=\sum_{x,v}d_{xv}$. Por Cauchy dos veces y (4),

$$
     J\ge |A|^2/n=(1/4+o(1))n^3,\qquad
     J^2/n^2\le\sum_{x,v}d_{xv}^2\le n J/4+o(n^4).
$$

Necesariamente $J=(1/4+o(1))n^3$ y ambas aplicaciones de Cauchy son asintóticamente ajustadas. Esto prueba (1). También queda probado que para todas salvo $o(n^4)$ de las cuádruplas anteriores ocurre exactamente una de las dos condiciones de (3).

## La ley de filas y columnas dentro de cada componente

Sea $q_e$ el grado de $e$ en $\Gamma$. Como los pasos no pertenecientes al grafo suman $o(n^3)$, (1) implica

$$
            \sum_e |q_e-n/4|=o(n^3).                         \tag{5}
$$

Además, cada vecindad es un emparejamiento parcial, pues desde $(x,v)$ un vecino en una fila dada determina el color en su intersección con la columna $v$. Análogamente para las columnas. En consecuencia

$$
       \sum_{e\in c\cap(\{x\}\times Y)}q_e\le |c|,\qquad
       \sum_{e\in c\cap(X\times\{v\})}q_e\le |c|              \tag{6}
$$

para cada componente $c$. Llamemos buenas a las posiciones con $q_e\ge n/8$. Las restantes suman $o(n^2)$ y el número de buenas en cada línea de $c$ es a lo sumo $8|c|/n$. Esta estimación evita perder un factor igual al número de componentes.

Sea $b_{c,x}=n^{-1}\sum_y A(x,y)h_c(y)$ y $b_c=(2n)^{-1}\sum_y h_c(y)$. La cota de corte da $\sum_x |b_{c,x}-b_c|=o(n)$ uniformemente en $c$. Por (6) aplicada a las posiciones buenas, y controlando las demás por su cantidad,

$$
               \sum_{x,v}|b_{c(x,v),x}-b_{c(x,v)}|=o(n^2).    \tag{7}
$$

Como cada arista une signos opuestos, $\sum_{e\in c}q_e H(e)=0$. Por (5) se deduce

$$
                   \sum_c\left|\sum_{e\in c} H(e)\right|=o(n^2).   \tag{8}
$$

## Saturación

Para $e=(x,v)$, todo paso de $\Gamma$ lleva la columna $v$ a una columna $p_i x$ de signo opuesto en $h_{c(e)}$. Por tanto

$$
       q_e \le k_e:=\sum_y A(x,y)\frac{1-H(e)h_{c(e)}(y)}{2}.
$$

Al sumar, la contribución $n\sum_e H(e)b_{c(e),x}$ es $o(n^3)$ por (7) y (8). Se sigue $\sum_e k_e=(1/4+o(1))n^3$. Por (5), las diferencias no negativas $k_e-q_e$ suman $o(n^3)$. El conjunto contado en $q_e$ está contenido en los índices del primer miembro de (2) con $C(i,v)=1$ y en el conjunto contado en $k_e$. La diferencia de los dos primeros tiene suma $o(n^3)$ por las excepciones de los pasos. Así se obtiene (2).

La identidad de $k_e$ y (7) muestran que $\sum_c |c| |b_c|=o(n^2)$, pues los grados de fila de $A$ valen $n/2$ salvo error total $o(n^2)$ y $\sum_e |k_e-n/4|=o(n^3)$. Esto vale tanto si en todas las columnas no visitadas se puso $+1$ como si se puso $-1$. Al restar se obtiene que la proporción de columnas no visitadas tiende a cero en la ley indicada. Igualmente se obtiene la afirmación sobre la proporción de columnas con signo $+1$.

## Tamaño de las componentes y alcance

Para $F$ una matriz real de las posiciones, sea $L F=n^{-1}\sum_i M_i F^t M_i$ con $M_i$ la matriz del emparejamiento $p_i$. La [cota de octaedros](../../../notes/octahedra.md) da $\operatorname{tr}L^4=o(n)$. Para toda componente con grado medio al menos $n/8$, su indicador normalizado $f_c=1_c/\sqrt{|c|}$ satisface $\langle f_c,Lf_c\rangle\ge 1/8$ por no negatividad. La ortonormalidad y Jensen dan $\sum_c\langle f_c,Lf_c\rangle^4\le\operatorname{tr}L^4$. El número de tales componentes es $o(n)$. Las restantes cubren sólo $o(n^2)$ posiciones por (5). Para cualquier constante fija $B$ las componentes de tamaño $\le Bn$ cubren por tanto $o(n^2)$ posiciones. Esto termina la prueba de las conclusiones.

La fórmula (2) admite una excepción esencial en $v=p_i x$, donde su miembro derecho es siempre negativo. Fuera de la diagonal, en las posiciones activas de $A$, la dirección $C(i,v)=1\implies h_{c(x,v)}(p_i x)=-h_{c(x,v)}(v)$ es exacta si $v\ne p_i x$. Un problema pendiente es forzar que una proporción no evanescente de las ternas contradiga la otra dirección. No basta usar la pequeña cantidad de valores distintos de $c(x,v)$, pues podría crecer casi linealmente con $n$.
