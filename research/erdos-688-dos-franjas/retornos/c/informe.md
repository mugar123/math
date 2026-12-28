# C · Los retornos sublogarítmicos admiten concentración

Codex C, 28 de diciembre de 2026. Rama `research`, base `d62b56c209c2ed4ebe3bd1b020bbc5dc1cca6b6a`. Estudio el [criterio de las dos franjas](../../README.md) y el [umbral 1.423](../../b/potencial.md). El [primer modelo de C](../../c/informe.md) tenía grado máximo dos. Aquí los dos grados crecen simultáneamente en casi todas las visitas, el desperdicio es sublineal y reaparecen las visitas de una misma etiqueta a distancias exactamente múltiplos de su primo.

**Alcance.** Es un contraejemplo a una relajación de la pregunta. Las filas del modelo son subsecuencias crecientes del mismo intervalo de enteros. Faltan la distancia física exacta $`r`$ entre los términos de la fila y la conservación del residuo de $`p`$ a lo largo de toda ella. Sigue abierta la desigualdad para las clases de residuos genuinas.

## 1. Enunciado

Para $`n`$ entero tomamos todos los primos

```math
 P=(n^{.368},n^{.369}],\qquad R=(n^{.370},n^{.371}],
 \qquad a=\sum_{p\in P}p^{-1},\quad b=\sum_{r\in R}r^{-1}.
```

Se entiende la intersección con los primos. Por Mertens, $`a\to\log(369/368)`$ y $`b\to\log(371/370)`$. Para cada etiqueta $`v\in P\cup R`$ fijamos una clase auténtica de referencia. Se reemplaza por un conjunto $`X_v\subset[1,n]`$ de enteros. Los grados de un entero $`x`$ son $`d(x)`$ y $`s(x)`$, cantidades de etiquetas de $`P`$ y $`R`$ que lo contienen. Una visita es una terna $`(x,p,r)`$ con $`x\in X_p\cap X_r`$. Sea

```math
 V=\sum_x d(x)s(x),\qquad W=\sum_x(d(x)+s(x)-1)_+.
```

La fila de $`r`$ es $`X_r`$ en orden creciente, con términos $`x_r(i)`$ desde índice cero y anotaciones $`d_r(i)=d(x_r(i))`$. Para cada intervalo interior de $`2H`$ índices llamamos $`m`$ a su media y $`h`$ a la diferencia de las sumas izquierda y derecha dividida por $`2H`$. Denotamos por $`Q_H`$ la suma de $`e^{-m}h^2`$ en todas las filas e inicios.

**Teorema.** Sea $`U=U(n)\to\infty`$ cualquier sucesión entera con $`U=o(\log n)`$. Para todo $`n`$ suficientemente grande existen tales conjuntos y una potencia de dos $`D=D(n)\to\infty`$, $`D\le\log\log n`$, con las siguientes propiedades.

1. Los tamaños y todos los números de intersecciones por parejas distintas son los **exactos de las clases de referencia**. Tres etiquetas distintas coinciden a lo sumo en un sitio. Dos sitios con una misma etiqueta distan más de $`n^{.360}`$ en el intervalo físico.
2. Se tiene $`V=nab+O(n^{.740})`$ y $`W=o(n)`$. En probabilidad para una visita uniforme, $`s=D`$ salvo un evento de probabilidad tendente a cero, y $`d/(aD/b)\to1`$.
3. En una proporción $`1-o(1)`$ de las visitas $`(x_r(i),p,r)`$, la ventana de radio $`pU`$ está dentro de la fila y para **todo** $`|k|\le pU`$ se cumple
   $`x_r(i+k)\in X_p\ \Longleftrightarrow\ p\mid k`$.
   Por tanto se conservan los retornos consecutivos, también los huecos entre ellos.
4. Se tiene
   $`\sum_{j=-5}^{12}Q_{2^jD}>1.438V`$.
   Son dieciocho escalas incluidas en la pregunta para cualquier $`H_0`$ fijo y $`n`$ grande.
5. Para $`p,p'`$ distintos, en una misma fila hay a lo sumo una pareja de posiciones de esas etiquetas a distancia de índices $`\le n^{.049}`$. Su tabla de contactos en ese rango, incluida la tabla vacía, se realiza por una clase de cada uno de los dos primos. Las clases aquí pueden depender de la pareja y la fila. El recorte de vecinos de [A, §3](../../a/informe.md) para todos los desplazamientos físicos $`|k|\le n^{.070}`$ no encuentra centros malos.
6. Para cada $`\eta>0`$ fijo, en **toda** progresión de al menos $`\eta\log n`$ índices de paso $`p\in P`$ en una fila, solo una fracción $`o(1)`$ de sus índices tiene $`d_r\ge2`$. Es una limitación cuantitativa del modelo. En las filas genuinas, con $`W=o(n)`$, casi todas las visitas exigirían progresiones mucho más largas casi enteras en $`d_r\ge2`$.

Las cantidades con $`o(1)`$ son uniformes en las clases de referencia. Se construye un modelo por sucesión $`U`$.

## 2. Bloques ordenados y etiquetas de la segunda franja

Elegimos $`D`$ tan despacio que $`U\log D=o(\log n)`$. Escribimos

```math
 \delta=1/D,\qquad \rho=b/D,\qquad
 T=\left\lfloor\sqrt{\frac{U\log n}{\log(1/\rho)}}\right\rfloor,
 \qquad g=\rho^T.
```

Entonces $`U=o(T)`$, $`T=o(\log n)`$ y $`g=n^{-o(1)}`$. Tomar $`B\sim n^{.3695}`$ coprimo con $`D!`$, por ejemplo el primer entero congruente con uno módulo $`D!`$ por encima del umbral. Usamos

```math
 N=\left\lfloor\frac{(1-\delta)nb}{D B^2}\right\rfloor=n^{.261+o(1)}
```

bloques independientes. Cada bloque tiene $`B^2`$ puntos $`(i,y)`$ con $`0\le i,y\lt B`$, y las $`DB`$ líneas

```math
 y\equiv t i+z\pmod B,\qquad 0\le t\lt D,\quad 0\le z\lt B.
```

Cada línea tiene un punto por abscisa. Dos de distinta pendiente se cortan en un único punto porque su diferencia de pendientes es invertible módulo $`B`$.

Asignamos a las líneas primos distintos de $`R`$ por sorteo sucesivo sin reposición, con pesos $`w_r=1/(br)`$. Para hasta tres líneas dadas y etiquetas distintas dadas la probabilidad conjunta es el producto de los pesos con error relativo $`O(DB\max w_r)=n^{-.0005+o(1)}`$. En cada paso el denominador queda entre $`1-DB\max w_r`$ y uno. Para la cota inferior basta prohibir en los pasos intermedios que salga alguna de las hasta tres etiquetas prescritas aún por usar. El coste relativo es del mismo orden por suma sobre los pasos.

Independientemente marcamos cada abscisa con probabilidad $`\rho`$, con independencia entre abscisas y bloques. La marca es común a toda la columna de $`B`$ puntos. En un punto de columna marcada las $`D`$ líneas concurrentes usan **el mismo entero**. Si la columna está sin marcar, se da un entero propio a cada línea.

Para realizarlo en el intervalo físico reservamos $`D`$ enteros consecutivos por punto, en el orden de bloques y luego de abscisas. Dentro de cada abscisa ordenamos aleatoriamente los $`B`$ puntos, con permutaciones uniformes independientes de todos los otros datos. En el caso compartido usamos solo el primer entero. Entre abscisas dejamos $`G=\lceil n^{.360}\rceil`$ huecos, también entre la última columna de un bloque y la primera del siguiente. La permutación de las ordenadas dentro de una columna no cambia el recorrido por abscisa creciente. El conjunto ocupa a lo sumo $`N B(DB+G)=(b+o(1))n`$ enteros contando huecos. Cada etiqueta de línea que aparece en un bloque recibe exactamente $`B`$ entradas consecutivas en su propia fila, en el orden de la abscisa. Deshacer una coincidencia en un punto mediante sus $`D`$ enteros reservados no modifica ningún índice de fila.

## 3. Etiquetas de la primera franja

En cada bloque, para cada $`p\in P`$, dividir las abscisas en tiras consecutivas de $`Tp`$ columnas, sin usar el resto final para ese primo. En cada tira declarar admisible el residuo $`u\bmod p`$ si sus $`T`$ columnas están marcadas. El número de residuos admisibles es binomial de parámetros $`p,g`$ porque se trata de conjuntos disjuntos de columnas. Con probabilidad de fallo $`\le e^{-n^{.20}}`$ para $`n`$ grande, todos esos números están entre $`(1\pm n^{-.04})pg`$ por Chernoff y unión sobre una cantidad polinómica de pruebas.

En cada tira con número admisible en el margen, aplicar el [lema de emparejamiento](emparejamiento.md) y poner la etiqueta $`p`$ en los puntos para los que $`(i\bmod p,y\bmod p)`$ pertenece al emparejamiento. Las elecciones son independientes, condicionadas en las columnas, entre tiras y primos. En una tira que falle el margen no poner la etiqueta. Se mantiene la independencia entre bloques. Solo reciben aciertos las columnas marcadas.

**Por qué hay retornos.** En una línea con $`y=ti+z-\ell B`$ como igualdad entera, mientras no cambie $`\ell`$ ni la tira, los aciertos de $`p`$ son exactamente una clase de $`i\bmod p`$ o no hay ninguno. En efecto $`y-ti`$ está fijo y la proyección en la pendiente $`t`$ es inyectiva. El número de cambios de $`\ell`$ por línea es a lo sumo $`D`$.

Por línea hay $`O(B/(Tp)+D+1)`$ intervalos de esta descripción, y $`O(U+1)`$ aciertos por intervalo a distancia menor o igual que $`pU`$ de sus extremos. El total excluido es $`o(B/p)`$, uniformemente, dado que $`U/T\to0`$ y $`p/B\le n^{-.0005+o(1)}`$. Así antes de las podas falla la condición 3 en solo $`o(V)`$ visitas, tras sumar en $`p`$ y líneas. Aquí y en los cálculos intermedios $`V`$ denota el total final fijado por los recuentos de referencia.

**Probabilidades.** En un punto de tira completa la probabilidad de acierto de $`p`$ es

```math
 (1-\delta)/p+O(e^{-n^{.19}}).
```

Hay probabilidad $`g`$ de que sus columnas sean admisibles y luego marginal $`(1-\delta)/(pg)`$ por el lema. El error permite la tira anómala. Dos etiquetas distintas $`p,q`$ en un punto de tiras completas exigen dos conjuntos de columnas que tienen exactamente una en común, porque $`pq>B`$. Por tanto la probabilidad es

```math
 \frac{(1-\delta)^2}{\rho pq}+O(e^{-n^{.19}}).
```

Para las cotas superiores de orden fijo, dado el estado de todas las columnas, cada **clave distinta** $`(p,\text{bloque},\text{tira},i\bmod p,y\bmod p)`$ pedida en una lista de longitud acotada cuesta un factor $`n^{o(1)}/p`$ en la probabilidad conjunta, por el lema. No se cobra dos veces una clave idéntica. Además $`\max d\le n^{o(1)}`$ con probabilidad tendente a uno. En efecto, en un punto, condicionado en las columnas, los aciertos son independientes entre primos con media total a lo sumo $`a/g`$. Basta imponer el umbral $`10(a/g+\log n)`$ por Chernoff y unión.

## 4. Presupuesto antes de las podas

Para etiquetas $`v,w`$ distintas, llamemos $`m_v,m_{vw}`$ a los tamaños de las clases y de las intersecciones de referencia, de valores $`n/v+O(1)`$ y $`n/(vw)+O(1)`$. El mínimo de las intersecciones crece al menos como $`n^{.258}`$ por el resto chino.

Con probabilidad $`1-o(1)`$ simultáneamente:

- La longitud provisional de cada fila de $`r`$ está entre $`(1-2\delta)m_r`$ y $`(1-\delta/2)m_r`$. Para cada $`p`$ la carga provisional de su clase es $`o(m_p)`$.
- Todos los recuentos provisionales de parejas están entre $`(1-4\delta)m_{vw}`$ y $`(1-\delta/2)m_{vw}`$.

En efecto, cada $`r`$ recibe $`B`$ posiciones por bloque con probabilidad $`(1+o(\delta))DBw_r`$. La concentración sigue por Chernoff en los bloques, con media de activaciones al menos $`n^{.259+o(1)}`$. En cada tira de $`p`$ hay a lo sumo $`p`$ pares de residuos seleccionados por inyectividad. Cada uno ocupa a lo sumo $`T(B/p+1)`$ puntos. Por tanto se ocupan $`O(NB^2/p)=O(m_p/D)`$ sitios por etiqueta de $`P`$.

Las esperanzas de los tres tipos de intersecciones, divididas por $`n/(vw)`$, son las siguientes, con error $`o(\delta)`$:

- Para $`r,r'`$ de $`R`$ es $`(1-\delta)(1-1/D)`$. En cada bloque hay $`D(D-1)B^2`$ pares ordenados de líneas de distinta pendiente, cada intersección se comparte con probabilidad $`\rho`$, y el factor por las etiquetas es $`(1+o(\delta))w_rw_{r'}`$. Hay a lo sumo una coincidencia por bloque.
- Para $`p,r`$ es $`(1-\delta)^2`$. Dada la línea de $`r`$, su contribución media es $`(1+o(\delta))B(1-\delta)/p`$ por §3. La longitud relativa del resto de tira es $`O(Tp/B)=o(\delta)`$. El número de aciertos está acotado por $`O(B/p)`$, sumando la descripción por intervalos de §3.
- Para $`p,q`$ de $`P`$ es $`(1-\delta)^3`$, multiplicando la segunda probabilidad del §3 por $`NB^2(1+o(\delta))`$.

Para los dos primeros tipos, Chernoff da concentración con error relativo $`o(\delta)`$ simultáneo, pues la media dividida por la cota por bloque supera una potencia positiva de $`n`$. Se usa la forma para variables independientes en $`[0,1]`$ tras dividir por la cota. Basta la cuerda $`e^{tu}\le1+u(e^t-1)`$ y Markov, con ambos signos de $`t`$.

Para el tercero sea $`Z`$ el recuento en un bloque. Para $`1\le k\le8`$ se tiene

```math
 \mathbb E Z^k\le n^{o(1)}(B^2/(pq))^k.
```

En el desarrollo en puntos, cada nuevo punto trae dos claves, una por etiqueta. Si no repite ninguna, el número de posibilidades por sus factores de probabilidad cuesta $`B^2/(pq)`$, omitiendo $`n^{o(1)}`$. Si repite solo la de $`p`$ hay $`O((B/p)^2)`$ posibilidades por congruencia de ambas coordenadas y se paga $`1/q`$. Análogamente para la de $`q`$. Si repite ambas hay $`O(1)`$ posibilidades porque $`pq>B`$ y las dos claves pueden elegirse entre las anteriores. Todos los costes están cubiertos pues $`B^2>pq`$. Este cálculo usa la cota conjunta por lista completa de claves de §3 y no una supuesta cota condicional dados los aciertos anteriores.

En el octavo momento de la suma centrada de los $`N`$ bloques independientes un término no nulo usa a lo sumo cuatro bloques, por anulación de los que aparecen una sola vez. Así el momento dividido por $`(NB^2/(pq))^8`$ es $`O(N^{-4}n^{o(1)})`$. Con Markov a umbral relativo $`\delta^2`$, el coste de fallo es $`n^{-1.044+o(1)}`$, suficiente para la unión sobre todas las parejas.

## 5. Energía en los bloques iniciales

Comparamos con el perfil ideal de la línea que anota $`m_0=a/\rho`$ en cada abscisa marcada y cero en las demás. La suma de los errores absolutos en todas las líneas es $`o(V)`$ con probabilidad tendente a uno.

En efecto, escribamos $`C`$ para el indicador de marca de una columna. En un punto de abscisa alejada del extremo derecho del bloque en al menos $`T\max P`$ sirven las dos probabilidades del §3. Dado $`C=1`$, los momentos de $`d`$ cumplen

```math
 \mathbb E[d\mid C=1]=(1-\delta)m_0+o(1),\qquad
 \mathbb E[d(d-1)\mid C=1]\le (1-\delta)^2m_0^2+o(1).
```

Por tanto $`\mathbb E[|d-m_0|\mid C=1]=o(m_0)`$. Dado $`C=0`$ ambos valores son cero. El borde de longitud $`T\max P=o(B)`$ cuesta en media $`O(a)`$ por punto sin condicionar, pues las tiras incompletas no producen aciertos. Sumando con el factor $`D`$ de las líneas y usando Markov se obtiene la afirmación.

Para cada una de las dieciocho escalas, cambiar anotaciones modifica la suma de energía en a lo sumo dos veces la masa cambiada en norma uno. En cada sumando, la derivada parcial en una anotación se acota por $`e^{-m}(m^2+2m)/(2H)\le2/(2H)`$, y hay a lo sumo $`2H`$ inicios por posición. Basta entonces estudiar el perfil ideal en las ventanas interiores de cada línea, sin recurrir a ventanas entre bloques.

En una ventana ideal las dos mitades tienen números de marcas independientes $`X,Y`$ de ley binomial de parámetros $`H,\rho`$. Poner $`z=m_0/(2H)`$. En la esperanza de $`e^{-z(X+Y)}z^2(X-Y)^2`$, el cambio de pesos transforma la probabilidad de éxito en $`\rho e^{-z}/(1-\rho+\rho e^{-z})`$ y multiplica por $`(1-\rho+\rho e^{-z})^{2H}`$. El segundo momento de la diferencia es dos veces la varianza de una mitad. La esperanza original dividida por $`a`$ es pues

```math
 z e^{-z}(1-\rho)(1-\rho+\rho e^{-z})^{2H-2}
 \ge z e^{-z}(1-\rho)\exp(-a/(1-\rho)).
```

Aquí se usaron $`\log(1-u)\ge-u/(1-u)`$ y $`1-e^{-z}\le z`$. El último factor conjunto es eventualmente mayor que $`.9972`$, y $`1.0054\lt a/b\lt1.0055`$. Para $`H=2^jD`$, se tiene $`z=(a/b)2^{-j-1}`$. El [control racional](control.py) verifica

```math
 .9972\sum_{j=-5}^{12}
 1.0054\cdot2^{-j-1}\exp(-1.0055\cdot2^{-j-1})>1.4383.
```

La suma de todos los inicios en cada escala es $`NDB(B-2H+1)=(1-o(1))V/a`$. Aunque las líneas de un mismo bloque usen exactamente las mismas marcas, los bloques son independientes y cada uno cuesta $`O(DB^2)`$ por $`e^{-m}h^2\le 4/e^2`$. La desviación estándar de la suma relativa a $`V`$ es $`O(N^{-1/2})`$. Así se obtiene más de $`1.438V`$ con holgura fija. En lo sucesivo basta conservar estas ventanas salvo modificaciones de masa $`o(V)`$.

## 6. Podas sin desplazar los índices

Ponemos $`J=\lceil 2n^{.060}\rceil`$, $`K=\lceil n^{.070}\rceil`$, $`Z=\lfloor n^{.049}\rfloor`$, $`X_0=n^{.368}`$. Deshacer un punto consiste en retirar todas sus etiquetas de $`P`$ y separar sus líneas en sus enteros reservados. Cada operación cuesta $`n^{o(1)}`$ incidencias, visitas y coincidencias por parejas por las cotas de grados. Vamos a deshacer a lo sumo $`n^{.996}`$ puntos, con probabilidad tendente a uno. Retiramos de entrada las $`2J`$ primeras y últimas columnas de cada bloque con este procedimiento. Cuestan $`O(NBJ)=n^{.6905+o(1)}`$ puntos.

En los tres apartados siguientes los contadores de infracciones son, respectivamente, el número de pares de sitios con una terna repetida o una etiqueta demasiado próxima, el de contactos con vector prohibido más el de parejas de contactos que repiten las mismas etiquetas, y el de elecciones de dos centros y dos vecinos con alguna etiqueta común no permitida. Cada infracción se elimina deshaciendo a lo sumo cuatro puntos. Se pueden contar todas en la configuración inicial después del recorte de extremos, sin condicionar el sorteo al éxito de podas anteriores.

### 6.1. Ternas y separaciones

Deshacemos los puntos que repiten una terna en dos sitios.

- En bloques distintos, para tres etiquetas dadas $`u,v,w`$ el número esperado de sitios comunes en toda la colección es $`\le n^{1+o(1)}/(uvw)`$. Para verlo, en cada punto se eligen líneas para las etiquetas de $`R`$ en a lo sumo $`D^3`$ maneras y se usan §§2–3. Por independencia entre bloques el coste esperado de las repeticiones entre ellos es $`\le n^{2+o(1)}(\sum_v v^{-2})^3\le n^{.896+o(1)}`$.
- En el mismo bloque dos líneas ya determinan a lo sumo un punto. Para una línea con dos etiquetas $`p,q`$ de $`P`$, hay $`O(B^2)`$ pares de abscisas. Si repiten una clave de $`p`$, sus abscisas son congruentes módulo $`p`$ y quedan $`O(B^2/p)`$ posibilidades, lo que paga el factor $`p`$ que se pierde. No se repiten ambas claves pues $`pq>B`$. Sumando en líneas y etiquetas, el coste esperado es $`\le n^{o(1)}NDB^3(\sum_p p^{-2})^2\le n^{.6335+o(1)}`$.
- Para tres etiquetas de $`P`$, repetir una clave de $`p`$ exige ambas coordenadas congruentes, con coste de posibilidades $`O(B^4/p^2)`$ en lugar de $`B^4`$. Dos claves repetidas exigirían el mismo punto. La cuenta es $`\le n^{o(1)}NB^4(\sum_p p^{-2})^3\le n^{.635+o(1)}`$.

También deshacemos los puntos que repetirían una etiqueta de $`P`$ a distancia física $`\le G`$, o a distancia de índices $`\le G`$ en una misma fila. En el primer caso solo se comparan puntos distintos de una columna, por los huecos. En el segundo las posiciones distintas son puntos distintos, pues hay una sola línea de esa etiqueta por bloque. Para cualquier par de puntos distintos, la probabilidad de compartir alguna etiqueta de $`P`$ es

```math
 O\left(n^{o(1)}\left(\sum_{p\in P}p^{-2}+X_0^{-1}\right)\right)
 \le n^{-.368+o(1)} .
```

En efecto, para repetir una clave hay que estar en el mismo bloque y algún entero no nulo de módulo $`\lt B`$, diferencia de coordenadas, debe ser divisible por $`p`$. Hay a lo sumo un tal primo. La probabilidad se estima incluso fijando las líneas y las permutaciones de cada columna. Hay $`O(nG)`$ comparaciones, con coste esperado $`\le n^{.992+o(1)}`$.

### 6.2. Contactos cortos en una fila

Trabajamos primero con las filas provisionales, de longitud acotada por la definitiva $`M=m_r`$ en el suceso del §4. Se pueden fijar las líneas con esas cotas antes de sortear las marcas de columnas y las etiquetas de $`P`$. Para una pareja distinta $`p,q`$, llamamos contacto a dos aciertos respectivos a distancia de índices $`\le Z`$. Se permiten los dos en el mismo sitio. Excluimos si tiene contacto toda pareja con algún vector

```math
 0\lt|k|p\le M,\qquad |t|\le2Z,\qquad q\mid kp+t.
 \tag{R1}
```

Se consideran ambos órdenes. Para cada $`p`$ hay $`O(MZ/p)`$ posibles $`q`$, porque $`kp+t`$ es no nulo de módulo menor que $`X_0^2`$. Para el orden inverso se usa $`kp+t=k'q`$ y se amplía $`M`$ en $`2Z`$. El coste esperado de deshacer los extremos en la fila es $`\le n^{o(1)} M^2 Z^2/X_0^2`$, contando $`O(MZ)`$ posiciones, $`O(aMZ)`$ parejas y factor $`n^{o(1)}/(pq)`$.

Para los demás primos excluimos los extremos de contactos repetidos por una misma pareja en la fila. Si no se repite ninguna clave al pasar de un contacto a otro, el coste esperado es a lo sumo

```math
 n^{o(1)} M^2 Z^2\left(\sum_{p\in P}p^{-2}\right)^2
 \le n^{o(1)} M^2 Z^2/X_0^2 .
```

Si solo se repite la clave de $`p`$, sus índices difieren en un múltiplo de $`p`$, incluso cero, por pertenecer a la misma línea del mismo bloque. Quedan $`O(M^2Z^2/p)`$ posibilidades, suficientes para absorber el factor $`p`$ perdido. Si se repiten ambas claves las diferencias son múltiplos de $`p`$ y de $`q`$ respectivamente. Difieren entre sí en a lo sumo $`2Z`$, así que o dan (R1) o los contactos son idénticos. En total ambas podas cuestan en esperanza a lo sumo $`n^{.992+o(1)}`$ puntos, ya que $`.630+2\cdot .049-.736=-.008`$ y $`\sum_r M=O(n)`$.

### 6.3. Vecinos en dos filas

Prohibimos que dos centros de filas distintas a distancia física $`\le K`$ vean una misma etiqueta de $`P`$ en sus ventanas de radio $`J`$ en índices, salvo la coincidencia de ambos centros con el mismo sitio visitado. Por el recorte de extremos de bloque, los centros que pueden ver aciertos se quedan en los bloques de los aciertos. Por los huecos físicos, los dos centros están en la misma columna. Consideramos como cercanos incluso dos centros cuyos grupos reservados de $`D`$ enteros se acercan a distancia $`\le K`$, para cubrir cualquier separación posterior de líneas.

Cuando los puntos visitados en las dos ventanas son distintos, hay $`O(n^{1+o(1)}KJ^2)`$ comparaciones. Se usa el cálculo del §6.1 para puntos distintos, con coste esperado $`\le n^{.822+o(1)}`$. En caso de conflicto deshacemos ambos puntos visitados.

Cuando el punto visitado es el mismo, el desplazamiento de índices desde cada centro a él es el mismo $`h`$, pues las abscisas de los centros coinciden. Si $`h=0`$ es la excepción autorizada. En otro caso las dos líneas ya se cortan en el punto visitado, así que los centros están en dos puntos distintos de su columna. La permutación uniforme les da probabilidad $`O(K/B)`$ de cercanía física de sus grupos reservados. Hay $`O(NB^2D^2J)`$ pruebas, eligiendo punto visitado, líneas y $`h`$. El coste esperado de deshacer las coincidencias es $`\le n^{.7605+o(1)}`$.

Así por Markov podemos imponer simultáneamente todas las podas con el presupuesto citado. No se crean incidencias nuevas al separar puntos, pues se preservan los índices, se usaron grupos reservados para la cercanía de centros y dos sitios que podrían compartir etiqueta a distancia física $`\le G`$ en una misma columna solo precisan comprobarse si se conservan ambos sin separación.

## 7. Reparación exacta de los cupos

El total de las pérdidas de parejas causadas por las podas es $`\le n^{.996+o(1)}`$. Para cada fila sumar las pérdidas de parejas que la involucran. Retiramos las etiquetas $`r`$ con pérdida superior a $`\delta n/(100r)`$. Tienen masa recíproca total $`\le n^{-.004+o(1)}`$. Para ellas abandonamos la fila provisional, no los sitios ni las etiquetas de las demás filas. Se conserva el orden de cada fila no retirada.

Escribamos $`\gamma_r=1`$ si la fila fue retirada y $`\gamma_r=\delta`$ en otro caso. Antes de las reparaciones, a cada fila le quedan al menos $`.49\gamma_r n/r`$ posiciones por asignar. El número de parejas que le falta completar con todas las demás etiquetas es menor que $`.05\gamma_r n/r`$. En efecto, para una retirada la suma de sus metas es $`\le(a+b+o(1))n/r`$. Para las demás se suman los déficits iniciales, las podas y los cruces perdidos con las retiradas. La cuenta, dividida por $`\delta n/r`$, es

```math
 \le 4(a+b)+.01+o(1)\lt .05 .
```

Cada etiqueta $`p`$ tiene margen sobrado para completar todas sus parejas y su cupo total, pues lleva $`o(n/p)`$ posiciones y la suma de sus metas de parejas es $`(a+b+o(1))n/p`$.

### 7.1. Reparar las visitas de $`P,R`$

Reservar un intervalo físico nuevo de $`\lfloor n/4\rfloor`$ enteros, con $`G+1`$ huecos de separación. Para cada $`r`$ sucesivamente asignamos aquí

```math
 S_r=\lfloor\gamma_r n/(8r)\rfloor
```

sitios exclusivos de esa fila. En algunos pondremos exactamente una etiqueta de $`P`$, para reparar las parejas $`p,r`$. Al principio y al final de esta continuación de fila dejaremos al menos $`2J`$ posiciones sin etiquetas de $`P`$. De ese modo la parte posterior, que no aportará visitas, no introduce conflictos de vecinos. Se cubre igualmente la frontera con la parte inicial por los huecos en índices del §6.

Para justificar la elección, sortear los $`S_r`$ sitios sucesivamente entre enteros disponibles, excluyendo distancias físicas $`\le G`$ de los sitios ya elegidos en esta misma fila. Hay $`\gg n`$ candidatos en cada paso, pues $`\sum_r S_r\le(b+o(1))n/8`$ y $`G S_r=o(n)`$.

Para un $`p`$ fijo hay dos conjuntos de enteros a evitar. Se miran las apariciones ya asignadas en los bloques iniciales y en las continuaciones de filas anteriores. Dentro de la continuación en curso la propia selección de sitios ya da separación física superior a $`G`$.

- Los que disten $`\le G`$ de cualquier aparición anterior de $`p`$. Son $`O(G n/p)\le n^{.992+o(1)}`$.
- Los que disten $`\le K`$ de centros anteriores de otras filas que vean $`p`$ a distancia de índices $`\le J`$. Son $`O(KJ n/p)\le n^{.762+o(1)}`$, porque las visitas con esa etiqueta son a lo sumo $`\sum_r m_{pr}=O(n/p)`$. Los extremos sin aciertos garantizan que no falta por fijar ningún centro anterior capaz de ver un acierto ya puesto.

Se puede fijar la muestra de sitios de manera que, simultáneamente para cada $`p`$, los del primer conjunto en la muestra sean a lo sumo $`.05 S_r`$ y los del segundo a lo sumo $`n^{-.1}S_r`$. En efecto, las probabilidades condicionales de caer en ellos son $`\le n^{-.008+o(1)}`$ y $`\le n^{-.238+o(1)}`$ en cada extracción. Si las probabilidades condicionales son $`\le u`$, la probabilidad de al menos $`l`$ aciertos es a lo sumo $`\binom{S_r}{l}u^l`$ por unión sobre posiciones. En ambos casos la cota da ahorro exponencial en una potencia de $`n`$.

Ordenar los sitios elegidos e insertar una por una las etiquetas de $`P`$ que faltan. Para colocar $`p`$ se evitan las posiciones ya usadas para reparar, a lo sumo $`.41S_r`$, los dos márgenes, las posiciones prohibidas del primer conjunto y los índices a distancia $`\le J`$ del segundo. Esto último cuesta $`o(S_r)`$. Para conservar los recortes internos de cada fila se evita además lo siguiente, con $`M=m_r`$.

- Las posiciones a distancia de índices $`\le G`$ de otra aparición de $`p`$, a coste $`O(GM/X_0)=o(S_r)`$.
- Los vecinos a distancia $`\le Z`$ de cualquier etiqueta $`q`$ prohibida por (R1) con $`p`$, o que ya tenga un contacto con $`p`$. Hay $`O(n^{o(1)}MZ/X_0)`$ etiquetas de estos tipos, usando el número máximo de apariciones de $`p`$, el recuento por divisor y el grado máximo. El coste es $`O(n^{o(1)}M^2 Z^2/X_0^2)=o(S_r)`$.

Dos nuevos contactos con la misma $`q`$ serían imposibles pues las apariciones de $`q`$ están separadas por más de $`2Z`$ en índices. Esta inserción concluye la reparación de todas las visitas con un sitio nuevo por coincidencia faltante.

### 7.2. Otras parejas y tamaños individuales

Por cada coincidencia faltante de dos etiquetas de la misma franja, poner un nuevo sitio de solo esas dos. Completar luego todos los tamaños individuales con sitios de una sola etiqueta. Usar otro intervalo físico de longitud $`\lfloor n/4\rfloor`$, separado también por más de $`G`$. Sobran plazas por las longitudes totales $`(a+b+o(1))n`$. Para asegurar la separación física, ordenar los sitios y los huecos minimizando las infracciones. Si hubiera una, mover uno de sus sitios a un hueco libre sin ninguna de sus dos posibles etiquetas a distancia $`\le G`$. Solo se excluyen por proximidad $`O(G n/X_0)=o(n)`$ huecos. Esto contradice la mínima elección.

Los sitios nuevos no incorporan ternas. Los recuentos se cumplen con los redondeos concretos de las clases que se habían fijado. El número de sitios de reparación con dos etiquetas es $`o(n)`$ por §4 y el coste de las podas y retiradas. Para el exceso de los bloques originales basta observar que el número de puntos de columnas marcadas es $`O(\rho NB^2)`$ por Chernoff, su carga de $`R`$ es a lo sumo $`O(D\rho NB^2)=o(n)`$, y toda la de $`P`$ es $`O(n/D)`$. Esto da $`W=o(n)`$.

## 8. Verificación de los retornos y del límite

En las filas no retiradas siguen presentes todas las posiciones de los bloques iniciales en sus propios índices. Retirar una etiqueta de otra fila no cambia qué etiquetas de $`P`$ están en dichos sitios. Se han perdido $`\le n^{.996+o(1)}`$ visitas entre las podas y las filas retiradas, pues cada fila retirada tenía a lo sumo $`\sum_p m_{pr}=O(n/r)`$ visitas. Las ventanas interiores de líneas de §5 cambian así en $`o(V)`$ de energía por la estimación de variación del mismo apartado y la pérdida directa de las filas retiradas. Las demás ventanas contribuyen cantidades no negativas. Queda probada la condición 4.

Por §5, en casi todas las visitas anteriores a la poda $`d/(aD/b)`$ está arbitrariamente cerca de uno. En efecto, donde $`|d-m_0|>\epsilon m_0`$ y hay aciertos, se cumple $`d\le(1+1/\epsilon)|d-m_0|`$. Las únicas incidencias restantes donde $`s`$ pudo disminuir desde $`D`$ sin desaparecer el sitio corresponden a sitios de filas retiradas, cuyo coste en visitas incluso contando las demás filas concurrentes es $`\le n^{.996+o(1)}`$. La reparación añade $`o(V)`$ visitas. Se obtiene la condición 2.

En la parte de los retornos completos del §3, quitar un acierto de $`p`$ puede inutilizar a lo sumo $`2U+1`$ orígenes antes correctos en su propia fila, pues debe quedar a distancia múltiplo de $`p`$ dentro del radio $`pU`$. Las pérdidas siguen siendo $`o(V)`$. Esto demuestra la condición 3 con todos los huecos exigidos.

La condición 5 para vecinos resulta de §§6–7. Para realizar los contactos de una pareja con un solo contacto se fijan las dos clases por sus posiciones. Un segundo contacto aritmético daría (R1) restando ambos pares de índices. Las dos apariciones de $`p`$ no podrían coincidir porque $`q>2Z`$. Para una tabla vacía, dos clases de índices independientes uniformes producirían $`O(M Z/(pq))=o(1)`$ contactos en esperanza, de modo que alguna elección tiene cero.

Finalmente, condicionadas las líneas de cada bloque, la secuencia de marcas en los índices iniciales de una fila es independiente Bernoulli de parámetro $`\rho`$. Esto usa que un primo de $`R`$ tiene a lo sumo una línea por bloque. Para probar una propiedad simultánea probamos primero que tiene alta probabilidad antes de todas las selecciones. Si $`\lambda=\log(1/\rho)`$, en una progresión prefijada de longitud $`l\ge 20\log n/\sqrt{\lambda}`$ la probabilidad de ver al menos $`l/\sqrt\lambda`$ columnas marcadas es a lo sumo

```math
 2^l\rho^{l/\sqrt\lambda}\le n^{-10}
```

eventualmente. Hay a lo sumo $`n^4`$ elecciones de fila, inicio, paso y longitud. Tras las podas solo se pierden marcas útiles. En las continuaciones no hay sitios de la fila con $`d\ge2`$. Una progresión cruza el corte de una fila en a lo sumo un punto de transición, y la parte inicial, si no alcanza la longitud de prueba, cuesta $`o(\log n)`$. Esto prueba 6.

**La restricción genuina que falta.** En una fila real, los índices de $`p`$ forman una progresión de longitud $`n/(pr)+O(1)\gg n^{.260}`$. Si $`W=o(n)`$, las visitas con $`d=1`$ son a lo sumo $`W`$. Luego, para cada $`\epsilon>0`$, las progresiones donde la proporción de $`d\ge2`$ es menor que $`1-\epsilon`$ aportan a lo sumo $`W/\epsilon=o(V)`$ visitas. En el modelo sucede lo opuesto incluso permitiendo elegir de nuevo la clase de índices para cada pareja y fila. La concordancia global de esas elecciones con las visitas anotadas, por posición y etiqueta, es $`o(V)`$, por 6 para los sitios con $`d\ge2`$ y el mismo coste $`W`$ para los de grado uno.

Este límite se refiere al sorteo de la máscara de columnas. No demuestra una cota para las progresiones genuinas a partir del tamaño de su soporte. El ensayo que separaría ambos casos es comprobar las densidades simultáneas de la **misma** máscara en progresiones largas de muchos pasos, manteniendo las clases auténticas entre filas.

## 9. Fuentes y alcance

La reparación de cupos y ternas se inspira en el [modelo anterior de celdas](../../../../erdos/688/research/packets/compatibilidad_listas/d/modelo.md). Los controles de vecindad y del vector (R1) responden a [A](../../a/informe.md). El contraste de las ventanas locales parte de [C](../../c/informe.md). La prueba de emparejamiento se incluye completa. Son pruebas escritas de un límite de método. Ninguna construcción de este informe se usa como cobertura del problema de Erdős.

**Reproducción.** Ejecuté [el control](control.py) desde este directorio.

```bash
python3 -B -I control.py
python3 -B -I -O control.py
python3 -B -I control.py --self-test
python3 -B -I -O control.py --self-test
```

Los dos primeros modos dan `CONTROL_OK 1438398 16 1024 4926 576` y código cero. El primer entero es la cota racional por millón del §5 redondeada hacia abajo. Se acotan los logaritmos por sus series alternas y cada exponencial por el Taylor impar tras dividir el argumento por 32 y elevar el resultado a la potencia 32. Se prueban 16 identidades binomiales, los 1024 sorteos posibles de una ronda de emparejamiento con dos pendientes y 4926 ventanas de retornos de un bloque de prueba, donde 576 parejas de fila y primo cambian de fase. Omitir el segundo control de pendiente da `VIOLATION: ignorar la segunda pendiente permite dos fases` y código 10 en ambos modos. Los controles son finitos y no sustituyen las pruebas asintóticas. No he ejecutado Lean.
