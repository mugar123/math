# D · Muestras con todas las sumas distintas y libres

[Revisión inicial](../../erdos-688-revision-estrategia/README.md) · [D1–D5](../../erdos-688-revision-estrategia/d/informe.md) · [Seguimiento](https://github.com/mugar123/math/issues/2)

**28 y 29 de diciembre de 2026.** D1 permite una penalización de 1 en las sumas cubiertas. Aquí imponemos que no aparezca ninguna y además prohibimos repeticiones y algunas otras degeneraciones. La condición necesaria que sigue se prueba en el intervalo ordinario bajo la hipótesis de cobertura crítica. La correspondiente estimación superior no se ha demostrado.

## 1. Necesidad

Conservamos $`u=.369`$, $`m=\lfloor(n+1)/2\rfloor`$, $`k=\lceil 2000\log n\rceil`$ y $`\eta=10^{-6}`$. Sean $`U`$ la unión de las clases para los primos altos $`q\gt n^u`$ hasta $`n`$ y $`S=[1,n]\setminus U`$. La masa se mide en pares uniformes de índices entre 0 y $`m-1`$, con suma desplazada $`x+y+1`$. De $`S`$ se borra cualquier conjunto $`Z`$ de masa relativa a lo sumo $`\eta`$.

Si tenemos coberturas de cortes $`c_n\to1/e`$, entonces para cada borrado, al sortear $`k`$ filas y $`k`$ columnas uniformes e independientes con reemplazo, la probabilidad $`P_k`$ de las tres condiciones simultáneas siguientes satisface

```math
 P_k\ge n^{-(.738-2000\log(1-\eta)+o(1))k}
       \ge n^{-.74001 k} \quad\text{para } n \text{ grande}. \tag{M1}
```

1. Todas las $`k^2`$ sumas desplazadas pertenecen a $`S\setminus Z`$.
2. Todas son distintas como enteros.
3. Para cada primo alto $`q`$, entre las $`k^2`$ sumas hay al menos $`k^2-k`$ residuos distintos módulo $`q`$.

La tercera condición limita el número de coincidencias de residuos dentro de la muestra. No distribuye los residuos de los distintos primos de forma independiente.

## 2. Prueba

### Elegir el rectángulo y las filas

Sea $`P`$ el conjunto de primos entre $`n^{c_n}`$ y $`n^u`$ con extremo inferior estricto. Como en la prueba de D1, la cobertura y el exceso total $`o(n)`$ dan

```math
 \mathbf E D_P=(1+\log u)+o(1),\qquad
 \mathbf E[D_P1_{U\cup Z}]\le\eta\mathbf E D_P+o(1).
```

Sorteando por áreas los rectángulos correspondientes a cada $`p\in P`$ se encuentra uno, $`A\times B`$, con proporción de sumas en $`S\setminus Z`$ al menos $`1-\eta-o(1)`$. Los lados son progresiones de paso $`p`$, de tamaños $`N_A,N_B=m/p+O(1)`$ cada uno. En particular ambos tamaños son $`\gg n^{.631}`$.

Trabajemos de momento dentro del rectángulo. Sorteamos las filas $`X_i`$ en $`A`$. Llamemos $`C(X)\subseteq B`$ al conjunto de columnas que hacen libres y no borradas todas sus sumas con estas filas. Para $`v=|C(X)|/N_B`$ se tiene

```math
 \mathbf E v=\mathbf E_{y\in B}
 \left(\Pr_{x\in A}(x+y+1\in S\setminus Z)\right)^k
 \ge(1-\eta-o(1))^k=n^{-a+o(1)},\quad
 a=-2000\log(1-\eta)\lt .00201.
```

Es la primera de las dos convexidades para el grafo bipartito completo. La segunda se aplicará después de restringir las filas.

### Filas admisibles

Retiramos las muestras de filas con dos índices iguales o con dos diferencias ordenadas, entre índices distintos, iguales como enteros para pares ordenados diferentes. Cuestan $`O(k^4/N_A)`$ por fijar las demás variables en una ecuación lineal no nula. Además prohibimos que para algún primo alto haya dos pares **no ordenados** distintos que repitan residuo entre las filas. Los dos vectores de diferencias de coordenadas son linealmente independientes, y tienen un menor de orden dos igual a $`\pm1`$. Fijamos el resto de coordenadas. Cada una de esas dos variables debe tomar una clase especificada, de probabilidad a lo sumo $`1/q+1/N_A`$ por ser $`p`$ invertible módulo $`q`$. El coste es a lo sumo

```math
 O\left(k^4\sum_{n^u\lt q\le n}(q^{-1}+1/N_A)^2\right)
 \ll k^4(n^{-u}+n/N_A^2)\le n^{-.262+o(1)}.
```

Basta sumar sobre enteros para la desigualdad numérica. Se descartan también las filas con $`v\lt n^{-.003}`$. La reducción conjunta de la esperanza es despreciable frente a la cota inferior anterior. Sea $`J`$ el evento de conservar la muestra. Tenemos $`\mathbf E[v1_J]\ge n^{-a+o(1)}`$.

### Columnas y coincidencias

Para una muestra conservada, sorteamos las columnas independientemente en $`C(X)`$. Una variable toma cualquier valor concreto con probabilidad $`\le n^{.003}/N_B`$ y cualquier residuo módulo $`q`$ con probabilidad

```math
 \le L_q=n^{.003}(1/q+1/N_B).
```

La probabilidad de dos sumas iguales como enteros es $`O(k^4 n^{.003}/N_B)=o(1)`$. Aquí usamos la distinción de las filas para descartar igualdades dentro de una columna. Para los residuos, una colisión entre dos celdas distintas se escribe

```math
 Y_j-Y_{j'}\equiv X_{i'}-X_i\pmod q. \tag{M2}
```

Una colisión con $`j=j'`$ exige que $`q`$ divida una diferencia no nula de filas. Hay a lo sumo dos de esos primos por diferencia pues $`3u\gt1`$. Para todos esos primos se puede excluir cualquier colisión adicional con $`j\ne j'`$ a coste $`O(k^6\max_q L_q)=o(1)`$. En ellos solo queda la repetición de un par de filas a lo largo de las $`k`$ columnas.

Consideremos dos colisiones con $`j\ne j'`$ en ambas.

- Si los pares no ordenados de columnas son diferentes, para el mismo primo cuestan a lo sumo $`L_q^2`$ fijando las demás variables como antes. El coste total es $`O(k^8 n^{.006}(n^{-u}+n/N_B^2))=o(1)`$.
- Si los pares coinciden, se orientan de la misma manera. Cuando los dos lados derechos difieren como enteros, $`q`$ divide un entero no nulo de módulo $`\le 2n`$. Hay a lo sumo dos primos altos por elección de índices para $`n`$ grande. El coste es $`O(k^8\max_q L_q)=o(1)`$.
- Si los lados derechos coinciden como enteros, o bien ambos son cero y es el mismo par de columnas repetido sobre las filas, o bien se trata de la misma colisión porque las diferencias ordenadas no nulas de las filas son todas distintas.

Así, con probabilidad $`1-o(1)`$ uniforme en las filas conservadas, para cada primo alto hay a lo sumo $`k`$ pares de celdas distintos que coinciden módulo ese primo. El número de residuos perdidos no excede el de pares. Hemos comprobado las tres condiciones.

### Volver al sorteo inicial

Dentro del rectángulo el coste en probabilidad de pasar de las columnas uniformes en $`B`$ a exigir que todas pertenezcan a $`C(X)`$ es el factor $`v^k`$. En la ley original obtenemos

```math
 P_k\ge \left(\frac{N_A N_B}{m^2}\right)^k
       (1-o(1))\mathbf E[(v1_J)^k]
 \ge \left((1-o(1))n^{-2u}\right)^k
       (1-o(1))(\mathbf E[v1_J])^k.
```

Esto prueba (M1) por Jensen, usando únicamente el muestreo independiente de índices. La condición 3 no obliga a que los conjuntos de residuos de las sumas sean intervalos ni a que tengan relación con la clase prohibida por otro primo.

**Alcance.** Bastaría garantizar para cada tabla alta con $`W_H=o(n)`$ algún borrado permitido para el que $`P_k\le n^{-.75 k}`$. Una cota sobre muestras con las tres condiciones puede ser más fácil que una cota para todas las muestras. La prueba también vale para un rectángulo aislado de los mismos tamaños y paso que conserve la densidad tras borrar. No separa por sí sola el caso de muchas clases.

## 3. Barrera para la versión sin repeticiones

La misma condición simultánea también se puede obtener en rectángulos que no tienen paso aritmético. Supóngase que, **después** del borrado concreto, existe un rectángulo arbitrario $`A\times B`$ tal que, para algún $`0\lt\xi\lt .1`$ fijo,

```math
 |A|,|B|\ge n^{.631+\xi},\qquad
 \Pr_{A\times B}(x+y+1\in U\cup Z)\le \xi/5000 .
 \tag{M3}
```

Entonces se cumple $`P_k\ge n^{-(.738-1.59\xi+o(1))k}`$ para ese borrado. Se puede reducir $`\xi`$ si se parte de rectángulos de densidad de errores tendente a cero y ambos lados superan $`n^{.631}`$ por una potencia fija. Esta barrera se refiere a rectángulos que quedan tras cobrar las excepciones. El criterio permite elegir el borrado y una sola excepción antes del borrado no lo refuta.

**Prueba.** La primera convexidad da $`\mathbf E v\ge n^{-a'+o(1)}`$ con $`a'=-2000\log(1-\xi/5000)\lt .41\xi`$. Se puede retirar $`v\lt n^{-\xi/2}`$. El cálculo de las coincidencias ya no cuenta con progresiones para estimar la distribución de los residuos. En cualquier conjunto no vacío $`E`$ de índices se tiene

```math
 \max_{q\gt n^u}\max_{j\bmod q}\Pr_{x\in E}(x\equiv j\bmod q)
 \le \frac{1+m/n^u}{|E|}.
```

El coste por una sola condición vale por tanto $`O(n^{-\xi})`$ en $`A`$ y $`O(n^{-\xi/2})`$ en $`C(X)`$. Para parejas de condiciones no se suma el cuadrado de este máximo sobre todos los primos.

- En dos pares no ordenados diferentes de filas, se fijan las variables del primero. Si hay una igualdad entera, se carga a los casos de igualdad. En otro caso el primer par deja a lo sumo dos primos altos. Para cada uno queda en el segundo par una variable nueva, y se usa el máximo anterior. El coste total de eliminar todas estas filas es $`O(k^4(n^{-\xi}+1/|A|))`$, despreciable frente a $`n^{-a'+o(1)}`$.
- Tras fijar las filas conservadas se hace lo mismo con dos ecuaciones (M2) con pares de columnas distintos. Se fijan las variables de la primera. Si la primera es una igualdad como enteros, se carga a las sumas iguales, con probabilidad total $`O(k^4/|C(X)|)`$. En otro caso deja a lo sumo dos primos altos. Para la variable nueva de la segunda ecuación basta el máximo para $`C(X)`$. El coste es $`O(k^8 n^{-\xi/2})`$. Las colisiones de una sola columna o con el mismo par de columnas se tratan como en el apartado 2 con esa misma cota para una clase.

La vuelta al sorteo inicial paga a lo sumo $`.738-2\xi`$ en el exponente por el área, y $`a'+o(1)`$ por la primera convexidad y los descartes. Así se obtiene la afirmación.

**Decisión de D.** La limpieza excluye repeticiones artificiales, pero no evita tener que descartar (M3) con una única elección de las excepciones. Mantener el requisito de paso primo de las filas y columnas originales parece más informativo que endurecer las condiciones universales de la muestra.
