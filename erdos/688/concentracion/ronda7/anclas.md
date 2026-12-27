# Perturbar simultáneamente las clases y sus intersecciones

## 1. Resultado

Fijemos $9/25\le c<1/e$ y una tolerancia $0<\eta<1/20$. Para todo $n$ suficientemente grande en función de ambos parámetros, a cada primo $n^c<p\le n$ se le pueden asignar una clase verdadera $R_p$ en $\mathbb Z$ y un conjunto $A_p\subset[1,n]$ con estas propiedades.

1. Los $A_p$ cubren todas las posiciones con grado máximo $O_{c,\eta}(1)$.
2. Para todo conjunto no vacío $D$ de etiquetas, sea $m_D=\prod_{p\in D}p$, $R_D=\bigcap_{p\in D}R_p$, $A_D=\bigcap_{p\in D}A_p$. Si $m_D\le n$, existe una biyección creciente de $R_D\cap[1,n]$ a $A_D$ cuyos desplazamientos tienen módulo $\le\eta m_D$.
3. Si $m_D>n$, $A_D$ tiene a lo sumo un elemento. Si lo tiene, dista a lo sumo $\eta m_D$ de $R_D$ **en la recta entera**. Aquí no se exige que esa ancla esté dentro de $[1,n]$ ni que se use una solución original si la había. Esta salvedad afecta a algunos pares y a todos los órdenes superiores.

En particular se obtiene una sucesión $c_n\to1/e$ y $\eta_n\to0$ con estas mismas conclusiones, tomando sucesivamente pares fijos de parámetros y dejando crecer $n$ más allá de los umbrales de existencia. El grado máximo se puede mantener por debajo de cualquier función prefijada que tienda a infinito en el paso diagonal. Todas las fases son compatibles, pues se derivan de una única elección de los residuos individuales. La biyección para cada par obligatorio se refiere al orden de las posiciones globales. **No se exige conservar qué término individual** de $R_p$ se juntaba con qué término de $R_q$.

Se trata de una relajación, no de una solución del problema aritmético. La demostración usa el teorema 1.2 de [Ehard, Glock y Joos, *Pseudorandom hypergraph matchings*, arXiv:1907.09946v1](https://arxiv.org/abs/1907.09946v1), además de estimaciones elementales. El tamaño del hipergrado uniforme se fija antes de hacer tender $n$ a infinito.

## 2. Convenciones y estrategia

Pongamos $P=n^{1-c}$, $L=\log n$. Son activos los primos en $(n^c,P]$, de masa $s=\sum 1/p=\log((1-c)/c)+o(1)$ entre $0,53$ y $0,58$. Los demás admisibles son finales, de masa $v=\log(1/c)-s+o(1)$ entre $0,43$ y $0,47$. Los productos de dos primos que incluyan un final son mayores que $n$. Todo producto de tres etiquetas distintas supera $n$.

Llamaremos plaza individual de $p$ a cada $x\in R_p\cap[1,n]$, y plaza de pareja a cada $(p,q,t)$ con $p<q$, $pq\le n$ y $t\in R_{\{p,q\}}\cap[1,n]$. Una reserva reúne varias etiquetas y especifica una plaza individual por etiqueta y un lugar provisional $z\in[1,n]$. Consume además las plazas de pareja correspondientes. Guardamos el lugar provisional solo hasta una celda de una partición de $[1,n]$ en intervalos consecutivos de longitud entre $H=\lceil n^{1/10}\rceil$ y $2H$. Al final se asigna a cada reserva una posición distinta en su celda. Durante las elecciones provisionales se usa tolerancia $\rho=\eta/4$, de modo que el traslado adicional de $2H$ cabe en la tolerancia final para cualquier módulo considerado.

El plan es hacer reservas de tamaño fijo $T$ grande mediante un emparejamiento, cubriendo casi todas las plazas de pareja tanto global como localmente. Los defectos se corrigen por reservas nuevas de dos etiquetas. Se completan las plazas individuales y se cubren las posiciones restantes con los finales.

El orden de elección de constantes es el siguiente. Primero $c,\eta$, después $T$ grande y una proporción $f=T^{-1/2}$ de plazas individuales disponibles para el emparejamiento. A continuación una tolerancia de defectos $\xi>0$ pequeña según $c,\eta,T$, y finalmente un margen $\delta>0$ pequeño según esos parámetros. Las constantes en las cotas de reparación que acompañan a $f,\xi$ dependerán solo de $c,\eta$. Otras constantes, en especial las de aproximación de Fourier y el grado mínimo para el emparejamiento, pueden depender de todos los parámetros fijos.

## 3. Factores locales

Para un módulo $m\le n$ y $r=\lfloor\rho m\rfloor$, $w=2r+1$, definimos
$$
 K_m(t,z)=w^{-1}\big(1_{|t-z|\le r}+1_{t+z-1\le r}+1_{2n+1-t-z\le r}\big),
 \qquad 1\le t,z\le n.
$$
Es el núcleo de desplazar uniformemente $t$ en $[-r,r]$ y reflejar a la izquierda según $y\mapsto1-y$ y a la derecha según $y\mapsto2n+1-y$ si se sale del intervalo. Es simétrico y ambas sumas marginales son uno. Su soporte exige $|t-z|\le r$, y $K_m\le2/w$. Para una clase $a\bmod m$ ponemos
$$
 F_m(a,z)=m\sum_{1\le t\le n,\ t\equiv a\ (m)}K_m(t,z).
$$
Para $m>n$ ponemos $F_m(a,z)=m1_{\| (a-z)/m\|\le r/m}/w$, donde $\|\cdot\|$ es distancia al entero más próximo y $r,w$ se definen igual. En ambos casos la media sobre $a\bmod m$ es uno. Para $m\le n$ hay a lo sumo una plaza $t$ con sumando no nulo. Como funciones de $a/m$ en la malla cíclica, los factores son sumas de a lo sumo tres indicadores de arcos con coeficientes $O_\rho(1)$.

Escogemos todas las fases activas $a_p$ de forma uniforme e independiente, escribiendo $a_D\bmod m_D$ para la fase conjunta. Para cada primo activo marcamos independientemente cada plaza individual con probabilidad $f$ y, al evaluar un factor de un solo primo para el emparejamiento, multiplicamos $F_p$ por el indicador de la marca de su plaza dividido por $f$. Si el factor era cero, sigue siendo cero. Todos los datos independientes asociados a un mismo primo, fase y marcas, forman un solo bloque de azar. Escribamos $U_D(z)$ para los factores ya modificados, dejando sin modificación los de orden al menos dos.

Son válidas simultáneamente, con probabilidad $1-o(1)$, las siguientes propiedades uniformes en $z$.

* $\sum_{p\text{ activo}} F_p(a_p,z)/p=s+o(1)$ y la misma suma restringida a plazas marcadas es $fs+o(1)$. Se aplica Hoeffding por bloques independientes con suma de cuadrados $O_\rho(\sum p^{-2})=O_\rho(n^{-c})$.
* Para cada activo $p$, en cualquier intervalo de longitud $\ge n^{2c}/4$, hay a lo sumo $2f|I|/p$ plazas marcadas de $p$. Basta Chernoff y unión sobre primos e intervalos, ya que $n^{2c}/P=n^{3c-1}$ es una potencia positiva.
* Las estimaciones de §§4–5 para las sumas sobre etiquetas y los factores de pareja se cumplen simultáneamente. Las demostramos a continuación.

## 4. Independencia de los factores con una o dos etiquetas ancladas

Distribuimos cada etiqueta con ley $\mu(p)=1/(sp)$ entre activos. Consideramos $T$ etiquetas ordenadas distintas, descartando tuplas con repeticiones sin renormalizar. Fijaremos cero, una o dos etiquetas de la tupla, con sus datos de azar. Las llamamos fijas. Los demás lugares se suman con la ley producto de $\mu$. Para cada lugar provisional $z$ usamos el producto de $U_D(z)$ sobre **todos** los subconjuntos no vacíos que incluyan al menos una etiqueta no fija. Identificamos los subconjuntos de índices con sus etiquetas.

Para dos fijas $p,q$ descartamos como resonantes los pares que cumplen
$$ |a p+b q|\le B,\qquad |a|,|b|\le B,\qquad (a,b)\ne(0,0),\tag{6}$$
con $a,b$ enteros y $B$ una constante suficientemente grande. Para cada $p$ hay solo $O_B(1)$ posibles $q$. Se demostrará que la suma de productos anterior difiere de uno en a lo sumo cualquier tolerancia prefijada $\omega>0$, para $B$ adecuado y $n$ grande, simultáneamente en todos los datos fijos no resonantes y lugares $z$ de la realización, con probabilidad $1-o(1)$. Esta afirmación seguirá valiendo al excluir de la suma todas las tuplas que contengan algún par resonante o con producto en $[n^{1-\delta},n^{1+\delta}]$, siempre que el par de etiquetas fijas, si lo hay, sea admisible.

### Media

Al tomar esperanza sobre los bloques no fijos, cada marca desaparece porque condicionado a las fases el indicador dividido por $f$ tiene esperanza uno y ocurre una sola vez. Para cualquier exactitud fija, cada factor $F_m$ se aproxima por un polinomio trigonométrico en $a_D/m_D$ de grado acotado, de norma sup acotada y media constante a distancia pequeña de uno. El error en esperanza absoluta condicional es uniformemente pequeño. En detalle, alrededor de cada extremo de arco se interpola el indicador en una banda de longitud $\epsilon$ de la circunferencia, a coste $O_\rho(\epsilon+1/n^c)$ en media. En efecto $a_D/m_D$ es uniforme en una malla trasladada de cardinal el producto de las etiquetas no fijas en $D$, al menos $n^c$ por CRT. Esto vale también si un arco es más corto que la banda, usando aproximaciones por arriba o abajo con diferencia soportada en esas bandas. La función resultante se aproxima uniformemente por convolución con un núcleo de Fejér de grado suficientemente grande según $\epsilon,\rho$, por la cota uniforme de Lipschitz. La media sobre la circunferencia difiere de la media discreta completa del factor en $O_\rho(\epsilon+1/n^c)$. La sustitución sucesiva en el producto cuesta un error arbitrariamente pequeño ya que el número de factores es fijo.

Sea $B$ mayor que el grado de todas estas aproximaciones. En un término de Fourier de frecuencias enteras $h_D$ con $|h_D|\le B$, para sobrevivir al promedio en la fase de una etiqueta no fija $r$ es necesario
$$ \sum_{D\ni r} h_D\left(\prod_{p\in D\setminus\{r\}}p\right)^{-1}=0\quad\text{en }\mathbb F_r.\tag{7}$$
Esto se sigue de la descomposición CRT de $a_D/m_D$ como suma módulo uno de $a_r/r$ multiplicados por esos inversos. Si alguna frecuencia no es cero, elegimos un $r$ no fijo de ese término. Multiplicando por el producto de todas las demás etiquetas, la expresión de (7) se convierte en un polinomio entero multilineal en las etiquetas no fijas distintas de $r$. Es no nulo como polinomio tras insertar las etiquetas fijas. En efecto, cada coeficiente reúne monomios distintos correspondientes a subconjuntos de las fijas, y para dos fijas tiene la forma $A pq+a p+b q+d$ con coeficientes enteros de módulo $\le B$. Si $A\ne0$ domina para $n$ grande, y si $A=0$ se usa (6) o el término constante no nulo. Para una o ninguna fija basta el mismo argumento simplificado.

La probabilidad de anulación entera al elegir las restantes etiquetas es $O_T(\max_p\mu(p))=O_T(n^{-c})$, por inducción en el número de variables o la cota de raíces para distribuciones independientes con átomo máximo acotado. Fuera de esa posibilidad, el entero evaluado tiene altura $n^{O_T(1)}$ y solo $O_T(1)$ posibles divisores primos $r\ge n^c$. De nuevo la masa descartada es $O_T(n^{-c})$. Se puede trabajar con la ley producto antes de exigir etiquetas distintas, pues las repeticiones tienen probabilidad $O_T(n^{-c})$. Como hay un número fijo de frecuencias, solo los términos constantes contribuyen en el límite dentro del error arbitrariamente pequeño. Esto da el resultado sobre la esperanza.

El coste de omitir otros pares resonantes es $o(1)$ y el de los productos próximos a $n$ es $O_{T,\rho,f}(\delta)+o(1)$ por Mertens, fijando una etiqueta y sumando sobre la otra. Aquí la cota puntual del producto es fija. Tomamos $\delta$ suficientemente pequeño después de fijar la tolerancia.

### Concentración

Condicionando en los bloques fijos, cambiar el bloque de un primo libre $r$ modifica la suma en $O_{T,\rho,f}(\mu(r))$, por la cota puntual de los factores y el peso de las tuplas que lo contienen. La desigualdad de diferencias acotadas de McDiarmid da probabilidad $\exp(-\Omega(n^c))$ para errores mayores que una constante fija. La unión sobre $z$ y elecciones de hasta dos etiquetas es válida porque son solo polinómicas y las estimaciones condicionales de media y concentración son uniformes. No se toma una unión sobre estados arbitrarios de las marcas.

## 5. Normalización en una plaza de pareja

Para $pq\le n^{1-\delta}$ no resonante y una plaza $t\in R_{\{p,q\}}\cap[1,n]$ se cumple simultáneamente
$$ \sum_{z=1}^n K_{pq}(t,z)U_{\{p\}}(z)U_{\{q\}}(z)=1+O(\omega).\tag{8}$$
Podemos aumentar $B$ en §4. Primero quitamos las marcas tomando esperanza condicionada a las fases. En los extremos de $[1,n]$ de anchura $2P$ se pierde $O_\rho(P/(pq))=o(1)$ por las cotas uniformes. Fuera de ellos, los dos factores son indicadores periódicos de arcos normalizados de media uno. Los aproximamos por polinomios trigonométricos como en §4. El error al promediar en $z$ se controla porque el núcleo está acotado por $O_\rho(1/(pq))$ y se soporta en un intervalo de longitud $O(pq)$, donde una banda de anchura $\epsilon$ en cualquiera de las dos fases cuesta $O_\rho(\epsilon+1/\min(p,q))$. Para un término no constante de frecuencias $(a,b)$ la suma geométrica normalizada sobre cada uno de los a lo sumo tres intervalos del núcleo está acotada por $O_\rho(1/|aq+bp|)$, porque $a,b$ están acotados y $|a/p+b/q|<1/2$. Se elige $B$ en (6) mayor que los grados y suficientemente grande para que la suma de esos errores sea menor que la tolerancia.

Cambiar una marca de $p$ modifica la suma de (8) en $O_{\rho,f}(1/q)$ pues afecta a lo sumo $p$ posiciones, y solo $O(q)$ marcas de $p$ intervienen. Intercambiando los papeles vale lo mismo para $q$. McDiarmid y unión sobre las plazas de pareja dan (8) para las marcas realizadas.

## 6. Hiperaristas y pesos

Fijamos los datos de §§3–5. Para cada $z$ y cada tupla ordenada de $T$ primos activos distintos sin los pares descartados en §4 damos peso
$$
 w(e)=\frac{s^2}{T(T-1)}\prod_{i=1}^T\mu(p_i)\prod_{D\ne\varnothing}U_D(z).
$$
Omitimos los términos nulos. La hiperarista recibe como vértices

* las $T$ plazas individuales seleccionadas por los factores de un primo, que están marcadas;
* para cada par, su plaza de pareja si $pq<n^{1-\delta}$, o un vértice único correspondiente al par entero si $pq>n^{1+\delta}$;
* un vértice por cada triple de etiquetas, y un vértice privado propio de la hiperarista.

El vértice privado garantiza simplicidad aunque dos elecciones tengan los mismos otros vértices. El tamaño $r=T+\binom T2+\binom T3+1$ es fijo. Hay un número polinómico de vértices e hiperaristas. Todos los anclajes están especificados por la positividad de los factores. Las etiquetas que se encuentran en cada reserva serán exactamente las de su tupla.

Por §4 sin etiquetas fijas, el peso total por lugar es $(1+O(\omega))s^2/(T(T-1))$. Para una plaza individual marcada, fijando su etiqueta y sumando sobre sus $T$ lugares posibles en la tupla, el peso incidente es a lo sumo
$$
 (1+O(\omega))\frac{s}{(T-1)f}\sum_z K_p(x,z)<1/2
$$
para $T$ grande. En una plaza de pareja no descartada, fijamos sus dos etiquetas en $T(T-1)$ órdenes. Se cancelan las masas y queda, por (8),
$$ \sum_{e\text{ incidente}} w(e)=(1+O(\omega))\sum_z K_{pq}(t,z)U_{\{p\}}(z)U_{\{q\}}(z)=1+O(\omega).$$
Estos errores pueden hacerse tan pequeños como se desee. En particular se pueden reescalar a la baja todos los pesos por un factor común próximo a uno para obtener grado ponderado máximo $\le1$ y grado ponderado $\ge1-\xi$ en todas las plazas de pareja no descartadas.

Los demás vértices ya tienen grado ponderado $O(n^{-\sigma})$ para alguna constante $\sigma>0$. En efecto, imponer etiquetas de producto $D_0$ cuesta por lugar $O_{T,\rho,f}(1/D_0)$ por la cota trivial de todos los factores. Se tiene $n/D_0\le n^{-\delta}$ para un par alto descartado del régimen obligatorio por producto $>n^{1+\delta}$ y $n/D_0\le n^{1-3c}$ para cualquier triple. El peso de un vértice privado es aún menor. Los codegrados ponderados de dos vértices distintos son también $O(n^{-\sigma})$. Para dos plazas distintas de una misma etiqueta o del mismo par son cero. Dos plazas de primos distintos fijan dos etiquetas y restringen $z$ a $O(\min(p,q))$ valores. Una plaza de primo y una de pareja, si solo fijan dos etiquetas distintas, restringen $z$ a $O(p)$ valores por la plaza del primo $p$. En ambos casos se obtiene $O(n^{-c})$. Si se fijan al menos tres etiquetas basta la cota de triples.

## 7. Redondeo con control local

Para cada activo $p$, cada franja diádica $Q<q\le2Q$ de posibles compañeros activos (se parte desde $Q=n^c$) y cada intervalo de la partición de $[1,n]$ en segmentos de longitud $\lceil pQ\rceil$ salvo el último, consideramos el conjunto de plazas de pareja **no descartadas** con ese $p$, ese rango de $q$ y el ancla $t$ en el segmento. Hay $O(Q/L)$ plazas por conjunto porque cada $q$ aporta a lo sumo dos y se usa Chebyshev. Queremos que el emparejamiento deje sin atender solo $O(\xi Q/L)$ en cada conjunto. Además queremos a lo sumo $O(|I|/T^2)$ hiperaristas elegidas por celda de lugares provisionales.

Justificamos ambos objetivos con el teorema 1.2 de Ehard–Glock–Joos. En su enunciado, para $0<\lambda<1$, $r\ge2$ fijo y $\varepsilon=\lambda/(50r^2)$, basta un hipergrafo $r$-uniforme con grado máximo $\le\Delta$, codegrado máximo $\le\Delta^{1-\lambda}$ y a lo sumo $\exp(\Delta^{\varepsilon^2})$ aristas y otras tantas funciones de peso no negativo. Para $\Delta$ suficientemente grande existe un emparejamiento que para cada peso $W$ con $W(E)\ge\max_e W(e)\Delta^{1+\lambda}$ captura $(1\pm\Delta^{-\varepsilon})W(E)/\Delta$.

Tomamos $\lambda=1/3$, $\Delta=\lceil n^d\rceil$ con $0<d<\min(0,01,\sigma/2)$ e incluimos cada hiperarista de forma independiente con probabilidad $(1-\xi)\Delta$ veces su peso reescalado, menor que uno por el vértice privado. Por Chernoff y una unión polinómica los grados son $\le\Delta$ y los codegrados $\le\Delta^{2/3}$ simultáneamente con probabilidad $1-o(1)$. Los grados de plazas no descartadas son $\ge(1-3\xi)\Delta$ por el mismo argumento. El número de aristas sorteadas con lugar en cada celda $I$ es $\le 3\Delta |I|/T^2$ para $T$ grande por la cota de peso por lugar y Chernoff.

Fijamos un resultado de estos sorteos. Usamos como pesos el número de vértices de cada conjunto de plazas anterior contenidos en la arista, y los indicadores de cada celda. El número de pesos es polinómico y sus máximos son $\le r$. Para los conjuntos de plazas de tamaño al menos $n^{0,1}$, el grado inferior asegura el umbral del teorema. El emparejamiento deja sin cubrir a lo sumo $4\xi$ veces su cardinal para $n$ grande, pues cada plaza se usa a lo sumo una vez. Los conjuntos menores ya son $o(Q/L)$. Para una celda, si no se alcanza el umbral de peso, el número total de aristas candidatas allí es $O(\Delta^{4/3})=o(|I|/T^2)$, y en caso contrario el teorema da directamente la cota deseada. Reservamos las tuplas elegidas en las celdas indicadas. Cada plaza individual se usa a lo sumo una vez y las reservas solo consumen plazas marcadas.

## 8. Reparación local de todas las plazas pendientes

Quedan por satisfacer plazas $(p,q,t)$ para $pq\le n$, incluyendo las de pares descartados. En lo sucesivo $p$ puede ser cualquiera de los dos primos, y $Q$ denota la franja diádica del otro. Para cada $p,Q$ y todo intervalo de longitud $O(pQ)$ el número pendiente con ancla en él está acotado por $O(\alpha_{p,Q} Q/L)$, donde
$$
 \alpha_{p,Q}=\xi+1_{[pQ,2pQ]\cap[n^{1-\delta},n]\ne\varnothing}.
$$
En efecto, para los pares no descartados basta §7 cubriendo el intervalo por un número acotado de segmentos. Los resonantes cuestan $O_B(1)$ por $p$ y segmento, absorbidos para $n$ grande en $\xi Q/L$. En los tramos del indicador se usa la cota trivial de dos plazas por etiqueta y segmento. En particular
$$ \sup_p\sum_Q \alpha_{p,Q}/L\ll\xi+\delta+1/L=:\varepsilon_0 $$
donde se entiende la cota con constante absoluta. Los tramos que no contienen pares obligatorios no se necesitan.

Para cada plaza pendiente existe un conjunto de al menos $c_\rho pq$ lugares $z\in[1,n]$ con $|z-t|\le\rho pq$ y próximos a una plaza individual real de ambos primos, a distancia $\le\rho p,\rho q$ respectivamente. En efecto consideremos $0\le i\le\lfloor\rho pq\rfloor$ y agrupemos $(i/p,i/q)\bmod1$ en cuadrados de lado $\le\rho$ de una partición fija. Restando el menor índice del grupo más numeroso obtenemos $\gg_\rho pq$ diferencias distintas y no negativas próximas simultáneamente a cero módulo $p,q$. Se suman o restan a $t$ en la dirección que tenga sitio. Se descartan lugares a distancia $<2P$ de los extremos del intervalo, a coste $O(P)=o(pq)$, para que ambas plazas individuales estén dentro. Esta cuenta funciona incluso para pares resonantes.

Procesamos las plazas pendientes en cualquier orden predeterminado. Para cada una elegimos uniformemente entre los lugares anteriores cuyos dos aciertos individuales todavía estén libres. Demostramos que podemos completar el proceso con al menos $c_\rho pq/2$ opciones en todo paso. Las plazas ya usadas en el emparejamiento se sitúan entre las marcadas. Por §3, en cualquier intervalo de longitud $O(pQ)$ con $pQ\ge n^{2c}$, el número de marcas de $p$ es $O(fQ)$, ampliando si hace falta el intervalo. Las zonas correspondientes excluyen $O(fpQ)$ lugares en ese intervalo, demasiado pocos para afectar la conclusión si $T$ es suficientemente grande.

Para controlar las plazas consumidas por las propias reparaciones, fijemos una constante pequeña $a_0>0$ según $\rho$. Detenemos el proceso si en algún segmento de la partición de §7 para $p,Q$ se han realizado más de $a_0 Q$ reservas que usan $p$ y cuyo lugar provisional pertenece al segmento. Antes de la detención, para reparar $(p,q,t)$ con $Q<q\le2Q$ solo hay que considerar un número acotado de segmentos de longitud $\lceil pQ\rceil$ alrededor de $t$ para $p$, puesto que toda zona usada que interseque la zona de búsqueda tiene su lugar a distancia $O(pQ)$ de $t$. El coste es $O(a_0 pq)$ lugares. Lo mismo vale intercambiando $p,q$ y eligiendo la franja del compañero respectivo. Así, con $a_0$ pequeño y $T$ grande, siempre hay $\ge c_\rho pq/2$ opciones hasta la detención.

Para ver que la detención se puede evitar, fijemos $p,Q$ y un segmento $J$ de su partición. En otra escala $Q'$ de compañeros de $p$, con $Q'\le Q$, solo pueden llegar a $J$ reservas con ancla a distancia $O(pQ')$ de él. Por cubrimiento con $O(Q/Q')$ segmentos, son $O(\alpha_{p,Q'}Q/L)$. Si $Q'>Q$, hay $O(\alpha_{p,Q'}Q'/L)$ candidatas, pero cada una tiene probabilidad condicional $O_\rho(Q/Q')$ de llegar a $J$. En total las cotas deterministas de expectativas condicionales suman $O_\rho(\varepsilon_0 Q)$. Se toma como cero cualquier incremento posterior a la detención. Para $\xi,\delta$ suficientemente pequeños, la desigualdad (2) de [perturbaciones](perturbaciones.md) con incrementos $\le1$ da probabilidad $\exp(-\Omega_\rho(Q))$ de alcanzar el umbral. La unión sobre todos los segmentos sigue siendo $o(1)$.

También podemos exigir simultáneamente estas dos cotas.

* En cada celda $I$ de longitud entre $H$ y $2H$ se reservan por reparaciones $O_\rho(\varepsilon_0 |I|)$ lugares. Para $p,Q$ la cuenta de candidatas a distancia $O(pQ)$ es $O(\alpha_{p,Q} Q/L)$ y su probabilidad de caer en la celda es $O_\rho(|I|/(pQ))$. Se suma sobre $Q$ y luego sobre $p$ usando $s=O(1)$. La concentración anterior da la cota simultánea porque $H$ es una potencia positiva.
* Para cada posición $y$, las plazas individuales consumidas en la reparación eliminan de la suma $\sum_{p}\sum_{x\in R_p\cap[1,n]} K_p(x,y)$ a lo sumo $O_\rho(\varepsilon_0)$. Para un primo $p$ solo una plaza puede afectar a $y$, con coste $O_\rho(1/p)$. En la franja $Q$ hay $O(\alpha_{p,Q} Q/L)$ reparaciones que podrían usarla por proximidad del ancla, y la probabilidad condicional de cada una es $O_\rho(1/Q)$ por la longitud de su zona. La suma de cotas es $O_\rho(\varepsilon_0)$ y el coste por paso es $O_\rho(n^{-c})$, de modo que (2) de perturbaciones permite otra vez unión sobre $y$.

Fijamos una realización sin detención y con ambas cotas. Todos los pares obligatorios tienen ahora exactamente una reserva por cada una de sus plazas. Las reparaciones no introdujeron triples ni pares de producto mayor que $n$.

## 9. Cierre en las celdas

Los aciertos individuales activos no reservados se asignan independientemente a una celda sorteando con sus núcleos $K_p$. La suma de probabilidades en cada $y$ está entre $s-fs-O_\rho(\varepsilon_0)-o(1)$ y $s+o(1)$ por §§3 y 8. Por Chernoff se puede lograr que en cada celda la cantidad de estos aciertos por unidad de longitud esté en ese intervalo ampliado en $o(1)$. Sumando las reservas de §7 y §8 la fracción de posiciones que se ocupan es
$$ s+O_\rho(f+\varepsilon_0)+o(1). $$
Se elige $T$ suficientemente grande y después $\xi,\delta$ suficientemente pequeños para que el error sea menor que $\min(0,002,(\log(1/c)-1)/5)$. Todos los aciertos unitarios y todas las reservas se sitúan en lugares distintos dentro de su celda. La única coincidencia es la prescrita dentro de cada reserva.

Para cada final elegimos una clase uniforme e independiente. En cada celda $I$ aparece a lo sumo una vez cada etiqueta final. Por Chernoff, simultáneamente en las celdas sus aciertos suman $(v+o(1))|I|$ con probabilidad $1-o(1)$. Además hay al menos $0,04|I|$ posiciones con **exactamente dos** aciertos finales originales en esa celda. Para verlo, fijada la celda y condicionando en las etiquetas presentes, sus $m$ lugares son independientes uniformes en $I$. Para $m/|I|\in[0,42;0,48]$ el número esperado de posiciones de multiplicidad dos es
$$ |I|\binom m2 |I|^{-2}(1-1/|I|)^{m-2}>0,05|I| $$
para $n$ grande. La función varía en a lo sumo dos al cambiar un lugar, de modo que McDiarmid da el resultado por unión sobre celdas.

El exceso de aciertos finales sobre el número de posiciones vacías de cada celda está entre cero y $0,03|I|$ porque $s+v=\log(1/c)+o(1)$ y $\log(25/9)-1<0,022$. Se elige ese número de parejas que originalmente coincidían en la celda, y los aciertos restantes quedan unitarios. Se asigna cada grupo o unidad a una posición vacía. No se repite ninguna etiqueta en una celda ni una pareja final globalmente, pues su producto supera $n$. El encuentro original es una ancla genuina de cada pareja final elegida.

Finalmente todo desplazamiento desde una plaza de módulo $m$ tiene tamaño $\le\rho m+2H\le\eta m$ para $n$ grande. Para un mismo módulo las zonas finales son disjuntas y ordenadas. Los productos mayores que $n$ utilizados en las tuplas satisfacen la cercanía a la red entera por los factores de §3 y la unicidad por los vértices de pares y triples. Hemos usado cada plaza individual y cada plaza obligatoria exactamente una vez, lo que termina la demostración.
