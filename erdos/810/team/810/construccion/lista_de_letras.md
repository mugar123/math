# Lectura de una permutación oculta mediante una lista corta

28-XII-2026. Argumento candidato para la [condición de signos](antisimetria_completa.md) surgida al investigar 810. La forma de las excepciones permite ganar un factor logarítmico en el argumento de entropía.

## Resultado

Con las mismas hipótesis y notación que en [antisimetría fuera de la diagonal](antisimetria_completa.md) se tiene, para $n$ suficientemente grande en función de $\alpha$,

$$
                        \eta\ge c_\alpha/\log n.                  \tag{1}
$$

Aquí los grafos de las inyecciones $p_z:I_z\to[n]$ son disjuntos, $m\ge\alpha n$ y $A$ tiene valores $\pm1$ con $s_{zj}A(i,p_z j)=-s_{zi}A(j,p_z i)$ para $i\ne j$ de $I_z$. La conclusión se refiere a $\eta=\mathbb E_z(1-|I_z|/n)$.

Por tanto el teorema de [expansión por choques](expansion_por_choques.md) se refuerza a $r\le N-cN/\log N$ para $N$ grande. En efecto se puede suponer $N-r=o(N/\log N)$ al comenzar su prueba, que sólo usa $r/N\to1$ hasta el último apartado. En éste se obtienen al menos $N/5$ inyecciones con $\eta\le3(N-r+1)/N=o(1/\log N)$, contradiciendo (1).

## Forma de las discrepancias

Supongamos una sucesión con $\eta=o(1/\log n)$. Podemos tomar $0<\alpha\le1$ disminuyendo $\alpha$ si hace falta. Se usa la normalización de [la nota anterior](antisimetria_completa.md), con $P_z$ permutaciones con signo que completan las inyecciones, $e_z=n-|I_z|$, $P_{z_0}=I$, $e_{z_0}\le\eta n$ y $B=A^{\mathsf T}$. Escribimos $g(z) X=P_z X P_z$. Un par $G=(R,C)$ de matrices de permutación con signos actúa mediante $GX=R X C$.

La diferencia entre $P_z B P_z$ y $-B^{\mathsf T}$ está contenida en $e_z$ filas, $e_z$ columnas y a lo sumo $n$ posiciones más. En efecto al multiplicar a la derecha por $P_z^{\mathsf T}$ la comparación es entre $P_z A^{\mathsf T}$ y $-A P_z^{\mathsf T}$, y sólo fallan posiblemente las filas y columnas fuera de $I_z$ y la diagonal. Usando también $z_0$ se tiene que la diferencia entre $g(z) B$ y $B$ queda cubierta por $e_z+e_{z_0}$ filas, otras tantas columnas y $2n$ posiciones más. La misma conclusión vale para $g(z)^{-1}$ al aplicar esa transformación a ambos términos.

En una palabra $G$ de longitud $l$ con letras $g(z_a)^{\pm1}$, las discrepancias de $GB$ y $B$ quedan por tanto dentro de

$$
       \sum_{a=1}^l(e_{z_a}+e_{z_0})\text{ filas y otras tantas columnas},
                  \quad\text{más a lo sumo } 2ln\text{ casillas}.  \tag{2}
$$

Basta la inclusión del conjunto de discrepancias en la unión de los transportados por los prefijos correspondientes. Cada prefijo conserva el tipo de recubrimiento.

## Codificación

Sean $z_1,\ldots,z_L$ independientes uniformes en $[m]$ y $U=g(z_1)\cdots g(z_L)$. Elegir $L$ con

$$
                \log n=o(L),\qquad L\le(\log n)^2,
                       \qquad L\eta=o(1).
$$

En particular toda subpalabra tiene fracción esperada de discrepancias con $B$ al actuar sobre $B$ a lo sumo $4L\eta+2L/n=o(1)$ por (2).

Usamos la compresión de [antisimetría](antisimetria_completa.md) con $0<\delta<\alpha/100$ **fija**, que se escogerá pequeña en función de $\alpha$. El código $Z$ revela las preimágenes con signos de dos listas de $k=O_\delta(\log n)$ filas y columnas. Las listas separan todos los pares con signos a distancia mayor que $\delta n$ en al menos $\delta k/2$ posiciones y recogen en sus preimágenes una fracción esperada de discrepancias $o(1)$. La prueba por muestreo de la nota anterior funciona sin cambio para $\delta$ fija. Por tanto $H(Z)=O_\delta(\log^2 n)$.

Para precisar la distribución de las longitudes defectuosas, reconstruimos $\widehat U$ **muestreando una segunda palabra de longitud $L$ con su ley condicional dado el código**, independientemente de la primera una vez conocido $Z$. Así $\widehat U$ tiene la misma distribución marginal que $U$. Por la comparación de las dos realizaciones condicionales de la prueba de compresión, los destinos con signo de las dos acciones son sustituciones permitidas uno del otro salvo una fracción esperada $o(1)$ de filas y de columnas. Es decir, para cada índice fuera de las excepciones se comparan dos filas buenas de $B$ o dos columnas buenas con sus signos y a distancia a lo sumo $\delta n$. Cada destino bueno admite a lo sumo una alternativa a la identidad, incluyendo la elección del signo. Las nociones de bueno y de sustitución son las de la nota anterior.

La regla de la cadena da algún $j\in[L]$ con
$$
          I(z_j; Z\mid z_1,\ldots,z_{j-1})
                \le H(Z)/L=o(\log n).                             \tag{3}
$$
Para el prefijo $T=g(z_1)\cdots g(z_{j-1})$ ponemos $V=T^{-1}U$ y $\widehat V=T^{-1}\widehat U$. La comparación de destinos permanece válida pues se actúa por la izquierda con el mismo prefijo inverso. Además $I(z_j;\widehat V)=o(\log n)$ por (3), la independencia de la letra respecto del prefijo y el muestreo condicional independiente.

## La lista corta

Del conjunto de discrepancias de $\widehat V B$ con $B$ retiramos un conjunto de filas y columnas de cardinal total mínimo para que queden a lo sumo $4Ln$ discrepancias. Resolvemos empates por un orden fijo. Se trata de una función de $\widehat V$. Por (2) el número esperado de índices retirados es $O(L\eta n)=o(n)$. En efecto $\widehat V$ tiene una expresión de longitud a lo sumo $2L$ en la que cada letra, con independencia de las correlaciones, tiene el índice uniforme por la elección de las dos palabras.

En la lista $\mathcal L(\widehat V)$ incluimos los $z$ con al menos $n/2$ discrepancias restantes sobre el grafo **original** de $p_z$. Como los grafos originales son disjuntos,

$$
                        |\mathcal L(\widehat V)|\le 8L.           \tag{4}
$$

Mostramos que la lista contiene $z_j$ con probabilidad al menos $1/2$ para $n$ grande.

- Antes de reconstruir, la proporción esperada de discrepancias de $VB$ y $B$ sobre las $n$ posiciones $(i,p_{z_j}i)$ de la permutación completada es $1-o(1)$. En efecto con $W=g(z_{j+1})\cdots g(z_L)$ se tiene
$$
          (VB)(i,p_{z_j}i)=(WB)(p_{z_j}i,i)
$$
porque el factor $s_{z_j i}$ aparece dos veces. Por independencia de $W$ y $z_j$ y disjunción de los grafos, reemplazar $WB$ por $B$ afecta a una fracción esperada a lo sumo $(n/m)\mathbb E D(WB,B)+\eta=o(1)$, con $D$ la distancia de Hamming normalizada por $n^2$. Comparar $B(p_{z_j} i,i)$ con $B(i,p_{z_j} i)$ da signos opuestos salvo una fracción esperada $o(1)$ por el mismo recuento y $D(B,-B^{\mathsf T})=o(1)$.
- Al sustituir $V$ por $\widehat V$ se pierden a lo sumo $3\delta n/\alpha+o(n)$ discrepancias en esperanza. Para recordar la razón, las sustituciones permitidas en los dos destinos de una casilla de $B$ sólo pueden cambiar su signo, incluyendo los signos de las sustituciones, en un conjunto fijo de a lo sumo $3\delta n^2$ casillas. La sustitución de la fila aporta a lo sumo $\delta n^2$ y la de la columna a lo sumo $2\delta n^2$, contadas las dos posibles procedencias de cada fila intermedia. Las casillas leídas a través de $V$ sobre el grafo completado de $p_{z_j}$ se obtienen actuando por $W$ sobre el grafo transpuesto, por la identidad anterior. Por tanto con $i$ uniforme la probabilidad de caer en ese conjunto es a lo sumo $3\delta n/m+\eta$ por independencia de $W$ y $z_j$. Los fallos de sustitución pesan $o(1)$ pues los dos índices de entrada recorren sendas permutaciones.
- Al restringir al grafo original se pierden a lo sumo $e_{z_j}$ posiciones, de esperanza $\eta n$. Al retirar filas y columnas se pierde a lo sumo una posición por índice retirado, sin necesidad de independencia.

En total, con $\delta=\alpha/1000$, el número esperado de posiciones perdidas respecto a $n$ es a lo sumo $3n/1000+o(n)$. Markov prueba la afirmación.

Finalmente, si $p=\Pr[z_j\in\mathcal L(\widehat V)]$, por (4) se tiene

$$
   H(z_j\mid\widehat V)\le \log 2+p\log(8L)+(1-p)\log m.
$$

Basta revelar la pertenencia a la lista y luego el índice. Como $p\ge1/2$, $m\ge\alpha n$ y $L\le (\log n)^2$, se deduce $I(z_j;\widehat V)=\Omega(\log n)$, contradiciendo (3). $\square$

## Límite del argumento

La cota (2) utiliza que en las intersecciones de las inyecciones originales sólo la diagonal puede fallar. En las tablas generales de 810 se permiten dos cruces vacíos, que pueden dejar discrepancias fuera de todas las filas y columnas retiradas. Tampoco se sabe adaptar el muestreo de las listas cuando las propias inyecciones dejan sin usar una proporción fija de los índices.

## Verificación complementaria

El [verificador](verifica_lista.py) comprueba (2), la cota de listas para un recubrimiento explícito y la identidad de la prueba de dependencia en tres ejemplos con dos inyecciones y distintas permutaciones de las filas añadidas. Recorre todas las palabras de longitudes uno a cuatro en los generadores y sus inversas. No usa sorteos ni bibliotecas externas. La [salida](verifica_lista.txt) se obtiene con `python3 -B verifica_lista.py`. Los ejemplos de dos inyecciones no pretenden ilustrar la condición de un número lineal de inyecciones a lo largo de una sucesión infinita.
