# Cuánto de la geometría se conserva al relajar la congruencia exacta

## 1. Resultado

Sean $L=\log n$, $T=\sqrt L$ y $9/25\le c\le1/e-C/T$, con $C$ una constante absoluta suficientemente grande. Escribamos $P=n^{1-c}$. Llamamos activos a los primos de $(n^c,P]$ y finales a los de $(P,n]$. Hay un modelo de conjuntos $A_p\subset[1,n]$ con todas estas propiedades simultáneas, para $n$ suficientemente grande.

1. Cada primo elige una clase verdadera $R_p$ en $[1,n]$. Existe una biyección creciente $R_p\to A_p$ con desplazamientos de módulo a lo sumo
$$
 \begin{cases}
 (1/2-\kappa/T)p & p\le P,\\
 2\lceil L^2\rceil & p>P
 \end{cases}
$$
para cierta constante absoluta $\kappa>0$. En particular los cardinales son de clase verdadera. En **todo** intervalo de enteros $I\subset[1,n]$ se cumple $||A_p\cap I|-|I|/p|\le3$. Para los activos la separación entre aciertos consecutivos está entre $2\kappa p/T$ y $(2-2\kappa/T)p$.
2. Los $A_p$ cubren todas las posiciones con grado máximo $O(T)$. Si $pq\le n$ se tiene $|A_p\cap A_q|=\lfloor n/(pq)\rfloor$ para $p\ne q$. Si $pq>n$ hay cero o un acierto común. Cada triple de etiquetas distintas aparece en a lo sumo una posición.
3. Los primos finales no se encuentran con los activos y su grado máximo conjunto es dos. Todos los encuentros entre finales se realizan sin reutilizar una pareja. El coste en redundancia de la parte activa es $O(n/T)$.

Se trata de una obstrucción a una estrategia de prueba. Los $A_p$ en general **no** son clases de residuos y no aportan una cobertura del problema original. La discrepancia uniforme de intervalos se obtiene porque al variar un extremo de un prefijo se cruza a lo sumo un acierto por el desplazamiento, y una clase verdadera tiene error a lo sumo uno. Este modelo añade geometría a [r6_perfiles](../ronda6/r6_perfiles.md) sin perder sus condiciones de pares y triples. En particular las condiciones enumeradas no bastan para refutar el corte $0,36$ ni una sucesión de cortes tendiendo a $1/e$.

## 2. Perfiles de encuentros activos

Usamos los §§1–2 de r6_perfiles solo hasta **antes** de completar con apariciones unitarias. Obtenemos una familia de perfiles $Z$ de etiquetas activas, con multiplicidad. Tienen tamaño entre dos y $C_0T$, su tamaño sumado es $O(n/T)$ y cada aparición de $p$ en un perfil participa en al menos un par obligatorio $pq\le n$ dentro del perfil. Los perfiles realizan los recuentos de pares y triples de §1. Recordamos la construcción. Se eligen $\lfloor n/T^2\rfloor$ perfiles independientes con probabilidades $T/p$ para cada etiqueta, independientes dentro de cada perfil. En esperanza los defectos absolutos de los recuentos obligatorios, los excesos de los pares con $pq>n$ sobre uno y los de triples sobre uno suman $O(n/L)$. Las estimaciones por sumación parcial y el truncado en $C_0T$ son los de r6_perfiles §1. Retirar una etiqueta por exceso y añadir perfiles de dos para reparar déficits requiere $O(nT/L)$ incidencias, que es $O(n/T)$. Finalmente se omiten las etiquetas sin ningún par obligatorio en su perfil.

Para el presente argumento necesitamos que cada aparición de $p$ en un perfil de tamaño $k$ consuma $k-1$ créditos de incidencia, incluyendo **también** los pares no obligatorios realizados en el perfil. Podemos garantizar
$$
 \sum_{Z\ni p}(|Z|-1)\le 0,60 n/p.\tag{1}
$$
En efecto, para los pares obligatorios el coste es a lo sumo $s n/p$, donde
$$
 s=\sum_{n^c<p\le P}1/p=\log((1-c)/c)+O(1/L)\le0,576.
$$
Para incorporar los demás sin duplicar la cuenta, en el muestreo inicial sea $D_i$ el tamaño del perfil $i$ y sea
$V_{i,p}=1_{p\in Z_i}\min((D_i-1)_+,C_0T)$.
Se tiene $\sum_i\mathbb E V_{i,p}\le s n/p$. Por independencia entre perfiles y la cota $V_{i,p}\le C_0T$, la probabilidad de que la suma exceda $(s+0,005)n/p$ es $\le\exp(-\Omega(n/(pT)))$ por Chernoff. Esto vale simultáneamente para todos los activos con probabilidad $1-o(1)$. Esta estimación por sí sola no controla las reparaciones posteriores. Usamos el siguiente descarte adicional.

Llamemos excepcionales a las etiquetas con más de $0,01 n/p$ apariciones en perfiles **añadidos** durante la reparación. Su masa recíproca es $O(1/T)$ por el presupuesto total de añadidos. Quitamos todas las etiquetas excepcionales de los perfiles, y reponemos cada par obligatorio perdido en un perfil nuevo de dos. Esta operación cuesta $O(n/T)$ apariciones porque el número total de pares obligatorios que tocan excepcionales es a lo sumo $sn\sum_{p\text{ excepcional}}1/p$. No introduce triples ni pares no obligatorios. Para $p$ excepcional ahora solo hay créditos obligatorios. Para el resto el incremento extra es a lo sumo $(n/p)\sum_{q\text{ excepcional}}1/q=o(n/p)$. Por tanto se cumple (1) para $n$ grande, omitiendo además perfiles de tamaño menor que dos. El muestreo con los presupuestos iniciales y la nueva cota simultánea existe por Markov con constantes grandes y la probabilidad $1-o(1)$ recién probada.

## 3. Clases activas y distribución antes de reservar encuentros

Partimos $[1,n]$ en celdas consecutivas de longitud entre $H=\lceil L^2\rceil$ y $2H$. Para cada activo escogemos una clase $R_p$ independiente, uniforme. Para cada uno de sus aciertos $x$, su zona permitida inicialmente es $[x-r_p,x+r_p]\cap[1,n]$ con
$$r_p=\lfloor (1/2-\theta/T)p\rfloor,$$
donde $\theta>0$ es una constante pequeña según $C_0$. Las zonas de una misma etiqueta son disjuntas.

A cada acierto $x$ le asociamos una distribución de probabilidad en su zona. Se elige un entero uniforme de $[-r_p,r_p]$ y se suma a $x$. Si el resultado $y$ queda a la izquierda de 1 se sustituye por $1-y$, y si queda a la derecha de $n$ por $2n+1-y$. El desplazamiento final sigue teniendo módulo $\le r_p$. El núcleo $K_p(x,y)$ así definido es simétrico. En efecto su numerador con denominador $2r_p+1$ suma los indicadores
$$
 1_{|x-y|\le r_p}+1_{x+y-1\le r_p}+1_{2n+1-x-y\le r_p}.
$$
Por tanto sus columnas suman uno. Para cada $y$ la cantidad $\sum_{p\text{ activo}}\sum_{x\in R_p}K_p(x,y)$ tiene esperanza $s$, con sumandos por primo independientes acotados por $4/p$ para $n$ grande. Por Hoeffding y $\sum_{p>n^c}p^{-2}=O(n^{-c})$, simultáneamente en todos los $y$ la cantidad vale $s+O(1/T)$ con probabilidad $1-o(1)$. Fijamos tales clases.

## 4. Reserva de las coincidencias prescritas

Para cada perfil de §2 hay que elegir una posición $m$ no usada en una celda, de modo que cada etiqueta del perfil tenga una zona que contenga a $m$ y que no se haya reservado antes. En tal caso reservamos la posición para el perfil y las zonas de esas etiquetas para dicho acierto. En todas las etapas dispondremos de $\gg n$ opciones.

Procesamos por tamaños decrecientes, con un orden especial para los perfiles de dos. Para un perfil de tamaño $k\ge3$, las reservas anteriores de cada $p$ del perfil son a lo sumo $0,60 n/((k-1)p)$ por (1), pues los perfiles anteriores tenían tamaño $\ge k$. Su zona ocupa a lo sumo $p$ posiciones. Se excluye así por reservas previas una fracción a lo sumo $0,60 k/(k-1)\le0,90$.

Antes de procesar los perfiles de dos, llamemos pesadas a las etiquetas con más de $0,04 n/p$ apariciones en perfiles de dos. Su masa recíproca es $O(1/T)$. Para cada etiqueta la fracción inicialmente ocupada es a lo sumo $0,30$. Procesamos primero las parejas de dos pesadas. Por cada pesada el número de parejas de este tipo es $O(n/(pT))$, pues los perfiles de dos que no son pares obligatorios se pueden omitir desde el principio. En efecto, quitar un perfil de dos con producto mayor que $n$ no cambia ningún recuento obligatorio. Durante esta etapa la suma de las fracciones ocupadas de las dos etiquetas es $\le0,60+o(1)$. Para toda pareja restante al menos un extremo es ligero y su fracción ocupada es $\le0,30+0,04$. La del otro es $\le0,60$. La suma es a lo sumo $0,94$.

Las posiciones fuera de todas las zonas de una etiqueta excluyen una fracción $\le2\theta/T+O(1/p+p/n)$. Sobre un perfil de tamaño $\le C_0T$ esto cuesta menos de $0,01$ eligiendo $\theta$ pequeño. Se excluyen también todas las posiciones ya elegidas y las celdas en las que la suma de tamaños de perfiles reservados ha alcanzado $C_1|I|/T$, donde $I$ es la celda. La primera pérdida es $O(1/T)$ y la segunda es menor que $0,01$ para $C_1$ suficientemente grande por el presupuesto global. Queda una fracción absoluta positiva de opciones. En cada celda el tamaño total reservado acaba siendo $O(|I|/T)$ porque el último perfil añade $O(T)$.

Elegimos uniformemente entre las opciones admisibles en cada paso. Para cualquier posición $y$, el coste de perder en ese paso la contribución a $y$ de las zonas reservadas es una variable no negativa $X$ de cota $4C_0T/n^c$. Su esperanza condicional es $O(k/n)$ si el perfil tiene tamaño $k$. En efecto para cada etiqueta hay a lo sumo una zona que contribuya a $y$, tiene longitud $\le p$, probabilidad condicional de ser elegida $O(p/n)$ y coste $\le4/p$. El total de cotas de esperanza condicional es $O(1/T)$. Hay una elección simultánea donde en cada $y$ la pérdida es $O(1/T)$. Para justificarlo, con $b=4C_0T/n^c$ usamos $e^{X/b}\le1+(e-1)X/b$ y multiplicamos las cotas condicionales. La probabilidad de superar $C_2/T$ para $C_2$ suficientemente grande es $\le\exp(-\Omega(1/(Tb)))$, sumable sobre las $n$ posiciones.

## 5. Distribución final por celdas

Fijadas esas reservas, para cada acierto activo aún no reservado sorteamos independientemente una posición según el núcleo de §3 y guardamos solo su celda. La esperanza del número de estos aciertos en cada celda $I$ es $(s+O(1/T))|I|$ por §§3–4. La concentración de Chernoff para una suma de Bernoulli independientes permite fijar los sorteos de modo que simultáneamente en cada celda ese número sea
$$ (s+O(1/T))|I|.$$
En efecto una desviación $C_3 |I|/T$ tiene probabilidad $\le2\exp(-\Omega(C_3^2 H/T^2))$ y $H/T^2\ge L$. Se toma $C_3$ suficientemente grande. Colocamos estos aciertos en posiciones distintas de la celda evitando todas las reservas, operación posible por $s\le0,576$. La desviación extra es a lo sumo $2H$, absorbible en la afirmación de §1 con $\kappa=\theta/2$. Como dos posiciones originales de un mismo primo distan al menos $p$ y el desplazamiento de cada una es menor que $p/2$, el orden se conserva y no se reutiliza ninguna etiqueta en la misma posición. La proporción de posiciones aún vacías en cada celda es $1-s+O(1/T)$.

Para cada primo final se elige una clase uniforme e independiente, conservando para cada acierto únicamente su celda. Ninguna celda tiene dos aciertos de una misma etiqueta final porque $2H<P$. La suma recíproca final es $v=\log(1/c)-s+O(1/L)$. Como antes, con probabilidad $1-o(1)$ hay en cada celda $(v+O(1/T))|I|$ etiquetas finales. El número de estas etiquetas excede o iguala al de posiciones vacías en la celda, por $\log(1/c)-1\ge e(1/e-c)$ y la elección de $C$ suficientemente grande. La diferencia es menor que $0,03 |I|$ por $\log(25/9)-1<0,022$. Además $v\ge0,43$ para $n$ grande, por lo que bastará agrupar en parejas una pequeña fracción de las etiquetas finales de cada celda y dejar las demás como unitarias.

Para no repetir parejas llamamos incompatibles a dos primos finales distintos $q,r$ si existen enteros $1\le i\le n/q$, $1\le j\le n/r$ con $|iq-jr|\le4H$. Si tienen encuentros en dos celdas distintas, sus aciertos originales satisfacen esa condición por resta. Para cada $q$ hay $O(H n/q)$ primos incompatibles posibles, pues por cada $i$ y cada entero $|d|\le4H$ el entero positivo $iq+d\le 2n$ admite un número acotado de divisores primos mayores que $P$. Fijados $q$ y una celda, el número de estos primos que aportan etiqueta a ella es suma de indicadores independientes de esperanza total
$$ \ll H^2 n/P^2\le n^{2/e-1+o(1)}.$$
La probabilidad de que haya diez o más es a lo sumo la décima potencia de esta esperanza dividida por $10!$, por los momentos factoriales. Aun sumando sobre $\le n^2$ elecciones de celda y $q$ se obtiene $o(1)$ porque $2+10(2/e-1)<0$. Así se fijan las clases finales manteniendo la concentración anterior y grado incompatible menor que diez en cada celda.

Podemos emparejar ávidamente el número de veces requerido, menor que $0,03|I|$, pues siempre quedan más de diez etiquetas finales sin usar. Cada pareja admisible concurre en a lo sumo una celda. Colocamos una pareja o una etiqueta unitaria en cada posición vacía de acuerdo con el recuento. El desplazamiento final es a lo sumo $2H$ por acierto. Los productos de dos finales y los de un activo con un final son mayores que $n$. De este modo se respetan los recuentos, las posiciones se cubren por completo y la única contribución a triples es la ya fijada por los perfiles activos.

## 6. Alcance

Para $c$ fijo entre $0,36$ y $1/e$ se puede tomar $n$ suficientemente grande en función de $c$. También se puede tender al extremo a la velocidad indicada en §1. La posición de cada acierto final dista a lo sumo $O((\log n)^2)$ de una clase elegida antes del emparejamiento, aunque los pasos entre aciertos sucesivos no tienen que valer exactamente el primo. Los primos activos conservan orden y discrepancia de intervalos pero admiten mayor flexibilidad. En particular no se garantiza que los encuentros de un par en índices de la primera clase tengan paso igual al segundo primo. Esta es una restricción que una demostración aritmética sí podría utilizar.
