# D · Por qué ni siquiera las listas de una sola opción bastan como argumento de recuento

**B-381. Ensayo de refutación de un método.** Usamos [la notación y las listas deterministas de D, §4](informe.md), con los primos y tamaños del problema. Sustituimos cada partición en clases de residuos por una partición arbitraria en el mismo número de celdas. La construcción se inspira en la reparación por parejas del [modelo afín](../../../../concentracion/ronda8/campoTernas.md) y distingue, como [B-211, §7](../../ecos_traslados/informe.md), aproximación relativa y redondeo exacto. No da progresiones de enteros.

## Enunciado del control

Para todo $n=5^j$ suficientemente grande hay particiones de $[1,n]$ en $v$ celdas para cada $v\in P\cup T\cup S$, con una celda distinguida $X_v$ de cada una. Se cumple lo siguiente.

* Las celdas tienen tamaño $\lfloor n/v\rfloor$ o $\lceil n/v\rceil$. Dos celdas distinguidas de etiquetas distintas $v,w$ se cortan en exactamente $\lfloor n/(vw)\rfloor$ sitios. Tres distinguidas se cortan a lo sumo en uno.
* Cualquier par de celdas de etiquetas distintas tiene recuento $(1+O(n^{-.001}))n/(vw)$, incluso para opciones alternativas. El redondeo exacto y la unicidad de ternas se exigen solo para las distinguidas.
* La pérdida de toda la selección es $o(n)$. En $1-o(1)$ de las visitas de $P,S$ hay $s=1$ y tanto $d$ como $t$ son comparables a $(\log n)^{1/3}$.
* Las listas $L_q$ de $T$ contienen a lo sumo una opción cada una y contienen la distinguida salvo en etiquetas de masa recíproca $o(1)$. A pesar de ello $\mathcal D_n(P)\to0$ en este modelo, interpretando las columnas como las celdas.

## Sitios de coincidencia

Pongamos $\ell=\log n$, $H=\ell^{1/3}$, $\delta=\ell^{-2}$. En $\lfloor n/H^2\rfloor$ sitios independientes incluir cada etiqueta $v$ independientemente con probabilidad $(1-\delta)H/v$. Para toda pareja distinta $v,w$ a la vez, su número de coincidencias queda entre $(1-4\delta)n/(vw)$ y $\lfloor n/(vw)\rfloor$ con probabilidad $1-o(1)$. En efecto es binomial de media $(1-\delta)^2(1+O(H^2/n))n/(vw)$. Se aplica la cota multiplicativa de Chernoff, pues $n/(vw)\ge n^{.005}/4$ y el número de parejas es polinómico. De la misma forma cada etiqueta tiene a lo sumo $2n/(Hv)$ aciertos. La falta de parejas respecto de los objetivos enteros suma $O(\delta n)=o(n\sigma)$.

Borramos sitios enteros. Primero exigimos
$$
 aH/2\le d\le 2aH,\qquad bH/2\le t\le 2bH,\qquad s\le1.
$$
Para estimar las parejas perdidas, condicionar a cada pareja presente en un sitio. Fuera de esas dos etiquetas las demás siguen independientes. Incumplir uno de los dos primeros intervalos cuesta $O(\exp(-cH))$ en probabilidad por Chernoff con $c>0$ fijo. Si la pareja tiene cero, una o dos etiquetas en $S$, incumplir el último corte cuesta respectivamente $O((H\sigma)^2)$, $O(H\sigma)$ o $1$, por el segundo momento factorial o el primero. Sumando con los pesos esperados de parejas, la pérdida esperada es
$$
 O\big(n(e^{-cH}+H^2\sigma^2+H\sigma^2+\sigma^2)\big)=o(n\sigma).
$$

También borramos todos los sitios que compartan una terna con otro sitio inicial. El número esperado de pares de sitios con una terna común está acotado por
$$
 (n/H^2)^2 H^6 \left(\sum_v v^{-2}\right)^3
 \ll n^{.896}H^2,
$$
pues $v>n^{.368}$ y $\sum 1/v=O(1)$. Tras el primer corte hay $O(H^2)$ parejas por sitio. Este borrado cuesta en esperanza $O(n^{.896}H^4)=o(n\sigma)$. Por Markov se puede fijar una realización con todas las garantías anteriores y pérdidas totales de parejas $o(n\sigma)$.

## Reparación y opciones

Por cada coincidencia faltante hasta $\lfloor n/(vw)\rfloor$ usar un sitio nuevo con solo esas dos etiquetas. Se necesitan $o(n\sigma)$ sitios. Por etiqueta esto añade a lo sumo $(n/v)\sum_w1/w$, y $\sum_w1/w=a+b+\sigma<1/10$ eventualmente. Junto con $2n/(Hv)$ deja margen para completar cada $X_v$ hasta $\lfloor n/v\rfloor$ con sitios exclusivos. Hay espacio porque los sitios usados antes de completar son $o(n)$ y las longitudes suman menos de $n/10$. Los sobrantes quedan vacíos. Así no se crea ninguna terna y el exceso es $O(n/H)+o(n\sigma)=o(n)$. Como $V\sim na\sigma$, una visita de $P,S$ está con probabilidad $1-o(1)$ en los sitios conservados del primer sorteo.

Para cada $v$, repartir el complemento de $X_v$ uniformemente al azar en las otras $v-1$ celdas, fijando tamaños entre piso y techo, de manera independiente entre etiquetas. Una celda alternativa de $v$ se corta con $X_w$ en una variable hipergeométrica de media
$$
 (\tfrac nv+O(1))\frac{|X_w|-|X_v\cap X_w|}{n-|X_v|}
   =\frac n{vw}(1+O(n^{-.005})).
$$
Para dos alternativas, fijar primero la de $w$, digamos $Y_w$. La misma fórmula usa $|Y_w|-|X_v\cap Y_w|$. En cuanto el cruce previo con $X_v$ cumple la estimación relativa anunciada, la media sigue siendo $(1+O(n^{-.005}))n/(vw)$ pues $1/v\le n^{-.368}$. En ambos casos las colas multiplicativas hipergeométricas con desviación relativa $n^{-.001}$ cuestan $2\exp(-\Omega(n^{.003}))$ a lo sumo. En el segundo paso se estima la probabilidad del fallo conjunto con el buen cruce previo, condicionando solo en $Y_w$. Se toma la unión sobre un número polinómico de pares.

Hay $(a+o(1))n$ sitios exclusivos de $P$, por las longitudes de sus clases y el exceso total. No pertenecen a ninguna distinguida de $T$. Por la misma concentración, cada alternativa de $q\in T$ contiene al menos $an/(2q)$ de estos sitios simultáneamente. Fijamos particiones con todas las garantías. Así su $h_q$ es al menos $1/2$ y ninguna alternativa entra en la lista. Eliminar las etiquetas de $T$ cuya distinguida no entra cuesta masa recíproca $o(1)$ por el argumento del §4 de D, que solo usa la pérdida. Denotemos este conjunto por $J$.

En los sitios conservados del primer sorteo $d/t$ está acotado, de modo que
$$
 \int_{\rm conservados}\frac{D_J}{t}\,d\mu
 \ll \frac{\sum sD_J}{V}
 \le \frac{n\sigma}{V}\sum_{q\in J}\frac1q=o(1).
$$
Por tanto $m=t-D_J$ tiende a infinito en probabilidad para $\mu$. Probar en (D4) las celdas distinguidas de $T,S$ da $\mathcal D_n(P)=o(1)$.

**Límite.** El ejemplo admite listas unitarias o vacías y multiplicidades lentas. No reproduce el paso prescrito de ninguna progresión, el error de una unidad para todos los pares alternativos ni la unicidad de ternas para todas las alternativas. Una prueba basada en alguna de esas propiedades aritméticas sobrevive a este control.
