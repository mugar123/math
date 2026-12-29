# Qué libres se pueden preservar al asignar los primos mayores que la mitad

29 de diciembre de 2026. **Prueba escrita de autor, A.** A partir de la pregunta de D sobre la retirada del último bloque. El resultado evita borrar posiciones libres del núcleo que ya tienen una etiqueta baja. Para un corte crítico se consigue esta condición exacta perdiendo $`o(1/\log n)`$ en el exponente. La existencia de coberturas críticas sigue abierta.

## 1. El problema con sitios protegidos

Sea $`S\subseteq[1,n]`$ el conjunto de libres de un núcleo que contiene una clase elegida por cada primo de $`(n^{.369},n/2]`$. Basta que contenga las dos familias de primos utilizadas en el apartado 2. Denotamos por $`\mathcal P=(n/2,n]\cap\mathbb P`$ la cola y por $`M=|\mathcal P|\sim n/(2\log n)`$ su tamaño.

Queremos cubrir puntos de $`A\subseteq S`$ con una clase por primo de la cola **sin tocar ningún punto de $`S\setminus A`$**. Sea $`\nu`$ el número máximo de pares disjuntos de puntos de $`A`$ con diferencias distintas en $`\mathcal P`$. Sin protección el máximo es

```math
 \min\{|A|,M+\nu\}.
```

En efecto, cada clase tiene a lo sumo dos puntos. Al asignar un solo testigo a cada punto cubierto, los testigos dobles forman un emparejamiento de ese tipo. A la inversa se fijan las $`\nu`$ parejas y se usan los primos restantes para puntos individuales. Es el problema de la [ronda 16, apartado 3](../../../erdos/688/RONDA_16.md).

**Proposición.** Con la protección, el máximo queda a distancia a lo sumo $`O(\sqrt n\log n)`$ de esa fórmula. Si $`R=M-\nu\gg n/\log n`$ la pérdida es a lo sumo $`O((\log n)^3)`$. Para una constante absoluta $`C_0`$ se pueden cubrir exactamente los puntos de $`A`$ dentro de $`S`$ si

```math
 |A|\le M+\nu-C_0\sqrt n\log n.
 \tag{A5}
```

Si $`R\gg n/\log n`$, basta margen $`C_1(\log n)^3`$ con $`C_1`$ dependiente de la constante implícita. También se puede cubrir exactamente cualquier $`A`$ de tamaño $`\le M-O((\log n)^3)`$ sin emplear parejas, entendiendo que se exige un margen suficientemente grande.

El paso de la estimación del máximo a cobertura exacta requiere tratar incluso una posición aislada. El apartado 4 incluye una demostración de la transferencia al exponente que evita la estimación de primos en progresiones del apartado 2.

## 2. El grafo de las clases que solo tocan un libre

Unimos $`t\in S`$ con $`q\in\mathcal P`$ si la clase de $`t`$ módulo $`q`$ toca a $`S`$ solo en $`t`$. Es posible además asignar a cualquier primo de la cola una clase que evite $`S`$ entero. Para $`q\gt3n/4`$ basta un punto ocupado del núcleo entre $`n/3`$ y $`2n/3`$, que es único en su clase dentro del intervalo. Para $`q\le3n/4`$ se imponen a $`x`$ y a $`x+q`$ dos clases del núcleo de primos distintos de $`(n^{.37},n^{.38}]`$. El producto de los módulos es menor que $`n-q`$ y el resto chino da $`x\in[1,n-q]`$.

**Ausencia de aristas.** Hay una constante absoluta $`C`$ tal que, si no hay aristas entre $`T\subseteq S`$ y $`B\subseteq\mathcal P`$, entonces

```math
 |T||B|\le K,\qquad K=Cn(\log n)^2.
 \tag{A6}
```

En efecto, al menos la mitad de $`T`$ está en una misma mitad del intervalo. Para la mitad izquierda todos los $`t+q`$ correspondientes deben pertenecer a $`S`$, y para la derecha todos los $`t-q`$. Sea $`d`$ el grado de las clases elegidas en $`(\sqrt n,2\sqrt n]\cap\mathbb P`$, con masa recíproca $`b\asymp1/\log n`$ por el teorema de los números primos. Entonces $`d(t\pm q)=0`$ en el rectángulo obtenido $`T'\times B`$. Al expandir las clases en caracteres y suprimir el término medio, las frecuencias distintas están separadas por $`1/(4n)`$ y cada coeficiente tiene módulo a lo sumo $`1/\sqrt n`$. Cauchy y la [gran criba aditiva, proposición 3.1 de Green y Harper](https://arxiv.org/pdf/1311.6176v1#page=8), una vez para cada conjunto, dan

```math
 b|T'||B|\le \frac{5n}{\sqrt n}\sqrt{|T'||B|}.
```

Esto prueba (A6). Solo se usa la anulación exacta del grado, de modo que no hay que descontar sitios múltiples.

**Grado mínimo.** Todo $`t\in S`$ tiene al menos $`c n/\log n`$ vecinos para alguna constante absoluta $`c\gt0`$. Si $`n/4\le t\le3n/4`$, bastan los primos mayores que $`.8n`$. Para $`t\lt n/4`$ usamos $`q\in(.55n,.70n]\cap\mathbb P`$ y buscamos que $`t+q`$ esté ocupado por alguna clase del núcleo de

```math
 J=(n^{.37},n^{.38}]\cap\mathbb P.
```

Para $`t\gt3n/4`$ usamos $`t-q`$. Las clases de $`q`$ que se piden módulo cada $`p\in J`$ son reducidas porque $`t`$ es libre. Sea $`D(q)`$ el número de aciertos con ese signo. Por [Bombieri–Vinogradov en la versión de primos, recogida en el apartado de dependencias del informe de los cuartos](../../../erdos/688/research/packets/cuarto/informe.md), con máximo sobre residuos y sobre extremos, y por Mertens,

```math
 \sum_{\substack{.55n\lt q\le .70n\\ q\in\mathbb P}} D(q)
 =\left(.15\log(.38/.37)+o(1)\right)n/\log n .
```

Se aplica el teorema en los módulos $`p`$ solos, de tamaño $`\le n^{.38}`$. Para pares distintos $`p,p'\in J`$, la clase común de $`q`$ es reducida módulo $`pp'\le n^{.76}`$. Por [Brun–Titchmarsh en la forma habitual](../../../erdos/688/research/packets/cribareal/informe.md), la cantidad de primos hasta $`n`$ en ella es a lo sumo

```math
 \frac{2n}{(p-1)(p'-1)\log(n/(pp'))}\ll\frac{n}{pp'\log n}.
```

La suma de los segundos momentos es $`O(n/\log n)`$ uniformemente en $`t`$. Cauchy da el grado requerido. No se presupone que los aciertos de $`J`$ estén distribuidos como ensayos independientes.


## 3. Emparejamiento y recuperación de los puntos excepcionales

Fijamos $`\nu`$ parejas. Sus clases no pueden tocar ningún punto adicional. Sea $`X`$ el conjunto de puntos restantes de $`A`$ y $`Q'`$ el de primos restantes. Tenemos

```math
 |Q'|=R,\qquad |X|=|A|-2\nu,\qquad
 \Delta=R-|X|=M+\nu-|A|.
```

En este apartado $`N(T)`$ designa los vecinos en $`Q'`$. Intentamos emparejar $`X`$ con esos primos según el grafo del apartado 2. Cualquier primo no usado puede asignarse sin tocar $`S`$.

**Pérdida respecto del máximo.** Si el emparejamiento máximo pierde $`d\gt0`$ aristas respecto de $`\min(|X|,R)`$, el teorema de Hall da $`T\subseteq X`$ con

```math
 d=|T|-|N(T)|-(|X|-R)_+ .
```

Por tanto $`|T|`$ y $`R-|N(T)|`$ son ambos al menos $`d`$, y su suma supera $`R`$. Por (A6) su producto es a lo sumo $`K`$. Luego $`d\le\min(\sqrt K,2K/R)`$. Para $`R=0`$ la pérdida es cero. Esto prueba las dos cotas sobre el máximo, usando solo (A6).

**Margen para cubrir todo.** Supongamos $`\Delta\ge8\sqrt K`$. Entonces para $`n`$ grande

```math
 \lambda=\lfloor3K/R\rfloor+1\le R/12,\qquad 2\lambda\le\Delta .
 \tag{A7}
```

Estas dos condiciones también se cumplen para $`R\gg n/\log n`$ si $`\Delta\ge C_1(\log n)^3`$ con $`C_1`$ suficientemente grande.

Entre todos los subconjuntos $`T_0`$ de **todo** $`S`$ de tamaño a lo sumo $`R/2`$ elegimos uno que maximice $`|T_0|-|N(T_0)|`$. El vacío es admisible. Así $`|N(T_0)|\le |T_0|`$ y por (A6),

```math
 |T_0|\le2K/R\lt\lambda .
```

Cualquier conjunto de hasta $`R-\lambda`$ puntos de $`S\setminus T_0`$ es emparejable con $`Q'`$. En efecto, para todo $`T\subseteq S\setminus T_0`$ con $`|T|\le R/2-|T_0|`$, la maximalidad frente a $`T\cup T_0`$ da $`|N(T)\setminus N(T_0)|\ge|T|`$. Para $`R/2-|T_0|\lt |T|\le R-\lambda`$ se tiene $`|T|\gt R/3`$ y (A6) implica $`|N(T)|\ge R-3K/R\ge |T|`$. Se aplica Hall.

Reasignamos a cada $`t\in X\cap T_0`$ un primo distinto, tomado de los que servían parejas sin extremos en $`T_0`$, y vecino de $`t`$ en el grafo original. Es posible porque de los $`\gg n/\log n`$ vecinos solo se excluyen a lo sumo $`\lambda`$ en $`Q'`$, otros $`\lambda`$ por las parejas con extremo en $`T_0`$ y otros $`\lambda`$ por las reasignaciones previas. En las dos aplicaciones $`\lambda=O(\sqrt K)=o(n/\log n)`$. Las parejas liberadas devuelven sus dos extremos a la lista pendiente. Esta lista queda fuera de $`T_0`$ y tiene tamaño

```math
 |X|+|X\cap T_0|\le R-\Delta+\lambda\le R-\lambda .
```

La completamos con $`Q'`$ como antes. Esto prueba (A5) y su variante. Solo hizo falta grado total mayor que $`3\lambda`$ para los puntos de $`X\cap T_0`$.

**Sin parejas.** Si se dispone de todos los primos, cualquier conjunto no vacío de tamaño a lo sumo $`c n/\log n`$ satisface Hall por el grado mínimo. Todo conjunto mayor tiene al menos $`M-K/(cn/\log n)`$ vecinos por (A6). Se sigue la última afirmación de la proposición.

**Aplicaciones a máscaras.** Para el soporte deseado $`Y`$ de los libres después de la cola, tomamos $`A=S\setminus Y`$. El mínimo número de desacuerdos es

```math
 |Y\setminus S|+(|A|-M-\nu)_+ + O(\sqrt n\log n)
```

con error no negativo, que se anula en el régimen de (A5). El mismo cálculo permite borrar cualquier conjunto prescrito, descontándolo de $`A`$ y de $`Y\setminus S`$, y recalculando $`\nu`$.

Otra consecuencia es que, revelado el núcleo, se pueden forzar a cero hasta $`M-C_2(\log n)^3`$ consultas lineales adaptativas sobre los libres finales en característica dos. Se sigue la rama de respuestas cero, se toma una base de las columnas indexadas por $`S`$ y se expresa la suma de todas ellas en esa base. Basta cubrir exactamente el subconjunto de índices usado en la expresión. Esta versión no admite lecturas adicionales de los primos de la cola. Respecto de la [reserva sublineal](informe.md), gasta hasta $`2M`$ unidades adicionales de exceso y permite muchas más consultas.

## 4. Coberturas completas con separación exacta entre la cola y los bajos

Sea $`c_n\to1/e`$ a lo largo de tamaños en los que hay una cobertura de $`[1,n]`$ al corte $`n^{c_n}`$. Dado $`\epsilon\gt0`$ fijo, bajamos el corte a $`e^{-\epsilon}n^{c_n}`$. Conservamos el núcleo de los primos en $`(n^{.369},n/2]`$ y todas las clases ya elegidas por debajo de él. Si $`P'`$ son ahora los primos desde el nuevo corte estricto hasta $`n^{.369}`$, se pueden elegir las clases nuevas y **reasignar solo la cola entre los primos antiguos** de modo que

```math
 Z(t)=1_S(t)1_{\{D_{P'}(t)\gt0\}}\quad(1\le t\le n).
 \tag{A8}
```

Aquí $`D_{P'}`$ es el número de aciertos de $`P'`$ y $`Z`$ la indicadora de libres de todos los primos mayores que $`n^{.369}`$, incluida la cola. En particular sigue siendo una cobertura completa. La pérdida de exponente es $`\epsilon/\log n`$ y por diagonalización puede tomarse $`o(1/\log n)`$. Esta conclusión conserva además cualquier término de segundo orden en la escala $`1/\log n`$.

**Prueba sin estimaciones de primos en progresiones.** Partimos la banda nueva en tres intervalos iguales en escala logarítmica. Por el teorema de los números primos, cada uno tiene masa recíproca

```math
 \frac{\epsilon/(3c_n)+o(1)}{\log n}.
```

Antes de usar estos primos, fijamos para cada hueco de la cobertura sin cola un único testigo de la cola que lo cubra. Cada primo de la cola tiene a lo sumo dos obligaciones.

Por (A6) hay $`O((\log n)^3)`$ puntos de $`S`$ con grado total en el grafo a lo sumo $`(\log n)^7`$. Si hubiera $`\lceil3K/M\rceil`$ de ellos, entre todos tendrían $`O((\log n)^{10})=o(M)`$ vecinos, contra (A6) aplicada a esos puntos y los primos restantes. Usamos sendos primos del primer intervalo nuevo para cubrir todos estos puntos y asignamos sus primos sobrantes arbitrariamente.

En los otros dos intervalos elegimos clases uniformes e independientes. Cada punto fijo tiene probabilidad $`\gg_\epsilon1/\log n`$ de quedar cubierto en cada intervalo, por el producto de las probabilidades de fallo. Pedimos que la primera obligación de un primo de la cola sea cubierta por el segundo intervalo y la segunda por el tercero, sin condición para obligaciones inexistentes. Para cada primo de la cola la probabilidad es al menos $`c_\epsilon/(\log n)^2`$ por independencia entre intervalos. Por promedio hay una elección que deja libres de obligaciones al menos $`\gg_\epsilon n/(\log n)^3`$ primos de la cola. No se necesita independencia entre estos primos.

Sea ahora $`A'=S\cap\{D_{P'}=0\}`$ y sea $`\nu'`$ su máximo de parejas. Los testigos iniciales aún válidos cubren $`A'`$ usando como mucho $`M-\Omega_\epsilon(n/(\log n)^3)`$ primos, y sus testigos dobles forman parejas admisibles. En particular

```math
 R'=M-\nu'\ge\Delta'=M+\nu'-|A'|\gg_\epsilon n/(\log n)^3 .
```

La primera desigualdad usa $`2\nu'\le|A'|`$. Con este margen se cumplen (A7) y $`\lambda=O_\epsilon((\log n)^5)`$. Todos los puntos de $`A'`$ tienen grado total mayor que $`(\log n)^7`$ por la preparación con el primer intervalo. Así, la demostración del apartado 3 cubre exactamente $`A'`$ dentro de $`S`$ sin recurrir al lema de grado mínimo. Esto prueba (A8).

**Qué se paga por retirar la cola.** Para el prefijo original, si $`A`$ son sus huecos, el déficit exacto sin protección es $`(|A|-M-\nu)_+`$. Encontrar prefijos al corte $`c_n\to1/e`$ con ese déficit $`o(n/\log n)`$ a lo largo de una sucesión equivaldría a la igualdad del límite superior con $`1/e`$, por [la transferencia de B-119](../../../erdos/688/RONDA_16.md) aplicada a todo exponente fijo menor y a descensos fijos arbitrariamente pequeños. En cambio, al retirar toda la cola se pueden perder hasta $`2M\sim n/\log n`$ sitios. Al corte exacto $`1/e`$, [B-222](../../../erdos/688/research/packets/paresfinales/alcance.md) exige antes de la cola más de $`.53728\,n/\log n`$ huecos. La posibilidad de pagar $`M-O((\log n)^3)`$ sitios individuales protegidos no basta entonces.

La separación (A8) elimina los contactos de la cola con los bajos en $`S`$. No garantiza que los bajos eviten los sitios ya ocupados por el núcleo ni que no se solapen entre sí. Por tanto no produce una máscara de paridad exacta ni una mejora de la constante principal.
