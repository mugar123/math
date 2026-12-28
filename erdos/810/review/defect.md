# Revisión independiente del número de permutaciones marcadas

28 de diciembre de 2026. Revisión por un subagente de Codex ajeno a la autoría de [la nota](../notes/marked-defect.md), sin el diálogo de investigación.

**Dictamen.** Acepto las cotas (2) y (3), la construcción para todo orden suficientemente grande, el criterio de cobertura y la obstrucción a completar filas prescritas, con sus hipótesis tal como están escritas. No encontré objeciones pendientes. El problema 810 sigue abierto en estos resultados. La revisión es matemática y computacional. No certifica prioridad ni incluye una prueba en Lean.

## Enunciado y cuantificadores

Contrasté la [formulación formal](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean), la [reducción a tablas propias](columns.md), el paso intermedio de [las permutaciones](../notes/commutators.md) y las definiciones del [grafo de marcas](../notes/marked-theta.md) y de [las orientaciones](../notes/orientations.md). Se exige un mismo $\epsilon>0$ para **todo** orden grande $N$, al menos $\epsilon N^2$ aristas en un grafo simple y a lo sumo $N$ colores. Los cuatro vértices son distintos y las cuerdas están permitidas. La simetría del color en una arista no exige que la coloración sea propia.

Comprobé que los cambios de tamaño son uniformes en ambas direcciones.

* Un corte conserva al menos la mitad de las aristas. Al rellenar con vértices aislados, la tabla $N$ por $N$ tiene densidad al menos $a=\epsilon/2$. Un par de filas solo puede coincidir en color en una columna, pues dos producirían un rectángulo prohibido. Por ello la suma de cuadrados de las multiplicidades columna-color es a lo sumo $N^2+2\binom{N}{2}$. Lo mismo vale en filas. Eliminar los grupos de multiplicidad mayor que $K=\lceil8/a\rceil$ cuesta a lo sumo $4N^2/K$ celdas. Descomponer cada color residual en $K$ emparejamientos por Kőnig da una tabla propia con al menos $aN^2/2$ entradas y a lo sumo $KN$ colores.
* A cada columna real vacía en una fila se le asigna su color auxiliar privativo de esa columna. Una coincidencia cruzada (1) en un color auxiliar exigiría que una columna estuviera ocupada y vacía en la misma fila. En un color real exigiría una repetición en columna o en la diagonal de un rectángulo lleno. Basta completar las biyecciones fuera de las columnas reales. Para cualquier $q$ grande se toma $N=\lfloor q/(K+1)\rfloor$ y se fijan las letras sobrantes. Así hay $A=\Omega(q^2)$ y $r=O(q)$.
* Recíprocamente, (1) da una tabla propia con los rectángulos exigidos al escribir $P_i x$ en cada marca. Con $r\le Cq$ basta conservar las $\min(r,q)$ filas mayores para mantener una fracción al menos $1/\max(C,1)$ del total. Tomando $q=\lfloor N/2\rfloor$ y añadiendo vértices aislados se llega a todos los órdenes grandes.

La saturación $A=q^2$ es adicional. La [construcción por árboles](../team/810/obstruccion/marcadas.md) citada da una fila por par $(x,z)$ antes de fusionar permutaciones iguales, pues cada árbol orientado desde $z$ enumera una vez todos los extremos hijos distintos de $z$ y los soportes opuestos son disjuntos. Su [revisión específica](marked.md) cubre los casos pequeños. Fusionar dos filas de igual permutación conserva las marcas porque sus dominios son disjuntos por (1), y la disyunción con una tercera fila se conserva por unión. La cota inferior de (2) admite todavía un número lineal de filas. La construcción superior no garantiza esa linealidad, y (3) permite densidad positiva.

## Recuento de los huecos

En cada triple, las imágenes de las intersecciones son disjuntas dos a dos al aplicar (1) a los dos índices exteriores. La suma de los tres tamaños es al menos $3d_i-2(a_{ij}+a_{ik})$, aun cuando la estimación inferior del triple solapamiento sea negativa. De aquí sale (4) y, para cada $i$, a lo sumo un $j$ con $a_{ij}<\mu_i$. Esta última restricción es global, antes de fijar la imagen $z$.

Para un par de filas hay $d_j$ imágenes en un sentido y $d_i$ en el otro, sin solapamiento. Las demás dan (5). En una imagen fija $z$, el propietario de una letra $x$ corresponde exactamente a una marca $(x,z)$. Las clases vacías cuentan como letras sin propietario, lo que da $\sum_z h_z=L$. Una pareja ausente con dos propietarios contribuye dos mitades a la suma ponderada de los $m_i$. Con un propietario contribuye una unidad y con ninguno, cero. Así se obtiene (6) sin duplicar la pareja.

En (7), al quitar la letra común $y$, si $x\in D_i\setminus D_j$ tiene propietario $k$, este es distinto de ambos índices del grupo. La flecha $k\to i$ prohíbe $i\to k$ y por $y_i=y_j$ prohíbe también $j\to k$. Como $k\not\to j$, la pareja ausente $j,k$ se carga en $m_j$. Distintas letras dan distintos $k$, pues cada $P_k$ tiene una sola preimagen de $z$. Las letras sin propietario y la excepción $y$ cuestan a lo sumo $h_z+1$.

Comprobé las cuatro posibilidades del reparto de $q/8$ por índice sobrante.

* Una clase unitaria no cuesta nada. Las clases dobles sin propietario corresponden a letras distintas entre las $h_z$ disponibles.
* En una clase doble con propietario $p$ basta usar $e_j\ge a_{pj}$ y $\mu_p+3b_p/4\ge q/8$. Si hay pérdida positiva, el mismo compañero $j$ es el único posible en todas las imágenes por (4). Cada coincidencia consume una letra diferente de $D_p\setminus D_j$. Por tanto la suma está acotada por $a_{pj}(\mu_p-a_{pj})_+\le (\mu_p)_+^2/4$.
* Para tres índices con propietario $p$, la combinación de pesos $1/2,1/4,1/4$ asigna coeficientes $1/2,3/4,3/4$ a $e_p,e_i,e_j$. Caben en los presupuestos. Al sustituir cada $\mu$ por $q/8-3b/4$, los coeficientes necesarios de $b$ son $3/4,3/8,3/8$, también disponibles.
* Para $s\ge3$ índices sin propietario, el promedio para $i$ es $2\sum_{j\ne i} e_j/(s-1)\ge 2\mu_i$, restringido al conjunto de esos índices. La suma sobre $i$ cubre $sq/8$ con los $b_j$ correspondientes.

A lo sumo una fila supera $q/2$. Esto cuesta a lo sumo $q/2$ en la suma de las partes positivas de $q/2-d_i$, y cambia una contribución máxima $q^2/256$ por $16q^2/256$ al sumar las pérdidas. Por imagen hay al menos $r-q$ índices sobrantes. Restando las clases dobles descartadas aparecen $q(r-q)-L$ en el miembro izquierdo de (8), mientras que $3H/4$ se paga $q$ veces a la derecha.

Con $c=r/q$ y $\lambda=L/q^2$, el miembro derecho de (8) menos el izquierdo, multiplicado por $256/q^3$, es exactamente

$$
128c^2-191c-160+(512c+224)\lambda+
\frac{128c+367-256\lambda}{q}.
$$

La estimación del resto es uniforme para $0\le c\le3$. En saturación, el polinomio principal $128c^2-191c-160$ tiene raíz negativa y raíz positiva $(191+\sqrt{118401})/256$, mayor que $2.09$. Factorizarlo da incluso un error $O(1/q)$ en la cota inferior para $c$. Los valores $c>3$ ya satisfacen la cota. Para (3) las filas vacías adicionales preservan (1) incluso si las permutaciones se repiten. Con $c=2$ y $\lambda\ge0$ se obtiene $A\le 203q^2/208+623q/1248$.

## Extensión y construcción

El reparto del resto uno da la suma correcta y deja dos tipos máximos. Así siempre existe $d(c)\ne c$ de tamaño máximo. Los inicios de los intervalos en un sentido y el opuesto difieren en $-3u$ o $u$, fuera de $\{0,\pm1,\pm2\}$ módulo nueve. A tipo inicial fijo los ocho inicios son distintos, y sumar dos veces $\{0,1\}$ a $s$ inicios da al menos $\min(9,s+2)$ destinos.

En Hall hay que descontar **todas** las imágenes ya usadas en el tipo $a$, incluidas las no marcadas. Para $1\le s\le7$, la holgura de la desigualdad escrita en la nota es $n-2s-3\ge0$. Si $s=8$ se alcanza todo el conjunto libre, de cardinal igual al de las entradas aún sin imagen. Las entradas parciales de un tipo tienen la misma vecindad que el tipo completo. Como comprobación adicional, si los tipos representados son $B$, la unión de destinos es $U$ y $F=B\cup\{a\}$, la holgura es al menos
$$
\sum_{c\in U} n_c-\sum_{c\in F}n_c
\ge (|U|-|F|)n-|U\mathbin{\triangle}F|.
$$
Ya esta forma da $n\ge9$ como condición suficiente cuando $s\le7$. No se necesita mejorar el umbral de la nota.

El orden común de la retícula asegura que la rama auxiliar de (9) está definida. Las dos ramas son inyectivas y de tipos de salida distintos. Cada par columna-color determina $a,c,v,u$ de manera única. Para tipos iniciales distintos las dos imágenes cruzadas caen en intervalos disjuntos. Para un mismo tipo, comprobé los tres riesgos de coincidencia.

* Dos evaluaciones marcadas implican que ambos puntos pertenecen a los dos dominios y que $v_i-v_j=x-y$. Ambos vectores son ortogonales a $x-y$, luego $\|x-y\|^2=0$ sobre los enteros. También coinciden los tipos de salida y los dos niveles. Se trataría de la misma fila.
* Dos evaluaciones auxiliares obligan a $x=y$, incompatible con las marcas de partida.
* En el caso mixto, intercambiando índices si hace falta, $y=x+v_j$ con $x,y$ en el nivel de $j$. Entonces $0=v_j\cdot(y-x)=\|v_j\|^2$. De nuevo $x=y$ contradice la evaluación auxiliar.

Hay a lo sumo $(2m-1)^k$ diferencias y $2k(m-1)^2+1$ niveles por diferencia. El redondeo $m\le2(n+1)^{1/k}$ da $(2m-1)^k\le4^k(n+1)$ y $\log m\le\log 2+\log(n+1)/k$. Para $k=\lfloor\sqrt{\log q}\rfloor$ queda exactamente la pérdida exponencial en $O(\sqrt{\log q})$, sin pasar a una subsucesión.

En el criterio de cobertura, el grafo de aristas $\{x,F(x)\}$ sin lazos tiene grado máximo dos por inyectividad. Tres colores bastan aun si aparece un ciclo impar. Las partes prohíben el cruce mixto con $y=F_j(x)\ne x$. Para dos evaluaciones marcadas, con tipos iguales de origen y destino, dos partes de la misma fila no comparten columnas. Entre filas originales distintas se obtendría repetición en columna o diagonal. Hay a lo sumo $81\cdot3s$ filas. Los pares omitidos se pueden añadir antes, cada uno en una fila unitaria. La recíproca sobre tablas con cobertura completa se obtiene de las familias saturadas en cada tamaño. No se presupone que una tabla densa tenga esa cobertura.

## Obstrucción a conservar las filas

Leí también el antecedente sobre [la extensión a filas latinas](../team/810/orquestador/latinizar.md). Aquí se cubren pares columna-color manteniendo juntas las marcas de cada fila. La prueba propuesta es autónoma.

En el cuadrado cíclico una diagonal repetida obliga a $y=x\pm(i-j)$. Fijados $(i,x)$ y el signo, los otros tres puestos son disjuntos al variar $j\ne i$. Para órdenes pares los dos signos pueden dar el mismo rectángulo. La unión sobre signos sigue siendo una cota superior. El suceso $G$ falla con probabilidad a lo sumo $2n^{2-3\eta K}\le2/n$. La selección inicial excede $2n^2p$ con probabilidad a lo sumo $\exp(-n^2p/3)$ por Chernoff. El borrado solo disminuye el tamaño y elimina todo rectángulo malo.

Un añadido de $t$ entradas entre columnas y colores antiguos en una misma fila define una inyección $f$. El test para $(x,y)$ usa la fila $i=f(x)-y$, cuyo color en $y$ es $f(x)$. Si sobreviven sus dos puestos y se conserva la fila, se formaría un rectángulo prohibido. La fila testigo no puede ser la que se amplía porque su posición $x$ ya estaba ocupada.

Dos pares ordenados distintos pueden producir el mismo test. Cada celda interviene a lo sumo una vez en cada posición, gracias a la inyectividad de $f$ en la segunda. El grado de incidencia dos **incluye la multiplicidad**. Por tanto una elección voraz elimina a lo sumo tres tests, contando el elegido. Una fila descartada cuesta a lo sumo $t$ tests y $m\ge t^2/4$ para $t\ge6$. La colección se fija conociendo solo $f$ y las filas descartadas, antes de muestrear. Por eso el número inicialmente seleccionado en ella es binomial con media $\nu=mp^2$.

Para un test dado, los rectángulos que comparten ambos puestos dan a lo sumo dos testigos de cuatro celdas. Los que comparten uno dan a lo sumo $4(n-1)$ testigos de cinco. La esperanza acotada por $W$ admite testigos etiquetados con multiplicidad. Si ninguno de los tests seleccionados sobrevive, se elige un testigo por cada uno. Una celda pertenece como máximo a un test y, bajo $G$, a lo sumo a $2K$ rectángulos malos. Cada rectángulo toca como máximo cuatro tests disjuntos. De aquí sale la cota $1+8K$ para el número de testigos elegidos por celda. Una elección voraz elimina como mucho $5(1+8K)$ testigos por paso. Desde $\nu/2$ seleccionados se consiguen al menos $h=\lceil\nu/(10(1+8K))\rceil$ disjuntos.

La probabilidad de esos $h$ testigos se estima **sin condicionar en $G$**. Para etiquetas disjuntas se multiplican las probabilidades, y cada colección aparece en $h!$ órdenes distintos. Sumando primero sobre esas listas y ampliando la suma de productos se obtiene $W^h/h!$. Es uniforme en la inyección y el descarte, pues
$$
\frac{W}{h}\le10(1+8K)(2p^2+4np^3)\le60(1+8K)n^{-3\eta}\longrightarrow0.
$$
Con $h!\ge(h/e)^h$ resulta $W^h/h!\le(eW/h)^h\le e^{-h}$ para todo $n$ suficientemente grande con $\eta$ fijo. Además $t=o(n)$ por $\eta<1/6$ y $\nu\ge t(\log n)^2/4$. Hay a lo sumo $n^{2t}$ inyecciones y $n^t$ descartes, estos últimos codificables por listas crecientes de longitud a lo sumo $\lfloor t/12\rfloor$. La probabilidad de fallo total está acotada por
$$
\frac2n+e^{-n^2p/3}+n^{3t}\left(e^{-\nu_0/8}+e^{-\nu_0/(10(1+8K))}\right),
\qquad \nu_0=t(\log n)^2/4.
$$
Tiende a cero. Los dos primeros términos son globales y se pagan una sola vez. No se requiere uniformidad cuando $\eta$ varía con $n$.

En la familia de $2n$ letras se usan colores auxiliares por columna como en la reducción inicial. Aun si se redefine lo no marcado y se amplía el alfabeto, saturar requiere los $n^2$ pares antiguos. Quedan al menos $n^2-2n^{5/3-\eta}$ por suministrar y cada fila aporta menos de $t$. En la suma disjunta de alfabetos no hay conflictos entre bloques. Para $n=\lfloor N^{9/10}\rfloor$ y $\eta=1/24$ el exponente es $(9/10)(4/3-2/24)=9/8$. El cambio de densidad es $o(1)$ por $A\le N^2$ y $n=o(N)$. La obstrucción permite descartar las filas enteras indicadas. No excluye una transformación que separe marcas de una fila o borre el añadido.

## Comprobaciones y alcance

Desde la raíz del proyecto, con Python 3.12.14 y las aserciones habilitadas, ejecuté

~~~sh
set -o pipefail
OPENBLAS_NUM_THREADS=1 python3 -B experiments/marked_defect.py | cmp - outputs/marked-defect.txt
OPENBLAS_NUM_THREADS=1 python3 -B review/defect-check.py | cmp - outputs/defect-review.txt
~~~

El [programa de la nota](../experiments/marked_defect.py) reproduce [su salida](../outputs/marked-defect.txt) byte a byte. Revisé las escalas de las desigualdades, el flujo entero sobre tipos y el control por máscaras de imágenes cruzadas. Para $x=y$ el programa verifica propiedad única y para $x\ne y$ disyunción de soportes opuestos, incluso en las posiciones no marcadas de las permutaciones extendidas. Sus 944 familias incluyen 925 conjuntos independientes de marcas unitarias en orden tres. El uso de `bytes` para contar permutaciones restringe ese ensayo a órdenes de hasta 256 y no interviene en la prueba. En los ensayos cíclicos, los tamaños de los testigos se comprueban para los tests de la colección elegida. La enumeración de selecciones iniciales se hace en orden tres.

El [verificador independiente](defect-check.py) usa solo la biblioteca estándar, sin importar el programa de la nota. La [salida](../outputs/defect-review.txt) cubre los controles siguientes.

* Se ensayan 2754 familias, incluidas todas las familias sin filas vacías en órdenes uno a tres, salvo reordenar filas. Se admiten dominios de varias letras y permutaciones repetidas. En orden cuatro se ensayan todas las parejas no vacías después de normalizar la primera permutación. Se incluyen familias de hasta 64 letras con pérdidas repetidas para el mismo propietario. Se reconstruyen las ausencias por pares de imágenes, la inyección de (7) y el polinomio exacto de (8).
* Se minimiza la holgura de Hall sobre las cajas de tamaños por cancelación de tipos. Para los nueve órdenes de 153 a 161, la retícula se ordena por suma de coordenadas y se agrupa mediante incrementos de norma al cuadrado. Se calculan 4455 emparejamientos de letras por caminos alternantes, reutilizando la solución al renumerar los destinos libres dentro de cada tipo. Se verifican las relaciones por símbolo de salida dentro de cada tipo de entrada y la incompatibilidad de intervalos entre tipos. En orden 154, desplazar seis posiciones los 18 colores internos exige tres partes en 81 casos. Para cada par de tipos, la fila de diferencia cero contiene el ciclo de etiquetas $0,6,12$ tras el cambio de colores. Los recuentos de filas difieren de los de la nota por la elección del orden y del desplazamiento.
* En orden cuatro se cruzan las 65 536 selecciones con las 192 inyecciones de tamaño al menos dos mediante conjuntos de bits. Se comparan el criterio directo de diagonales y los tests con sus testigos de borrado. Se registran 168 duplicaciones de tests ordenados. Se controlan también 24 649 pares horizontales en otros doce órdenes y 2085 combinaciones de inyección y descarte en órdenes seleccionados entre 12 y 25.

Estos ensayos finitos complementan la demostración. La revisión de los antecedentes citados se limita a las definiciones, reducciones y comparaciones utilizadas por la nota.

## Versiones

Huellas SHA-256 de los archivos examinados, los apoyos consultados y los controles propios.

~~~text
f955092ce2101cb637ef08455dfb3c5e41ad719155020226958f0d87de117e5f  notes/marked-defect.md
f16a71827b4d22556331a0e4ee8bc2c42938f621900fe22ffe5fc91ba43a7c61  experiments/marked_defect.py
28150dbd3dfa79c5002ff44cfb7dc2105a4f2329cb5ff65e087be00bca475865  outputs/marked-defect.txt
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
6e480923b83178fe79cbe96698606a1059f17fee4d82d68516bbf298cb17a82b  review/columns.md
aacc6f902d04f50d14f27959784d7cb52848b22a37d6735663b2ab79cc89768a  notes/commutators.md
9aa1b9dfe2a02bad021dc5d63c5177d350c12163c947a25d01e143e7ca1aa2c1  notes/marked-theta.md
8e70f5d0f69d98a6a5ab6c220279a19ba18d25b28bc124129bb1207f142ba9e0  notes/orientations.md
ff68025da31fafbc5619f276192c126130231a52b3339473b23efd26e721617b  team/810/obstruccion/marcadas.md
0aaa4011525dbde21471204e2d5ad6f60b45b78e894ab2af9ef0e8817444b6d2  review/marked.md
22cab557f6858b5fc36df140878c4f78e12bfce636bd59550861347c7d6eafb0  team/810/orquestador/latinizar.md
bb445d01689acb2d73218b1c158778e5cc56e1044e518e4db8b153e85bda7e65  review/defect-check.py
aff230e511e2e55553de1cc2232c387773efd675c79647efbacfa45964ee1c26  outputs/defect-review.txt
~~~
