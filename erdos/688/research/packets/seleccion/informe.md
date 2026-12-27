# C-15 · Del certificado al recubrimiento

Codex, selección, 26 de diciembre de 2026. **Dictamen favorable condicionado** a la transferencia en norma uno de las líneas 113–115 de `concentracion/ronda3/innovacion.md`. Bastan los grados agregados. Preciso dos puntos de las líneas 117–121. La cota explícita de fluctuación se refiere a la esperanza condicional real, a la que todavía se añade el error de transferencia. La pérdida de masa de mixtas se debe presupuestar con factor tres. Ambas precisiones conservan el umbral.

## Entradas y cuantificadores

Para cada $0<κ<1$ fijo, $L=\log n$, $y=n^{1/ρ^{-1}(κ/L)}$, $b=\lceil n/2\rceil$, pongo $N=n/L$, $J=(n/4,n/2]$, $U=(n/2,n]$. Se tiene $y=n^{o(1)}$ al tender la inversa a infinito. Tomo los siguientes datos.

* En intervalos fijos $nI$ de distancias positivas hasta $n/2$ hay $(κ|I|+o(1))N$ enteros $y$-lisos, incluido el caso de extremo inferior cero. En los intervalos fijos de $J,U$ hay $(|I|+o(1))N$ primos. Basta el recuento liso total de parejas §2. No necesito extender (9) de margen, escrito allí para un intervalo y un valor de $κ$ particulares.
* Para cualquier elección **fija** de las densidades rectangulares admisibles descritas abajo, antes de elegir $A$, los grados ponderados $g_v$ satisfacen
  $$\sum_v |g_v-t_v|=o(nN),\qquad t_v=nD_v(v/n)/c_v.$$
  Aquí $v/n$ usa la distancia positiva o el primo del vértice, $D_v$ suma todas las marginales de ese mismo recurso, $c_v=κs/6$ por signo en un tipo liso de $s$ residuos, y $c_v=1$ para cada papel primo. Se incluyen clase de $J$, cada extremo con su signo y clase de $U$ por separado. Basta esta entrada para la familia finita elegida una vez para cada margen. No se requiere uniformidad al refinar la malla, variar $κ$ o escoger $A$. Las masas de las dos familias de aristas se deducen sumando sobre clases primas, como se detalla abajo.
* Uso el teorema de coloración de Pippenger–Spencer en la forma citada en parejas §6. Para uniformidad fija, grado regular $R\to\infty$, número de vértices tendente a infinito y codegrado máximo $o(R)$, basta una coloración propia de aristas con a lo sumo $(1+o(1))R$ colores. Es la especialización regular del enunciado con grados casi iguales.

No reviso la demostración analítica de la transferencia. La conclusión es para todo entero suficientemente grande, con umbral que puede depender de $κ$.

## Obligaciones y signos

El centro está cubierto por algún primo de $(y,n/4]$, por ejemplo en $(n/8,n/4]$ para $n$ grande. A distancia positiva $m\le\lfloor n/2\rfloor$, si $m$ no es liso tiene un divisor primo en $(y,n/2]$. Al retirar del centro solo $A\subset J$ (entendiendo siempre primos), un divisor retirado fuerza $m$ igual a él por $2p>n/2$. Basta la lista de los lisos y $A$, cada uno con ambos signos. Son conjuntos disjuntos. Si $n$ es impar los dos lados miden $\lfloor n/2\rfloor$. Si es par, el izquierdo mide $n/2-1$ y el derecho $n/2$. Se admite el punto cero ficticio en la lista ampliada. El primo $n/4$, de existir, permanece centrado. El posible $n/2$ pertenece a $J$, nunca a $U$.

Una mixta tiene clase de $p$, distancias $h,q=p+dh,u=p-dh$ y signos $σ,σd,-σd$ con $σ,d\in\{-1,1\}$. En efecto
$$σd q=σh+σd p,\qquad -σd u=σh-σd p.$$
La clase es $b+σh$ módulo $p$. El parámetro $d$ determina qué extremo es retirado, mientras $σ$ refleja la triple completa. Se tiene $0<h<p$ por las restricciones de $q,u$, y $q\ne p$. Las tres obligaciones son distintas por paridad y por ser $q>y$ primo frente a $u$ liso. Una libre reúne $b-σx,b+σz$ separados en valor absoluto por $P=x+z\in U$ primo. Se toma su clase común. El primero es de distancia par lisa y el segundo impar liso o retirado.

Cada posición tiene un único vértice, incluso si aparece en varias familias. Un primo en $J$ tiene tres vértices distintos, clase y dos posiciones. Puede prestar su clase y recibir simultáneamente cobertura en ambos extremos. Exigir disjunción entre esos tres papeles desperdiciaría capacidad. Solo la selección del primo es común. Las clases de $U$ son vértices sin signo, igual que las clases de $J$.

## Cálculo continuo e interiorización

Con $κ=1$ como normalización formal, el segmento de peso $v$ tiene masa $v/40$. Una proyección que avanza $k\ne0$ pasos tiene densidad $v/|k|$ respecto de la distancia dividida por $n$. El control adjunto subdivide simultáneamente por todos los cruces enteros en unidades de malla y aplica ambas reflexiones con mitad de masa. En mixtas las formas en $(p,h)$ son $p,h,p+dh,p-dh$. En libres son $x,z,x+z$. Se enumeran las 36 parejas módulo seis para cada fila. Hay exactamente dos admisibles por fila y cada forma tiene distribución uniforme dentro de su tipo. Los residuos se refieren a distancias positivas, con independencia del signo de la posición.

Por celda y residuo individual, la capacidad integrada es $1/240$ por signo liso, $a_i/80$ para cada uno de los tres papeles de $J$ y $1/80$ para la clase de $U$. Esto equivale a densidades por tipo y signo $s/6,a_i,1$ respectivamente. El corte en todos los cruces no cambia la constancia de cada proyección sobre la celda completa al reunir sus partes. El control da
$$a_0=T_0=450719/2540712,\qquad F_0=819637/2540712,\qquad T_0+F_0=1/2.$$
Aquí $a_0$ denota la integral del perfil inicial. Tras multiplicar **tanto** el perfil como las masas por $κ$, $a_*=κa_0$ y $κ\,113819/1270356\le a\le κ$ en las diez celdas. Se asigna cada nodo a la celda de su izquierda, con $J$ abierto por abajo. Para $U$ la capacidad se mantiene en uno.

Fijo $0<δ<(1-κ)/2$. Para obtener masas finales $T,F$ impongo
$$3(κT_0-T)+(κF_0-F)<δ.$$
Basta perder menos de $δ/6$ en mixtas y $δ/2$ en libres. Se recorta un entorno en el parámetro de cada cruce de cada proyección, incluidos los extremos. Hay finitos cruces y masa absolutamente continua en el parámetro. Las porciones compactas restantes tienen distancia proyectada mínima positiva a los nodos. Convoluciono cada porción en sus dos coordenadas normalizadas con una probabilidad continua de soporte en un disco de radio menor que esa distancia dividida por la máxima norma de las formas. Cada porción permanece en las mismas celdas. Para cada proyección y celda se agrupan antes de convolucionar las porciones de una misma fila que allí proyectaban, usando el mismo núcleo. Su marginal recortada está dominada por la densidad constante de la fila en esa celda, extendida por cero. Convolucionar con la probabilidad proyectada conserva la cota y nada entra desde celdas vecinas. La masa total se conserva en esta operación.

Las densidades continuas compactas admiten minorantes por ínfimos en rectángulos semiabiertos de una partición fija, con pérdida integral arbitrariamente pequeña. Se usan los mismos minorantes para las dos orientaciones antes de dividir entre dos. Por positividad de las integrales de sección se preservan las cotas, también en secciones de frontera tomando los minorantes puntuales. Los rectángulos positivos permanecen estrictamente dentro de los rangos de todas las formas. Se evalúan en pares enteros divididos por $n$, sin redondear ninguna forma ni proyectar a la celda más próxima. En particular las aristas con peso positivo evitan el borde ficticio. Las marginales son Riemann integrables por ser secciones de rectángulos mediante formas lineales. Sumando $t_v$ sobre clases de $J$ se obtiene $(T+o(1))nN$ por el recuento de primos y aproximación por escalones fijos. Sobre clases de $U$ se obtiene $(F+o(1))nN$. Cada arista cuenta exactamente una vez en la parte correspondiente.

## Pesos y selección conjunta

Uso el peso de las líneas 45–55 y 113, con $W$ ya dividido por orientaciones, promedio sobre parejas admisibles, factor $36/3^k$ y producto corregido dividido por $L$. El factor compensa $1/36$ y $3^k$ del modelo local. En mixtas para $\ell\ge5$ hay dos razones excepcionales distintas, cada una de masa $1/\ell$ tras la corrección, y las otras $\ell-3$ tienen masa individual $(\ell-2)/(\ell(\ell-3))$. En libres con retirado hay una de masa $1/\ell$ y las otras $\ell-2$ tienen cada una $(\ell-1)/(\ell(\ell-2))$. En ambos casos la suma es uno. Los multiplicadores ordinarios son $1+2/(\ell(\ell-3))$ y $1+1/(\ell(\ell-2))$. Los factores adicionales de divisibilidad están entre cero y uno. De aquí y de la convergencia de la suma de cuadrados inversos se obtiene un producto acotado. Como hay a lo sumo cuatro pesos individuales de tamaño $O_κ(L)$, cada peso $w_e$ es no negativo y $O(L^3)$, también tras reunir apariciones del mismo conjunto de vértices. Hay un número fijo de descripciones posibles por arista y todas las que coinciden usan los mismos recursos y beneficio. Esta cota de tamaño no usa uniformidad de grados.

Para cada primo $j$ de $J$ elijo una única variable independiente $X_j$ Bernoulli de media $a_j=a(j/n)$. Si $R_e$ es el conjunto de primos de $J$ usados por una arista, pongo
$$w'_e=w_e\prod_{j\in R_e} X_j/a_j.$$
En mixtas son dos distintos, en libres con retirado uno y en las demás ninguno. El mínimo positivo fijo de $a$ conserva $w'_e=O(L^3)$. Para un vértice de $j$ pongo $Y_v=X_j,\ α_v=a_j$ y para los demás $Y_v=α_v=1$. Escribo $g'_v$ para el grado nuevo, cero si está ausente. Entonces
$$\mathbb E(g'_v\mid Y_v=1)=g_v/α_v,\qquad
\tau_v=Y_v t_v/α_v\le n.$$
La primera igualdad usa linealidad y la independencia entre primos distintos dentro de cada arista. La desigualdad es la capacidad por papel. Los errores iniciales contribuyen en esperanza exactamente $\sum_v|g_v-t_v|$ al comparar $Y_v g_v/α_v$ con $\tau_v$.

Fijado un vértice, cada papel fija una forma y quedan $O(n)$ pares enteros en la caja. Toda pareja de formas distintas de una fila tiene determinante de módulo uno o dos. Tras condicionar al primo propio cuando procede, compartir otro indicador requiere fijar una segunda forma en la otra arista, con un número acotado de papeles posibles. Esa forma no puede coincidir con la primera, pues los primos de $R_e$ son distintos y se ha quitado el propio. Cada término tiene así $O(1)$ vecinos con posible covarianza no nula. Los demás dependen de indicadores disjuntos o son constantes. La varianza condicional es $O(nL^6)$, por lo que
$$\mathbb E\sum_v |g'_v-\tau_v|\le O(N\sqrt n L^3)+\sum_v|g_v-t_v|=o(nN).$$
Se suman $O(N)$ vértices antes de añadir privados. No se deduce la cota explícita del primer sumando para el error entero.

Por el recuento primo, $\mathbb E|A|=(a_*+o(1))N$ y su varianza es $O(N)$. La suma de $\tau_v$ sobre clases de $J$ tiene esperanza igual a la suma de $t_v$ allí y varianza $O(Nn^2)$ por independencia entre primos y cota $n$. En $U$ la suma es determinista. Markov y Chebyshev dan simultáneamente una selección con $|A|=(a_*+o(1))N$, error total $o(nN)$ y masas ponderadas $(T+o(1))nN,(F+o(1))nN$. Por ejemplo se puede exigir para cada error absoluto normalizado un umbral igual a la raíz de su esperanza más $1/N$. En particular $\sum_v(g'_v-n)_+=o(nN)$. No se pide independencia entre los tres papeles de un primo ni entre grados vecinos.

## Muestreo, regularización y coloración

Fijada esa selección, elijo por separado cada arista simple con probabilidad $w'_e/(CL^3)$, con $C$ fijo suficientemente grande. Es una nueva aleatorización independiente entre aristas, condicional a la selección ya fijada. Pongo $D=n/(CL^3)$ y $R=\lceil D\rceil$. Con $d_v$ grado realizado y $μ_v=g'_v/(CL^3)$,
$$\sum_v(μ_v-D)_+=o(DN),\qquad
\mathbb E\sum_v|d_v-μ_v|\le\sum_v\sqrt{μ_v}=O(N\sqrt D)=o(DN).$$
En efecto $\sum μ_v=O(DN)$ por las masas y rango a lo sumo cuatro, y se aplica Cauchy. Existe una realización con error total $o(DN)$. Tres veces la suma de grados de clase de $A$ más la de clases de $U$ da beneficio $(3T+F+o(1))DN$. Mientras algún grado exceda $R$, elimino una arista incidente. La suma entera de excesos sobre $R$ decrece al menos uno y empieza en $o(DN)$. Se pierden a lo sumo tres unidades por eliminación.

Solo ahora doy a cada libre un vértice privado nuevo, único de esa arista, de grado uno. Queda un hipergrafo simple 4-uniforme de grado máximo a lo sumo $R$. Un par que incluye un privado tiene codegrado a lo sumo uno. Los otros pares distintos fijan dos formas diferentes en cada posible asignación de papeles compatible y por tanto a lo sumo una solución por asignación, incluso con determinante dos. Las asignaciones son finitas independientes de $n$. El número de privados puede superar $O(N)$ y por eso se introducen después del muestreo.

Como en octavo §5, elijo un primo $B>\max(3,R)$ y hago $4B$ copias disjuntas indexadas por $(j,s)$, $0\le j\le3$, $s\in\mathbb F_B$. Para **cada** vértice $v$, incluidos privados y aislados, de déficit $h_v=R-\deg v$, añado para $0\le r<h_v$ y todo $s$ la arista
$$\{(v,j,s+jr):0\le j\le3\}.$$
Cada copia recibe una arista por pendiente admitida al resolver para $s$. Dos copias de un mismo vértice con índices $j$ distintos fijan pendiente e intercepto, porque las diferencias de índices son invertibles y $h_v<B$. Con igual índice no coexisten en una nueva arista. Ninguna vieja arista usa dos copias del mismo vértice. No hay repeticiones y el codegrado queda acotado por el máximo entre el anterior y uno.

Así se cumplen las hipótesis de Pippenger–Spencer, con grado exactamente $R\to\infty$, codegrado $O(1)=o(R)$ y tamaño creciente. Para cada tolerancia de coloración fija se aplica el teorema a partir de cierto $n$, lo que da a lo sumo $(1+o(1))R$ colores. En una copia fija cuento solo las aristas originales, omitiendo las añadidas en la regularización. Al promediar su beneficio entre todos los colores existe un emparejamiento con
$$3M+H\ge(3T+F-o(1))N,$$
donde $M,H$ son sus cantidades de mixtas y libres. Se usó $R/D\to1$. Quitar los privados conserva la disjunción. No se reclaman máximos separados para ambas cantidades.

## Coste y alcance

La lista ampliada tiene tamaño $Q=(κ+2a_*+o(1))N$. Se descuentan $3M+2H$ obligaciones distintas, pagando $H$ primos de $U$. Los restantes $Q-3M-2H$ puntos de la lista pueden recibir un primo distinto sin usar cada uno, aun si alguno ya quedó cubierto accidentalmente. Por tanto basta disponer de
$$H+(Q-3M-2H)=Q-3M-H
\le (κ+2a_*-3T-F+o(1))N
\le (κ/2+δ+o(1))N.$$
La última desigualdad usa $a_*=κT_0$ y $T_0+F_0=1/2$. La oferta $(1/2+o(1))N$ supera este entero para todo $n$ suficientemente grande por el margen fijo. Se pueden devolver al centro los primos de $A$ sin arista de clase y asignar cualquier clase a los libres sobrantes. Haber cargado ambos extremos por **todo** $A$ ya pagó el coste de retirar las clases. El eventual punto ficticio se descarta sin coste adicional.

En consecuencia, bajo la entrada en norma uno se cubre $[1,n]$ con las clases centradas prescritas hasta $n/4$, y se obtiene $ε_n\ge1/ρ^{-1}(κ/\log n)$ en ese régimen. No hay aquí afirmación para $κ=1$, estimación analítica propia, verificación Lean, revisión entre familias ni decisión del problema original.

## Reproducción local

Desde `research/packets/seleccion/`, `python3 verificar.py` lee la copia datos.json del certificado original de innovacion.json por ruta relativa al script sin importar el verificador previo. Agrega masas racionales de los 242 tramos simultáneos de las 37 mixtas y 47 libres, con las 10 filas de perfil. Comprueba rangos, pendientes, determinantes, identidades de signo, residuos y las 306 cargas positivas individuales, 274 saturadas. Las cargas ausentes valen cero. Recorre además todos los déficits de cero a $B-1$ para $B=5,7,11$ y comprueba grados y codegrados de la regularización de un vértice. Solo las decisiones exactas determinan el resultado. Los decimales finales muestran $a_*,T,F$ en la normalización inicial, coste, mínimo del perfil y holgura mínima.

* `python3 verificar.py --self-test` reduce a la mitad la primera capacidad de selección en memoria. Dio `VIOLATION: capacidad ('J', 0, 1, 10), uso 1/80 > 1/160` y código 10.
* `python3 verificar.py` dio `CONTROL_OK` y código 0. La ejecución limitada de `packet_gate.py run` pasó en menos de un segundo con límite de 2 GB. El recibo local documenta esa ejecución.

El control finito certifica la aritmética de estas filas y prueba ejemplos de la regularización. El paso al límite depende del argumento escrito y de las entradas declaradas.
