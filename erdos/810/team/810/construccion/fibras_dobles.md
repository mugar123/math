# Exclusión de las familias de signos con todas las fibras dobles

28-XII-2026. Argumento candidato sobre la vía de [cambios de signo](codigos_signos.md). Es una obstrucción a una construcción de 810. El problema general sólo exige la exclusión de una de las cuatro posibilidades en cada par de cruces. Aquí se presupone que los dos signos son opuestos y que los índices se emparejan en cada estado.

## Enunciado

Sean $n$ índices, $n$ estados, $q_i$ permutaciones de los estados y $A(i,y)\in\{-1,1\}$ una matriz sobre los índices y estados. Supóngase

$$
             A(j,q_i z)=-A(i,q_j z)\quad(i\ne j,\ z\in[n]).    \tag{1}
$$

Si para cada $z$ toda fibra no vacía de $i\mapsto q_i z$ tiene tamaño dos, entonces $n$ está acotado por una constante absoluta.

Por (1) una fibra no puede comprender tres índices, pues los tres valores en esa columna serían opuestos dos a dos. El otro extremo en que las funciones $i\mapsto q_i z$ casi siempre son casi inyectivas, incluso permitiendo signos suplementarios en (1), se trata en [antisimetría fuera de la diagonal](antisimetria_completa.md). No se afirma en estas dos notas que los regímenes intermedios queden cubiertos.

## Preparación

Supongamos una sucesión con $n\to\infty$ y todas las fibras no vacías dobles. Colorear la posición $(i,y)$ por el estado $z=q_i^{-1}y$ si $A(i,y)=+1$, dejándola vacía si $A(i,y)=-1$. La tabla es propia, pues una pareja de índices que llega a la misma columna toma valores opuestos. Las parejas de marcas del mismo color tienen signos opuestos en sus cruces, por (1). Por tanto es una tabla admisible de 810.

Sumando (1) en $z$ y usando tres índices, todas las filas de $A$ son equilibradas. La tabla tiene densidad $1/2$. La [cota local de densidad](../../../paper/rainbow.tex) implica que

$$
             \sup_{S,T\subseteq[n]}
                  \left|\sum_{i\in S,y\in T} A(i,y)\right|
                      =o(n^2).                                   \tag{2}
$$

En efecto da la cota superior en cualquier caja, y se descompone su complemento en otras dos cajas. Para $z$ fijo escribamos

$$
        Y_z=\{q_i z:i\in[n]\},\qquad
        i_z^+(y), i_z^-(y)\quad(y\in Y_z)
$$

para la imagen y los dos índices que van a $y$, ordenados por su signo en $y$. Se tiene $|Y_z|=n/2$. Para cada $y$ fijo, la lista $Z_y=\{z:y\in Y_z\}$ también tiene tamaño $n/2$, pues cada $i$ llega a $y$ una vez. Al recorrer $z\in Z_y$ los dos índices $i_z^+(y),i_z^-(y)$ recorren entre ambos $[n]$ sin repetición.

### El torneo en cada imagen

Para $y,v\in Y_z$, $v\ne y$, los valores $A(i_z^+(y),v)$ y $A(i_z^-(y),v)$ coinciden por (1) aplicada con un índice que va a $v$. Por la misma ecuación su valor común $T_z(y,v)$ cumple $T_z(y,v)=-T_z(v,y)$. Declaramos $y\to v$ si $T_z(y,v)=+1$. La matriz $T_z$, rellenando la diagonal con ceros, tiene todas las sumas sobre cajas acotadas por $o(n^2)$ uniformemente, ya que se obtiene de una submatriz de $A$ salvo la diagonal.

**Paridad.** Para tres columnas distintas $a,b,c\in Y_z$, la paridad del número de filas de $A$ que valen $+1$ en las tres es uno si la terna es transitiva en $T_z$, y cero si es cíclica.

En efecto, para cada $y\notin\{a,b,c\}$ en $Y_z$ las dos filas que llegan a $y$ contribuyen cero o dos. Las que llegan a $a$ contribuyen una si $a$ apunta a $b,c$ en el torneo y cero en otro caso. Lo mismo vale en los otros dos vértices. Como en una terna transitiva hay una fuente y en una cíclica ninguna, queda probada la regla. En consecuencia $T_z$ y $T_w$ tienen exactamente las mismas ternas cíclicas en $S=Y_z\cap Y_w$.

### Alineación entre dos imágenes

Uniformemente en $z,w$ tenemos

$$
       \sum_{y\in S}
       \left(|S|-
         \left|\sum_{v\in S} T_z(y,v)T_w(y,v)\right|\right)
                          =o(n^2), \qquad S=Y_z\cap Y_w.          \tag{3}
$$

Para verificar la uniformidad basta pasar a cualquier sucesión de parejas en que $|S|/n$ tenga límite. Si el límite es cero, la estimación es inmediata. En otro caso, por (2) salvo $o(n)$ vértices de $S$ cada $y$ tiene al menos $|S|/3$ vecinos a cada lado en los dos torneos. En efecto la suma de las filas con exceso superior a una constante por $|S|$ está acotada por una suma sobre una caja, y se usa lo mismo para el otro signo.

Fijado uno de estos $y$, llamar $D,E$ a los vecinos salientes y entrantes de $y$ en $T_z$ restringido a $S$, y $D',E'$ a los de $T_w$. No puede haber una flecha de $D\cap D'$ a $E\cap D'$ en $T_z$ porque con $y$ formaría una terna cíclica que es transitiva en $T_w$. Por (2) uno de esos dos conjuntos tiene tamaño $o(n)$ uniformemente. Lo mismo ocurre al sustituir $D'$ por $E'$. Como $D,E$ tienen tamaño lineal, los dos conjuntos pequeños han de estar en lados distintos de esa partición. Por tanto los dos vectores de signos en $y$ coinciden salvo $o(n)$ posiciones o son opuestos salvo $o(n)$ posiciones. Esto da (3).

## Cuarto momento de las vecindades

Para cada $y$, en $Z_y\times[n]$ definir

$$
  V_y(z,v)=A(i_z^+(y),v),\qquad W_y(z,v)=A(i_z^-(y),v),
  \qquad H_y(z,v)=1_{v\in Y_z\setminus\{y\}},
  \qquad U_y=H_y\circ V_y=H_y\circ W_y ,
$$

donde $\circ$ es multiplicación entrada a entrada. Para una matriz real $M$ sobre estas listas usar

$$
      \|M\|_2^2=\mathbb E_{z,v}|M(z,v)|^2,\qquad
      Q(M)^2=\mathbb E_{z,w}
              \left|\mathbb E_v M(z,v) M(w,v)\right|^2
$$

con promedios uniformes. En términos del operador $f\mapsto\mathbb E_v M(\cdot,v)f(v)$ entre los $L^2$ de probabilidad, $\|M\|_2^2$ es la suma de los cuadrados de sus valores singulares y $Q(M)$ es la raíz de la suma de sus cuartas potencias. En particular $Q(M)\le\|M\|_2^2$. De (3) se sigue

$$
               \mathbb E_y Q(U_y)^2
                  =\mathbb E_y Q(H_y)^2+o(1)
                  \ge 1/16-o(1).                               \tag{4}
$$

Para la igualdad, al sumar sobre $y,z,w$ se toman los mismos triples en ambos lados. En cada pareja $z,w$, la diferencia entre las sumas de los cuadrados no normalizados se acota por $2n$ veces el lado izquierdo de (3), pues $\sum_v H_y(z,v)H_y(w,v)=|S|-1$ si $y\in S$. Los denominadores son comunes porque $|Z_y|=n/2$. La desigualdad es Jensen dos veces, pues cada $H_y$ tiene media $1/2-1/n$.

La propiedad (2) pasa a las submatrices $V_y$ y $W_y$, con normalización por su propio tamaño y uniformemente en $y$. Para cualquier matriz real de entradas acotadas por uno con tales sumas normalizadas $o(1)$ se tiene $Q(M)=o(1)$. En la expansión
$\mathbb E_{z,w,v,t} M(z,v)M(w,v)M(z,t)M(w,t)$ se fijan $w,t$ y se acota la media en $z,v$ por cuatro veces el supremo de las cajas normalizadas, integrando por superniveles las partes positiva y negativa de cada peso.

Por tanto $Q((V_y+W_y)/4)=o(1)$ uniformemente en $y$. Podemos usar la desigualdad triangular para $Q^{1/2}$, que es la norma de Schatten cuatro. Para verlo directamente, el producto de un operador $R$ y el adjunto de $S$ tiene norma de Hilbert-Schmidt al cuadrado a lo sumo $Q(R)Q(S)$ por Cauchy aplicado a $R^*R$ y $S^*S$. Expandir $(R+S)(R+S)^*$ y aplicar la desigualdad triangular de Hilbert-Schmidt basta.

Como
$$
      U_y=\frac{V_y+W_y}{4}
          +(H_y-1/2)\circ\frac{V_y+W_y}{2},
$$
resulta

$$
        Q(U_y)\le
             \frac14\,\mathbb E_{z,v}
                      \left(\frac{V_y(z,v)+W_y(z,v)}2\right)^2
                 +o(1)
           =\frac14(1-d_y)+o(1),                                  \tag{5}
$$
donde $d_y=\Pr_{z\in Z_y,v\in[n]}[V_y(z,v)\ne W_y(z,v)]$. La combinación de (4) y (5) implica $\mathbb E_y d_y=o(1)$.

## Contradicción por separación

Normalizar la distancia de Hamming entre filas de $A$ dividiendo por $n$. Una fila puede tener a distancia a lo sumo $1/10$ como máximo otra fila. En efecto, si hay tres filas a distancia a lo sumo $1/10$ de la primera, las tres coinciden fuera de a lo sumo $n/5$ columnas. Algún $z$ envía las tres fuera de estas excepciones por la unión de las tres cotas de probabilidad $1/5$. Sus tres valores de la fila común en los correspondientes destinos tendrían que ser opuestos dos a dos por (1).

Hay por tanto a lo sumo $n/2$ parejas de filas a distancia a lo sumo $1/10$. Una pareja así puede encontrarse en la misma fibra en a lo sumo $n/10$ estados $z$, porque en cada encuentro hay una columna distinta en que sus dos valores son opuestos. Esto cubre a lo sumo $n^2/20$ de las $n^2/2$ fibras, mientras que $\mathbb E_y d_y=o(1)$ obliga a cubrir todas salvo $o(n^2)$. Es una contradicción. $\square$
