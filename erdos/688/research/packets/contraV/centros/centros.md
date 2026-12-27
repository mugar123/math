# Concentraciones por centros y gráficas racionales

Resultado parcial para la vía de [ventanas](../../global/ventanas.md). Las clases de las celdas A,B son **arbitrarias**. La prueba permite muestrear bloques no consecutivos. Esto da una reducción adicional para W y no prueba V para todos los bloques consecutivos. Los [controles](verificar.py) son internos y finitos.

## 1. Enunciado

Fijemos un grado entero d≥1. Como en ventanas sean u=369/1000, v=370/1000, N=n^v. De dos celdas completas de primos de A y B con extremos inferiores P y R tomemos muestras uniformes independientes I,J sin reemplazo, de m=⌈√(PRN/n)⌉ primos cada una. Las clases a_p de todos los primos de ambas celdas se fijan **antes** de muestrear. El conjunto X es la unión de filas de paso pr en [1,n] prescritas por I,J.

En cada posición de X elegimos un par (p,r) que la representa. Para una consulta (q,b), con q en la banda disjunta T, se consideran los triples (p,r,x) de las posiciones representadas con x≡b módulo q. No se repite ningún par dentro de la consulta porque pqr>n.

**Lema.** Para n suficientemente grande, al menos la mitad de los pares de muestras tiene la propiedad siguiente, simultánea en la elección de representantes y de todas las clases b_q para q en T. Se pueden descartar incidencias (q,x) con coste total O_d(|X|) y, para cada q, los triples restantes cortan **cualquier gráfica**
$$
 x=F(p,r)/G(p,r),\qquad F,G\in\mathbb Q[U,V],\quad
 \deg F,\deg G≤d,\quad G(p,r)≠0,
$$
en O_d(1) puntos. Se permiten coeficientes sin cota previa y dependientes de todos los datos. El coste cuenta una posición tantas veces como consultas de las que se descarte.

Como consecuencia, si en cada consulta todos sus triples se pueden cubrir por B_q gráficas de esta clase, la suma de las cargas es O_d(|X|+∑B_q). Esto descarta, por ejemplo, como causa única de una violación creciente los perfiles con O(log n) gráficas por consulta, pues |T|≪N/log n y |X| es comparable a N. La asignación de clases en T puede consistir precisamente en las clases de carga máxima. El lema no da una cota para los triples restantes en posición general.

## 2. Interpolación con altura uniforme

Pongamos H=(d+1)(d+2)/2, B=4H(d+1) y h=30BH. Si una lista de triples con p,r≤n^v y x≤n se encuentra en una gráfica del enunciado, también se encuentra en una tal gráfica con F,G enteros de coeficientes de módulo ≤n^B. En efecto las ecuaciones F(p,r)−xG(p,r)=0 son lineales homogéneas en 2H incógnitas con coeficientes de módulo ≤n^(1+dv). Eligiendo un menor de rango máximo y multiplicando la base de soluciones de Cramer por su determinante se obtiene una base entera del espacio racional con entradas ≤(2H)! n^(2H(1+dv)). La condición G(p,r)=0 de cada punto excluye un hiperplano propio de coeficientes de combinación. Si hay s puntos, en la caja discreta {0,…,s} de cada coeficiente de combinación se puede evitar la unión de los s hiperplanos, por conteo al fijar todas salvo una coordenada. Como s≤m²<n, el resultado tiene la altura indicada. La misma conclusión vale para gráficas de una variable restringiendo una etiqueta. Para una gráfica polinómica se usa G constante desde el principio. Se divide el contenido común de los coeficientes.

Al cancelar factores comunes de F,G se obtiene una fracción coprima F₀/G₀ de altura n^O_d(1), con un representante integral que conserva los valores en los puntos originales. Una justificación elemental de la cota usa U=t, V=t^(d+1), sustitución inyectiva en los monomios de grado total ≤d. Por Gauss el factor común primitivo divide en enteros y los cocientes también son factores enteros de las especializaciones univariadas. El grado tras sustituir es O_d(1), el coeficiente principal de cada factor está acotado por el del producto y cada raíz tiene módulo ≤1+n^B por la cota de Cauchy. Las fórmulas de Viète dan la cota. Si F es cero se trata como función constante. El número de candidatos para el conteo seguirá siendo el de pares **antes** de cancelar, O_d(n^(2BH)).

## 3. Lo que excluye la muestra

Sean M₁,M₂ los tamaños de las celdas completas. Por el teorema de los números primos, para n grande están entre n^0,36 y n^v. También m≤2n^0,055. Una relación sobre las dos celdas con ≤n^(0,371+o(1)) pares tiene probabilidad a lo sumo
$$
 \left(n^{0,371+o(1)}\frac{m^2}{M_1M_2}\right)^h
 ≤ n^{(-0,239+o(1))h}
$$
de contener un emparejamiento de tamaño h dentro de la muestra. Basta enumerar h pares disjuntos y usar que la probabilidad de contener h etiquetas especificadas en cada lado es ≤(m²/(M₁M₂))^h. Se aplica a las siguientes familias de relaciones.

1. **Curvas modulares.** Para cualquier primo l en la banda y cada polinomio no nulo de grado ≤d sobre el cuerpo de l elementos, tomamos los pares donde se anula módulo l. Para cada p salvo a lo sumo d clases módulo l, hay a lo sumo d clases de r. Se usan también las clases excepcionales en el recuento. Cada clase contiene a lo sumo 1+n^v/l≤2n^0,001 representantes en una celda. El número de pares es O_d((M₁+M₂)n^0,001). Hay a lo sumo n^(v(H+1)) relaciones.

2. **Ejes de una gráfica polinómica.** Para cada polinomio integral F y constante integral D de la altura de §2, si F(0,V) no es constante, consideramos
$$
 F(0,r)≡D a_p\pmod p.
$$
Un coeficiente no constante no nulo de F(0,V) tiene O_d(1) divisores primos en la banda. Fuera de esos p hay a lo sumo d clases de r módulo p. Se obtienen O_d(n^0,371) pares. Se incluye el eje intercambiado F(p,0)≡D a_r módulo r. La uniformidad en las clases proviene de que se fijan antes del muestreo y la cota por p no depende del valor de a_p.

3. **Denominadores auténticos.** Para cada par integral F,G de §2 cuya fracción reducida tiene denominador no constante, tomamos los pares en que su valor es entero y está definido. Si G₀ depende de V, usamos el resultante no nulo
$$
 D_0(U)=\operatorname{Res}_V(F_0,G_0).
$$
Es no nulo por coprimalidad sobre el cuerpo de funciones racionales en U. Tiene grado O_d(1) y coeficientes de altura n^O_d(1) por el determinante de Sylvester. La identidad de Bézout del resultante, obtenida con la adjunta de la misma matriz, tiene coeficientes enteros polinómicos. Si F₀ es independiente de V, se puede usar directamente F₀(U) en lugar del resultante. Salvo O_d(1) valores de p, D₀(p)≠0 y G₀(p,V) sigue siendo no constante. La integridad exige G₀(p,r)|D₀(p). El número de divisores de un entero no nulo de módulo n^O_d(1) es n^o(1) uniformemente, por la cota elemental τ(k)≪_ε k^ε para cualquier ε fijo positivo. Cada divisor con signo da a lo sumo d valores de r. La otra variable se trata igual si G₀ solo depende de U. Se obtienen n^(v+o(1)) pares. Los G que se reducen a un denominador constante se tratarán por interpolación polinómica separada.

Para las tres familias juntas bastan O_d(n^(2BH)) relaciones. El exponente en la cota por emparejamiento es <!-- const:curva -->-239/1000<!-- /const --> por arista salvo o(1), y 2BH−0,239h<0. Así, con probabilidad 1−o(1), ninguna relación enumerada tiene tal emparejamiento. Para una **estrella** de triples con una etiqueta fija se necesita la versión univariada de 3. La interpolación se rehace en la variable libre y el resultante no nulo es ahora un entero fijo por candidato, de módulo n^O_d(1). El conjunto de etiquetas libres que producen valores enteros tiene tamaño n^o(1). La probabilidad de que incluya h etiquetas muestreadas es ≤n^((−0,305+o(1))h), suficiente para los mismos O_d(n^(2BH)) candidatos. No se necesita un factor por la etiqueta fija porque se enumeran ya todos los pares univariados de la altura requerida.

## 4. Centros compartidos por muchas etiquetas

Un centro es un racional C=a/e reducido, e positivo, con |a|,e≤n^B. En cada celda llamamos soporte del centro a los primos s con e a_s≡a módulo s y escribimos s_C para su tamaño en esa celda. Dos centros distintos comparten a lo sumo J=⌈(2B+1)/u⌉ etiquetas, pues cada primo común divide un determinante entero no nulo de módulo ≤2n^(2B).

En una celda de M primos diremos grande a un centro si s_C≥2√(JM). Si hay k centros grandes y S es la suma de sus tamaños, Cauchy sobre las multiplicidades de etiquetas da
$$ S^2/M≤S+Jk^2≤S+S^2/(4M). $$
Luego S≤4M/3. La suma de los tamaños de sus soportes muestreados tiene esperanza ≤4m/3. Por Markov, en ambos lados juntos la suma de esos tamaños, calculada con los centros grandes propios de cada lado, es ≤16m salvo probabilidad ≤1/6.

Para los demás centros, la probabilidad de que uno fijo aporte h etiquetas muestreadas en una celda es a lo sumo
$$
 (2\sqrt{JM}\,m/M)^h ≪_d n^{-0,12h}.
$$
Aquí usamos incluso las cotas separadas M≤n^v en el numerador y M≥n^0,36 en el denominador. El exponente por etiqueta es <!-- const:centro -->-3/25<!-- /const -->. Hay O(n^(2B)) racionales candidatos y 2B−0,12h<0. Con probabilidad 1−o(1), ningún centro pequeño alcanza h etiquetas de la muestra. Juntando §3 y §4 se satisfacen todas las condiciones con probabilidad superior a 1/2 para n grande.

## 5. Qué implica una concentración en una gráfica

Fijemos una muestra que satisface esos controles. Se descartan por completo las consultas de primos q que identifican módulo q dos productos pr distintos. Hay O(m⁴) tales primos por factorización de las diferencias de módulo ≤n^(2v). Por pqr>n, cada consulta tiene a lo sumo m² posiciones. El coste total es O(m⁶)=o(N) pues 6·0,055<v. Para los otros q tampoco se identifican dos etiquetas de un mismo lado al reducirlas módulo q.

En una consulta restante usamos un solo representante por posición y formamos el grafo bipartito de los triples. Consideremos una gráfica racional de grado ≤d que contiene entre sus triples un emparejamiento de tamaño h. Por §3.3 y la interpolación de §2, en todos sus puntos de la consulta sus valores coinciden con los de un polinomio de grado ≤d. Reinterpolando, se escribe x=F(p,r)/D con altura ≤n^B y contenido común uno. Si un primo l de la banda dividiera D, el polinomio F sería no nulo módulo l y se anularía en todo el emparejamiento. Esto contradice §3.1. El denominador D es por tanto unidad en toda la banda.

Como F(p,r)≡D b módulo q en el emparejamiento, §3.1 aplicado a F−Db prueba que este polinomio es idénticamente cero módulo q. Por otro lado, la congruencia del sitio con ambos residuos exige F(0,r)≡Da_p módulo p y F(p,0)≡Da_r módulo r. Por §3.2 ambos polinomios de eje son constantes sobre los enteros, iguales a F(0,0). El centro C=F(0,0)/D reducido tiene a todas las etiquetas de los triples de esta gráfica en sus soportes y satisface e b≡a módulo q. En particular es grande en ambos lados.

Si la gráfica contiene una estrella de h hojas, se mantiene fija la etiqueta central y se interpola en la variable libre. El argumento univariado de §3 descarta un denominador auténtico. Se escribe x=f(r)/D con f integral de grado ≤d y D constante, con contenido común uno. Como los h valores de r son distintos módulo q y h>d, f−Db se anula idénticamente módulo q. Ello descarta q|D y da el centro f(0)/D. Para las etiquetas de las hojas, D se puede tomar divisor del producto de las diferencias de d+1 de ellas por interpolación de Lagrange. Las diferencias no nulas tienen módulo menor que la menor etiqueta de la celda, de modo que D es unidad en las hojas. Al dividir el contenido no se pierde esa propiedad. La cota de altura n^B se mantiene por Cramer. Por tanto todas las hojas pertenecen al soporte de ese centro, grande en el lado de las hojas, y q comparte su clase. Aquí no se exige que el vértice central sea del mismo soporte.

## 6. Presupuesto de borrado y residuo

Descartamos en cada consulta la unión de las gráficas con tal emparejamiento y la unión de todas las estrellas de tamaño ≥h en tales gráficas. Para cobrar una incidencia de cualquiera de esos grupos basta un centro grande en un lado que contenga la etiqueta de ese lado y coincida con la clase de q. Cada grupo tiene al menos h posiciones **distintas** asociadas al mismo centro. Para un centro y lado fijos agrupamos todas las incidencias así justificadas en una consulta. Si alguna posición es exactamente C, solo hay una y el grupo contiene otras, de modo que cobrar el doble de las posiciones distintas de C cubre el grupo entero.

Para cada fila con la etiqueta del lado elegido en el soporte del centro, y cada x de la fila con x≠C, los q cobrados dividen el entero no nulo ex−a de módulo ≤2n^(B+1). Son O_d(1). La fila tiene a lo sumo n/(PR)+1 posiciones. Por cada etiqueta del soporte muestreado hay m filas posibles. Por §4 la suma en centros y lados de los tamaños de soporte muestreado es ≤16m. El coste es en total
$$
 O_d\big(m^2(n/(PR)+1)\big)=O_d(N)=O_d(|X|),
$$
usando aquí únicamente el recuento de filas y solapamientos de ventanas (2). Se permite sobrecontar una misma incidencia justificada por varios centros. Las estimaciones no usan un límite en el número de gráficas elegidas.

En los triples que quedan, ninguna gráfica tiene un emparejamiento de tamaño h ni una estrella de h hojas. Los extremos de un emparejamiento maximal forman una cubierta de vértices del subgrafo en esa gráfica. Por tanto tiene a lo sumo 2(h−1)² aristas. Esto demuestra el lema.

## 7. Consecuencia para la premisa abierta

Para aplicar el lema a W se pueden permutar los primos de cada celda antes de dividir en bloques de tamaño m, descartando el resto. Para cada pareja de celdas la esperanza de la fracción de pares buenos es al menos 1/2, por las distribuciones marginales uniformes. Hay una elección de las particiones con esa fracción. Las particiones pueden depender de la pareja de celdas y de sus residuos. El recuento de §2 de ventanas con masa total de filas ≫n sigue siendo válido porque no exige diámetro una vez que no se usa la deriva (3).

Si la redundancia fuera o(n), la misma cuenta de segundos momentos de ventanas da un corte K→∞ con o(n) encuentros entre etiquetas de A y B en posiciones de grado T inferior a K. Entre los pares buenos habría uno con o(|X|) posiciones bajo el corte. Al quitar O_d(|X|) incidencias del lema, como máximo O_d(|X|/K) posiciones más perderían al menos K/2 incidencias. Para cada d fijo, la concentración en ese par tendría que persistir en casi todo X **fuera de cualquier gráfica racional rica de ese grado**, en el sentido de la cota residual de §6. Equivalentemente, para cerrar W bastaría controlar la concentración residual sobre muestras de este tipo.

Falta todavía ese control. Una consulta con un emparejamiento arbitrario grande en posición general puede evitar todas las gráficas de grado fijo. Los pares muestreados no tienen garantizado diámetro ≤100m log n, y la prueba no excluye una violación aislada de V en las ventanas consecutivas. El argumento tampoco permite cambiar las clases de A y B después de observar la muestra.

## 8. Comprobaciones independientes de los pasos finitos

Se ejecutan en esta carpeta `python3 -O verificar.py --self-test` y `python3 -O verificar.py` en procesos separados. El primero sustituye la multiplicidad máxima de representantes por uno. Para el módulo 5 y las etiquetas 31,37,41,43 hay dos soluciones de r≡1, aunque el polinomio es lineal. La infracción imprime VIOLATION: y sale con 10. Restaurado el factor, el segundo da CONTROL_OK y 0.

El programa comprueba además la cota de ceros para todos los polinomios no nulos de grado ≤2 en los cuerpos de 3 y 5 elementos y ≤1 en el de 7, las probabilidades de contener tres aristas disjuntas para tamaños de celda de 4 a 10, los determinantes de centros reducidos con |a|≤30 y 1≤e≤8 sobre cinco primos, y la divisibilidad por el resultante de funciones lineales fraccionarias con coeficientes entre −4 y 4 y argumento de −20 a 20. Se prueban las cuentas de exponentes en ocho grados entre 1 y un millón. Las justificaciones uniformes están en el texto. Las pruebas finitas no cubren la parte asintótica.
