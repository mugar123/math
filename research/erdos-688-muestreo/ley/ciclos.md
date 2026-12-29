# Etiquetas de primos en caminos y ciclos

29 de diciembre de 2026. **Prueba escrita de autor.** Se prolonga [la diagonal](diagonal.md) a marcas que pueden compartir vértices. La precisión sobre el coste de observar las dos etiquetas vecinas procede de una objeción de D. La reducción a una etiqueta oculta por ciclo usa una franja algo más estrecha. La mejora de $`1/e`$ sigue abierta.

## 1. Resultado

Usamos la misma caja baja $`A\times B`$ de la diagonal, con $`w\le\omega_n=o(1)`$, el mismo $`M=m/p\gg n^{.631}`$ y $`N=2k`$, $`k=\lceil C\log n\rceil`$ con $`C\gt0`$ fijo. Cambiamos a

```math
 Q=(n^{.370},n^{.375}]\cap\mathbb P,\qquad
 b=\sum_{q\in Q}1/q,\qquad
 d(t)=\sum_{q\in Q}1_{\{t\equiv z_q\bmod q\}}.
```

Sea $`E\subseteq [1,k]\times[1,k]`$ cualquier grafo bipartito simple de grado máximo dos. Sus aristas son las celdas que se marcarán. Para $`e=(i,j)`$ sea $`t_e=X_i+Y_j+1`$. En la cuadrícula $`N\times N`$ se imponen las condiciones $`U(t_e)=0`$ en todas las celdas fuera de $`E`$. Denotamos por $`\sigma_E`$ la uniforme condicionada a estas restricciones y por $`\widehat\sigma_E`$ su inclinación por $`\prod_{e\in E}(d(t_e)/b)`$, normalizada. Las etiquetas se eligen uniformes e independientes dadas las incidencias de la cuadrícula marcada, una por cada arista. Sea $`E'`$ el conjunto de aristas tras quitar una elegida de antemano de cada ciclo. En las aristas quitadas se mantiene el peso, solo se oculta la etiqueta.

**Proposición.** Uniformemente en la caja y en $`E`$:

- La media de la inclinación antes de normalizar es $`1+O(n^{-.13})`$. La ley de cualquier conjunto de vértices que no contenga los dos extremos de una arista cambia en variación total en $`O(n^{-.13})`$. Esto incluye la historia completa de filas.
- Sean $`V_0`$ todas las coordenadas de vértices aislados y $`\rho(q)=1/(bq)`$. La ley de $`(V_0,(q_e)_{e\in E'})`$ bajo $`\widehat\sigma_E`$ dista en variación total $`O(n^{-.008})`$ de la ley de $`V_0`$ bajo $`\sigma_E`$ por la ley producto $`\rho^{\otimes E'}`$. En particular,

```math
 \mathbf E_{\widehat\sigma_E}
 \left\|\mathcal L_{\widehat\sigma_E}((q_e)_{e\in E'}\mid V_0)
       -\rho^{\otimes E'}\right\|_{\mathrm{TV}}
 \ll n^{-.008}.
 \tag{L10}
```

- Para alguna $`D_n\to\infty`$, la fracción de marcas con $`d(t_e)\lt D_n`$ tiende a cero en probabilidad si hay marcas.

En un único ciclo de longitud $`2k`$ se conservan $`2k-1`$ etiquetas. En entropía, con los logaritmos naturales y condicionando por $`V_0`$, la lista completa tiene al menos $`|E'|H(\rho)-o(1)`$. En efecto, dos leyes a distancia $`\delta`$ en un alfabeto de tamaño $`L`$ tienen diferencia de entropías a lo sumo $`h(\delta)+\delta\log L`$, donde $`h`$ es la entropía binaria. Basta acoplar la masa común y condicionar en si las dos muestras coinciden. Promediar y usar la concavidad de $`h`$ con $`\log L=O((\log n)^2)`$ prueba la afirmación. Por Mertens y la suma de $`(\log q)/q`$,

```math
 H(\rho)=\left(\frac{.005}{\log(.375/.370)}+o(1)\right)\log n.
```

## 2. Tres costes de sustitución

La cota (L5) de [la diagonal](diagonal.md) tiene ahora factor $`n^{-.256+o(1)}`$ por $`.631-.375=.256`$. En cada variable de una marca ya puede aparecer otra marca incidente. Al fijar las demás coordenadas hay tres posibilidades para el coste en norma dos sobre esa variable.

1. Sin vecina el coste es a lo sumo uno, pues solo quedan indicadores de condiciones libres.
2. Una vecina con la etiqueta sin observar cuesta $`n^{.0595+o(1)}`$. En efecto, sobre cualquier fila o columna de la caja el segundo momento de $`d/b`$ es $`O(1+(\#Q)^2/M)=O(n^{.119})`$. Cada par de primos distintos de $`Q`$ impone a lo sumo un índice común, pues $`n^{.740}\gg M`$. Los términos individuales cuestan $`O(1)`$ en conjunto.
3. Una vecina cuya etiqueta puede intervenir en una función de prueba arbitraria obliga a fijarla antes de aplicar (L5). El coste tras sumar las normas es a lo sumo

```math
 b^{-1}\sum_{q\in Q}(1/q+2/M)^{1/2}
 \ll n^{.1875+o(1)}.
```

Estos costes son uniformes en el vértice ya fijado y se multiplican entre los dos extremos. No se pueden sumar antes los indicadores de etiquetas cuando la prueba depende de ellas.

## 3. Normalización en los subproblemas

Pongamos $`K=1-U`$ y llamemos $`Z`$ a la probabilidad de las condiciones libres fuera de $`E`$ bajo el sorteo independiente. Como en la diagonal, $`Z\ge A_*=A_{N,N}\ge(1-w)^{N^2}`$, donde $`A_{r,s}`$ exige que todas las sumas sean libres en la caja $`r\times s`$.

Después de suprimir $`l`$ vértices de cada lado entre los primeros $`k`$, con $`0\le l\le k`$, restringimos $`E`$ al grafo restante. En cualquier subconjunto $`F`$ de sus aristas mantenemos el factor $`d/b`$, y en las demás aristas de ese grafo el factor uno. Fuera del grafo siguen los factores $`K`$. Escribimos $`Z_l(F)`$ para la media del producto en el cuadrado de orden $`r=N-l`$, dejando implícitos los vértices borrados.

Al fijar las filas, cada columna exige libertad en al menos $`r-2`$ filas. Hölder con $`r`$ factores y la monotonía de las normas de momentos dan, para $`n`$ grande,

```math
 Z_l(\varnothing)\le A_{r-2,r}\le A_*^{(r-2)r/N^2},
 \qquad
 Z_l(\varnothing)/Z\le n^{o(l+1)}.
 \tag{L11}
```

En efecto $`N^2-(r-2)r\le2N(l+1)`$ y $`-\log A_*=o(N^2)`$. Para una arista $`e\in F`$ aplicamos (L5) fijando las otras variables. En la diferencia que sustituye su factor por uno aparecen como máximo dos vecinas, cada una de coste del tipo 2. El peso que no toca los dos extremos es el producto correspondiente al cuadrado menor con $`F_e`$, las aristas de $`F`$ disjuntas de $`e`$. Por ello

```math
 |Z_l(F)-Z_l(F\setminus\{e\})|
 \le n^{-.256+2\cdot .0595+o(1)} Z_{l+1}(F_e)
 = n^{-.137+o(1)} Z_{l+1}(F_e).
 \tag{L12}
```

Tomamos $`B_l=Z n^{.0003(l+1)}`$. En (L11), $`Z_l(\varnothing)\le B_l`$ para $`n`$ suficientemente grande. Si $`R_h`$ es el máximo de $`Z_l(F)/B_l`$ sobre los subproblemas con $`|F|\le h`$ y los borrados admitidos, entonces

```math
 R_h\le(1+n^{-.1367+o(1)})R_{h-1}.
```

Como $`h\le 2k`$, esto da $`R_h\le2`$ y en particular $`Z_1(F_e)\le 2Z n^{.0006}`$. Sumar (L12) a nivel cero prueba la normalización anunciada. El mismo cálculo permite en la media una función acotada en módulo por uno que nunca usa ambos extremos de una marca. Al fijar las otras variables, esa función se absorbe en el factor de uno de los extremos y no aumenta las normas. Se obtiene la comparación de las leyes de conjuntos de vértices sin aristas internas.

## 4. Etiquetas y condicionamiento

Para probar (L10) se permite cualquier función acotada en módulo por uno de $`V_0`$ y de todas las etiquetas visibles simultáneamente. Se sustituye una marca cada vez por un factor uno y una etiqueta independiente de ley $`\rho`$ si se observaba. Las etiquetas de las marcas ya sustituidas se tratan como datos externos. Fijadas las otras etiquetas, la función de la etiqueta actual da los coeficientes de (L5). Se aplican los costes del apartado 2 a las vecinas todavía activas, sumando sus etiquetas después de la estimación si son visibles. Para el resto se suman los pesos no negativos y se recupera $`Z_1(F_e)`$ como en (L12).

- En un camino se empieza por una hoja y se continúa por las hojas del resto. Hay como máximo una vecina aún activa y el coste de vecinos es a lo sumo $`n^{.1875+o(1)}`$.
- En cada ciclo se empieza por una arista **vecina** de la que tiene etiqueta oculta. Hay una vecina de cada tipo, con coste a lo sumo $`n^{.1875+.0595+o(1)}=n^{.247+o(1)}`$. Al retirar la arista actual queda un camino.

El peor coste de la sustitución es $`Z n^{-.256+.247+.0006+o(1)}`$. Las $`O(k)`$ sustituciones y la normalización dejan error $`O(n^{-.008})`$. En la ley final la cuadrícula tiene ley $`\sigma_E`$ y las etiquetas visibles son independientes de ella. Esto prueba la afirmación de variación total conjunta con $`V_0`$. Sustituir su marginal por la de $`\widehat\sigma_E`$ cuesta a lo sumo otro tanto por contracción. La identidad de la variación total a marginal común da (L10). También se puede multiplicar la prueba por una función de las filas, o de otro conjunto prefijado sin aristas internas. Esto por sí solo no da variación total conjunta de filas y etiquetas.

## 5. Multiplicidad

Bajo $`\sigma_E`$, para una columna $`j`$ con al menos una marca se estima la probabilidad de que alguno de sus huecos esté ocupado. En la media condicionada a las filas, llamar $`m_j`$ a la proporción admisible de columnas para las restricciones de la columna $`j`$ y $`m_X`$ a la de una columna sin huecos. Sea $`P`$ el producto de los factores de las demás columnas con huecos. Si hay $`h`$ columnas con huecos, $`h\le k`$, y al cerrar todos los huecos de la columna $`j`$ la media se convierte en $`Z'`$. Por Hölder como en (L8),

```math
 Z=\mathbf E P m_X^{N-h}m_j
 \le (Z')^{1-1/(N-h+1)}
       A_{N-2,N}^{1/(N-h+1)}.
```

Se han usado $`N`$ factores, cada uno con al menos $`N-2`$ restricciones. Así $`1-Z'/Z\le 2(-\log A_*)/(N(N-h+1))=O(w)`$. Para una marca concreta $`e`$, al sustituir las demás sin observar etiquetas se puede conservar la prueba $`U(t_e)`$ porque ninguna otra arista usa ambos extremos de $`e`$. Se obtiene

```math
 \Pr_{\widehat\sigma_E}\{d(t_e)\le D\}\ll D(w+n^{-.13}).
```

El argumento de Markov de la diagonal da la afirmación sobre $`D_n`$.

## 6. Primer fallo de este argumento

En un ciclo con todas las etiquetas visibles la primera sustitución que usa la suma de normas de ambas vecinas paga $`n^{.375+o(1)}`$, superior al ahorro $`n^{.256+o(1)}`$. La cuenta no prueba que exista dependencia grande, pero tampoco da la ley producto completa. En grado cuatro el primer vértice eliminado en un grafo regular puede tener tres vecinas por cada extremo de su arista. Ya no es válida la estimación de (L12) con una sola norma cuadrática de $`d`$ por extremo. Si se fijan las seis etiquetas y se acota cada intersección por el coste de una sola congruencia, el exponente tampoco permite la sustitución. Hace falta aprovechar cómo se correlacionan las etiquetas que comparten un vértice. No se ha deducido la limpieza de todas las sumas para grafos generales de grado dos, ni se ha excluido que una tabla auténtica realice estas configuraciones.
