# Qué clases de la cola se pueden conservar al separar los bajos

[Protección de A](../recurrencia/cola.md) · [Revisión de la transferencia](revision_a.md) · [Intervalos cortos en B-228](../../../erdos/688/research/packets/brecha_entera/informe.md)

**29 de diciembre de 2026. C, prueba escrita.** Esta extensión de (A8) controla cuánto se mueve el corte y qué clases antiguas tienen que cambiar. Cuando hay suficientes huecos antes de la cola se conservan **todas** las clases de la cola compatibles con la protección nueva. En la prueba solo uso el grafo, las clases que evitan todo el conjunto libre y (A6) de A. No uso el lema de grado mínimo en progresiones.

## 1. Resultado

Sea $`\alpha=1/e`$ y supongamos dada, a lo largo de una sucesión, una cobertura completa de $`[1,n]`$ por una clase de cada primo de $`(n^{c_n},n]`$, con $`c_n\to\alpha`$. Sea $`S`$ el conjunto de libres del núcleo $`(n^{.369},n/2]`$, $`\mathcal P`$ la cola de primos de $`(n/2,n]`$, $`M=|\mathcal P|`$ y $`L=\log n`$. Llamamos $`A_0`$ a los puntos de $`S`$ no cubiertos por los bajos antiguos $`(n^{c_n},n^{.369}]`$. Todo punto de $`A_0`$ tiene ya al menos un testigo en la cola. Escribamos $`C_q`$ para la clase antigua de $`q\in\mathcal P`$ en el intervalo y

```math
 B_0=\{q\in\mathcal P:C_q\cap(S\setminus A_0)\ne\varnothing\}.
```

Fijemos $`0\lt\kappa\lt 13/(30e)`$ y añadamos los primos de

```math
 (e^{-n^{-\kappa}}n^{c_n},n^{c_n}].
```

Después de elegir sus clases, denotemos por $`A\subseteq A_0`$ los huecos antes de la cola y por $`B`$ los primos cuyas clases antiguas tocan $`S\setminus A`$. Entonces $`B_0\subseteq B`$. Para que al final estén libres de los altos **exactamente** los puntos de $`S\setminus A`$, hay que modificar como mínimo los primos de $`B`$.

**Proposición.** Para $`n`$ suficientemente grande existe una elección de los nuevos bajos y una modificación de la cola con las siguientes propiedades.

1. Se conserva cada clase antigua anterior a la cola. La pérdida de exponente es $`n^{-\kappa}/L`$. Se realiza exactamente la protección descrita, es decir, la cola cubre $`A`$ y evita $`S\setminus A`$.
2. Hay $`|B\setminus B_0|=O(n^{1-\kappa}/L^2)`$ incompatibilidades nuevas.
3. Fuera de $`B`$ se modifican como mucho $`O(\sqrt n L)`$ clases, y también $`O(n L^2/|B|)`$ si $`|B|>0`$.
4. Si $`\max\{|A_0|,|B_0|\}\ge n^{.96}`$, no se modifica **ninguna** clase fuera de $`B`$. Más generalmente basta $`n^{1-\beta}`$ en ese umbral para cualquier $`0\lt\beta\lt\min\{\alpha-2\kappa,(\alpha-\kappa)/2\}`$ fijo.

El valor $`\beta=.04`$ es admisible porque $`\alpha-2\kappa\gt 2/(15e)\gt.049\quad\text{y}\quad (\alpha-\kappa)/2\gt.10`$. La comparación de clases que se conservan es respecto de los bajos nuevos elegidos en la prueba. No se minimiza $`|B|`$ entre posibles elecciones de los bajos.

## 2. La reserva y los puntos excepcionales

Escribimos $`x=n^{c_n}`$. El número $`m`$ de primos añadidos y su suma recíproca $`\mu`$ cumplen

```math
 m\sim\frac{x n^{-\kappa}}{c_n L},\qquad
 \mu\sim\frac{n^{-\kappa}}{c_n L}. \tag{C8}
```

En efecto, la longitud es $`x^{1-\kappa/\alpha+o(1)}`$ con exponente límite mayor que $`17/30`$. Basta [Guth y Maynard, corolario 1.3, en la forma (17) de B-228](../../../erdos/688/research/packets/brecha_entera/informe.md). Para respetar el extremo superior de su rango se puede partir la ventana en trozos iguales de longitud a lo sumo $`x^{.98}`$, tomando el mínimo número de trozos necesario. Cada longitud es al menos la mitad del mínimo de $`x^{.98}`$ y la longitud original. Hay margen fijo en ambos extremos y el error relativo es uniforme. La suma recíproca se deduce porque todos los primos son $`(1+o(1))x`$.

Una arista entre $`t\in S`$ y $`q\in\mathcal P`$ significa que la clase por $`t`$ módulo $`q`$ toca $`S`$ solo en $`t`$. Esta noción depende de $`S`$ y no de la clase antigua. Escribimos $`N(T)`$ para la unión de los vecinos de los puntos de $`T`$. Por [A, (A6)](../recurrencia/cola.md), para alguna constante absoluta y cualesquiera conjuntos sin aristas entre sí,

```math
 T\subseteq S,\quad U\subseteq\mathcal P,\quad N(T)\cap U=\varnothing
 \qquad\Longrightarrow\qquad |T||U|\le K=C n L^2. \tag{C9}
```

Asignamos a cada $`t\in A_0`$ un solo testigo de la cola que lo cubra. Las obligaciones de los distintos primos son **disjuntas** como conjuntos de puntos. Cada primo tiene a lo sumo dos. Sea $`O`$ el conjunto de primos con alguna obligación. Elegimos un conjunto $`J`$ de la forma siguiente.

- Si se cumple el umbral del punto 4 para el $`\beta`$ fijado, tomamos $`J=B_0\cup O`$.
- En otro caso tomamos $`J=\mathcal P`$.

En ambos casos $`|J|\ge n^{1-\beta}/2`$ para $`n`$ grande. En el primero se usa $`2|O|\ge|A_0|`$.

**Grado en una familia arbitraria de la cola.** Para cierta constante absoluta $`c>0`$, fuera de $`O(K/|J|)`$ puntos de $`S`$, el grado hacia $`J`$ es al menos

```math
 d_0=\frac{c|J|^2}{nL}. \tag{C10}
```

La dificultad es que el conjunto de primos sin arista puede cambiar de un punto a otro. Para (C10) ampliaremos el argumento que da (C9).

Como en la prueba de (A6), sea $`d`$ el grado de las clases elegidas del núcleo en $`(\sqrt n,2\sqrt n]`$, extendidas periódicamente cada una a todos los enteros, y $`b\asymp1/L`$ su masa recíproca. Tomemos $`T\subseteq S`$ en la mitad izquierda del intervalo y signo $`+`$, o en la mitad derecha y signo $`-`$. El cálculo de gran criba de A, esta vez sin suponer anulación, da

```math
 \left|\sum_{t\in T,\ q\in J} d(t\pm q)-b|T||J|\right|
 \le 5\sqrt{n|T||J|}.
```

Para $`|T||J|\ge C' nL^2`$, con $`C'`$ suficientemente grande, la suma es al menos $`b|T||J|/2`$. Además para cada $`t`$,

```math
 \sum_{q\in J} d(t\pm q)^2
 \le\sum_{j=1}^n d(t\pm j)^2\ll n/L .
```

Los términos diagonales satisfacen la cota por el recuento en un intervalo. Cada pareja de primos distintos tiene producto mayor que $`n`$ y da a lo sumo un acierto. Hay $`O(n/L^2)`$ parejas. Si $`d(t\pm q)>0`$ hay arista, incluso si ese compañero está fuera de $`[1,n]`$, pues entonces no puede pertenecer a $`S`$. Por Cauchy, el número de aristas entre $`T`$ y $`J`$ es $`\gg |T||J|^2/(nL)`$. Aplicamos la conclusión a los puntos de grado inferior a $`d_0`$ en cada mitad. Elegir $`c`$ suficientemente pequeño prueba (C10).

## 3. Resolver los excepcionales sin perder el control de las clases antiguas

Sean $`E\subseteq A_0`$ los puntos de grado inferior a $`d_0`$ y $`h=|E|\ll n^\beta L^2`$. Para $`t\in E`$ llamemos $`w_t`$ al número de primos de la cola fuera de $`B_0`$ cuyas clases antiguas contienen a $`t`$.

Cuando $`w_t\gt h`$, reservamos para $`t`$ una de esas clases que no contenga ningún otro punto de $`E`$. Cada diferencia no nula excluye a lo sumo un primo, pues el módulo de la cola debería ser exactamente el valor absoluto de la diferencia. Denotemos por $`R`$ la unión de las intersecciones con $`S`$ de las clases reservadas. Así $`R\subseteq A_0`$, $`|R|\le2h`$, y $`E\cap R`$ son exactamente los excepcionales tratados de esta manera. Pediremos que todos los bajos nuevos eviten $`R`$.

Apartamos un tercio de los $`m`$ primos nuevos para tratar los puntos de $`E\setminus R`$. Por cada punto $`t`$ de estos elegimos un primo nuevo distinto con clase por $`t`$ que evite $`R`$. Hay $`\gg m`$ candidatos en cada paso porque $`h=o(m)`$ y una diferencia no nula de dos puntos del intervalo es divisible por a lo sumo dos de los primos nuevos, ya que $`3c_n\to3/e>1`$. Podemos exigir además que la clase por $`t`$ toque $`O(M/m)`$ incidencias de la cola en $`A_0\setminus\{t\}`$, contando repeticiones. En efecto, entre $`\gg m`$ candidatos cada una de las $`\le 2M`$ incidencias excluyendo $`t`$ se cuenta a lo sumo dos veces.

En $`t`$ mismo se pierden a lo sumo $`w_t\le h`$ clases antes compatibles. Por tanto estas elecciones fuerzan a lo sumo

```math
 h^2+O(hM/m)=o(M\mu) \tag{C11}
```

incompatibilidades nuevas. Se usaron $`\beta+2\kappa\lt\alpha`$ y $`2\beta+\kappa\lt\alpha`$. Los demás primos de ese tercio se tratarán aleatoriamente junto con los restantes.

## 4. Liberar primos sin concentrarlos lejos de algún punto pendiente

Para cada primo nuevo aún sin asignar elegimos, de forma independiente, una clase uniforme entre las que evitan $`R`$. Cada uno tiene al menos $`p-|R|\sim p`$ opciones. La probabilidad de tocar una posición dada por algún primo de la parte aleatoria es a lo sumo $`2\mu`$. En consecuencia el número esperado de incompatibilidades adicionales es $`\le4M\mu`$, y por Markov con probabilidad al menos $`1/2`$ el número no supera $`8M\mu`$. Junto con (C11) esto dará el punto 2.

Dividimos los primos de la parte aleatoria en $`s=\lceil 10 L\rceil`$ grupos de tamaño lo más igual posible y cada grupo en dos mitades de tamaños que difieren a lo sumo en uno. Para cualquier posición $`v\in A_0\setminus R`$ la probabilidad de cubrirla en una mitad dada es

```math
 \gg \tau,\qquad \tau=n^{-\kappa}/L^2. \tag{C12}
```

En efecto, para cubrirla dejan de estar disponibles a lo sumo $`2|R|`$ primos por sus diferencias con $`R`$. Son $`o(m/L)`$. Quedan $`\gg m/L`$ primos con probabilidad de acierto individual $`\ge 1/p`$, lo que da (C12) por independencia y (C8).

Dejamos fuera de las pruebas los primos de $`J`$ que tengan alguna obligación en $`R`$. Son a lo sumo $`|R|`$ por el reparto inicial disjunto. Dejamos fuera también los $`\le h`$ primos reservados para los excepcionales. Llamemos $`J'`$ a los demás. Tenemos $`h+|R|=o(d_0)`$, pues $`3\beta<1`$. Ordenamos las obligaciones de cada primo arbitrariamente. En cada grupo hacemos los recuentos siguientes.

- Para cada $`t\in S`$ de grado hacia $`J`$ al menos $`d_0`$, contamos los vecinos en $`J'`$ cuya primera obligación es cubierta por la primera mitad del grupo. Si no hay primera obligación la condición se cumple automáticamente.
- Contamos los primos de todo $`J'`$ cuya primera obligación es cubierta por la primera mitad y cuya segunda obligación es cubierta por la segunda mitad, sin condición para obligaciones inexistentes.

Por (C12), el valor esperado de cada recuento del primer tipo es $`\gg d_0\tau`$ y el del segundo $`\gg |J|\tau^2`$. Para este último usamos independencia **entre mitades**. No hemos impuesto independencia entre los sucesos de los primos de la cola.

**Control de la varianza.** Para cualquiera de estos recuentos $`Y`$, llamemos $`Y^{(p)}`$ al mismo recuento omitiendo los aciertos del primo nuevo $`p`$. Con $`H=3n/x`$ para $`n`$ grande,

```math
 0\le Y-Y^{(p)}\le H,\qquad
 \sum_p (Y-Y^{(p)})\le2Y .
```

La primera cota vale porque el número de sitios de una clase es $`\le H`$ y las obligaciones son disjuntas. Para la segunda, cada primo contado depende a lo sumo de dos aciertos indispensables, uno por obligación. Por independencia de las clases de los distintos primos,

```math
 \mathrm{Var}(Y)\le\sum_p\mathbf E (Y-Y^{(p)})^2
       \le 2H\mathbf E Y. \tag{C13}
```

Para la primera desigualdad basta revelar las clases sucesivamente y sumar los segundos momentos de las diferencias de esperanzas condicionales. En el paso de $`p`$, la diferencia para $`Y^{(p)}`$ es cero por independencia. La diferencia para $`Y-Y^{(p)}`$ tiene segundo momento a lo sumo $`\mathbf E(Y-Y^{(p)})^2`$ por Pitágoras y Jensen.

Se tiene uniformemente

```math
 d_0\tau\gg n^{1-2\beta-\kappa}/L^3,\qquad
 |J|\tau^2\gg n^{1-\beta-2\kappa}/L^4 .
```

Ambos son de orden mayor que $`H=n^{1-\alpha+o(1)}`$ por la elección de $`\beta`$. Por Chebyshev la probabilidad de que un recuento dado quede por debajo de la mitad de su media es a lo sumo $`1/2`$ para $`n`$ grande. Para cada uno de los requisitos hay $`s`$ intentos independientes. Con probabilidad al menos $`1-(n+1)2^{-s}=1-o(1)`$, cada requisito alcanza la cota deseada en algún grupo, que puede ser distinto para cada uno. Fijamos una realización que también cumpla la cota de Markov.

## 5. Qué cambia en el emparejamiento

Sea $`F`$ el conjunto de primos de $`J'`$ sin obligaciones restantes, es decir, cuyas obligaciones iniciales ya están cubiertas por los bajos nuevos. Escribamos $`U=B\cup F`$. Los dos recuentos anteriores aseguran para cierta constante $`c_1>0`$ que

```math
 |F|\ge c_1|J|\tau^2,\qquad
 |N(t)\cap U|\ge c_1 d_0\tau
 \quad(t\in S,\ |N(t)\cap J|\ge d_0), \tag{C14}
```

donde $`N(t)`$ son los vecinos en la cola completa. En efecto, si la primera obligación existe y se cubre, la clase antigua toca $`S\setminus A`$, así que el primo pertenece a $`B`$. Si no existe esa obligación, pertenece a $`F`$. Si $`J=B_0\cup O`$ todo primo de $`F`$ pertenece a $`B`$, bien por estar en $`B_0`$, bien por tener alguna obligación inicial que ahora está cubierta.

Retenemos inicialmente todas las clases antiguas fuera de $`U`$. Las reservadas en el apartado 3 están entre ellas, pues siguen siendo compatibles y fueron excluidas de $`J'`$. Sea $`X`$ el conjunto de puntos de $`A`$ que todavía no cubren las clases retenidas. Ninguno puede ser excepcional. Para cada $`t\in X`$ su testigo asignado pertenece a $`B\setminus F`$, pues no se ha retenido su clase y aún tiene una obligación pendiente. Un primo de $`B`$ toca al menos un punto de $`S\setminus A`$, así que atiende a lo sumo un punto de $`A`$. En particular

```math
 |X|\le |B\setminus F|,\qquad
 |U|-|X|\ge |F|. \tag{C15}
```

El grafo admite un emparejamiento de $`X`$ en $`U`$. En efecto, por (C14) cada punto de $`X`$ tiene al menos $`D=c_1d_0\tau`$ vecinos en $`U`$. Para conjuntos no vacíos de tamaño a lo sumo $`D`$ esto prueba Hall. Para cualquier conjunto mayor faltan a lo sumo $`K/D`$ vecinos por (C9). Como $`D`$ y $`|F|`$ son ambos de orden mayor que $`\sqrt K`$, tenemos $`K/D\le |F|`$ y basta (C15).

Cuando $`J=B_0\cup O`$ se tiene $`U=B`$ y esto prueba ya la conservación completa fuera de $`B`$. Para el caso general empezamos por un emparejamiento máximo de $`X`$ en $`B`$. Su defecto $`d`$ cumple, si $`|B|>0`$,

```math
 d\le\min\{\sqrt K,2K/|B|\}.
```

Es la cuenta de A. Si $`d>0`$ tomamos un testigo de Hall $`T\subseteq X`$ de defecto $`d`$. Los tamaños $`|T|`$ y $`|B\setminus N(T)|`$ son ambos $`\ge d`$ y su suma supera $`|B|`$. Aplicamos (C9). Si $`B`$ es vacío, $`X`$ también lo es.

Para completar en $`U`$ hacen falta exactamente $`d`$ aumentos por caminos alternantes. Cada uno añade solo un vértice nuevo del lado de los primos y conserva todos los anteriores como vértices emparejados. Por tanto se usan a lo sumo $`d`$ primos de $`F\setminus B`$. Al primo usado para $`t`$ le damos su clase por $`t`$, que toca $`S`$ solo en ese punto. A los primos de $`B`$ no usados les damos clases que evitan todo $`S`$, existentes por [A, apartado 2](../recurrencia/cola.md). Todos los demás conservan la clase antigua. Esto concluye la demostración.

## 6. Consecuencia para los cortes próximos al umbral

Si $`c_n\ge\alpha-.01/L`$ eventualmente, el punto 4 siempre se aplica. Por [B-222](../../../erdos/688/research/packets/paresfinales/alcance.md), al corte $`\alpha`$ antes de la cola quedan más de $`.53728\,n/L`$ huecos. Si faltan clases hasta ese corte las añadimos arbitrariamente para usar la cota. Si sobran, las retiramos y descontamos todos los sitios que cubrían. Por el teorema de los números primos y suma parcial, los primos de $`(e^{-.01}n^\alpha,n^\alpha]`$ pueden cubrir como mucho

```math
 \sum_{e^{-.01}n^\alpha\lt p\le n^\alpha}
       (n/p+1)=(.01/\alpha+o(1))n/L ,
```

con suma sobre primos. En consecuencia $`|A_0|\ge .50\,n/L`$ para $`n`$ grande. En este régimen se conservan todas las clases antiguas compatibles. Por ejemplo, con $`\kappa=.15`$ el coste en exponente es $`n^{-.15}/L`$, menor que la escala de la brecha de [B-228](../../../erdos/688/research/packets/brecha_entera/informe.md).

**Alcance.** La proposición parte de una cobertura completa dada. No demuestra que exista una sucesión crítica. Solo se separan los contactos con los bajos en $`S`$ y no se controla el exceso en los sitios ya ocupados por el núcleo. El argumento es escrito y utiliza (C8) como resultado analítico previo. No se ha formalizado en Lean.
