# Revisión independiente de la estimación de octaedros con una sola parte acotada

28 de diciembre de 2026. Revisión matemática y computacional de [la nota](../notes/unbalanced-octahedra.md) en `57eca9d701323c9b4176133d627422f1102af0b0`. Los números de línea remiten a esta versión.

## Dictamen

**Acepto (1)–(5) y las consecuencias espectrales como resultados parciales.** El argumento conserva la elección original de símbolos, admite degeneraciones y da uniformidad en los tamaños de las otras partes y en las dos escalas de grados. No encontré objeciones materiales pendientes. La prueba toma como antecedente el [teorema para cuadrados](../notes/octahedra.md) en su versión [revisada](octahedra.md). He comprobado las hipótesis de esa aplicación, sin volver a arbitrar la teoría de grupos métricos del antecedente.

**El problema 810 sigue abierto en este argumento.** Se imponen restricciones a toda hipotética familia densa, incluso después de elegir etiquetas o pesos, pero falta deducir una contradicción en alguna sucesión no acotada de órdenes o construir ejemplos de densidad positiva uniforme para todos los órdenes grandes.

## Versión y enunciado

Los SHA-256 de los archivos examinados son

```text
3afb5943696eb6656a3c7141cc34c9367819158bc8639f8351a520320a6188f1  notes/unbalanced-octahedra.md
6b92d3fd1e5164ab9e3571636448d7550f5bfa3679f82efd39fbca82519c3f09  experiments/unbalanced_octahedra.py
332e6d6f39a65fc6044a460156e17f2120940d82fac84ddbc8d1fc582d3dd156  outputs/unbalanced-octahedra.txt
59f281e9a6028d8e16f2b4d251440c1383527f7e711cb59951593255ae12ceea  notes/octahedra.md
cbbf490c1a0e6d22a118f164aeb9d5f2ec52e5ab80f979b7f1d6e1e43e29de9e  review/octahedra.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
42c6784760e3dcff2eaf781d4a7d4443781bc6aa0f01b9705706a7d236520ca3  sources/810.html
```

El hash del teorema previo coincide con el de la versión corregida al final de su revisión. Contrasté [la formulación de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) y [la ficha del problema](https://erdosproblemaday.com/problem/810) en las copias locales. Se permiten cuerdas, colores sin usar y aristas incidentes de igual color fuera de los ciclos prohibidos.

Para justificar la aplicación a la cuestión de existencia, en un grafo admisible con $m\ge\delta n^2$ aristas unamos dos aristas incidentes del mismo color en un grafo auxiliar. Cada pareja de extremos exteriores admite a lo sumo un centro de tal conflicto. Otro vecino común ya cerraría un ciclo con repetición. Hay a lo sumo $\binom n2$ conflictos. En una ordenación aleatoria de las aristas, las que preceden a todos sus vecinos de conflicto forman un conjunto independiente, de cardinal esperado al menos
$$
 \frac{m^2}{m+2\binom n2}\ \ge\ \frac{2\delta^2}{3}n^2.
$$
Basta sumar los recíprocos de uno más el grado y aplicar Cauchy–Schwarz. Un corte conserva al menos la mitad de ese conjunto. Rellenando los dos lados con índices aislados se obtiene una tabla propia de orden $n$, densidad al menos $\delta^2/3$ y a lo sumo $n$ símbolos. Los resultados se aplican a la tabla extraída. Recíprocamente, con tales tablas de densidad fija para cada orden grande $r$, se toma $r=\lfloor n/2\rfloor$ y se añaden vértices aislados. Así se conservan los cuantificadores de existencia, sin asumir que el grafo original fuese bipartito ni propio.

## Simetría, degeneraciones y el caso de dos partes acotadas

**Líneas 5–29.** Se cuentan asignaciones ordenadas de las doce variables del cubo. Al fijar $i$, las filas son $y_{ik}$, las columnas $z_{ij}$ y las etiquetas comunes $x_{jk}$. Cada pareja ordenada de rectángulos con idéntica matriz da una sola asignación, aun si cualquiera de las variables se repite. Cambiar el eje de corte vuelve a contar las mismas asignaciones. No se divide por simetrías.

La propiedad arcoíris sí puede cambiar de eje. Por ejemplo, la tabla completa con filas $(0,1)$ y $(2,0)$ falla para su elección inicial de símbolos. En cada una de las otras dos proyecciones las dos vecindades de los índices originales comparten solo el símbolo $0$, por lo que allí la condición se cumple vacíamente. El argumento cambia el eje de recuento y mantiene la hipótesis arcoíris en el eje designado.

Fijado el vértice $000$ del cubo con terna $(x,y,z)$, hay a lo sumo $d_xd_yd_z$ elecciones para $100,010,001$. La expresión «one other triple» de la línea 21 se refiere a otra posición, que puede contener la misma terna. Las esquinas $110,101,011$ reciben cada una dos entradas forzadas. Por unicidad de la tercera, $111$ queda determinada o la asignación fracasa. No hay hipótesis de independencia entre los vecinos.

Con dos partes de tamaño a lo sumo $s$ hay a lo sumo $s^2$ ternas y todos los grados son a lo sumo $s$. En particular $0\le B_s\le1$. Cualquier cubo perdido al podar tiene alguna de sus ocho esquinas en una terna eliminada, con producto de grados menor que $\alpha s^3$. Tras la poda la tercera parte tiene a lo sumo $s/\alpha$ índices. El relleno a $N=\lceil s/\alpha\rceil$ no introduce ternas y da un cuadrado latino parcial de orden $N$ con a lo sumo $N$ símbolos **en la elección original**. Se usa el teorema con $K=1$. Si $u_N$ es el supremo correspondiente de $O/N^5$, entonces
$$
 B_s\le 8\alpha+(N/s)^5u_N.
$$
Para $\alpha$ fijo el segundo término tiende a cero. Luego se hace tender $\alpha$ a cero. Esta forma justifica tomar el supremo antes de los límites.

Con límites $s,t$ y $t\le s$ la cota elemental es $st\cdot t s t=s^2t^3$. La media geométrica de las dos cotas con exponentes $1/3,2/3$ da exactamente (2). El caso $t=0$ es vacío.

## El paso a una parte acotada

**Líneas 31–66.** La suma sobre rectángulos incluye $y_1=y_2$ y $z_1=z_2$. Para todo rectángulo contado, $1\le c(Q)\le s$. Fijada una arista con la primera etiqueta, las dos etiquetas adyacentes determinan las dos coordenadas restantes por unicidad latina. Esto prueba $R(p)\le d_x$ incluso cuando hay etiquetas repetidas. Para cada segunda fila posible se cancelan las $c(Q)$ elecciones de la segunda columna con el denominador de la primera suma en (3). La suma es a lo sumo $s\sum_xd_x^2$.

En $H_z$ se mantienen todas las columnas y se restringen solo las filas a $N(z)$. Por tanto cada rectángulo aparece en exactamente $c(Q)$ restricciones, incluyendo las coincidencias con las columnas del propio rectángulo. Borrar ternas preserva el requisito arcoíris original. El tamaño de la parte restringida es $d_z$ por unicidad. Las columnas aisladas no aportan nada. En la segunda suma de (3), Cauchy–Schwarz para cada $z$ por separado y (2) dan
$$
 \sqrt{O(H)} B_s^{1/6}s^{3/2}\sum_z d_z
 \ \le\ \sqrt{O(H)} B_s^{1/6}s^2\sqrt S .
$$
Al multiplicar, dividir por $\sqrt{O(H)}$ si es positivo y elevar a $2/3$, resulta el exponente $1/9$. Con $O(H)=0$ la cota es inmediata. Ningún factor depende de $|Y|$ o $|Z|$. En realidad aquí basta reemplazar $B_s$ por $\max_z O(H_z)/s^5$, interpretando el máximo vacío como cero. Esta versión finita se ensayó por separado.

Al conservar $s$ índices de una parte en la tabla de tamaños a lo sumo $n$, se tiene $S\le sn^2$. La consecuencia $o(s^3n^2)$ exige $s\to\infty$. En el ejemplo de la línea 64 cada elección de un bloque y dos índices ordenados de cada lado da un rectángulo, $q^5$ en total. El patrón determina esos cuatro índices, dejando $q$ bloques posibles para la segunda copia. Así $O=q^6$ y $S=q^4$, lo que invalida reemplazar el tamaño de la parte por el grado máximo.

## Pesos y uniformidad

**Líneas 68–94.** La integral por niveles es una suma finita de operadores constantes en intervalos. Se conservan las dimensiones, dejando filas o columnas nulas si hace falta. Para $d_x\le D$ sobre el soporte de los pesos, (1) y $S_t\le s_t D^2$ permiten tomar $\eta(u)=B_u^{1/36}$ para enteros $u\ge1$ y $\eta(0)=0$. Es una función acotada por uno. Se aplica la desigualdad triangular a la norma de Schatten $S_4$.

Escribo $m=\max_x\lambda_x$ y $b=\|\lambda\|_2$. Se tiene $m\le b\le\sqrt m$. Las integrales de $t^{-3/4}$ hasta $b^2$ y de $b^{3/2}t^{-3/2}$ desde $b^2$ son respectivamente $4\sqrt b$ y $2\sqrt b$. El intervalo donde $1\le s_t\le L$ tiene longitud a lo sumo $m$. En consecuencia
$$
 O_\lambda(H)\le D^2 b^2 f(m),\qquad
 f(m)=\inf_{L\ge1}\left(L^{3/4}\sqrt m+6\sup_{u>L}\eta(u)\right)^4\longrightarrow0.
$$
Primero se fija $L$ grande, después se reduce $m$. Esta cota monótona en $m$ no depende de $D$, de los tamaños ni de cuántas etiquetas positivas tengan grado nulo. Si además los grados están entre $D/C_0$ y $D$, el denominador de (4) domina $D^2 b^2/C_0^2$. Si $D=0$, ambos miembros son cero.

**Líneas 96–132.** Con masa total $a$, fijar la etiqueta y la arista de una esquina y sumar las dos etiquetas adyacentes cuesta a lo sumo $a^2$. La etiqueta opuesta se fuerza. Esto da $\sum_p Q_i\le a^2 B^2$ y el mismo cálculo para $Q'_i$, sin requerir arcoíris en la segunda tabla. Para las esquinas opuestas $i,j$ se tiene
$$
 \sqrt{Q_i Q_j}=\lambda(p)R(p)\sqrt{d'_i d'_j}\ \ge\ W(p).
$$
La suma y Cauchy–Schwarz dan la cota elemental incluso si $B=0$. En el caso de dos escalas $D,D'$ comparables internamente por factor $C$, la cota para $H$ y la elemental para $H'$ dan a masa uno $\sum W\le DD'b^2\sqrt{f(m)}$. Aquí $B^2\ge DD'b^2/C^2$. Esta comparación necesita la hipótesis de escalas.

La pérdida al descartar patrones se acota sumando $\tau Q_i$ y $\tau Q'_i$ sobre los cuatro índices y todos los patrones, a lo sumo $8\tau B^2$ para masa uno. En un patrón superviviente todos los factores de $W$ son positivos. Al dividir por $Q_i,Q'_i$ aparecen los grados de la misma esquina y los pesos de esquinas opuestas. Usar $R\le d_i$, luego la desigualdad del vértice opuesto, da $\tau\le\lambda_i/\lambda_j\le\tau^{-1}$. Se deduce $R\le d_i\le R/\tau^2$ en las cuatro esquinas, y análogamente para $R'$. No se necesita comparar pesos adyacentes.

Sea $r=1+\lceil 2\log_2(1/\tau)\rceil$. Centrar la ventana en el par de exponentes de cualquier esquina cubre el patrón. En una ventana la razón de grados en cada tabla es menor que $C=2^{2r+1}$. Una etiqueta pertenece como máximo a $(2r+1)^2$ ventanas, contando centros con multiplicidad. Las ventanas vacías se omiten. La restricción a etiquetas de una ventana conserva todos sus grados y las multiplicidades de cada patrón contenido en ella.

La normalización divide la suma ponderada por $a_I^4$ y la energía por $a_I^2$. Para $a_I\ge\sigma$ queda un factor $a_I^2$ al deshacerla. Para $a_I<\sigma$ basta la cota elemental, incluso con $a_I=0$. Al sumar se obtiene, para $B>0$,
$$
 \frac{\sum W}{B^2}\le 8\tau+
 (2r+1)^2\left(\sigma^2+C^2\sqrt{f(m/\sigma)}\right).
$$
Es crucial fijar primero $\tau,\sigma$ y hacer tender $m$ a cero. Después se reduce $\sigma$ y por último $\tau$. Así se verifica la uniformidad de (5), aunque crezca sin límite el número de escalas. Tomar $H'=H$ da (4) sin circularidad.

## Orientaciones y límite de la conclusión espectral

**Líneas 77–81, 103 y 134–141.** Para el orden cíclico $(a,b,c,d)$ la expansión de $\operatorname{tr}(M_a M_b^\top M_c M_d^\top)$ da las filas $(a,d),(b,c)$. Al expandir $\operatorname{tr}((TT^\top)^2)$ para $T=\sum_x\lambda_x M_x\otimes N_x$, las trazas de los dos factores de Kronecker tienen el mismo orden y dan (5). Los soportes disjuntos dan $\|T\|_{S_2}^2=B^2$. Invertir cualquiera de los dos órdenes de índices induce una biyección entre los rectángulos correspondientes. Trasponer la segunda tabla cambia en general el recuento.

En concreto, para $W$ de tamaño $|Y|\times|Z|$, el coeficiente entre la salida $(y,z)$ y la entrada $(v,t)$ de la transformación de cruces es
$$
 \sum_x\lambda_x M_x(y,t)M_x(v,z).
$$
Si $P$ permuta los vectores de la base de entrada según $(v,t)\mapsto(t,v)$, la matriz de la transformación es $(\sum_x\lambda_x M_x\otimes M_x^\top)P$. La permutación conserva los valores singulares, también en tamaños rectangulares. La traza del segundo factor se lee $R(a,d,c,b)$. Por ejemplo, un tablero completo de $3\times2$ con seis símbolos todos distintos tiene 36 parejas ordinarias y solo 6 traspuestas. Solo los rectángulos de una celda sobreviven al intercambio. El ejemplo cumple la condición arcoíris.

Para un umbral fijo $\rho>0$ el número de valores singulares mayores que $\rho$ es a lo sumo $\rho^{-4}\|T\|_{S_4}^4=o(B^2)$. **El mayor valor singular puede seguir siendo uno.** Como control adicional, para un primo impar $q$ tome $Y=Z=\mathbb F_q^2$ y $q$ etiquetas $a$. La etiqueta $a$ da la permutación $y\mapsto y+(a,a^2)$. Cada diferencia no nula entre dos de estos desplazamientos determina el par ordenado, porque determina $a-b$ y $a+b$. Dos filas distintas comparten a lo sumo una columna, de modo que el requisito arcoíris se cumple. Con pesos $1/q$, el operador ordinario es media de permutaciones y fija las constantes. Tiene norma uno. Hay $2q^2-q$ patrones degenerados, cada uno de multiplicidad $q^2$, por lo que
$$
 \frac{\|T\|_{S_4}^4}{\|T\|_{S_2}^2}=
 \frac{2q^2-q}{q^3}\longrightarrow0 .
$$
La densidad de la tabla es $1/q$. Este ejemplo comprueba el límite de la afirmación espectral en el régimen de tamaños desiguales. No responde a la pregunta de densidad positiva.

## Comprobaciones reproducibles

Desde la raíz del proyecto, con Python 3.12.14 y NumPy 2.3.5 para el programa original, ejecuté

```sh
set -o pipefail
python3 -B experiments/unbalanced_octahedra.py | cmp - outputs/unbalanced-octahedra.txt
python3 -B review/unbalanced-check.py > outputs/unbalanced-review.txt
python3 -B review/unbalanced-check.py | cmp - outputs/unbalanced-review.txt
```

Ambas comparaciones coincidieron byte por byte. El [programa original](../experiments/unbalanced_octahedra.py) usa la semilla `8101228` y da 341 sumas mixtas positivas entre 360. Las matrices de Kronecker tienen a lo sumo 49 columnas y entradas de valor a lo sumo 4 por disjunción. Las entradas de Gram caben holgadamente en el tipo entero de 64 bits. Las otras cuentas usan enteros de Python. La aleatoriedad no impone la hipótesis arcoíris, que tampoco requieren las identidades finitas ensayadas.

El [programa independiente](unbalanced-check.py) usa solo la biblioteca estándar y enteros, sin semilla. La [salida](../outputs/unbalanced-review.txt) registra los controles siguientes.

- En 12 222 tablas latinas parciales de tamaños de partes $(3,2,2),(4,2,2),(3,3,3)$, incluidas las vacías, se enumeraron directamente las asignaciones a las doce posiciones del cubo, agrupadas por soporte. Se contrastaron la cota de una esquina, la identidad de patrones en las seis permutaciones de partes y la versión local del exponente $1/9$. En el último tamaño hay 1404 tablas con una única elección arcoíris.
- En las 121 tablas del primer tamaño, todos los pares ordenados, tres vectores de pesos y dos orientaciones dan 87 846 comprobaciones mixtas. De ellas 11 422 tienen suma cero. Se verificaron los ocho mayorantes, la poda para $\tau=1/2$ y los dos momentos por entradas de matrices y productos escalares.
- Se comprobaron las dos orientaciones en tablas arcoíris con cuatro y seis etiquetas distintas, 139 ventanas de grados con etiquetas de soporte desigual y los ejemplos de la parábola para $q=3,5,7$.

```text
e6c1f499f7bc39e4b31ca86ca9a149fb1c3774a80964595e130bd12e2510d492  review/unbalanced-check.py
aefa6ade4950c8d2e9d6e96c333a8e59ba6807aae634ce552c50e6baa750c304  outputs/unbalanced-review.txt
```

Los controles finitos no demuestran el límite asintótico. Esta revisión tampoco certifica prioridad bibliográfica ni constituye una formalización en Lean.
