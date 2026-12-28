# Revisión de la recurrencia, los torneos y las familias de giros

28 de diciembre de 2026. Revisión independiente de `/root/review_tiles`, sin el diálogo de investigación ni contacto con los autores. Leí el [enunciado formal](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean), las siete notas, sus dependencias y las fuentes de los dos teoremas externos específicos. Los programas de los autores no intervienen en [mi comprobación](tiles-check.py).

**Dictamen general.** Acepto los siete resultados parciales en las versiones identificadas al final. Las objeciones de redacción y alcance en tres de las notas están resueltas. Queda abierta la cuestión de si existe una densidad positiva uniforme para el problema 810. El último apartado matemático de este informe contiene una observación nueva del revisor, separada del dictamen.

| Nota | Veredicto | Alcance que he comprobado |
|---|---|---|
| [Recurrencia](../team/810/construccion/recurrencia_diamantes.md) | Aceptada tras precisar la escala del error | Para un grupo común y cada número fijo de partes se admiten sólo $o(n^2)$ marcas sencillas. |
| [Torneos](../team/810/construccion/torneos_equilibrados.md) | Aceptada tras permitir clases vacías y precisar las dos coberturas | Cada torneo fijo acopla los $t^2$ papeles con inyectividad por papel, tipos y prohibiciones. |
| [Órdenes](../team/810/construccion/ordenes_marcas.md) | Aceptada tras precisar las dos distancias | Los cocientes representan orientaciones. Un ciclo por color basta para una cantidad fija de pasos con error aditivo arbitrariamente pequeño. |
| [Tipos de ciclos](../team/810/construccion/tipos_de_ciclos.md) | Aceptada | En las máscaras completas descritas por tipos y con $D=o(\log N)$ hay una región común de medida relativa $1-o(1)$ con a lo sumo $N^{o(1)}$ marcas por emparejamiento compatible. |
| [Mosaicos](../team/810/obstruccion/mosaicos.md) | Aceptada | Bajo la hipótesis (1), los cuadrados inducidos cumplen el balance para las parejas seleccionadas. La reducción a (1) puede borrar marcas. |
| [Potencias](../team/810/obstruccion/potencias_giros.md) | Aceptada | Para cualquier $0<p\le1/2$ fijo y bajo el límite prescrito, un mismo conjunto de huecos sirve para los pasos negativos y para numerosas permutaciones. |
| [Giros escasos](../team/810/obstruccion/giros_escasos.md) | Aceptada | Se admiten $n\theta$ grande y acotado y $o(n)$ clases fijadas antes de sortear las etiquetas. La desigualdad real (8) es válida. |

## El paso desde el problema 810

El enunciado cuantifica primero un $\epsilon>0$ y después todos los órdenes suficientemente grandes. No exige bipartición inicial ni coloración propia. En un corte aleatorio se conserva en media la mitad de las aristas. Completemos las dos orillas con vértices aislados hasta $n$. Si quedan $a n^2$ aristas, para cada fila agrupemos sus entradas por color. La suma de los tamaños al cuadrado sobre todos esos grupos es a lo sumo $|A|+2\binom n2\le2n^2$. Para dos columnas fijas hay a lo sumo una fila donde sus entradas tengan el mismo color, pues una segunda fila daría un rectángulo infractor. Vale el argumento traspuesto. Al eliminar en ambas orillas los grupos de tamaño mayor que $L=\lceil 8/a\rceil$ se pierden a lo sumo $4n^2/L$. Cada color restante se divide en $L$ emparejamientos por el teorema de coloración de aristas de Kőnig. La condición arcoíris se conserva. Es la [reducción inicial](columns.md) con constantes fijas.

En sentido inverso, con tablas de lado $n$ en todos los órdenes grandes, densidad acotada inferiormente y paleta de a lo sumo $Cn$, se toma para un grafo de orden $N$ el lado $\lfloor N/\max(2,C)\rfloor$ y se añaden vértices aislados. Una subsucesión sin control de los cocientes de órdenes no justifica ese paso. En las restricciones de máscaras de las notas tampoco se ha probado que una tabla general de densidad positiva deba satisfacerlas.

## 1. Recurrencia en grupos

**Objeción cerrada.** La [redacción inicial](versions/recurrencia_diamantes-input.md) decía «en casi todas las marcas». Una tabla con una única columna llena, con colores distintos, admite $F_{x,y}=\varnothing$ en cada marca. Así falla la interpretación relativa en tablas arbitrarias. La versión revisada da la excepción absoluta $o(n^2)$ y sólo deduce la relativa cuando $|A|=\Omega(n^2)$. En un emparejamiento de tamaño lineal la excepción sí es $o(n)$, incluso con un grupo diferente para cada emparejamiento.

**Ramsey y muestreo.** Si una caja de lado $M$ tiene densidad al menos $\delta/2$, una proporción al menos $\delta/4$ de las fibras del último eje tiene al menos $\delta M/4$ puntos. Para $L$ fijo y $M$ grande, una elección uniforme de $L$ índices queda dentro de una de estas fibras con probabilidad al menos $(\delta/8)^L$. Esto da la inducción en la dimensión. Para cada patrón de aumento hay que homogeneizar subconjuntos de tamaño uno o dos en cada eje. La inducción en el número de ejes con colores vectoriales es finita. Los tamaños se fijan en sentido inverso al orden de las homogeneizaciones. No hace falta que la caja obtenida tenga densidad fijada de antemano dentro de $G$.

En dos índices distintos de la caja muestreada, fijando todos los factores salvo los dos diferentes de un eje, se obtienen dos traslaciones bilaterales de variables independientes uniformes. La fracción esperada en $D$ es al menos $\delta$ y su probabilidad de ser al menos $\delta/2$ es al menos $\delta/(2-\delta)$. La cota de unión para las colisiones deja probabilidad al menos $\delta/3$. Las parejas de índices que al final recomienda Ramsey dependen de la muestra. Es esencial sumar la probabilidad sobre todas las parejas antes de inferir la densidad $c\ge\delta/(3M^{2d})$.

El triángulo monocromático de intervalos da dos bloques consecutivos. Con $x=bc,u=b'c,v=bc',y=b'c'$ se tiene $y=ux^{-1}v$ y $x=vy^{-1}u$. En la segunda identidad el orden de $v,u$ importa. Los tres colores hacia delante se leen en la primera coordenada de cada par de colores y los tres de retorno en la segunda. Para pasar a $E_x$ se usa un color adicional y se omite el neutro en todos los dominios. Un desplazamiento bueno sólo puede estar en la parte adicional. Quitar hasta $\eta n$ excepciones en cada origen descarta a lo sumo $2\eta n^2$ parejas ordenadas por clase. Si las infracciones se cuentan como rectángulos sin ordenar y sin color distinguido, la multiplicidad es a lo sumo cuatro, lo que conserva la contradicción con $o(n^3)$.

Para $U(q)$ la igualdad de las normas se obtiene multiplicando a la derecha por $\phi(\ell)^{-1}$. Basta un recubrimiento finito de diámetro estrictamente menor que $\rho$, con $q,\rho$ fijos. En la aplicación a intervalos, los márgenes de fases de caracteres no triviales módulo primo cuestan $O(\rho+1/p)$ por intervalo en proporción. En la máscara Bernoulli, el argumento codicioso de diferencias excluye el neutro y da $\Omega_s(n)$ conjuntos disjuntos. Los sucesos de ser huecos son independientes para una marca fija incluso condicionando a su ocupación. El resultado aleatorio es para una identificación de grupo prefijada.

**Contrastes finitos.** En los grupos diedral y cuaterniónico de orden ocho y el unitriangular de dimensión tres sobre $\mathbb F_3$, verifiqué todas las ternas $(x,u,v)$ después de despejar $y$. Intercambiar los factores inversos produce respectivamente 192, 192 y 11 664 fallos. Para $D=G$ y dos colores, busqué el mínimo de parejas recíprocas no ordenadas en ambos grupos de orden ocho. El mínimo es dos en el diedral y tres en el cuaterniónico. Descarté las listas de buenos que contienen estrictamente otra posible en ese origen, porque sustituirlas sólo reduce el número buscado. En las $2^{15}$ pinturas binarias de las parejas de seis puntos siempre hay al menos dos triángulos monocromáticos.

## 2. Torneos y posiciones

**Objeciones cerradas.** Con $|A|<t$ la palabra «partición» en la [primera versión](versions/torneos_equilibrados-input.md) no puede exigir $t$ partes no vacías. La revisión permite clases vacías en ambas familias. En este régimen se admite la familia sin copias. También comprobé la precisión final del §1 sobre «casi todo». Una tabla con una marca por color no admite ninguna lista. Las pérdidas son absolutas, a lo sumo $\epsilon n^2$ en las diagonales reunidas y $\epsilon n^2/t+o(n^2)$ para cada papel activo en su clase. En efecto, si hay $M$ listas, las diagonales tienen $tM$ marcas diferentes y un papel dado ocupa $M$ marcas distintas. Se aplica $M\ge (|A|-\epsilon n^2)/t$ y la cota del tamaño de cada clase. Para el reparto aleatorio se fijan antes del sorteo el torneo, $\phi$, la tabla, los tipos y las prohibiciones.

**Energía.** Las clases con densidad inferior a $\tau$ cuestan a lo sumo $\tau n^2$. Dentro de cada clase $S$ de filas se pierden menos de $CnLk\rho|S|$ marcas por grupos pequeños. Fijada la partición de una ronda, un rectángulo de peso firmado $1/s$ por grupo tiene norma de Frobenius a lo sumo uno. Los de un color tienen filas y columnas disjuntas. En una casilla de fila en $S$ hay a lo sumo $|S|$ contribuciones porque cada una necesita una marca distinta en la columna correspondiente. Esto prueba $\|W_i\|_F\le\sqrt{KLk}$ y $\|W\|_\infty\le1/\rho$ incluso con signos.

Mientras la proyección cambie a lo sumo $\kappa\rho n/2$ en norma de Frobenius, un fallo de (1) deja una correlación superior a $\kappa n/(2C)$ con algún $W_i$. Distinguir las filas del rectángulo testigo de cada grupo de ese color basta para proyectar $W_i$ exactamente. La ganancia cuadrática dividida por $n^2$ es al menos $\kappa^2/(4C^2KLk)$. Importa que $K$ queda fijo durante esa ronda. Pasado el umbral, la suma de las energías de las $t^2+1$ funciones aumenta al menos $(\kappa\rho/2)^2$. El número final de clases queda acotado antes de elegir $\sigma$. En (2), para cada segunda marca el peso tras promediar la primera es $1/\beta$. La suma sobre una columna de $S$ se controla por $|S|d_{Sy}(1+\nu)/d_{Sy}$.

**Dualidad.** El primal de dimensión finita es factible y acotado. Su dual cobra cada peso de vértice una vez y cada variable de arista con coeficiente $D_0n^{1-t}$. Los pesos superiores a uno se truncan sin perder factibilidad. Al probar cada dual se puede elegir una partición distinta. Lo utilizado uniformemente es la cota $K_0$, que fija la capacidad individual en el primal.

Para una sola arista del torneo, tras fijar los otros índices, los factores restantes se separan en dos funciones unarias de valores en $[0,1]$. Esta separación requiere una única condición en la pareja no ordenada. La sustitución por $\beta$ cuesta $\Delta_G(A)+\nu$ por término. El factor extra de una diagonal permanece unario. Para un peso $g_{ab}$ fuera de ella se quita primero el indicador del arco entre $a,b$, tanto si se evalúa en el cruce positivo como en el inverso. La estimación queda en la escala $s/\beta$ de (2). Las repeticiones de índices cuestan $O(1)$ por grupo. Una pareja prohibida colocada en dos papeles fijados cuesta a lo sumo $\tau^{-q}/(\rho\sigma n)$, y una lista recibe a lo sumo $D_0n^{1-t}$. Los términos que se multiplican por $\tau^{-q}$ pueden hacerse suficientemente pequeños antes de fijar $\rho,\sigma,\gamma$. Esto verifica (3) y (4), incluido el factor $1/t$ que sólo aparece después de asignar clases.

**Selección aleatoria.** Dos casillas distintas prescritas en papeles que usan $j\ge3$ índices admiten a lo sumo $Cn\cdot n^{t-j}$ extensiones. Con dos índices, o se ve la diagonal o ambas posiciones son traspuestas y recuperan las esquinas diagonales. El color queda determinado. El codegrado es $O(n^{t-2})$, y vale cero para dos papeles distintos sobre una misma casilla. Las cargas, condicionadas al índice correcto de la casilla, tienen media anterior y varianza $O(1/n)$. Sólo cuentan las parejas de copias que comparten otra casilla. El coste esperado de las desviaciones absolutas es $O(n^{3/2})$. En una parte fija, la suma de las medias condicionales se concentra porque dependen de índices de casillas diferentes. Así, recortar los excesos cuesta $o(n^2)$ con alta probabilidad. El redondeo independiente tiene escala $n^{t-1}/D_1$ y la cota de codegrado es de orden menor que ella. El argumento de coloración al final del informe da el tamaño pedido.

En el caso $\phi(a,b)=a$, al variar $a$ las clases distinguen los cruces de un paso fijo. Para $g\in S$, el arco $a\to ga$ fuerza el hueco correspondiente al paso inverso en cada origen, usando $g^{-1}a\to a$. La acción de grupo sobre cada lista es libre y el resto se fija. Para $g\ne1$, la inyectividad del cruce activo permite completar sus dos biyecciones parciales, primero por filas y luego por columnas. La observación sobre listas de etiquetas usa [prismas](../team/810/orquestador/prismas.md). Dado $D_G=O(n^3)$, la suma de cuadrados de multiplicidades es $o(n^4)$ y Cauchy con $O(n^2)$ entradas de lista da $o(n^3)$ parejas. La unión sobre un número fijo de arcos no agota el presupuesto.

**Comprobación de coincidencias.** En los triángulos cíclicos de la tabla de orden once de Potencias enumeré las $3^6$ funciones $\phi$ con diagonal fijada. Condicionando en una casilla con el mismo papel, el momento conjunto de los dos multiplicadores vale $3^{r-1}$ si las exigencias en las $r$ casillas comunes son compatibles y cero si hay conflicto. Aparecieron 80 190 casos de conflicto. Por eso la prueba sólo puede usar la independencia condicional cuando no hay otra casilla compartida. También conté los codegrados en todas las listas de $t=2,3,4,5$ marcas de un color en tablas latinas completas, relajando el torneo sólo para esta comprobación.

## 3. Órdenes y composición

**Objeción cerrada.** La [primera redacción](versions/ordenes_marcas-input.md) permitía entender que la distancia grande a $RC$ era la del cociente inverso. La inversión es una isometría de Hamming y transforma $CR$ en $RC$. Para $a\to b$ y $W=V_b V_a^{-1}$, la versión revisada especifica correctamente
$$
 d(W,CR)=d(W^{-1},RC)\le\epsilon n^2,\qquad
 d(W,RC)=d(W^{-1},CR)\ge |A|-\epsilon n^2.
$$
Para el sentido fácil, cada papel tiene su propia copia de las casillas. Se puede redondear directamente la solución fraccionaria antes del reparto, con el mismo argumento de codegrados. Las aplicaciones $h_{11}\mapsto h_{aa}$ son inyecciones parciales dentro de cada fibra de color y tipo y se completan allí a permutaciones. En la dirección difícil, una coincidencia en $e$ con un producto de dos pasos requiere el punto intermedio prescrito. El hueco inverso excluye esa coincidencia en cada marca cubierta. Asimismo $L\cap CR\cap RC=\{1\}$ porque para una imagen diferente de la marca inicial los dos puntos intermedios serían cruces activos.

Para formar un ciclo por color se cortan ciclos impares de longitud $t>4b/\epsilon$ con error inicial $\epsilon/2$. Basta excluir las $b$ primeras y últimas marcas de cada lista y las marcas añadidas. El primer coste es a lo sumo $2b|A|/t$ y se obtiene un único conjunto bueno para todos los pasos positivos y negativos pedidos. Esta concatenación no exige que los tipos se conserven.

Los ejemplos con $(p,u,v)=(7,2,5),(11,9,6)$ cumplen las afirmaciones por cálculo directo. Al rotar cada lista empezando en cada una de sus marcas se tienen $|A|$ listas que inyectan cada papel por separado. La forma $c=(vx-y)/(v-1)$ equivale, tras las biyecciones $x\mapsto vx$, $y\mapsto-y$, $c\mapsto(v-1)c$, a la suma del grupo aditivo. La conclusión sobre órdenes crecientes se sigue del [teorema 5 de Solymosi](https://arxiv.org/abs/1309.0133v1), p. 4, que cotejé en el original. Una parte de densidad positiva de $G\times G$ contiene, para grupos suficientemente grandes, un rectángulo de cuatro posiciones distintas con el mismo producto en dos esquinas opuestas. El umbral es uniforme en el grupo y en los cambios de coordenadas.

**Límite finito de la partición de Torneos.** En estos dos ejemplos y en los de Potencias de los mismos órdenes, la presencia de las inyecciones exactas no permite exigir además error cero en la partición con $\phi(a,b)=a$ para $t=3,5$ respectivamente. En efecto, cada color tiene exactamente $t$ marcas. Cubrir todas las diagonales requeriría una lista entera por color. Por ello toda marca $e$ tendría la misma clase que todo cruce activo $h(e,f)$ de su lista. En cada fila comprobé que estas igualdades conectan todas las marcas. La clase sería constante por fila. Como cada pareja de filas aparece en la diagonal de algún color, y las clases de las diagonales de una lista son distintas, serían necesarias al menos $p>t$ clases. La proposición asintótica mantiene un error aditivo.

## 4. Certificados de tipos de ciclos

En un solo bloque, el cofactor principal de $I-P_{g}^{\mathsf T}P_h$ vale uno para un ciclo único. Quitar el punto rompe el ciclo en una cadena y simultáneamente se pueden ordenar filas y columnas para obtener triangularidad con diagonal uno. Si hay más de un ciclo, uno de ellos evita el punto eliminado y da un vector del núcleo. El caso de un bloque unitario usa el determinante vacío. Para el producto rectangular de matrices que da el menor, Cauchy–Binet suministra a lo sumo $\binom{2l}{l-1}$ productos separables. Extender por cero fuera de la condición de las dos particiones multiplica por dos indicadores unarios. Así el rango es a lo sumo $4^D$.

Cada certificado da un único tipo por coordenada. Si contiene alguna marca activa, el soporte completo del certificado está en la máscara. Para las marcas de un emparejamiento compatible contenidas en él, la submatriz $B$ restringida a sus filas y columnas y ordenada por las marcas cumple $B\circ B^{\mathsf T}=I$. Al descomponer cada factor en sumandos de rango uno se ve que el producto entrada a entrada tiene rango a lo sumo $\operatorname{rk}(B)^2$. El número de marcas por certificado es a lo sumo $16^D$. El uso del soporte completo es indispensable para justificar los ceros de los cruces.

Sea $a_N=\sum_j d_j\log(1+\log d_j)$. La media del número de ciclos en $S_{d_j}$ es el armónico de orden $d_j$, por inserción sucesiva. Jensen y la separación de factores acotados del resto dan $\mathbb E\sum_j d_j\log k_j\le a_N=o(\log N)$. Tomar como umbral $\sqrt{a_N\log N}$ deja probabilidad excepcional a lo sumo $\sqrt{a_N/\log N}$, ajena a la máscara. El número de certificados restantes es a lo sumo $\exp(D+2\sqrt{a_N\log N})=N^{o(1)}$. Las marcas de $O(N)$ emparejamientos dentro de esa región suman $N^{1+o(1)}$. El exterior común cuesta $o(N^2)$ una sola vez.

La hipótesis de dimensión sí cumple una función. Para $(S_2)^s$ cada tipo identifica el elemento completo del grupo. Cada gráfica $h=gu$ es por sí sola una máscara admisible con un único emparejamiento. Las $N$ gráficas particionan el tablero, de modo que cualquier región común de densidad $1-o(1)$ conserva $(1-o(1))N$ marcas de alguna de ellas. Aquí $D$ es proporcional a $\log N$. El ejemplo afecta a la afirmación uniforme sobre emparejamientos.

Verifiqué los 40 319 menores principales de codimensión uno de los grados de uno a siete, contando cada punto omitido. Hasta grado cinco reconstruí los certificados por los ciclos e imágenes, ordenando los bloques por el mínimo del dominio. En grado cinco se obtienen 1 496 certificados para 14 400 parejas, con rango máximo 70 mediante eliminación entera. La prueba de rango para grados arbitrarios es algebraica.

## 5. Mosaicos

**Pesos y límite.** Para el test $H$ de valores en $[-1,1]$ basta una partición por filas. En un color, los bloques disjuntos de entrada $d/s$ tienen norma de Frobenius conjunta a lo sumo $d\sqrt{Kk}$. Para todo el núcleo, la cota puntual $d/\rho$ usa las segundas marcas en la columna y clase correspondiente. Al refinar por los grupos de un color se ganan al menos $\theta^2 n^2/(4C^2d^2Kk)$ en norma cuadrática mientras no se alcance el umbral de la ronda. Los $k$ grupos posibles por color en una clase inicial dan a lo sumo $k+1$ subclases en cada paso.

Para la partición inicial se aproxima $1_D$ en $L^1$ por una función escalonada, con redondeo de los extremos de fila. Un promedio posterior sobre subclases sigue fijando esa aproximación. Si $B=A-p1_{D_n}$, dentro de cada clase se separan las columnas según el signo de su suma de $B$. Quedan dos rectángulos y se obtiene $\|B_{\mathcal P}\|_1\le 2K n^2\|B\|_\square$. Primero se fija el límite del número de clases. Luego la convergencia en corte sirve simultáneamente para todas esas particiones. La selección de la partición según $H$ no cambia este orden.

Cada segunda marca retenida pesa $d$ contra $H_{\mathcal P}$. Las clases de filas pequeñas y los grupos pequeños cuestan en total a lo sumo $2\theta n^2$ marcas. El error en el producto escalar contra $H$ queda acotado por $(2+2d)\theta n^2$. Se aplica minimax finito a la envolvente convexa de las listas que ya cumplen la primera condición de (2), contra el cubo de tests. El supremo del producto escalar en ese cubo es la norma $\ell^1$. Así se obtiene una sola ley válida para la segunda condición, sin exigir que una única lista funcione para todos los tests.

**Estados y momentos.** Las marcas de cada grupo $M$ tienen coordenadas inyectivas. En él las dos direcciones de un cruce entre marcas distintas son incompatibles. Al descartar $r_M>\sqrt\delta$, la pérdida esperada en marcas es a lo sumo $\sqrt\delta n^2/d$. Para el indicador de arco directo, la discrepancia en corte respecto de $p$ cuesta a lo sumo $\beta^{-2}\|A-p1_{D_n}\|_\square+p r_M+1/s$. Trasponer da la otra dirección y restar ambas de la matriz sin diagonal da el estado sin arco.

Para el estado de cada pareja no ordenada se usa un solo factor, incluso al pegar dos copias por una pareja. Si $q=\binom m2$, las sustituciones del primer momento cuestan a lo sumo $q$ veces la discrepancia máxima. Pegar en un vértice cuesta a lo sumo $2q$ veces esa discrepancia y da $P_F^2$ como valor modelo. Pegar en una pareja cuesta a lo sumo $2q-1$ veces la discrepancia y da $P_F^2/p_\sigma$. La pareja común contribuye una vez porque el indicador es idempotente. Las identificaciones adicionales se pueden incluir en el recuento de homomorfismos, o descartar con coste $O_m(1/s)$. En el cuadrado de la segunda diferencia se usa $C_{ab}Z_\sigma=C_{ab}$. Por Cauchy la pérdida en media absoluta es $O_{m,d}(\delta^{1/4})+o_{\beta,m,d}(1)$.

La selección $B$ tiene $m$ parejas con arco y $m(d-2)/2$ sin arco. En los dos órdenes sus recuentos son $m,m,m(d-2)$, iguales a $mdp_\sigma$. Esto cancela el divisor $p_\sigma$ de cada estado posible y recupera $d/s$ por par, salvo el error de (6). Para $d=2$ sólo se realizan torneos y la contribución de los pares ausentes se controla por (4), sin dividir por cero. La diagonal de $Q_M$ cuesta $d$ por grupo. Eliminar las listas que salen de $D_n$ en alguna posición, incluso fuera de $B$, cuesta $O_{m,d}(r_M s)$ por grupo. Para $\delta$ fijo hay a lo sumo $n/\beta$ grupos por lista.

**Familias.** Cada arista usa $m$ vértices de marcas y $md$ de cruces. La disjunción de los grupos de una lista justifica el límite $J/n^{m-1}$ por conjunto de $m$ marcas, incluso al promediar. Quitar las prohibiciones y recortar excesos deja déficit total a lo sumo $(2+2r)\xi n^2$. Elegir como máximo una inyección por conjunto de marcas evita toda multiplicidad por reordenación y hace de cada grado una suma de Bernoulli independientes. El codegrado es $O(n^{m-2})$ por la misma distinción de dos o más índices que en Torneos. Los vértices de marcas y cruces que corresponden a una misma casilla se distinguen. Una arista no puede usar los dos.

Para $Q=n^{m-1}/J$, tras regularizar y restringir la coloración a una sola copia, se pueden completar las clases de color con emparejamientos vacíos hasta $(1+o(1))Q$. El número total de vértices omitidos es a lo sumo $((2+2r)\xi+o(1))Qn^2$. Si se desea que todas las familias sean no vacías incluso para un $\epsilon$ grande, se empieza con un error menor que $p\mu(D)/4$. El promedio da al menos $Q/2$ familias buenas sin repetición de grupos completos. Para impedir que se repita cualquier pareja se reitera la selección, prohibiendo a lo sumo $\binom m2n^m$ grupos por familia anterior. Se garantiza así $cn$ familias con $c>0$ suficientemente pequeño. Las distintas elecciones de $F$ y $B$ son previas al límite.

**Recorte de una sucesión densa.** La extracción por particiones anidadas usa la regularidad débil bipartita. Se puede refinar por un rectángulo de discrepancia mayor que $\lambda$ y ganar al menos $\lambda^2$ de energía por paso. Ordenando por los caminos de refinamiento y tomando una subsucesión diagonal para tamaños y densidades se obtienen funciones escalonadas límite que forman una martingala acotada. Esto justifica la compacidad que se necesita, con permutaciones separadas en ambas orillas. Los promedios de $W$ sobre las cuadrículas uniformes convergen en $L^1$ por aproximación por funciones continuas, sin exigir cuadrículas anidadas. Con $\mu\{W=\tau\}=0$ los umbrales convergen en medida y en $L^1$. Los multiplicadores acotados $p1_{D_n}/W_n$ tienen límite fijo en $L^1$, aproximable por combinaciones finitas de rectángulos. La multiplicación por cada indicador de rectángulo no aumenta la norma de corte. La concentración de las máscaras recortadas sigue de Hoeffding y la unión sobre $4^n$ rectángulos, por ejemplo con tolerancia $n^{-1/4}$ en norma normalizada. Las ausencias de las parejas sin arco son las del tablero recortado.

**Pruebas finitas.** Encontré por búsqueda de diferencias un ejemplo de orden doce con $X=(0,1,6,5)$ e $Y=(0,10,1,3)$. Para el de orden dieciocho usé las listas escritas en [Giros completos, §5](../team/810/obstruccion/giros_completos.md). Las dos coberturas son exactas, y en el segundo quedan los dos arcos exteriores $(2,5),(3,5)$. La recoloración de los arcos por su color de diagonal falla en el segundo caso. Para $(s,m,p)=(4,3,1/2),(5,4,1/2),(4,4,1/3),(4,3,2/5)$ calculé directamente los dos momentos con una y dos imágenes prescritas y los contrasté con el recuento de inyecciones pegadas. Para $s=4$ comprobé además, grafo por grafo, las desigualdades en norma de corte de los primeros y segundos momentos.

## 6. Potencias de una permutación

Para la ley de grupos y los recuentos se puede usar $d=1/p$ real. La integridad en Mosaicos se usaba al prescribir el recuento en $B$. En esta aplicación hay un torneo de $m=2t+1$ vértices y se cuentan por separado los $m$ arcos de cada paso. La probabilidad modelo es $P_F=p^{\binom m2}>0$, también para $p=1/2$. El peso marginal de un paso activo para $e\ne f$ es, salvo el error absoluto sumado de (6) de Mosaicos, $A(h(e,f))/(ps)$ dentro de un grupo de tamaño $s$. La diagonal omitida cuesta en una lista a lo sumo $n/(p\beta)$. Los términos del exterior se eliminan antes de pasar a las aristas.

La simetría de $W_{ef}$ da $l'_z\le q_z$. El coste agregado de truncar $l'_z$ a uno se controla por $\|q-1_{D_n}\|_1$. Se usa la misma carga objetivo en todas las capas inversas. Cada arista aporta tantas marcas como huecos de una capa fija, por lo que la diferencia entre $\sum l_z$ y $|A|$ es a lo sumo el error agregado. Poner $\pi_z=\max(l_z,\xi)$ cuesta a lo sumo $\xi n^2$ adicional.

Las $mt$ posiciones inversas de una inyección son casillas **distintas al olvidar las capas**. Este hecho permite multiplicar por los inversos de sus probabilidades de retención sin sesgo. Condicionada la retención de $z$, el factor propio vale $1/\pi_z$. Entre las $O(n^{m-1})$ inyecciones incidentes, cada una puede compartir otro hueco con sólo $O(n^{m-2})$ inyecciones, contando incluso las coincidencias en capas distintas. El número de ordenaciones por grupo es acotado y $\xi$ es fijo. La varianza de la carga es $O(1/n)$. La desviación total de las medias condicionales respecto de uno se estima agrupando primero por $z$. Las capas de un mismo hueco dependen del mismo suceso de retención. Después de agrupar sí hay independencia y cada sumando queda acotado. Esto justifica el coste $((t+2)\xi+o(1))n^2$.

Una vez sorteado $H$ se trabaja en el mismo suceso de alta probabilidad para todas las rondas. Los grupos prohibidos por las familias anteriores cuestan a lo sumo $crJ'\binom m2 n^2$ en las cargas. No se multiplica una probabilidad de fracaso por $cn$. El redondeo de Mosaicos se aplica a $r=m^2$ y al límite $J'n^{1-m}$ por grupo. Un emparejamiento con menos de $\epsilon n^2/3$ vértices omitidos deja a lo sumo ese número de puntos fijos y a lo sumo ese déficit en cada capa. Al añadir los puntos fijos, el error de una capa aumenta en a lo sumo su número. En el paso cero la igualdad es exacta. La convención matricial $U(e,Ue)=1$ da el sentido de las potencias del enunciado. Se puede reducir $\epsilon$ al comenzar para asegurar que las elecciones de $U$ sean diferentes.

Reconstruí el ejemplo de orden siete fijando $X_0=Y_0=0$ y usando $Y=5X$ y el conjunto prescrito de diferencias de huecos. Resultó $X=(0,2,6)$, $Y=(0,3,2)$. Para orden once usé las listas de la nota. Los pasos inversos de orden once tienen las mismas 55 posiciones de destino y las dos familias de pasos positivos cubren las 55 marcas. En dos ciclos de colores diferentes comprobé también el sorteo con probabilidades $1/4,1/2,3/4,1$. Tenían 19 huecos en la unión y el común aparecía en capas distintas. Para conjuntos de huecos $L,R$ y pesos $w_1,w_2$, el segundo momento mixto tras el sorteo es $w_1w_2/\prod_{h\in L\cap R}\pi_h$. Condicionar la presencia de $z\in L\cap R$ añade un divisor $\pi_z$. La enumeración con multiplicidades da ambos valores exactamente.

## 7. Giros escasos

**Dependencias.** Conozcamos una casilla y el papel que desempeña en un giro. Fijada la otra fila, en la columna conocida se localiza la marca diagonal de color $i$ y la otra se recupera por su fila e $i$. Vale la afirmación traspuesta. Para un par ordenado $i,j$, si se conoce $e$ o $f$, la posición de $j$ en la fila de $e$ o la columna de $f$ da $h$. Si se conoce $h$ o $h'$, sus coordenadas determinan ambas marcas de $i$. Esto deja a lo sumo dos posibilidades para el par **sin ordenar** de colores. Globalmente se fija $h$ una vez elegida la pareja ordenada de filas, de columnas o de colores y quedan a lo sumo $n$ posibilidades por orden. Hay a lo sumo $n^3$ giros porque las parejas diagonales son de un color y cada clase tiene tamaño a lo sumo $n$.

Si en cada parte las parejas no ordenadas de dos giros son diferentes, las dos diferencias son independientes en esa parte, incluso al compartir un índice. Se condiciona su etiqueta y se usan dos variables nuevas uniformes. La ley condicional resultante es constante. Las etiquetas independientes entre partes completan la prueba para el vector. El razonamiento admite grupos triviales y grupos de exponente dos.

**Concentración.** En [Giros equilibrados, §3](../team/810/obstruccion/giros_equilibrados.md), la capacidad allí llamada $D/n$ se escribe aquí $B/n$. La masa tras las prohibiciones es al menos $|A|-11\nu n^2$ con $\gamma=\nu/B$. La elección de $\nu$ depende sólo de la precisión y de los parámetros fijos. Cada giro incidente tiene a lo sumo un vecino distinto con posible dependencia local. Por no negatividad y cota máxima de peso resulta $\operatorname{Var}\lambda'_z\le2B\lambda_z/(n\theta)$.

Para una letra fija hay $O_C(n^2)$ giros incidentes. Entre éstos, por cada primer giro a lo sumo $6n$ segundos comparten alguna pareja. Ésta es la cuenta que produce $O_C(n^4\theta^2+n^3\theta)$ en el segundo momento de $N_l$. La sustitución de una etiqueta en la suma de desviaciones cuesta en cuadrado medio $O_{B,C}(n^2+n/\theta)=O_{B,C}(n^2)$ cuando $n\theta\ge1$. Efron–Stein para funciones de variables independientes da $\operatorname{Var}\Phi=O(n^3)$. Esta estimación, junto con elegir $K$ grande en la media, sí garantiza alta probabilidad para $n\theta$ acotado.

Globalmente hay $O(n^4)$ parejas problemáticas. Para la clase $\alpha$ basta mayorar la probabilidad conjunta por $\theta\mu_\alpha$, con lo que la varianza de su masa es $O_B(n^2\mu_\alpha/\theta)$. La suma esperada de los errores absolutos dividida por $n^2$ es $O_B(\sqrt{s/(n^2\theta)})=o(1)$. Esta conclusión requiere $s=o(n)$ en el caso extremo y una partición prefijada. Los dos recortes cuestan en total a lo sumo $2\eta n^2$ porque los excesos sólo disminuyen. Queda la masa de al menos $|A|-4\eta n^2$.

**Quinta parte.** El sobrecoste en plazas es $O(s+n\sqrt{ns})=o(n^2)$ y el mínimo de plazas por clase es $\omega(n)$. Tras condicionar en las etiquetas, los sorteos de los giros son independientes. En un vértice, un grado de media y varianza a lo sumo $Q$ tiene exceso esperado sobre $\lceil Q\rceil$ a lo sumo $\sqrt Q$. La suma de los excesos se acota por $6n^2\sqrt Q$ para $n$ grande. El número esperado de pares que además de un vértice original comparten plaza es $O(n^2Q^2/\min r_\alpha)=o(n^2Q)$. Basta usar las parejas anteriores a cualquier supresión. Así la existencia de una realización con (6) sale de una esperanza, sin aplicar una unión de colas de Chernoff para grados de media acotada.

La linealidad inicial sigue de que dos posiciones con sus papeles determinan el giro. Al corregir las colisiones de la quinta parte se preserva el codegrado uno. La coloración da a lo sumo $(1+3\eta)Q$ clases. Si menos de $Q/2$ fueran grandes, su capacidad conjunta sería a lo sumo $(1+3\eta)Q|A|-Q\epsilon n^2/4$, inferior a (6) para $\eta<\epsilon/100$ y $|A|\ge\epsilon n^2$. El exceso de las plazas sobre las masas objetivo cuesta $o(n^2)$ en cada clase de color del hipergrafo. Sumando el defecto de tamaño del emparejamiento y dos veces el exceso total admisible se obtiene (2). Las familias vacías indexadas del otro caso cumplen (2) porque su error es $|A|$.

**Sumas y límites.** Con $q=\lfloor\sqrt{n/(2K)}\rfloor$ se cumple $n(q-1)/q^3\ge K$ para $q\ge2$ y $s=q-1=o(n)$. Las diferencias de (1) tienen los signos que hacen coincidir $s(e),s(f),s(h)$ módulo $q$. Reemplazar $j$ por $i$ cambia la suma de $h$ en $d\ne0$. El reparto de los incrementos de (2) es agregado. La cota real (8) se obtiene sumando tres funciones que en la tabla completa se cancelan por marca. Cada papel activo omite exactamente $r$ marcas, y $25+9+2=36$. Si la densidad es al menos $a>0$, los $r'$ giros descartados por incumplir la igualdad real satisfacen
$$
 \frac{|A|/3-2\epsilon n^2-r'}{16}\le36(\epsilon n^2+r').
$$
Por ejemplo $r'/n^2\ge(a/3-578\epsilon)/577$. Esto prueba la afirmación para $\epsilon$ suficientemente pequeño. El caso real y el modular no son intercambiables.

**Dependencia local efectiva.** De las 7 588 tablas admisibles de lado tres con paleta de tres símbolos, 36 permiten repetir una pareja no ordenada de colores en un papel y casilla. Un testigo con índices desde cero es
$$
 \begin{pmatrix}
 \cdot&0&1\\
 0&1&\cdot\\
 1&\cdot&0
 \end{pmatrix}.
$$
En el hueco $(0,0)$ los dos giros llegan con órdenes opuestos de los colores. Exigir sólo igualdad de etiquetas de color módulo $q$ los activa juntos. Con peso inicial $1/2$ en cada uno y cero en los demás, la varianza es $q-1$ y la cota con factor dos es $q$. El ejemplo muestra que no se puede suponer independencia local, incluso admitiendo añadir filas y columnas aisladas y reescalar los pesos. Para la condición diagonal de diferencias no nulas, usando todos los giros, comprobé la varianza y la desigualdad de Efron–Stein por las $2^8$ y $3^8$ asignaciones. Los controles de las tablas de órdenes siete y once reproducen 8 de 21 y 26 de 55 giros con igualdad real en los representantes prescritos.

## 8. Teorema de coloración usado en cuatro notas

Cotejé los datos de [Pippenger y Spencer, JCTA 51 (1989), 24–42](https://doi.org/10.1016/0097-3165(89)90074-5) con Crossref y la formulación explícita de [Kang, Kelly, Kühn, Methuku y Osthus, teorema 2.3, p. 4](https://arxiv.org/abs/2106.13733v3). Para cada uniformidad fija $r$ y tolerancia $\eta>0$ existe $\delta>0$ tal que, en un hipergrafo $r$-uniforme regular de grado $\Delta$ y codegrado a lo sumo $\delta\Delta$, bastan $(1+\eta)\Delta$ colores de aristas. La formulación permite fijar de antemano un umbral de grado para codegrado uno.

En las cuatro regularizaciones, cada vértice con déficit $l$ recibe en cada copia una arista por pendiente elegida. Una pendiente y la copia determinan la ordenada en el origen. Dos copias distintas de un mismo vértice determinan a lo sumo una recta, pues las $r$ abscisas son distintas en el cuerpo primo. Ninguna arista antigua contiene dos copias de un mismo vértice y ninguna nueva reúne vértices originales diferentes. El nuevo codegrado se acota por el máximo entre el anterior y uno. Restringir la coloración a **una** copia original conserva los emparejamientos, descartando todas las aristas añadidas.

En Torneos, Mosaicos y Potencias se aplica con $o(\Delta)$ y $\Delta\to\infty$ a parámetros fijos. En Giros escasos basta aumentar $K$ hasta que $1\le\delta\lceil Q\rceil$ y $(1+\eta)\lceil Q\rceil\le(1+3\eta)Q$. El [programa](tiles-check.py) verifica las regularizaciones para uniformidades 4, 5, 9 y 16 con vértices aislados y codegrados iniciales mayores que uno. Estas verificaciones conciernen al paso de regularización.

## 9. Observación propia del revisor, pendiente de arbitraje separado

En las mismas hipótesis reales de (8) de Giros escasos, el mejor coeficiente universal es **3**. Se puede demostrar sin usar las estimaciones asintóticas. Para $|x|,|y|,|z|\le L$ definamos
$$
 P(x,y,z)=\frac{(2z-x-y)^2}{12}-\frac{(x-y)^2}{4}\ \ge -L^2 .
$$
Por expansión directa,
$$
 P(a,b,c-d)+P(a,c,b-d)+P(b,c,a-d)=d^2.
$$
Para $d=0$ se obtiene la cancelación en cada marca al distinguir sucesivamente las tres coordenadas. En un giro con sumas reales iguales se tiene
$$
 d=a_x-a_u=b_y-b_v=c_i-c_j,\qquad
 (a,b,c)=(a_x,b_y,c_i).
$$
Los tres términos corresponden a $h,e,f$ en ese orden, distinguiendo en ellos respectivamente el color, la columna y la fila. Si en cada papel se sumara sobre todas las marcas, el total sería cero. En los giros seleccionados faltan $r$ términos por papel, cada uno de valor al menos $-L^2$. Por tanto
$$
 \sum_\omega (a_x+b_y+c_i-s(h))^2 = \sum_\omega d^2 \le 3L^2r.
$$

La igualdad con lado izquierdo positivo se alcanza en la tabla de lado cuatro
$$
 \begin{pmatrix}
 \cdot&2&1&\cdot\\
 2&\cdot&\cdot&0\\
 1&\cdot&2&\cdot\\
 \cdot&0&\cdot&2
 \end{pmatrix}
$$
con etiquetas de filas y de columnas $(1,-1,0,0)$ y etiquetas de los colores $0,1,2$ iguales a $1,-1,0$. Cada par de filas comparte a lo sumo una columna activa y los colores son propios. Las ocho marcas tienen suma real cero. Tomando índices desde cero, las seis parejas ordenadas de marcas diagonales son
$$
 \begin{array}{lll}
 ((0,1),(2,2)) & ((1,0),(3,3)) & ((2,2),(1,0))\\
 ((3,3),(0,1)) & ((2,0),(0,2)) & ((3,1),(1,3)).
 \end{array}
$$
Los cuatro papeles son inyectivos por separado y todos los incrementos son $\pm1$. Por tanto $L=1$, $r=8-6=2$ y el lado izquierdo es seis. En las 177 147 asignaciones ternarias de estas once etiquetas, conservando sólo los giros de igualdad real, se alcanzó la igualdad positiva dos veces. El testigo fijo y la identidad bastan para la afirmación de optimalidad. La mejora no resuelve el 810.

## Reproducción

Ejecuté el [verificador independiente](tiles-check.py) con Python 3.12.14 y biblioteca estándar, sin sorteos ni redondeo numérico. Dos ejecuciones dieron la misma [salida](../outputs/tiles-review.txt) byte por byte. Desde la raíz del proyecto se puede comprobar con

~~~sh
python3 -B review/tiles-check.py | cmp - outputs/tiles-review.txt
~~~

El arbitraje es matemático y computacional. No incluye una verificación en Lean ni un dictamen de prioridad bibliográfica. Los controles finitos no demuestran los límites asintóticos. Las tres copias de entrada archivadas concuerdan con las huellas tomadas antes de comunicar las objeciones. Las otras cuatro notas conservaron sus huellas iniciales.

La copia local del enunciado y la descargada del enlace inicial dieron el mismo SHA-256, `68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f`. Para los archivos del árbol de trabajo verifiqué las siguientes huellas.

## Huellas SHA-256

```text
03ae42445b029736e291ebdda0a4be75c64e81f16f9e1b94ea2629c8bee0a856  review/versions/recurrencia_diamantes-input.md
12d44f8a2468f7d85f972a408ab854b35324f65800a51933d2343bfc71159cb3  review/versions/torneos_equilibrados-input.md
8f37e2d8f752926780a64f49b089d0f280daa1cc2ece1642abd1a13281f96fd2  review/versions/ordenes_marcas-input.md
01e151bb87680d1aee7be42d0ba3ed75b3d8170cb85f02e972d91d1981304417  team/810/construccion/recurrencia_diamantes.md
384ae5ce6774bf8888b784dc256c5048b9bd8368d6ac8f5b4feece80422848c4  team/810/construccion/torneos_equilibrados.md
d758af91eff52900d69c94f464db69312d1e74c0ffa718552faec5ac806cd3a9  team/810/construccion/ordenes_marcas.md
49e937a3233f480deafd53d65819e09d5a0ab88fdaf51b40aedb5035e9baac04  team/810/construccion/tipos_de_ciclos.md
12e446c8a7e58d3d998e70db4cee14dcc23c443e475e810ffa723c8b6caabc4d  team/810/obstruccion/mosaicos.md
42ad0175fc01104a9823bfaad27ea727bb896afb95ccdb52c55c6abc521b1866  team/810/obstruccion/potencias_giros.md
e77a09569fcbd0dab602e1c2463d74ce239f8abc8467b59e29646f4201e3441a  team/810/obstruccion/giros_escasos.md
d320ce7d33e05a830c0577d471b1a76f69d510d4679df33da2a7c5bc299077e3  team/810/obstruccion/giros_equilibrados.md
8a74dbd8171678f0036ada7b9d6695fefa95c59dbd3b14f6d4deabb77f65c5c3  team/810/orquestador/prismas.md
ee23307101a5ced9953eb845b2a58c795285396058349a3d5bbbc05855fda13c  team/810/obstruccion/giros_completos.md
2f5de9761d66d7d136dd284c57f2eddefed635aebcaabfd8878d60f130d519ad  review/tiles-check.py
142917fd02f58c913380f5a680cacd513d50088ab01dab4efc99225091af9508  outputs/tiles-review.txt
```
