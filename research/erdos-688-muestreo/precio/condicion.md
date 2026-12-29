# Un coste real de exigir muchas clases distintas en una muestra

[Condiciones M1 y M3](../conjunto/limpio.md) · [D1 y D3](../../erdos-688-revision-estrategia/d/informe.md) · [Precio y entropía](informe.md)

**29 de diciembre de 2026. Ejemplo probabilístico de autor.** Se conserva la suma de enteros en la caja, el peso triangular, el exceso decreciente, la desigualdad espectral D3 para un grado auxiliar y una clase entera del primo que impide la limpieza. El resto del grado se simula. No es una tabla de clases por todos los primos altos y no refuta M1 en el caso crítico de Erdős 688.

## 1. Qué separa el ejemplo

Retomo $`u=.369`$, $`m=\lfloor(n+1)/2\rfloor`$, $`k=\lceil2000\log n\rceil`$, $`\eta=10^{-6}`$ y $`s=x+y+1`$. Para todo $`n`$ suficientemente grande hay enteros no negativos $`d(s)\le D_H(s)`$ en $`[1,n]`$, un primo $`q\in(n^u,2n^u]`$ y un borrado $`Z`$ de sumas libres tales que, con $`U=1_{D_H\gt0}`$ y $`S=\{U=0\}`$, se cumplen las siguientes propiedades.

1. $`D_H\ge 1_{q\mid s}`$, $`W_H=\sum_s(D_H(s)-1)_+=o(n)`$, $`\Pr(s\in S)=1+\log u+o(1)`$ y $`\Pr(s\in Z\mid s\in S)=o(1)`$ para la ley triangular.
2. El grado $`d`$ satisface (D3) con su misma constante de centrado $`b_n=\sum_{n^{.50}\lt r\le n^{.54},\ r\text{ primo}}1/r`$. De hecho el factor en la cota cuadrática se puede tomar $`n^{-1+o(1)}`$.
3. Hay un rectángulo $`A\times B`$ con ambos lados de tamaño al menos $`n^{.631+\xi}`$, $`\xi=.00099`$. La proporción de sumas fuera de $`S`$ es $`o(1)`$. Después del borrado, la proporción fuera de $`S\setminus Z`$ es menor que $`\eta`$.
4. En la muestra uniforme original, aun después de borrar, la probabilidad de que todas las sumas sean libres, no borradas y distintas **como enteros** supera $`n^{-.73803k}`$. Sin embargo, no existe ninguna muestra en la caja con todas las sumas en $`S\setminus Z`$, distintas como enteros y con al menos $`k^2-k`$ residuos distintos **módulo el único primo $`q`$**.

En particular el coste de condicionar por los residuos puede anular por completo la contribución. La condición de error $`\le\xi/5000`$ de M3 no se cumple después del borrado. El ejemplo pone un límite a su relajación usando solo los datos indicados. Antes de borrar sí se aplica M3.

## 2. Construcción

Elijo $`q`$ por el postulado de Bertrand. Sea $`L=\lceil10 n^\xi\rceil`$, $`D=\{1,\ldots,2L-1\}\subset\mathbb Z/q\mathbb Z`$ y sean $`A=B`$ todos los índices en la caja que reducen a $`0,\ldots,L-1`$ módulo $`q`$. Cada lado tiene tamaño al menos $`L(m/q-1)\ge n^{.631+\xi}`$ para $`n`$ grande. Sus sumas tienen residuos en $`D`$. Abrevio $`a=1+\log u`$ y $`J=\lceil\log n\rceil`$.

Primero se sortean independientemente en cada entero $`s`$ dos grados auxiliares $`(D_0(s),d(s))`$.

* En los residuos de $`D`$ se toma $`(J,J)`$ con probabilidad $`b_n/J`$ y $`(0,0)`$ en el resto.
* En los demás residuos se toma $`(0,0)`$ con probabilidad $`a`$, $`(1,1)`$ con probabilidad $`b_n`$ y $`(1,0)`$ con la probabilidad restante. Esta última es positiva para $`n`$ grande por Mertens.

Se define $`D_H=D_0+1_{q\mid s}`$. El borrado se sortea independientemente de los grados. Se marca cada residuo de $`D`$ con probabilidad $`\delta=.999\eta`$ de manera independiente y se borran **todas** las sumas libres cuyo residuo esté marcado.

Los residuos de $`D`$ ocupan $`O(L/q)`$ tanto de los enteros como de la masa triangular. Luego $`W_H/n\ll JL/q+1/q=o(1)`$ determinísticamente. La masa libre tiende en probabilidad a $`a`$ por independencia entre enteros y porque cada peso triangular es $`\le1/m`$. La masa borrada dividida por la libre tiende a cero. Dentro del rectángulo, la fracción inicialmente ocupada tiene esperanza $`b_n/J=o(1)`$. Cada residuo de la suma tiene peso $`O(1/L)`$, por el mismo límite para el primer sumando dado el segundo. Así la fracción de sumas con residuo marcado tiene esperanza $`\delta`$ y varianza $`O(1/L)`$. Se sigue el apartado 3 del enunciado con probabilidad tendente a uno.

## 3. La cota cuadrática y las sumas distintas como enteros

En todos los sitios $`E d(s)=b_n`$ y $`d(s)\in[0,J]`$. Por Hoeffding para las dos partes de la suma compleja y la unión de $`n`$ eventos, con probabilidad tendente a uno,

```math
 \max_{0\le j\lt n}\left|\sum_{s=1}^n(d(s)-b_n)e^{2\pi i js/n}\right|
 \ll J\sqrt{n\log n}.
```

La matriz de entradas $`d(x+y+1)-b_n`$ es una restricción de una convolución cíclica de longitud $`n`$ tras invertir y trasladar un índice. La norma euclídea de operador queda acotada por el máximo anterior. Dividiendo por $`m`$ y usando $`F^2\le F`$, para toda $`0\le F\le1`$ se obtiene

```math
 E_x\left|E_y F(y)(d(x+y+1)-b_n)\right|^2
 \ll n^{-1}(\log n)^3 E_y F(y).
```

Para contar las muestras con sumas distintas como enteros, se trabaja primero dentro de $`A\times B`$. Dadas las filas uniformes independientes $`X`$ sea $`v`$ la fracción de columnas de $`B`$ en las que todas las sumas caen en $`S\setminus Z`$. Por Jensen,

```math
 E_X v\ge (1-\eta)^k=n^{-a_0+o(1)},\qquad a_0=-2000\log(1-\eta)\lt .002001.
```

Se retiran las muestras de filas con alguna repetición y las de $`v\lt n^{-.003}`$. El coste en la esperanza es a lo sumo $`O(k^2/|A|)+n^{-.003}=o(n^{-a_0})`$. Para las filas conservadas se eligen columnas independientes en el conjunto permitido, de tamaño $`v|B|`$. La probabilidad de dos sumas iguales como enteros es $`O(k^4/(v|B|))=o(1)`$, pues las filas son distintas y, en dos columnas diferentes, cada igualdad fija una de las columnas dadas las demás. Al volver al sorteo uniforme y aplicar Jensen a la potencia $`k`$ de $`v`$ anulado en los descartes, la probabilidad es al menos

```math
 (1-o(1))\left(\frac{|A||B|}{m^2}\right)^k
 n^{-(a_0+o(1))k}
 \ge n^{-(.738-2\xi+a_0+o(1))k}\gt n^{-.73803k}.
```

## 4. Por qué la condición modular anula la probabilidad

Supóngase que existe una muestra con todas las sumas distintas como enteros y al menos $`k^2-k`$ residuos distintos módulo $`q`$. Distingo dos casos con $`\epsilon=.001`$.

**Muchas sumas fuera de los residuos de $`D`$.** Si al menos $`\epsilon k^2`$ celdas quedan fuera, por independencia entre enteros la probabilidad de que todas sus sumas estén libres es a lo sumo $`a^{\epsilon k^2}`$. Para cualquier múltiplo de $`q`$ la probabilidad es cero, lo que solo mejora la cota. Hay a lo sumo $`m^{2k}`$ muestras de índices. La probabilidad de alguna muestra del tipo requerido es a lo sumo

```math
 m^{2k}a^{\epsilon k^2}\le n^{(2+2000\epsilon\log a+o(1))k}=o(1).
```

**Muchas sumas dentro de los residuos de $`D`$.** Formo un grafo bipartito en los $`2k`$ índices de la muestra. Sus aristas son las celdas con suma de residuo en $`D`$. Hay al menos $`(1-\epsilon)k^2`$ aristas. Conservo solo las componentes de al menos $`\sqrt{k}`$ vértices. Se pierden a lo sumo $`2k\sqrt{k}`$ aristas y quedan como mucho $`2\sqrt{k}`$ componentes.

Para contar las posibilidades basta especificar los vértices conservados, un árbol con raíz en cada componente, el residuo de cada raíz y el residuo de cada suma a lo largo de los árboles. Por la ecuación $`s=x+y+1`$ se recuperan los residuos de todos los vértices conservados. Las aristas de los árboles solo admiten $`|D|\le2L`$ elecciones cada una. La forma del bosque cuesta a lo sumo $`(2k+2)^{2k}`$ opciones dando un padre, una marca de raíz o una marca de descarte a cada vértice. El número de descripciones es por tanto a lo sumo

```math
 (2k+2)^{2k}q^{2\sqrt{k}}(2L)^{2k}=n^{(2\xi+o(1))k}.
```

La descripción determina todas las sumas módulo $`q`$ entre los vértices conservados. Si es válida, entre las que caen en $`D`$ hay al menos $`(1-\epsilon)k^2-2k\sqrt{k}-k`$ residuos distintos, pues la pérdida total de residuos al pasar desde todas las celdas a sus valores distintos es a lo sumo $`k`$. Ninguno de esos residuos puede estar marcado. Los sorteos por residuo son independientes, de modo que la probabilidad de alguna muestra de este segundo tipo es a lo sumo

```math
 n^{(2\xi+2000(1-\epsilon)\log(1-\delta)+o(1))k}=o(1).
```

En efecto $`2\xi=.00198\lt2000(1-\epsilon)\delta=.001996002`$. Con probabilidad tendente a uno se cumplen simultáneamente las conclusiones de §§2–4 y por tanto hay elecciones deterministas con todas las propiedades anunciadas.

**Límite de la barrera.** El conjunto de residuos de $`D`$ pesa $`o(1)`$ en la caja. Un precio adversario podría cobrarlo entero. La construcción distingue las condiciones sobre una muestra para un borrado dado y muestra que en una barrera como M3 importa la relación entre la holgura del tamaño de los lados y el coste de condicionar. No afirma que todos los borrados admitan un rectángulo barato. Tampoco realiza el grado $`d`$ mediante progresiones.
