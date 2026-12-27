# Disjunción de todas las cuadrículas en un mismo núcleo

Ronda 8. Se elimina el problema de los niveles anidados de [cuadriculas_disjuntas](cuadriculas_disjuntas.md) mediante un control de la carga de cada posición auxiliar visto desde una ventana. Las alternativas para la cuadrícula se eligen por transición, no de manera permanente para una incidencia. La pérdida se paga en el largo de las ventanas y en el rango de $m$.

## 1. Resultado

En las hipótesis y con la notación de [incidencias](../ronda7/incidencias.md), para cualquiera de las cuatro entradas de [nucleo](../ronda7/nucleo.md), se conservan simultáneamente todas las conclusiones de [cuadriculas](../ronda7/cuadriculas.md) y se permite exigir lo siguiente.

* Las cuadrículas de **todas** las incidencias de la familia de $m$ caminos que atestigua una incidencia viva son disjuntas salvo las dos correspondientes a cada paso. Estas dos se intersecan exactamente en el contacto de ese paso.
* Todas las incidencias de todos los puntos de esas cuadrículas con su pareja pertenecen a la misma relación final. En particular cada una de ellas vuelve a admitir una familia con la misma propiedad.

Se toman $L=\log n$, $\beta=0,5969682832$, $h=\lceil L\rceil$ y
$$
 K=\left\lceil (C m L^4)^{1/\beta}\right\rceil,\qquad
 2\le m\le n^\theta,\qquad \theta<\beta(1-Z).
$$
Sirven $\theta=0,016$ para siete y $\theta=0,00029$ para ocho, con los valores originales de $Z$. Si se prescinde de las proyecciones aritméticas en el paso adicional de esta nota, se puede usar $\beta=1/2$ en las dos condiciones sobre $K,\theta$. La prueba original del exponente de soporte sigue usando proyecciones. Los factores constantes pueden depender de $k$ y de la fila. El umbral para $n$ puede depender también de $T,\theta$.

## 2. Muchas subcuadrículas

Tomamos la caja de [incidencias §2](../ronda7/incidencias.md), con las incidencias iniciales $\mathcal I_*$ y sus conteos $N_x$. Su tamaño es $W_*\ge\eta n$. Fijamos un entero $M$ suficientemente grande en función de $k$ y $\beta$, como se determina en §3. La primera regla de eliminación exigirá una cuadrícula viva **grande**, de lado
$$
 k_*=2(k-1)M+1,
$$
de las construidas en [cuadriculas §2](../ronda7/cuadriculas.md) para densidad $\rho$ pequeña según $\eta$. En los índices de la pareja $f$ los pasos positivos son $a_0$ y $b_0 R(f)$, con $1\le a_0,b_0\le B_0$ y
$$
 R(f)=\left\lfloor n/(B_0P_f)\right\rfloor+1+\lceil T\rceil B_0 .
$$
El entero $B_0$ se obtiene del lema de bloques para $k_*,\rho$. Uniformemente en las parejas relevantes $R(f)/K\to\infty$ por $\theta/\beta+Z<1$.

Desde un término $x$ de esa cuadrícula grande se pueden elegir signos $\sigma_1,\sigma_2$ con espacio suficiente hasta los extremos en cada una de las dos direcciones. Para todos $1\le a,b\le M$ quedan disponibles las cuadrículas
$$
 x+i\,a d_f+j\,b g_f,\quad 0\le i,j< k,\qquad
 d_f=\sigma_1 a_0P_f,\quad g_f=\sigma_2 b_0R(f)P_f .\tag{1}
$$
Tras ordenar los ejes, los pasos positivos cumplen las desigualdades del enunciado original con $B=M B_0$ para $n$ grande, pues $R(f)$ crece uniformemente. El contacto es siempre una esquina, no necesariamente la menor. El color de una opción consta de los coeficientes con signo $\sigma_1 a a_0,\sigma_2 b b_0$ y, si se desea, del residuo del índice en la clase de $f$ módulo $kB+1$. Hay solo una cantidad fija de colores y para una pareja y color dados los desplazamientos respecto de $x$ están fijados.

## 3. Pocos contactos sin alternativa de carga pequeña

Consideremos una colección cualquiera de transiciones de peso $\ge\epsilon n$ según [cuadriculas_disjuntas §2](cuadriculas_disjuntas.md). Una transición no ordenada $(x,e,f)$ tiene peso $1/N_x$ y conecta parejas disjuntas incidentes en $x$. Para cada uno de sus dos extremos se da una cuadrícula grande testigo que contiene $x$. Se permite que esos testigos dependan de la transición. Nos interesan solo el origen y el destino antes de separar las ventanas por colores.

Fijamos una ventana $V$ de pareja $e$ y miramos las transiciones que salen de $V$. Para cada posición $z$ sumamos los pesos $1/N_x$ de aquellas en que la cuadrícula grande de destino, de pareja $f$, contiene $z$. La suma de estas cargas es $\le k_*^2 K$ porque el peso saliente antes de normalizar es $\le1$ por contacto. Para un parámetro fijo $A$ grande, llamamos $Z_V$ al conjunto de lugares de carga superior a $A K^{1-\beta}$. Entonces
$$
 |Z_V|\le (k_*^2/A) K^\beta.
$$

Una transición orientada es mala si en el destino ninguna opción (1) evita $Z_V$ fuera del contacto $x$. Si hay $F$ transiciones malas desde $V$, afirmamos
$$
 |Z_V|\gg_{k,\beta} F^\beta.\tag{2}
$$
En efecto los $F$ destinos tienen parejas distintas. Fijada $f$, su clase común interseca la de $e$ en a lo sumo un punto, y no hay multiplicidad en la colección de transiciones. En una transición mala, para cada $(a,b)$ un par de coordenadas $(i,j)\ne(0,0)$ certifica un punto de $Z_V$ en (1). Un mismo $(i,j)$ sirve para al menos $M^2/k^2$ elecciones. Si $i>0$ fijamos un $b$ que deje al menos $M/k^2$ índices $a$, y si $i=0$ fijamos análogamente $a$ y usamos los índices $b$. Por Szemerédi unidimensional, escogiendo $M$ grande en función de $k$ y de la longitud fija de proyección para $\beta$, hay en esos índices una progresión no constante de esa longitud. Su imagen por (1) está en $Z_V$ y su diferencia positiva es un múltiplo de $P_f$. Como cada diferencia es menor que $n$ y tres primos admisibles tienen producto mayor que $n$, son distintas las diferencias así obtenidas para destinos diferentes. [RESULTADOS §2](../ronda2/RESULTADOS.md) da (2) mediante Katz y Tao. Para $\beta=1/2$ bastan dos índices y contar diferencias de $Z_V$.

Por tanto $F\ll_{k,\beta}(k_*^2/A)^{1/\beta}K$. Cada transición tiene peso $\le1$ y hay $O(n/K)$ ventanas por CRT. Podemos elegir $A$ tan grande que eliminar todas las transiciones malas en alguno de sus sentidos cueste $<\epsilon n/2$ de peso no ordenado. En cada transición restante se escoge una opción en el extremo $f$ que evite $Z_V$ salvo $x$, y análogamente en el extremo $e$ respecto de la ventana de $f$. Son dos elecciones independientes de sus respectivos extremos y se fijan una sola vez por transición no ordenada.

## 4. Estados y traza

Cada transición retenida conecta los subestados determinados por los colores que acabamos de elegir para sus dos extremos. Una ventana original se divide en un número acotado de copias. Un contacto puede aparecer en distintas copias de una pareja con **diferentes** parejas opuestas, pero cada transición original se coloca una sola vez. Para cualquier par de estados hay a lo sumo una transición y no hay pasos entre copias de la misma pareja. Estas propiedades bastan para la prueba de traza.

Estratificamos por los grados originales de los contactos y retenemos peso $\gg_\epsilon n/L^2$, podando después los estados de grado menor que $b_*^{-1}=c_0 K/L^2$ para $c_0>0$ pequeño. Se normalizan las filas por sus grados ponderados. La poda, la reversibilidad y los cálculos para etiquetas repetidas e incidencias adicionales de [incidencias §3](../ronda7/incidencias.md) siguen siendo válidos. En particular, dado un estado y un primo ajeno hay un solo contacto posible de esa ventana con el primo, y por cada pareja de destino que lo contiene en ese contacto hay a lo sumo una copia de destino usada desde el estado dado. Esto preserva la cota $O(b_*/J_i)$ de regreso a la familia de estados de una etiqueta.

Para un lugar $z$ sea $C_z$ la parte de la transición normalizada en que alguna de las dos cuadrículas elegidas contiene $z$. Es autoadjunta en los pesos de grado porque se marca la transición sin orientación. Desde un estado, su propio color permite a lo sumo $k^2$ contactos cuya cuadrícula contiene $z$. En ellos se gasta probabilidad $\le k^2 b_*$. Por el otro extremo, si $z\in Z_V$, ninguna opción de destino lo usa salvo como el propio contacto, ya cubierto. Si $z\notin Z_V$, la carga de todas las cuadrículas grandes de destino que lo contienen era $\le A K^{1-\beta}$. Por tanto
$$
 C_z\mathbf1\ll b_* K^{1-\beta}\mathbf1,\qquad
 \sum_z C_z^2\mathbf1\ll b_* K^{1-\beta}\mathbf1 ,
$$
usando $\sum_z C_z\mathbf1\le 2k^2\mathbf1$. El argumento de contacto repetido de [traza §3](../ronda7/traza.md), con $C_z$ en vez de $B_x$, permite descartar todas las colisiones entre posiciones auxiliares de pasos distintos. Dentro de un paso las dos cuadrículas solo pueden encontrarse en el contacto por la intersección triple. La fracción de peso de paseos defectuosos queda en
$$
 O_\epsilon(h^2 b_* K^{1-\beta})=O_\epsilon(L^4/K^\beta).
$$
Con $C$ grande, la selección por puentes de traza §4 produce $m$ caminos compatibles. Al compartir un estado extremo comparten también su color. Éste es el único requisito de sincronía entre transiciones diferentes que usan una misma pareja, y vale igualmente para los estados interiores.

## 5. Cierre en una sola relación

Usamos la poda de incidencias sin niveles. Se retira una incidencia si no tiene cuadrícula viva grande o si no se usa en ninguna familia de caminos con cuadrículas pequeñas sincronizadas vivas y con la disjunción requerida. Se da prioridad al primer fallo. Las incidencias retiradas por la primera regla cuestan $O(\rho n)+o(n)$ por el argumento del primer borrado. Para cada incidencia retirada por la segunda guardamos una cuadrícula grande viva en el momento de retirarla.

Si quedasen menos de $W_*/100$ incidencias al final y la primera regla hubiese costado menos de $W_*/100$, el conjunto de incidencias retiradas por la segunda regla contendría casi todo el peso de las transiciones originales. En efecto el peso **no ordenado** total es $\ge W_*/12$, pues cada incidencia aporta al menos $1/6$ en la suma dirigida, y suprimir una incidencia cuesta a lo sumo uno de peso no ordenado. Al exigir ambos extremos en ese conjunto retendríamos peso $\ge W_*(1/12-2/100)>\eta n/20$. Se aplican §§3–4 con $\epsilon=\eta/20$ y los testigos guardados. Al retirar la primera incidencia de la familia obtenida estaban vivas todas las incidencias de sus contactos y todas las cuadrículas grandes de las que se eligieron las pequeñas, pues cada testigo se guardó en un instante igual o posterior. Es una contradicción. La relación final tiene por tanto masa lineal de incidencias y todas las propiedades enunciadas.

Las esquinas menores se obtienen filtrando una vez sobre las cuadrículas grandes de la relación final, como en cuadriculas §4, tomando $\rho$ suficientemente pequeño. Desde la esquina menor de una cuadrícula grande se puede tomar una de las pequeñas con signos positivos. No se afirma que todas las coincidencias que podrían formarse con primos ajenos a la familia estén prohibidas en las posiciones auxiliares.
