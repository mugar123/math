# Revisión independiente de los cruces en alfabetos producto

28 de diciembre de 2026. Revisión matemática y computacional por un subagente de Codex ajeno a la autoría de las notas.

## Dictamen

**Acepto los tres resultados con sus respectivas hipótesis.** En [la nota gaussiana](../notes/gaussian-crossings.md) basta la caída exponencial en el grado de las colas cuadráticas de las medias de vecinos, tomada después del límite superior en la dimensión. En [el muestreo](../notes/product-sampling.md) los dominios se pueden escoger después de ver las palabras, incluso de forma distinta para índices con la misma palabra. En [el programa semidefinido](../notes/marked-theta.md) la cota trivial de la partición en cliques se alcanza para todo $q\ge4$, aun con entradas no negativas. La única objeción, sobre la norma usada para el muestreo, se resolvió en la segunda versión. No quedan objeciones pendientes.

**El 810 sigue abierto en estas notas.** La primera afirmación requiere la hipótesis adicional sobre las colas. La segunda no excluye muestras excepcionales ni elecciones adversariales de palabras. La tercera mide la fuerza de una relajación y no construye un conjunto independiente. Las tres se refieren a un producto de un alfabeto fijo, estructura que la reducción general no proporciona con dimensión creciente. No hice una búsqueda de prioridad ni una formalización en Lean.

## Del problema a las marcas

Cotejé [la ficha del problema](https://erdosproblemaday.com/problem/810) y [el enunciado de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean). La pregunta exige algún $\epsilon>0$ común a **todos** los órdenes suficientemente grandes. El grafo es simple, el color de una arista no depende del sentido y hay a lo sumo $n$ colores. Los cuatro vértices del ciclo deben ser distintos. Puede haber cuerdas y la coloración inicial no se presupone propia.

Revisé el §1 de [la reducción inicial](columns.md), la equivalencia de [los conmutadores](../notes/commutators.md) y el alcance de [la cota por rango](../notes/tensor-rank.md). No uso las secciones sobre grupos de la segunda nota. Un corte retiene al menos la mitad de las aristas. Al completar con vértices aislados resulta una tabla de densidad $a$ acotada inferiormente. Para cada par de filas solo una columna puede presentar dos celdas del mismo color en ellas. Dos columnas así darían un rectángulo prohibido, aunque los colores de las parejas fuesen diferentes. Luego la suma de cuadrados de las multiplicidades columna-color es a lo sumo $n^2+2\binom n2$ y vale lo mismo por filas. Descartar los grupos de multiplicidad mayor que $L=\lceil 8/a\rceil$ cuesta a lo sumo $4n^2/L$. Dividir cada color restante en $L$ emparejamientos por el teorema bipartito de Kőnig conserva la condición y da a lo sumo $Cn$ colores para $C$ fijo.

Tras recortar muchas filas a un mismo tamaño lineal, la ampliación con tiempos extra tiene una precaución esencial. Cada celda vacía de una columna real recibe el tiempo extra asociado a esa columna. Una coincidencia de tales tiempos en $P_iD_j\cap P_jD_i$ obligaría a que la columna estuviera a la vez ocupada y vacía en una fila. Una coincidencia de tiempos reales violaría la coloración propia o la condición de un rectángulo completo. La elección de biyecciones en el otro sentido lleva un conjunto común $S$ a los dominios respectivos. Tomar $n=\lfloor N/(2(C+1))\rfloor$ y fijar los puntos sobrantes permite todos los $N$ grandes. Para volver, se conservan las $N$ filas más grandes si sobran filas. Usar la columna $y\in D_i$ y el color $P_i y$ da un grafo bipartito. Con $N=\lfloor n/2\rfloor$ y vértices aislados se cubren todos los órdenes pedidos si hay datos densos en esos tamaños. La equivalencia de existencia no justifica completar arbitrariamente una tabla previa.

Para $x\in D_i$, la condición $P_i^{-1}P_j x\in D_j$ equivale a $P_jx\in P_i D_j$. Por inyectividad, contar tales $x$ da exactamente $|P_jD_i\cap P_iD_j|$. Bajo disjunción, solo queda en $\Lambda$ el término $\sum_i p_i^2 |D_i|/N\le\max_i p_i$, donde $p_i$ es la masa de cada índice. Por tanto una aplicación a familias de densidad positiva requiere controlar también esa diagonal.

## Límites de la nota gaussiana

**Coordenadas y prefijos.** La misma reordenación de las coordenadas se aplica a todos los índices. Se tiene $\sum_a m_a\le1$ por Parseval y $j2^{-j}\le1$. Las permutaciones de letras conservan los espacios $V_S$. Por Jensen, para cada índice fijo la masa de grado a lo sumo $d$ que usa el eje $a$ es a lo sumo $2^d m_a\le 2^d/a$. No se condiciona todavía por el valor de las letras retenidas.

Tras elegir la subsucesión con $\Lambda\to0$, el producto de una familia numerable de alfabetos finitos y dos intervalos compactos es compacto metrizable. La independencia de la entrada uniforme y la palabra pasa a las probabilidades de cilindros. Como $F,Z\in[0,1]$ y el producto es continuo, $\mathbb E FZ=0$ implica $FZ=0$ casi seguramente, con $\mathbb E F>0$.

Para un prefijo de longitud $\ell$, palabra $s$ y letras $u$, la media de vecinos condicionada por el índice y esas letras se escribe en la dimensión finita como
$$
 q^\ell\sum_{t\in B^\ell}
  \mathbb E_{j,y}\!\left[
    f_j(y)1_{\{\sigma_{j,\le\ell}=t,\ y_{\le\ell}=R(s,t)u\}}\right].
$$
Cada sumando converge por continuidad en los cilindros. La expresión evita dividir por la masa de un prefijo que podría desaparecer. Como el número de entradas $(s,u)$ es fijo, la convergencia es uniforme en ellas y conjunta con las variables de partida. En el límite resulta $H_\ell$. El operador que promedia sobre $\tau$ con sustitución de $x$ es una contracción en $L^2(\mu\times\nu)$ por Jensen e invariancia de $\nu$. Por convergencia de las esperanzas condicionales $g_\ell\to g$ se tiene $H_\ell\to H$ en ese espacio. Escogiendo para cada $\ell$ un umbral de dimensión mayor que $\ell$ a partir del cual el error de ley conjunta para ese prefijo es menor que $1/\ell$ en distancia acotada de Lipschitz, se obtiene (4). Esta elección no exige un ritmo para (2).

**Recurrencia.** Si $b=1_{\{g>0,H=0\}}$ tuviese masa $\beta>0$, la no negatividad de $g$ daría (5) por integración. La ley de la pareja de palabras con prefijo común de tamaño $m$ tiene densidad
$$
 \sum_{s:\,\mu[s]>0}
 \frac{1_{\{\sigma_{\le m}=\tau_{\le m}=s\}}}{\mu[s]}
$$
respecto de $\mu\otimes\mu$. Así se mantiene el suceso de probabilidad uno. Cada argumento de $b$ conserva ley $\mu\times\nu$ porque para cada pareja fija se permuta la entrada uniforme. Los dos indicadores serían disjuntos y discreparían con probabilidad $2\beta$, mientras que sus aproximantes cilíndricos coinciden y la discrepancia es menor que $\beta/2$. Basta $R(a,a)=1$. Como $F$ es no negativa, $F>0$ implica $g>0$ salvo conjunto nulo. Allí $Z=0$ y $H>0$. Esto prueba (6).

**Reemplazo.** Para el bloque discreto y para el gaussiano hay una cota común $M$ del cuarto momento de toda dirección unitaria. Al expandir la cuarta potencia, el término cúbico se controla por $4M^{3/4}|u||v|^3$. La desigualdad de un bloque de la nota sigue tomando $L_q$ suficientemente grande. La inducción toma norma $L^2$ en los demás bloques de $u^2+L_q^2\sum_j v_j^2$, aplica la desigualdad triangular y usa que cada $v_j$ perdió un grado. El resultado vale también para mezclas de bloques y con el prefijo todavía aleatorio.

Fijado $i$, en el cambio de un bloque la parte que lo usa tiene norma cuadrática $b_a^{1/2}$ en ambos modelos. Los dos primeros momentos coinciden condicionalmente a los demás bloques. El multiplicador $\exp(\mathrm i sH_k^*)$ sigue fijo al cambiar ese bloque y tiene módulo uno. El error integrado de Taylor es a lo sumo $|t|^3 L_q^{3d}b_a^{3/2}/3$. La suma se acota por una constante de $q,d,t$ por $d\sqrt{2^d/(\ell_k+1)}$. Esto da (7) para cada corte fijo. Una cota uniforme en cada realización del prefijo no se ha supuesto.

**Serie y átomo.** Para cada grado, Parseval en el círculo y ortonormalidad en los bloques dan el segundo momento conjunto de los coeficientes. La extracción finito-dimensional diagonal da leyes coherentes en una familia numerable. También se puede elegir para cada grado una bola compacta con probabilidad exterior a lo sumo $\varepsilon 2^{-d-1}$ y tomar el producto. Para $d>0$ se usa (2) con corte $d-1$, seguido de semicontinuidad inferior del segundo momento. La dirección correcta es una cota superior para el segundo momento del límite. No hace falta igualdad. En la banda cerrada $|\operatorname{Im}\theta|\le c/4$ el mayor módulo de un modo del grado $d$ está acotado por $e^{cd/4}$. Cauchy–Schwarz y la cota de los coeficientes dan una serie sumable de supremos esperados. La suma es casi seguramente analítica en el interior. En cada argumento real hay además convergencia en $L^2$. La estacionariedad conjunta de grados finitos pasa al proceso por rotación de los coeficientes y convergencia uniforme.

Para identificar la ley de $(H_*,W(0))$, el error en las funciones características debido a truncar $h_i$ tiene límite superior a lo sumo $|t|\sqrt C e^{-cd/2}$. Se aplica (7) antes de aumentar $d$. La convergencia en ley no autoriza a transportar la independencia condicional. En dimensión finita, con $\mathcal A=\sigma(i,x_{\le\ell_k})$, la media de $Q_{k,d}$ en cualquiera de los dos argumentos es $\mathbb E[h_i^{\le d}\mid\mathcal A]$. Su distancia $L^2$ a $H_k^*$ es a lo sumo $\|h_i-h_i^{\le d}\|_2$. La independencia de $G,G'$ permite multiplicar esa diferencia por la prueba acotada del otro argumento. Para pasar al límite con $d$ fijo, la norma $L^2$ de $Q_{k,d}$ es a lo sumo uno y proporciona integrabilidad uniforme de los productos con la prueba. Para $d\to\infty$ se usa convergencia $L^2$ y que la prueba continua acotada converge también en $L^2$ al evaluarla. Así se obtiene (8).

Por Fubini, la probabilidad de que una muestra no idénticamente nula tenga un cero en un ángulo uniforme es cero. La anulación idéntica se puede comprobar en un conjunto numerable denso por continuidad. Este suceso es invariante por traslación. La estacionariedad da la misma conclusión en el ángulo fijo cero. En (8) se puede tomar $\varphi_m(u)=\max(0,1-m|u|)$ y pasar por convergencia dominada, pues $W(\pi/2)$ es integrable. Esto contradice (6). Un control limitado a colas que tienden a cero no da por este argumento una banda de analiticidad.

## Muestreo de operadores

**Objeción resuelta.** La [primera redacción](versions/product-sampling-input.md), línea 41, decía «ordinary sum norm». La suma de normas $\sum_i\|v_i\|$ haría falsa (2). En un vector apoyado en un solo bloque, la suma de las normas de las imágenes por $K_r$ coincide con la original por ortogonalidad. La norma inducida sería uno incluso en un espacio activo no nulo. Confronté las dos versiones. Los únicos cambios, líneas 41 y 76, especifican ahora $\|v\|^2=\sum_i\|v_i\|^2$ y aclaran el paso a la media de cuadrados. Esta es la norma hilbertiana requerida por los adjuntos. Multiplicarla por $r^{-1/2}$ en ambos lados no cambia la norma del operador.

**Relación y órbitas.** Con el cambio del argumento de la fila de tipo $a$ por $L_a x$, en la fila $b$ se lee $L_b^{-1}R(a,b)L_a x$. Se conserva el conteo y la nueva relación es la identidad desde y hacia el tipo base por reciprocidad. La igualdad en Jensen para la norma cuadrática exige que, para cada $a$, todas las funciones $v(b)\circ R(a,b)$ coincidan. Aquí se usa estricta positividad de $\pi$. Fijando primero $a=o$ y luego comparando con $b=o$ queda una única función invariante en la órbita. La condición de media cero la anula. En dimensión finita esto excluye norma uno, también en caso de un posible autovalor negativo. Las órbitas unitarias solo aportan constantes. Las coordenadas activas se tensorizan y las demás tienen norma uno en la variable de tipos. Hay a lo sumo $(2q)^k$ elecciones de órbitas y soporte, con dimensiones acotadas por $(q|B|)^k$.

**Dos usos de la concentración.** En el desarrollo de la traza, una letra que solo aparece una vez da un producto $A X_j B$ de esperanza condicional nula al fijar las demás, independientemente de la no conmutatividad. Las palabras restantes usan a lo sumo $m$ letras. La cota $\binom nm m^{2m}$ las sobrecuenta y basta, ya que cada traza tiene módulo a lo sumo $d\,4^m$. La dilatación autoadjunta conserva la norma de la suma duplicando la dimensión. Para $m=\lceil k+\log r\rceil=o(r)$ vale $m\le r-2$ a la larga. Basta elegir $8e/L^2<e^{-3}D^{-2}$ para que incluso $4D^{2k}(1+r^2)(8e/L^2)^m$ tienda a cero. No hay que sumar sobre dominios ni sobre todas las muestras posibles.

La evaluación $A_s$ se acota por Jensen directamente en la integral que define $K$, evitando un factor $\mu(s)^{-1/2}$. Su adjunto en el espacio con pesos cumple $(A_s^*v)(u)=U(u,s)v$. Por tanto $\mathbb E A^*A=K^*K$ y las dos fórmulas de bloques llevan el mismo factor $r$. Para la segunda aplicación se condiciona por las palabras con índices $i,j$ y se omiten esos índices, aunque sus palabras coincidan. Los otros $n=r-|\{i,j\}|$ índices continúan independientes. Los términos centrados tienen norma a lo sumo dos. Al recuperar el denominador $r$ el error es a lo sumo $(n/r)t+2(r-n)/r$. La estimación es uniforme en los valores condicionados y admite $i=j$. No se necesita independencia entre los sucesos de las distintas parejas.

Como las normas de los bloques sin escalar son a lo sumo $(t+4/r)/r$, el criterio de Schur escalar da $\|K_r^2-AA^*\|\le t+4/r$. La reciprocidad garantiza $K_r=K_r^*$. Por la primera concentración,
$$
 \|K_r\|^2\le\|A^*A\|+t+4/r\le\lambda^{2|S|}+2t+4/r .
$$
El error determinista en (2) puede tomarse igual a $\sqrt{2t+4/r}$. Esto justifica tomar posteriormente dominios dependientes de todo el muestreo.

**Uniformidad.** En cada producto de órbitas Parseval da la estimación de la cola al multiplicar la máxima norma al cuadrado por la masa total de los indicadores, a lo sumo uno. El desdoblamiento a $q!$ símbolos es isométrico para las funciones que ignoran la copia y conmuta con las medias de cada coordenada, luego también con cada proyección. Se puede fijar de una vez una biyección para cada órbita y añadir la etiqueta de órbita al tipo. No se requiere que las palabras resultantes sigan siendo independientes entre coordenadas en el teorema gaussiano.

La falta de una cota positiva uniforme en productos de densidad al menos $\delta/2$ sobre el suceso bueno daría, para cada $j$, una instancia con $k\ge j$, $r/k\ge j$ y proporción restringida de cruces fuera de la diagonal menor que $1/j$. Se puede hacer crecer $k$ estrictamente. La diagonal suma a lo sumo $1/r$ y la cola límite está acotada por $\lambda^{2(d+1)}$. Se obtiene una contradicción con el primer teorema. Para $0<\delta\le1$, la masa uniforme de esos productos es al menos $\delta/(2-\delta)$, en particular al menos $\delta/2$. El promedio se toma con el peso de los tamaños de los productos. Si $q=1$, con $h$ dominios no vacíos se tiene $h(h-1)/r^2\ge\delta^2-1/r$. Para $\delta>1$ no hay dominios que comprobar.

El [teorema 1.5 de Hązła, Holenstein y Mossel](https://arxiv.org/abs/1509.06191) exige marginales iguales y masa positiva en cada punto diagonal del alfabeto finito. En la ley completa ambas marginales valen $\pi(a)/q$ por punto $(a,x)$ y la diagonal tiene masa $\pi(a)^2/q$. Verifiqué la referencia. La comparación con esa medida producto no constituye el paso al muestreo.

## Certificado semidefinido

La igualdad $\sigma y=\tau x$ permite coincidencia de vértices en una coordenada y define la adyacencia entre vértices distintos. Pedirla en cada coordenada da exactamente la potencia fuerte, tras retirar los lazos globales. Dentro de una misma palabra de permutaciones la igualdad fuerza $x=y$. Para filas repetidas la disjunción impone dominios disjuntos, así que las marcas conservan su número al agruparlas. En sentido contrario el conjunto independiente no limita a $O(q^k)$ la cantidad de palabras de permutaciones usadas. Para comprobarlo, tome dos posiciones $x\ne y$ y una imagen $w$. Elija $q-1$ permutaciones marcadas en $x$ que lo envíen a las $q-1$ imágenes distintas de $w$, sin enviar $y$ a $w$. Añada dos permutaciones marcadas en $y$ que envíen $x$ a $w$ y tengan imágenes distintas en $y$. No hay arista entre los grupos ni dentro de ellos. El producto da $(q+1)^k$ palabras distintas, aunque con densidad de marcas tendiendo a cero respecto de $q^{2k}$.

Cada $F_{xz}$ tiene $m=(q-1)!$ elementos y es clique. Si $X$ es factible de traza uno, al sumar sus vectores de Gram dentro de cada clique de la partición de la potencia, la suma de cuadrados de las normas de esas sumas es uno por ortogonalidad. Cauchy–Schwarz da el límite $q^{2k}$. Para alcanzarlo basta que la matriz básica tenga las propiedades de la nota, pues cada arista de la potencia usa al menos una arista genuina y la traza y las sumas por filas se multiplican.

**Signos espectrales.** Para el mapa suma $B:\bigoplus_z H_z\to\mathbb R^q$, $BB^\top=\sum_z Q_z$ conmuta con todas las permutaciones y anula las constantes. Es escalar en las de suma cero, con escalar $L$ por su traza $q(q-2)$. Así $E=B^\top B$ tiene espectro contenido en $\{0,L\}$. Se comprueba $L-1=t/(q-1)$ y
$$
 1+d(L-1)=a+b(L-1)=\frac{(q-1)^2}{(q-2)^2}.
$$
En cero, $b-a=(q-1)/((q-2)^2t)>0$. Al poner $v=q-4$, la diferencia $1-d-(b-a)$ multiplicada por $(q-2)^2t$ queda
$$
 v^4+9v^3+27v^2+28v+2>0 .
$$
Además $t-(2q-3)=(q-1)(q-4)\ge0$. Esto da $0<d\le a$ y los dos signos de $D\pm C$, luego la positividad de (1) al descomponer por los signos de la involución $T$.

**Normalización.** En cada bloque $(x,z)$ la media de $Q_z e_{\sigma u}$ es cero. Su segundo momento es $I_{H_z}/(q-1)$ y para dos $u$ distintos el momento cruzado vale su opuesto dividido por $q-2$, al sumar sobre la segunda posición. La suma de $m$ filas con el factor cuadrático $(q-2)/m$ da exactamente
$$
  (S^\top S)_{(x,z)}=(I_{q-1}-J_{q-1}/(q-1))\otimes I_{H_z}.
$$
Los bloques no se solapan. Así $SS^\top$ es proyección, $PS=0$ y $I-P-SS^\top$ es positiva semidefinida. La suma de las tres matrices de la nota prueba la positividad de $M$. Como $S^\top\mathbf1=0$ solo $J/m$ contribuye a la suma de fila $q\,q!/m=q^2$.

**Entradas.** En una fibra se cancelan $J/m$ y $P$, el bloque diagonal de $D-I$ se anula y $T$ cambia la primera posición. Queda la identidad. Si $x\ne y$, la única contribución con $T$ usa los pares $(x,y)$ y $(y,x)$. Para $z=w$ el máximo del producto escalar es $(q-2)/(q-1)$. Si $z\ne w$ y $h=\ell$, ambos símbolos evitan $z,w$ y el producto es $t/(q-1)^2$. Con $h\ne\ell$ es a lo sumo $(q-2)/(q-1)^2$, estrictamente menor porque $t-(q-2)=(q-1)(q-3)$. Los respectivos máximos anulan la entrada en las aristas con los coeficientes $a,b$. Si $x=y$ y $z\ne w$, en cada una de las dos sumas de indicadores de desigualdad hay exactamente $q-2$ unos. El producto escalar sumado es $j-(q-2)/(q-1)$ y la cota $d\le a$ asegura la no negatividad, aun para $j=0$.

El empate semidefinido no da el valor de la capacidad de Shannon. La mención al argumento por bandera corresponde al régimen adicional $r\ge c q^k$ y densidad relativa a $r q^k$. Si se pretendieran $\Omega(q^{2k})$ marcas con $r=O(q^k)$, el límite de $q^k$ marcas por fila obligaría también a $r=\Omega(q^k)$. En ese régimen se aplica la cota citada para $q\le5$. En la estimación por bandera la desigualdad $(q-2)^{2(q-2)}<q^q$ vale para $q=3,4,5$ y falla en $q=6$.

## Comprobaciones reproducibles

En la raíz del proyecto usé Python 3.12.14 y NumPy 2.3.5. Las tres comparaciones coinciden byte a byte.

~~~
set -eo pipefail
export OPENBLAS_NUM_THREADS=1
python3 -B experiments/marked_theta.py | cmp - outputs/marked-theta.txt
python3 -B experiments/product_sampling.py | cmp - outputs/product-sampling.txt
python3 -B review/product-check.py | cmp - outputs/product-review.txt
~~~

El [control original del certificado](../experiments/marked_theta.py) comprueba con fracciones los coeficientes para $4\le q\le10000$ y las entradas de una fila para $4\le q\le8$. La acción $(\sigma,x)\mapsto(\beta\sigma\alpha^{-1},\alpha x)$ es transitiva y conserva las fórmulas. El programa comprueba [esa fila](../outputs/marked-theta.txt) con las expresiones abreviadas de las entradas. El [control original de productos](../experiments/product_sampling.py) compara exactamente los conteos de vecinos antes y después del cambio de variables. Incluye la diagonal en [su salida](../outputs/product-sampling.txt). Usa punto flotante para la base, los operadores por soporte y las normas. Revisé las comparaciones de matrices con las tolerancias por defecto de `np.allclose`, el umbral $10^{-10}$ de las normas de una letra y la holgura $10^{-9}$ en las desigualdades por soporte. Las semillas son 810031, 810032 y 810033. El cálculo exploratorio con Clarabel queda fuera del dictamen.

El [verificador independiente](product-check.py) no importa los experimentos. Su [salida](../outputs/product-review.txt) cubre lo siguiente.

* Con $q=k=4$, cinco índices, cuatro palabras, pesos desiguales y una relación sin reciprocidad, compara las medias de todos los prefijos y las cotas de influencia por grado en base de Walsh. Para dos coordenadas finales se utilizan $2^{12}=4096$ nodos de signos independientes para los seis escalares de $G$ y los seis de $G'$. Es una cuadratura exacta para polinomios de grado a lo sumo dos en cada escalar. Comprueba los segundos momentos de la rotación $(3/5,4/5)$ y una identidad mixta con prueba cuadrática de la primera evaluación y la segunda evaluación lineal. Con semilla 810428 se detecta el efecto de omitir términos del prefijo en los 80 pares índice-prefijo con cortes $0,1$. Desaparece para los cortes $2,3,4$. Esta prueba usa únicamente momentos finitos. No sustituye una ley gaussiana por signos para estudiar ceros.
* Con $q=6,k=2$, ley $(1,2,3)/6$, ocho índices con repetición y órbitas de tamaños $1,2,3$, comprueba el reetiquetado, la extensión a $6!$ símbolos y el recuento entero de 240 cruces fuera de la diagonal con denominador 2304. Usando los proyectores en el espacio completo, comprueba los 25 espacios no nulos, las identidades de Gram, la factorización de la norma y los 1600 bloques, con tolerancia absoluta $10^{-10}$ en la parte numérica. Se ensayan los factores de escala y el coste de retirar uno o dos índices. La concentración asintótica se demuestra por la traza.
* Para $q=4,5$ se reconstruye $M$ directamente desde las filas de $S$ en las coordenadas del espacio ambiente, con escala entera $s=m(q-1)^2(q-2)t$. El producto asociado a $E$ se calcula sumando los vectores en los distintos $H_z$ antes de formar la matriz de Gram. Los vectores enteros auxiliares tienen a lo sumo 625 componentes de módulo a lo sumo 3. Incluso para el cuadrado de su Gram, $600(625\cdot 3^2)^2<2^{63}$, dentro del rango de los enteros usados. Se verifican las 9216 y 360000 entradas, respectivamente, incluidas todas las aristas. La matriz simétrica $A=sM$ debe satisfacer un polinomio anulador con raíces no negativas. El programa propone las raíces de la salida y comprueba por multiplicaciones con enteros de precisión arbitraria que $\prod_\rho(A-\rho I)e_1=0$. También comprueba la invariancia de $A$ bajo cada transposición adyacente de fuentes y destinos, que generan la acción transitiva anterior. La misma identidad resulta en todos los vectores básicos. Por el teorema espectral esto prueba la positividad de estas dos matrices completas sin redondear autovalores. Las raíces propuestas pueden incluir valores ausentes del espectro.

## Versiones y SHA-256

Archivos del proyecto revisados o generados, incluyendo la redacción inicial del muestreo.

~~~
0d3462d290af7626de54feb99c8fa134775e75bb1796a94be648c3e44f65a548  notes/gaussian-crossings.md
f95645c1f357cd9f34f7d6a375721063deb4105a48839f760b1736aff3d9a148  notes/product-sampling.md
9aa1b9dfe2a02bad021dc5d63c5177d350c12163c947a25d01e143e7ca1aa2c1  notes/marked-theta.md
b5603cd425f7b50617bfab5b73f2d22f3625b6e179b6e8383c47eddf55dd0026  review/versions/product-sampling-input.md
aacc6f902d04f50d14f27959784d7cb52848b22a37d6735663b2ab79cc89768a  notes/commutators.md
55252d4ecff8437bf7e10b381f940bd190f6c2bf481e22049fbb1f70733c6008  notes/tensor-rank.md
6e480923b83178fe79cbe96698606a1059f17fee4d82d68516bbf298cb17a82b  review/columns.md
3cd3160a464061ba3348e100c44fb8fa4b6e015cd29dcde289120d4254472508  experiments/marked_theta.py
36f7bb201f3217c40e32beeb2c5491cf1f8f8bac34046ecda3a0e4989d96b999  experiments/product_sampling.py
4b25a2a92607bcdbe457fdc2cc870b11291ab54bb2ac76861858774351e22b46  outputs/marked-theta.txt
edb672eff7812fcc18a5a3c06422240c1a19f44a9489645d73869a3241ec6e40  outputs/product-sampling.txt
47377a146b5c3a8a73e4ae936abe355d694d379b4d9ad783168432a9b4d86fde  review/product-check.py
4199d540f650e31b2648a9edb8826537576c8be6f0240d6572a5a747b89841ce  outputs/product-review.txt
~~~

Copias locales de consulta. La versión Lean coincide byte a byte con la entrada `FormalConjectures/ErdosProblems/810.lean` del archivo de la revisión `43e3765f4d82ffb28063d87c8baa201f2f010031`. El tercer fichero es la extracción de texto consultada para el teorema 1.5.

~~~
42c6784760e3dcff2eaf781d4a7d4443781bc6aa0f01b9705706a7d236520ca3  sources/810.html
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
2e40a1fa1bdd92413baabc00a3a256273023a7de01e1673d363a9229cab687cd  sources/1509.06191.txt
~~~
