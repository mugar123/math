# Por qué energía de Hamming y mezcla global no forman una dicotomía

27 de diciembre de 2026. Ejemplo probabilístico para contrastar dos condiciones suficientes de aparición de un rectángulo. No es un contraejemplo a Erdős 810. En [fibras.md](fibras.md) se muestra que una condición distinta cubre este ejemplo.

## Resultado

Existen sucesiones de coloraciones propias bipartitas con $n$ vértices en cada parte, $m\sim n/4$ colores y las siguientes propiedades simultáneas.

1. La matriz de adyacencia converge en norma de corte a la constante $1-e^{-1/4}$ y cada clase cromática tiene al menos $3n/4$ aristas.
2. Fíjese $\delta>0$. Escoja **cualquier** subfamilia de $s\to\infty$ colores y, para cada uno, una permutación $g_i$ que coincida con al menos $\delta n$ aristas de ese color. Aun con tolerancia fija se cumple
   $$
   \#\{(i,j,k,l):d(g_i g_j^{-1},g_k g_l^{-1})\le\delta/2\}=o(s^3).
   $$
   Por tanto la obstrucción de [energia.md](energia.md) no se activa.
3. En las mismas condiciones, para todo grupo transitivo de permutaciones del conjunto base que contenga a los $g_i$, los operadores de [mezcla.md](mezcla.md) satisfacen $\|T-T_0\|\ge\delta^2-o(1)$. Por tanto la condición de mezcla global tampoco se activa. La conclusión vale incluso para una sola permutación con el acuerdo requerido.

Aquí las permutaciones se consideran respecto de la misma identificación fija de todas las filas y columnas. El argumento de caracteres de la parte 3 se transporta a grupos en coordenadas distintas usando funciones de fila y columna diferentes.

## Construcción

Sea $p\to\infty$ un entero y $n=p^2$. Identifíquense filas y columnas con $X=(\mathbb Z/p\mathbb Z)\times[p]$. Para cada color $(a,b)$ con $a\in\mathbb Z/p\mathbb Z$ y $b\in[k]$, $k=\lfloor p/4\rfloor$, tómense las permutaciones independientes

$$
 \pi_{a,b}(i,u)=(i+a,\sigma_{a,b,i}(u))
$$

donde todas las $\sigma_{a,b,i}$ son permutaciones uniformes independientes de $[p]$. Una celda cubierta por varias de ellas se asigna al menor $b$. El parámetro $a$ está determinado por la celda. La coloración resultante es propia.

Cada celda está ocupada con probabilidad $d_p=1-(1-1/p)^k$. Una modificación de una permutación $\sigma_{a,b,i}$ afecta a lo sumo a $2p$ celdas. La desigualdad de diferencias acotadas aplicada al recuento en un rectángulo de filas y columnas da, para desviaciones mayores que $p^{-1/4}n^2$, probabilidad a lo sumo $2\exp(-\Omega(p^{5/2}))$, pues hay $p^2 k$ permutaciones independientes. Una unión sobre los a lo sumo $4^n$ rectángulos da la convergencia en norma de corte. Para un color fijo, la cantidad de aristas retenidas en cada una de las $p$ fibras de filas, dividida por $p$, tiene esperanza $(1-1/p)^{b-1}\ge e^{-1/4}-o(1)>3/4$. Estas cantidades están en $[0,1]$ y son independientes entre fibras. Hoeffding y una unión sobre los colores prueban la primera afirmación con probabilidad tendiendo a uno.

## Cota de la energía para cualquier elección posterior de subfamilia y extensiones

Fije $\delta,\kappa>0$. Suponga que hay al menos $\kappa s^3$ cuádruplas de la parte 2. Toda bola de radio $\delta/2$ en la métrica de Hamming contiene a lo sumo $L=2/\delta$ índices, pues una misma permutación central sólo tiene $n$ celdas y cada índice en la bola certifica $\delta n/2$ celdas distintas con su propio color. En particular, en la relación

$$
 d(g_i,g_k g_l^{-1}g_j)\le\delta/2
 \tag{1}
$$

tres índices cualesquiera determinan el cuarto con a lo sumo $L$ opciones, por biinvariancia. Hay al menos $\gamma s$ índices $i$, con $\gamma=\kappa/(2L)$, que admiten $\kappa s^2/2$ ternas $(j,k,l)$ testigo.

Para cada uno de esos $i$ cualquier índice fijo interviene en a lo sumo $3Ls$ ternas testigo. Podemos eliminar primero las que incluyan $i$ y luego seleccionar por avaricia $\Omega_{\kappa,\delta}(s)$ ternas con soportes disjuntos. Una terna podría repetir un índice, lo que sólo reduce el tamaño del soporte.

Sea $0<\xi<\gamma/2$ una constante que se fijará pequeña. Existe un conjunto $B$ de a lo sumo $\xi s$ índices que contiene una terna testigo para **cada** uno de esos $i$ si $s$ es suficientemente grande en función de las constantes. En efecto, eligiendo índices independientemente con probabilidad $\xi/2$, el riesgo de no contener ninguna de las ternas disjuntas de un $i$ es $\exp(-\Omega_{\delta,\kappa,\xi}(s))$. Una unión sobre $i$ y la cota de Markov para el tamaño de $B$ concluyen. Quedan al menos $\gamma s/2$ objetivos fuera de $B$.

Por (1), para cada objetivo $i$ alguna palabra $g_k g_l^{-1}g_j$ en las permutaciones base de $B$ coincide con $\pi_i$ en al menos $\delta n/2$ posiciones. En efecto, coincide con $g_i$ excepto en a lo sumo $\delta n/2$ posiciones, y $g_i$ coincide con $\pi_i$ en las $\delta n$ posiciones certificadas por la coloración.

Para cualquier permutación prescrita $w$ la probabilidad de que una $\pi_i$ coincida con $w$ en al menos $\delta n/2$ puntos se acota superiormente por

$$
 2^n(e/p)^{\lceil\delta n/2\rceil}
 \le \exp[-(\delta/8)n\log n]
$$

para $n$ grande. En efecto, en una fibra donde se especifiquen $t$ imágenes distintas, la probabilidad es a lo sumo $(p-t)!/p!\le(e/p)^t$. Esta desigualdad se obtiene con la media geométrica de los $t$ mayores enteros de $[p]$. Los objetivos son independientes si se fijan las palabras y las permutaciones base **antes de tomar la unión** sobre todas sus posibles elecciones.

Hay $n^{O(s)}$ modos de indicar los colores, la base, los objetivos y las ternas de índices de las palabras. Las propias permutaciones base admiten a lo sumo $(n!)^{\xi s}$ elecciones. El riesgo de tener alguna selección como la anterior es, por tanto, a lo sumo

$$
 n^{O(s)} (n!)^{\xi s}
 \exp[-(\gamma\delta/16)sn\log n].
$$

Para $\xi<\gamma\delta/32$ esto es $\exp(-\Omega_{\delta,\kappa}(sn\log n))$. Sumando para $s$ desde el umbral fijo hasta $m$ queda probado el resultado para parámetros fijos.

La simultaneidad en todos los $\delta>0$ puede obtenerse por diagonalización. Para evitar el cambio de tolerancia al redondear $\delta$, se puede demostrar, con el mismo argumento, la versión para todo par racional $0<\epsilon<\delta$ en (1), reemplazando la probabilidad de coincidencia por la correspondiente a $(\delta-\epsilon)n$ posiciones y $L$ por $1/(\delta-\epsilon)$. Para una exigencia real $\delta$ de la parte 2 basta luego un racional estrictamente entre $\delta/2$ y $\delta$ como exigencia y una tolerancia racional intermedia. Escogiendo instancias buenas para listas finitas crecientes de parámetros racionales y de $\kappa\downarrow0$ se obtiene la sucesión anunciada.

## Testigo contra la mezcla

Escriba $r(x)$ para la primera coordenada de una fila o columna. Para cada $i$ al menos una fracción $\delta$ de las posiciones satisfacen $r(g_i x)-r(x)=a_i$. Sea $P_i$ la ley de esta diferencia. Para un carácter $\chi$ del grupo cíclico defina $F_\chi(U,V)=\chi(r(U_1))\chi(r(V_1))$, de norma dos unitaria. Entonces

$$
 \langle F_\chi, T F_\chi\rangle
 =\mathbb E_i\left|\mathbb E_x \chi(r(g_i x)-r(x))\right|^2.
$$

La inversa del segundo factor da el conjugado por cambio de variable. Para $\chi$ no trivial, $T_0F_\chi=0$ por transitividad. Por ortogonalidad de caracteres, el promedio de la expresión anterior sobre los $p$ caracteres es $\mathbb E_i\sum_a P_i(a)^2\ge\delta^2$. Como el carácter trivial aporta uno, algún carácter no trivial da al menos $(p\delta^2-1)/(p-1)$. Esto prueba la tercera afirmación.

## Qué queda descartado

Las tres propiedades anteriores prueban que densidad, coloración propia y cuasialeatoriedad de la proyección no fuerzan por sí solas ni el agrupamiento de permutaciones en distancia de Hamming ni la mezcla global. El defecto se debe aquí a una diferencia aditiva común de baja dimensión en un cociente, combinada con movimientos independientes en las fibras. La distribución dentro de las fibras sí permite contar rectángulos.
