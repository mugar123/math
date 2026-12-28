# Revisión independiente de las potencias de un grupo simple y los cruces

28 de diciembre de 2026. Revisión matemática y computacional interna por un subagente de Codex ajeno a la autoría de las notas, sin el diálogo de investigación.

**Dictamen.** Acepto la [estimación de Fourier](../notes/simple-powers.md), el [teorema de cruces y el lema de restricción](../notes/simple-crossings.md) en las versiones revisadas. Las tres precisiones de la segunda lectura resuelven las objeciones. En particular, el control de Fourier admite pesos complejos acotados, un conjunto pequeño de coordenadas sin pruebas y la pérdida subexponencial indicada. La aplicación admite leyes dependientes. Sus hipótesis incluyen la generación del grupo fijo en cada letra tras el cambio de coordenadas.

**Alcance.** Estos resultados dejan abierto el problema 810. La restricción de las filas puede destruir la generación del grupo simple. Tampoco se ha obtenido un producto de letras de tamaño fijo a partir de las permutaciones generales del problema. No hice una búsqueda de prioridad, una verificación en Lean ni una revisión de las demostraciones íntegras de los dos teoremas externos citados en la estimación de Fourier. Sí cotejé sus enunciados, constantes, definiciones y usos. Revisé de nuevo el argumento gaussiano del que depende la conclusión.

## Enunciado y reducción

El [enunciado de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) pide algún $\epsilon>0$ común a **todos** los órdenes suficientemente grandes. El grafo es simple, el color no depende del sentido y hay a lo sumo $n$ colores. Los cuatro vértices deben ser distintos y se incluyen ciclos con cuerdas. La coloración propia no forma parte de la hipótesis.

Comprobé la reducción del §1 de [la revisión de columnas](columns.md) y el paso a dominios y permutaciones de [la nota de conmutadores](../notes/commutators.md). En un corte que conserve al menos la mitad de las aristas, completado a una tabla $n$ por $n$, para cada par de filas hay a lo sumo una columna donde las dos celdas tengan el mismo color. Dos de esas columnas darían un rectángulo prohibido aunque sus colores fuesen diferentes. Al sumar cuadrados de multiplicidades por columna y color se obtiene a lo sumo $n^2+2\binom n2$, y lo mismo por fila y color. Para densidad $a$ se pueden descartar los grupos de multiplicidad mayor que $L=\lceil 8/a\rceil$ perdiendo a lo sumo $4n^2/L$ celdas. Descomponer cada color restante en $L$ emparejamientos por el teorema bipartito de Kőnig conserva los rectángulos arcoíris y da $O(n)$ colores.

Quedan linealmente muchas filas con dominio $D_i$ de tamaño lineal. Para completar las inyecciones a biyecciones $P_i$ se usa en cada posición real vacía un color adicional reservado a esa columna, común a todas las filas, y se añaden puntos auxiliares. En $P_jD_i\cap P_iD_j$ una coincidencia adicional exigiría que la misma columna estuviera ocupada y vacía en una fila. Una coincidencia real violaría la propiedad en una columna o en una diagonal de un rectángulo. Esto da disyunción para $i\ne j$. La ampliación tiene tamaño lineal y no impone estructura de producto a $P_i$.

Para un espacio de $N$ estados, el número de $x\in D_i$ tales que $P_i^{-1}P_j x\in D_j$ es $|P_jD_i\cap P_iD_j|$, por inyectividad. Si hay disyunción para filas distintas, la media de cruces de los indicadores es $\sum_i p_i^2|D_i|/N\le\max_i p_i$. Por tanto la cota inferior de los candidatos excluye densidad fija en su clase cuando la máxima masa tiende a cero. La implicación también vale para funciones entre cero y uno que tengan productos nulos entre filas distintas.

## Objeciones y segunda lectura

1. La línea 44 de [la primera versión de Fourier](versions/simple-powers-input.md) atribuía $1\in H$ a la definición de grupo aproximado. La definición 3.8 de Tao pide simetría y $H^2\subseteq XH$ con $X=X^{-1}\subseteq H^2$ pequeño. En $G=\mathrm{GL}(3,2)$, $H=G\setminus\{1\}$ y $X=\{1,t\}$ con $t$ una involución satisfacen esa definición sin $1\in H$. La nueva versión añade la identidad tanto a $H$ como a $X$. Se conserva la inclusión porque los productos adicionales están en $H\cup\{1\}$, se mantiene la intersección capturada y ambos tamaños aumentan a lo sumo en uno. Esto cierra la objeción. Para la anidación posterior también bastaría que $1\in H^2$.
2. En la línea 43 de [la primera versión de cruces](versions/simple-crossings-input.md) se podía interpretar $D_i$ en las coordenadas ya cambiadas y usar el mismo conjunto en la fórmula anterior al cambio. Si $C_i=R(o,i)$, para la nueva variable se necesita $1_{C_i^{-1}D_i}$. Entonces $x=C_i y$ transporta las dos condiciones a las originales porque $C_j(C_j^{-1}R(i,j)C_i)y=R(i,j)x$. Esa es la convención explícita de la nueva versión. El ensayo independiente da 11 502 recuentos incorrectos en 28 224 parejas si se omite la transformación de los dominios.
3. La línea 45 del ejemplo dependiente ahora fija $l\ge3$ mientras varía $k$ entre sus múltiplos. La proporción de palabras es $|G|^{-k/l}$ y sólo se justifica así la disminución exponencial en $k$ con tasa fija. Dentro de cada bloque cualquier selección de $l-1$ letras es uniforme, ya que el producto ordenado determina la letra omitida sin exigir conmutatividad. Cada prueba propia falla con probabilidad al menos $|G|^{-2}$. La selección voraz de pruebas con bloques disjuntos elimina a lo sumo $2l$ candidatas por paso, suficiente para una tasa fija. Incluso se podría omitir una posición al azar por bloque y retener en esperanza al menos $m/3$ pruebas sobre las restantes letras independientes.

Cotejé los dos cambios de la nota de cruces y el cambio único de la nota de Fourier contra las copias iniciales. Las modificaciones resuelven los problemas de expresión sin alterar los enunciados.

## De la norma grande a un grupo aproximado

**Cuantificadores.** Fijados $G,\eta$, si no hubiese constantes en la cota uniforme se podrían tomar $s_n\ge n$ y normas mayores que $\exp(-s_n/n)$. En efecto, una cota con alguna tasa positiva para todo $s$ suficientemente grande se extiende a los demás tamaños aumentando el prefactor, pues las normas son a lo sumo uno. En la versión secuencial se extrae de igual modo una subsucesión con $-\log\lambda/s\to0$. Es esencial que la pérdida en las pruebas sea $\exp(e_s s)$ con el mismo $e_s\to0$ para todas las listas en cada tamaño. Con las pruebas restringidas se fija el conjunto de coordenadas permitidas antes de escoger las listas. En la condición más fuerte sobre todos los subgrupos, la intersección de las pruebas disjuntas es una clase lateral del producto de los subgrupos y las gráficas, de índice al menos $2^m$. De ahí la tasa $\eta\log 2$.

**Pesos y coeficientes.** Para el vector singular derecho $v$, el desarrollo de $\rho(x)T^*T$ usa $\overline{w(g)}w(g')\rho(xg^{-1}g')$. Al tomar valores absolutos se obtiene la primera parte de (2), sin asumir positividad ni simetría de los pesos. El producto tensorial de las representaciones de los factores, visto como representación del producto directo, es irreducible porque el cuadrado de la norma de su carácter es el producto de los de los factores, todos iguales a uno. La ortogonalidad de Schur da la segunda parte. Una representación no trivial unidimensional del grupo simple no abeliano sería inyectiva con imagen abeliana, imposible.

Las fases ajustadas de $\rho(x)v$ tienen proyección sobre $v$ de media al menos $\alpha_j$. Al desarrollar la norma cuadrada de la media se obtiene una cota inferior $\alpha_j^2$ para la media de $|f(x^{-1}y)|$. Una variable entre cero y uno de media al menos $\alpha_j^2$ supera o alcanza $\alpha_j^2/2$ con probabilidad al menos $\alpha_j^2/2$. Es el mismo argumento para $|f(xh)|$, pues $\lambda^2\alpha_j\ge\alpha_j^2$. La fórmula
$$
 \alpha_l=2(\lambda^2/4)^{2^l}
$$
permite tomar $l\to\infty$ con $2^l\log(4/\lambda^2)=o(s)$. El mínimo de los incrementos de $\log |S_j|$ es a lo sumo $s\log|G|/l$. Por tanto, el inverso de la proporción de parejas válidas y el crecimiento de $S$ a $S'$ son simultáneamente subexponenciales.

**Teorema externo.** En [Tao, arXiv:math/0601431v3](https://arxiv.org/abs/math/0601431v3) usé el ejemplo 2.3, el convenio de constantes absolutas al final del §2, la definición 3.8 y el teorema 5.4(ii) a (iv). Se trabaja con medida de conteo en un grupo discreto. Con $A=S^{-1},B=S$, el conjunto de parejas cuyo producto pertenece a $S'$ es abierto, tiene al menos $|S|^2/K$ puntos y su imagen tiene tamaño a lo sumo $K|S|$, para
$$
 K=\max\{2/\alpha_j^2, |S'|/|S|\}.
$$
Así todas las pérdidas polinómicas en $K$ son $\exp(o(s))$, incluso variando el producto ambiente. La conclusión sobre $B$ da una intersección grande con $Hy$. La identidad $Hy=y(y^{-1}Hy)$ justifica el cambio a un trasladado izquierdo de un conjugado, con la misma cobertura. La cota de Schur implica $|S|\le |G|^s 2^{-s}\alpha_j^{-2}$ y da (3).

**Captura de la ley.** Se usa $B=S\cap zH$ a partir de este punto. Para $p_x=\Pr_\nu(x\in Bh)$ se tiene
$$
 \sum_{x\in S'}p_x\ge |B|\alpha_j^2/2,\qquad
 \sum_{x\in S'}p_x^2\ge |B|^2\alpha_j^4/(4|S'|).
$$
La segunda suma es la esperanza del tamaño de la intersección dentro de $S'$ de dos trasladados independientes. El tamaño nunca excede $|B|$. Si $bh=b'h'$, entonces $hh'^{-1}=b^{-1}b'\in H^2$, donde se usa la posición izquierda de $z$. Algún $h'$ fijo da por tanto masa $\exp(-o(s))$ o mayor a $H^2h'$. Condicionar cuesta sólo el inverso de esa masa.

Fijar $g$ en la ley de $g^{-1}g'$ traslada a la izquierda las pruebas de $\mu$. Para deshacer una traslación derecha, $xq\in aH$ equivale a $x\in aq^{-1}(qHq^{-1})$. Asimismo $x_iq_i=b\phi(x_jq_j)$ equivale a $x_i=bc\,(\operatorname{Ad}_{c^{-1}}\circ\phi)(x_j)$ con $c=\phi(q_j)q_i^{-1}$. No cambian los índices de las pruebas. Esto prueba (4) aun tras la elección del trasladado.

## Máscaras y crecimiento

**Constantes.** El núcleo de la proyección de un subgrupo subdirecto a los primeros $r-1$ factores es normal en el último por sobreyectividad. Si es trivial, el último factor es imagen de un producto de copias de $G$. Las imágenes normales conmutan entre sí. Sólo una puede ser todo $G$, y el homomorfismo de esa copia es un automorfismo. Si el núcleo es pleno, el último factor es libre. Esto acredita la clasificación usada. En el grupo de funciones generado por proyecciones y constantes, cada evaluación es sobreyectiva, cualquier automorfismo que enlazase dos evaluaciones fijaría todas las constantes, y las proyecciones separan entradas distintas. Por tanto se obtienen todas las funciones. Para cada aridad fija hay un máximo finito de longitudes de palabra.

**Orden de las elecciones.** Sea $K_s$ el número de trasladados de la cobertura tras la corrección. Se puede tomar $R_s=\lfloor\sqrt{s/(1+\log K_s)}\rfloor$. Tiende a infinito y $R_s\log K_s=o(s)$. Se elige después $l_s\to\infty$ tan lento que $L=|G|^{|G|^{l_s}}\le\sqrt{R_s}$ finalmente. Para cualquier $\tau>0$ fijo, la unión sobre los subconjuntos de coordenadas probadas y sus subgrupos propios da una probabilidad de fracaso acotada por
$$
 \exp\big(s[\log(2M)+l_s(e_s-\eta\tau)]\big)\to0.
$$
Basta entonces minimizar la fracción de fracasos entre las tuplas, obteniendo $o(1)$. La elección de la tupla sólo fija una proyección y unos automorfismos. La ley $\xi'$ es la imagen de toda $\xi$, sin condicionar a que una nueva muestra genere.

En cada bloque de coordenadas enlazadas del subgrupo generado se deshacen los automorfismos para obtener vectores constantes. Tras ese cambio hay a lo sumo $|G|^{l_s}$ patrones de letras entre los generadores, así que el subgrupo tiene a lo sumo $L$ elementos y cada constante se escribe en un máximo de $L$ pasos. La simetría y la identidad en $A$ permiten invertir y rellenar. Por proyección de $H^{2r}$ la cota (5) es uniforme en $1\le r\le R_s$. La elección de $l_s$ no impone una tasa nueva a la pérdida de (4).

**Operaciones.** Los valores distintos $1,u$ permiten implementar las tablas binarias por palabras con constantes, incluso si $u$ tiene orden impar. Cada constante cuesta a lo sumo $L$ factores. Para $t\ge L$ el coste de las operaciones es a lo sumo $C_0t$, con $C_0$ fijo. Tomando $t$ en progresión de razón $C_0^2$ desde $C_0L$ hasta $\sqrt{LR_s}$ se tienen cada vez más intervalos. Los incrementos totales de $\log |B_t|$ son a lo sumo $d\log 2$, y queda una escala con (6) y $t=o(R_s)$. Bastan dos operaciones para $B+bB$. El mismo índice de escala sirve para todos los $b$.

**Segundo teorema externo.** [Gowers, Green, Manners y Tao, arXiv:2311.05762v2](https://arxiv.org/abs/2311.05762v2), conjetura 1.1 y teorema 1.2, da como máximo $2K^{12}$ clases de un mismo subespacio $V$ con $|V|\le|B|$, para $K=|B+B|/|B|$. Aquí el grupo es binario. En particular $|V|\ge |B|/(2K^{12})$ y una clase contiene al menos $|B|/(2K^{12})$ máscaras. Si $D$ es su intersección con $B$ trasladada a $V$, entonces $D+D\subseteq B+B$ por la característica dos. $D+P_bD$ es el trasladado de un subconjunto de $B+bB$. Al restringir el mapa lineal de $V^2$ a $D^2$ no aumentan sus fibras máximas, de modo que
$$
 \left(\frac{|D|}{|V|}\right)^2 |V+P_bV|\le |D+P_bD|\le \exp(o(s))|V|.
$$
Así se obtiene (7) uniformemente en $b$.

## Estabilidad binaria y contradicción

En la escritura $V=\{(x,xM)\}$, la aplicación $(x,y)\mapsto y+xM$ identifica el cociente por $V$. La imagen inducida de $P_bV$ tiene dimensión $\operatorname{rank}(P_{b_1}M+MP_{b_2})$. Por subaditividad la estimación se extiende a $B+B$. Tomar un menor invertible $T$ no aumenta el rango del error y multiplicarlo por $T^{-1}$ lo conserva. Es imprescindible suponer en esta subsucesión que $m=\operatorname{rank}M\ge c_0s$ antes de convertir $o(s)$ en $o(m)$.

La proyección de $V$ a $I$ es sobreyectiva con fibras uniformes. Para $E=D_I$ se tiene $\alpha=|E|/2^m\ge \exp(-o(m))$. Si $U$ es uniforme y $D_0(U)$ su distancia de Hamming a $E$, la desigualdad de diferencias acotadas da
$$
 \alpha\le \exp\big(-2(\mathbb E D_0)^2/m\big).
$$
Así $\mathbb E D_0=o(m)$. Para cada $x$ se puede elegir $U$ con $D_0(U)+D_0(U+x)\le2\mathbb E D_0$. La suma de los dos vecinos en $E$ pertenece a $(D+D)_I$ y queda a esa distancia de $x$. El error es uniforme sin necesidad de una unión sobre $2^m$ entradas. La sustitución de una diagonal cuesta exactamente la distancia de Hamming en rango, lo que da (10).

Comprobé la estabilidad con cotas finitas. Si el máximo de (10) es $D_*$, el defecto aditivo de $F$ es a lo sumo $3D_*$ y el de peso a lo sumo $D_*$. Para cada bit $f$ y su signo $\chi$, la media de $\chi(x)\chi(y)\chi(x+y)$ en parejas uniformes es $\sum_a\widehat\chi(a)^3$. Esta suma no supera $\max_a\widehat\chi(a)$, por Parseval, aun con coeficientes negativos. El error medio de la mejor función lineal binaria no excede el de aditividad. Por suma de errores se obtiene $L_0$ con $\mathbb E|F+L_0|\le3D_*$. Comparar en $x,y,x+y$ y promediar en $y$ da $\max|F+L_0|\le9D_*$, y por tanto defecto uniforme de peso $E_*\le10D_*$ para $L_0$.

Sea $z$ el número de salidas nulas y $h$ el de salidas que usan al menos dos bits. La entrada uniforme da $z\le2E_*$. Con bits independientes de media $1/4$, la salida con $w$ términos tiene media $(1-2^{-w})/2$, de donde $h/8-z/4\le E_*$. Si $u$ entradas no se usan en las salidas de peso uno, el indicador de esas entradas tiene imagen de peso a lo sumo $h$, luego $u\le h+E_*$. Se pueden conservar $m-u$ salidas de peso uno que usan entradas distintas y completar a una permutación. En particular $\max_x |F(x)+\pi x|\le9D_*+u\le139D_*$. Basta que $D_*=o(m)$.

Esta **misma** permutación se compara con todas las máscaras de $B$ mediante (9) y (10). Para cada $a\in A$, las discrepancias en las máscaras $1_{a=g}$ al variar $g\in G$ cuentan dos veces cada pareja donde las letras son diferentes. Hay por tanto $o(m)$ discordancias uniformemente en $a$. Las parejas usan coordenadas distintas, y los cambios por automorfismos se deshacen dentro de la clase de pruebas. Si $b_m=o(m)$ acota las discordancias, la unión sobre conjuntos excepcionales cuesta a lo sumo $\sum_{j\le b_m}\binom mj=\exp(o(m))$. Por (4) la probabilidad total es a lo sumo $\exp(o(m)-\eta(m-b_m))\to0$, cuando en realidad vale uno. Se concluye $\operatorname{rank}M=o(s)$.

La proyección a las últimas $d-k$ coordenadas de la cubierta de $B$ usa a lo sumo $\exp(o(s))2^{\operatorname{rank}M}$ patrones. Las $|G|$ máscaras determinan la misma proyección de cada elemento de $A$. Aplicar ahora las pruebas de clases del subgrupo trivial da $1\le\exp(o(s)-\eta(d-k))$, de donde $d-k=o(s)$ y $|B|\ge |V|=2^{d-o(s)}$.

Por último se elige $p$ **fijo** con $\lceil 2^p/|G|\rceil\le 2^{1/3}2^p/|G|$. Al codificar $p$ máscaras, la multiplicidad de cada palabra de salida es a lo sumo ese límite por coordenada elevado a $d$, aunque las entradas de $B$ sean dependientes. El coste $C_p t$ cae por debajo de $R_s$ finalmente. Se pierden a lo sumo $(s-d)\log_2|G|\le s/4+o(s)$ bits por la proyección y $d/3$ por el redondeo de fibras, en total a lo sumo $7s/12+o(s)$. La cota (5) exige perder al menos $s-o(s)$ bits. La diferencia lineal cierra la contradicción.

## Operador de cruces y anclas

El cambio $C_j^{-1}R(i,j)C_i$ conserva la diagonal y la inversión al intercambiar filas. Sólo depende de las letras de las dos filas en la coordenada correspondiente, con la letra base fijada. Para el ejemplo de permutaciones, premultiplicar todas las letras de una coordenada por la inversa de la letra base deja $R$ intacto. Los nuevos valores son todos los conmutadores si se usan todas las letras. Generan $G$ porque el subgrupo derivado es normal y no trivial.

Tomo los alfabetos efectivos de las filas de masa positiva. En cada índice activo la omisión de una letra en todas las anclas exige una prueba propia por ancla. Para $\epsilon=1/(4\log_2|G|)$ basta elegir el entero $L\ge1$ con $\eta\epsilon(L+1)>\log(2b)$. La unión de las elecciones de coordenadas y letras omitidas cuesta a lo sumo $(2b)^s$, y la independencia requerida es sólo la de las $L+1$ anclas. El número $L$ queda fijo antes de aplicar la estimación de Fourier con tasa $\eta/L$.

**Una coordenada.** Si todos los cocientes sucesivos están en $H$ para cada columna $j$, sus productos desde un ancla cualquiera hasta una con letra base, o en sentido inverso, muestran que todas las entradas en esa columna pertenecen a $H$. Las anclas visitan todas las letras de fila. Esto contradice la generación si $H$ es propio.

**Dos coordenadas.** Para una columna $j$, escribo $A_h=R_t(a_h,j)$ y $B_h=\phi(R_u(a_h,j))$. La igualdad $A_{h-1}A_h^{-1}=B_{h-1}B_h^{-1}$ da $B_{h-1}^{-1}A_{h-1}=B_h^{-1}A_h$. El factor común $c(j)$ va a la derecha. Si $j$ es un ancla se evalúa en ella y vale uno. Para $j$ arbitraria tomo un ancla $a_p$ de letra base en $t$ y otra $a_m$ con la letra de $j$ en $u$. Entonces
$$
 \phi(R_u(a_p,j))=\phi(R_u(a_p,a_m))=R_t(a_p,a_m)=1=R_t(a_p,j).
$$
Por tanto $c(j)=1$ sin exigir que el par de letras base aparezca entre las anclas. Por inversión, la igualdad en las filas ancla implica la de las columnas ancla. Para una fila $i$ cualquiera se toma un ancla con su letra $t$. Las dos filas $u$ coinciden en las columnas ancla y por cobertura de letras $u$ en todas las columnas. La igualdad resultaría universal, contradiciendo la ausencia de enlace.

**Elección del paso.** Para cada prueba se elige el último paso $h$ con algún valor fuera del subgrupo, sin fijar aún las filas intermedias. Hay al menos $m/L$ pruebas con el mismo paso. Fijadas las otras filas, la condición $p r_h(j_h) q\in xH$ con $q\in H$ equivale a $r_h(j_h)\in p^{-1}xH$. Es propia porque el conjunto de valores contiene la identidad al tomar $j_h=o$ y contiene un elemento fuera de $H$. Para una gráfica, la clase lateral $(a,b)H$ equivale a $r_t=a\phi(b)^{-1}\phi(r_u)$, una igualdad de funciones de letras diferentes. Las pruebas seleccionadas conservan sus soportes disjuntos. El condicionamiento deja intacta la ley de $j_h$, y de (2) se deduce la tasa $\eta/L$.

La elección del último paso es sustancial. Si los primeros valores están en $qHq^{-1}$ pero alguno está fuera de $H$, la multiplicación posterior por $q$ puede enviarlos todos a $qH$. El verificador encuentra 22 casos donde la regla del primer paso deja de producir una prueba propia.

**Pesos y extremos.** En $K^{2L}$ las dos transiciones de cada paso producen, en ese orden, $\rho(R(a_{h-1},j_h)R(a_h,j_h)^{-1})$. Condicionadas las anclas, se sustituye el peso total por $\mathbb E[W\mid g,\text{anclas}]$ de módulo a lo sumo uno. La estimación de Fourier admite esta dependencia y todas las coordenadas malas fuera del conjunto de pruebas. En el suceso excepcional de anclas se aplica Cauchy–Schwarz con $\mathbb E\|u(a_0)\|^2\|v(a_L)\|^2=1$, ya que los extremos se tomaron independientemente. Es válido aunque ambos tomen el mismo valor con probabilidad positiva y aunque haya puntos de masa muy pequeña. En $L^2$ de la ley de filas, la simetría hermítica de los pesos y la inversión de $R$ dan autoadjunción. Por tanto $\|K^{2L}\|=\|K\|^{2L}$. Tomar la raíz conserva una tasa exponencial fija.

## Órbitas, representaciones y reemplazo gaussiano

La relación de enlace, incluyendo cada coordenada consigo misma, es de equivalencia por inversión y composición de automorfismos. En cada clase se obtiene una acción diagonal con los automorfismos correspondientes. Las órbitas de cada clase se conservan para todas las transiciones. Sus elecciones son independientes al muestrear el estado uniforme y se ponderan por tamaño. Una órbita puede tener estabilizador no normal. El mapa $g\mapsto g x_0$ tiene fibras de igual tamaño, es equivariante para la multiplicación izquierda y no exige dotar de estructura de grupo al conjunto de clases. Su producto conserva las medias y los cruces en cada componente. Las etiquetas representantes conservan (2) y no tienen enlaces entre sí.

Con $\lambda(g)f(x)=f(g^{-1}x)$, el operador de sustitución $f(x)\mapsto f(gx)$ es $\lambda(g^{-1})$. Al sustituir $R(i,j)$ por su inversa se mantienen la base, la generación, la inversión al permutar los índices y la relación de enlace. En la acción regular, el complemento ortogonal de las constantes no tiene copias triviales. Las descomposiciones de sus potencias en tensores de irreducibles son ortogonales, incluidas las multiplicidades. Así se suman los cuadrados de las normas de los bloques con la misma cota de operador, sin multiplicar por el número de bloques. Para $|S|>d$ la contribución es a lo sumo $C^2e^{-2cd}\mathbb E_i\|(f_i)_S\|_2^2$. Parseval da la cola requerida.

Revisé el [resultado gaussiano](../notes/gaussian-crossings.md) en su versión de tipos con $R(a,a)=1$. Estos son los puntos que evitan supuestos de independencia adicionales.

* Una sola ordenación decreciente de las influencias ponderadas, cuya suma es a lo sumo uno, da por Jensen la cota $2^d/a$ en el eje $a$ para cada $i$. Las sustituciones conmutan con las proyecciones. Los momentos conjuntos de los prefijos finitos pasan al límite sin dividir por probabilidades de cilindros que tiendan a cero. La contracción en $L^2$ del promedio de sustituciones y la convergencia de las esperanzas condicionales permiten elegir una longitud de prefijo que crezca lentamente.
* Si el indicador de $\{g>0,H=0\}$ tiene masa $\beta>0$, dos copias en los argumentos enlazados son disjuntas casi seguramente. Acoplar sus palabras con un prefijo común de longitud fija conserva la continuidad absoluta de la ley de la pareja respecto de la independiente y ambas marginales. Dos aproximaciones por un mismo cilindro coinciden por la diagonal identidad. Con error menor que $\beta/4$ en cada aproximación, la discrepancia sería menor que $\beta/2$ en vez de $2\beta$. Así $H>0$ en $\{g>0\}$ y la hipótesis de cruces tendiendo a cero fuerza $\mathbb E H1_{\{Z=0\}}>0$.
* Para grado fijo $d$, el reemplazo de un bloque conserva los momentos de órdenes uno y dos condicionalmente a los demás. La estimación de cuarto momento por inducción en los bloques se aplica antes de fijar la realización del prefijo, y el multiplicador de la esperanza condicional tiene módulo uno y no cambia. Con $b_a$ la masa de influencia hasta ese grado, el error total se acota por una constante de $q,d,t$ por $\sum b_a^{3/2}\le d\sqrt{2^d/(\ell_k+1)}$. Este caso del principio de reemplazo se demuestra en la nota.
* En el círculo gaussiano, la semicontinuidad inferior da una cota superior exponencial al segundo momento de los coeficientes límite de cada grado, usando la cola a partir del grado anterior. El factor $\sqrt{2d+1}\exp(cd/4)$ en la banda compleja aún deja una serie sumable de supremos esperados. La suma es casi seguramente analítica y estacionaria. La ley conjunta en ángulo cero se identifica primero con corte de grado fijo y después al dejarlo crecer. A un cuarto de vuelta la independencia condicional se usa sólo antes del límite. El error de la identidad de esperanzas es a lo sumo $\|\varphi\|_\infty\|h-h^{\le d}\|_2$. La acotación de los segundos momentos da integrabilidad uniforme para pasar al límite con corte fijo. Una muestra no idénticamente nula tiene conjunto de ceros de medida cero. Por estacionariedad casi seguramente se anula en cero sólo si se anula en todo el círculo. Aproximar $1_{\{0\}}$ con funciones continuas acotadas en la identidad de esperanzas contradice la desigualdad anterior.

Aquí el alfabeto levantado es el mismo $G$ en todos los productos. Los tipos posibles se codifican por el mapa local y la letra, en un conjunto finito por la cota $b$. Se puede tomar la identidad entre tipos incompatibles. Si no hubiera una cota positiva común a todos los componentes de media al menos $\delta/2$, se elegiría una sucesión de cruces tendiendo a cero. Se puede aumentar su longitud con letras de acción identidad de las que las funciones no dependan, pues las proyecciones que usen alguna de ellas son cero. El argumento gaussiano ya sólo requiere la cola y la diagonal identidad, de modo que no hace falta generación en esas letras artificiales. Para $0<\delta\le1$ los componentes de media al menos $\delta/2$ tienen peso total al menos $\delta/(2-\delta)\ge\delta/2$. Los demás contribuyen una cantidad no negativa.

## Coste de las restricciones

Para una coordenada con $u$ letras efectivas hay $2^u-2$ funciones binarias no constantes. Cada función nueva tras restringir filas se extiende a las letras desaparecidas y por ello procede de una función previa. Pueden aparecer nuevas coincidencias entre coordenadas. El número total de incidencias sigue siendo la suma de $2^u-2$ por coordenada y el número $F$ de funciones distintas tampoco aumenta.

Si una función binaria aparece en al menos $M$ coordenadas, fijar el valor más frecuente conserva al menos la mitad de las filas y elimina al menos una incidencia en cada coordenada afectada. El coste total de esta regla es a lo sumo $(\log 2)2^b k/M$. En caso contrario, una lista que viole (2) tiene intersección de éxito no vacía. Una prueba unaria propia da una función no constante que se hace constante. Para una igualdad que falle en alguna fila se toma el indicador del valor de una de las salidas en esa fila. Se obtienen dos funciones antes distintas y después iguales. Al menos una era no constante porque existe una fila de éxito. Si la otra era constante, también lo será la elegida tras restringir.

Por disyunción de las coordenadas, una misma función no constante puede seleccionarse en menos de $M$ pruebas. Hay al menos $m/M$ distintas. Las que pasan a ser constantes desaparecen de $F$. Cada clase que conserva un valor no constante y junta $l\ge2$ funciones previas reduce $F$ en $l-1\ge l/2$. El descenso es al menos $m/(2M)$. La suma de los costes de esta segunda regla es a lo sumo $2M2^b k\eta$. Los dos potenciales enteros nunca aumentan y en cada paso baja alguno. Las elecciones de $M$ y $\eta$ de la nota conservan al menos $r\exp(-\theta k)$ filas. Si sólo quedan tres letras, una de ellas base, la única entrada libre fuera de la diagonal y de la fila y columna base genera con su inversa a lo sumo un grupo cíclico. Esta pérdida de generación impide aplicar automáticamente el teorema después de la restricción.

## Controles finitos

Leí y ejecuté el [programa de los candidatos](../experiments/simple_crossings.py). La [salida anterior](../outputs/simple-crossings.txt) coincide byte por byte. Las 21 602 disposiciones incluyen dos listas con el tipo base duplicado. Ocho disposiciones son consistentes con todas sus columnas ancla y se prueban 194 parejas sobre las relaciones máximas obtenidas. La parte de rango recorre las 168 matrices invertibles de orden tres. La vía de restricciones usa todos los 255 soportes no vacíos en tres bits y un rango de cuatro valores, suficiente para las igualdades de dos funciones con dominios de dos elementos.

El [verificador nuevo](simple-check.py) no importa el programa original ni lee sus resultados. Usa sólo la biblioteca estándar y aritmética exacta. La [salida independiente](../outputs/simple-review.txt) se repitió byte por byte, también cambiando la semilla de dispersión de Python. Una ejecución tardó unos seis segundos con Python 3.12.14.

* Construí $G=\mathrm{GL}(3,2)$ por columnas independientes. Los tamaños de clases de conjugación son $1,21,24,24,42,56$. Las únicas sumas posibles de tamaños que incluyen la identidad y dividen a 168 son 1 y 168. Comprobé la doble transitividad sobre las siete letras y el automorfismo exterior $\phi(g)=(g^{-1})^\top$. En una prueba de traslaciones con este automorfismo, omitir la conjugación interna necesaria a la derecha perdería 164 de las 168 soluciones.
* Para el tensor de dimensión 36 de la acción de suma cero con la acción torcida, tomé $z=g\phi(h)^{-1}$ y $\chi(z)=\#\operatorname{Fix}(z)-1$. La masa entera por pareja es 1200 si $z=1$ y $1+|\chi(z)|$ en otro caso. Los pesos valen $1,\mathrm i,-\mathrm i$ según el carácter sea positivo, negativo o nulo. La matriz sobre las 49 parejas de letras se comprobó entrada por entrada, separando las partes real e imaginaria. Al restringir al tensor queda sólo la recta del indicador centrado de la diagonal, con coeficiente matricial $\chi(z)/6$. El cuadrado de la norma es $1491097/2122849$. La ley de diferencias se reduce a la de $z^{-1}z'$ por invariancia bajo conjugación. Se verifican (2), las masas de los dos primeros niveles y la desigualdad de captura en el caso en que el primer nivel es la propia gráfica de $\phi$.
* Para un elemento $u$ de orden siete, los conmutadores iterados dan una palabra que detecta la identidad y los productos de conjugados recodifican el valor no trivial como $u$. Se verifican las 28 224 evaluaciones de los indicadores trasladados, las tablas de suma y producto binarios y el redondeo de las fibras de un codificador de diez bits.
* Enumeré 522 240 casos de fibras para grafos de aplicaciones lineales de tres bits a dos, todos sus subconjuntos no vacíos y las 32 diagonales. Para las 20 160 matrices de $\mathrm{GL}(4,2)$ se comprueban las estimaciones de rango, la aproximación por coeficientes de Walsh, los pesos de salida para bits de media $1/4$ y la completación a una permutación. Hay 24 matrices de error máximo cero, 3072 de error uno y 17 064 de error dos para la mejor diagonal en cada entrada.
* En las 7680 pruebas de anclas se comparan directamente los cocientes sucesivos. Se obtienen dos relaciones consistentes, una sin el par base entre las anclas. En otra tabla con cinco filas se enumeran 178 subgrupos propios y 336 automorfismos distintos, con 6920 verificaciones de la regla del último paso. El cálculo de $K^6$ usa las masas enteras $(2,3,5,7,11)$ y fases de cuarto de vuelta. La iteración directa, el producto interior de $K^3u$ y $K^3v$ y la suma agrupando 78 125 caminos por anclas y valor del producto dan el mismo número complejo. Hay cancelaciones estrictas en 3946 grupos. Sobre tres coordenadas, las dos primeras enlazadas mediante $\phi$, se comparan los cruces en los productos de órbitas de tamaños 147 y 196 y sus levantamientos a $G^2$.
* Para los alfabetos de tamaños $3,2,2$ se recorren los 4095 soportes no vacíos. En cuatro bits se prueban además las 256 gráficas de funciones binarias de los tres primeros bits. Las particiones de la unión disjunta de dos alfabetos realizan todas las pruebas de igualdad. Se verifica que ninguno de los dos potenciales aumenta y que el correspondiente a cada regla desciende en la cantidad prevista, incluso para listas con dos pruebas binarias disjuntas.

Estas comprobaciones finitas sirven para detectar errores de orden de multiplicación, de ponderación, de rango o de dominio. El paso a tamaños arbitrarios depende de los argumentos anteriores.

### Reproducción y versiones

Desde la raíz del proyecto se usaron las órdenes siguientes.

```bash
set -eo pipefail
export OPENBLAS_NUM_THREADS=1
python3 -B experiments/simple_crossings.py | cmp - outputs/simple-crossings.txt
python3 -B review/simple-check.py | cmp - outputs/simple-review.txt
PYTHONHASHSEED=1228 python3 -B review/simple-check.py | cmp - outputs/simple-review.txt
```

Huellas SHA-256 de las versiones examinadas. Los textos de consulta externos son copias locales. Las dos referencias a arXiv y la de Formal Conjectures identifican las versiones de origen.

```text
1eaf92552ec62c2f0d84e7ead25e57818cbc15fdfc5d5909bea8d99686e30b9f  review/versions/simple-powers-input.md
041f71a9ed28baca99c2aeeaa5799919c41a26f436c781a0eb57f80259ea3221  review/versions/simple-crossings-input.md
f33d4608a3de60c075b8a3e25200e8af9933335c7dc594f3ff1d3df1fa4d4990  notes/simple-powers.md
6f135aad8109890de3afabdd68f71454781beb5873c43df3e347bd9ca56ea514  notes/simple-crossings.md
4ec21378a8f1f15d43add586ca1214e8e2227c53d30877a0fa28d4d6a24131b6  experiments/simple_crossings.py
3376cefe8b091226ff450ec1064494a3a5957b4320019b494058a4e1aa3c9128  outputs/simple-crossings.txt
941d27c1e8dbfeb9f96cb09c150fe82279d84320e9af9434a007a27439470da5  review/simple-check.py
7861b2501820dd7a3fce4959dde2b07eee347f088ded2b7feb2debf0bb4f6f0a  outputs/simple-review.txt
0d3462d290af7626de54feb99c8fa134775e75bb1796a94be648c3e44f65a548  notes/gaussian-crossings.md
aacc6f902d04f50d14f27959784d7cb52848b22a37d6735663b2ab79cc89768a  notes/commutators.md
6e480923b83178fe79cbe96698606a1059f17fee4d82d68516bbf298cb17a82b  review/columns.md
d7891087abd0d0f1ba108022c5970a967fd98440ce9bc8d437d673243e8cb4e2  team/810/obstruccion/sources/0601431.txt
350a7725f68eeccd0e2efd8b55b6fbbf95374d81aba7c7a9d5493fdbd2c0164b  sources/2311.05762.txt
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
```
