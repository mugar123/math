# Dos alcances del argumento de centros

Se usan las definiciones de [centros.md](centros.md). La primera parte trata los propios bloques de la premisa V. La segunda conserva la deriva pequeña en una variante suficiente para W.

## 1. Cualquier pareja de bloques, incluso consecutivos

Con las escalas originales, fijemos **arbitrariamente** I,J de m etiquetas cada uno, todos sus residuos, un representante (p,r) por posición de X y una clase por q de T. Se mira en cada consulta la nube de puntos (pr,x). Omitir los q que identifican dos productos distintos cuesta O(m⁶)=o(N) incidencias, por el argumento de centros §5. Para los demás q, las abscisas son distintas módulo q.

**Rectas con muchas etiquetas.** La suma, sobre q, de las posiciones distintas cubiertas por rectas que usan al menos 40√m etiquetas distintas en la consulta es O(|X|). La constante no depende de la elección de las clases ni de la de los representantes.

Para comprobarlo, cada recta que contenga al menos dos puntos se escribe
$$ D x = A pr + B,\quad D>0,\quad \gcd(D,A,B)=1 . $$
La recta no es vertical porque un par da como máximo un x en la consulta. Tampoco es horizontal por la elección de posiciones distintas. Tomando diferencias obtenemos D≤n^(2v), |A|≤n y |B|≤2n^(1+2v). El primo q no divide D y sí divide A, porque las abscisas son distintas módulo q. Luego el centro C=B/D reducido comparte la clase de q. Para cada etiqueta s en la recta, s divide D a_s−B. Si s divide D, también divide B y entonces no divide A, por primitividad. Por lo tanto s divide **todas** las abscisas de la recta. No puede haber dos etiquetas así, porque obligarían a repetir el mismo producto en todos los puntos. Todas las etiquetas salvo a lo sumo una pertenecen al soporte del centro reducido y en cada punto al menos una etiqueta pertenece al soporte.

Dos centros distintos comparten a lo sumo siete etiquetas para n grande. En efecto el determinante de los representantes tiene módulo ≤4n^(1+4v) y ocho primos de la banda tienen producto mayor. Entre los centros de las rectas consideradas cada uno tiene al menos 40√m−1 etiquetas de soporte en I∪J. El argumento de Cauchy de centros §4 aplicado al universo de 2m etiquetas y J=7 da una suma de tamaños O(m). Para un centro y una etiqueta de su soporte hay como máximo m filas relevantes y n/(PR)+1 puntos por fila. Como la recta no es horizontal y pr>0, en ninguno de sus puntos es x=C. Cada punto se cobra O(1) veces por los divisores primos de Dx−B usando la fracción reducida del centro. Esto da el resultado, incluso para la unión de todas esas rectas en cada consulta.

**Centro común de entrada.** Si todas las clases de I,J son las de un mismo racional a/e reducido de altura ≤n^F, con F fijo, la conclusión se refuerza. Para cualquier d fijo, incluso las gráficas x=f(pr) de polinomios racionales de grado ≤d que tengan al menos H(d,F) posiciones en la consulta contribuyen en total O_{d,F}(|X|). La clase consultada de q sigue siendo arbitraria.

En efecto, para una de esas gráficas se recupera f mediante d+1 de los productos distintos. Se escribe f=U/D con coeficientes enteros de altura ≤n^B para alguna constante B(d), por Lagrange, y q no divide D por la exclusión de colisiones modulares. El polinomio U−D b_q se anula en d+1 abscisas distintas módulo q. Por tanto q divide U(0)−D b_q. Para cada etiqueta s de la gráfica se cumple s|D a−eU(0), por la condición del centro de entrada. La cantidad entera de la derecha tiene módulo ≤2n^(B+F). Si se usan más de (B+F+1)/u etiquetas debe ser cero. Basta elegir H(d,F) mayor que d+1 y que el cuadrado de ese cociente. Así U(0)/D=a/e y q comparte la clase del centro de entrada. En toda consulta con esa clase, cada x diferente de a/e se cobra solo O_F(1) veces por los divisores de ex−a. La posible posición del propio centro cuesta a lo sumo |T| en total. Esto prueba la afirmación.

El mecanismo más simple de alineación, elegir todas las clases por un centro entero A dentro de [1,n] y consultar siempre su clase, da exactamente una posición por q. En efecto prq>n y cualquier x contaría con x≡A módulo prq. La existencia de m² aristas concurrentes en un grafo de consulta no refuta V, que suma **posiciones**. Si los máximos eligieran otras clases y violaran V con esta entrada, tendrían que hacerlo sobre incidencias que no se agrupen en las gráficas ricas anteriores. Estos argumentos no acotan las gráficas con pocos puntos cuando hay muchas de ellas.

## 2. Muestras con deriva pequeña para la transferencia

En esta parte se cambia la escala. Escribamos T,A,B para bandas de exponentes (0,3690 a 0,3692), (0,3694 a 0,3696) y (0,3698 a 0,3700), con extremo izquierdo abierto y derecho cerrado. Tomamos η=0,3692, δ=0,0001, N′=n^η y m′=⌈√(PRN′/n)⌉. El tamaño de prueba sigue dominando a cada q de T y m′²=n^{a+b+η−1+o(1)} en las celdas P=n^a, R=n^b. Las tres bandas tienen masa recíproca asintótica positiva. Tanto m′⁴ como m′⁶ son o(N′), por las cotas extremas de los exponentes.

Para cada pareja de celdas se divide cada una en subintervalos de ancho a lo sumo W=m′² n^δ, completando todos salvo el último con ese ancho. Se descartan los que contienen menos de m′² n^(δ/2) primos. En la primera celda se pierden a lo sumo
$$
 (P/W+1)m′² n^{δ/2}=O(P n^{-δ/2})=o(P/\log n)
$$
primos, y análogamente en la segunda. Esto usa W=o(P) y W=o(R) y solo el teorema de los números primos en **celdas completas**. No presupone equidistribución en intervalos cortos.

Dentro de cada pareja de subintervalos conservados se repite el lema de centros con muestras de m′ etiquetas y h=10⁶BH. Las modificaciones son las siguientes.

* Para cualquier primo l de la banda, cada lado tiene a lo sumo un representante por clase módulo l, ya que W<n^u. Las relaciones de curvas modulares y ejes tienen tamaño O_d(M₁+M₂) en términos de las cuentas de los dos subintervalos. La de los denominadores auténticos tiene tamaño ≤(M₁+M₂)n^o(1). El coste por arista del emparejamiento en la unión de sucesos es ≤n^(−δ/2+o(1)) porque m′²/min(M₁,M₂)≤n^(−δ/2).
* En cada lado de tamaño M, el coste por etiqueta para un centro pequeño es O_d(m′/√M)≤O_d(n^(−δ/4)). Esta vez se usa el mismo M en numerador y denominador. La cuenta de los centros grandes es idéntica. Los exponentes 2BH−hδ/2 y 2B−hδ/4 son negativos. En particular vuelven a servir todas las uniones finitas de sucesos, uniformemente en la elección de las clases de los subintervalos.

Se mantienen así la eliminación de coste O_d(|X|) y el límite O_d(1) de incidencias por gráfica en el residuo para al menos la mitad de los pares de muestras. Las particiones aleatorias de cada subintervalo en bloques de m′ descartan menos de m′ primos sobrantes por subintervalo, una fracción o(1) de los conservados. Por esperanza se puede mantener al menos la mitad de los pares buenos en cada pareja de subintervalos si se elige la partición separadamente para esa pareja. Sigue sin repetirse ninguna pareja de etiquetas. La masa total relevante de pares permanece positiva, suficiente para centros §7.

Por último, para cualesquiera dos productos de un par de muestras,
$$
 \frac{n}{(PR)^2}|pr-p_0r_0|\ll \frac{n(P+R)W}{(PR)^2}
 \ll n^{η+δ}/P ≤ n^{-0,0001}.
$$
Se conserva por tanto la deriva relativa o(1) en el índice de las progresiones. **No** se ha conservado el diámetro de orden m log n. Al volver al ancho original, incluso un subintervalo con todos sus enteros primos contendría O(m log n)=o(m²) candidatos. La exclusión por muestreo de relaciones de tamaño lineal dejaría de ganar un factor por arista. Esta es la razón específica por la que la variante de deriva no demuestra V ni V′ con los bloques consecutivos originales.

El [control](verificar.py) prueba las desigualdades de escala para los cuatro pares de extremos a,b y los ocho grados indicados en centros.md. La dependencia de los exponentes de deriva y longitudes respecto de a,b es afín.

## 3. Por qué el control por gráficas no basta

Ni siquiera para entradas con centro común el máximo se tiene que alcanzar en la clase del centro. Como ejemplo elemental fuera de la parametrización de exponentes, tómense n=5000, I={17,19}, J={23,29}, q=31 y centro 1. Los productos tienen residuos 19,28,3,24, distintos. Solo el punto 1 comparte su clase con el centro. Pero 392=1+17·23 y 1973=1+4·17·29 comparten la clase 20 módulo 31.

Para **una sola consulta** es posible imponer un emparejamiento completo de m posiciones que corte todas las gráficas racionales de grado ≤d en menos de h posiciones. Se usan ahora los exponentes originales y se permiten residuos arbitrarios elegidos después de fijar I y J. Fijemos un emparejamiento perfecto de etiquetas y un primo q de T. Para cada par del emparejamiento tomemos independientemente un entero uniforme x en una clase fijada módulo q dentro de [1,n]. La probabilidad de una colisión de posiciones es O(m²q/n)=o(1). Para cualquier lista de h pares y cualquier gráfica que pase por los puntos asignados, la interpolación de centros §2 permite usar un par de polinomios de altura ≤n^B. Fijado ese par, cada posición correspondiente queda determinada, o la gráfica es inadmisible. Por unión, la probabilidad de que exista tal lista es
$$
 O_d\big(n^{2BH} m^h (2q/n)^h\big)=o(1),
$$
ya que 2BH+(0,055+v−1)h<0. Hay por tanto una elección de posiciones distintas con la propiedad requerida. Se fija en cada etiqueta el residuo de la posición de su par. El emparejamiento impide que una etiqueta reciba dos prescripciones y esas m posiciones pertenecen a la consulta. La afirmación de posición general se refiere al emparejamiento prescrito, no a todas las posiciones adicionales que puedan aparecer en X.

Este ejemplo no da una violación de V. El coste máximo m² de una consulta es o(|X|). La dificultad pendiente es forzar simultáneamente muchas consultas grandes conservando **las mismas** clases de las etiquetas y tratando el conjunto sin multiplicidades.
