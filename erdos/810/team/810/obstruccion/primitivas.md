# Las acciones primitivas y la mezcla de palabras positivas en 810

27 de diciembre de 2026. Barrera para la vía de conmutadores del caso general. La transformación conserva la obstrucción en los productos de dos generadores y no decide si existe la familia inicial.

## 1. Resultado

En la formulación por productos de permutaciones del agente principal, sean $g_1,\ldots,g_r$ permutaciones de un conjunto $\Omega$ de tamaño $N$, donde $cN\le r\le CN$ para constantes $c,C>0$. Sea $S\subseteq\Omega$ con $|S|\ge\delta N$ y supóngase que

$$
 g_i g_j S\cap g_j g_i S=\varnothing\qquad (i\ne j).
 \tag{1}
$$

Componemos de derecha a izquierda. En los argumentos de mezcla se considera una sucesión con $N\to\infty$.

**Proposición.** Toda familia así admite una ampliación a $h_1,\ldots,h_r$ sobre un conjunto $W$ de tamaño $M=O_C(N)$ y $S'\subseteq W$ de tamaño $|S|$, con las propiedades siguientes.

1. Se conserva (1) con $h,S'$ y cada par $h_i,h_j$ de índices distintos genera $\operatorname{Sym}(W)$. Todos los $h_i$ son conjugados.
2. Para todo $k\ge1$ fijo y todo $\alpha>0$ fijo, la misma ampliación puede elegirse con la siguiente propiedad adicional. Sea $W_{\ne}^k$ el espacio de $k$-tuplas ordenadas de puntos distintos. Para $I\subseteq[r]$, $|I|\ge\alpha r$, sea
   $$
   (P_{I,k}f)(x)=\mathbb E_{i\in I} f(h_i x)
   $$
   en $L^2(W_{\ne}^k)$ con medida uniforme. Si $J$ es la proyección a constantes,
   $$
   \lim_{L\to\infty}\limsup_{N\to\infty}
   \ \sup_{I_1,\ldots,I_L}
     \|P_{I_1,k}\cdots P_{I_L,k}-J\|_{2\to2}=0 .
   \tag{2}
   $$
   El supremo permite una subfamilia distinta de tamaño al menos $\alpha r$ en cada paso.

El tamaño $M$ queda entre dos múltiplos fijos de $N$, de modo que siguen vigentes las densidades positivas. En particular, la exigencia de primitividad de la acción generada, incluso para cada par, no reduce el problema asintótico al estudiar (1). La afirmación (2) concierne a productos de generadores en la dirección indicada y con índices elegidos independientemente. No trata productos en los que se reutilizan índices de manera dependiente ni alternancias del sentido dentro de una misma coordenada. El avance simultáneo de dos bloques en sentidos fijos opuestos se trata en la sección 5.

## 2. Cadenas y generación del grupo simétrico

Escogemos por el postulado de Bertrand un primo $P$ entre $3N+2r$ y $2(3N+2r)$ y ponemos $M=P+2$. Tomamos

$$
 W=(\Omega\times\{0,1,2\})\sqcup D,\quad |D|=M-3N,
 \qquad S'=S\times\{0\}.
$$

Reservamos $r$ pares disjuntos $\{p_i,q_i\}$ en $D$. Para cada $i$ formamos las cadenas

$$
 (x,0)\ \longmapsto\ (g_i x,1)\
       \longmapsto\ (g_i^2 x,2),\qquad x\in\Omega .
$$

Usamos también como cadenas unitarias todos los puntos de $D$ salvo $p_i,q_i$. Ordenamos cíclicamente estas cadenas y unimos el final de cada una con el inicio de la siguiente. Así resulta un ciclo de longitud $P$ al que añadimos la transposición $(p_i\,q_i)$ para definir $h_i$. Sobre $S'$ los productos $h_i h_j$ y $h_j h_i$ coinciden en la capa 2 con los dos productos originales, de modo que (1) se conserva.

Si $i\ne j$, la potencia $h_j^P$ es la transposición de $p_j,q_j$, puntos del ciclo grande de $h_i$. Sus conjugadas por las potencias de $h_i$ son las transposiciones de puntos a una distancia cíclica fija no nula en ese ciclo. Como $P$ es primo, las parejas correspondientes forman un grafo conexo. Por tanto esas transposiciones generan todo el grupo simétrico sobre $W\setminus\{p_i,q_i\}$. Se obtiene lo mismo intercambiando $i,j$, y los dos grupos generan el simétrico sobre $W$. Este argumento vale cualquiera que sea el orden elegido para las cadenas.

## 3. Modelo auxiliar de transición

Escogemos ahora los órdenes cíclicos uniformes e independientes para los distintos generadores. En el modelo auxiliar mantenemos los pasos indicados entre las capas $0,1,2$, y completamos con una biyección uniforme de

$$
 R=(\Omega\times\{2\})\sqcup D
 \quad\text{a}\quad
 T=(\Omega\times\{0\})\sqcup D .
$$

En este modelo no hay ninguna condición sobre los ciclos o la transposición. Sean $U_i$ la matriz de transición sobre tuplas distintas asociada a $h_i$, $U_i^0$ la matriz aleatoria auxiliar y $B_i=\mathbb E U_i^0$. Estas matrices son doblemente estocásticas. La norma es la misma con producto escalar normalizado o sin normalizar.

Escribamos $B_I=\mathbb E_{i\in I}B_i$. Para los productos $B_{I_1}\cdots B_{I_L}$ se vuelve a sortear la biyección auxiliar en cada paso, incluso si se repite el índice.

El tipo de un punto es su capa $0,1,2,D$. Los tipos $0,1$ avanzan respectivamente a $1,2$. Los puntos de tipos $2,D$ se vuelven a muestrear uniformemente sin reemplazo en $T$. En consecuencia el tipo de la tupla sigue una cadena de Markov $Q_k$ sobre a lo sumo $4^k$ estados, independiente de los índices elegidos. Tras tres pasos, condicionando por la trayectoria de tipos y por los índices, la tupla es uniforme dentro de su tipo final. En efecto, cada coordenada habrá pasado por la biyección libre al menos una vez. Los grupos de coordenadas que salen de la zona libre son uniformes sin reemplazo dentro de cada tipo de llegada e independientes entre tipos. Los pasos deterministas aplican una misma biyección a las coordenadas de una capa y conservan la uniformidad. Ninguna capa de llegada mezcla coordenadas de un origen determinista y de uno libre.

La ley estacionaria $\pi_k$ de los tipos viene dada por la tupla uniforme. Como $2c\le |D|/N\le 3+4C+2/N$, de toda subsucesión se puede extraer una en la que $|D|/N$ converge a un valor finito positivo. La cadena $Q_k$ converge entonces a la potencia tensorial $k$ de la cadena de una coordenada, pues para $k$ fijo el muestreo sin reemplazo tiene la misma ley límite que el independiente. La cadena de una coordenada es irreducible y aperiódica por el lazo en $D$. Más explícitamente, desde cualquier tipo se puede llegar a $D$ en a lo sumo tres pasos, esperar allí y después llegar a cualquier tipo en a lo sumo tres pasos. Las probabilidades de los pasos necesarios están acotadas inferiormente en función de $c,C$. Por tanto, para $N$ grande, todas las entradas de $Q_k^6$ se acotan inferiormente por una constante $\epsilon_{k,c,C}>0$. La minoración $Q_k^6\ge\epsilon_{k,c,C}\mathbf1\pi_k$ implica contracción en media cero, sustrayendo esa parte y normalizando la matriz restante, que aún conserva $\pi_k$. Así se obtiene (2) para los $B_I$.

## 4. Aproximación simultánea para todas las subfamilias grandes

Probaremos que para $k$ fijo, con probabilidad tendiendo a uno,

$$
 \sup_{\|u\|=\|v\|=1}
 \mathbb E_{i\in[r]}|\langle u,(U_i-B_i)v\rangle|^2=o(1).
 \tag{3}
$$

Las matrices son reales y bastan vectores reales para la norma final. Por Cauchy–Schwarz, (3) implica $\sup_{|I|\ge\alpha r}\|P_{I,k}-B_I\|=o_\alpha(1)$.

### 4.1. El segundo momento auxiliar

Para todo $i$ y vectores unitarios $u,v$,

$$
 \mathbb E|\langle u,(U_i^0-B_i)v\rangle|^2=O(1/|R|).
 \tag{4}
$$

En efecto, al fijar una completación cualquiera, el modelo auxiliar se obtiene componiéndola por la derecha con una permutación uniforme de $R$ que fija el resto de $W$. El promedio en la representación sobre $k$-tuplas es la proyección al subespacio de invariantes. En el complemento no aparece el signo porque el estabilizador de cualquier tupla contiene una transposición de dos puntos no usados de $R$. Un vector que se transformase según el signo tendría, por ello, todas sus entradas nulas.

Todo irreducible complejo del simétrico sobre $m$ puntos distinto del trivial y del signo tiene dimensión al menos $\lfloor m/2\rfloor$ para $m\ge5$. Para verlo se restringe a $\lfloor m/2\rfloor$ transposiciones disjuntas y se diagonalizan a la vez. Si todos los caracteres aparecidos dieran el mismo signo en cada una de las transposiciones, los operadores de éstas coincidirían. Por conjugación coincidirían los de cualesquiera dos transposiciones disjuntas y, usando una tercera disjunta de ambas, los de cualesquiera dos. Sólo quedarían el trivial y el signo. En el otro caso, permutando los pares, aparece la órbita de un carácter con ambos signos, de tamaño al menos $\lfloor m/2\rfloor$. La ortogonalidad de Schur en el subespacio sin invariantes da (4), como en la fórmula (2) de [mezcla.md](mezcla.md).

### 4.2. Comparación de los segundos momentos

Sea $V_i=U_i-B_i$ y $V_i^0=U_i^0-B_i$. Afirmamos que

$$
 \left\|\mathbb E_i
  \big(\mathbb E[V_i\otimes V_i]-\mathbb E[V_i^0\otimes V_i^0]\big)\right\|
 =O_k(N^{-1}+r^{-1}).
 \tag{5}
$$

Al unir los finales y principios de las cadenas de la sección 2, el trozo libre, fuera del par reservado a $i$, es un ciclo uniforme sobre $m'=|R|-2$ etiquetas de cadenas. En cada costado de esa biyección se usa la identificación correspondiente entre cadenas y sus extremos.

La ley de las imágenes de $s\le2k$ etiquetas distintas difiere de la de una permutación uniforme en variación total $O_k(1/m')$. En efecto, una inyección prescrita que no contenga ya un ciclo admite $(m'-s-1)!$ completaciones a un ciclo, contrayendo los caminos. Su razón de probabilidades respecto a una permutación uniforme es $m'/(m'-s)$. Las demás inyecciones no se admiten. Añadir los dos puntos reservados al sorteo uniforme cambia la ley sólo en $O_k(1/|R|)$. Lo mismo vale para las preimágenes.

De este modo, en una fila dada del segundo momento de $U_i$ las leyes directa y auxiliar tienen distancia $\ell^1$ de orden $O_k(1/N)$ salvo si alguna de las a lo sumo $2k$ coordenadas es $p_i$ o $q_i$. Incluso si las dos tuplas tienen intersección, basta mirar la unión de sus puntos. Lo mismo vale para una columna dada, aplicando el argumento a las inversas. En cada fila o columna sólo hay a lo sumo $2k$ índices excepcionales por ser disjuntos los pares. En los términos mixtos $U_i\otimes B_i$ y $B_i\otimes U_i$ se usa el mismo razonamiento en el único factor aleatorio. Al expandir los productos y promediar en $i$, las sumas absolutas por fila y por columna quedan acotadas por $O_k(1/N+1/r)$. La cota de Schur para matrices prueba (5).

### 4.3. Concentración

Se tiene con probabilidad tendiendo a uno

$$
 \left\|\mathbb E_i\big(V_i\otimes V_i-\mathbb E[V_i\otimes V_i]\big)\right\|
 =o_k(1).
 \tag{6}
$$

Damos un argumento de momentos. Los sumandos centrados son independientes, de norma a lo sumo 8 y dimensión $d_k\le M^{2k}$. Por dilatación autoadjunta podemos suponer que son hermíticos de dimensión a lo sumo $2d_k$. En la expansión de la traza de la potencia $2s$ de su suma, todo producto con un índice que aparezca una sola vez tiene esperanza cero. Hay a lo sumo $s r^s s^{2s}$ palabras que quedan, eligiendo hasta $s$ índices y sus posiciones. Cada traza vale en módulo a lo sumo $2d_k8^{2s}$. Tras dividir por $r^{2s}$, elegir $s=\lceil\log M\rceil$ y aplicar Markov, la probabilidad de que la norma del promedio supere $r^{-1/4}$ tiende a cero. Esto demuestra (6).

Evaluando (5) y (6) entre $u\otimes u$ y $v\otimes v$ y aplicando (4) se obtiene (3). Para cada longitud $L$ fija el error al cambiar los $P_{I,k}$ por los $B_I$ es a lo sumo $L$ veces el máximo error de un paso por ser contracciones. La conclusión (2) se deduce de la sección 3. Una diagonalización sobre $k$ permite satisfacer simultáneamente todos los $k$ fijos con una sola sucesión de elecciones de los ciclos. No hace falta diagonalizar en $\alpha$, pues (3) sirve a la vez para todos los valores fijos positivos. $\square$

## 5. Mezcla simultánea en los dos sentidos

La misma ampliación puede elegirse con una versión adicional de (2). Fijemos $k,l\ge0$. Sobre $W_{\ne}^k\times W_{\ne}^l$, con tuplas distintas internamente y sin imponer relación entre los dos bloques, definamos

$$
 (P_{I,k,l}f)(x,y)=\mathbb E_{i\in I}f(h_i x,h_i^{-1}y).
$$

Entonces se tiene (2) para este operador. El sentido de avance de cada bloque permanece fijo a lo largo de los pasos. En particular, el promedio simétrico $(P_{I,k,l}+P_{I,k,l}^*)/2$ tiene norma acotada por una constante estrictamente menor que uno en media cero, uniformemente en $N$ grande e $I$ para $k,l,\alpha$ fijos.

Para comprobar la primera afirmación, en el modelo auxiliar usamos una biyección libre uniforme $R\to T$ en el primer bloque y otra **independiente** $T\to R$ en el segundo, manteniendo las otras flechas deterministas en cada sentido. La prueba de (4) se aplica a la acción del producto de los dos grupos simétricos. Cada irreducible no trivial que aparece tiene dimensión al menos $\lfloor |R|/2\rfloor$ por el mismo argumento, ya que el signo de cada factor está excluido por el estabilizador en ese bloque.

En (5), las leyes de las imágenes de $s$ puntos y de las preimágenes de $t$ puntos bajo una misma biyección uniforme difieren de las dos leyes independientes en variación total $O_{s,t}(1/|R|)$. Sólo hay que descartar una coincidencia entre las imágenes de los primeros y el conjunto de los segundos, o entre las preimágenes de los segundos y el conjunto de los primeros. Dado que no hay tal coincidencia las leyes coinciden, contando las completaciones de $s+t$ prescripciones disjuntas. Para pasar de la biyección uniforme al ciclo uniforme de cadenas, se descartan primero las mismas coincidencias, de probabilidad $O_{s,t}(1/|R|)$ también para el ciclo por unión sobre parejas. Fuera de ellas, una prescripción conjunta equivale a una inyección de $s+t$ etiquetas y se usa la misma razón $m'/(m'-s-t)$ de la sección 4.2. Esto vale para filas y columnas y las dos copias del segundo momento, con $s+t\le 2(k+l)$. Las coordenadas de la transposición reservada se tratan como antes. Las pruebas de (6) y (3) permanecen iguales.

La cadena auxiliar de tipos es ahora el producto de la cadena directa de $k$ coordenadas y la de $l$ en sentido inverso. En este último caso la zona libre de origen es $T$, y las transiciones fijas son $2\to1$ y $1\to0$. El argumento de los tres pasos y la minoración de la sección 3 valen también en sentido inverso. Esto prueba la versión adicional de (2).

Para la afirmación autoadjunta, elijamos $L$ fijo con $\|P_{I,k,l}^L-J\|\le1/2$ para $N$ grande. Si $P=P_{I,k,l}$, $f$ es unitario de media cero y $\sigma\in\{1,-1\}$, se tiene

$$
 \tfrac12\le\|P^L f-\sigma^L f\|
 \le L\|Pf-\sigma f\|\le L\sqrt{2-2\sigma\operatorname{Re}\langle f,Pf\rangle}.
$$

Por tanto el promedio simétrico tiene norma a lo sumo $1-1/(8L^2)$ en ese subespacio.

## 6. Qué queda sin controlar

La condición (1) conserva por diseño toda su información en las dos primeras transiciones entre capas. Por ejemplo, recuperamos exactamente $g_i g_j$ al observar $h_i h_j$ desde la capa 0. La prueba no afirma mezcla en esos dos pasos. Cualquier intento de usar (2) para los conmutadores debe justificar por separado el cambio de sentido de cada bloque y la reutilización del mismo índice.

Así, para $k=l$ la composición del operador mixto con el intercambio de los bloques, como en [mezcla.md](mezcla.md), es autoadjunta pero su cuadrado es un producto del operador mixto con su adjunto. La norma de ese producto en media cero es exactamente uno en la construcción, porque la transición $0\to1$ es determinista en la primera coordenada del primer bloque. La mezcla de las potencias de un operador que no es normal no acota por sí sola el valor singular relevante.

## 7. Control finito

Desde este directorio, ejecutar `python3 -B verifica_primitivas.py`. Se usa la semilla 810271228, sin paquetes externos. La familia inicial se obtiene de la tabla sobre siete residuos que ocupa $y-x \in \{0,1,2,4\}$ y usa el símbolo $y-2x$. En cada fila se forman cuatro ciclos de longitud tres que llevan cada uno de cuatro puntos de $S$ a una columna ocupada, de ella a su símbolo y de éste al punto de partida. Para veinte ampliaciones se comprueban exactamente los productos sobre la primera capa, la disjunción sobre $S'$ y la conectividad del grafo de las transposiciones conjugadas para cada par. Véase [la salida](verificacion_primitivas.txt). El control no prueba los resultados asintóticos.
