# Órdenes en los emparejamientos y permutaciones de las marcas

28-XII-2026. Consecuencias adicionales del [acoplamiento de torneos](torneos_equilibrados.md), con las mismas hipótesis y parámetros fijos.

## Todos los índices sobre el conjunto completo de marcas

Hay una variante que no usa la partición aleatoria de casillas. Para cada torneo fijo $D$ sobre $t$ índices se obtiene una familia de por lo menos $|A|-\epsilon n^2$ listas. Para cada $(a,b)$ fijo la proyección a $h_{ab}$ es inyectiva y la clase de color de la diagonal de cada lista es constante. Una misma marca puede aparecer en varias listas como $h_{aa}$ y $h_{bb}$ de índices distintos. Basta aplicar el redondeo directamente a los pesos fraccionarios de (3), omitiendo el paso de asignación de clases.

De aquí salen $t$ permutaciones $V_a$ sobre $A$ que conservan en cada marca su color y su tipo. Se puede tomar $V_1=1$. En el conjunto de marcas usadas como $h_{11}$ se define $V_a h_{11}=h_{aa}$ y se completa en cada fibra de color y tipo. Para $a\to b$, la transformación $V_b V_a^{-1}$ coincide, salvo en $\epsilon n^2$ o menos marcas, con una permutación horizontal seguida de una vertical. Su inversa, en cambio, no puede coincidir con ninguna permutación de esa forma salvo en $\epsilon n^2$ o menos marcas. En efecto el punto intermedio dentro de $X\times Y$ de la primera factorización ha de ser $h_{ab}$, y el de la otra, $h_{ba}$, que es un hueco. Se usa la inyectividad de la proyección a la casilla intermedia para extender los dos pasos a permutaciones como en la sección 5 del acoplamiento.

En la formulación con subgrupos de $\operatorname{Sym}(A)$ escribamos $R,C,L$ para los que conservan respectivamente las filas, columnas y colores de cada marca. Se tiene $L\cap CR\cap RC=\{1\}$. Para $U\in L$ y $e\in A$, los dos posibles puntos intermedios de los órdenes $CR$ y $RC$ en $Ue$ son las dos cruces de $e,Ue$, ambas activas sólo si $Ue=e$. Para cada torneo fijo el argumento anterior produce, por cada arco $a\to b$, un cociente $W=V_b V_a^{-1}$ dentro de $L$ que cumple
$$
          \operatorname{dist}(W,CR)\le\epsilon n^2,\qquad
          \operatorname{dist}(W,RC)\ge |A|-\epsilon n^2
$$
en distancia de Hamming. Por inversión, $W^{-1}$ satisface las dos desigualdades con $CR$ y $RC$ intercambiados.

## Un solo ciclo por color

Dado un entero $b\ge1$ fijo, en cada color no vacío se pueden ordenar las marcas circularmente de forma que, escribiendo $U$ para el sucesor en estos ciclos, para cada $j=1,\ldots,b$ el mapa
$$
          e\longmapsto (r(e),c(U^j e))
$$
sea una inyección de un mismo subconjunto de al menos $|A|-\epsilon n^2$ marcas en $A$, y la misma expresión con $-j$ inyecte ese subconjunto en los huecos.

Para ello se pueden omitir los tipos. Aplicar la sección 5 del acoplamiento con un ciclo de longitud impar $t>4b/\epsilon$ y error $\epsilon/2$. En cada color cortar los ciclos de longitud $t$ obtenidos por un sitio, concatenar las listas y añadir las demás marcas del color en cualquier orden, cerrando un solo ciclo. Para los dos sentidos y todos los pasos pedidos se conserva el resultado anterior salvo en las marcas añadidas al final y las primeras y últimas $b$ marcas de cada lista. Éstas son a lo sumo $2b|A|/t<\epsilon n^2/2$.

## Una cautela finita

Considérese $p=11$, con los parámetros $u=9$, $v=6$ y $t=5$. En $\mathbb F_p\times\mathbb F_p$ se da color $c$ a
$$
              (c+u^a, c+vu^a),\qquad a\in\mathbb Z/t\mathbb Z .
$$
El elemento $u$ tiene orden $t$ y $B=\langle u\rangle$ es el subgrupo de los cuadrados no nulos. Como $v-1\in B$, se cubren exactamente las posiciones con $y-x\in B$ y el color y el índice son únicos. Si se aumenta $a$ en $j$ en la segunda coordenada, la diferencia se hace $(vu^j-1)u^a$. Para $j=0,1,2$ el factor pertenece a $B$, y para $j=3,4$ pertenece a $-B$, la otra clase de $B$.

Por tanto, el sucesor dentro de cada color verifica la conclusión exacta para $b=2$, con dos imágenes de los pasos negativos idénticas, las casillas con $y-x\in-B$. El argumento de los signos de las diferencias prueba también que todo rectángulo completo es arcoíris. Una versión con $b=1$ usa $p=7$, $u=2$, $v=5$ y $t=3$. En ambos casos los colores en las posiciones ocupadas son de la forma $c=(vx-y)/(v-1)$. Esta forma lineal no proporciona una familia de densidad positiva en órdenes crecientes por el [teorema de rectángulos de Solymosi](https://arxiv.org/abs/1309.0133).

El [programa](verifica_torneos_equilibrados.py) comprueba las dos tablas finitas, los productos de permutaciones, el recuento de codegrados en dos tablas latinas y los pesos de la elección de las clases para dos posiciones. La [salida](verifica_torneos_equilibrados.txt) se obtiene mediante `python3 -B verifica_torneos_equilibrados.py`. No es una comprobación de la afirmación asintótica.
