# Revisión independiente de la vía de los bloques del problema 810

27 de diciembre de 2026. Revisión matemática de los cuatro textos indicados. La verificación parte del enunciado formal y de las hipótesis de cada texto. No se presupone la validez de los argumentos a los que remiten los enlaces internos.

## Dictamen

**Las cuatro implicaciones matemáticas son válidas bajo sus respectivas hipótesis.** En particular, la densidad máxima de una selección con todos los rectángulos completos arcoíris converge a cero en probabilidad en el modelo triangular aleatorio descrito. La única objeción al texto inicial se refería a la supuesta necesidad de toda la aleatoriedad en el último párrafo. La nueva versión la resuelve. No quedan objeciones abiertas a esos resultados.

**La pregunta 810 continúa sin respuesta por esta vía.** La afirmación para cuadrados latinos generales sigue siendo necesaria. El anidamiento compatible y el control espectral de los bloques son hipótesis adicionales. Las demostraciones tampoco producen una familia de densidad positiva.

## Enunciado y reducción de alcance

En el enunciado Lean se cuantifica primero un único $\epsilon>0$ y después todos los órdenes suficientemente grandes. Los cuatro vértices son distintos, las cuerdas están permitidas y la coloración inicial solo debe ser simétrica en las aristas. La negación pide para cada $\epsilon>0$ órdenes arbitrariamente grandes en los que ningún ejemplo alcance esa densidad.

Se puede precisar la comparación sin presuponer la coloración propia, la bipartición ni la completabilidad. La pregunta tiene respuesta afirmativa si y solo si existe $\rho>0$ tal que, para **cada** potencia de dos $m$ suficientemente grande, algún cuadrado latino de orden $m$ permite seleccionar al menos $\rho m^2$ posiciones con todos los rectángulos completos arcoíris. Aquí el cuadrado latino es arbitrario.

1. Partimos de $e\ge\epsilon n^2$ aristas. Formamos el grafo de conflictos sobre las aristas, uniendo las incidentes del mismo color. Un conflicto $yx,xz$ determina el par exterior $\{y,z\}$. Otro centro común daría el ciclo de cuatro vértices con repetición de color. Por tanto hay a lo sumo $\binom n2$ conflictos. En una ordenación aleatoria, las aristas que preceden a todos sus vecinos de conflicto forman un conjunto independiente. Por Cauchy–Schwarz su tamaño esperado es al menos $e^2/(e+2\binom n2)\ge 2\epsilon^2 n^2/3$.
2. Un corte retiene al menos la mitad de esas aristas. Aislando posiciones adicionales se obtiene una tabla parcial propia de $n$ por $n$ con a lo sumo $n$ colores y al menos $\epsilon^2 n^2/3$ entradas. La condición arcoíris se conserva al borrar aristas.
3. Rellenamos los huecos con $n$ símbolos nuevos según la suma cíclica de fila y columna módulo $n$. Queda un cuadrado lleno sin repeticiones en filas o columnas sobre $2n$ símbolos. El grafo bipartito de filas y símbolos ausentes tiene grado $n$ en cada fila y a lo sumo $n$ en cada símbolo. Se pueden agregar $n$ filas ficticias y completar los grados a $n$ emparejando los excesos de capacidad, permitiendo aristas paralelas en la parte ficticia. Hall descompone este multigrafo regular en $n$ emparejamientos perfectos sucesivos. Al restringirlos a las filas reales dan $n$ columnas nuevas. En el rectángulo latino de $n$ por $2n$ resultante, el grafo de columnas y símbolos ausentes es regular de grado $n$ en ambos lados. Sus emparejamientos perfectos dan las últimas $n$ filas. Solo se seleccionan las entradas del corte original. Se alcanza densidad $\epsilon^2/12$ en orden $m=2n$, en particular para todas las potencias de dos grandes.
4. Recíprocamente, para un orden pedido $N$ tomamos la mayor potencia de dos $m\le N/2$, representamos las posiciones seleccionadas como aristas bipartitas y completamos con vértices aislados. Hay $m\le N$ colores y al menos $\rho N^2/16$ aristas. Cada ciclo de longitud cuatro corresponde a un rectángulo completo.

Esta reducción explica por qué los órdenes diádicos bastarían con **todos** los cuadrados latinos. No asegura que los colores de un bloque compartan prefijo ni que los operadores de los bloques tengan pocos valores singulares grandes. Una cota de probabilidad en el modelo aleatorio admite excepciones en cada orden.

## Transferencia exacta

Se usa la regla sobre $A,H$ en el tablero mayor. El conjunto auxiliar máximo es único porque cada posición prohibida se excluye por una pareja del mismo color y una posición fija de $A$. Las exclusiones son individuales.

Para dos copias diagonales de $D$, la coincidencia del macrocolor y del color interno da coincidencia real. Copiar la misma posición en las dos diagonales produce dos entradas distintas del tablero grande. Si $A_U\supseteq A_D$, queda $A_D\cap H_V=\varnothing$. Copiar dos posiciones distintas del mismo color interno, en ambos órdenes, excluye todo cruce en $H_V$ cuyo compañero esté en $A_D$. Así $H_V$ sirve como conjunto **auxiliar** de $D$, con nueva unión $A_D\cup H_V$.

Si hay a lo sumo $T$ tipos, el más frecuente da al menos $m^2/T$ ternas. Dos proyecciones cualesquiera determinan la terna por la propiedad latina, luego los triángulos correspondientes son disjuntos en aristas. El lema de eliminación de triángulos da $\Omega_T(m^3)$ triángulos en las tres proyecciones, de los que a lo sumo $m^2$ son los iniciales. En un triángulo adicional $(i,j,z)$ las tres ternas que aportan sus aristas han de ser distintas. Tienen la forma $(i,j,z')$, $(i,j',z)$ y $(i',j,z)$ con $i'\ne i$, $j'\ne j$, $z'\ne z$. Dan los tres bloques requeridos. El cuarto queda libre.

El número de tipos para esta parte depende del orden inferior $K$. Basta registrar posiciones y colores internos, sin el conjunto auxiliar. En cada descenso el nuevo auxiliar proviene de la unión en $V$, con las subposiciones alineadas. Parte de densidad mínima cero y aumenta al menos $p$ en cada bloque inferior. Al final se suma la propia máscara de densidad al menos $p$. Se obtiene $(L+1)p\le1$, incluido $L=0$. El mismo argumento con una media global no controla el cuarto bloque. Por ejemplo, sobre una tabla latina $2$ por $2$ se pueden ocupar ambas diagonales de un color y solo uno de los otros dos lugares. El producto con una selección arcoíris interior reproduce tres máscaras y deja la cuarta vacía. Toda pareja de igual color que venga de dos macroceldas distintas tiene un cruce ausente, y para una misma macrocelda se usa la regla interior.

## Acoplamiento con excepciones

Rehice el argumento para un alfabeto finito fijo. La simetría de $E_D$ permite pasar de cada pareja permitida a la medida uniforme sobre sus dos órdenes, incluidos los lazos. Esto caracteriza exactamente las marginales posibles por $C_D$. Para una marginal que no cumple las condiciones hay un $D$ de masa positiva fuera de la restricción correspondiente. Separar del compacto convexo $C_D$, restar el supremo sobre él y reescalar da el test de norma uniforme a lo sumo uno. Si $C_D$ es vacío se toma la constante uno. En el compacto a distancia al menos $\epsilon$ de las admisibles hay una lista finita de tests con margen común $\rho>0$. Si no hubiera admisibles, se tomaría todo el simplex y el incremento de energía impediría la existencia de las tablas de la hipótesis.

Para la comprobación cuantitativa, sea $\sigma$ la fracción de superficie de éxito de un test, $k$ el número de clases iniciales y $C m$ la cota de colores. Se descartan a lo sumo $\sum_I C m b|I|=Cbm^2$ entradas al exigir $s\ge b|I|$. En un rectángulo retenido, cada columna procede de una tira $I$ exitosa. Por eso su contribución a $\langle F_{\mathcal P},W\rangle$ es al menos $\rho s$. Para una posición concreta de fila en $I$, cada sumando de $W$ necesita una entrada distinta de la columna en $I$. Hay a lo sumo $|I|$ posibilidades de peso a lo sumo $1/(b|I|)$. Esto da $\|W\|_F^2\le m^2/b$. Para cada color los rectángulos tienen filas disjuntas y cada uno contribuye uno al cuadrado de la norma.

En $\langle F,W\rangle$ las dos orientaciones de una pareja permitida se cancelan o suman un número negativo. Cada diagonal cuesta a lo sumo uno por rectángulo después de dividir por $s$. Con $E_m$ excepciones ordenadas, la cota superior es $Ckm+Ck\theta m^2+E_m/(\theta m)$. No se necesita un ritmo uniforme sobre alfabetos crecientes.

La familia de rectángulos queda fija durante las subdivisiones de una etapa. Si aún no se ha ganado $bc^2m^2/4$ de energía en el test, Cauchy–Schwarz deja una discrepancia de al menos $cm^2/2$. Un color da al menos $cm/(2C)$. Refinar cada clase actual por pertenencia a su conjunto de filas original para ese color hace medible su matriz de pesos por filas en cada columna. La proyección ortogonal aumenta el cuadrado de la norma al menos $c^2m^2/(4C^2 k)$. En particular bastan $\lceil b C^2 k\rceil$ subdivisiones en la etapa, cada una como máximo duplica el número de clases. Esto acota de antemano todas las clases por iteración de una función finita, pues el número de etapas está acotado por la energía total dividida por la ganancia normalizada. Se puede escoger $\theta$ usando ese máximo y solo después hacer crecer $m$.

Al parar, se promedian las aproximaciones por admisibles fuera de una superficie menor que $\epsilon m^2$ y se pierde $O(\epsilon)$ en norma uno. El casco convexo es compacto en dimensión finita. En el caso aleatorio, si $a_m=\mathbb E E_m/m^3\to0$, Markov permite exigir $E_m/m^3\le\sqrt{a_m}$ salvo probabilidad $\le\sqrt{a_m}$, con el caso cero inmediato. La estimación determinista es uniforme allí. La conclusión es para el casco convexo, sin requerir que toda la marginal sea ella misma admisible.

## Iteración y puntos de posible dependencia

**Operador y orientación.** Para $e=(x,y)$, el sumando de $K(L_D W)(e)$ por un color $z$ es $W(u,v)$ cuando $(x,v),(u,y)$ están seleccionadas con ese color, y cero si falta alguna. Es una involución parcial en las posiciones. En consecuencia hay autoadjunción, positividad entrada a entrada y contracción en las tres normas. El producto por $f_D(e)$ y $W=f_D$ solo cuenta lazos por la regla arcoíris. En medida uniforme da exactamente $|A_D|/K^3$. La traza usa en cambio la suma de los elementos diagonales.

En la disposición de los cuatro bloques, para $e\in H_V$ se usan $(x,v)$ en la diagonal inferior derecha y $(u,y)$ en la superior izquierda. El otro cruce está en $U$. Si $f_U(u,v)=1$ hay una contribución a la cuenta global del tablero grande, incluso para $x=u,y=v$, pues las macrofilas y macrocolumnas son distintas. Intercambiar $U,V$ da la otra orientación. Una pareja fina identifica los dos bloques diagonales, de modo que como máximo dos órdenes de pareja macro comparten un testigo. Con $N=n_j$, $K=n_k$ fijo, la esperanza de excepciones queda acotada por
$$
  2N^3\,\mathbb E\langle g_D,L_Df_D\rangle=o((N/K)^3).
$$
Esta comparación se hace antes de variar $K$. Así (6) es exacta en cada componente del límite aun cuando los bloques extraídos no satisfagan individualmente (3) con error cero. El lazo implica $A_D\cap A_U\cap H_V=\varnothing$.

**Leyes y condicionamiento inicial.** Para cada tamaño solo hay datos finitos de símbolos, máscaras y restricciones compatibles. Se pueden llevar en el tipo las identificaciones locales que se necesiten al restringir de nuevo. Una diagonal produce leyes consistentes. En la pareja uniforme de niveles $k\le l$, $\mathbb E(d_k\mid D_l)=d_l$, de donde $\mathbb E(d_k-d_l)^2=\mathbb E d_k^2-\mathbb E d_l^2$. El evento $d_l\ge\delta/2$ tiene probabilidad al menos $\delta/2$. Bajo él, $d_k<\delta/4$ exige una diferencia superior a $\delta/4$. La cota condicional es $32\delta^{-3}(\mathbb E d_k^2-\mathbb E d_l^2)$. Al tomar otra diagonal en $l$ las restricciones conservan la consistencia. Cualquier probabilidad de rango en nivel $k$ se amplifica a lo sumo por $2/\delta$ frente a la ley anterior. Esto basta en el orden de límites de (1).

**Subsecuencias y umbrales.** El paso inductivo solo requiere (3) y (4) sobre una sucesión de niveles grandes con la ley subyacente $\mathcal A_j$. Las leyes de las máscaras aumentadas a nivel $k$ pueden ser límites distintos para cada $k$. En todo caso la ley subyacente es $\mathcal A_k$ y muestrear primero el bloque de orden $n_k$ y luego el de orden $n_h$ equivale a muestrear directamente el último. De ahí (5) para todo $h\le k$. La mezcla de leyes puede elegirse finita por convexidad en dimensión finita.

Para verificar (7), tras convergencia débil de $Z_k$ sea $F$ la función de distribución límite y $u_i\downarrow0$ puntos de continuidad positivos. Se elige $k_i$ estrictamente creciente para que $|\Pr(Z_k\le u_i)-F(u_i)|<1/i$ para $k\ge k_i$. En $[k_i,k_{i+1})$ se toma $\eta_k=u_i$. Entonces $\Pr(Z_k\le\eta_k)\to F(0)$ y el limsup de la probabilidad en (7) para $\tau>0$ es a lo sumo $F(\tau)-F(0)$ por la cota para cerrados. Es esencial incluir toda la masa límite en cero. La nueva máscara depende solo del tablero subyacente y del umbral. Su error en (3) es a lo sumo $1/n_k+\eta_k$ por la cuenta de lazos.

**Sesgo por clase.** El paso de partición usa una variable centrada $Y$ de valor absoluto a lo sumo dos con $\mathbb E Y^2>\kappa$. Entonces $\mathbb E|Y|\ge\kappa/2$ y al partir por el signo, la media ponderada de los cuadrados de los desplazamientos de las medias es al menos $(\mathbb E|Y|)^2$. El presupuesto de norma cuadrática de las medias es uno. Bastan a lo sumo $\lceil4/(\beta\kappa^2)\rceil$ rondas de bisección y el número total de clases queda acotado por una constante $J$ independiente del tamaño de la tabla.

Para una componente $\mu$ y un tablero $D$ fijo en la clase $C$, la primera marginal de $\pi_D$ condicionada a $U\in C$ es $\mu(\cdot\mid C)$. Así $D,U$ son independientes **dada la componente y la clase**. La segunda marginal satisface
$$
 \Pr(V\in S\mid D,\mu,U\in C)\le \mu(S)/\mu(C).
$$
No hay que suponer independencia de $V$. La masa total de clases con $\mu(C)<c_\xi$ es $\le Jc_\xi$, de modo que se puede controlar sin depender de $k,h$. Para $D$ bueno y de rango efectivo a lo sumo $R$, cada vector singular derecho de valor superior a $\lambda$ tiene varianza condicional a lo sumo $\kappa$ contra $f_U$. La varianza total en el complemento es a lo sumo uno. Esto prueba (9), aunque los vectores singulares dependan de $D$.

Con $w_D=f_D1_{\{m_C<s\}}$, condicionar por clase y posición da $\mathbb E\|w_D\|_1\le s$. La misma cota vale para $L_Dw_D$ por contracción. Fuera de una masa de posiciones a lo sumo $2s/\tau$, si $Z_k>\tau$ se tiene $L_Dm_C\ge s L_D(f_D-w_D)>s\tau/2$. En $H_V$ se tiene $L_Df_U=0$. La contribución al error buscado, fuera de las clases y rangos malos, está por ello acotada por
$$
 \Pr(\eta_k<Z_k\le\tau)+2s/\tau+
 \frac{4(R\kappa+\lambda^2)}{s^2\tau^2}.
$$
Escoger en orden $\tau,s,\lambda,R,\kappa,\beta$ permite hacer pequeña la suma con los errores de clases y rangos y luego fijar $c_\xi>0$. El umbral $\eta_k$ ya estaba escogido, independientemente de $\xi$. Ningún parámetro necesita depender del nivel $h$.

**Ganancia.** Se toma el bloque $B$ uniformemente, de modo independiente. Fijada la componente, la clase y $B$, sea $b$ la masa condicional de los $D$ con densidad al menos $p$ en $B$ y con probabilidad de solapamiento de tamaño al menos $q=p^2/2$ inferior a $v$. Para los dos sorteos pertenecientes a esa subclase, la media de la intersección, incluyendo los dos indicadores de pertenencia, está entre $b^2p^2$ por Cauchy–Schwarz y $b^2q+bv$ por la definición. Así $b\le v/q$. La masa restante con densidad baja en $B$ se computa mediante $\mathcal A_h$.

Sobre el evento de solapamiento, los lazos y $A_D\subseteq H'_D$ dan una ganancia de al menos $q$ sobre la densidad de $H_V$, salvo la pérdida en $H_V\setminus H'_D$. Para $D,B$ con probabilidad de solapamiento al menos $v$, el déficit de $H'_D$ está fijo. Multiplicándolo por $v$ se puede acotar por la media del déficit de $H_V$ más la pérdida, sin condicionar adicionalmente a que ocurra el solapamiento. Esto evita introducir una independencia falsa. La pérdida local promediada en $B$ es la pérdida global, y la dominación de la segunda marginal da $\epsilon_h/c_\xi$ para el déficit anterior en clases de masa suficiente.

Se obtiene exactamente la última desigualdad de la nota. Con $v,\xi$ fijos se toma primero el limsup en $k$ y después en $h$. El posible valor diminuto de $c_\xi$ no perjudica, pues $\epsilon_h\to0$. Pasan a cero primero $\xi$ y después $v$. El resultado es (4) para $t+q$ en la nueva sucesión. Con $t=0$ sirve la máscara inicial. Hay a lo sumo $\lfloor1/q\rfloor+1$ pasos, incluido el caso de que se alcance $t=1$ exactamente. Para $t>1$ todo déficit es al menos $t-1$, contradicción. La prueba no pasa por una intersección de infinitas subsucesiones.

## Modelo triangular y revisión del cambio

Cada dígito del símbolo determina el dígito que falta de la fila o columna una vez conocidos los anteriores. Los prefijos dan así los cuadrados latinos macro y los sufijos son las identificaciones locales. Para un tamaño interno fijo, bloques distintos usan conjuntos disjuntos de bits de sufijos y comparten a lo sumo datos de prefijos que no intervienen en el cuadrado interno. Sus tablas internas son independientes y tienen la ley correcta. No hace falta independencia entre órdenes internos distintos.

Condicionando por el cuadrado de orden $m$, escribir $u=p_z^{-1}y$, $v=p_z x$ y $b_{z,x}=\ell_{k+1}(x,p_zx)$. El carácter de entrada $(a,b)$ aporta el signo
$$
 (-1)^{a(s+d+b_{z,u})+b(t+d+b_{z,x})}.
$$
Promediar en $d$ anula los caracteres mixtos. El bloque constante es $T_m$ y el otro es $B$ con el signo indicado en la nota. La correspondencia $(z,x)\mapsto(x,p_zx)$ es biyectiva. Las matrices $S_z$ son involuciones simétricas ortogonales con signos. En las posiciones fijas actúan como la identidad y en las restantes tienen media cero. Las $C_z=S_z-F_z$ son por tanto contracciones centradas independientes condicionadas al cuadrado de partida. La suma de los $F_z$ es la identidad.

En la expansión de la sexta potencia una letra solitaria anula la esperanza al fijar todas las demás. Esto funciona también para productos no conmutativos. El número de palabras sin letras solitarias es
$$
 m+25m(m-1)+15m(m-1)(m-2)\le15m^3.
$$
Los coeficientes corresponden a los tamaños de las clases de letras $6$, $4+2$ o $3+3$, y $2+2+2$. Cada traza en valor absoluto es a lo sumo $m^2$. De ahí
$$
 \mathbb E[\operatorname{tr}((B-I/m)^6)\mid T_m]\le15/m,\qquad
 \mathbb E[\operatorname{tr}(B^6)\mid T_m]\le32(15/m+m^{-4}).
$$
La segunda cota usa el desplazamiento escalar de los autovalores. Desde el orden uno la suma de las cotas sobre $m=1,2,4,\dots$ da, por ejemplo, la constante uniforme $1025$. La monotonía de la traza de potencias para matrices no negativas entrada a entrada se verifica expandiendo los paseos cerrados. No invoca monotonía espectral en el orden de operadores. La sexta potencia, al ser par y el operador autoadjunto, controla los valores singulares.

Si hubiese probabilidad al menos $\alpha>0$ de una selección de densidad $\delta$ en una subsucesión, para los primeros $j$ órdenes internos las medias de las trazas completas estarían a distancia a lo sumo uno de sus esperanzas simultáneamente con probabilidad mayor que $1-\alpha/2$ en órdenes suficientemente grandes de esa subsucesión. Basta Chebyshev en cada orden fijo y la unión finita. Elegir un tablero en la intersección para cada $j$, de órdenes crecientes, da para cada $k$ fijo un limsup de la probabilidad de rango mayor que $R$ de a lo sumo $1026/(\lambda^6 R)$. Se puede escoger la máscara después de mirar todo el tablero porque la desigualdad por la traza completa vale a la vez para todas las máscaras. Esto prueba (1) y la contradicción con la iteración.

**Objeción menor resuelta.** La primera versión de la línea 48 afirmaba la necesidad de aleatoriedad en cada par de prefijos para el cálculo del momento. Por ejemplo, fijar a cero el bit del par de prefijos nulos en cada nivel conserva la ley condicional de las matrices de signos en el cálculo. En efecto, invertir simultáneamente todos los signos de ese nivel preserva cada producto $\varepsilon_{z,x}\varepsilon_{z,u}$ e intercambia las dos condiciones sobre el bit fijado. El mismo argumento funciona por separado para cada $z$. La necesidad literal era excesiva.

Comprobé mediante comparación directa que la única modificación en la entrada revisada es la primera frase de ese párrafo. La nueva afirmación, que hay elecciones deterministas para las que falla la cota, es correcta. Con bits nulos se promedian las traslaciones $(x,y)\mapsto(x+h,y+h)$ del grupo binario. El operador completo es la proyección ortogonal a funciones constantes en cada órbita. Las $m$ órbitas se etiquetan por $x+y$, de modo que $\operatorname{tr}(T_m^6)=m$. Esto refuta una cota automática de la traza completa a partir del anidamiento. Por sí solo no proporciona máscaras arcoíris de densidad positiva ni prueba el fallo de (1) para esas máscaras.

## Controles reproducibles

Desde la raíz del proyecto, con Python 3.12.14 y solo la biblioteca estándar, ejecuté

    python3 review/blocks-check.py | tee outputs/blocks-review.txt

El programa usa enteros y fracciones exactas, sin semillas ni redondeo. Las comprobaciones finitas sirven para detectar errores de orientación, signos y normalización. Las justificaciones asintóticas anteriores son independientes de ellas.

- Se ensayaron las dos tablas internas de orden dos, las 16 elecciones de la máscara diagonal y las $81^2$ parejas de máscaras aumentadas en los cruces. En las 209 952 configuraciones coinciden la cuenta directa y la suma de las dos expresiones matriciales. En los 19 770 casos con las hipótesis de transferencia comprobadas se conserva la regla, incluidas máscaras vacías.
- Todas las máscaras en dos cuadrados de orden cuatro dieron la misma cuenta por rectángulos y por parejas del mismo color, con la corrección por lazos. Los máximos de selección fueron 12 y 10 sobre 16.
- Se comprobó la identidad matricial de los cuatro caracteres y de la traza sexta en las 2 tablas de orden dos, las 32 de orden cuatro y 12 extensiones de orden ocho. La identidad de proyección para bits nulos se comprobó en órdenes 1, 2, 4 y 8.
- Un cálculo alternativo promedia los cuadrados de las entradas de $B^3$. Dos paseos con los mismos extremos contribuyen si y solo si coinciden las paridades de los exponentes de todos los signos. Para cuadrados iniciales XOR de órdenes $4,8,16$ se obtuvieron respectivamente incrementos medios $91/64$, $737/1024$ y $5629/16384$. El archivo de salida incluye los momentos centrados.

## Identificación de las entradas y controles mediante SHA-256

    68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
    3680216b6d62c35c6f7e2fd5965b36078d5172b0e023a5a3f952231f7f56e79f  notes/block-coupling.md
    1891d176f98e8634752ed6d4afd209f9263e46171935d1b2a0635439f80af303  notes/block-iteration.md
    0cb936ce29f1ec138fd9d2c9de5a145ef85c7df9c62c93db43e079ca2cbbcacd  notes/block-transfer.md
    67fe3d5ac41dccc6a92db18f2717d5c1407852859804e6cd1056de002dbdd000  review/versions/random-triangular-input.md
    200ebfe953fb0bc4f4c6c80a91cd961b26cfba5f0138150ec9d73b73d30b5892  notes/random-triangular.md
    044b511686a81d44badb0f821d93bd030255faac0faabeaa6bb4854bdb4d1cb6  review/blocks-check.py
    f258b768cb4451f02f371cdc39e7ffc16e13881869310e5c2060d4f1b73704cf  outputs/blocks-review.txt
