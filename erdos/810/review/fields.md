# Arbitraje independiente de los cruces sobre cuerpos finitos

28 de diciembre de 2026. Revisor `/root/review_fields`. Trabajé sin el diálogo de investigación ni el código de los autores. Leí el cuaderno y el [enunciado de Erdős 810](https://erdosproblemaday.com/problem/810). Contrasté las referencias con las copias de consulta indicadas abajo y realicé pruebas finitas independientes.

## Dictamen

**Acepto las tres notas en las versiones identificadas al final.** Se resolvieron las precisiones sobre el teorema de recuento y la dependencia de las constantes. No quedan objeciones pendientes.

Para una fórmula fija del lenguaje de anillos que describa conjuntamente las inyecciones parciales $P_i$ sobre $\mathbb F_q$, las [filas definibles](../notes/definable-rows.md) admiten la cota
$$
 M=\sum_i |D_i|\ \ll\ q^{31/16}+\sqrt{q e},
 \qquad e=\sum_{i,j}|P_i(D_j)\cap P_j(D_i)|.
$$
Las imágenes parciales ignoran los argumentos fuera del dominio original. Se permiten parámetros del cuerpo en número fijo, cualquier característica y selecciones arbitrarias $D_i\subseteq\operatorname{dom} P_i$, incluso vacías. La constante es uniforme para la fórmula fijada. Si $e=M$, el segundo término con su constante se absorbe en $M/2$ en cuanto $M$ supera un múltiplo fijo de $q$. Si $M\ge\delta q^2$ para $\delta>0$ fijo y $q$ grande, se absorbe el primer término y queda $e\gg_\delta q^3$.

El 810 pregunta por todos los órdenes suficientemente grandes. La [reducción por permutaciones](../notes/commutators.md) da disjunción al completar las filas con imágenes auxiliares para las columnas vacías. No controla la complejidad de la lista de permutaciones como función del índice. Una fórmula distinta para cada fila o una tabla arbitraria de parámetros por fila queda fuera de lo probado. Aun en los órdenes que son potencias de primos esta restricción impide deducir una respuesta general.

## Recuento y particiones

**Objeción resuelta.** La [primera redacción](versions/field-partitions-input.md) dejaba implícito que $k$ era entero en la dicotomía para fibras de tamaño $O(q^k)$. Para $k=3/2$, la fibra $\mathbb F_q$ tiene tamaño $q$, que excede $O(q^{1/2})$ y es $o(q^{3/2})$. Todas las aplicaciones requieren exponentes enteros positivos. Revisé el cambio que explicita esa condición, la dependencia en $C$ y la fuente para la fibra vacía.

La página 2 de [Pillay y Starchenko](https://arxiv.org/abs/1310.7538v1) recoge el teorema de Chatzidakis, van den Dries y Macintyre con coeficientes positivos. [Ludwig, hecho 6.2](https://arxiv.org/abs/2511.20243v1), incluye el caso $(0,0)$ y enuncia la estimación sobre **todos** los cuerpos finitos. La convención de característica cero de su notación 6.1 concierne al cuerpo pseudofinito usado en esa sección. Las fórmulas que distinguen los tamaños dependen de la fórmula de entrada y admiten todos sus parámetros. Si una fibra es $O(q^k)$, los términos principales con $d>k$ se excluyen para $q$ grande por la positividad de una lista finita de coeficientes. Con $d=k$ queda una cota inferior uniforme de orden $q^k$. La alternativa $d<k$ cuesta a lo sumo $O(q^{k-1})$. El [lema 5 de Tao](https://arxiv.org/abs/1211.2894) y el corolario 1.3 de Pillay y Starchenko se citan como contexto. Ninguna aplicación exige que sus estimaciones para relaciones densas controlen el caso disperso.

**Normalización.** En el [lema de partición](../notes/field-partitions.md) sea $A$ la matriz ordinaria de la relación dirigida. La entrada de $TT^*$ es $(AA^\top)_{uv}/q^2$. Eliminar a lo sumo $C$ entradas por fila de tamaño $O(q^{-1})$ cuesta $O(q^{-1})$ en norma de operador por simetría. Esto admite la pérdida de positividad de $W$. Su núcleo se obtiene multiplicando la matriz retenida por $q^r$. Cada uno de los cuatro factores de un camino aporta $q^{r-2}$ y cada una de las tres variables intermedias aporta $q^{-r}$. El producto es $q^{r-8}$. Pueden repetirse tanto los vértices como los testigos de vecindad común. La condición de retención se expresa por una fórmula fija, trivial para $r=1$ y con umbral entero fijo para $r=2$.

**Separación y exponentes.** Los núcleos acotados y la masa total $O(1)$ dan normas de Hilbert–Schmidt acotadas. Truncar $W$ por valores singulares a un umbral fijo pequeño aproxima uniformemente todas las imágenes de las filas de su núcleo, que tienen norma acotada. Las filas de $W^2$ quedan cubiertas por un número acotado de bolas a cualquier radio fijo. El recuento aplicado a los caminos de longitud cuatro, de tamaño $O(q^{8-r})$, da una lista finita de valores principales de las distancias **al cuadrado** con error $O(q^{-1/2})$. Un valor negativo no puede realizarse para $q$ grande. El valor cero da distancias $O(q^{-1/4})$, separadas de todas las demás por una constante positiva. La desigualdad triangular da transitividad y la cubierta acota el número de clases. Si sólo queda el valor cero basta una clase cuando el conjunto es no vacío.

Con $R=1-\Pi$ para la proyección complementaria, promediar en las clases da $\|RW^2\|_{\rm HS}\ll q^{-1/4}$. De $\|RW\|^2=\|RW^2R\|$ se obtiene $\|RW\|\ll q^{-1/8}$. Después $\|RT\|^2=\|RTT^*R\|\le\|RW\|+O(q^{-1})$, lo que verifica el exponente $1/16$ sin simetría de $T$.

**Orientación de los grados.** Para $J$ de tamaño $m$, $D_J$ de tamaño $s>0$ y $a$ aristas de $J$ a $D_J$, multiplicar la desigualdad de proyección por $q^{r+1}$ da
$$
 (s/m)a\le e_E(D_J)+q\|RT\|s.
$$
El primer descarte usa el grado de **entrada**. Si pierde $\ell$ puntos seleccionados, $a\ge c q\ell$. Se obtiene $\ell\ll q^{-1/16}m+\sqrt{m e_E(D_J)/q}$ usando $s\ge\ell$. El total de aristas entre los supervivientes de $J$ es $O(m)$ y el segundo descarte por grado de **salida** cuesta $O(m/q)$ vértices en total. Los umbrales son uniformes por la dicotomía con $k=1$ aplicada dos veces. Las piezas se fijan independientemente de $D$. La suma por Cauchy–Schwarz usa $\sum_J e_E(D_J)\le e_E(D)$, con lazos incluidos. Para independientes sólo quedan los lazos y su coste se absorbe.

## Especialización y curvas formales

En [Ludwig, definición 2.6 y hechos 2.7 y 2.8](https://arxiv.org/abs/2511.20243v1) comprobé las formulaciones de Ax y Kiefe empleadas en la [nota de curvas](../notes/field-arcs.md). El ultraproducto infinito satisface la teoría común de los cuerpos finitos. Su grupo de Galois absoluto es $\widehat{\mathbb Z}$, de donde cada extensión de grado divisor de $d!$ se incluye en la de grado $d!$. La reducción de Kiefe permite tratar los parámetros como variables. Para negar la existencia de una raíz, la factorización completa en una base de potencias, con coeficiente principal y raíces repetidas, exige que cada raíz tenga alguna coordenada no constante distinta de cero. Es una condición existencial con las constantes elegidas. Separar el polinomio cero, los constantes y las caídas de grado evita excepciones. [Walsberg y Ye](https://arxiv.org/abs/2103.06919v4) también recogen la completitud de modelo al nombrar constantes para cuerpos PAC perfectos y acotados.

**Transferencia.** Un elemento de $L$ algebraico sobre $K$ no puede tener valoración negativa por su ecuación mónica. Su residuo en $K$ anula el polinomio mínimo, que es lineal. La perfección de $K$ completa la regularidad. El lugar de Zariski de una tupla en esa extensión es geométricamente irreducible. Las desigualdades definen un abierto no vacío, que tiene un punto de $K$ por la propiedad PAC. Así se transfiere un sistema finito de ecuaciones e inecuaciones, también con parámetros de $K$.

Una sustitución que respeta las relaciones polinómicas sobre el cuerpo de base y se reduce a la identidad respeta los denominadores no nulos. Se extiende dejando fija una base de trascendencia y levantando cada raíz algebraica. Para un irreducible inseparable se escribe $g(X^{p^h})$ con $g$ separable. El lema de Hensel se usa sobre una sola extensión de series de Laurent completa que contiene los coeficientes levantados, con derivada invertible por reducción. La raíz de orden $p^h$ se toma después en la clausura perfecta. No hace falta suponer completa la unión. Sólo se levantan testigos existenciales. La equivalencia de fórmulas se emplea en $K$.

**Grado y elección de la curva.** Si los grados mínimos para cubrir gráficas de funciones parciales crecieran sin límite, también crecerían los órdenes por la cota trivial $X^q-X$. Evitar cualquier lista finita de polinomios no nulos sobre el cuerpo numerable se consigue evitando su producto, no nulo en casi todos los índices del ultrafiltro. La selección diagonal da dos coordenadas independientes. Variar la segunda en $t$ y transferir conservando la primera y excluyendo el valor original contradice la unicidad. El mismo argumento con la inyectividad muestra que $(i,z)$ es independiente cuando $(i,x)$ lo es y $z=P_i(x)$. En efecto, si $z$ fuese algebraico sobre $k(i)$, se podría variar $x$ manteniendo $i,z$.

El primer levantamiento da $P(j,x,w)$ con $j=i+t$ y residuo de $w$ igual a $z$. El segundo usa $(i,w)$ como imagen de $(i,z)$ y da $P(i,y,w)$. El tercero lleva el dominio a $(j,y)$. Las tres presentaciones comparten exactamente los valores requeridos. Si el polinomio que cubre $N(u)$ no se anulase en $(j,y)$, transferir la inecuación daría una contradicción. Un factor irreducible que allí se anula pasa por $u$ al reducir. Queda fijo antes de elegir cualquier conjunto adicional. Para un conjunto definido sobre $k$ basta la independencia de $u$. Sobre $k'$ basta que las relaciones de $u$ sean múltiplos de ese factor. En ambos casos se levantan los testigos sobre el mismo $(j,y)$ y se pueden excluir finitas posiciones porque $j$ es trascendente sobre $K$. Esto acredita infinitud para cada conjunto adicional, sin imponer intersecciones infinitas de fórmulas.

## Curvas ligeras, pesadas y parámetros externos

Con $u=(i,x)$ fijo, para cada $j$ hay a lo sumo un $y$ admisible por inyectividad de $P_i$. La relación simétrica tiene grado a lo sumo $q$. Para cada pareja de filas una imagen común determina ambos argumentos, incluso en la diagonal, de donde $e=|D^2\cap E|$.

Dos polinomios coprimos sobre el cuerpo finito siguen sin componente común sobre la clausura algebraica. En otro caso el producto de los conjugados distintos de un factor común normalizado descendería al cuerpo de base. Por Bézout, superar $d^2$ puntos fuerza divisibilidad del polinomio de cobertura. Así hay a lo sumo $d$ curvas por vértice, expresables con tuplas de longitud acotada. La condición $|S_C|\le dq$ permite aplicar la dicotomía entera. Hay $O(q)$ curvas pesadas. Para las ligeras, compartir alguna con $u$ permite a lo sumo $db$ vértices excepcionales. En el resto, $d^2$ parejas de curvas aportan a lo sumo $d^4$ vecinos comunes de salida. La relación dirigida $E_0$ hereda ambas cotas de grado de $E$.

En las pesadas, $\sum_C e_C\le d e$ porque cada par pertenece como máximo a las curvas del primer extremo. La suma de $\sqrt{e_C}$ cuesta $O(\sqrt{q e})$. Se descarta la **unión** de los fallos de cobertura, de modo que un vértice superviviente cumple la condición en todas sus curvas pesadas simultáneamente.

La última contradicción requiere más que un vértice genérico sobre los parámetros globales. Si la razón entre el número de supervivientes y $q$ creciese sin límite a lo largo de una sucesión, se fijarían primero todas las listas locales y sus parámetros. Tras rellenar las listas a longitud acotada, una expresión polinómica en estos parámetros y los coeficientes de $C$ tiene grado acotado en el punto. Cada prueba que no sea múltiplo de $C$ elimina $O(1)$ puntos por curva por Bézout. Un múltiplo no elimina ninguno. Esta distinción se conserva por Łoś porque la divisibilidad en grados fijos es de primer orden. Al eliminar denominadores se cubren todos los polinomios sobre $k_C$, pues los denominadores usados son no nulos en el ultraproducto. Así cada prueba local excluye $O(q)$ puntos en total, al igual que una prueba global no nula sobre $k$. Hay sólo una cantidad numerable de expresiones. Se pueden satisfacer prefijos crecientes en el ultrafiltro sin convertir las elecciones locales en predicados del cuerpo.

La curva del lema pasa el umbral finito $d^2$. Si es ligera, un conjunto global que contiene al vértice tiene infinitos vecinos de salida de $E_0$ en esa curva. Si es pesada, se fija una sucesión representante de la curva y, en un conjunto grande del ultrafiltro, el índice y la fórmula de una pieza local que contiene al vértice. La genericidad adicional fuerza infinitos vecinos en ella. Ambas conclusiones contradicen un grado uniformemente acotado. La prueba deja $O(q)$ supervivientes, incluidos los posibles vértices sin ninguna curva que alcance el umbral.

## Controles finitos independientes

Ejecuté `python3 -B review/fields-check.py` con Python 3.12.14 y biblioteca estándar. El [verificador](fields-check.py) usa aritmética exacta y carece de entradas aleatorias. La [salida](../outputs/fields-review.txt) distingue estas pruebas de las deducciones asintóticas.

* En las 512 relaciones dirigidas sobre tres puntos con lazos opcionales enumeré caminos con sus testigos y las cinco particiones. Verifiqué las identidades de núcleos y 16 384 desigualdades locales por umbral. Para $r=2$ sólo 334 y 511 relaciones respectivamente cumplen la cota de excepciones para $C=1,2$. Las identidades se comprobaron también fuera de esa hipótesis midiendo la suma máxima realmente borrada.
* Para $q=2,3$ enumeré todas las listas de inyecciones parciales con selecciones, 289 y 2 685 619 respectivamente. Contrasté los conjuntos de imágenes comunes con los pares de argumentos. Los máximos de $M$ con $e=M$ fueron 3 y 6.
* En $\mathbb F_5$ la tabla $P_i(x)=i+x$ con dominios elegidos $\{0,2\},\{0,2\},\{1\},\{3\},\{4\}$ tiene un único rectángulo completo y sus cuatro colores son distintos. Hay cuatro coincidencias en casillas retiradas, contando pares de filas sin ordenar. Por ejemplo $P_1(1)=P_2(0)=2$. Esto refuta la sustitución de la disjunción por la condición arcoíris en una subtabla de filas dadas.
* En las características 2, 3 y 7 trabajé módulo $s^{17}$ con $s^p=t$, $P_i(x)=x^p+i$, $j=i+t$ e $y=x+s$. Levanté raíces simples de $Z^2+Z=y$ sobre la extensión cuadrática y comprobé la factorización, incluidas las raíces fuera del cuerpo de base. Con derivada nula en característica impar el coeficiente lineal impide el levantamiento en esas series. La prueba de las notas utiliza la ecuación separable del elemento sobre el cuerpo de partida y exige preservar las relaciones del punto.
* Para $q=37,49,64$ tomé $P_i(x)=a_i x+i^2$, donde $a_i=1$ si $i$ pertenece a la imagen de $z^2+z$ y $a_i=i$ en otro caso. Dos gráficas cuadráticas cubren la vecindad. Verifiqué la clasificación con $d=4,b=4$, las asimetrías de $E_0$, las sumas sobre curvas pesadas y una exclusión de dos puntos con parámetros distintos por curva.
* Para $q=19,23$ y $i\ne0$, las filas $P_i(x)=i^2x+i^4$ dan una curva ligera compartida por $(i,x)$ y $(-i,x)$. En las 171 y 253 parejas respectivas coinciden los $q-1$ vecinos. Las demás parejas tienen a lo sumo cuatro vecinos comunes. Omitir las excepciones en el control de vecindades fallaría para esta familia al crecer $q$.

La revisión es matemática y computacional. No certifica prioridad ni proporciona una formalización en Lean.

## Huellas SHA-256

```text
cc2a341070677b87188c0b3628d8d66aa6bef31ad502c9b2704a75888c3deaea  review/versions/field-partitions-input.md
77d76b181a92a50f5ee5106f235fb37d0ef05758e2143f7b5cb407cf1a4c09d8  notes/field-partitions.md
ef3c2e2194a05c1093472237454eb6bc205aeefe705faae84b3ea64408f36751  notes/field-arcs.md
045914e8252763f283c1db4dd92dbf5de62c0b31101d73a1876ceec4aae8f484  notes/definable-rows.md
b53f225599a3bd824afe2595b3f96896ad2c94c0a5e1f194906c8d2b999d05ba  review/fields-check.py
5fd0d07a0889c8576981034fc0e4a7cecdb4a8d4b9004725e78e11bd0d2f4c84  outputs/fields-review.txt
```
