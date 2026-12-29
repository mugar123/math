# Qué parte de las recurrencias puede anular una reserva de primos altos

[Propuesta de las congruencias C1–C3](../../erdos-688-revision-estrategia/c/informe.md) · [Estado del problema](../../../erdos/688/docs/STATE.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. A, prueba escrita de autor.** Se usa el indicador de libres real, con una clase completa por primo. Una reserva en una franja interior permite forzar simultáneamente las respuestas de una familia de pruebas lineales que puede superar la dimensión de todo el espacio de periodos bajos. El cambio de exceso es menor que el margen del piloto. Esta es una barrera para escoger pruebas sin aprovechar la reserva. No demuestra el ajuste entero ni establece una mejora de $`1/e`$.

## 1. Enunciado

Para $`1\le t\le n`$ sea $`Z(t)`$ la indicadora de los enteros que no pertenecen a ninguna clase alta, donde se elige una clase módulo cada primo $`q\in(n^{.369},n]`$. Llamamos $`D_H`$ al grado y $`W_H=\sum_t(D_H(t)-1)_+`$. Denotamos por $`V`$ la matriz de todas las clases de los primos $`p\in(n^{.367},n^{.369}]`$.

Fijamos de antemano $`\lceil n^{.86}\rceil`$ primos distintos de

```math
 (n^{.88},2n^{.88}]\cap\mathbb P.
```

El teorema de los números primos asegura que hay suficientes para $`n`$ grande. Llamamos a este conjunto la reserva. Se dan arbitrariamente todas las clases altas fuera de ella, llamadas aquí el núcleo. Sea $`W_0`$ su exceso. Tomamos

```math
 r=\lceil n^{.738}\rceil,\qquad
 L_n=\lfloor\sqrt{\log n}\rfloor .
```

**Proposición.** Para cualquier familia de hasta $`r`$ preguntas de la forma

```math
 \sum_{t=1}^n c_{j,t}Z(t)\pmod{\ell_j},
 \qquad 2\le\ell_j\le L_n,
 \tag{A1}
```

se pueden completar las clases de la reserva de modo que **todas las respuestas sean cero** y

```math
 W_H\le W_0+O(n^{.98}).
 \tag{A2}
```

Los coeficientes pueden ser enteros arbitrarios. Los módulos pueden ser distintos y no tienen por qué ser primos. Se permiten además hasta $`r`$ lecturas de clases concretas de la reserva. El procedimiento determinista que decide qué preguntar puede ver todas las clases del núcleo, fijar un conjunto de borrados y adaptar las preguntas y las lecturas a las respuestas previas. En las lecturas de la reserva se puede contestar con residuos arbitrarios, respetando las repeticiones. La terminación de las clases es posterior a este intercambio, de modo que el orden de los cuantificadores es

```math
 \forall\,\text{núcleo}\quad
 \forall\,\text{procedimiento}\quad
 \exists\,\text{completación}.
```

No se construye una tabla que anule todas las pruebas posibles de todos los procedimientos. Tampoco se exige que haya un núcleo de exceso pequeño para cada tamaño.

## 2. Cómo se aplica a C3

En característica dos, formar

```math
 Q(X)=(1-X)\prod_{p\in(n^{.367},n^{.369}]\cap\mathbb P}
 (1+X+\cdots+X^{p-1}).
```

Para $`\deg T\lt n-\deg Q`$, la prueba de recurrencia dada por $`z_t=[X^{t-1}]QT`$ es de la forma (A1) con $`\ell_j=2`$. El producto es divisible por $`1-X^p`$ para cada $`p`$, por lo que las sumas sobre todas las clases bajas son nulas. Las pruebas que además se anulan en un conjunto de borrados $`E`$ ven solo el complemento. Así una respuesta nula es la que daría cualquier ajuste en el complemento, incluido uno con **una sola clase por primo bajo**.

El resultado permite, por ejemplo, $`r`$ coeficientes arbitrarios del vector de (C3), combinaciones de ellos o cualquier espacio de pruebas binarias de dimensión a lo sumo $`r`$. Si el procedimiento produce un último certificado sin consultarlo antes, se incluye como pregunta adicional. El argumento admite $`r+1`$ en lugar de $`r`$. Hacer coincidir un sistema de respuestas con las de los ajustes no constituye un ajuste a la palabra completa. En particular, el rango de todas las comprobaciones sin borrados es $`n-\deg Q`$, muy superior a $`r`$.

El coste de (A2) dividido por $`n`$ es $`O(n^{-.02})=o(1/\sqrt{\log n})`$. Se conserva el régimen de exceso $`o(n)`$. Para una desigualdad con umbral exacto se requiere holgura para ese coste. Por ejemplo, basta $`W_0\le n/(2\sqrt{\log n})`$ para el piloto. La reserva está muy por debajo de un bloque de primos proporcional a $`n`$. Se puede retirar ese bloque antes de la construcción sin afectar el argumento. No se presupone que una cobertura sobreviva a la retirada.

## 3. Conmutar exactamente un sitio libre

Fijadas todas las lecturas, tratamos también esos primos como parte del núcleo. Sea $`S`$ el conjunto de libres de las clases ya decididas. Primero demuestro una propiedad independiente de las preguntas. Dado cualquier $`T\subseteq S`$ de tamaño $`h\le n^{.738+o(1)}`$, se pueden decidir todas las demás clases salvo $`h`$ elecciones binarias, una por cada punto de $`T`$, de modo que los conjuntos finales de libres sean exactamente

```math
 S_0\cup T',\qquad T'\subseteq T,
 \tag{A3}
```

para un mismo $`S_0\subseteq S\setminus T`$. No se prescribe $`S_0`$.

- Para cada $`t\in T`$ elegimos un primo reservado distinto $`q_t`$ cuya clase por $`t`$ no contiene ningún otro elemento de $`T`$. Cada diferencia no nula tiene a lo sumo un divisor primo en la reserva, porque $`n^{1.76}\gt n`$. Hay menos de $`h`$ prohibiciones y sobran primos. La segunda opción de $`q_t`$ será una clase que no toca $`T`$, posible porque $`q_t\gt h`$.
- Reunimos todos los puntos ajenos a $`T`$ de **ambas progresiones completas** para cada $`q_t`$, incluidos sus extremos en el intervalo. Son a lo sumo $`2h(n^{.12}+1)`$ en conjunto. Para cada uno de esos puntos $`v`$ fijamos permanentemente una clase por $`v`$ de un primo reservado auxiliar nuevo, con la condición de que evite $`T`$. De nuevo hay a lo sumo $`h`$ primos prohibidos por las diferencias $`v-t`$. Las lecturas, los primos de las dos opciones y todos los auxiliares juntos cuestan $`O(r+h(n^{.12}+1))=n^{.858+o(1)}`$ como cota superior. Es menor que la reserva incluso después de agregar las prohibiciones de cada paso.
- Los primos restantes toman cualquier clase que evite $`T`$. Con las dos opciones de cada $`q_t`$, todos los puntos ajenos a $`T`$ que podrían cambiar ya están cubiertos por auxiliares. El punto $`t`$ sí cambia y solo depende de su propia elección. Así se obtiene (A3).

La cuenta no pretende que los auxiliares cubran únicamente los puntos a ellos asignados. Pueden ocupar otros sitios de $`S\setminus T`$ y solaparse arbitrariamente. Cada clase añadida tiene longitud a lo sumo $`n^{.12}+1`$ y por ello el aumento de exceso de la reserva entera satisface (A2).

En característica dos basta tomar para $`T`$ una base de las columnas $`(c_{j,t})_j`$ con $`t\in S`$, eligiendo un sitio por vector de la base. Una vez conocido $`S_0`$, la suma de columnas sobre $`S_0`$ está en ese espacio. Escogemos el subconjunto $`T'`$ que da la misma suma. La palabra de (A3) anula todas las pruebas.

## 4. Preguntas simultáneas con módulos diferentes

La versión mixta usa el siguiente lema de sumas parciales en grupos abelianos. Incluyo una prueba para precisar el tamaño necesario. No se reivindica prioridad en combinatoria aditiva.

**Lema.** Sean $`G`$ un grupo abeliano finito, $`m\ge2`$ un múltiplo de su exponente y $`(g_s)_{s\in S}`$ una lista finita con repeticiones. Escribamos $`R=\max(1,\log_2|G|)`$ y

```math
 D=\left\lceil m^2\log(16m(R+1))\right\rceil.
```

Existe $`T\subseteq S`$ de tamaño a lo sumo $`5DR`$ tal que todas las sumas del subgrupo generado por los $`g_s`$ con $`s\notin T`$ se pueden realizar con subconjuntos de $`T`$. Cada posición de la lista se usa como máximo una vez.

**Prueba.** Partimos de $`H=G`$. Si algún subgrupo propio $`J\lt H`$ tiene menos de $`D\log_2[H:J]`$ posiciones todavía disponibles fuera de $`J`$, se pasan esas posiciones a $`T`$ y se continúa con $`H=J`$. En total se apartan a lo sumo $`DR`$ por telescopía. Si $`H`$ es trivial ya se ha terminado. De lo contrario para la lista $`S'`$ restante se cumple

```math
 \#\{s\in S':g_s\notin J\}\ge D\log_2[H:J]
 \qquad(J\le H).
 \tag{A4}
```

En particular esa lista genera $`H`$. Afirmo que hay una distribución sobre subconjuntos generadores $`B\subseteq S'`$ de tamaño $`\le R`$ tales que $`p_s=\Pr(s\in B)\le 1/D`$ para toda posición. Para probarlo demos costes no negativos arbitrarios a las posiciones. Se recorren por coste creciente, reteniendo una posición solo si agranda estrictamente el subgrupo generado. Cada paso retenido aumenta el orden por un factor al menos dos. Después de todos los costes $`\le u`$ tenemos el subgrupo $`J_u`$ generado por esas posiciones. Quedan a lo sumo $`\log_2[H:J_u]`$ pasos retenidos, a su vez a lo sumo el número de posiciones de coste mayor que $`u`$ dividido por $`D`$, por (A4). Al integrar en $`u\ge0`$ se obtiene un generador de coste a lo sumo $`1/D`$ de la suma total. Aplicando minimax finito entre generadores y costes de suma uno se obtiene la distribución afirmada.

Seleccionemos ahora un subconjunto aleatorio $`B'`$, independientemente por posición, con probabilidades $`D p_s`$. Su tamaño medio es a lo sumo $`DR`$. Para un carácter $`\chi`$ de $`H`$ y una sublista $`A`$ denotemos por $`w_A(\chi)`$ el número de sus valores distintos de uno, con multiplicidad. Todo valor distinto de uno es raíz de orden divisor de $`m`$ y cumple

```math
 |(1+\chi(g_s))/2|\le\cos(\pi/m)\le1-2/m^2.
```

La última cota usa $`1-\cos(\pi/m)=2\sin^2(\pi/(2m))`$ y la cuerda del seno. Por independencia y luego Jensen,

```math
 \mathbf E_{B'}\prod_{s\in B'}\left|\frac{1+\chi(g_s)}2\right|
 \le\exp\left(-\frac{2D}{m^2}\mathbf E_B w_B(\chi)\right)
 \le\mathbf E_B\exp\left(-\frac{2D}{m^2}w_B(\chi)\right).
```

Como $`B`$ genera $`H`$, los valores en sus posiciones determinan el carácter. Al sumar sobre los caracteres no triviales la derecha es a lo sumo

```math
 (1+(m-1)e^{-2D/m^2})^R-1\lt1/4.
```

Por Markov hay algún $`B'`$ de tamaño a lo sumo $`4DR`$ tal que la suma de módulos de los productos no triviales es menor que uno. Si se toma un subconjunto uniforme de ese $`B'`$, su suma tiene probabilidad positiva en cada punto de $`H`$. En efecto, por ortogonalidad de caracteres, la probabilidad en $`z\in H`$ es

```math
 |H|^{-1}\sum_\chi\overline{\chi(z)}
       \prod_{s\in B'}\frac{1+\chi(g_s)}2,
```

y el término trivial domina la suma de los módulos de los demás. Al agregar $`B'`$ a $`T`$ se puede realizar todo $`H`$ con subconjuntos de $`T`$, mientras que las posiciones restantes pertenecen a $`H`$. Esto prueba el lema.

**Fin de la proposición.** Contestamos cero a todas las preguntas lineales y fijamos, a medida que se leen, los residuos solicitados. Terminado el intercambio, usamos $`G=\prod_j\mathbb Z/\ell_j`$ y como $`g_s`$ la columna de coeficientes del sitio libre $`s`$ en el núcleo ampliado con las lecturas. El exponente divide $`m=L_n!=n^{o(1)}`$ y $`R\le1+r\log_2 L_n`$. Por tanto $`5DR\le n^{.738+o(1)}`$. Aplicamos (A3) al conjunto $`T`$ del lema. Para el $`S_0`$ que resulte, el elemento $`-\sum_{s\in S_0}g_s`$ está en el subgrupo generado fuera de $`T`$. Algún subconjunto $`T'`$ lo realiza. La clase que se deja libre en cada decisión se elige de modo que los libres finales sean $`S_0\cup T'`$. Todas las respuestas, incluidas las lecturas directas, se verifican en esa misma tabla.

## 5. Qué queda fuera

El cálculo funciona con una reserva en $`(n^v,2n^v]`$, $`1/2\lt v\lt1`$, para $`r=n^\alpha`$ preguntas y lecturas, siempre que $`\alpha\lt 2v-1`$ y que el múltiplo común de los exponentes sea $`n^{o(1)}`$. En efecto se necesita un número de primos de orden a lo sumo $`n^{\alpha+1-v+o(1)}`$. Cualquier exponente de reserva estrictamente entre $`\alpha+1-v`$ y $`v`$ deja un coste que decrece como una potencia de $`n`$ en la proporción de exceso. Así se llega a todo $`\alpha\lt1`$ eligiendo $`v`$ antes de hacer tender $`n`$ a infinito.

Esto descarta un certificado lineal pequeño elegido sin consultar suficientemente las clases de la reserva. **No descarta C3.** Si se ve la tabla completa se puede escoger una sola prueba que detecte una palabra fuera del espacio. También una prueba aleatoria uniforme en el anulador la detecta con probabilidad $`1/2`$ en característica dos. La completación anterior depende del procedimiento determinista y por tanto podría depender de sus monedas. Tampoco se anulan funcionales enteros con coeficientes arbitrarios ni pruebas sobre coprimos cuyo producto crezca demasiado.

Una vía que evite esta barrera es separar primero la cola completa de primos por encima de cierto corte. Hay que pagar su masa si después se usa una cota para la distancia a la máscara resultante. Otra es exigir una desigualdad para la tabla entera sin comprimir las comprobaciones a una lista elegida antes de conocer sus últimas fases. En ambos casos la separación aritmética que se necesitaría sigue abierta.
