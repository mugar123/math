# Arbitraje interno B-52 sobre CRIBA.md

Revisión de la versión leída el 25 de diciembre de 2026 a las 23:18 UTC. Solo se usó la nota matemática solicitada. El cálculo exacto y los ejemplos se construyeron por separado. Se presume el teorema clásico de Mertens para primos, y para la familia de contraejemplos se usa el teorema de los números primos.

**Dictamen.** El paso de los pesos de triples en C falla si m<C. La conclusión sobre el centro racional se recupera corrigiendo la definición de t. La cota por predictores D y la tabla global resisten esta revisión. La primera fila global admite incluso 0,0007 n como cota inferior estricta. No se prueba la unión local general ni se descarta la cobertura global en el corte 9/25. Es una revisión interna de la misma familia OpenAI.

## 1. Contraejemplo al paso intermedio de C

Sea ρ=13/100. Fijemos C=2, d=1, L=10⁶, q₁=60013, q₂=60017, q₃=60029 y Q=q₁q₂q₃=216212465466409. Tomemos a=1−Q y en cada primo de la franja la clase de a. Se admite S igual a la franja entera. Se verifica
$$
 L^{119/50}<Q,\qquad \max_{1≤x≤L}|x-a|=Q+L-1≤2L^{119/50}.
$$
En x=1 inciden exactamente los tres primos indicados y m=1. Para uᵢ=log(qᵢ)/log L−3/4, resulta ∑uᵢ>ρ. La definición original t=max(0,log(m/C)/log L) da t=0. Los tres términos 2/3−uᵢ/ρ son positivos y su suma es 2−∑uᵢ/ρ<1. El [control](verificar.py) verifica las potencias y la primalidad por aritmética entera.

El defecto persiste para todo L entero suficientemente grande. Basta elegir tres primos distintos en $(L^{119/150}, (11/10)L^{119/150})$, posibles por el teorema de los números primos, y mantener a=1−Q. Su producto está entre L^(119/50) y 1,331·L^(119/50). Las tres uᵢ tienden a ρ/3, de modo que siguen contribuyendo los tres pesos. Aunque fallan las desigualdades intermedias, este ejemplo no refuta el resultado final sobre |V|.

## 2. Dos estimaciones uniformes

En lo que sigue X=L o n, y g(d)=d/φ(d) para enteros d positivos.

**Criba.** En N índices consecutivos sean admisibles los j tales que Dj+B, con D≠0, no tiene divisor primo ≤√N ajeno a D. Para z=√N/(log N)², consideremos las frecuencias reducidas de denominador h≤z libre de cuadrados y coprimo con D, incluyendo h=1. Si S representa los índices admisibles y c es la raíz de la forma módulo h, cada j−c es unidad. La suma de Ramanujan de ese argumento vale μ(h) por factorización. Cauchy da entonces una masa de cuadrados al menos |S|²/φ(h) sobre esas frecuencias. Por otra parte, al agrupar la suma armónica hasta z por radical, los términos de radical h aportan como máximo ∏_{p|h}1/(p−1)=1/φ(h). Al separar de cada h la parte que divide al radical de D se acota la suma sin restricción por g(|D|) veces la suma restringida. Por tanto la suma restringida es ≥log z/g(|D|).

Dos frecuencias están separadas en el círculo al menos por z⁻². Para cada frecuencia hay a lo sumo dos vecinas en cada anillo de radios j/z² a (j+1)/z², tomando intervalos semiabiertos en cada sentido. La serie geométrica limita las entradas correspondientes de Gram por O(z²/j). La diagonal es N y el resto de cada fila suma en módulo O(z² log(2z)). Por la desigualdad de la norma matricial o Gershgorin, la masa total de cuadrados es ≤(N+O(z² log(2z)))|S|. De aquí
$$
 |S|≤\left(2+O\left(\frac{\log\log N}{\log N}\right)\right)g(|D|)\frac{N}{\log N}.
$$
No se acota D para este paso. Se criban conjuntamente ambos signos de la forma.

**Media armónica.** Si d≤X^A, A fijo, y log M≥(log log X)^4, la medida con átomos g(d)/(m log M) en log m/log M para m≤M y (m,d)=1 tiene función de distribución en [0,1] igual a u+O_A((log log X)³/log M). En efecto, por inversión de Möbius, para h|d libre de cuadrados el término armónico de múltiplos de h se reemplaza por u log M/h con error O((1+log h)/h), incluso si h>M^u. Las contribuciones principales dan el factor 1/g(d). Los errores absolutos antes de normalizar suman
$$
 O\left(\prod_{p|d}(1+1/p)\left(1+\sum_{p|d}\frac{\log p}{p}\right)\right).
$$
El producto es ≤g(d). Hasta log X, Mertens da g=O(log log X) y ∑log p/p=O(log log X). Para los divisores primos mayores, ∑log p≤A log X da ∑log p/p≤A y el producto cuesta O_A(1). El g(d) adicional en la normalización deja el error afirmado. En particular la convergencia es uniforme en d y en M, incluso en u=0. La integración por partes da la misma aproximación multiplicada por una constante de variación para funciones fijas de variación acotada.

## 3. Reparación del centro racional

Se conserva **t=log(m/C)/log L con su signo**. En un triple, la altura da exactamente ∑uᵢ+t≤ρ y t<ρ porque cada uᵢ>0. Entonces la suma de las partes positivas de 2/3−uᵢ/(ρ−t) es al menos 2−∑uᵢ/(ρ−t)≥1. No se necesita un error aditivo en esta desigualdad.

Al excluir un posible cero de dx−a se pierden a lo sumo O(L^0,99) incidencias. Las demás posiciones tienen como máximo tres etiquetas del conjunto S, ya que el producto de cuatro excedería L³. Sea T el número con tres etiquetas en S después de la exclusión. Al contar incidencias se obtiene
$$
 2|V|≥L\sum_{q\in S}1/q-T-o(L).
$$
Fijados q y m, los valores admisibles están en una sola clase módulo qm, pues (qm,d)=1 por coprimalidad de a,d. Si el peso es positivo se tiene u<2(ρ−t)/3 y en particular u+t≤ρ. El número de candidatos es
$$ N=L/(qm)+O(1)≥C^{-1} L^{1/4-ρ}+O(1),\qquad 1/4-ρ=3/25. $$
La forma dividida por qm tiene pendiente d, y su valor absoluto en un triple es producto de dos primos mayores que L^(3/4), ambos mayores que √N. Se aplica la criba. El redondeo en N introduce o(1) relativo uniforme, y log N/log L difiere de 1/4−u−t en O_C(1/log L). Este último denominador permanece ≥3/25. El límite de altura en ambos extremos da d≤2CL^(119/50)/(L−1)=O_C(L^(69/50)).

Para la suma en m se usa la media armónica con M=X=L. La banda negativa de t equivale a m<C, y aporta O_C(g(d)/log L)=o(1) tras normalizar, uniformemente en d. La traslación restante por log C/log L tiende a cero. La suma en q puede extenderse a todos los primos de la franja al retirar restricciones en la mayorante positiva. Por Mertens su medida ∑(1/q)δ_u converge a du/(3/4+u). Ambas medidas tienen masa acotada y los errores de los intervalos fijos son uniformes en d. Su producto integra el peso extendido por cero fuera de t<ρ y u<2(ρ−t)/3. Basta aproximar por rectángulos fijos, aislando el vértice (0,ρ) en uno de área arbitrariamente pequeña. El integrando es acotado y en el resto se aplica continuidad por partes. Por tanto
$$
 \frac TL≤\int_0^ρ\int_0^{2(ρ-t)/3}
 \frac{2(2/3-u/(ρ-t))}{(3/4+u)(1/4-t-u)}\,du\,dt+o(1).
$$

Al sustituir t=ρ(1−z), u=2ρzy/3 y mayorar el primer recíproco por 4/3 se obtiene el factor 128ρ²/27 y la integral de z(1−y)/(1−4ρ(1−z+2zy/3)) en el cuadrado unidad. El control expande la potencia k de 1−z(1−2y/3) por el binomio e integra los monomios. Para k de 0 a 17 contrasta los coeficientes con la forma positiva obtenida expandiendo (1−z)+2zy/3. El resto de la integral es ≤(4ρ)^18/(4(1−4ρ)) porque la base está entre 0 y 1. Así el coeficiente superior de T es a lo sumo <!-- const:T -->1589470998715851820525898891573806673766613/58121656798977698053931817412376403808593750<!-- /const -->. Después de restar como máximo 1/20000 de masa recíproca y dividir por dos resulta |V|/L≥<!-- const:C -->0,12511721<!-- /const -->+o(1), suficiente para la desigualdad estricta de C.

## 4. Predictores por bloques

En el problema local la longitud de fila es ≤L^(1/4)+1 y r>L^(3/4). En el problema global es ≤n^(7/25)+1 y r>n^(9/25), ya que cada producto pq supera n^(18/25). El paso de la fila completa es unidad módulo r al ser r distinto de sus etiquetas. Por tanto un mismo r incide a lo sumo una vez en la fila, propiedad heredada por cualquier bloque. Las filas completas tienen longitudes al menos ⌊L^(1/100)⌋ y ⌊n^(1/1000)⌋ respectivamente. En particular la condición de longitud mínima para los bloques es realizable asintóticamente.

Se asigna un solo testigo r a cada acierto. Con menos de dos aciertos el coste es o(M) uniforme. Dados dos índices distintos, sus valores de H tienen módulo ≤X M^β. Por diferencia se deduce |A|≤2X M^β y luego |B|≤3X M^(1+β). Los r que dividen c=mcd(A,B)>0 son O(1), por la altura polinómica en X y la cota inferior r>X^α con α fijo positivo. Cada uno se pierde una sola vez. Si A=0 todos son de este tipo. Si A≠0 se divide por c. En los aciertos restantes c divide al cofactor porque (r,c)=1. Queda una forma primitiva Dt+E con 1≤|D|≤2X M^β y un nuevo cofactor m≤M^β coprimo con D.

Para cada m existe una sola clase modular de t y, en ella, la forma dividida por m tiene pendiente D y recorre N_m=M/m+O(1) índices consecutivos. En los aciertos el módulo del valor es primo r>M, luego se puede aplicar la criba sin separar signos. El mínimo N_m crece al menos como M^(1−β)−1. Se tienen uniformemente N_m=(M/m)(1+O(M^(β−1))) y log N_m=log(M/m)+O(M^(β−1)). Si P es el total de aciertos, al dividir por M y usar la media armónica resulta
$$
 P/M≤(2+o(1))\frac{g(|D|)}{\log M}
 \sum_{m≤M^β,(m,D)=1}\frac{1}{m(1-\log m/\log M)}+o(1)
 =2\log\frac{1}{1-β}+o(1).
$$
El error tiende a cero uniformemente hasta para β en un compacto de [0,1). En efecto la función restringida tiene variación acotada uniformemente y log M≥(log log X)^4. El término O(1) por bloque también es uniformemente o(M). Los errores relativos se suman ponderados por las longitudes de bloques. No se exige que las elecciones se hayan fijado con anterioridad a los residuos. Para un número fijo de predictores basta sumar el coste. La condición ∏(1−β_j)≥19/25 lo deja a lo sumo en 2 log(25/19)+o(1).

Localmente la suma de longitudes es (log(33/25)+o(1))L por Mertens y el error O(L^0,99) de extremos. Los aciertos se restan de esa cantidad y ∑U_x≤|V|+∑(U_x−1)_+. Queda una cota inferior del cociente de esta última suma por L de <!-- const:D -->0,12524698<!-- /const -->+o(1). Para violar la unión de 1/8 se precisa el exceso indicado en la nota para toda elección admisible de predictores.

## 5. Ciclos y núcleos en una posición

Sea z=999/1000. Cada par p<q de primos con n^(9/25)<p y pq≤n^z aporta n/(pq)+O(1) posiciones por el resto chino. Hay a lo sumo n^z pares, por unicidad de la factorización del producto. La medida de log p/log n con pesos 1/p converge por Mertens en intervalos fijos al peso dx/x. El triángulo x≥9/25, x<y, x+y≤z tiene frontera de medida cero. Por tanto el coeficiente de la suma de aristas antes del borrado es
$$
 I=\int_{9/25}^{z/2}\log((z-x)/x)\,dx/x
   =\int_0^h\frac{2\operatorname{atanh}(v)}{1-v}\,dv,
 \qquad h=1-\frac{18}{25z}.
$$
El control usa la suma de dos términos positivos de atanh y seis de la serie geométrica. Da I≥<!-- const:I -->945142174375565133241/9669379574180972233980<!-- /const -->, mayor que 0,0977. Tras las predicciones queda un total de al menos n·(1+2 log(1−β))I+o(n) aristas. Para todas las β de la tabla el factor es positivo.

En la posición x se conservan todos los d_x vértices, incluidos los aislados. Bajo cobertura d_x≥1. Si E_x es el número de aristas restantes, la dimensión del espacio de ciclos en esa posición es E_x−d_x+componentes, al menos E_x−(d_x−1). Para el núcleo de grado mínimo k+1, se elimina cada vez un vértice de grado ≤k. Si solo queda un vértice, no aporta aristas. La pérdida total es ≤k(d_x−1), también cuando se detiene antes. No se forma un grafo común sobre posiciones distintas.

La suma de d_x−1 es (log(25/9)−1+o(1))n, pues al sumar las longitudes de clases el error es O(π(n))=o(n). El coeficiente inferior buscado para cada suma, antes del o(1), es al menos (1+2 log(1−β))I−k(log(25/9)−1). Las siguientes cifras son redondeos por defecto del control exacto.

| β | Suma dividida por n | Cota inferior del coeficiente |
|---|---|---|
| 8/25 | Rangos de ciclos | <!-- const:ciclo8 -->0,00070079<!-- /const --> |
| 6/25 | Rangos de ciclos | <!-- const:ciclo6 -->0,02244449<!-- /const --> |
| 6/25 | Aristas de núcleos de grado 3 | <!-- const:nucleo3 -->0,00079325<!-- /const --> |
| 1/8 | Aristas de núcleos de grado 4 | <!-- const:nucleo4 -->0,00668786<!-- /const --> |
| 1/20 | Aristas de núcleos de grado 5 | <!-- const:nucleo5 -->0,00111348<!-- /const --> |

Con U huecos se sustituye d_x−1 por su parte positiva. La suma aumenta en U, así que las cotas se reducen en kU/n. No se deduce que haya linealmente muchas posiciones con ciclos ni que tales ciclos enlacen posiciones.

## 6. Reproducción

Ejecutar en este directorio, con Python 3.10 o posterior y biblioteca estándar, en dos procesos distintos.

~~~sh
python3 -O verificar.py --self-test
python3 -O verificar.py
~~~

El primero aplica exactamente la definición truncada de t al ejemplo de §1. Comprueba los supuestos, que los tres pesos son positivos y que falla la suma mínima. Sale con 10 e imprime VIOLATION: en suma_pesos_menor_que_uno. El segundo restaura el valor con signo sobre el mismo ejemplo y sale con 0 y CONTROL_OK. Las comparaciones logarítmicas del ejemplo se convierten en potencias de enteros. Para las demás constantes se encierra log x mediante los 24 primeros términos de 2 atanh((x−1)/(x+1)), con resto superior 2t⁴⁹/(49(1−t²)) donde t=(x−1)/(x+1). Se usa el extremo inferior para aportes positivos y el superior para los que se restan.

El [verificador](verificar.py) también recorre todos los grafos simples etiquetados con 1 a 6 vértices, incluidos los de vértices aislados. Calcula el rango por eliminación sobre el cuerpo de dos elementos y los núcleos por poda simultánea hasta estabilizarse. Los 33.867 grafos son un contraste finito de las desigualdades combinatorias. El paso a cualquier tamaño está demostrado en §5. Los decimales de la salida no intervienen en las decisiones. La opción --emitir actualiza las constantes del manuscrito.
