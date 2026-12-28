# Retorno simultáneo de fases polinómicas elegidas en cada punto

28-XII-2026. Argumento de investigación sobre Erdős 810. El muestreo de [recurrencia por productos](recurrencia_diamantes.md) admite un refinamiento para tratar grados aditivos fijos, sin exigir que el carácter de cada fase sea lineal. La estimación no depende del grupo abeliano finito.

## Una caja y sus dos esquinas opuestas

Fijemos $0<\delta\le1$. Sea $G$ un grupo abeliano de orden $n$, $D\subseteq G$ con $|D|\ge\delta n$. Fijemos $q,d\ge1$ enteros y $\rho>0$. Para cada $x\in D$ sea $P_x:G\to (\mathbb R/\mathbb Z)^q$ una función tal que
$$
     \Delta_{h_1}\cdots\Delta_{h_{d+1}} P_x(v)=0
     \qquad(\Delta_h P(v)=P(v+h)-P(v))
$$
para todos los pasos y bases. En el toro se usa la distancia máxima por coordenadas, con distancia a enteros en cada una.

**Lema.** Hay $c=c(\delta,q,d,\rho)>0$ tal que, para $n$ suficientemente grande en función de estos parámetros, al menos $cn^2$ parejas ordenadas de puntos distintos de $D$ cumplen simultáneamente
$$
      \|P_x(u)-P_x(x)\|<\rho,\qquad
      \|P_u(x)-P_u(u)\|<\rho.                                   \tag{1}
$$
Las funciones se pueden elegir por separado para cada punto de $D$ y no se restringen las dependencias entre ellas.

**Selección finita.** Para cualesquiera $k,s$ hay $b$ tal que toda pintura con $k$ colores de los subconjuntos no vacíos de $[b]$ contiene $s$ bloques no vacíos disjuntos cuyas uniones no vacías tienen todas el mismo color. Es la forma finita del teorema de uniones. Damos una deducción breve con la primera preparación de la nota de productos.

Primero se obtienen tantos bloques disjuntos como se quiera, digamos $a$, de modo que el color de toda unión sólo dependa del primer bloque participante. Para $a=1$ es inmediato. Supuesto el caso $a-1$, sea $l$ un tamaño suficiente del universo para él. Reservamos un punto y organizamos los demás en $l$ listas de longitud $M$, que elegimos grande. Cada tupla de $[M]^l$ representa la unión del punto reservado y los segmentos iniciales de las listas dados por la tupla. Un color tiene densidad al menos $1/k$ en este producto. Por la preparación de cajas densas se encuentra una subcaja de ese color con dos valores por eje. Sea $A$ el conjunto de la esquina inferior y $B_1,\ldots,B_l$ los incrementos de cada lista al pasar a su valor superior. Estos incrementos son no vacíos y disjuntos entre sí y de $A$. Cualquier unión de $A$ con algunos de ellos tiene el mismo color, incluso si no se añade ninguno. Se aplica la inducción a las uniones no vacías de los $B_i$, identificados con $[l]$, y se antepone $A$. Esto demuestra lo pedido. Con $a=k(s-1)+1$ basta escoger $s$ bloques de igual color individual.

**Prueba del lema.** Fijemos una partición finita del toro en conjuntos de diámetro menor que $\eta=\rho/2^{d+1}$. Para $x\ne u$ en $D$ pintamos la pareja ordenada por las partes que contienen $P_x(u)$ y $P_u(x)$, respectivamente. Fijemos $b$ por la selección anterior con este número de colores y $s=d+1$.

Utilizamos el mismo procedimiento que en [la prueba para grupos](recurrencia_diamantes.md). Para un $M$ fijo suficientemente grande muestreamos $X_v=\sum_{j=1}^b a_{j,v_j}$ con sumandos independientes uniformes indexados por $j,t$ y $v\in[M]^b$. Con probabilidad al menos $\delta/3$ todos los puntos son distintos y hay una subcaja de dos opciones por eje cuyos puntos están en $D$ y donde el color de las parejas comparables distintas, ordenadas de menor a mayor, sólo depende del conjunto no vacío de índices que crecen. Por la selección finita hay $d+1$ conjuntos disjuntos de índices, no vacíos, tales que el color es el mismo en todas sus uniones no vacías.

Tomamos la esquina inferior $x$. El paso $h_j$ es la suma de los incrementos de las coordenadas del $j$-ésimo bloque. Así tenemos el cubo
$$
        x_I=x+\sum_{j\in I}h_j,\qquad I\subseteq[d+1].
$$
Sea $u=x_{[d+1]}$. Los valores de $P_x$ en los vértices distintos de $x$ distan menos de $\eta$ de $P_x(u)$ por la primera parte del color. La suma alternada en todo el cubo vale cero y sigue valiendo cero al restar a cada término el valor $P_x(u)$. Por la desigualdad triangular
$$
          \|P_x(x)-P_x(u)\|\le (2^{d+1}-1)\eta<\rho .
$$
En la segunda parte del color se usa que $x_I$ y $u$ difieren en una unión no vacía de los bloques si $x_I\ne u$. Así se obtiene la otra mitad de (1) usando $P_u$ en el mismo cubo. Al sumar sobre las a lo sumo $M^{2b}$ parejas de índices, la independencia uniforme de cualquier par de puntos distintos de la caja da el lema con $c=\delta/(3M^{2b})$. $\square$

## Consecuencia en una tabla

Fijemos $C,\epsilon>0$. Las filas se identifican con un grupo abeliano de orden $n$. Sea $A$ el indicador de ocupación de una tabla propia que usa a lo sumo $Cn$ colores. Supongamos que se seleccionan al menos $\epsilon n^2$ marcas $(x,y)$ con esta propiedad. Cada marca dispone de una función $P_{x,y}$ como en el lema tal que
$$
    \#\{u:\|P_{x,y}(u)-P_{x,y}(x)\|<\rho,\ A(u,y)=0\}\le\tau n .
$$
Para $\tau>0$ suficientemente pequeño en función sólo de $C,\epsilon,q,d,\rho$ esto exige $\Omega(n^3)$ parejas de marcas distintas de igual color con ambos cruces presentes.

En efecto en al menos $\epsilon n/2$ colores se tienen al menos $\delta n$ marcas elegidas, con $\delta=\epsilon/(2C)$. Se aplica el lema a las filas $D$ de estas marcas en cada uno de esos colores con $P_x=P_{x,y}$, donde $y$ es la columna de la marca. Se pierden a lo sumo $2\tau n^2$ de las parejas obtenidas en cada color. Basta pedir $\tau<c/4$. Incluso se permite escoger un grupo de filas distinto para cada color.

Consideremos ahora tablas propias con $\Omega(n^2)$ marcas, $O(n)$ colores y $o(n^3)$ parejas de marcas distintas del mismo color con ambos cruces presentes, en particular las tablas densas de 810. En cada tabla fijemos una estructura de grupo abeliano sobre las filas, común a todas las columnas. Se excluye que la máscara completa se aproxime con error $o(n^2)$ por columnas calculadas mediante un número acotado de polinomios aditivos de grados acotados sobre alfabetos de tamaños acotados, con cualquier regla final de aceptación de sus valores. Aquí se entienden por alfabetos conjuntos finitos en el toro con separación uniforme, por ejemplo raíces de unidad de orden acotado en notación aditiva. Para verlo se eliminan primero las $o(n)$ columnas con más de $\tau n$ errores y las $o(n^2)$ marcas situadas en errores. Para cada marca restante se elige el polinomio vectorial de su columna y un radio menor que la separación. Para fases continuas se llega a la misma conclusión en las marcas cuya distancia a la frontera del conjunto de aceptación tiene una cota inferior positiva fija.

El [teorema inverso de tres direcciones](https://arxiv.org/abs/2612.23315v2) da, cuando es aplicable, correlación con un producto que incluye factores de una sola variable, una fase bilineal y una función arbitraria de la suma de los dos argumentos. La correlación por sí sola no implica la aproximación de máscaras aquí supuesta. En una descripción adicional mediante fases y con margen fijo en la regla de aceptación, un factor de fila común a todas las columnas se puede discretizar con una partición finita de diámetro menor que el margen y restringir la selección de marcas a una clase que conserve una proporción positiva. En cada color el lema entonces sólo compara filas dentro de esa clase. La fase bilineal tiene grado uno en cada columna. Una función arbitraria de la suma no satisface en general ninguna hipótesis de grado acotado. El lema no cubre esa parte, ni demuestra que exista una descripción por fases de los soportes del caso general.

## Control de la identidad

El [verificador](verifica_fases_cubos.py) comprueba la suma alternada y la cota métrica en productos de grupos cíclicos para ejemplos de grados de uno a cinco. La [salida](verifica_fases_cubos.txt) se obtiene con `python3 -B verifica_fases_cubos.py`. El argumento de selección finita no depende de la simulación.
