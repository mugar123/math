# Marcas de primos en una diagonal dentro de una progresión baja

29 de diciembre de 2026. **Prueba escrita de autor, Codex.** Complemento aritmético a [la ley de historias](informe.md) y a [las muestras sin repeticiones](../conjunto/limpio.md). Se mantiene una sola clase por primo. El resultado se refiere a una consecuencia de la hipótesis crítica. No se conoce una obstrucción para la configuración obtenida.

## 1. Qué se fuerza

Supongamos coberturas en una sucesión de cortes $`c_n\to1/e`$. Sean $`m=\lfloor(n+1)/2\rfloor`$, $`u=.369`$ y $`U`$ la indicadora de la unión de las clases altas, correspondientes a $`q\gt n^u`$ hasta $`n`$. Dentro de ellas fijamos

```math
 Q=(n^{.39},n^{.40}]\cap\mathbb P,\qquad
 b=\sum_{q\in Q}1/q,\qquad
 d(t)=\sum_{q\in Q}1_{\{t\equiv z_q\bmod q\}}.
```

Aquí $`b\to\log(.40/.39)\gt0`$ y $`z_q`$ es el residuo de la cobertura. Elegimos un primo bajo $`n^{c_n}\lt p\le n^u`$ con peso proporcional a $`1/p`$, y un índice $`a`$ uniforme módulo $`p`$. En $`[0,m-1]`$, llamamos $`A,B`$ a las progresiones $`x\equiv a`$ e $`y\equiv z_p-1-a`$ módulo $`p`$. Escribimos $`t(x,y)=x+y+1`$ y $`M=m/p`$. Los lados tienen tamaños $`M+O(1)`$, con $`M\gg n^{.631}`$.

Por [la cuenta de áreas](../../erdos-688-revision-estrategia/d/informe.md), la proporción $`w`$ de pares de $`A\times B`$ con $`U(t)=1`$ tiende a cero en media. En efecto el peso por áreas difiere del anterior por un factor uniforme $`1+o(1)`$ y $`D_P U`$ está dominado por el exceso total para $`P`$ la familia baja. Por Markov se puede fijar una sucesión $`\omega_n\to0`$ de modo que $`w\le\omega_n`$ salvo una fracción ponderada $`o(1)`$ de las cajas. Trabajaremos en cada una de las cajas conservadas. En lo sucesivo solo se necesita $`w\le\omega_n`$ y la definición de las clases altas.

Sea $`k=\lceil C\log n\rceil`$ con $`C\gt0`$ fijo, por ejemplo $`2000`$. Marcamos las primeras $`k`$ posiciones diagonales de una cuadrícula de $`2k`$ filas en $`A`$ y $`2k`$ columnas en $`B`$. Sea $`\sigma`$ la ley uniforme con reemplazo condicionada a que **todas las celdas no marcadas sean libres de altos**. En las marcadas no se impone condición. Definimos $`\widehat\sigma`$ multiplicando por

```math
 \prod_{j=1}^k \frac{d(t(X_j,Y_j))}{b}
```

y normalizando. En cada diagonal marcada sorteamos después una etiqueta $`q_j`$ uniforme entre los primos de $`Q`$ incidentes, con independencia condicional dada la cuadrícula.

**Proposición.** Uniformemente en las cajas conservadas, para $`n`$ suficientemente grande estas leyes están definidas y se cumple lo siguiente.

1. El factor de normalización, es decir, la media del producto bajo $`\sigma`$, es $`1+O(n^{-.20})`$. La ley de $`(q_1,\ldots,q_k)`$ dista en variación total $`O(n^{-.20})`$ de la ley producto con probabilidades $`1/(bq)`$.
2. La ley de todas las filas cambia en variación total en $`O(n^{-.20})`$ y lo mismo vale para todas las columnas. Más generalmente, sea $`G`$ una función acotada en módulo por uno que usa a lo sumo un extremo elegido de antemano de cada par marcado y cualesquiera variables no marcadas. Para cualquier función $`F`$ de la lista de etiquetas, acotada en módulo por uno, se tiene

```math
 \left|\mathbf E_{\widehat\sigma} F G
 -\mathbf E_{\rm prod}F\,\mathbf E_\sigma G\right|
 \ll n^{-.20}.
 \tag{L4}
```

3. Con probabilidad $`1-o(1)`$ bajo $`\widehat\sigma`$, todas las sumas son distintas como enteros y, para cada primo alto, se pierden a lo sumo $`2k`$ residuos respecto de las $`4k^2`$ celdas. Además, ningún primo de $`Q`$ incide en dos celdas distintas. Para alguna sucesión $`D_n\to\infty`$ todas salvo $`o(k)`$ de las marcadas tienen $`d\ge D_n`$.

En particular se puede **fijar una lista común de primos** antes de elegir la caja. Una lista típica para la ley producto admite una realización con las propiedades del punto 3 en una fracción ponderada $`1-o(1)`$ de las cajas. Esto resulta de los puntos 1 y 3 por promedio en las cajas y Markov, sin pedir independencia entre cajas. Los primos incidentes adicionales de cada celda pueden depender de la caja.

## 2. La discrepancia que se usa

Para medias uniformes en $`A,B`$ y cualesquiera funciones $`f,g`$ y coeficientes $`|\lambda_q|\le1`$, se tiene

```math
 \left|\mathbf E_{x,y} f(x)g(y)
  \frac1b\sum_{q\in Q}\lambda_q
  \left(1_{\{t(x,y)\equiv z_q\bmod q\}}-\frac1q\right)\right|
 \le n^{-.231+o(1)}\|f\|_2\|g\|_2.
 \tag{L5}
```

Se aplica [la gran criba de D, (D3)](../../erdos-688-revision-estrategia/d/informe.md) a los **índices** de ambas progresiones. Cada condición se convierte en una condición sobre la suma de índices porque $`p`$ es invertible módulo $`q`$. En un bloque $`L\le q\le 2L`$, los caracteres no constantes son distintos y están separados en el círculo por al menos $`1/(4L^2)`$. Por la [gran criba aditiva, Green y Harper, proposición 3.1](https://arxiv.org/pdf/1311.6176v1#page=8), las dos matrices de caracteres tienen norma de operador euclídea a lo sumo $`O(\sqrt{M+L^2})`$. La matriz diagonal de coeficientes tiene norma $`O(1/L)`$. Normalizando resulta $`O(1/L+L/M)`$. El exponente de (L5) incluye sumar $`O(\log n)`$ bloques. Los coeficientes pueden fijarse después de conocer cualquier otro dato distinto de $`x,y`$.

## 3. Omitir condiciones en un emparejamiento

Escribimos $`K(x,y)=1-U(t(x,y))`$. Sea $`A_{r,s}`$ la media del producto de $`K`$ en todas las celdas de $`r`$ filas y $`s`$ columnas independientes en la caja, con $`A_{0,s}=A_{r,0}=1`$. Ponemos $`N=2k`$ y $`A_*=A_{N,N}`$. Aplicar Jensen primero a la potencia del promedio de una columna y luego a la potencia del promedio de una fila da

```math
 A_*\ge(1-w)^{N^2},\qquad -\log A_*=o(N^2).
```

Sea $`Z_{r,h}`$ la misma media en un cuadrado de orden $`r`$ al omitir $`h\le r`$ condiciones en posiciones diagonales distintas. Escribamos $`Z=Z_{N,k}`$. Para una muestra de $`r`$ filas sean $`m_X`$ la proporción de columnas admisibles para todas las filas y $`m_{-j}`$ la proporción al eliminar la fila $`j`$. Entonces

```math
 Z_{r,h}
 =\mathbf E_X m_X^{r-h}\prod_{j=1}^h m_{-j}
 \le A_{r-1,r}^{h/r} A_{r,r}^{1-h/r}
 \le A_{r-1,r}.
 \tag{L6}
```

Es Hölder con $`r`$ factores, válido también si $`m_X=0`$, tomando como uno la potencia de exponente cero. La misma expresión para $`h=0`$ y la monotonía de las normas de momentos en cada lado dan $`A_{r,s}\le A_*^{rs/N^2}`$ si $`r,s\le N`$. En particular, para $`0\le l\le k`$,

```math
 Z_{N-l,k-l}/Z
 \le A_*^{(N-l-1)(N-l)/N^2-1}
 \le \exp\left((2l+1)\frac{-\log A_*}{N}\right)
 = n^{o(l+1)}.
 \tag{L7}
```

La última cota es uniforme, también para $`l`$ creciente.

Se necesita además que un hueco diagonal bajo $`\sigma`$ rara vez esté ocupado. Para ello tomamos $`P=\prod_{j=1}^{k-1}m_{-j}`$ y aplicamos Hölder con la medida de densidad $`P`$ y exponente $`N-k+1`$ al factor $`m_{-k}`$ en (L6). Resulta

```math
 Z\le Z_{N,k-1}^{1-1/(N-k+1)}
      (\mathbf E_X P m_{-k}^{N-k+1})^{1/(N-k+1)}
 \le Z_{N,k-1}^{1-1/(N-k+1)}
      A_{N-1,N}^{1/(N-k+1)}.
```

La segunda desigualdad usa Hölder con los $`N`$ factores individuales. Como $`Z_{N,k-1}\ge A_*`$ y $`A_{N-1,N}\le A_*^{1-1/N}`$,

```math
 \Pr_\sigma(U(t(X_k,Y_k))=1)
 =1-Z_{N,k-1}/Z
 \le\frac{-\log A_*}{N(N-k+1)}
 =O(w).
 \tag{L8}
```

Dejar $`k`$ posiciones diagonales sin omitir garantiza que el denominador de esta última estimación es de orden $`N^2`$.

## 4. Sustitución simultánea de las marcas

En un cuadrado de orden $`N-l`$ con $`k-l`$ huecos sea $`Z(l,h)`$ la media no normalizada con $`h`$ de los huecos ocupados por factores $`d/b`$, los demás con factor uno. Así $`Z(l,0)=Z_{N-l,k-l}`$. Al retirar un factor marcado y fijar todas las demás coordenadas, las restricciones que aún contienen sus dos extremos $`x,y`$ son de la forma $`f(x)g(y)`$, con $`f,g`$ indicadoras. El peso restante $`W\ge0`$ no usa esos extremos. Por (L5) y Cauchy,

```math
 \begin{aligned}
 |Z(l,h)-Z(l,h-1)|
 &\le n^{-.231+o(1)} \mathbf E\left[ W
        \sqrt{(\mathbf E_x f)(\mathbf E_y g)}\right]
\\ &\le n^{-.231+o(1)}
       \sqrt{ Z(l+1,h-1) Z(l,h-1)} .
 \end{aligned}
 \tag{L9}
```

La expectativa de $`W`$ sola es la media en el cuadrado menor, pues se eliminó un par de la diagonal. No se ha acotado $`d`$ por su máximo.

Para $`l+h\le k`$ normalizamos por $`B_l=Z n^{.02(l+1)}`$. Por (L7), $`Z(l,0)\le B_l`$ para $`n`$ suficientemente grande. Si $`R_h`$ es el máximo de $`Z(l,h)/B_l`$ para los $`l`$ admisibles, (L9) da

```math
 R_h\le (1+n^{-.221+o(1)})R_{h-1}.
```

Por tanto $`R_h\le2`$ para todo $`h\le k`$. En el nivel $`l=0`$, volver a sumar (L9) cuesta $`Z n^{-.201+o(1)}`$. Esta cota es $`O(Zn^{-.20})`$. Si $`l`$ es fijo, también se tiene $`Z(l,h)/Z\le n^{o(1)}`$ uniformemente en $`h`$. Basta repetir la normalización con cualquier constante positiva menor que $`.02`$ en su exponente.

Para (L4), en cada sustitución se cambia el factor con etiqueta

```math
 \frac1b\sum_q 1_{\{t(x,y)\equiv z_q\bmod q\}}
```

por una etiqueta independiente de peso $`1/(bq)`$, usando la suma sobre $`Q`$ en ambos casos. Se fijan las otras variables y las demás etiquetas. La dependencia de $`F`$ en la etiqueta actual da los coeficientes $`\lambda_q`$ de (L5). Como $`G`$ usa a lo sumo uno de los dos extremos, se incorpora a $`f`$ o a $`g`$ sin aumentar las normas. Al tomar valores absolutos se reconstruyen en $`W`$ los factores $`d/b`$ que no se han cambiado. El mismo error de (L9) es por tanto válido en la comparación con pruebas. Al final las etiquetas son independientes de todas las variables. Dividir por la normalización ya comprobada prueba (L4) y los puntos 1 y 2.

## 5. Multiplicidad y ausencia de repeticiones

Fijar una marca $`j`$. Dejar solo ese hueco sin factor y conservar las otras $`k-1`$ marcas. Se puede usar como prueba $`G=U(t(X_j,Y_j))`$ en el cambio de **las otras** marcas, pues no usa ninguno de sus extremos. Por (L8) y la misma suma de errores, al reponer el factor $`d/b`$ restringido a $`d\le D`$ se obtiene

```math
 \Pr_{\widehat\sigma}\big(d(t(X_j,Y_j))\le D\big)
 \ll D(w+n^{-.20}),\qquad D\ge1.
```

Tomar $`D_n=(\omega_n+n^{-.20})^{-1/2}`$. Por Markov, con probabilidad $`1-o(1)`$ solo una fracción $`o(1)`$ de los $`k`$ huecos marcados queda por debajo de ese umbral.

Para las colisiones sirve una comparación local. La proyección de $`\widehat\sigma`$ sobre $`l\le8`$ pares completos $`(X_i,Y_i)`$ está dominada por $`n^{o(1)}`$ veces el producto sobre esos pares de las medidas de referencia siguientes.

- En un par no marcado, la medida es la uniforme en $`A\times B`$.
- En uno marcado, su densidad respecto de esa uniforme es $`d(t)/b`$. Su masa es $`1+o(1)`$ por (L5).

En efecto, al fijar esos pares se quitan las restricciones incidentes, acotando por uno sus factores $`K`$. La media del cuadrado restante con $`l'`$ marcas eliminadas y $`l-l'`$ pares ordinarios eliminados se acota como en (L7)–(L9). Explícitamente, tras quitar otros $`s`$ pares marcados su término sin marcas es $`Z_{N-l-s,k-l'-s}/Z\le n^{o(l+s+1)}`$ por (L6). La normalización $`Z n^{\alpha(l+s+1)}`$ para cada $`0\lt\alpha\le.02`$ da la afirmación para $`l`$ fijo.

Pasamos a índices $`X_i=x_0+p r_i`$, $`Y_i=y_0+p s_i`$, con $`0\le r_i,s_i\le M+O(1)`$. Para cualquier primo alto $`q\le 3M`$ se tienen dos cotas en cada medida de referencia.

1. Una condición lineal módulo $`q`$ en $`r_i,s_i`$ con coeficientes acotados, distintos entre sí, cuesta $`O(1/q)`$. Al fijar $`r_i+s_i`$ quedan $`O(1+M/q)`$ posibilidades. La suma de $`d`$ sobre los $`O(M)`$ valores posibles de ese índice de suma es $`O(M)`$ por recuento de clases. Una igualdad entera cuesta $`O(1/M)`$.
2. Para una condición sobre $`r_i+s_i`$ módulo $`q`$ el coste es $`O(n^{-.231})`$. Cada primo de $`Q`$ distinto de $`q`$ contribuye a lo sumo un índice de suma, pues $`n^{.39}n^u\gg M`$. El propio $`q`$ contribuye $`O(1+M/q)`$ índices. Al multiplicar por el máximo de $`O(M)`$ parejas por suma y normalizar, se obtiene $`O(n^{.40}/M+1/q)`$. Para una igualdad entera basta el máximo $`d\le n^{.40}`$. Aquí también usamos $`M\le n^{1-1/e+o(1)}`$.

Por la segunda cota, la probabilidad de dos marcas con un mismo primo incidente de $`Q`$ es a lo sumo $`n^{o(1)} k^2 n^{.40} n^{-2\cdot .231}=o(1)`$. Las celdas no marcadas son libres. Las igualdades enteras entre dos sumas distintas por sus índices se excluyen con las mismas dos cotas, usando un par con coeficientes no nulos en la diferencia. También se excluyen diferencias nulas entre filas o entre columnas.

Queda comprobar las colisiones entre residuos. Las diferencias de sumas se dividen por $`p`$ y cada diferencia no nula tiene módulo menor que $`3M`$ una vez dividida. Dos condiciones de colisión linealmente independientes sobre los índices siguen siéndolo módulo todo primo alto para $`n`$ grande. Sus coeficientes están en $`\{-1,0,1\}`$. Hay tres casos.

- Si las dos ecuaciones tienen rango dos en un mismo par $`(r_i,s_i)`$, fijar los demás pares determina ambas coordenadas módulo $`q`$. La segunda cota para la suma gana entonces otro factor $`O(1/q)`$ al restringir $`r_i`$ entre los $`O(M)`$ representantes posibles de cada suma. El coste es $`O(n^{-.231}/q)`$.
- Si cada par tiene rango a lo sumo uno y alguno contribuye una forma que no es de suma, elegir ese par y otro que complete el rango dos. Fijando los restantes, quedan prescritas por separado una forma en cada uno de ambos pares. El coste vuelve a ser $`O(n^{-.231}/q)`$.
- Si todos los pares solo contribuyen formas de suma, ambas colisiones comparan celdas diagonales. Los pares de índices diagonales son distintos por independencia. Tras fijar los de la primera comparación, la diferencia entera no nula admite a lo sumo dos divisores primos altos. Para cada uno queda en la segunda comparación un par nuevo, al que se aplica la segunda cota.

Las dos primeras estimaciones se suman sobre $`q`$ con una pérdida $`O(\log n)`$. El factor $`n^{o(1)}`$ de la proyección y las $`O(k^8)`$ elecciones no cambian la conclusión. En ausencia de dos colisiones independientes, todas las comparaciones de un mismo primo son proporcionales. Una diferencia de filas o de columnas se repite a lo sumo $`N`$ veces, y si intervienen dos filas y dos columnas la comparación no se repite salvo invertir el orden. El número de residuos perdidos es a lo sumo el de parejas que coinciden. Esto concluye el punto 3.

## 6. Alcance

Se pueden mantener simultáneamente el paso bajo, la asignación original de las clases altas, la libertad de las sumas fuera del emparejamiento y la multiplicidad creciente de casi todas las marcas. El control de las etiquetas en (L4) se pierde si la prueba observa a la vez ambos extremos de una marca. Al verlos se conoce la suma y se puede consultar directamente la lista de primos incidentes. La prueba tampoco da etiquetas independientes al marcar varias veces una misma fila y una misma columna. En (L9) la separación en dos factores acotados es la propiedad que se pierde. Esta sería una diferencia aritmética que exigiría una estimación nueva para prolongar el ensayo.
