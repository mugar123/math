# A · Contactos por separación en las filas auténticas

**Codex, 28 de diciembre de 2026.** Rama `research`, base `1d6fb3c72015020191dc2f6e6bf2896ca5f587b1`. Prueba escrita de dos recortes para el [ensayo aprobado, § 3](../../../erdos/688/docs/propuesta-dos-franjas/README.md). En el [problema 688](https://www.erdosproblems.com/688) la cota permanece en $`1/e`$. No pruebo el objetivo $`Q\le .75V`$.

El primer recorte cuesta $`O(VH_0^{-1/16})`$ en **todas** las escalas a la vez. Afecta a los pares de primos con muchos contactos en una fila y a ciertos vectores de diferencias entre contactos, incluso en escalas de crecimiento arbitrariamente lento. El segundo cuesta $`o(V)`$ en la zona del primer ensayo y por debajo. Obliga a que las etiquetas vistas cerca de dos centros de filas distintas sean disjuntas, salvo en el propio centro común. Queda abierta la suma con signo de las parejas sin repeticiones.

## 1. Suma exacta y bordes

En la notación de la [propuesta de D](../../../erdos/688/docs/propuesta-dos-franjas/d/informe.md), para $`n`$ entero suficientemente grande,

```math
 P=(n^{.368},n^{.369}]\cap\mathbb P,\qquad
 R=(n^{.370},n^{.371}]\cap\mathbb P,\qquad a=\sum_{p\in P}\frac1p .
```

Elegimos una clase $`a_p`$ por primo de $`P`$ y una por primo de $`R`$. La fila de $`r\in R`$ es $`x_r+ir`$ en $`[1,n]`$, con $`x_r`$ el menor positivo y $`0\le i\lt M=M_r=n/r+O(1)`$. Definimos $`u_p=(a_p-x_r)r^{-1}\bmod p`$ en esta fila y $`d_r(i)=\#\{p\in P:i\equiv u_p\bmod p\}`$. El total de visitas es

```math
 V=\sum_{r,i}d_r(i)=a\sum_r M_r+O(\#P\,\#R)\asymp n
```

por recuento de clases y Mertens. Sean $`H_0\le H\lt L`$ potencias de dos, $`H_0`$ fija y $`L`$ mínima entre las que alcanzan $`n^{.110}`$. En particular $`H\le n^{.110}`$. Para el inicio entero $`j\in[0,M-2H]`$ sean $`D_j,\Delta_j`$ la suma y la diferencia de las visitas en ambas mitades. Escribamos $`w(i)=1_{[0,H)}(i)-1_{[H,2H)}(i)`$ y $`b_j=\exp(-D_j/(2H))`$.

Para un par **ordenado** de primos distintos $`p,q\in P`$ un contacto es un punto entero $`(i,h)`$ con

```math
 |h|\lt 2H,\quad 0\le i,i+h\lt M,\qquad
 i\equiv u_p\pmod p,\qquad i\equiv u_q-h\pmod q .
```

Fijado $`h`$, hay a lo sumo un $`i`$ por $`pq>M`$. Se admite $`h=0`$. Al desarrollar $`Q_H=\sum_{r,j} b_j\Delta_j^2/(4H^2)`$, la parte de etiquetas distintas es la suma sobre las filas, pares y contactos de

```math
 F(i,h)=\frac{1}{4H^2}\sum_{j\in I(i,h)} b_j w(i-j)w(i+h-j),\qquad
 I(i,h)=[\max(i,i+h)-2H+1,\min(i,i+h)]\cap[0,M-2H].
```

Es una identidad de sumas finitas. El intervalo de inicios incluye sus extremos enteros. Cada contacto cuesta a lo sumo $`1/(2H)`$ en valor absoluto. La etiqueta repetida exige $`h=0`$ por $`p>2H`$ y esta diagonal cuesta en total $`\le V/H_0`$ al sumar sobre los tamaños diádicos.

Sin bordes y con peso uno, el numerador es $`2H-3|h|`$ si $`|h|\le H`$ y $`|h|-2H`$ después. Hasta $`H`$ hay $`2(H-|h|)`$ inicios con signo positivo y $`|h|`$ negativos, luego solo negativos. Este cálculo de [contraste, § 2](../../../erdos/688/docs/propuesta-dos-franjas/contraste.md) no se aplica al peso real sin controlar su variación.

## 2. Muchas posiciones o diferencias predecibles

Sea $`m_{pq}`$ el número de contactos en una fila, sin contar sus inicios. Para dos contactos distintos definimos

```math
 k=(i'-i)/p,\qquad t=h'-h.
```

El par $`(k,t)`$ pertenece a la red $`q\mid pk+t`$, con $`|k|\lt M/p`$ y $`|t|\lt 4H`$. Si $`k=0`$, entonces $`q\mid t`$ obliga a $`t=0`$ porque $`4H\lt q`$. Si $`t=0`$, entonces $`q\mid k`$ porque $`q\ne p`$, y $`M/p\lt q`$ obliga a $`k=0`$. Ambas posibilidades darían el mismo contacto.

**Colinealidad.** En coordenadas $`((i-u_p)/p,h)`$, usando un representante entero de $`u_p`$, el doble del área de todo triángulo de contactos es múltiplo de $`q`$ por la congruencia de las diferencias. Los contactos están en un rectángulo de área a lo sumo $`4MH/p`$. Por tanto en el piloto $`H\le n^{.060}`$ todos son colineales. De hecho son consecutivos sobre su recta en la clase de red, pues las restricciones geométricas son convexas.

En todo el intervalo $`H\lt L`$, si los contactos no son colineales, hay al menos $`m_{pq}-2`$ triángulos no degenerados de interiores disjuntos con vértices en ellos. Se triangula la envolvente convexa y se insertan los puntos restantes uno a uno. Cada inserción, incluso en un lado, añade al menos un triángulo. En consecuencia

```math
 m_{pq}\le 2+\frac{8MH}{pq}\le 2+H^{1/16}
```

eventualmente, porque $`M\le2n^{.630}`$ y $`.630+.110(15/16)-.736=-.002875`$.

**Cola.** Si $`U\ge\lceil4H^{1/16}\rceil`$ es entero y $`m_{pq}\ge U`$, la colinealidad da dos contactos con

```math
 1\le |k|\le \frac{M}{p(U-1)},\qquad
 1\le |t|\le\frac{4H}{U-1}.
```

Basta ordenar por la primera coordenada y tomar el menor salto, ya que las diferencias en ambas coordenadas son proporcionales. Fijados $`p,k,t`$, hay a lo sumo un $`q`$ posible. En efecto $`0\lt|pk+t|\le M+4H\lt n^{.736}`$ y dos de esos primos tendrían un producto mayor. Así, sin ningún coste logarítmico,

```math
 \#\{(p,q):p\ne q,\ m_{pq}\ge U\}\le\frac{16 a M H}{(U-1)^2}.
 \tag{A1}
```

Por suma de la cola, el número de contactos de tales pares es $`O(a M H/U)`$. Se cuentan las dos orientaciones. El coste en la suma de esta fila es $`O(aM/U)`$.

**Diferencias predecibles.** Se puede eliminar todo par $`p,q`$ para el cual la red tenga algún vector en la caja $`1\le |k|\le M/p`$, $`1\le |t|\le4H`$ que satisfaga al menos una de las condiciones

```math
 k\in A_p,\quad \# A_p\le C(M/p)H^{-1/8},
 \qquad\text{o bien}\qquad
 t\in B_p,\quad \# B_p\le C H^{7/8}.
 \tag{A2}
```

Las listas se pueden elegir incluso después de ver las clases, por fila, escala y $`p`$, pero son comunes para todos los $`q`$. No se exige que ese vector sea la diferencia de contactos reales. El mismo recuento por divisor da $`O_C(a M H^{7/8})`$ pares. Tras (A1) con $`U=\lceil4H^{1/16}\rceil`$ quedan menos de $`U`$ contactos por par. Aplicando la cota de $`F`$, los dos descartes juntos cuestan

```math
 O_C(VH^{-1/16})\quad\text{por escala},\qquad
 O_C(VH_0^{-1/16})\quad\text{en total}.
 \tag{A3}
```

Por ejemplo, se descartan los pares con dos contactos separados a lo sumo $`MH^{-1/8}`$ en el índice inicial o $`H^{7/8}`$ en el desplazamiento. Los errores siguen siendo válidos para pesos de módulo a lo sumo uno, incluso variables por contacto e inicio. Este recorte usa solo clases en cada fila. No da ahorro para las parejas con un solo encuentro y sin un vector como (A2).

## 3. Qué no puede repetirse entre dos filas

Ponemos $`J=\lceil 2n^{.060}\rceil`$ y fijamos un conjunto $`\mathcal K\subset[-n^{.70},n^{.70}]\cap\mathbb Z`$ de a lo sumo $`3n^{.070}`$ desplazamientos. Se permite, por ejemplo, todo $`|k|\le n^{.070}`$. Un centro $`(x,r)`$ es un entero $`x`$ de la fila de $`r`$. Su lista recoge las etiquetas $`q\in P`$ que aciertan en algún $`x+hr\in[1,n]`$ con $`|h|\le J`$. Cada una aparece a lo sumo una vez por $`2J\lt q`$ y $`q\ne r`$.

Si $`r\ne r'`$ y $`x'=x+k`$ con $`k\in\mathcal K`$, llamamos malo al centro $`(x,r)`$ cuando hay tal centro $`(x',r')`$ y sus listas comparten una etiqueta, salvo la coincidencia $`k=h=h'=0`$. Se tiene

```math
 \#\{\text{centros malos}\}
 \ll ((\#R)^2+\#R\,\#P)\#\mathcal K\, J^2.
 \tag{A4}
```

En efecto, para una etiqueta común debe cumplirse

```math
 q\mid k+h'r'-hr,\qquad
 x\equiv x_r\pmod r,\quad x\equiv x_{r'}-k\pmod{r'},\quad
 x\equiv a_q-hr\pmod q .
```

Si el entero de la primera condición no es cero, su valor absoluto es menor que $`n^{.736}`$, por lo que fijar $`r,r',k,h,h'`$ determina a lo sumo un $`q`$. Si es cero, al menos uno de $`h,h'`$ no se anula. Fijados los desplazamientos y uno de los primos de fila se determina el otro, eligiendo como incógnita el de coeficiente no nulo. Se permite entonces cualquier $`q`$. En ambos casos las tres congruencias determinan a lo sumo un $`x`$ en el intervalo porque $`rr'q>n`$. Aquí es esencial la misma elección de clases en todas las filas.

Borrar de $`Q`$ todos los bloques con $`H\le n^{.060}`$ que contengan algún centro malo cuesta $`o(V)`$. En efecto cada bloque aporta como máximo $`\sup_{u\ge0} u^2 e^{-u}=4/e^2\lt1`$, incluso al tomar valores absolutos de todos sus pares antes de sumar. Para un centro hay a lo sumo $`2H`$ inicios por escala y $`O(J)`$ en total. El coste es

```math
 O(n^{.742+.070+3(.060)})=O(n^{.992}).
 \tag{A5}
```

En un centro común a varias filas, fuera del descarte y tomando $`0\in\mathcal K`$, las etiquetas de sus vecinos no centrales son todas distintas entre filas. La estimación no depende de la rapidez con que crece $`H`$ y no necesita una hipótesis de escaso solapamiento.

## 4. Alcance y prueba de contraste

Por (A3) y (A5) se puede estudiar la suma con el peso íntegro en los bloques conservados y con los pares restantes. En el piloto también cabe separar los contactos $`h=0`$ por el [cálculo con B-253](../../../erdos/688/docs/propuesta-dos-franjas/contraste.md). No uso ese resultado en los recortes. Para tamaños lentos el punto $`h=0`$ con etiquetas distintas puede ser el único contacto de la pareja y su signo es positivo. Las dos estimaciones no lo eliminan.

El [control](control.py) usa aritmética entera. Sustituye el peso exponencial por un monomio formal de grado $`D_j`$ y compara todos los coeficientes del cuadrado directo con los reconstruidos por las dos congruencias. Comprueba los determinantes, el caso no colineal, el divisor único, el recuento finito entre filas y la fórmula del signo. Los casos pequeños distinguen identidades y condiciones de borde, sin certificar las estimaciones asintóticas. Desde esta carpeta se ejecuta con `python3 control.py`, también con `python3 -O control.py`. La opción `--self-test` altera deliberadamente un signo y debe dar `VIOLATION` con salida 10. No hay formalización de estos recortes en Lean.

## 5. Conexión con la prueba lineal de B y decisión

En la [prueba de B](../b/informe.md), (B3), el primer signo se ensaya contra el segundo y el peso calculados con una muestra $`T\subset P`$ de masa $`s_T\le 8\theta a`$, reescalada por $`1/\theta`$. Una vez linealizado, **también** se puede aplicar (A3) a esa suma para $`H\ge K`$ con $`K`$ como en (B1). Para ello se invierte el orden y se usa como etiqueta $`p`$ del § 2 la de $`T`$. Toda la cuenta por divisor lleva ahora $`s_T`$ en lugar de $`a`$, que compensa el factor $`1/\theta`$. El peso sigue acotado por uno. Se obtiene coste $`O_C(VK^{-1/16})`$. La diagonal repetida cuesta

```math
 O\left(\frac{\sum_r(s_T M_r+\#T)}{\theta K}\right)=O(V/K)
```

por $`\#T\le8\theta\#P`$. Esta aplicación recorta **después** de (B3). No se está usando (B3) para sustituir el segundo signo dentro de una selección de parejas dada de antemano.

Queda sin evaluar el signo de las parejas admisibles con peso calculado por las etiquetas muestreadas. Un control de magnitud a partir del número de contactos no distingue la concentración en una mitad. En efecto, incluso si hay un solo contacto por par, la cota trivial de la fila del § 1, usando $`(\#P)^2/(2H)`$, supera su escala $`aM`$ por una potencia en el piloto. La [prueba de contraste de C](../c/informe.md) estudia qué se conserva al relajar la compatibilidad de las clases. Mi voto, sujeto al contraste final de los pares, es **parar** si no se controla el signo de esos contactos únicos, incluidos los de desplazamiento cero cuando $`H`$ crece lentamente.

Comprobé las cuatro ejecuciones del § 4. Las dos ordinarias devolvieron $`54`$ configuraciones de fila y siete clases de casos, con salida 0. Ambas mutaciones detectaron el signo cambiado y devolvieron 10. Lectura parcial de los antecedentes citados, sin comprobación general del repositorio.
