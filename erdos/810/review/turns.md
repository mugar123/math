# Revisión independiente de giros equilibrados y prismas

28 de diciembre de 2026. Revisión matemática y computacional por un subagente de Codex ajeno a la autoría, sin el diálogo de investigación. La comunicación durante el dictamen fue con el responsable de integrar los resultados.

**Dictamen.** Acepto los resultados parciales de [giros equilibrados](../team/810/obstruccion/giros_equilibrados.md) y [prismas](../team/810/orquestador/prismas.md), incluida la aplicación conjunta, en las versiones corregidas identificadas al final. Las dos objeciones de formulación están resueltas. **El 810 sigue abierto en estos argumentos.** En particular, los huecos pueden reutilizarse en familias distintas incluso cuando cada uno recibe etiquetas diferentes. La prueba no da una cota subcuadrática para el soporte ni una construcción densa.

## Enunciado y paso a las tablas

Comprobé la [formulación de Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean). Se pide un $\delta>0$ común a todos los órdenes suficientemente grandes. El grafo es simple, el color no depende del sentido y hay a lo sumo $n$ colores. Los cuatro vértices deben ser distintos y se incluyen ciclos con cuerdas. La coloración propia es una condición adicional.

He aquí una reducción directa que preserva la escala de la paleta. En el tablero de adyacencia de un grafo admisible con $m$ aristas se ocupan las $2m$ posiciones dirigidas. Un rectángulo lleno con filas y columnas distintas usa cuatro vértices distintos, pues la diagonal está vacía. Luego es arcoíris. Hacemos un grafo de conflictos sobre las posiciones ocupadas. Dos posiciones están en conflicto si coinciden en fila y color o en columna y color. Para cada par de columnas hay a lo sumo una fila donde estén en conflicto, ya que dos filas así darían un rectángulo prohibido. Por trasposición hay a lo sumo $2\binom n2$ conflictos en total.

En una ordenación aleatoria de las posiciones, las que preceden a todos sus vecinos forman un conjunto independiente. Por Cauchy, el número esperado es al menos
$$
   \sum_v\frac1{1+\deg(v)}
     \ \ge\ \frac{(2m)^2}{2m+2n(n-1)} .
$$
Con $m\ge\delta n^2$ queda así una tabla propia con al menos $4\delta^2n^2/3$ marcas y a lo sumo $n$ colores. Retirar celdas preserva el requisito arcoíris. Recíprocamente, si para cada $n$ grande hubiera tablas de lado $n$ con al menos $a n^2$ marcas y a lo sumo $Cn$ colores para $a>0,C$ fijos, para el orden $N$ tomaríamos $n=\lfloor N/q\rfloor$ con $q=\max(2,\lceil C\rceil)$. Su grafo bipartito, completado con aislados, usa a lo sumo $N$ colores y tiene al menos $aN^2/(4q^2)$ aristas para todo $N$ grande. Una sucesión arbitrariamente espaciada de tablas no daría por sí sola este último cuantificador.

## Objeciones y segunda lectura

1. En el §1 de la [versión inicial de giros](versions/giros_equilibrados-input.md), «ninguna de sus órbitas» podía atribuirse a los tres sistemas. En la tabla con filas $(0,1,\cdot),(1,\cdot,\cdot),(\cdot,0,\cdot)$, con índices desde cero, las dos cuádruplas de papeles $(h,e,f,h')$ son
   $$
   ((0,0),(0,1),(1,0),(1,1)),\quad
   ((0,1),(0,0),(2,1),(2,0)).
   $$
   No se repite ningún papel y la primera fila tiene un digón. La traspuesta da el caso de columna. En el sistema de cada color invertir $e\to f$ exigiría que ambos cruces estuvieran ocupados, lo cual sí está prohibido. El texto corregido limita la exclusión a los colores e incluye el ejemplo. Revisé de nuevo estos dos casos.
2. En la [versión inicial de prismas](versions/prismas-input.md) la elección uniforme entre $D_H$ parejas sólo existe para $D_H>0$. Además «otro índice» podía sugerir que se excluía $i$. Ahora se exige $D_H>0$, se completa la paleta con colores vacíos y se permite $k=i$. Así el denominador exacto es $sD_H$ y el numerador es la suma de cuadrados descrita más abajo. Para $H$ vacía las desigualdades de recuento siguen siendo válidas.

Cotejé los dos cambios con las copias iniciales. Sólo se modificaron los párrafos indicados en las líneas 24 y 42, respectivamente.

## Giros, §§1 y 2

**Hipótesis.** Fijados $\epsilon,C,k$, el umbral en $n$ y las constantes pueden ser comunes a todas las tablas, particiones de las marcas en $k$ tipos y prohibiciones dentro del presupuesto. Se permiten tipos arbitrarios elegidos tras ver la tabla. El argumento no proporciona una misma familia que valga simultáneamente para todas las tipificaciones. Si $|A|\le\epsilon n^2$, sirven las familias vacías indexadas previstas en el texto. En otro caso se puede suponer $0<\epsilon<1$.

**Cuatro papeles.** Las marcas distintas de un color difieren en ambas coordenadas y, si un cruce está ocupado, el contrario ha de ser un hueco. En el hipergrafo se distinguen las tres copias de $A$. Conocer $h,h'$ o $e,f$ fija las cuatro celdas. Al conocer una marca $e$ o $f$ y un cruce $h$ o $h'$, conocemos el color y una coordenada de la marca restante, que queda determinada por propiedad de la tabla. Esto cubre las seis parejas de papeles y da linealidad incluso después de imponer los tipos o borrar aristas.

Un emparejamiento de tamaño $t$ da tres aplicaciones parciales inyectivas, de $h$ a $e$ en filas, de $h$ a $f$ en columnas y de $e$ a $f$ en colores. Cada una pierde $|A|-t$ entradas y otras tantas salidas en total, sin garantía por línea. Los huecos tienen las filas de $f$ y las columnas de $e$ con las mismas multiplicidades. Por tanto el déficit de huecos elegidos respecto del grado activo es no negativo por línea y suma $|A|-t$ por lado. Al cambiar $T(h)$ por $T(e)=T(f)$, el símbolo cambia porque $e\ne h$ comparte fila con $h$. Una coincidencia de fila y símbolo nuevos forzaría la misma $e$, y una de columna y símbolo forzaría la misma $f$. Este razonamiento usa únicamente las posiciones $h$ de la familia y no prueba que la nueva tabla satisfaga el requisito de rectángulos.

**Grupos y normas.** El extremo izquierdo $\beta\ge\tau$ y la anchura a lo sumo $\tau\nu$ dan $1\le d/\beta\le1+\nu$, incluidos los extremos con intervalos disjuntos. Por clase $S$ se pierden a lo sumo $\tau n|S|$ marcas por baja densidad y $CnLk\rho |S|$ por grupos pequeños. La suma es a lo sumo $2\nu n^2$. Para un color fijo los grupos retenidos son disjuntos tanto en filas como en columnas. Cada bloque de $s$ marcas aporta a la norma de Frobenius al cuadrado a lo sumo $s^2/(\beta s)^2$. Hay a lo sumo $KLk$ grupos por color. En una celda $(x,y)$ con $x\in S$, cada aporte usa una $f$ distinta de $S\times\{y\}$, pues dado su color hay a lo sumo una $e$ en la fila $x$. El peso es a lo sumo $1/(\tau\rho |S|)$. Esto prueba las dos cotas de (2), para la segunda usando la norma máxima de las entradas.

**Refinamientos con pesos fijos.** Escribo $E_{\mathcal Q}=\|F_{\mathcal Q}\|_F^2/n^2$. Si (1) falla y $E_{\mathcal Q}-E_{\mathcal P}\le t=(\nu\rho\tau/2)^2$, la pérdida de correlación no supera $n\sqrt{t}\,n/(\rho\tau)=\nu n^2/2$. Algún color conserva valor absoluto mayor que $\nu n/(2C)$. Redondear su $b$ cuesta a lo sumo $\lambda\sqrt{KLk}/\tau=\nu/(4C)$ en norma, luego a lo sumo $\nu n/(4C)$ en correlación con el residuo. Para este color una fila pertenece a lo sumo a un grupo y tiene una sola marca en él. Conocer el grupo y el valor redondeado fija toda la fila de la matriz de prueba, aunque los factores $c(f)$ varíen.

Por ortogonalidad se puede sustituir el residuo por $F_{\mathcal Q'}-F_{\mathcal Q}$ en el producto con la matriz redondeada. La norma de ésta sigue acotada por $\sqrt{KLk}/\tau$. Así la ganancia normalizada es al menos
$$
        a_K=\frac{\nu^2\tau^2}{16C^2 KLk}.
$$
Se necesitan a lo sumo $\lfloor t/a_K\rfloor+1$ pasos para superar $t$, cada uno con factor de ramificación a lo sumo $1+Lk(1+\lfloor1/\lambda\rfloor)$ por clase, ya que $\mathcal Q$ refina a $\mathcal P$. Durante esos pasos se conservan los pesos y el $K$ inicial. Tras cambiar los pesos todas las energías de las funciones fijas continúan siendo monótonas. Hay a lo sumo $\lfloor5/t\rfloor+1$ rondas de aumento, pues la suma de energías es a lo sumo cinco. Esto define una cota finita $K_0(\nu,C,k)$ previa a $n$ y a cualquier elección de precios duales. La referencia al [acoplamiento de bloques](../notes/block-coupling.md) es motivación y no hace falta importar hipótesis de bloques.

## Giros, §§3 y 4

**Dualidad y soporte.** El primal finito admite la solución cero y es acotado. Por dualidad lineal fuerte basta considerar precios no negativos en los vértices y en las aristas con coste $B+(D/n)\sum\xi$. Cada restricción de cobertura tiene coeficientes uno y umbral uno, por lo que truncar los precios a uno conserva factibilidad. Si $B>|A|$ ya se supera el objetivo. La elección de $\mathcal P$ puede depender de los precios, puesto que $D=1/(\tau\rho\sigma)$ se fijó con $\sigma=\nu\tau/K_0$ uniforme.

En una clase $S$ cada marca conservada participa como segunda marca con peso total $1/\beta\le1/\tau$. Descartar las clases de tamaño menor que $\sigma n$ cuesta a lo sumo $K_0\sigma n^2/\tau=\nu n^2$. En las otras se tiene $w\le1/(\tau\rho\sigma n)=D/n$. Antes de recortar, cada segunda marca conservada aporta $d_{S,y}/\beta\ge1$ a la forma con $A_{\mathcal P}$. El miembro izquierdo de (4) sumado con los pesos recortados queda por encima de $|A|-4\nu n^2$ tras contar las marcas perdidas, la prueba de energía y el recorte.

La desigualdad puntual (4) sólo usa una restricción dual si $h$ está ocupada y $e\ne f$. En tal caso el tipo y el color coinciden por la agrupación y $h'$ es un hueco. En la diagonal se paga uno, y si $h$ es un hueco el primer miembro es cero. Los pesos iniciales incluyen las dos orientaciones y la diagonal. Es legítimo recuperar dichos pesos en los términos no negativos de vértices y permutar $e,f$ en el término de $g$. Hacer el intercambio sólo entre las aristas admisibles sería incorrecto.

Para $F=a,g$, la forma proyectada sobre una clase y una columna está acotada por
$$
   |S|d_{S,y} F_{\mathcal P}(x,y)/\beta
       \le (1+\nu)\sum_{z\in S} F(z,y)
$$
si hay aportes en esa columna. Para $b$ se suman los $s$ posibles valores de $d_{S,y}/(\beta s)$ por cada $e$. Para $c$ se suman las $s$ primeras marcas por cada $f$. En ambos casos el coeficiente es a lo sumo $1+\nu$. Las cuatro pruebas de energía pierden juntas a lo sumo $4\nu n^2$. La diagonal cuesta a lo sumo $Dn$ y los precios de arista a lo sumo $(D/n)\sum\xi$. Así
$$
  |A|-\left(B+\frac Dn\sum\xi\right)
       \le 8\nu n^2+\nu B+Dn\le10\nu n^2
       \qquad(n\ge D/\nu).
$$
Una vez obtenida una solución primal, borrar hasta $\nu n^3/D$ aristas cuesta a lo sumo $\nu n^2$. Esta forma de borrar evita suponer simetría de las prohibiciones.

**Muestreo.** Con $q=n/D$ todas las probabilidades $q w_\tau^*$ pertenecen a $[0,1]$. Para una suma de Bernoulli independientes de media $\mu$ su función generatriz centrada satisface $\mathbb E e^{t(X-\mu)}\le \exp(\mu(e^t-1-t))$ por $1+u\le e^u$. Para un grado $\mu\le q$, tomar $t=q^{-1/3}/2$ da probabilidad a lo sumo $\exp(-q^{1/3}/4)$ de exceder $q+q^{2/3}$ cuando $q\ge1$. Para la suma total $\mu\le qn^2$, tomar $t=-\nu$ da probabilidad a lo sumo $\exp(-q\nu^2 n^2/2)$ de caer por debajo de $\mu-q\nu n^2$. El grado y la suma total no necesitan ser independientes. Basta sumar los errores de los a lo sumo $4n^2$ vértices y del total. Con $\mu\ge q(|A|-11\nu n^2)$ para este último, se obtienen simultáneamente las dos cotas anunciadas.

**Regularización y teorema externo.** En $4p$ copias, para cada pendiente y cada punto $(j,z)$ hay una sola ordenada $b=z-aj$. Los puntos de una misma vertical no aparecen juntos en una arista nueva. Para dos verticales distintas, la pendiente y la ordenada están determinadas, porque $p>3$ es primo. Hay pendientes de sobra para el déficit incluso en los vértices aislados. Dos aristas nuevas de vértices originales distintos no se tocan, y una arista antigua contiene como máximo una copia de cada vértice original. La regularización es lineal y $\Delta$-regular de uniformidad cuatro. Puede dejar de ser cuatripartita, propiedad innecesaria para colorearla.

Cotejé los datos de [Pippenger y Spencer, JCTA 51 (1989), 24–42](https://doi.org/10.1016/0097-3165(89)90074-5) con Crossref. El servidor de la editorial no dio acceso al texto. Comprobé la formulación explícita en [Kang, Kelly, Kühn, Methuku y Osthus, teorema 2.3, p. 4](https://arxiv.org/abs/2106.13733v3). Para cada uniformidad fija y $\eta>0$ existe $\delta>0$ tal que un hipergrafo regular de grado $\Delta$ y codegrado a lo sumo $\delta\Delta$ admite a lo sumo $(1+\eta)\Delta$ colores de aristas. La p. 5 también indica la variante casi regular. Aquí el codegrado es a lo sumo uno y $\Delta\sim q\to\infty$ con $\epsilon,C,k$ fijos. No hace falta ninguna relación adicional entre el número de vértices y $\Delta$.

Se conservan sólo las aristas originales de una copia. Las clases de color forman emparejamientos disjuntos como conjuntos de aristas. Si menos de $q/2$ tuviesen tamaño al menos $|A|-\epsilon n^2\ge0$, el total sería como máximo
$$
 q(|A|-\epsilon n^2/2)+o(qn^2)
      < q(|A|-12\nu n^2).
$$
Se usa que $\epsilon$ es fijo y $12\nu<\epsilon/2$. Esto valida $c=1/(3D)$ y $\gamma=\nu/D$. La condición de uniformidad cuatro es independiente del número de tipos $k$.

## Prismas

**Álgebra finita.** Las tablas son finitas, con lados de cualquier tamaño. En la base de celdas, el operador de un color conecta $(x,y)$ con $(u,v)$ cuando $(x,v),(u,y)$ llevan dicho color. Es simétrico incluso en su dominio parcial. Su suma $L$ es autoadjunta y su acción sobre el indicador $N_j$ de una etiqueta devuelve la columna $P(\cdot,j)$. La disjunción de los $N_j$ como conjuntos de celdas da
$$
  \|K\|_{\rm HS}^2=\sum_{j,l}\langle N_j,N_l\rangle^2
                  =\sum_j |N_j|^2=D_G .
$$
No importa que una etiqueta de $G$ se repita en una fila o columna. Se obtiene $\sum P^2=\operatorname{tr}(L^2K)\le\sqrt{\operatorname{tr}(L^4)D_G}$.

El cálculo de $L^4$ tiene a la izquierda de la matriz argumento el producto $M_a M_b^t M_c M_d^t$ y a la derecha $M_d^t M_c M_b^t M_a$. Las dos trazas son de tamaños distintos en un rectángulo. Por la traza de $B\mapsto U B V$ y la ciclicidad, el segundo factor es $r(a,d,c,b)$. Usar el mismo patrón en ambos factores como identidad fallaría ya en el ejemplo de siete, donde la traza vale $448$ y $O(H)=532$. La trasposición permuta los índices, de modo que Cauchy da $\operatorname{tr}(L^4)\le O(H)$. Los patrones con coordenadas repetidas cuentan en ambos lados. En el caso $G=H$ los dos grupos de tres ternas tienen cada uno intersecciones por los índices internos $i,u,v$ de ese grupo, y los emparejamientos entre grupos se dan por $x,y,j$. Éste es el prisma antes de identificar índices.

**Dependencia de octaedros.** Releí la deducción de (1) de [la nota rectangular](../notes/unbalanced-octahedra.md) tomando como antecedente [el teorema para cuadrados](../notes/octahedra.md) en su [versión revisada](octahedra.md). Las huellas coinciden con el [dictamen sobre tamaños desiguales](unbalanced.md). No rehíce la parte de grupos métricos del teorema para cuadrados. En la aplicación la parte acotada son exactamente los símbolos originales de $H$ y $S=D_H$. No se pide que las otras dos proyecciones sean arcoíris.

En particular, con dos partes de tamaño a lo sumo $s$, el cociente supremo $B_s$ de $O(H)$ por $s^5$ tiende a cero. Las ternas que tocan un vértice de grado menor que $\alpha s$ de la parte libre cuestan a lo sumo $8\alpha s^5$ octaedros por la cota con una esquina fijada. Al resto se aplica el caso cuadrado tras rellenar hasta $\lceil s/\alpha\rceil$. Con la segunda parte de tamaño $t\le s$, interpolar con el recuento elemental $s^2t^3$ da $B_s^{1/3}s^3 t^2$. En el argumento de una parte acotada, ponderar por el número de vecinos comunes y su inverso da
$$
    O(H)^2\le (sS)\big(\sqrt{O(H)} B_s^{1/6}s^2\sqrt S\big).
$$
El primer factor sale de fijar la primera arista y sumar sobre la segunda fila. El segundo se obtiene restringiendo a las vecindades de cada columna, con tamaño a lo sumo $s$, y usando que la suma de esos tamaños es $|H|\le\sqrt{sS}$. Dividiendo cuando $O(H)>0$ queda $O(H)\le B_s^{1/9}s^2 S$. Por ello la función de error en prismas puede ser $B_s^{1/18}$. Su uniformidad en los dos lados libres es esencial.

**Muestreo y listas.** Para el color $i$ hay $|M_i|^2$ celdas en el dominio de $R_i$, incluidos sus puntos fijos. Al elegir la pareja uniforme y el índice independiente corregido, el número de éxitos por celda y etiqueta es $P(e,j)^2$. Con $0<D_H$ y $D_G\le C D_H$ para $C$ fijo la probabilidad es a lo sumo $\sqrt C B_s^{1/18}$. Las celdas sin etiqueta de prueba no son éxitos.

En el cuadrado de lado $n$ se tiene $D_H\le n|H|\le n^3$. Se puede rellenar la paleta hasta $\max(n,s)$ en toda sucesión con $s=O(n)$, aunque oscile. Si $D_G=O(n^3)$ se obtiene $\sum P^2=o(n^4)$. Una lista de etiquetas se toma como conjunto, descartando repeticiones. Para $M=\sum_e |B(e)|$ la masa captada es a lo sumo $\sqrt{M\sum P^2}$, que da $o(n^3)$ con $M=O(n^2)$. Es una cota uniforme en las listas aun si se eligen conociendo todos los valores de $P$.

**Densidad.** Para $G=H$ la involución sobre su dominio $R_i$ identifica los pasos contados con los triángulos del grafo tripartito de proyecciones. Los triángulos de las marcas son disjuntos en aristas porque dos coordenadas determinan la tercera. Si $|H|\ge\delta n^2$ y $s\le Cn$, hacen falta al menos $\delta n^2$ borrados. Con $N=2n+s$ vértices se aplica el [lema de eliminación de triángulos en Conlon y Fox, p. 1](https://arxiv.org/abs/1211.3487v1) con tolerancia $\delta/(2(2+C)^2)$. Hay $\Omega_{\delta,C}(n^3)$ triángulos. La formulación también concuerda con [Fox, p. 2](https://arxiv.org/abs/1006.1300v2).

Una celda ocupada sólo tiene como destino ocupado su propio lazo, por la prohibición de rectángulos repetidos y la propiedad de la tabla. Retirar esos $|H|$ pasos deja por lo menos $\alpha n^3$ pasos en huecos para alguna $\alpha>0$ y $n$ grande. Cada hueco recibe a lo sumo $s\le Cn$ pasos, así que al menos $\alpha n^2/(2C)$ huecos reciben al menos $\alpha n/2$. Las listas de tamaño fijo pueden captar $\epsilon n$ pasos en sólo $o(n^2)$ huecos por la cota de masa, aplicable a la mejor lista de cada hueco. Esto no obliga a que haya cantidades lineales de etiquetas distintas.

## Aplicación conjunta

Para una pareja de giros con hueco $h'=(u,v)$ y color común $i$ se tiene $R_i h'=h=(x,y)$. Dados $h'$ e $i$, las dos marcas están determinadas. Por tanto las parejas prohibidas por $G(h)\in J(h')$ cuentan a lo sumo la masa captada por las listas de prismas. Si $G$ también etiqueta huecos, el recuento de prismas puede incluir pasos adicionales. Para una tabla propia $G$ se tiene $D_G\le n^3$, y es igualmente suficiente la condición más general $D_G=O(n^3)$.

Sea $\eta_n\to0$ una cota uniforme de $\sum P^2/n^4$ para las tablas de prueba consideradas. Si las listas iniciales suman a lo sumo $M n^2$ y ya se eligieron $j$ familias, las listas ampliadas excluyen a lo sumo $n^3\sqrt{(M+j)\eta_n}$ parejas. Hay además a lo sumo $jn^2$ parejas que ya se eligieron, incluidas las de origen sin etiqueta definida. Basta escoger $b=b(n)$ con $b=o(n)$ y $b\eta_n=o(1)$ para que ambos costes sean $o(n^3)$ uniformemente hasta $j<b$. Por ejemplo, sirve la parte entera de $(1/n+\eta_n)^{-1/2}$. Se aplica el teorema de selección de nuevo en cada etapa y se toma una familia. Si se desea reservar además un presupuesto arbitrario de prohibiciones iniciales, basta reducir $\gamma$ a la mitad. Incluso con el $\gamma$ indicado, una pérdida adicional $o(n^3)$ cuesta $o(n^2)$ en el primal de peso acotado y cabe en el margen estricto del promedio final.

La construcción da un número creciente de familias con etiquetas distintas por hueco. La cantidad lineal de familias del §1 se obtiene sin esa condición entre familias. Tampoco se fuerza que sean disjuntos los conjuntos de huecos usados. De una sola inyección se deduce $2|A|\le(1+\epsilon)n^2$, que al dejar $\epsilon$ arbitrario sólo da densidad límite superior $1/2$. El paso que excluiría toda densidad positiva no está probado.

## Certificados y controles finitos

Reproduje los dos verificadores originales y comparé sus salidas byte a byte. El de giros usa semilla 81028506, con 25 restricciones de cada tabla. Sus parámetros auxiliares $\rho=\tau=1/4$ y la tolerancia de razón $3/2$ prueban desigualdades finitas que no requieren las magnitudes asintóticas. Las familias voraces de esa comprobación ensayan los papeles sin filtrar tipos. La regularización original usa sólo los vértices incidentes. En prismas la semilla 8104282 produce 600 elecciones de $H$ y dos pruebas por cada una, con 1134 desigualdades estrictas de traza en las 1200 pruebas. Es correcto que el control de las identidades finitas permita tablas propias sin la condición arcoíris.

**Orden diez.** Reconstruí las cuatro permutaciones de [la tabla de prueba](../notes/probe-matchings.md) y enumeré por $h,h'$ todas las aristas. La tabla es propia, arcoíris, con 40 marcas y 60 huecos. Hay 120 aristas y 180 vértices, incluido el hueco aislado $(6,5)$. Leí también los vectores enteros originales como datos. Para comprobarlos el orden de las aristas es el orden lexicográfico del color de $e$, la fila de $e$ y la fila de $f$. El vértice de papel $i$ y celda $(x,y)$ es $100i+10x+y$, empezando en cero. Los 120 pesos primales y 112 precios duales explícitos son no negativos, todos los índices duales son vértices válidos y las sumas dan $49201$ en ambos casos. La carga máxima y la cobertura mínima valen $1231$. Se saturan 127 restricciones de vértice y 112 de arista, con holgura complementaria. Esto acredita el valor fraccionario anunciado sin confiar en el optimizador.

El [verificador de esta revisión](turns-check.py) no lee esos vectores ni importa código del equipo. Un símplex con regla de Bland y pivotes enteros obtiene de nuevo $49201/1231$ en 911 iteraciones. Al final valida el primal y el dual generados sobre la incidencia inicial, de manera que la igualdad de los objetivos y la factibilidad bastan para certificar el resultado.

**Control adicional del revisor.** En esta tabla el óptimo entero da **37**. El programa incluye un testigo de 37 parejas identificado por las celdas $h,h'$ y comprueba los cuatro papeles. Para descartar 38 usa una búsqueda exhaustiva en 34 000 llamadas. En cada estado se eliminan vértices sin aristas disponibles y se descarta la rama si alguna parte tiene menos vértices que el objetivo pendiente. Se escoge un vértice de grado mínimo de las tres partes activas y se ramifica sobre todas sus aristas. Al elegir una se retiran sus cuatro vértices y todas las aristas que los tocan. También se ensaya dejar libre el vértice elegido siempre que su parte conserve bastantes vértices. Estos casos son exhaustivos por la condición de emparejamiento. El tamaño 38 es imposible y cualquier familia mayor contendría una de 38. El resultado es una comprobación finita adicional de esta revisión. No interviene en la prueba de los candidatos ni da una obstrucción asintótica.

**Cobertura del control autónomo.**

- De las $5^6$ asignaciones de ausencia o cuatro colores a las aristas del grafo completo de cuatro vértices, 5265 pasan el requisito de ciclos y 3776 de ellas tienen coloración impropia. El control de reducción extrae un conjunto independiente escogiendo en cada paso un vértice de grado mínimo y comprueba la cota y los rectángulos de la tabla obtenida.
- En $2\times3$ hay 781 tablas propias con paleta de tres símbolos, 607 de ellas arcoíris. Se comparan los cruces por igualdad de etiquetas con las aplicaciones parciales, las trazas por vecinos comunes y patrones, los triángulos, las listas y el paso a giros. Con todas las tablas auxiliares parciales de dos etiquetas, incluidas las repeticiones, se prueban 569 349 pares. La traza es estrictamente menor que los octaedros ordinarios en 582 de las 781 tablas de partida.
- En 72 instancias deterministas con $C=1$, $k\in\{1,2\}$ y $\nu\in\{1/12,1/31\}$ se realizan 740 pruebas de energía y 76 refinamientos. Se verifican las cotas proyectadas, el cambio de orientación, la desigualdad dual puntual y las pérdidas por tamaño de clase. El redondeo de $b/\lambda$ se calcula con raíz entera del cuadrado racional, sin error flotante. En estas pruebas finitas se usa el $K$ alcanzado para calcular el umbral final de clase, sin calcular la cota uniforme $K_0$ del teorema.
- Se comprueban los dos digones y seis regularizaciones que incluyen vértices aislados, incluso sin aristas iniciales. Se controlan exactamente todos los grados y todos los pares en las 44 280 aristas obtenidas en total.

Estos controles finitos no demuestran las afirmaciones asintóticas. No hice una búsqueda de prioridad, una verificación en Lean ni una nueva revisión de las pruebas completas de los teoremas externos.

## Reproducción y versiones

Desde la raíz del proyecto con Python 3.12.14 y la biblioteca estándar, sin optimización que suprima aserciones, reproduje la [salida independiente](../outputs/turns-review.txt) y las dos salidas originales con los comandos siguientes.

~~~sh
set -eo pipefail
python3 -B review/turns-check.py | cmp - outputs/turns-review.txt
python3 -B team/810/obstruccion/verifica_giros_equilibrados.py | cmp - team/810/obstruccion/verificacion_giros_equilibrados.txt
python3 -B team/810/orquestador/verifica_prismas.py | cmp - team/810/orquestador/verifica_prismas.out
~~~

Huellas SHA-256 de las versiones iniciales, textos corregidos, programas, salidas y antecedentes locales

~~~text
a429b3fde86c5974a3ad706e6cede19ee2b8a6aecfdfe904143e9629302b2917  review/versions/giros_equilibrados-input.md
e450eeff9f73b59c2e67de1566b52a527b01a4276212e9f1ae73f0d0278abc91  review/versions/prismas-input.md
d320ce7d33e05a830c0577d471b1a76f69d510d4679df33da2a7c5bc299077e3  team/810/obstruccion/giros_equilibrados.md
2547a0b40147d054489c5bb75b95afe3aa1c3558c340ab19efe21daa316e6c5d  team/810/obstruccion/verifica_giros_equilibrados.py
52f4f279835788589e384f51cfd43aed8573a282478a4882a69f634b1a41bc8a  team/810/obstruccion/verificacion_giros_equilibrados.txt
8a74dbd8171678f0036ada7b9d6695fefa95c59dbd3b14f6d4deabb77f65c5c3  team/810/orquestador/prismas.md
86f6340eb02fd6842876a01bebaed55387dab34f60cfb7062fb8cd3c298762c6  team/810/orquestador/verifica_prismas.out
75445f87441988cb82160f4ae06a6be4b458ae22468b9871b6bbaab4f86fab34  team/810/orquestador/verifica_prismas.py
8652c9f0333ec48cf3d028af1787642ac5ec941475f159c8282042a274e26f75  notes/probe-matchings.md
3680216b6d62c35c6f7e2fd5965b36078d5172b0e023a5a3f952231f7f56e79f  notes/block-coupling.md
3afb5943696eb6656a3c7141cc34c9367819158bc8639f8351a520320a6188f1  notes/unbalanced-octahedra.md
59f281e9a6028d8e16f2b4d251440c1383527f7e711cb59951593255ae12ceea  notes/octahedra.md
d7b6ca4a4b562d2430438bb8d120e3c420f3217a0c27081dd858266d35474e4f  review/unbalanced.md
cbbf490c1a0e6d22a118f164aeb9d5f2ec52e5ab80f979b7f1d6e1e43e29de9e  review/octahedra.md
16b2f30e652b49c5905e7206f616c447c733e1807d7c24ff222242ddb4291f33  review/turns-check.py
4e83f04f9588c3e94da5ea70df770a0c599d2496b03436bab1eaba5cbf4eccff  outputs/turns-review.txt
~~~

Para las consultas externas registré las siguientes huellas de los textos descargados, sin incorporarlos al repositorio.

| Fuente | SHA-256 |
|---|---|
| Formal Conjectures, archivo 810.lean en la revisión enlazada | 68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f |
| Kang et al., arXiv 2106.13733v3, PDF | 07e7cfde48f29a51369d37b72ee7cd42535eb412c58f43d5faad06862d8a24b5 |
| Conlon y Fox, arXiv 1211.3487v1, PDF | 91b6941f54ef25fc5cb79c5fda959ae33224e422d09dca8e330596fc387a079f |
| Fox, arXiv 1006.1300v2, PDF | 5d125ba2186bc3ea95e7d961b57f82475f5a451e726b10caba7579943edbed9c |
