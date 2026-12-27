# Caminos paralelos en ventanas polilogarítmicas

Ronda 7. Refuerzo de [ciclos](ciclos.md). La idea es extraer un grafo de ventanas con expansión y grado mínimo, y condicionar el paseo perezoso a unos extremos fijos entre los que ya se ha mezclado. Esto permite evitar interferencias entre caminos elegidos sucesivamente, incluso con un grado de centro que tiende a infinito arbitrariamente despacio.

## 1. Resultado

En las mismas hipótesis y con todas las conclusiones de ciclos §1, para todo $A>0$ podemos tomar, con $L=\log n$,
$$
 \boxed{K=\lceil L^{A+11}\rceil,\quad h=\lceil C L^3\rceil,\quad m=\lceil L^A\rceil.}\tag{1}
$$
La constante $C$ se escoge suficientemente grande. Los $m$ caminos se obtienen todos de un mismo largo efectivo $2\le j\le h$. En consecuencia el ciclo con etiquetas distintas tiene coeficientes enteros no nulos de módulo menor que $K$ y todos sus centros están dentro de un intervalo de longitud $O(h K n^{2v})$.

## 2. Poda y extracción de un grafo con expansión

Conservamos la escala y la poda bipartita de ciclos §2. El argumento se aplica sin cambio con (1), pues $K=o(n^{1-2v})$. En detalle, hay centros $H$ de un mismo intervalo de grados $[T,2T)$, $T\to\infty$, con concordancia, y $W=\sum_H\binom{d(x)}2=\alpha n$ con $\alpha\gg 1/L$. Hay $O(n/K)$ ventanas y $|H|\ll W/T^2$. Eliminar sucesivamente ventanas con menos de $c\alpha K$ incidencias y centros con menos de $cT^2$ incidencias cuesta menos de $W/2$ aristas si $c$ es una constante suficientemente pequeña.

Sobre las ventanas supervivientes formamos un grafo simple $G$. Dos ventanas se unen si tienen un contacto común superviviente y sus parejas de base son disjuntas en primos. Este contacto es único porque tres primos tienen producto mayor que $n$. De cada ventana y cada uno de sus contactos supervivientes salen al menos $cT^2-4T$ aristas, pues como máximo $4T$ parejas en el contacto usan uno de los dos primos de la ventana. Así, con $d_0$ el grado en $G$,
$$
 c'\alpha KT^2\le d_0(w)\le 2KT^2.\tag{2}
$$

Hay un subgrafo inducido no vacío $G'$ con grados $d'(w)\ge d_0(w)/8$ y conductancia al menos $\phi=c_0/L$ para una constante absoluta $c_0>0$. La conductancia es el mínimo cociente entre aristas de corte y menor volumen de los dos lados, con volumen definido por la suma de grados internos al grafo en que se hace el corte.

Para probarlo se parte de $G$ y se aplica recursivamente lo siguiente en cada parte. Si hay un vértice de grado menor que $d_0(w)/8$ se elimina. Si queda un corte de conductancia menor que $\phi$ se divide la parte por ese corte y se continúa en ambos hijos. Las eliminaciones individuales destruyen como máximo $\sum d_0/8=|E(G)|/4$ aristas en total. Cada corte destruye a lo sumo $\phi$ veces el volumen **original** del hijo de menor volumen original, pues los grados internos nunca exceden los originales. Se carga esa cantidad a los vértices de ese hijo con pesos $d_0$. Cada vértice recibe carga a lo sumo $\log_2(2|E(G)|)+1$ veces por reducción a la mitad. Como $|V(G)|=O(n)$, los cortes destruyen menos de $|E(G)|/2$ aristas tomando $c_0$ pequeño. Queda una parte con aristas, que sirve como $G'$.

## 3. Mezcla y puentes

Sea $P$ el paseo que se queda en el vértice con probabilidad $1/2$ y en otro caso escoge un vecino uniforme de $G'$. Es reversible respecto de $\pi(w)=d'(w)/(2|E(G')|)$. La conductancia del paseo vale al menos $\phi/2$. Se tiene
$$
 \left|\frac{P^t(a,b)}{\pi(b)}-1\right|
 \le \frac{(1-\phi^2/8)^t}{\sqrt{\pi(a)\pi(b)}}.
$$
Para recordar la prueba, la forma de Dirichlet es $\mathcal E(f)=\frac12\sum_{a,b}\pi(a)P(a,b)(f(a)-f(b))^2$. Para $g\ge0$ soportada en masa a lo sumo $1/2$, integrar los cortes $\{g^2>t\}$ da
$$
 (\phi/2)\|g\|_{2,\pi}^2
 \le\tfrac12\sum_{a,b}\pi(a)P(a,b)|g(a)^2-g(b)^2|
 \le\sqrt{2\mathcal E(g)}\,\|g\|_{2,\pi}
$$
por Cauchy. Al separar las partes positiva y negativa respecto de una mediana de $f$, sus energías suman a lo sumo $\mathcal E(f)$ y sus cuadrados suman al menos la varianza. Así la brecha es $\ge\phi^2/8$. El operador tiene espectro no negativo por la pereza, y se aplica la contracción a los indicadores normalizados de $a,b$ centrados.

Como $\min\pi\gg n^{-2}$, aumentando $C$ en (1) se tiene $P^t(a,b)/\pi(b)\in[1/2,3/2]$ para todo $t\ge\lfloor h/2\rfloor$. Condicionemos ahora el paseo de largo $h$ desde $a$ a acabar en $b$. La ley de un prefijo de largo $i\le\lceil h/2\rceil$ está dominada por tres veces la del paseo ordinario desde $a$, porque su cociente es $P^{h-i}(w,b)/P^h(a,b)$ en el vértice final $w$ del prefijo. Invirtiendo el tiempo se obtiene exactamente la ley de puente de $b$ a $a$ por reversibilidad. Así cualquier paso se puede examinar desde el extremo más próximo con la misma dominación.

## 4. Validez individual y selección de extremos

Al leer el paseo se omiten las estancias. Cada paso efectivo añade un contacto y una nueva pareja de primos. En el paseo sin condicionar se tienen dos cotas uniformes para la elección desde cualquier ventana.

* La probabilidad de usar como contacto un punto fijado, o un punto donde acierta un primo fijado **ajeno** a los dos de esa ventana, es $O(1/(\alpha K))$. Hay a lo sumo un punto en ambos casos y a lo sumo $2T^2$ posibles vecinos en él.
* La probabilidad de entrar en una pareja que contenga un primo fijado es $O(1/(\alpha KT))$. Es cero si el primo pertenece a la ventana actual. En otro caso el punto es único y hay a lo sumo $2T$ parejas que lo contienen.

Se ha usado (2) y la cota inferior conservada en $G'$. Dada una historia válida, la primera cota impide repetir contactos o incluir en el nuevo contacto etiquetas pasadas ajenas a las dos actuales, con coste $O(h/(\alpha K))$. La segunda impide que una nueva etiqueta esté entre las anteriores o acierte en algún contacto pasado, con el mismo coste porque hay $O(hT)$ etiquetas en esos contactos. La disjunción respecto a la pareja actual se garantiza por el grafo. En total la probabilidad de alguna infracción es $O(h^2/(\alpha K))=o(1)$. La de menos de dos pasos efectivos es $(h+1)2^{-h}$. Fijando cualquier origen $a$ y promediando sobre los destinos, hay un $b$ para el cual el puente tiene probabilidad al menos $1/2$ de ser válido con dos o más pasos efectivos. En particular las etiquetas de $a,b$ son disjuntas.

## 5. Elegir muchos caminos con los mismos extremos

Guardamos $a,b$ y exigimos sucesivamente a cada nuevo puente ser compatible con los caminos ya elegidos. Si hay $s$ caminos, los contactos pasados forman un conjunto $X$ de tamaño $\le sh$, todos los primos de $S$ que aciertan en alguno de ellos forman $U$ de tamaño $\le2shT$, y los primos de parejas interiores elegidas forman $V$ de tamaño $\le2sh$. Se prohíben tres fenómenos en el candidato individualmente válido.

1. Un contacto pertenece a $X$. Para cada paso temporal, examinado desde el extremo cercano, la cota es $O(sh/(\alpha K))$ por §3 y la primera cota de §4.
2. Una pareja interior recibe una etiqueta de $U$. Para cada tiempo **de ocupación** de una ventana distinta de $a,b$ usamos la ley de prefijo desde el extremo cercano y consideramos la última entrada efectiva antes de ocuparla. Para precisar el recuento sin coste adicional de un factor $h$, en el paseo ordinario la probabilidad de estar en una ventana distinta del extremo de partida que contenga una etiqueta de $U$ en el tiempo $i$ es
$$
 \ll \sum_{k=1}^i 2^{-(i-k)}\frac{|U|}{\alpha KT}
 \ll\frac{sh}{\alpha K}.
$$
En efecto tras la entrada del paso $k$ deben producirse solo estancias. La dominación de §3 y la suma sobre los tiempos bastan. Una pareja interior de un camino válido es distinta de ambos extremos.
3. Un nuevo contacto recibe una etiqueta de $V$. Si la etiqueta está en la ventana de salida en la orientación examinada, esa ventana es interior, pues $V$ no contiene etiquetas de $a,b$. Esto ya cae en el punto 2 porque $V\subseteq U$. En otro caso se usa la primera cota de §4 desde el extremo cercano.

Estos tres fenómenos cubren todos los choques entre caminos individualmente válidos, pues las etiquetas extremas son comunes y ya están controladas en cada camino. La probabilidad total de choque en candidatos válidos es $O(sh^2/(\alpha K))$. Hasta $s=mh$ esta cota es
$$
 O(m h^3 L/K)=O(L^{-1})=o(1)
$$
por (1). Siempre queda probabilidad positiva de una elección válida adicional. Obtenemos $mh$ caminos compatibles y por palomar al menos $m$ con igual número $j$ de pasos efectivos.

Todos los contactos de cada pareja elegida pertenecen a la ventana de esa pareja, incluidas las extremas compartidas. Recorrer dos caminos en sentidos opuestos da la identidad de ciclos §1. El diámetro se acota sumando a lo sumo $2h+1$ desplazamientos de tamaño $\le K n^{2v}$. Esto demuestra el resultado.

## 6. Revisión de ciclos

La demostración original de [ciclos](ciclos.md) también es correcta. Verifiqué la poda con el presupuesto de §2, las dos alternativas de prolongación según $T$ y los tres conflictos de la colección maximal. Para el segundo conflicto, contar $O(mhT)$ primos y solo $O(T)$ elecciones de la pareja que contiene el primo fijado preserva el factor $T^2$. La orientación desde el extremo más próximo siempre deja $j-i\ge\lfloor j/2\rfloor$, incluso con $j$ impar. La inducción usa $T^2/B=1/(2K)$ y compensa exactamente la posible pérdida de una unidad en la parte entera de $\log_2(j-i)$. La cuenta de las ventanas extremas admite el factor $(n/K)^2$ y conduce al logaritmo superior indicado en §5 de esa nota. El presente argumento sustituye la multiplicidad recursiva por mezcla para obtener (1). Ninguna de las dos pruebas excluye todavía las configuraciones aritméticas construidas.

## 7. Extremos prescritos y subdivisiones simultáneas de grafos

Esta variante permite imponer de antemano todos los extremos dentro de una misma parte expansora, además de fijar la longitud exacta. Para $m=\lceil L^A\rceil$, $h=\lceil C L^3\rceil$, basta ahora $K=\lceil L^{A+8}\rceil$. Hay un conjunto de ventanas $\mathcal V$ con la siguiente propiedad.

* En $\mathcal V$ se pueden elegir al menos $2m$ ventanas de parejas mutuamente disjuntas en primos.
* Dados cualesquiera vértices en $\mathcal V$ con esa disjunción y cualquier multigrafo sin bucles sobre ellos, sin aislados y con a lo sumo $m$ aristas, cada arista se puede sustituir por un camino de largo exactamente $h$ con los extremos dados. Las parejas interiores de todas las rutas y las parejas extremas distintas son mutuamente disjuntas en primos. Todos los contactos son distintos y entre las etiquetas seleccionadas reciben exactamente las cuatro prescritas por la ruta. Se mantienen los requisitos de grado, concordancia y ventana de ciclos.
* En cada ruta y paso se puede además prohibir cualquier lista de $mh$ puntos como contacto, $mh$ primos como etiquetas adicionales en ese contacto y $mhT$ primos como integrantes de la nueva pareja interior. Las listas de etiquetas adicionales deben evitar las etiquetas de los dos extremos de esa ruta. Las listas pueden elegirse conociendo las rutas completas construidas anteriormente. Si se prohíben etiquetas en la pareja interior se puede fijar una lista distinta en cada índice interior.

Así se obtiene, por ejemplo, una subdivisión simultánea del grafo completo de cualquier orden polilogarítmico prefijado, ajustando $A$. En cada componente conexa todas las posiciones están a distancia mutua $O(mh K n^{2v})$ por la propia conectividad.

### 7.1. Evitar la pereza del paseo

Modificamos §2 conservando la misma poda inicial y la definición de $G$. Al extraer la parte con expansión incluimos una operación adicional. Si en una parte quedan en un contacto $x$ menos de $bT^2$ ventanas incidentes, se eliminan definitivamente **en esa parte y sus descendientes** las aristas de ese contacto. Se conserva el resto de las aristas. Al dividir una parte solo se heredan las aristas todavía presentes. Así el subgrafo resultante puede no ser inducido.

El coste es a lo sumo $b T^2$ veces el número de incidencias bipartitas supervivientes originales. En efecto cada incidencia de una ventana y un contacto se cobra a lo sumo una vez, porque la ventana sigue por una sola rama y el contacto ya no se usa en esa rama después de la eliminación. En el grafo inicial cada incidencia aporta $\ge cT^2-4T$ al grado de su ventana. Tomando $b>0$ suficientemente pequeño el coste es menor que $|E(G)|/8$. El resto de la contabilidad no cambia. Conservamos (2) con la pérdida del factor ocho allí señalada, la conductancia $\phi$ y, en cada contacto no retirado que se use, al menos $bT^2$ ventanas con todas las aristas entre parejas disjuntas. Tomamos por $\mathcal V$ sus vértices. Para escoger ventanas de primos disjuntos se parte de cualquier ventana y se eligen vecinos de ella. Cada primo prefijado aparece en $O(T)$ vecinos como máximo, por la unicidad del contacto con ese primo cuando es ajeno. Para elegir $2m$ ventanas el descarte de $O(mT)$ vecinos es despreciable frente a $\gg\alpha KT^2$.

Usamos el paseo simple sin estancias. Sus autovalores son $\ge-O(1/T)$ en la parte extraída. En efecto cada contacto da el grafo completo de $d\ge bT^2$ ventanas salvo un grafo de grado máximo $4T$. Su matriz de adyacencia tiene forma cuadrática $\ge-(1+4T)\sum_{w\text{ incidente}} f(w)^2$, comparada con la suma de grados locales ponderados por $f(w)^2$, que es $\ge(d-1-4T)\sum_{w\text{ incidente}}f(w)^2$. Sumando y dividiendo por la forma diagonal de grados se obtiene el límite inferior espectral. La cota superior para los autovalores no constantes de §3 sigue valiendo por el mismo argumento de conductancia. Tomando $C$ grande, se consigue la estimación de mezcla de §3 desde $\lfloor h/5\rfloor$ pasos.

### 7.2. Puentes entre dos ventanas cualesquiera con etiquetas disjuntas

Fijemos $a,b\in\mathcal V$ con etiquetas disjuntas. Consideremos el puente de largo $h$ entre ellas. Cada mitad extendida desde su extremo hasta $\lceil3h/4\rceil$ tiene probabilidad $1-O(h^2/(\alpha K))$ de ser válida, por §§3–4 con el nuevo tiempo de mezcla. Los únicos conflictos de validez que pueden faltar son entre el primer tramo de largo $\lfloor h/3\rfloor$ desde $a$ y el primer tramo de igual largo desde $b$. En efecto un par de objetos que no esté contenido junto en ninguna mitad extendida debe quedar antes del primer cuarto y después del último cuarto, respectivamente, con holgura para los redondeos.

La ley conjunta de esos dos tramos está dominada por tres veces la de los dos paseos ordinarios independientes desde $a,b$. Si terminan en $w,z$ tras $t=\lfloor h/3\rfloor$ pasos, el cociente de densidades es
$$
 \frac{P^{h-2t}(w,z)/\pi(z)}{P^h(a,b)/\pi(b)}
$$
por reversibilidad, y se usa la mezcla en el intervalo intermedio.

Para dos paseos ordinarios independientes, en el primero prohibimos que aparezcan las etiquetas de $b$ en las parejas o en los contactos. La probabilidad perdida es $O(h/(\alpha K))$ por §4, pues el origen $a$ carece de esas etiquetas y la primera aparición en un contacto siempre es ajena a la ventana de salida. Fijada la primera trayectoria así restringida, en la segunda evitamos todos sus contactos, todos sus primos elegidos en los nuevos contactos, y todos los primos que aciertan en sus contactos como etiquetas de las nuevas parejas. Las restricciones sobre el extremo $b$ ya se satisfacen. Como en §§4–5 el coste total es $O(h^2/(\alpha K))$. Esto controla también los conflictos cruzados en el puente, cuya probabilidad de invalidez es por tanto $O(h^2/(\alpha K))=o(1)$ uniformemente en $a,b$.

### 7.3. Extensión sucesiva

Al trazar una arista se consideran prohibidas las etiquetas de todos los vértices extremos del multigrafo en las parejas interiores. No se admiten en sus contactos las etiquetas de los demás extremos distintos de $a,b$. Se evita además todo contacto ya usado, toda etiqueta interior previa en los nuevos contactos y toda etiqueta que acierta en algún contacto pasado en las nuevas parejas interiores. Los extremos de la ruta actual no plantean prohibiciones retroactivas, porque todas sus etiquetas quedaron reservadas desde el principio. Estas restricciones, sumadas a las listas externas del enunciado, cuestan por paso $O(mh/(\alpha K))$ en probabilidad. En detalle, la aparición de una etiqueta prohibida en una ventana interior se examina mediante el último paso de entrada desde el extremo más cercano. Para un contacto con una etiqueta prohibida, si la ventana de salida ya la tiene y es interior, se cuenta esa ocupación interior con la misma cota, añadiendo también las listas de etiquetas prohibidas de los dos contactos adyacentes a cada lista de ventana interior. Si la ventana de salida es un extremo, sus etiquetas no están prohibidas en ese contacto. En los demás casos se usa la primera cota de §4. La dominación de prefijos es válida desde ambos extremos.

El descarte total es $O(mh^2/(\alpha K))=O(1/L)$. Por §7.2 siempre queda una ruta admisible. Repitiendo a lo sumo $m$ veces resulta toda la subdivisión prescrita. Esta variante da una propiedad de todos los pares permitidos de la misma parte expansora. La conclusión aritmética adicional sigue siendo una colección de identidades simultáneas y no una contradicción.

## 8. Máscaras de coeficientes elegidas por pareja

En §7 podemos sustituir los $K$ índices consecutivos de cada ventana por un conjunto arbitrario prefijado $J_e$ de $K$ enteros, diferente para cada pareja $e=\{p,q\}$, de diámetro a lo sumo la longitud $N_e$ de su clase común. Se permite elegirlos después de examinar los centros. La conclusión sobre los desplazamientos pasa a ser
$$
 y-x=k_e pq,\qquad k_e\in(J_e-J_e)\setminus\{0\}
$$
y **todos** los contactos de cada pareja tienen índices en una sola traslación de $J_e$. En la cota de diámetro se reemplaza $K$ por $1+\max_e\operatorname{diam}J_e$. Si las máscaras son polinomiales de grado fijo en $L$, el control físico sigue siendo polilogarítmico multiplicado por $n^{2v}$.

Tras normalizar $\min J_e=0$, entre las traslaciones $z+J_e$ que cortan $[1,N_e]$ hay a lo sumo $2N_e$ valores de $z$ y cada índice pertenece exactamente a $K$ traslaciones. Tomamos $\lceil 2N_e/K\rceil$ valores con reemplazo uniformemente en el intervalo entero $[1-\max J_e,N_e]$. Cada índice tiene probabilidad al menos $1-e^{-1}$ de quedar cubierto. Asignamos cada índice cubierto a una única traslación que lo contiene y desechamos los demás. Existe una elección con al menos $(1-e^{-1})W$ incidencias de la escala original, y el número total de ventanas sigue siendo $O(n/K)$ porque $N_e\gg K$. Se repite la poda de §2 reduciendo su constante. La unicidad de la ventana asignada a un índice y la unicidad de un contacto con un primo ajeno son las únicas propiedades necesarias en el resto de la prueba.

Por ejemplo se puede exigir $J_e=\{j^a:1\le j\le K\}$ con $a$ entero positivo distinto para cada pareja en un rango acotado, o que todos los coeficientes de $e$ sean múltiplos de un entero prescrito $d_e\le N_e/(K-1)$ usando una progresión. Otra posibilidad es seleccionar índices $i$ donde $i p q$ tenga una fase casi constante para una frecuencia real dada. Dividiendo el círculo en $\lfloor N_e/K\rfloor$ partes, alguna contiene al menos $K$ fases. Así los desplazamientos de cada pareja tienen distancia a cero en esa frecuencia a lo sumo $1/\lfloor N_e/K\rfloor$. La selección de la parte expansora puede cambiar al variar las máscaras y no se exige que todas estas variantes usen unos mismos extremos.
