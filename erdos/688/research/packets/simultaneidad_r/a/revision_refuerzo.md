# Revisión del refuerzo de D a los ciclos de A · B-383

**Dictamen favorable.** El refuerzo permite grupos de $w_*=\lceil n^{.004}\rceil$ caminos con longitud hasta ocho y por tanto ciclos de hasta dieciséis sitios. En las escalas $D\ge n^{.0145}$ la longitud baja a seis y el ciclo a doce sitios. Este alcance depende de los grados de las visitas cubiertas y deja un resto $o(V)$ global. No exige error relativo pequeño en una escala individual de masa $o(V)$.

## 1. Grafo y retirada de grupos

En $D\le d(x)<2D$ la desigualdad (A1) permite elegir $t=\lceil D/h\rceil$ columnas distintas a través de cada sitio retenido. Cada visita genera $t$ aristas. La etiqueta de un extremo sigue siendo el primo, con multiplicidad $\ll n^{.0145}$ entre los vértices de una fila. En particular una columna $q$ puede recibir **varias** aristas de un sitio. Con todo, un par de etiquetas $p,q$ se usa a lo sumo una vez en esa fila, pues $pqr>n$ y en el único sitio posible hay una sola arista para esa pareja. Así, cada vértice tiene vecinos de etiquetas distintas.

Al borrar un grupo se retiran todas las aristas de las visitas usadas, incluidas las opciones no empleadas. Esto conserva la identidad entre el número de aristas y $t$ veces el número de visitas residuales. Si quedara una fracción positiva de $V$ en una subsucesión, sumando $N=n/r$ en $r$ y contando las $O(\log n)$ escalas habría una fila y una escala con $\gg Nt/\log n$ aristas.

Dentro de cada bloque, un residuo listado en $q$ determina a lo sumo una posición, ya que el bloque tiene longitud $\le J<q$ y $pr$ es invertible módulo $q$. Por posición hay $\le t$ opciones, de modo que el grado dirigido de salida es $\le Lt$ con $L=\log^3 n$. La poda de entradas superiores a $Lt\log n$ elimina a lo sumo una fracción $1/\log n$ de las aristas. Tras ella el grado simétrico de conflicto es $O(t\log^4 n)$.

## 2. Cuentas de caminos

Las dos podas de grado mínimo cuestan en total $O(Nt/\log^5 n)$ aristas pues los tamaños de las partes son $O(n^{.3825})$ y $O(n^{.493})$. En una prolongación de un camino limpio y compatible se excluyen a lo sumo un vecino por etiqueta usada, $2D$ por sitio usado y $O(t\log^4 n)$ por los conflictos locales. Como $D\le ht$ y $h=O(\log n)$, el coste es despreciable incluso frente al grado menor $n^{.0095}t/\log^5 n$.

Para el recuento en sentido opuesto tomo dos vértices fijos. En ausencia de grupo, una familia maximal de caminos compatibles entre sí da menos de $w_*$ referencias. En un candidato ya limpio las etiquetas de sus extremos nunca aparecen en su interior. Si no comparte etiqueta interna con la referencia, solo puede aparecer un conflicto de lista entre caminos en algún extremo común de tipo $p$. Por tanto bastan los siguientes costes por referencia, con factores dependientes de la longitud $l$.

* En posición interna $i$, una etiqueta fijada cuesta $O(n^{.0145} F_iF_{l-i})$.
* Para una arista interna $j$, una marca fijada cuesta $O(DtF_{j-1}F_{l-j})$, porque el sitio incide en menos de $2Dt$ aristas.
* En las aristas extremas, una marca o una incompatibilidad cuestan $O(D\log^4 n\,F_{l-1})$. Aquí sí importa la poda previa del grado de entrada.

Con $Z=w_*\max(D,n^{.0145})\log^4 n$ se tiene $w_*Dt\le Z^2$ ya que $t\le D$ para $D$ entero positivo. Esto da $F_l\ll_l Z^{l-1}$ por inducción desde $F_1\le1$. Los tramos separados en la inducción siguen siendo limpios y compatibles. Solo se olvidan restricciones cruzadas al obtener la cota superior.

## 3. Márgenes y conclusión

Desde una raíz izquierda y para $l$ par la cota inferior es
$$
 \gg n^{.1295l/2} t^l/(\log n)^{5l}.
$$
La superior es $O_l(n^{.3825} Z^{l-1})$. Rehice los cálculos en diezmilésimas del exponente.

* Si $D<n^{.0145}$, tomar $l=8$ y $t\ge1$ deja $5180-3825-7(145+40)=60$ unidades.
* Si $D\ge n^{.0145}$, tomar $l=6$ deja $3885-3825-5\cdot40+145=5$ unidades, pues $t^6/D^5\ge D/h^6$.

Las potencias de logaritmos se absorben en ambos casos. Se contradice que quede una fracción positiva sin grupos. Si $d(x)\ge2n^{.0145}$, su escala pertenece forzosamente al segundo caso. Dentro del grupo los ciclos tienen las mismas propiedades de A, §4, pues los sitios y las etiquetas internas son distintos y solo se usa una opción de cada visita. Emparejar los caminos pierde como máximo una fracción $1/w_*$ y usa a lo sumo dieciséis visitas por ciclo. La independencia formal de las $w_*-1$ relaciones en un grupo sigue por la etiqueta interna exclusiva de cada camino. La existencia de los grupos bajo el fallo del criterio permanece como condición necesaria, sin demostrar la cota positiva de (D4).

## 4. Versiones y alcance

He cotejado el [refuerzo de D](../d/refuerzo.md), SHA-256 `39fe3c46d527179919ac2f4ff88f6b0a8a98ca4c4bf4113be0839c10c1c4610e`, contra [A hasta (A1)](informe.md), SHA-256 `cf3ad4dad1335133d6ebdc7cf1400bf986b66ae5ad6c3c5085f7e103909d8b10`. La revisión de D aquí empieza en (A1), que es una premisa de mi propio trabajo. Recalculé los márgenes con enteros en Python y obtuve $60,5$ en las unidades del §3. Prueba escrita, sin comprobación adicional de Lean.

El [control de D](../d/control_refuerzo.py), SHA-256 `e57e68dcc37d96473f44c337cba13975586d90b1b7c52d4b89206e07b1d3065c`, da `CONTROL_OK` y código 0 con `python3 -B` y añadiendo `-O`. Examina 541 exponentes y 20 conflictos dirigidos. Con `--self-test` deja opciones de visitas retiradas y detecta `VIOLATION` con código 10 en ambos modos. Los márgenes continuos se justifican en el §3, sin depender de la malla del control.
