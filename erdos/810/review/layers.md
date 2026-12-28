# Arbitraje independiente de los giros y las siete letras

28 de diciembre de 2026. Revisor `/root/review_layers`. Recibí el encargo sin el diálogo de investigación. Leí el cuaderno y cotejé el [enunciado formal de Erdős 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean). Comuniqué la objeción al responsable del proyecto y volví a examinar el cambio. No consulté a los autores.

## Dictamen

**Acepto los tres resultados parciales en las versiones identificadas al final.** La única objeción quedó resuelta en el ejemplo de orden 18. No quedan objeciones pendientes.

* [Siete letras](../team/810/orquestador/siete_letras.md) permite controlar las 21 parejas de coordenadas dentro de cada una de una cantidad lineal de familias disjuntas de giros mixtos. Una tabla latina auxiliar sirve a todas las familias.
* [Giros completos](../team/810/obstruccion/giros_completos.md) cubre casi todo el tablero en el caso de límite constante positivo. En el caso local cubre casi toda la región de densidad al menos $\tau$ definida por los promedios del límite. Las dos clases de parejas y las capacidades dependen de la ocupación real y de esos promedios, respectivamente.
* [Siete completas](../team/810/orquestador/siete_completas.md) añade al teorema local el control de las 21 parejas, incluso para cruces que son ambos huecos. Es esencial el cálculo con una misma permutación en los dos cruces.

El problema original pide una densidad limitada inferiormente por una constante positiva para todo orden suficientemente grande, en grafos simples sin hipótesis de bipartición ni de coloración propia. Las tres notas deducen propiedades de tablas propias dadas. Sus conclusiones permiten que un hueco se reutilice en muchas familias y que el error por familia tenga orden $\epsilon n^2$ para cada $\epsilon$ fijo. Queda abierta la existencia de las tablas densas y, en particular, la pregunta original. Este es un arbitraje matemático y computacional interno. No establece prioridad, ni constituye una formalización en Lean.

## Objeción y nueva comprobación del ejemplo

En la [entrada de giros completos, §5](versions/giros_completos-input.md) la frase «Las parejas mixtas del color $i$ son ... y las parejas de dos huecos son ...» podía leerse como la lista completa de parejas. Esa lectura es falsa. Las diferencias columna menos fila de las marcas son $0,11,4,9,14,7$ módulo 18. En la pareja $2\to5$ las diferencias de los cruces son $9,2$, así que es otra mixta. En $\{0,2\}$ son $16,6$, ambos huecos. De las 15 parejas por color hay 8 mixtas y 7 de dos huecos. La [redacción corregida](../team/810/obstruccion/giros_completos.md) dice expresamente que se seleccionan 6 y 3. Es el único cambio entre ambos textos.

Comprobé las 108 marcas, la propiedad arcoíris original, los dos cruces de cada una de las 162 parejas seleccionadas, la cobertura de las 324 posiciones y los conjuntos de colores en todas las líneas de cada capa. En las filas $17,10$ y columnas $6,3$, la primera capa da la matriz de filas $(0,3),(16,0)$. Contando rectángulos sin ordenar sus filas ni sus columnas, las tres capas tienen respectivamente 18, 0 y 0 infracciones.

**Dos precisiones independientes sobre el alcance del contraejemplo.**

1. Con las condiciones de la nota y sin excepciones para $p=1/3$, la elección de parejas en esta tabla es forzosa. Por color, las únicas flechas adicionales al ciclo son $2\to5,3\to5$. La marca 4 debe salir a 5 y la entrada a 5 es única. En el grafo de dos huecos la marca 5 obliga a tomar $\{1,5\}$, tras lo que 3 obliga a $\{0,3\}$ y sólo queda $\{2,4\}$. Esta deducción no presupone simetría por traslaciones en la selección.
2. Cambiar la partición de las posiciones en capas sí puede restaurar la propiedad arcoíris. Para cada color $i$, en la capa asociada a una permutación $s$ se toman las posiciones $(X_a+i,Y_{s(a)}+i)$ para todo $a$. Sirven las tres permutaciones de imágenes
   $$
      (1,5,3,4,2,0),\qquad (3,0,1,2,5,4),\qquad (5,2,4,0,3,1).
   $$
   El verificador compara su unión, incluidos los colores, con la tabla de los cruces y comprueba cada rectángulo de cada capa. Entre las 12 particiones de esta forma invariantes por traslación, sin distinguir el orden de las capas, funcionan 4. Aquí se permite cambiar el soporte de la primera capa. Por tanto el ejemplo refuta la conservación automática al recolorear las marcas activas y deja abierta la posibilidad de otras particiones en general.

Estas dos precisiones son comprobaciones del revisor, separadas de los resultados dictaminados.

## Dependencias y orden de las elecciones

**Cota local.** Para el límite constante $p>0$ puede verificarse directamente $p\le 1/2$. Por promedio hay un color de tamaño $m\ge pn/(2C)$ para $n$ grande. El rectángulo de sus filas y columnas contiene como máximo $m+\binom m2$ marcas, ya que cada pareja del color permite a lo sumo un cruce ocupado. La convergencia de corte da $pm^2+o(n^2)$ para esa misma cuenta. En el teorema local $0\le W\le 1/2$ es hipótesis explícita. Así no se necesita extraer por compacidad una subsucesión con un reordenamiento particular.

**Prismas.** Para la [cuenta de prismas](../team/810/orquestador/prismas.md) basta aquí la versión cuadrada del [teorema de octaedros](../notes/octahedra.md), ya sometido a [revisión independiente](octahedra.md). Lo tomo como resultado previo y verifico la deducción. Con las matrices de color $M_i$ de la tabla inicial, el operador sin normalizar $L(B)=\sum_i M_i B^\top M_i$ es autoadjunto y suma los pasos $R_i$. Para los indicadores disjuntos $N_j$ de cualquier tabla de prueba propia, $K(B)=\sum_j\langle N_j,B\rangle N_j$ satisface $\|K\|_{\rm HS}^2=\sum_j |N_j|^2\le n^3$. Por Cauchy,
$$
  \sum_{z,j}P(z,j)^2=\operatorname{tr}(L^2K)
     \le\sqrt{\operatorname{tr}(L^4)n^3}=o_C(n^4).
$$
En la traza cuarta se multiplica el número de rectángulos de un patrón por el del patrón traspuesto. Cauchy y la permutación de patrones dan la cota superior por los octaedros ordinarios, $o_C(n^5)$. La estimación es uniforme en la tabla de prueba, aunque dependa de la inicial. Los pasos con las dos marcas iguales, de haberlos, sólo aumentan el mayorante. Nunca se aplica el teorema de octaedros a la tabla que rellena los huecos.

**Lema de energía.** Revisé el uso de los §§2–4 de [giros equilibrados](../team/810/obstruccion/giros_equilibrados.md), dictaminados en [la revisión anterior](turns.md). En el lema modificado hay $K$ clases de filas al comenzar una ronda, intervalos de ancho $\le\theta^2$, umbral $\theta$ y grupos de tamaño $\ge\rho |S|$, con $\rho=\theta^2/(CLk)$, donde $L$ es el número de intervalos. Para las pruebas en $[0,1]$ cada color da norma de Frobenius a lo sumo $\sqrt{KLk}/\theta$ por disjunción de los grupos de ese color. En una celda con fila en $S$ hay a lo sumo $|S|$ segundas marcas posibles, de modo que la suma de las matrices está acotada por $1/(\theta\rho)$ punto a punto.

Si falla una prueba por más de $\theta n^2$, se congelan esos pesos. Hasta ganar $(\theta^2\rho/2)^2$ en energía normalizada, Cauchy deja más de $\theta n^2/2$ de discrepancia. Algún color conserva más de $\theta n/(2C)$. Redondear el factor de fila con paso $\theta^2/(4C\sqrt{KLk})$ cuesta como máximo $\theta n/(4C)$. Distinguir grupo y valor redondeado en cada fila hace medible la matriz aproximada para la nueva partición de filas. Por proyección ortogonal la ganancia es al menos $\theta^4/(16C^2KLk)$. El $K$ de esta última cota permanece fijo en la ronda. El número de refinamientos por ronda es acotado y la suma de las cinco energías nunca supera cinco. Partir de una partición inicial de tamaño acotado mantiene una cota $K_0$ independiente de los valores de las pruebas, de los tipos asignados y de $n$.

**Coloración de aristas.** Cotejé los datos de [Pippenger y Spencer, JCTA 51 (1989), 24–42](https://doi.org/10.1016/0097-3165(89)90074-5) en Crossref y el enunciado explícito en [Kang, Kelly, Kühn, Methuku y Osthus, teorema 2.3, p. 4](https://arxiv.org/abs/2106.13733v3). Para cada uniformidad fija y $\delta>0$ existe $\sigma>0$ tal que, en un hipergrafo regular de grado $\Delta$ y codegrado a lo sumo $\sigma\Delta$, bastan $(1+\delta)\Delta$ colores de aristas. No se exige una relación extra entre el número de vértices y el grado.

Para uniformidad $r=4$ o $13$, el primo elegido en la prueba permite $r$ abscisas distintas y tantas pendientes como el déficit de cualquier vértice. Cada pendiente añade una incidencia por copia de ese vértice. Una pareja de copias del mismo vértice aparece a lo sumo una vez, por interpolación, y nunca en una arista antigua. Las copias de vértices originales distintos no comparten ninguna arista nueva. El codegrado final es así a lo sumo el máximo entre uno y el anterior. Como $\Delta\sim n/D$ o $\Delta\sim n/B$ con las constantes ya fijadas, $o(n)$ basta. Al restringir los colores a una copia se pueden mantener clases vacías en la cuenta. Las conclusiones útiles de tamaño o cobertura descartan automáticamente esas clases en el régimen no trivial.

## Siete letras en los giros mixtos

**Posiciones y momentos.** Las marcas $e,f$ se recuperan de $h,i$ o de $h',i$ por unicidad en fila y columna. La matriz $B_j$ de la nota está acotada por $P(h',j)$ con la propia tabla como prueba. Para $j$ fijo hay a lo sumo $n$ marcas $h$ y en la fila de cada una a lo sumo $n$ opciones de $i$, de donde $\sum B_j\le n^2$. Para $l$ fijo la clase de $G$ es el grafo de $u\mapsto l-\pi(u)$, una permutación uniforme para cualquier $n$. Tras centrar $B$ por ambas direcciones, las sumas por filas y columnas son nulas y lo restado tiene suma constante en cada permutación. En el cuadrado de la suma centrada la diagonal da $\|B_0\|_F^2/n$. Cada término de una celda distinta en ambas coordenadas tiene factor $1/(n(n-1))$ y la suma de coeficientes compatibles con una celda es su propio coeficiente. Se obtiene la varianza $\|B_0\|_F^2/(n-1)$, con $\|B_0\|_F\le\|B\|_F$ por proyección.

Esto da $\mathbb E N_{jl}\le n$ y suma de varianzas $\le n\sum_j\|B_j\|_F^2/(n-1)=o(n^4)$. Si $N_{jl}>2n$, se cumplen $N_{jl}-\mathbb E N_{jl}\ge N_{jl}/2$ y $N_{jl}>2n$, suficientes para la desigualdad de borrado. Con $i,j$ prescritos, $R_i$ es inyectiva donde está definida. Con $h$ prescrito las distintas primeras marcas tienen columnas distintas. Ambos casos dan indicadores con a lo sumo $n$ unos para las posiciones opuestas y segundo momento $\le1+n/(n-1)\le3$. Hay $O_C(n^3)$ índices en cada suma. El corte en $\sqrt n$ pierde en esperanza $O_C(n^{5/2})$ giros. Para $B_j(h')$ la pérdida es a lo sumo $\sum_j\|B_j\|_F^2/(\eta_n n)=o(n^3)$ con el $\eta_n$ de la nota. Si el coste total esperado es $a_n n^3$ con $a_n\to0$, Markov permite el umbral $(\sqrt{a_n}+1/n)n^3$ con probabilidad tendiente a uno. No se toma un producto de probabilidades para distintas clases de $G$.

**Papeles.** En dos giros distintos, el conjunto de letras iguales no puede contener exactamente dos de ninguna de las cuatro ternas, porque en cada una dos letras determinan la tercera. Enumeré los $2^7$ subconjuntos, de los que 25 satisfacen esta condición necesaria. De las 78 parejas de papeles, 63 fuerzan igualdad de las siete letras, 6 dejan la posibilidad $xyjl$, otras 6 la posibilidad $uvjl$ y 3 la posibilidad $ijl$. Las multiplicidades correspondientes se controlan por $Q(h,l),B_j(h'),N_{ijl}$. La misma prueba finita comprueba que cada par de letras fuerza un papel y que en los ocho papeles adicionales distintos de $jl$ basta la coordenada libre indicada en la nota. Por ello, tras las retiradas, el grado de cada papel adicional es a lo sumo $2n$ y el codegrado de dos papeles distintos es $o(n)$. Dos vértices distintos del mismo papel nunca aparecen juntos.

**Del peso a las clases.** En el programa fraccionario original el coste dual de los cuatro papeles, $B'$, puede suponerse $\le |A|$ y se recortan las variables a uno. Con $\tau=\nu$, la pérdida de masa de clases pequeñas es $\le\nu n^2$. La prueba proyectada para $A$ aporta al menos $|A|-4\nu n^2$ tras esa pérdida, el error de energía y las marcas omitidas. Las cuatro pruebas de costes dan $(1+\nu)B'+4\nu n^2$, gracias también a la simetría de pesos al intercambiar los cruces. La diagonal cuesta a lo sumo $Dn$. La holgura de arista $\xi$ cuesta $\le (D/n)\sum\xi$. Con $n\ge D/\nu$ resulta el objetivo fraccionario $|A|-10\nu n^2$ por dualidad lineal finita. La aplicación usa los tipos desde el principio y retira después hasta $\nu n^3/D$ aristas. La mitad de este presupuesto alcanza para los descartes probabilísticos y la otra queda para cualquier prohibición previa.

La selección independiente con probabilidades $nw/D$ tiene grados esperados $\le q=n/D$ y tamaño esperado al menos $q(|A|-11\nu n^2)$. En el régimen $|A|>\epsilon n^2$ la desviación permitida $q\nu n^2$ en tamaño y $q^{2/3}$ por grado tiene probabilidad total de fallo $o(1)$ por Chernoff. Repartir las incidencias adicionales entre $\lceil2D\rceil$ copias baja su grado a lo sumo a $\lceil q\rceil$ y nunca aumenta codegrados. La coloración regularizada deja $(1+o(1))q$ clases, cada una de tamaño a lo sumo $|A|$. Si hubiera menos de $q/2$ clases buenas, faltarían al menos $(1/2-o(1))q\epsilon n^2$ aristas respecto de la capacidad total. Contradice la pérdida de $12\nu qn^2+o(qn^2)$ permitida. En el otro régimen se admiten familias vacías indexadas. La deducción de entropía usa el máximo de probabilidad por resultado, $O(n^{-2})$ dentro de una familia de tamaño $\Omega(n^2)$ y $O(n^{-3})$ al añadir el índice y muestrear entre una cantidad lineal de tales familias.

## Giros completos y control local

**Región de trabajo.** $W_n\to W$ en $L^1$ por aproximación por funciones escalonadas y contracción del promedio en la cuadrícula. La hipótesis de medida cero en el nivel $\tau$ da convergencia en $L^1$ del indicador de $D$ al indicador de $\{W\ge\tau\}$. Para acotar en norma de corte el producto $(A_n-W)1_D$ se sustituye el indicador por su límite y después por una combinación finita fija de indicadores de rectángulos. Los costes son, respectivamente, $o(1)$, un error arbitrariamente pequeño de $L^1$ y una constante fija por $\|A_n-W\|_\square$. Esto legitima el uso de una región que cambia con $n$. El mismo argumento da
$$
   n^{-2}|A_n\setminus D|\to\int_{\{W<\tau\}}W\le\tau .
$$
Aquí el conteo se refiere a posiciones ocupadas fuera de $D$. El umbral a partir del cual funcionan los lemas puede depender del ritmo de convergencia de la sucesión. No se afirma uniformidad de ese umbral en todas las sucesiones.

Para cualquier partición en $K$ clases, separar las columnas según el signo en cada clase da $n^{-2}\|(A-\lambda)_{\mathcal P}\|_1\le 2K\|A-\lambda\|_\square$. La aproximación escalonada de la función límite de $\lambda$ y el redondeo de sus intervalos proporcionan una partición inicial $\mathcal P_0$ de tamaño acotado, cuyos refinamientos dejan invariante esa aproximación redondeada. La contracción del promedio multiplica como máximo por dos el error de aproximación al estimar $\|\lambda-\lambda_{\mathcal P}\|_1$. Se fija primero la precisión, luego la cota $K_0$ procedente de energía y finalmente $n$ grande para todas las particiones relevantes. No se exige que el refinamiento que funciona para una prueba funcione para las demás.

**Las cuatro marginales.** Para el minimax, la caja de pesos en parejas no ordenadas y la de pruebas son convexas compactas de dimensión finita. La expresión a optimizar es afín en cada argumento por separado. De forma equivalente se puede usar el juego finito de los vértices de ambas cajas, pues cada estrategia mixta se reemplaza por su baricentro. La cota $B$ debe ser la misma para todas las pruebas. Lo garantiza el $K_0$ uniforme ya comprobado.

Al descomponer los dos factores con signo $b,c$ en partes positiva y negativa y normalizar $F$ con $(1+F)/2$ bastan cinco pruebas de energía. La constante añadida desaparece en $F-F_{\mathcal P}$. El peso provisional incluye la diagonal. Las bajas por densidad y por grupos pequeños son a lo sumo $(\theta+\theta^2)n^2$. En un grupo de intervalo izquierdo $\beta$, la carga de $t$ es $1/\beta$. Se cumple
$$
  |1/\beta-1/\lambda(e)|
   \le \frac{d(e)-\beta}{\beta\lambda(e)}
         +\frac{|d(e)-\lambda(e)|}{\beta\lambda(e)}
   \le \theta/\tau + |d(e)-\lambda(e)|/(\theta\tau).
$$
El error total de $t$ es $\le4\theta n^2/\tau$. Dentro de una clase de filas $d(h(e,f))=d(f)$. En $r$ aparece el promedio de $d(f)/\beta$, mientras que en $s$ se obtiene $d(e)/\beta$ al intercambiar las marcas. Ambos están en $[1,1+\theta]$. Por tanto los dos errores probados cuestan a lo sumo $5\theta n^2$ cada uno.

Para $q$ se proyecta $F$, se reintegran los grupos pequeños con coste $\theta^2 n^2/\theta$ y se suman todas las $|S|d$ marcas de cada columna y clase con $d\ge\theta$. El factor $d/\beta$ difiere de uno en a lo sumo $\theta$. En el desacuerdo entre $\{d\ge\theta\}$ y $D$ se tiene $|d-\lambda|\ge\theta$, pues $\lambda=0$ o $\lambda\ge\tau>2\theta$. El error en tamaño es entonces $\le\theta^2 n^2$, suficiente para la cota de $5\theta n^2$. Esta comprobación no exige que $D$ sea rectangular.

Las clases de tamaño menor que $\theta^2 n/K_0$ y la diagonal cuestan cada una a lo sumo $\theta n^2$ de peso ordenado una vez fijado $B=K_0/(\theta^3\rho)$ y tomado $n\ge B/\theta$. Cada unidad ordenada afecta a lo sumo cuatro pruebas. La cota global es a lo sumo $(4/\tau+23)\theta n^2<\eta n^2$ con la elección de la nota. El minimax produce ahora un único sistema de pesos para las cuatro normas.

**Recortes y plazas.** Una pareja no ordenada con algún cruce fuera de $D$ aporta al menos su peso al error de $q$. Se descartan también las prohibiciones, por un coste adicional de $\eta n^2$ de peso si $\gamma=\eta/B$. Cada unidad retirada mueve a lo sumo ocho unidades en las cuatro normas por las dos orientaciones. La pérdida total deja error $\le17\eta n^2$. En $D$ la ocupación restringida coincide con la original. La condición arcoíris excluye los dos cruces ocupados. Por ello $u=t-r-s$ cuenta exactamente las parejas de dos huecos con sus pesos. Cambiar $t$ por $u$ y $1/\lambda$ por $l=1/\lambda-2$ a lo sumo duplica el error. El recorte de excesos retira a lo sumo $34\eta n^2$ de peso porque los coeficientes de carga son cero o uno y todas las capacidades son al menos sus metas. Cada pareja afecta ahora a dos cruces y dos extremos. El coste da $34(1+4)\eta n^2=170\eta n^2$.

En cada marca, llenar las plazas en orden deja déficit $(\lfloor l_e\rfloor-u_e)_+$ en las obligatorias. Si $l_e=0$ no queda peso que requiera plazas. Para una pareja de peso $w>0$ con porciones $v_i,v'_j$ en los extremos, las masas $v_i v'_j/w$ preservan ambas marginales. El sorteo elige **una sola** pareja de plazas tras decidir si se retiene esa pareja de marcas. Sortear independientemente cada porción podría repetir la pareja. Dos cruces fijan las dos marcas, dos marcas fijan la pareja y una marca junto con uno de sus cruces fija la otra por la línea compartida y el color. Los vértices de cruce y de marca son de clases distintas incluso si representan la misma posición. Se obtiene así linealidad antes de añadir papeles.

**Cobertura.** Un grado es una suma de Bernoulli independientes de media $\le Q=n/B$. La probabilidad de desviación de más de $Q^{2/3}$ es $\le 2\exp(-c_0 Q^{1/3})$ por la forma aditiva de Chernoff, suficiente para los $O_\tau(n^2)$ vértices. Sean $M=(1+o(1))Q$ las clases de la coloración regularizada y $N_0$ los vértices obligatorios. El déficit total tras restringir a una copia está acotado por
$$
     (M-Q)N_0+170\eta Qn^2+Q^{2/3}N_0.
$$
Con $\eta<\epsilon/1000$ la fracción de clases con más de $\epsilon n^2$ fallos es menor que $1/2$ con margen suficiente para obtener al menos $Q/2$ buenas. Cada marca excepcional debe fallar en una de sus propias plazas obligatorias. El número de cruces ausentes también queda acotado por ese mismo total de faltas. Esto prueba las dos cuentas de excepciones simultáneamente. Para $|D|\le\epsilon n^2$ se pueden usar las familias vacías indexadas, y para el límite constante se toma $\tau=p/2$.

Cada marca de color $i$ aporta una aparición del color a su fila y otra a su columna por pareja. La propiedad de tabla propia original hace biunívoca la correspondencia de marcas con incidencias fila-color y con incidencias columna-color. Para $p=1/d$ resultan las multiplicidades indicadas. Entre familias una posición y el color asignado determinan las dos marcas, luego ese color no se repite allí. Las listas de colores de origen ya usados en un número fijo de familias suman $O(n^2)$ entradas. Cauchy y la cota de prismas permiten prohibir las colisiones a coste $o(n^3)$, reservando parte de $\gamma$ para ello. En cambio, al contar huecos sin distinguir colores, dividir el número de cruces ocupados cubiertos por $n^2-|A_n|$ da por familia $p/(1-p)+O(\epsilon)+o(1)$, compatible con muchas reutilizaciones.

## Una permutación en los dos huecos

En [siete completas](../team/810/orquestador/siete_completas.md) los alfabetos son disjuntos y la tabla resultante $T^*$ es propia. Sólo se usa la tabla original para exigir rectángulos arcoíris. Se fija un orden de cada pareja de dos huecos **antes** del sorteo de $\pi$. El orden mixto queda determinado por la ocupación. Los recuentos en los mixtos se dominan por los de siete letras. En los dos huecos los recuentos fijando $h,l$ o $h',j$ están dominados por prismas con tabla de prueba $G$, por la involución $R_i$. Para los recuentos que reúnen ambos casos se pueden sumar los mayorantes y usar $(a+b)^2\le2a^2+2b^2$.

Para $j,l$ auxiliares, un ensayo prescribe dos imágenes de $\pi$ en filas distintas. Una prescripción inconsistente tiene indicador idénticamente nulo. Con $M$ ensayos y $(n)_r$ el factorial descendente, la media es a lo sumo $M/(n)_2$. Para el recuento libre $M\le n^3$ porque hay a lo sumo $n^2$ marcas y a lo sumo $n$ compañeras por marca. Para el recuento de un color fijo $M\le n^2$. Verifiqué la siguiente cota para $n\ge4$, con $d=n$ en el primer caso y $d=1$ en el segundo,
$$
  \operatorname{Var} Z \le
     M^2\left(\frac1{(n)_4}-\frac1{(n)_2^2}\right)
     +\frac{4Md}{(n)_3}+\frac{2M}{(n)_2}.
$$
Con cuatro filas y prescripciones inyectivas compatibles la covarianza es positiva, del orden de $n^{-5}$. Ignorarla como si las filas fueran independientes sería incorrecto. Con tres filas hay cuatro opciones para los dos lugares de la fila común. La igualdad de imágenes fija la columna del cruce en la segunda pareja, incluso si se intercambian $j,l$. Dicho cruce y el color determinan la pareja, y la fila admite a lo sumo $n$ colores posibles. Con dos filas hay dos órdenes y ambos cruces quedan fijados para cada uno. Esta cuenta incluye la diagonal de la varianza y cubre $j=l$.

Se obtienen $O(n)$ y $O(1)$ para las varianzas. En segundo momento el caso de color fijo sigue dando $O(1)$. Hay $n^2$ y a lo sumo $Cn^3$ índices, respectivamente. Dado que la media del primer caso es $\le3n/2$, el corte en $3n$ cuesta en esperanza $O(n^2)$ para los dos huecos y $o(n^3)$ al incluir los mixtos. El corte en $\sqrt n$ del segundo caso cuesta $O_C(n^{5/2})$. Los alfabetos de $j$ distinguen los dos casos. Los otros dos máximos se reducen a $o(n)$ mediante sus respectivas sumas de cuadrados. Por Markov la retirada simultánea cuesta $o(n^3)$ con alta probabilidad. El presupuesto $\gamma/2$ del teorema local absorbe esas retiradas para $n$ grande, dejando la otra mitad para prohibiciones arbitrarias.

El código de igualdades de las cuatro ternas sigue siendo válido con $T^*$. Para dos vértices originales se conserva la linealidad. Para dos añadidos se aplica directamente el control de los 78 pares de papeles. Con uno de cada tipo se separan las dos posibles funciones del vértice original en el giro elegido. La suma de dos cotas $o(n)$ sigue siendo $o(n)$. El muestreo de una sola realización por pareja es esencial en este paso. Repartir los grados adicionales $\le3n$ entre $\lceil3B\rceil$ copias acota cada grado por $\lceil Q\rceil$ y preserva los grados originales. Se puede aplicar la regularización de uniformidad trece sin añadir plazas obligatorias. Para la orientación inversa se permutan $x,u$, $y,v$ y $j,l$, dejando $i$ fijo. Cada pareja de letras ordenada de la lectura conjunta tiene multiplicidad a lo sumo dos veces la cota anterior. El argumento no requiere que una misma permutación sea buena para todas las elecciones adaptativas de orden.

## Reproducción y alcance de los controles

El [verificador propio](layers-check.py) usa Python 3.12.14, únicamente la biblioteca estándar, sin sorteos ni optimizadores. Los datos del ejemplo de lado 12 proceden de las constantes del verificador de giros completos. El de lado 18 se tomó de la nota. Los programas de los autores se ejecutaron por separado y sus salidas coincidieron byte por byte. La [salida propia](../outputs/layers-review.txt) incluye estos controles.

* Se generan todas las tablas propias arcoíris de orden 3 hasta renombrar colores por orden de aparición, permitiendo cualquier número de colores. Son 3 638 tablas y 4 932 parejas. Con todos los órdenes de las parejas de dos huecos y todas las permutaciones de filas hay 30 324 casos.
* En las tablas con desplazamientos $(0,1)$ para $n=4,5$, $(1,2)$ para $n=6$ y $(0,1,3)$ para $n=7,8$, se recorren 46 224 permutaciones en total. Para los mixtos se cotejan los dos momentos con la fórmula de sumas por filas y columnas. Para los dos huecos se comparan las sumas directas con las extensiones exactas de cada prescripción compatible sobre $r$ filas, de las que hay $(n-r)!$. Aparecen casos de covarianza positiva en cuatro filas.
* En 168 recortes racionales de las siete tablas se ensayan valores enteros y semienteros de $1/\lambda$, regiones irregulares, eliminaciones, ajuste de capacidades, déficit y acoplamiento producto. De 11 124 parejas iniciales conservan peso 6 870 y se reparte entre varias realizaciones el peso de 207. Estos ensayos verifican el paso algebraico del recorte para pesos de prueba. La existencia de los pesos de error pequeño procede del minimax.
* En 21 elecciones de tabla y permutación se comprueban la traza cuarta, la cota de prismas con tres tablas de prueba, las multiplicidades de cruces y los codegrados tras identificar los papeles originales. Los máximos antes de los descartes son 1, 3 y 8 con cero, uno y dos vértices añadidos en el par. En una instancia de uniformidad 13 y grado objetivo 3 se comprueban las rectas de cada posible déficit sobre $\mathbb F_{53}$. El hipergrafo regularizado tiene 97 838 vértices y 22 578 aristas.
* Las verificaciones en órdenes 12 y 18 incluyen todas las permutaciones de índices de un color y los repartos por traslación ya descritos. Los ensayos finitos no demuestran las afirmaciones asintóticas.

Desde la raíz del proyecto, sin la opción de Python que desactiva las aserciones,

~~~sh
set -eo pipefail
python3 -B review/layers-check.py | cmp - outputs/layers-review.txt
python3 -B team/810/orquestador/verifica_siete.py | cmp - team/810/orquestador/verifica_siete.out
python3 -B team/810/obstruccion/verifica_giros_completos.py | cmp - team/810/obstruccion/verificacion_giros_completos.txt
python3 -B team/810/orquestador/verifica_siete_completas.py | cmp - team/810/orquestador/verifica_siete_completas.out
~~~

## Versiones

Huellas SHA-256 de la entrada modificada, los textos finales, los verificadores, sus salidas y los antecedentes empleados. Las otras dos notas conservaron sus huellas iniciales.

~~~text
e7c6b5d71fc59c83005148931a0d1201bf2c7878c72eae186ce5641bf5c96333  review/versions/giros_completos-input.md
74d5a165f166b48b71e09ef855c87064e4d2c2a34d02b91c46924905a0adc575  team/810/orquestador/siete_letras.md
ee23307101a5ced9953eb845b2a58c795285396058349a3d5bbbc05855fda13c  team/810/obstruccion/giros_completos.md
8f19681e7ac1cb3abcb8196b858e69154d83df34d72d9edeffbba14c5f06b0fe  team/810/orquestador/siete_completas.md
6310a3b050e885398f2444b94f6ac133d55c184abd9d75b33a120528254b117e  team/810/orquestador/verifica_siete.py
63cede5267821ae12f1613c3346ec452f14fb0a7355c06709828422d9ec0f5a8  team/810/orquestador/verifica_siete.out
0236eebd69fd6ab336ad83b5f9387315116b614a326d487832d74cbd0c767ce3  team/810/obstruccion/verifica_giros_completos.py
2b80a557cfea13d0b5f0f1ae62343356ee71238bade753d4c2cc16b32c334997  team/810/obstruccion/verificacion_giros_completos.txt
2f5bc5b885b91ff0bb8e394f50fccd1cba7d84058ca03822410798cdc4230e00  team/810/orquestador/verifica_siete_completas.py
4919e116145beaa6783b6c795f8434bdffdbd808832d4260778fdb3d35553e6b  team/810/orquestador/verifica_siete_completas.out
d320ce7d33e05a830c0577d471b1a76f69d510d4679df33da2a7c5bc299077e3  team/810/obstruccion/giros_equilibrados.md
8a74dbd8171678f0036ada7b9d6695fefa95c59dbd3b14f6d4deabb77f65c5c3  team/810/orquestador/prismas.md
25a61eec8dc2d8734646a490fe3b868b450a42a92633dab4176230c5a158f51f  team/810/orquestador/graphon.md
59f281e9a6028d8e16f2b4d251440c1383527f7e711cb59951593255ae12ceea  notes/octahedra.md
3afb5943696eb6656a3c7141cc34c9367819158bc8639f8351a520320a6188f1  notes/unbalanced-octahedra.md
760c1619d22c6401dfa492582f0ad8d8cdc8176a48bf8070463536969461c134  review/layers-check.py
e277bf05c8bf35a81e8eeb03a08a6f76b0750a9f477e66d9f1b7d136a3cf9ac6  outputs/layers-review.txt
~~~

| Fuente consultada | SHA-256 |
| --- | --- |
| Formal Conjectures, archivo 810.lean en la revisión enlazada | 68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f |
| Kang et al., arXiv 2106.13733v3, PDF | 07e7cfde48f29a51369d37b72ee7cd42535eb412c58f43d5faad06862d8a24b5 |
