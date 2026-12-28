# Agrupar los giros en cuadrados de tamaño fijado

28 de diciembre de 2026. Argumento de investigación sobre Erdős 810. En [giros completos](giros_completos.md) cada marca actúa en varias parejas sin fijar cómo se relacionan entre sí. Aquí se pueden exigir componentes de tamaño fijo y prescribir las orientaciones de todos los pares dentro de ellas.

## 1. Los cuadrados que se pueden imponer

Las tablas son propias, de lado $n$, con a lo sumo $Cn$ colores, $C\ge1$ fijo, y todos los rectángulos completos arcoíris. Llamamos $A$ a la máscara de las marcas y $D_n$ a una región del tablero que las contiene. Como funciones en la cuadrícula uniforme del cuadrado unidad, suponemos
$$
     1_{D_n}\longrightarrow 1_D\quad\text{en }L^1,
       \qquad A\longrightarrow p1_D\quad\text{en norma de corte},
       \qquad p=1/d
                                                               \tag{1}
$$
para un entero fijo $d\ge2$ y una región medible $D$ de medida positiva. Las etiquetas de fila y columna pueden estar reordenadas.

**Ejemplo de la conclusión.** Tomemos $m=d+1$, un ciclo dirigido de longitud $m$ y la máscara $m\times m$ que vale uno exactamente en la diagonal y en las posiciones de los arcos del ciclo. En las tablas grandes existen familias de copias de esta máscara con las siguientes propiedades.

* Cada copia consta de las filas y columnas de $m$ marcas distintas de un mismo color, colocadas en la diagonal. Todas sus $m^2$ posiciones están en $D_n$. Se exige la máscara exacta, incluidas las ausencias.
* En cada familia las diagonales son disjuntas y cubren todas las marcas salvo a lo sumo $\epsilon n^2$. A la vez las partes de los cuadrados fuera de la diagonal son disjuntas y cubren todo $D_n$ salvo a lo sumo $\epsilon n^2$. La diagonal de un cuadrado sí puede cortar la parte exterior a la diagonal de otro.
* Se puede exigir que ninguna pareja de marcas diagonales aparezca junta dos veces, incluso entre familias, y obtener al menos $cn$ familias para $c>0$ independiente de $n$.

Aquí y en lo que sigue $\epsilon>0$ es una constante arbitraria y se toma $n$ suficientemente grande en función de las constantes y de la convergencia. Entre las $m(m-1)$ posiciones fuera de la diagonal de cada copia hay exactamente $m$ activas. Ninguna de sus etiquetas se prescribe.

**Teorema.** Tomemos $m$ fijo y un grafo orientado $F$ en $[m]$, sin lazos ni pares de arcos opuestos. Para $d=2$ exigimos que sea un torneo. En las parejas no ordenadas de sus vértices fijemos una selección $B$ que contiene exactamente $m$ parejas con arco y $m(d-2)/2$ parejas sin arco. Se supone entero el segundo número. Valen las mismas conclusiones con la matriz de $F$ más la diagonal como máscara y con estas precisiones.

1. Sólo se usan para la segunda cobertura las dos posiciones de cada pareja de $B$. Las demás posiciones fuera de la diagonal siguen teniendo su valor prescrito por $F$ y se admiten coincidencias en ellas.
2. En la diagonal de cada copia se puede exigir que las marcas sean del mismo tipo en una tipificación arbitraria de las marcas en $k$ tipos, con $k$ fijo. Se pueden prohibir previamente hasta $\gamma n^{m+1}$ grupos de $m$ marcas diagonales, con $\gamma>0$ independiente de $n$.
3. Si se permite que parejas de marcas se repitan en familias distintas, se obtienen al menos $c'n^{m-1}$ familias, con $c'>0$ independiente de $n$, sin repetir nunca un grupo completo de $m$ marcas diagonales.

La conclusión del ejemplo toma $F$ igual al ciclo y $B$ todas las parejas. Para cualquier $m\ge d+1$ con $md$ par se puede tomar para $B$ un grafo $d$-regular que contiene un ciclo hamiltoniano. Por ejemplo en $\mathbb Z/m$ se toman los saltos de ambas direcciones hasta $\lfloor d/2\rfloor$ y, para $d$ impar, el salto antipodal. Marcamos en $B$ sólo los arcos de un sentido del ciclo hamiltoniano de salto uno. En $d>2$, fuera de $B$ se puede imponer cualquier orientación sin arcos dobles, incluso ningún arco. Este último caso da **ciclos inducidos tan largos como se quiera**, de longitud fijada antes de hacer tender $n$ a infinito, que cubren casi todas las marcas de cada familia como diagonales y como posiciones activas exteriores.

## 2. Pesos de grupos

Escribimos $h(e,f)=(x,y)$ si $e=(x,v)$ y $f=(u,y)$. Usaremos también $h(e,e)=e$. Sea $\delta>0$ una precisión auxiliar. Hay una distribución sobre listas de grupos disjuntos de marcas, cada grupo de un solo tipo y color y de tamaño al menos $\beta n$ para $\beta>0$ fijo, con las propiedades
$$
 \mathbb E\sum_M |M|\ge |A|-\delta n^2,\qquad
 \left\|\mathbb E\sum_M Q_M-1_{D_n}\right\|_1\le\delta n^2,       \tag{2}
$$
donde se suma sobre los grupos de una lista, $\|\cdot\|_1$ es suma sin normalizar y
$$
          Q_M(z)=\frac{d}{|M|}
                   \#\{(e,f)\in M^2:h(e,f)=z\}.
$$
Así el coeficiente $d$ cuenta el número medio de posiciones exteriores seleccionadas por marca.

Para mostrarlo basta el minimax de [giros completos, §2](giros_completos.md), que detallamos aquí para conservar la mezcla de grupos. Para una prueba arbitraria $H$ sobre el tablero de valores en $[-1,1]$ se busca una lista cuyo error contra $H$ sea pequeño. Sea $\theta>0$ pequeña. Partir las filas en clases $S$. En cada clase agrupar las marcas de $A$ por color y tipo y conservar los grupos de tamaño $s\ge\rho|S|$, con $\rho=\theta/(Ck)$. Los grupos pequeños cuestan a lo sumo $\theta n^2$ marcas. Para cualquier partición $\mathcal P$ de $K$ clases el núcleo $Q=\sum_M Q_M$ tiene entradas acotadas por $d/\rho$ al contar las marcas en la columna y clase correspondiente. En cada color por separado la norma de Frobenius es a lo sumo $d\sqrt{Kk}$ pues hay a lo sumo $Kk$ bloques de $s\times s$ disjuntos de entrada $d/s$.

Por el [incremento de energía de giros equilibrados, §2](giros_equilibrados.md) puede escogerse $\mathcal P$ de tamaño acotado tal que
$$
               |\langle H-H_{\mathcal P},Q\rangle|\le\theta n^2,
$$
donde se promedia por clase de filas en cada columna. En detalle, al fallar, mantenemos fijos los núcleos hasta ganar $(\theta\rho/(2d))^2 n^2$ en la norma cuadrática de la proyección sobre las clases. Antes de esa ganancia la discrepancia con el núcleo fijo supera $\theta n^2/2$. Algún color tiene discrepancia mayor que $\theta n/(2C)$. Refinar por los grupos de ese color hace constante su núcleo en cada nueva clase y columna, y gana al menos $\theta^2 n^2/(4C^2 d^2 Kk)$ por Cauchy. Aquí $K$ es el tamaño de la partición al fijar los núcleos. Cada paso divide cada clase en a lo sumo $k+1$ partes. Esto da una cota fija por ronda y hay una cantidad acotada de rondas. Se admite cualquier partición inicial de tamaño fijo.

La partición inicial puede elegirse con $\|dA_{\mathcal P}-1_{D_n}\|_1\le\theta n^2$ para todo refinamiento de tamaño acotado y $n$ suficientemente grande en función de esa cota. Basta aproximar $1_D$ en $L^1$ por una función escalonada sobre intervalos, redondear a la cuadrícula los extremos de sus intervalos de fila y usar
$$
       \|(A-p1_{D_n})_{\mathcal P}\|_1
             \le 2K n^2\|A-p1_{D_n}\|_\square=o_K(n^2).
$$
Los errores de las aproximaciones del indicador cuestan a lo sumo dos veces su norma $\ell^1$, por contracción del promedio. Ahora
$$
    \langle H_{\mathcal P},Q\rangle
            =d\sum_{f\ \mathrm{conservada}}H_{\mathcal P}(f)
            =d\langle H,A_{\mathcal P}\rangle+O(d\theta n^2).
$$
La primera igualdad se debe a que cada $f$ conservada tiene peso total $d$ como segunda marca y su fila está en la misma clase que la de cada primera marca. Si $K_0$ es la cota del número de clases, se retiran las clases de menos de $\theta n/K_0$ filas, perdiendo otras $\theta n^2$ marcas como máximo y a lo sumo $d\theta n^2$ en el producto escalar. Así se han conservado grupos de tamaño al menos $\beta n$ con $\beta=\rho\theta/K_0$, y para $\theta<\delta/(4d+4)$ se cumplen la primera condición de (2) y la segunda probada contra $H$. Por minimax, sobre la envolvente convexa de las listas que cumplen la primera condición y sobre el cubo de las pruebas, se obtiene (2).

## 3. Uniformidad dentro de los grupos

Cada grupo $M$ de tamaño $s$ tiene el grafo orientado con vértices sus marcas y con arco $e\to f$ para $e\ne f$ cuando $h(e,f)\in A$. No hay arcos opuestos por la condición de rectángulos. Escribimos
$$
      r_M=s^{-2}\#\{e,f\in M:h(e,f)\notin D_n\}.
$$
La contribución de $Q_M$ al exterior de $D_n$ vale $ds r_M$. Por la no negatividad y (2),
$$
               \mathbb E\sum_M s r_M\le\delta n^2/d.              \tag{3}
$$
Descartamos los grupos con $r_M>\sqrt{\delta}$, de masa esperada a lo sumo $\sqrt{\delta} n^2/d$ en número de marcas.

Sobre los grupos restantes, los tres estados para un par ordenado de marcas distintas son arco directo, arco inverso y ausencia de arco. Sus probabilidades modelo son
$$
                    p_+=p_-=1/d,\qquad p_0=1-2/d.
$$
Para cada estado $\sigma$ ponemos $Z_\sigma(e,f)$ igual al indicador de ese estado, cero en la diagonal. En norma de corte normalizada sobre $M$,
$$
             \|Z_\sigma-p_\sigma\|_\square
                        \le 2\sqrt\delta+o_\beta(1).              \tag{4}
$$
En efecto, para el arco directo, un rectángulo de marcas determina conjuntos de filas y de columnas sin repeticiones. Se usa (1), perdiendo a lo sumo $\beta^{-2}\|A-p1_{D_n}\|_\square$, más $p r_M$ al pasar a la constante y $1/s$ por la diagonal. La dirección inversa es la traspuesta. Para la ausencia de arco se resta de la matriz de pares distintos.

Fijado $F$, sea $P_F$ el producto de los $p_\sigma$ de sus parejas no ordenadas, contando cada pareja una vez con el estado según cualquiera de sus dos órdenes. Es positivo por las hipótesis. A cada inyección $\phi:[m]\to M$ que induce exactamente $F$ le damos peso
$$
                          \frac{1}{m P_F s^{m-1}}.                 \tag{5}
$$
Para un vértice $a$ y una marca $e$ escribimos $C_a(e)$ para el número de estas inyecciones con $\phi(a)=e$. Para $a\ne b$ y $e\ne f$ usamos $C_{ab}(e,f)$ con las dos imágenes prescritas y lo extendemos por cero a $e=f$. Si la pareja $a,b$ tiene estado $\sigma$, se cumple
$$
 \begin{split}
 \mathbb E_e\left|C_a(e)/s^{m-1}-P_F\right|&\le \zeta,\\
 \mathbb E_{e,f}\left|C_{ab}(e,f)/s^{m-2}
            -(P_F/p_\sigma) Z_\sigma(e,f)\right|&\le \zeta,       \tag{6}
 \end{split}
$$
donde $\zeta=O_{m,d}(\delta^{1/4})+o_{\beta,m,d}(1)$ y se usan medias uniformes.

Para comprobarlo, en el recuento de cualquier patrón finito sin más de una condición por pareja no ordenada se sustituyen los indicadores uno a uno por su valor modelo. Fijadas las demás variables, los factores que quedan se separan en funciones de los dos extremos por separado, con valores en $[0,1]$. Por integración de sus conjuntos de nivel, el coste por sustitución está acotado por (4). Las coincidencias no deseadas de imágenes cuestan $O_m(1/s)$. En el primer momento del recuento normalizado aparece así $P_F$. Para el segundo momento se pegan dos copias sobre el vértice fijado o sobre la pareja fijada, con una sola exigencia en la pareja común. Resultan $P_F^2$ y $P_F^2/p_\sigma$ respectivamente, con los mismos tipos de error. Al desarrollar el cuadrado de la segunda diferencia se usa $C_{ab}Z_\sigma=C_{ab}$. Estos segundos momentos dan (6) por Cauchy.

De (5) y la primera estimación de (6) resulta que las cargas de los vértices de $M$ difieren de uno en suma absoluta $O_{m,d}(\zeta s)$. Para cada inyección se asigna su peso a las posiciones $h(\phi(a),\phi(b))$ en **ambos órdenes** de cada pareja de $B$. Hay exactamente $m,m,m(d-2)$ parejas ordenadas de $B$ en los estados $+,-,0$ del modelo. Para cada estado de probabilidad positiva, este número es $mdp_\sigma$. Por la segunda estimación de (6), la carga conjunta de la posición $h(e,f)$ se aproxima a
$$
     \sum_{\sigma:\ p_\sigma>0}
         \frac{mdp_\sigma}{m P_F s}\frac{P_F}{p_\sigma}
                 Z_\sigma(e,f)
                  =\frac{d}{s}\sum_{\sigma:\ p_\sigma>0}Z_\sigma(e,f)
$$
con error absoluto total $O_{m,d}(\zeta s)$ al sumar sobre $e,f$. En la diagonal se pierde a lo sumo $d$ de $Q_M$. Si $d=2$, los pares sin arco tienen proporción $O(\sqrt\delta)+o_\beta(1)$ por (4), lo que cuesta $O(\zeta s)$ adicional. De esta forma se recupera $Q_M$ para la cobertura de posiciones, con error $O_{m,d}(\zeta s+1)$ en norma $\ell^1$.

Finalmente, podemos suprimir todas las inyecciones con alguna posición de su cuadrado fuera de $D_n$, incluso en las parejas no seleccionadas. Antes de ponderar son a lo sumo $m^2 r_M s^m$ por grupo. El coste en la suma de las cargas de marcas y de cruces es $O_{m,d}(r_M s)$ por (5). Los recuentos se mantienen por tanto con errores que tienden a cero en el orden de límites usado.

## 4. Selección de muchas familias

Tomamos dos clases disjuntas de vértices, una por las marcas de $A$ y otra por las posiciones de $D_n$. Cada inyección conservada forma una arista de tamaño $r=m+md$, con sus $m$ marcas y las $md$ posiciones de los cruces seleccionados. Las dos clases distinguen los papeles de una misma posición. Promediamos los pesos de las inyecciones sobre la ley de listas de (2), sumando los posibles aportes a una misma inyección.

Dada cualquier $\xi>0$, se puede elegir $\delta$ suficientemente pequeña en función de $\xi,m,d$, y después $n$ suficientemente grande en función de todos los parámetros, para que las cargas de los vértices difieran de uno en suma absoluta a lo sumo $\xi n^2$. En efecto (2) da las dos coberturas iniciales, (3) controla el coste de los grupos retirados tanto para sus marcas como para $Q_M$, y los errores de (6) se suman usando $\sum_M s\le n^2$. El término constante por grupo cuesta $O(n/\beta)$ por lista. Aunque $\beta$ puede depender de $\delta$, permanece fija en el límite en $n$.

Por (5) y la disjunción de los grupos en cada lista, la suma de los pesos de todas las inyecciones de un mismo conjunto de $m$ marcas está acotada por $J/n^{m-1}$, con $J=m!/(mP_F\beta^{m-1})$. Podemos suprimir $\gamma_0 n^{m+1}$ grupos prohibidos tomando $\gamma_0=\xi/(rJ)$, con un coste en la suma de las cargas a lo sumo $\xi n^2$. Recortamos las cargas que superan uno retirando sucesivamente el exceso en cada vértice. Como los excesos sólo disminuyen, se pierde a lo sumo $2\xi n^2$ en peso de las aristas. La suma de los déficits de cobertura queda acotada por $(2+2r)\xi n^2$.

Sea $Q=n^{m-1}/J$. Independientemente para cada conjunto de $m$ marcas, se elige a lo sumo una de sus inyecciones, cada una con probabilidad $Q$ veces su peso. Así no se repite el conjunto de marcas en los emparejamientos que se formen después. Cada grado es una suma de Bernoulli independientes de media igual a $Q$ veces su carga. Hay una elección en que todos los grados distan de su media a lo sumo $Q^{2/3}$, por Chernoff y una unión sobre los a lo sumo $2n^2$ vértices.

El codegrado de dos vértices es $O_{m,C}(n^{m-2})$ en toda realización.

* Dos marcas dejan como máximo $m-2$ marcas libres de un color fijado.
* Una marca y un cruce seleccionado fijan el color y al menos dos marcas al determinar las esquinas de ese cruce en su color.
* Dos cruces seleccionados distintos se pueden formar con sólo dos marcas cuando son los dos cruces de la misma pareja. En ese caso las marcas y su color están fijados. Si intervienen al menos tres marcas, hay a lo sumo $Cn$ elecciones del color y, al fijarlo, las filas y columnas de los dos cruces determinan las marcas que intervienen. Quedan a lo sumo $m-3$ libres.

Con $\Delta=\lceil Q+Q^{2/3}\rceil$ el codegrado es $o(\Delta)$. Regularizamos sobre copias como en el [§4 de giros equilibrados](giros_equilibrados.md), tomando esta vez $r$ verticales y un primo mayor que $\Delta+r$. Se usan rectas de pendientes distintas para suplir el déficit de cada vértice original. El codegrado nuevo no supera el máximo entre el anterior y uno. El teorema de Pippenger y Spencer da $(1+o(1))Q$ emparejamientos al restringir la coloración a una sola copia. El total de vértices omitidos, sumado sobre los emparejamientos, es a lo sumo
$$
                  \big((2+2r)\xi+o(1)\big)Qn^2.
$$
Para $\xi<\epsilon/(10+10r)$ al menos $Q/2$ emparejamientos cumplen las dos coberturas. Esto prueba el apartado 3 del teorema, incluso con las prohibiciones de antemano.

Para impedir también la repetición de parejas entre familias, usamos la mitad de $\gamma_0$ para las prohibiciones iniciales. Escogemos sucesivamente familias buenas y prohibimos cualquier grupo futuro que comparta dos marcas con uno ya usado. Cada familia contiene a lo sumo $n^2$ grupos y cuesta a lo sumo $\binom m2 n^m$ prohibiciones adicionales. Se pueden elegir al menos $cn$ familias para $c>0$ suficientemente pequeño. $\square$

## 5. Aplicación a una hipótesis de densidad positiva

La forma (1) puede imponerse después de retirar marcas en una hipotética familia densa del 810. En efecto, por compacidad en norma de corte de las máscaras bipartitas, tras pasar a una subsucesión y reordenar se tiene un límite $W$ con integral positiva. Se puede usar la forma habitual en cuadrículas, o bien obtenerla ordenando los vértices según una sucesión anidada de particiones de regularidad débil y pasando a una subsucesión diagonal para sus tamaños y densidades. Para cada nivel fijo la matriz promediada en sus bloques converge en $L^1$ a la matriz escalonada correspondiente. Estas funciones límite forman una martingala acotada y los errores de corte de las aproximaciones pueden tomarse tendiendo a cero.

Sea $W_n$ el promedio de $W$ en la cuadrícula uniforme. Fijemos $\tau>0$ con $\mu\{W>\tau\}>0$ y $\mu\{W=\tau\}=0$, y tomemos $p=1/d<\tau$. Se definen $D=\{W\ge\tau\}$ y $D_n=\{W_n\ge\tau\}$. Conservamos independientemente las marcas de $D_n$ con probabilidad $p/W_n$ y retiramos todas las demás. El límite de las máscaras medias en norma de corte es $p1_D$, pues los multiplicadores $p1_{D_n}/W_n$, entendidos como cero fuera de $D_n$, son acotados y convergen en $L^1$ a una función fija que se aproxima por combinaciones finitas de indicadores de rectángulos. La desviación de la media en norma de corte es $o(1)$ con probabilidad tendente a uno por Hoeffding y una unión sobre $4^n$ rectángulos discretos. Esto prueba (1) para una elección de recortes.

Todas las ausencias impuestas por el patrón se refieren a la tabla **después** del recorte. Cuando el otro cruce sigue ocupado, la condición arcoíris original ya obligaba a que la posición fuese un hueco. Una pareja sin arco puede tener uno de los cruces originalmente ocupado.

El teorema impone componentes de tamaño acotado y de forma prefijada en las familias de giros. No obliga a que los cruces de grupos distintos tengan pocos puntos en común si sus posiciones no pertenecen a la selección $B$, ni impone una orientación común al cambiar de familia. Sigue pendiente derivar una contradicción para la densidad positiva.

## 6. Ejemplos y comprobaciones

El [verificador](verifica_mosaicos.py) importa los datos de las [dos tablas de giros completos](verifica_giros_completos.py). En orden 12 se obtiene exactamente la primera configuración con $d=3,m=4$. En orden 18 se tiene $d=3,m=6$ y quedan dos arcos prescritos fuera de $B$. En ambos ejemplos cada marca es diagonal una vez y cada posición del tablero es cruce seleccionado una vez, sin excepciones.

Se comprueban también los márgenes de los recuentos en (6) en el modelo en que los estados de parejas distintas son independientes. Se enumeran todas las orientaciones para $(s,m,d)=(4,3,2),(5,4,2),(4,4,3)$, sin aleatoriedad. El recuento en un vértice fija una imagen y deja $(s-1)_{m-1}$ inyecciones posibles por cada papel. Con dos imágenes fijadas el número es $(s-2)_{m-2}$ por cada papel ordenado de estado compatible. Se usan productos descendentes. Estas comprobaciones no sustituyen el argumento de convergencia para grupos grandes. La [salida](verificacion_mosaicos.txt) se obtiene con

~~~sh
python3 -B verifica_mosaicos.py
~~~
