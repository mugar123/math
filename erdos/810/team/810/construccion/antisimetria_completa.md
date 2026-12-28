# Antisimetría fuera de la diagonal sin imponer los valores de la diagonal

28-XII-2026. Argumento candidato para 810. En la [vía de cambios de signo](codigos_signos.md), la igualdad estricta entre dos lecturas permite que una permutación use, en la diagonal, tanto marcas como huecos. La compresión de [emparejamientos parciales](parciales.md) dependía de que usase siempre marcas. Aquí se permite cualquier otra elección de la diagonal, además de cambios de signo arbitrarios por fila y por emparejamiento.

## Resultado

Sea $A$ una matriz de orden $n$ con valores en $\{-1,1\}$. Para $1\le z\le m$ sean $p_z:I_z\to[n]$ inyecciones, $I_z\subseteq[n]$, con grafos disjuntos, y $s_{zi}\in\{-1,1\}$ para $i\in I_z$. Supongamos que

$$
           s_{zj} A(i,p_z j)=-s_{zi} A(j,p_z i)
             \qquad(i\ne j,\ i,j\in I_z).                       \tag{1}
$$

Si $m\ge\alpha n$ con $\alpha>0$ fija, existen $c_\alpha>0$ y $n_\alpha$ tales que para $n\ge n_\alpha$ se cumple

$$
               \eta=\frac1{mn}\sum_z(n-|I_z|)
                             \ge\frac{c_\alpha}{\log^2 n}.
$$

No hay hipótesis sobre $A(i,p_z i)$. Las condiciones de (1) se mantienen al permutar las columnas o cambiar el signo de una columna de $A$, con las mismas operaciones sobre las matrices de las inyecciones provistas de signos.

### Aplicación

En particular supóngase que hay $n$ índices, $n$ estados y funciones $b_i$ de los estados con valores en $\{-1,1\}$, con permutaciones $q_i$ de los estados y

$$
           b_j(q_i z)=-b_i(q_j z)\quad(i\ne j).
$$

En este caso las imágenes $\{q_i z:i\in[n]\}$ omiten en promedio al menos $cn/\log^2 n$ estados. Basta tomar $A(i,y)=b_i(y)$ y para cada $z$ restringir $p_z:i\mapsto q_i z$ a un representante de cada valor. Los grafos para distintos $z$ son disjuntos porque $q_i$ es biyectiva. También está permitido el factor $s_{zi}s_{zj}$ en el segundo miembro, como en la primera ecuación de [cambios de signo](codigos_signos.md). El enunciado no excluye fibras de tamaño dos en proporción positiva ni el caso de un número de estados mayor en un factor constante.

## Prueba

Supongamos una sucesión con $\eta=o(1/\log^2 n)$ y escribamos $\epsilon=\eta+1/n$. Completamos cada inyección arbitrariamente a una permutación con signos $P_z$ de entradas $(P_z)_{i,p_z i}=s_{zi}$. En esta notación seguimos usando $p_z,s_{zi}$ también en las filas añadidas. Normalizamos un $P_{z_0}$ con a lo sumo $\eta n$ filas añadidas a la identidad, multiplicando $A$ y todos los $P_z$ por $P_{z_0}^{\mathsf T}$ a la derecha.

### Separación salvo parejas

Son buenas las filas cubiertas por al menos $9m/10$ de las inyecciones originales, y análogamente las columnas. La proporción de las demás es a lo sumo $10\eta$ en cada parte. Medimos la distancia de dos vectores de signos módulo signo por la fracción mínima de discrepancias al cambiar el signo global de uno de ellos.

Cada fila buena tiene a distancia a lo sumo $\alpha/100$ a lo sumo otra fila buena. En efecto, si tres filas buenas están a esa distancia de la primera, escribamos sus vectores como $a_i v$ con $a_i$ un signo y $v$ la primera fila, salvo en una lista común de a lo sumo $2\alpha n/100$ columnas. Hay al menos $7m/10$ índices $z$ en que están las tres filas. Menos de $7m/10$ de ellos usan alguna de las columnas excepcionales en esas filas, por disjunción de los grafos. En uno de los restantes la condición (1) implica que los tres signos $s_{zi}a_i v(p_z i)$ son opuestos dos a dos, imposible. El mismo argumento se aplica a las columnas usando las inyecciones inversas y sus correspondientes signos, pues la condición (1) se conserva al transponer la matriz e invertir la inyección con signo.

### Palabras con poca discrepancia

Sea $B=A^{\mathsf T}$ y $D$ la distancia de Hamming normalizada por $n^2$. De (1) se obtiene

$$
   D(P_z B P_z,-B^{\mathsf T})
    =D(P_z A^{\mathsf T},-A P_z^{\mathsf T})
    \le 1/n+2(n-|I_z|)/n .
$$

Así $D(B,-B^{\mathsf T})=O(\epsilon)$ por la elección de $z_0$. Usamos el grupo de pares de matrices de permutación con signo con acción $G X=R X C$ para $G=(R,C)$ y producto $(R,C)(R',C')=(RR',C'C)$. Sean $g(z)=(P_z,P_z)$ y $U=g(z_1)\cdots g(z_L)$ con índices uniformes independientes. Escoger $L$ con $L/\log^2 n\to\infty$ y $L\epsilon\to0$. Cualquier subpalabra $W$ satisface por la desigualdad triangular

$$
                       \mathbb E D(WB,B)=O(L\epsilon).             \tag{2}
$$

### Compresión de la acción

Elegir $\delta\to0$ suficientemente despacio para que $L\epsilon=o(\delta)$ y $\log^2 n=o(\delta L)$. En las dos partes, filas y columnas de $B$, se permite sustituir un índice bueno por otro bueno con una elección de signo si los respectivos vectores difieren, aplicado ese signo, en a lo sumo $\delta n$ posiciones. Cada índice bueno admite a lo sumo dos sustituciones contando la identidad, y para cada destino se determina el signo. La relación firmada es simétrica.

Para $G=(R,C)$ escribir

$$
               (GB)(i,j)=u_i v_j B(r(i),c(j)).
$$

Sean dos listas fijas de $k=O(\log n/\delta)$ filas y columnas, con repeticiones. Se pueden escoger cumpliendo dos requisitos.

- En la lista de filas, cada pareja de columnas con signos a distancia de Hamming ordinaria mayor que $\delta n$ tiene al menos $\delta k/2$ discrepancias. Lo análogo vale al intercambiar los papeles.
- En las preimágenes de cada lista por $U$, la fracción de discrepancias de $UB$ y $B$ tiene esperanza $o(\delta)$ en $U$.

El primer requisito se obtiene con probabilidad $1-o(1)$ por Chernoff y una unión sobre los pares con signos, tomando las listas uniformemente. Para el segundo, en el promedio conjunto sobre $U$ y las listas, se aplica (2) porque al fijar $U$ las preimágenes siguen siendo uniformes. Podemos fijar las listas por promedio condicionado al primer requisito.

Codificar $U$ por $Z$, las preimágenes de ambas listas con sus signos. Entonces $H(Z)\le 2k\log(2n)=o(L)$. Se puede reconstruir un $\widehat U$ a partir de $Z$ de modo que, salvo una fracción esperada $o(1)$ de índices de cada parte, el índice de destino con signo de $U$ se transforme en el de $\widehat U$ por una sustitución permitida. En efecto tomar primero dos realizaciones condicionales independientes dado $Z$. En la preimagen común de la lista de filas las matrices obtenidas al actuar sobre $B$ difieren en fracción esperada $o(\delta)$ por el segundo requisito. Las columnas con signos de destino que difieran en más de $\delta n$ posiciones contribuirían al menos $\delta/2$ cada una a esa fracción promediada en columnas, por el primer requisito y la coincidencia de las preimágenes con signos. Por tanto su proporción esperada es $o(1)$. Las dos permutaciones alcanzan índices no buenos en una fracción a lo sumo $20\eta$ en total. Se razona igual con las filas y se escoge una realización que minimice la pérdida condicional total.

La regla de la cadena da algún $j$ con $I(z_j; Z\mid z_1,\ldots,z_{j-1})=o(1)$. Sean $T$ el prefijo anterior a $j$, $V=T^{-1}U$ y $\widehat V=T^{-1}\widehat U$. Por independencia de los índices y procesamiento de datos, $I(z_j;\widehat V)=o(1)$. La propiedad de sustitución entre los destinos de $V$ y $\widehat V$ es idéntica a la de $U$ y $\widehat U$, pues al actuar por $T^{-1}$ a la izquierda sólo se cambian a la vez los índices de entrada y sus signos.

### Prueba de dependencia con pesos diagonales

Poner

$$
           F(z,G)=\frac1n\sum_i B(p_z i,i)\,(GB)(i,p_z i).
$$

Esta función está acotada por uno en valor absoluto. Sea $z'$ uniforme independiente. Por Pinsker, $\mathbb E F(z_j,\widehat V)=\mathbb E F(z',\widehat V)+o(1)$. Justificamos que en ambos lados se puede pasar de $\widehat V$ a $V$, aunque las sustituciones puedan depender del índice $z_j$.

Sea $E$ el conjunto de casillas de $B$ con fila y columna buenas cuyo valor pueda cambiar por alguna sustitución permitida en fila y columna, multiplicando por los dos signos correspondientes. Entonces $|E|\le 3\delta n^2$. En efecto, los cambios por sustituir sólo la fila afectan a lo sumo a $\delta n^2$ posiciones en total, por haber a lo sumo una alternativa a la identidad en cada fila. Al sustituir también la columna se añaden a lo sumo $2\delta n^2$ posiciones, pues cada fila intermedia proviene de a lo sumo dos filas y cada columna tiene a lo sumo una alternativa a la identidad.

En el test de $z'$ las posiciones de $B$ que se leen mediante $V$ tienen probabilidad total de caer en $E$ a lo sumo $|E|/(mn)+\eta$, si $i$ es uniforme. Basta condicionar por $V$ y usar la disjunción de los grafos originales. En el test de $z_j$ escribir $V=g(z_j)W$ con $W$ independiente de $z_j$. Se tiene la identidad, sin factor de signo porque aparece dos veces $s_{z_j i}$,

$$
              (VB)(i,p_{z_j}i)=(WB)(p_{z_j}i,i).
$$

Por tanto las posiciones de $B$ leídas mediante $V$ en este test tienen la misma cota para caer en $E$, condicionando por $W$ y usando los grafos transpuestos. En ambos tests el índice de fila y el de columna de entrada recorren sendas permutaciones al variar $i$, y por ello las sustituciones fallidas pesan $o(1)$ en esperanza. Esto demuestra

$$
                 \mathbb E F(z_j,V)=\mathbb E F(z',V)+o(1).
$$

Ahora el miembro izquierdo vale $1-o(1)$ por la identidad anterior. Se sustituye $WB$ por $B$ con coste a lo sumo $2(n/m)\mathbb E D(WB,B)+2\eta=o(1)$ por (2). El derecho vale $-1+o(1)$ al sustituir $VB$ por $B$ del mismo modo y usar $D(B,-B^{\mathsf T})=O(\epsilon)$ sobre los grafos disjuntos. Es una contradicción. $\square$

## Alcance

En la tabla general de 810 sólo se descarta el caso en que ambos cruces de dos marcas del mismo color están ocupados. Se permiten dos huecos, y el número medio de filas ausentes por color puede ser proporcional a $n$. El argumento no cubre ninguna de esas dos pérdidas de orden lineal.

## Verificación complementaria

Véanse el [verificador común](verifica_expansion.py), su [salida](verifica_expansion.txt) y la descripción de los controles finitos al final de [expansión por choques](expansion_por_choques.md).
