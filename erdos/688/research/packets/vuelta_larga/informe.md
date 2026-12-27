# B-305 · Los productos de cierre de dos recorridos largos

Autor de IA Codex, `vuelta_larga`, lote 183. 27 de diciembre de 2026 UTC. Base de reserva `b17b42897a63ec0bd9b9151004423ed0c35797d5`, copia en `r20/vuelta_larga` con revisión `390ee34c6418cee67436f16c468867e2cee46da1`, versiones 114/13/234. Entrega de autor en prueba escrita.

## Planteamiento inicial

Para una clase por primo de $(n^{0{,}368},n^{0{,}369}]$ supongo que el exceso medio $w$ tiende a cero. Intento excluir el primer reencuentro tras una bifurcación en el recorrido de C.5 de la [lectura de B-299](../../reviews/lectura_mezcla/informe.md), para multiplicadores comunes anteriores al estado inicial y con $K^r$ mayor que el número de desplazamientos. Esto daría un margen fijo bajo $1/e$. El primer ensayo exige recuperar información simultánea de los dos últimos multiplicadores usando las incidencias de los productos de cierre. Una falsación debe distinguir las elecciones dependientes de cada prefijo de un producto fijado desde el principio. Detendré esta vía si obtengo el margen o aíslo el primer fallo con una prueba que determine qué información se pierde.

## 1. Resultado

La condición de [B-299, §7.6](../mezcla_planos/informe.md) cuenta representaciones del desplazamiento entero. Su [lectura, anexo C.5](../../reviews/lectura_mezcla/informe.md) descarta reencuentros en **posición** para $K^r=n^{\zeta'+o(1)}$ con cada $\zeta'<\xi$ fijo, usando un multiplicador de tamaño $n^\xi$. Aquí conservo los cambios disjuntos y la ley uniforme de C.5. Selecciono otras opciones de cambio y examino el primer reencuentro en **estado**, que incluye también la pareja. Uso dos multiplicadores. Obtengo los exponentes siguientes.

* Para cualquier $\zeta<2\xi-v/2$ descarto hasta $K^r=n^{\zeta+o(1)}$ los primeros reencuentros en estado entre recorridos con el mismo registro auxiliar. El registro tiene solo $n^{o(1)}$ valores. El conjunto de recorridos al que se aplica tiene probabilidad $1-o(1)$.
* Para cualquier $\zeta_1<3\xi/2-\rho$ descarto también los de hasta $K^{r_1}=n^{\zeta_1+o(1)}$ cuando el divisor común de (11) es $\le n^\rho$. Esta cuenta paga una vez por cada centro racional distinto.
* Para un desplazamiento fijo controlo el número de representaciones del conjunto anterior sin exigir el mismo estado final. La pérdida adicional en el exponente es tan solo $(3v-1)/2+o(1)$, con la cota de [B-253](../copias_filas/alcance.md).

Por ejemplo, con $\xi=0{,}26$, $\zeta=0{,}335$, $\rho=0{,}01$, $\zeta_1=0{,}379$ y $\Gamma=1{,}010$, quedan al menos $n^{0{,}012-o(1)}$ recorridos para un mismo desplazamiento, estado y registro. Desde un prefijo común no se pueden volver a unir en estado en los primeros $\lfloor0{,}335\log n/\log K\rfloor$ cambios. En los primeros $\lfloor0{,}379\log n/\log K\rfloor$ solo pueden hacerlo con un divisor común mayor que $n^{0{,}01}$. Para todo desplazamiento el tope de (15) es $n^{0{,}7285+o(1)}$ entre los recorridos conservados, frente al tope directo $n^{0{,}750+o(1)}$ por el último multiplicador tomando en el límite el exponente $0{,}26$.

El §7 construye en la banda auténtica una obstrucción al intento de seguir ahorrando por cada historia por separado. Una sola bifurcación y dos palabras fijas admiten $n^{v/2-o(1)}$ valores del penúltimo multiplicador con cierre. El ejemplo es local. La afirmación de masa procede de la prueba de los §§2–6. **Queda abierta la cota suficiente para mejorar $1/e$.**

## 2. Parámetros y orden de elección

Sean $u=0{,}368$, $v=0{,}369$, $P=n^v$, $I=[1,n]\cap\mathbb Z$. Fijamos una clase $a_p\bmod p$ por cada primo $p\in(n^u,P]$. Escribo $S_x$ para los primos incidentes en $x$, $D(x)=|S_x|$, $w=n^{-1}\sum_{x\in I}(D(x)-1)_+$ y $s=\sum_p1/p$. No exijo cobertura. Un estado es $(x,e)$ donde $e\subset S_x$ es una pareja no ordenada. Su producto es $M_e$. El número de estados en $I$ es
$$
 M_I=\sum_{x\in I}\binom{D(x)}2
 =\frac n2\left(s^2-\sum_p1/p^2\right)+O(P^2)
 =(s^2/2+o(1))n,\qquad s=\log(v/u)+o(1).                         \tag{1}
$$
La primera igualdad de recuento usa $n/M_e+O(1)$ por el resto chino. En cualquier intervalo de $R$ enteros se tienen por tanto $O(R+P^2)$ estados. La suma recíproca se puede obtener como en [B-258, §2](../paseo_doble/informe.md). Para recordarlo, $\pi(x)\ll x/\log x$ por las contribuciones de $(m,2m]$ al binomial central y suma diádica. En $\log(\lfloor x\rfloor !)$ se cuentan múltiplos de potencias primas. Quitar los suelos en los primos cuesta $O(x)$ y las potencias superiores cuestan $O(x\sum_{a\ge2}\log(a)/(a(a-1)))$. Comparando con la integral de $\log t$ sale $\sum_{p\le x}\log(p)/p=\log x+O(1)$ y se concluye por sumación parcial.

Supongo $w\to0$ a lo largo de una sucesión. Por (1) eventualmente $w>0$. Para constantes fijas tomo
$$
 \begin{gathered}
 v/2<\xi<1-2v,\qquad B=\lfloor n^\xi\rfloor,\qquad
 K=\lfloor\min(\log n,w^{-1/2})\rfloor,\qquad U=8K+10,\\
 \Gamma=2v+\xi+\epsilon,\qquad
 l=\left\lceil\Gamma\log n/\log K\right\rceil,\qquad
 r=\left\lfloor\zeta\log n/\log K\right\rfloor,\qquad
 r_1=\left\lfloor\zeta_1\log n/\log K\right\rfloor,\\
 \epsilon>0,\qquad 0<\zeta<2\xi-v/2,\qquad
 \rho\ge0,\qquad 0<\zeta_1<3\xi/2-\rho .
 \end{gathered}                                                        \tag{2}
$$
Aquí $K\to\infty$, $Uw\to0$, $l=o(\log n)$, $K^l=n^{\Gamma+o(1)}$. Uso un número lineal de opciones en el umbral de grado, frente al cuadrático del anexo C. Los exponentes comparan $K^r$ con el número de desplazamientos, cada vez con el $K$ de su recorrido.

1. Fijo las reglas de cambio en cada sitio conociendo las clases, antes de sortear la lista.
2. Sorteo uniformemente una lista de $l$ enteros positivos distintos en $[1,B]$. Una variante reparte el intervalo en $l$ ventanas disjuntas de tamaños que difieren a lo sumo en uno, fija una por tiempo y sortea independientemente dentro de cada una. Los resultados valen en ambos casos.
3. Independientemente, sorteo uniformemente un estado $(t_0,e_0)$ en $I$. Para $0\le i<l$ muevo por $t_{i+1}=t_i+b_iM_{e_i}$ y cambio en $t_{i+1}$ a $e_{i+1}$ por la regla del §3, con sorteos nuevos. Incluyo un cambio final solo para comparar estados.

La conclusión vale para una proporción $1-o(1)$ de listas, luego salvo probabilidad $o(1)$ de estados iniciales y en cada caso en un conjunto de recorridos de probabilidad $1-o(1)$. La excepción en el estado puede depender de la lista. Ningún multiplicador se escoge según el estado. Esta es la versión uniforme del intervalo de C.5, sin consultar primero una fila.

## 3. Centros racionales y elecciones de cambio

### 3.1. El coste de los centros altos

Incluyo todos los racionales $y=h/d$ reducidos con
$$
 |h|\le nP^2,\qquad 1\le d\le P^2,\qquad
 S_y=\{p:p\mid h-da_p\},\qquad \sigma_y=\sum_{p\in S_y}1/p .
$$
No puede incidir un primo del denominador. Dos centros distintos comparten a lo sumo seis primos, porque su producto divide el determinante no nulo de módulo $\le2nP^4<n^{7u}$ eventualmente. Para dos enteros de $I$ el tope es dos, por $n<n^{3u}$.

Se cumple uniformemente
$$
 \max_y\sigma_y=o(1),\qquad
 \sum_{y:\ |S_y|>\sqrt P}\sigma_y^2=o(1).                              \tag{3}
$$
En efecto, la subfamilia $S_y$ tiene segundo factorial medio $\sigma_y^2+O(n^{-u}+P^2/n)$ por (1). Fuera del posible sitio $y\in I$ su grado es $\le6$, por lo que su segundo factorial medio allí es $\le6w$. El sitio omitido cuesta $O(P^2/n)$. Esto prueba la primera cota.

Sea $J$ el número de centros con $|S_y|>\sqrt P$, $L$ su suma de grados y $m_p$ sus cuentas por primo. Por Cauchy,
$$
 L^2\le\pi(P)\sum m_p^2\le\pi(P)(L+6J^2),\qquad J\le L/\sqrt P .
$$
Como $\pi(P)=o(P)$, se deduce $L\ll\pi(P)$ y $J\ll\sqrt P$. En este conjunto los términos con $\sigma_y\le C n^{-u/2}$ suman en cuadrados $O(C^2\sqrt P n^{-u})=o(1)$ para $C$ fijo. En los restantes, de número $J'$ y suma $V$ de masas recíprocas, Cauchy ponderado da
$$
 V^2\le s(V+6n^{-u}(J')^2),\qquad J'\le n^{u/2} V/C.
$$
Con $C$ suficientemente grande sale $V=O(1)$ y se aplica la primera cota. Este doble corte permite usar $v/2$ en vez de $v-u/2$. Es una adaptación del recuento de [B-258, §7, (31)](../paseo_doble/informe.md).

Marco una pareja de primos si ambos pertenecen a algún $S_y$ de grado $>\sqrt P$. Por (3) la suma de $1/M_e$ en las parejas marcadas es $o(1)$. Por el resto chino el número de estados en $I$ con pareja marcada es $o(n)$, incluidos los redondeos $O(P^2)$.

### 3.2. Una columna cuyos predecesores comparten un primo

En cada sitio de grado $D\ge U$, numero temporalmente las etiquetas por $\mathbb Z/D\mathbb Z$. Dos copias de las parejas representan entradas y salidas. En la copia de entrada agrupo las parejas en estrellas de centro $i$ y hojas $i+a$ para $1\le a\le h_i$. Si $D=2m+1$ tomo $h_i=m$. Si $D=2m$ tomo $h_i=m$ para $0\le i<m$ y $m-1$ en el resto. Así cada pareja aparece una vez, incluida cada diametral en grado par. Al centro $i$ le asigno en la copia de salida la estrella de centro $i-1$ y hojas $i-1-b$ para $1\le b\le h_i$. También es una partición, pues los centros con hoja diametral son un traslado de los de la entrada.

Para cada $j=1,\ldots,K$ la regla número $j$ es
$$
 \{i,i+a\}\longmapsto\{i-1,i-1-b\},\qquad
 b=1+((a-1+j+1)\bmod h_i).                                           \tag{4}
$$
Es una permutación. En cada fila y columna da $K$ opciones distintas. Las dos parejas son disjuntas. Ningún centro puede ser hoja de la pareja opuesta por los rangos. Hojas iguales exigirían $a+b=D-1$, que en grado impar fuerza $a=b=m$ y en grado par exige $\{a,b\}=\{m-1,m\}$. Los giros de $2$ a $K+1\le h_i-2$ evitan las dos situaciones. En particular las preimágenes distintas de una columna tienen un primo en común.

En $4\le D<U$ uso una sola permutación que envía cada pareja a otra disjunta. Existe porque el grafo bipartito de las dos copias con aristas de disyunción es regular de grado $\binom{D-2}2>0$. Cada conjunto tiene al menos tantos vecinos como elementos contando aristas. Si un emparejamiento máximo deja una entrada sin pareja, las entradas alcanzadas desde ella por caminos alternados tienen todos sus vecinos emparejados de vuelta hacia ellas, sin usar la inicial. Esto contradice la cota de vecinos. En grados dos y tres uso la identidad. Se elige uniformemente uno de los índices admitidos.

Llamo **cambio marcado** a una transición disjunta que utiliza alguna pareja marcada formada por un primo entrante y uno saliente. En cada sitio elijo la numeración que minimice la suma sobre entradas de la probabilidad de cambio marcado. Si hay empate puedo resolverlo por orden lexicográfico. Con una numeración aleatoria cada pareja cruzada entre las cuatro letras de una transición disjunta tiene ley uniforme en las $\binom D2$ parejas. La cota por unión en sus cuatro posibilidades da
$$
 \sum_{x\in I}\sum_{e\subset S_x,\ |e|=2}
       \Pr(\text{cambio marcado}\mid x,e)\le
 4\#\{(x,e):x\in I,\ e\text{ marcada}\}=o(n).                          \tag{5}
$$
Aquí la entrada es anterior al cambio en $x$. Las opciones fijas de un sitio no tienen por qué distribuir uniformemente las parejas cruzadas. Solo se usa el promedio para elegir la numeración.

## 4. Masa, pausas y registro auxiliar

Trabajo en todos los estados de $\mathbb Z$. El traslado de cada pareja por $b_iM_e$ permuta su progresión completa. El cambio es una media de permutaciones en cada sitio. Por tanto las sumas por filas y por columnas son uno antes y después de cada operación y la probabilidad de cualquier estado nunca supera $1/M_I$, fijada la lista. Fuera de $I$ pueden usarse numeraciones arbitrarias. Los inicios en los últimos $R=\lceil l B P^2\rceil=o(n)$ enteros cuestan $O((R+P^2)/M_I)=o(1)$. Los descarto. Todos los rivales y prefijos desde los inicios restantes permanecen en $I$.

En cada tiempo, el coste en $I$ de $D<U$ es a lo sumo $nUw/(2M_I)=o(1)$ porque $\binom D2\le U(D-1)_+/2$ allí. El de un cambio marcado es $o(1)$ por (5). Por Markov la proporción de tiempos de cualquiera de estos tipos es $o(1)$ salvo probabilidad $o(1)$, con tolerancias deterministas. Exijo además que los dos últimos cambios sean de grado $\ge U$ y que el penúltimo no sea marcado. Esto también cuesta $o(1)$. En toda esta cuenta se han usado los estados con su multiplicidad por sitio.

Se puede pedir en **todos** los tiempos
$$
 D(t_i)\le n^{\delta_0}(\log n)^6,\qquad \delta_0=(3v-1)/2=0{,}0535.       \tag{6}
$$
Reconstruyo la entrada que uso de B-253. Para un bloque $(Q,2Q]$ hacia abajo desde $P$, truncado en $n^u$ si hace falta, hay $s_Q\ll Q/\log n$ primos, $Q\ge n^u/2$, $n<Q^3$ y $K_Q=\lceil n/Q^2\rceil\ge3\sqrt P$ eventualmente. Para su grado $d_Q$, [B-253, (1)](../copias_filas/informe.md) da $\sum_x d_Q(d_Q-1)\min((d_Q-2)_+,2K_Q)\le24s_Q^2\sqrt{s_QK_Q}$. Desde grado cuatro este sumando domina $3d_Q^2\min(d_Q,3\sqrt P)/8$. Para grados menores basta 27. La media del último producto sin $3/8$ es
$$
 \ll 1+(Q/P)^{3/2} n^{\delta_0}/(\log n)^{5/2}.
$$
La raíz cúbica de $z^2\min(z,3\sqrt P)$ es subaditiva, pues su cociente por $z>0$ decrece. Por el triángulo en norma tres y la suma geométrica, la misma media para $D$ es $O((\log n)^3+n^{\delta_0}/(\log n)^{5/2})$. Por el tope por estado, el coste de violar (6) es $o(1)$ incluso sumado en los $l+1$ tiempos. Para la exclusión en estado bastaría el corte $\sqrt P$ del §3.1, donde la suma de cuadrados de grados superiores es $\le L^2=O(P^2)$.

Al revelar un multiplicador, cada primo antiguo ajeno a la pareja actual exige a lo sumo un valor, porque $B<n^u$. Hasta el primer fallo de (6), una unión sobre tiempos y etiquetas cuesta $O(l^3 n^{\delta_0}(\log n)^6/B)=o(1)$ en cualquiera de las dos leyes de listas. Así, como en (R4), exijo
$$
 S_{t_{i+1}}\cap\bigcup_{h\le i} S_{t_h}=e_i\qquad(0\le i<l).             \tag{7}
$$
No se condiciona la ley de los próximos multiplicadores por el éxito futuro.

Registro el patrón de tiempos $i=1,\ldots,l$ con $D(t_i)\ge4$, llamados activos. Los demás son pausas en que se conserva la pareja. En cada tiempo activo que **sigue a un cambio marcado en el tiempo activo anterior**, registro además el índice utilizado en el cambio actual, junto con su posición. Hay $o(l)$ de estas anotaciones y a lo sumo
$$
                  4^l K^{o(l)}=n^{o(1)}                               \tag{8}
$$
registros. No he supuesto que la probabilidad de no encontrar nunca una marca tienda a uno.

Comprimo las pausas para comparar dos recorridos con el mismo registro. Al salir de cada tiempo activo la pareja se mantiene hasta llegar al siguiente tiempo activo. El multiplicador de ese bloque es la suma de los multiplicadores correspondientes. En una comparación se fija de antemano el patrón completo. Al exponer dos bloques sucesivos $a,b$ se tiene, para un valor prescrito de la suma de cada uno, probabilidad $\le 2l/B$ por bloque, revelando todos sus sumandos salvo el último. La cota para $b$ vale tras conocer todo el primer bloque. En efecto quedan al menos $B-l$ valores en la lista sin reemplazo o al menos $\lfloor B/l\rfloor$ en la lista de ventanas. Es lícito descartar después una realización que no sigue el patrón supuesto. No se sortea condicionando a que lo siga.

## 5. Qué se aprende de los dos últimos bloques

### 5.1. La cuenta por rival

Se muestrea un recorrido y se prueban rivales desde una bifurcación en un cambio activo, con la misma historia hasta elegir allí parejas distintas. Se considera el primer regreso a un mismo estado tras el cambio. Puede haber posiciones comunes antes. Durante una pausa común no se puede producir el primer regreso en estado, ya que el traslado sin cambio es inyectivo. En la llegada del primer regreso las dos parejas **entrantes** son distintas, pues si fueran iguales también coincidirían los estados al comienzo del bloque. En consecuencia el cambio de llegada usa índices distintos y tiene grado $\ge U$. Por la columna de (4) las dos entrantes comparten un primo $p$. Sus sitios de salida son distintos porque el multiplicador común es positivo. Hace falta al menos un bloque anterior después de la bifurcación. Por (8) el cambio activo inmediatamente anterior a la reunión no pudo ser marcado en el recorrido muestreado. De lo contrario el rival habría tenido que usar el mismo índice en el regreso.

Escribo los dos últimos bloques, sin poner la pareja saliente de la última llegada,
$$
 \begin{array}{lllll}
 (t,A)&\xrightarrow{\ a\ }& (x=t+aA,\ p q)&\xrightarrow{\ b\ }& z,\\
 (t',A')&\xrightarrow{\ a\ }& (x'=t'+aA',\ p q')&\xrightarrow{\ b\ }& z .
 \end{array}                                                          \tag{9}
$$
En las entradas de la tabla identifico cada pareja con su producto. Los cambios en $x,x'$ son disjuntos, así que $p\nmid AA'$. Se tiene
$$
              0\ne x'-x=t'-t+a(A'-A)=b p(q-q') .
$$
La misma tabla vale si solo se exige la última posición común y dos parejas entrantes distintas que se cortan, siempre que el cambio anterior del recorrido muestreado no fuera marcado. Esta versión se usará en el tiempo final.

Para $A=A'$ la diferencia $t'-t$ sería no nula y divisible tanto por $A$ como por $p$, imposible por $3u>1$. Para $A\ne A'$ defino el punto de intersección de las dos rectas
$$
           y=\frac{At'-A't}{A-A'}=t+A\frac{t'-t}{A-A'}.                \tag{10}
$$
Está en la caja del §3.1 incluso si cae fuera de $I$. Elijo cualquier primo $q_0$ de $A$ que no divida $A'$. Entonces $q_0$ no divide el denominador de (10) y $q_0\in S_y$ porque incide en $t$. Si $p\nmid A-A'$, la congruencia $t'-t\equiv a(A-A')\pmod p$ da $y\equiv x\pmod p$, luego $p\in S_y$. El cambio de $A$ a $p q$ no está marcado, de modo que $|S_y|\le\sqrt P$. Si $p\mid A-A'$ hay a lo sumo dos posibilidades por $P^2<n^{3u}$. Cada primo candidato exige una clase de $a$ por la incidencia en $t+aA$, y $lB<n^u$. En total hay **a lo sumo $\sqrt P+2$ valores** de $a$. Esta deducción no fija de antemano ni $p q$ ni $p q'$.

Es necesario elegir $q_0$ fuera de la pareja rival. Con $t=1,t'=14,A=13\cdot17,A'=13\cdot43$ se obtiene $y=-15/2$. Si las clases son las indicadas por las dos parejas, el primo 13 no incide en $y$. Con $a=2$ las posiciones 443 y 1132 admiten el mismo resto módulo 53, que sí se conserva en $y$. El argumento no requiere que los dos factores de $A$ sobrevivan a la reducción de la fracción.

Después de exponer $a$ basta exigir $b\mid |x'-x|$, como en (R5). Hay $n^{o(1)}$ posibilidades. En efecto para $m\le n^C$ con $C$ fijo el número de divisores es $O_\eta(n^\eta)$ para cada $\eta>0$. En primos suficientemente grandes se usa $j+1\le2^j\le p^{j\eta/C}$ y para los demás se paga una constante por primo. El coste para un rival prefijado hasta el comienzo de (9) es por tanto $n^{v/2-2\xi+o(1)}$.

### 5.2. Contar una sola vez por pendiente

Hay una mejora cuando se controla el factor que se simplifica en (10). Para los datos de (9) pongo
$$
 k=\gcd(|t'-t|,|A-A'|),\qquad
 \alpha=(t'-t)/k,\qquad d=(A-A')/k,\qquad
 g=\gcd(b,k).                                                         \tag{11}
$$
El signo de $d$ es libre. Así $x'-x=k(\alpha-ad)$ y $b/g\mid\alpha-ad\ne0$. Fijados $t,A$, el centro $y$ determina $\alpha,d$ salvo cambio simultáneo de signo. Si $g\le n^\rho$, una vez dados $y$ y $a$ hay a lo sumo $n^{\rho+o(1)}$ valores posibles de $b$ para **todos** los rivales que dan ese centro. Basta multiplicar divisores de $|\alpha-ad|\le n+lBP^2$ por enteros hasta $n^\rho$.

Fijo los datos previos a (9), incluidos los estados de $m$ rivales y el índice aleatorio que usará el recorrido muestreado al cambiar en $x$. Ese índice se puede sortear anticipadamente en $[1,K]$ e ignorar en cambios deterministas. Para cada $1\le a\le lB$ válido, el cambio en $x$ queda determinado. Conservo solo los cambios disjuntos y llamo $F(a)$ a sus dos etiquetas de salida. Son disjuntas entre valores de $a$, porque una etiqueta ajena a $A$ no puede acertar en dos de los $t+aA$ al ser $lB<n^u$. Hay a lo sumo $2lB$ etiquetas en su unión $V$.

Sea $\mathcal Y$ el conjunto de centros distintos de los rivales con $A'\ne A$, $J=|\mathcal Y|\le m$ y $L=\sum_{y\in\mathcal Y}|S_y\cap V|$. Por Cauchy y los seis primos comunes como máximo,
$$
     L^2\le |V|(L+6J^2),\qquad
     L\ll lB+\sqrt{lB}\,J.                                             \tag{12}
$$
Los pares $(a,y)$ con $p\nmid A-A'$ cuestan como mucho $L$. Los que usan un divisor de $A-A'$ cuestan a lo sumo $2m$ antes de agrupar. En este último caso todavía se tiene la cota de divisores en $b$ para cada rival. Así, con $g\le n^\rho$, la probabilidad condicional de alguno de los cierres es a lo sumo
$$
 n^{o(1)} B^{-2}\left(m+n^\rho(B+\sqrt B\,J)\right).                     \tag{13}
$$
La probabilidad es condicional a los datos ya expuestos y al índice del cambio en $x$, sin exigir todavía que se cumpla el patrón probado. Las estimaciones se aplican sumando sobre los valores posibles de $a$ y exponiendo después el bloque de $b$. Aunque el reparto de $b$ pueda depender de los sumandos individuales ya vistos, su cota puntual del §4 se mantiene. Si se permite un $g$ grande, el cociente deja de dar una lista corta común de $b$ por centro.

### 5.3. Unión en el orden de muestreo

Para ser precisos, fijo el patrón activo, la bifurcación y el tiempo del cierre. Expongo el camino sorteado y la lista hasta antes del bloque $a$, incluidas las decisiones de salida de $(t,A)$ en el sentido de que ya se conoce $A$. Los rivales posibles hasta $(t',A')$ se obtienen a partir del prefijo común eligiendo a lo sumo $K$ opciones por cambio activo. No se pagan los cambios del futuro. Si desde la bifurcación hasta la llegada de regreso hay a lo sumo $r$ bloques, hay a lo sumo $K^r$ rivales. Se puede ramificar ignorando las marcas y descartar luego los patrones incumplidos. La rama real se ha sorteado una sola vez. No se multiplica por el número de sus historias.

La unión del §5.1 cuesta
$$
       2^l l^2 K^r n^{v/2-2\xi+o(1)}=o(1).
$$
Para $r_1$ y $g\le n^\rho$ se emplea (13) con $J\le m\le K^{r_1}$ y el mismo factor $2^l l^2=n^{o(1)}$. Da $o(1)$ porque $\rho<\xi$ si se elige $\rho$ en el rango útil $\zeta_1\ge2\xi-v/2$ y $\zeta_1<3\xi/2-\rho$. Cuando $\zeta_1<2\xi-v/2$ se usa directamente el §5.1 hasta ese exponente. La cuenta cubre también un cierre como (9) en el tiempo final aun sin igualdad de las salidas, porque se pidió el penúltimo cambio no marcado. En ese caso no se exige que sea el primer encuentro en posición. Se consideran las bifurcaciones sin igualdad de estado antes de ese cierre.

## 6. Número de historias para un desplazamiento

Por las cotas anteriores y dos aplicaciones de Markov, primero sobre listas y luego sobre estados, se obtiene el orden de excepciones del §2. Para cada lista y estado conservados sea $\mathcal G$ el conjunto de historias que pasan las condiciones de masa y las exclusiones del §5.3. Su probabilidad condicional es $1-o(1)$. Cada historia de parejas en $\mathcal G$ utiliza al menos $(1-o(1))l$ veces $K$ opciones equiprobables. Por tanto
$$
 |\mathcal G|\ge n^{\Gamma-o(1)},\qquad
 \max_{d,e,\gamma}\#\{\text{historias de }\mathcal G:\ t_l-t_0=d,\ e_l=e,\ \text{registro}=\gamma\}
       \ge n^{\epsilon-o(1)}.                                         \tag{14}
$$
Para la segunda cota, los posibles estados finales caben en un tramo de $R$ enteros, con $O(R+P^2)=n^{2v+\xi+o(1)}$ estados por (1). Se usa (8). En la fibra de (14) las listas $e_0,\ldots,e_{l-1}$ ya son distintas por tener todas el mismo $e_l$. Cada sumando $b_iM_{e_i}$ identifica sus dos primos mayores que $n^u$, y el cociente identifica el tiempo por ser distintos los $b_i$. También son distintos los multiconjuntos de sumandos.

Para la cota superior olvido la salida $e_l$ y cuento secuencias distintas $e_0,\ldots,e_{l-1}$, como en B-299. A desplazamiento fijo y registro fijo, separo por el prefijo hasta $e_{l-r}$ inclusive. Hay a lo sumo $K^{l-r}$ prefijos. Dos extensiones distintas no se pueden reunir en estado en el tramo restante, pues su primera bifurcación queda a distancia menor que $r$ del final. Si tienen igual pareja entrante en $t_l$, también coinciden ya en el estado de $t_{l-1}$, imposible. Si tienen entrantes distintas con un primo común, se contradice la versión del §5.3 para el tiempo final. Las entrantes de estas extensiones son pues **disjuntas dos a dos**, aunque los estados finales puedan diferir. Por (6) hay a lo sumo $D(t_l)/2$ de ellas. Sumando en los registros,
$$
 \max_d\#\{(e_0,\ldots,e_{l-1})\text{ de }\mathcal G:\ t_l-t_0=d\}
 \le n^{o(1)} K^{l-r} n^{\delta_0}
 =n^{\Gamma-\zeta+\delta_0+o(1)}.                                     \tag{15}
$$
También se puede pedir la exclusión original en posición para cada exponente fijo menor que $\xi$ con coste $o(1)$. En la primera coincidencia la diferencia previa no nula exige que el último multiplicador la divida. Antes de revelarlo hay a lo sumo $K^{r'}$ posiciones alternativas para $r'=\lfloor\zeta'\log n/\log K\rfloor$, $\zeta'<\xi$, desde la bifurcación. La unión cuesta $l^2 K^{r'}n^{o(1)}/B$ con las dos leyes de lista. Esto recupera (R5) sin suponer que los cambios en dos posiciones distintas sean independientes. Se pueden tomar $\zeta'\to\xi$ desde abajo con lentitud suficiente para absorber ese $n^{o(1)}$ y los factores polilogarítmicos. Fijado el prefijo hasta $e_{l-r'}$ hay entonces a lo sumo una extensión de $e_0,\ldots,e_{l-1}$ por desplazamiento, lo que da el tope directo $n^{\Gamma-\xi+o(1)}$ tras añadir esta exclusión a $\mathcal G$.

La pérdida en (15) no se ha trasladado a todas las trayectorias sin recorte. Tampoco se ha restringido la prueba de probabilidad a un único registro, que podría costar casi toda la masa. Primero se retiene $\mathcal G$ y después se cuentan sus fibras.

### 6.1. Recuperar la elección después de la consulta

Se permite además el orden de [B-299, §§7.1 y 7.6](../mezcla_planos/informe.md) para una proporción $1-o(1)$ de listas. Pongo $H_0=\lfloor n^{0{,}48}\rfloor$, $Y_0=\lfloor n^{0{,}46}\rfloor$. La consulta $\omega=(j,y)$ tiene $j$ uniforme en los enteros desde $1-4H_0Y_0$ hasta $n+4H_0Y_0$ y cuatro coordenadas de $y$ que son diferencias de uniformes en $\{0,\ldots,Y_0-1\}$, todo independiente. Con $x$ uniforme en $\{0,\ldots,H_0-1\}^4$ pongo $w_\omega(t)=\Pr_x(j+x\cdot y=t)$. Cada estado inicial en $t$ recibe ese peso. Salvo probabilidad $o(1)$ la consulta es interior y la masa total $Z_\omega$ es $s^2/2+o(1)$ por (24) de B-299 aplicado a cada pareja y la cuenta de (1).

En efecto, para cada $t\in I$, cada $x,y$ utiliza exactamente un $j$ para dar ese $t$. Para cualquier función de fallo $0\le F(t,e,\boldsymbol b)\le1$ que no use $\omega$ se cumple
$$
 \mathbf E_\omega\sum_{(t,e):t\in I} w_\omega(t) F(t,e,\boldsymbol b)
  =\frac{1}{n+8H_0Y_0}\sum_{(t,e):t\in I} F(t,e,\boldsymbol b).
$$
Tomo la probabilidad condicional de no pertenecer al conjunto de historias anterior, incluyendo como fallo los inicios en el borde. Al promediar en la lista, el lado derecho es $o(1)$ por el intervalo uniforme. En las consultas buenas puedo dividir por $Z_\omega$ a coste acotado. Markov deja primero una proporción $1-o(1)$ de consultas, luego de listas y luego de estados iniciales con la ley normalizada de esa consulta. En cada uno queda probabilidad $1-o(1)$ de recorridos. Por tanto se puede elegir una lista buena después de la consulta, incluso para $\xi>0{,}202$. El argumento no requiere que todo desplazamiento sea menor que $H_0Y_0$. No se concluye para **toda** lista elegida después de ver la consulta.

También se puede mantener el tamaño original $\xi=0{,}1$ de B-299. En ese caso omito $r$ y (15), conservo (14) y la exclusión por (R5), y el §5.2 da la exclusión adicional para $0\le\rho<0{,}1$, $0<\zeta_1<0{,}15-\rho$. En efecto (6) permite (7) porque $\delta_0<0{,}1$, y en (13) con $J\le m\le n^{\zeta_1}$ los tres exponentes tras dividir por $B^2$ son negativos. Para $\Gamma=0{,}85$ quedan de nuevo $n^{0{,}012-o(1)}$ historias en (14).

## 7. Por qué el coste puntual de (9) puede ser grande

Doy un ejemplo para el intento de demostrar una cota mejor en cada prefijo por separado. Uso $v/2<\xi<1-2v$, $B=\lfloor n^\xi\rfloor$, cualquier entero $2\le K\le\log n$, $U=8K+10$ y
$$
     c=\lfloor B/3\rfloor,\qquad b=2c,\qquad
     H=\lfloor\sqrt P/(\log n)^2\rfloor .
$$
Para todo $n$ suficientemente grande hay una asignación de **toda la banda**, un mismo estado inicial y dos palabras de índices fijas en (4) que se bifurcan tras el primer movimiento de la lista $(1,c,a,b)$ y se reúnen por primera vez en estado al final, para al menos $H$ valores distintos de $a$. Las listas son admisibles en el muestreo sin reemplazo. Se puede tomar $1<a\le B/5<c<b$. Se cumple (7), los cuatro cambios tienen grado $U$ y no hay centros racionales de la caja del §3.1 con grado superior a $\sqrt P$.

### 7.1. Tres diferencias ligadas

Necesito un bloque $(Q,2Q]\subset(n^u,P]$ con $Q\asymp P$ y $\gg P/\log P$ primos. Para ver su existencia, $\binom{2m}m\ge4^m/(2m+1)$ y la contribución de cada primo al logaritmo es $\le\log(2m)$ por los pisos de las potencias. Por ello $\pi(P)\gg P/\log P$. Por la cota superior del §2, bajando un número fijo suficiente de intervalos diádicos desde $P$ se obtiene tal bloque. Lo divido por cardinal en cinco grupos disjuntos comparables. Los reservo para productos, para las letras $q$, para las letras $r$, para las letras $C,p$ y para relleno.

Sean $A$ los productos de dos primos distintos del primer grupo, sin orden. Considero el mapa
$$
                (A,q,r)\longmapsto(A-2c q,\ 2q+r).
$$
Hay $\gg P^4/(\log P)^4$ entradas y $O(P^3)$ imágenes porque $c=o(P)$. Por Cauchy hay $\gg P^5/(\log P)^8$ pares ordenados de entradas con la misma imagen, descontando también las $O(P^4)$ diagonales. Satisfacen
$$
       A-A'=b(q-q')=c(r'-r),\qquad r'-r=2(q-q').                      \tag{16}
$$
Alguna diferencia $\lambda=q-q'\ne0$ da $\gg P^4/(\log P)^8$ pares. Como para ella hay $O(P^2)$ pares de productos y $O(P)$ pares de letras $r$, existen $\gg P/(\log P)^8$ pares $q,q'$ de esa diferencia. Fijo una pareja de productos y una pareja $r,r'$ para (16). Los productos son coprimos. Un factor común dividiría $b\lambda$, imposible por $b<Q$ y $0<|\lambda|<Q$. Se pueden elegir muchos pares $q,q'$ sin repetir letras, pues cada letra participa en a lo sumo dos pares de diferencia fijada.

Del cuarto grupo tomo un intervalo de longitud $\lfloor B/5\rfloor$ con $\gg B/\log P$ primos del grupo, por promedio. Sea $C$ el mayor. Los demás dan $p=C-a$ con $1<a\le B/5$ tras omitir la posible diferencia uno. En particular $a,c,b,1$ son distintos y sobran candidatos frente a $H$.

### 7.2. Una sola asignación

Fijo $s_0=\lfloor n/4\rfloor$, y defino
$$
 t=s_0+cCr,\qquad t'=s_0+cCr',\qquad
 Y=t+CA=t'+CA' .
$$
La última identidad usa (16). Asigno $C,r,r'$ a la clase de $s_0$, los factores de $A,A'$ a la de $Y$, y selecciono $H$ primos $p=C-a$ para la clase de $Y$, omitiendo divisores de $Y-s_0$. Solo se excluyen $O(1)$ porque el entero es positivo y de tamaño polinómico. Para cada uno pongo
$$
 x_a=t+aA,\qquad x'_a=t'+aA',\qquad
 z_a=x_a+b p q=x'_a+b p q'.                                           \tag{17}
$$
Se usan $q,q'$ propios de cada $a$ con diferencia $\lambda$. Se les asignan las clases de $x_a,x'_a$, respectivamente. En efecto $Y-x_a=pA$, $Y-x'_a=pA'$ y $x'_a-x_a=p(A-A')$. Los primos $p,q,q'$ aciertan todos en $z_a$. Los sitios $s_0,t,t',x_a,x'_a$ son distintos. Para la distinción entre ramas se usa $pA\ne p'A'$ por factorización, y $Y-t=CA$, $Y-t'=CA'$ cumplen la misma exclusión. Las posiciones visitadas son interiores porque los desplazamientos totales son $O(BP^2)=o(n)$. El centro $Y$ puede estar fuera de $I$.

Detallo cómo evitar accidentes al elegir $q,q'$. Evito letras ya usadas y exijo que sus clases no incidan en $s_0,t,t'$. Esto retira como mucho $O(H)$ parejas por paso, por el número acotado de factores grandes de cada diferencia no nula y la diferencia fija $\lambda$. Exijo que $z_a$ sea distinto de todos los $s_0,t,t',x_j,x'_j$ y de los cierres ya elegidos. Cada igualdad excluye a lo sumo un $q$. Evito que $C,r,r'$ acierten en $z_a$. En cada caso $b p$ es invertible módulo el primo comprobado y el intervalo de las letras tiene longitud menor que él. El coste sigue siendo $O(H)$, menor que las opciones de (16).

Elijo ahora una pareja inicial $e_0$ de dos nuevos primos del grupo de relleno para la clase de $s_0$ y pongo $t_0=s_0-M_{e_0}$. Evito que sus letras acierten en los demás sitios ya fijados, retirando divisores grandes de $O(H)$ diferencias no nulas. Tras elegir la primera letra, evito en la segunda que cualquier primo ya asignado acierte en $t_0$, prohibiendo una clase por primo. Otra vez se retiran $O(H)$ posibilidades, pues la primera letra es invertible en todos los módulos anteriores. El salto de multiplicador uno lleva de $t_0$ a $s_0$.

En cada posición de cambio añado etiquetas propias hasta grado $U$. Es posible porque antes del relleno, aparte de los dos primos de $e_0$, las etiquetas asignadas se reparten entre $C,r,r'$, los divisores de $A,A'$ y los $p$ que comparten el centro $Y$, y las letras $q,q'$ con sus propias clases. En concreto, en $s_0,t,t'$ hay como máximo cinco etiquetas por las exclusiones anteriores. En $x_a$ solo los factores de $A$ y $p$ pueden acertar de las etiquetas del centro, por $Y-x_a=pA$. De las letras $q$ solo la propia puede acertar allí, porque $x_a-x_j=(a-j)A$. Para excluir aciertos de otras letras $q'$ en $x_a$ y simétricamente de $q$ en $x'_a$, añado ya en su elección la exclusión de todas las diferencias con los $x_j,x'_j$ ajenos a su posición de asignación. Para los $z_a$ añado asimismo las exclusiones entre cierres y letras de otros índices, en ambos sentidos. Cada cierre ya fijado impone a las nuevas letras solo divisores de diferencias no nulas. Cada letra antigua exige al nuevo cierre evitar una clase por ser $b p$ invertible. Todas estas exclusiones adicionales cuestan $O(H)$ por paso. En $z_a$ inciden las tres letras $p,q,q'$ y como mucho cuatro del conjunto asignado a $Y$ en total, por $|Y-z_a|\ll P^3$, no nulo ya que $A\ne bq$. Por tanto sobran plazas en cada sitio. Cada etiqueta de relleno se elige evitando que acierte en cualquier otro sitio de la tabla, mediante los divisores de sus diferencias. Hay $O(HU)=o(P/\log P)$ etiquetas usadas en total.

Completo todas las demás clases de la banda evitando las $O(H)$ posiciones fijadas. Para impedir nuevos centros altos puedo hacerlo al azar, independientemente por primo y de modo uniforme entre las clases permitidas. En un racional de la caja de §3.1 cada primo nuevo tiene probabilidad $\le2/p$ de incidir. El número esperado de aciertos nuevos es $O(1)$ y la esperanza de dos elevado a su número es $\le\prod_p(1+2/p)=O(1)$. Hay solo un número polinómico de racionales. Por Markov y unión puedo exigir menos de $\sqrt P/2$ aciertos nuevos en todos ellos. Los ya fijados son $o(\sqrt P)$, así que no hay ninguna pareja marcada. Cualquier numeración minimiza (5).

Se puede exigir a la vez que $w$ esté separado de cero. Para cada $x\in I$ sean $\beta_p(x)$ las probabilidades de los nuevos aciertos y $s_x$ su suma. La media de $s_x$ es $s+o(1)$ por el tamaño $n/p+O(1)$ de cada clase y porque las etiquetas ya usadas tienen masa recíproca $o(1)$. Al ser $s_x\le 2s$, una fracción positiva de sitios cumple $s_x\ge s/2$. En ellos la probabilidad de exactamente dos aciertos nuevos es al menos
$$
 \prod_p(1-\beta_p(x))\sum_{p<q}\beta_p(x)\beta_q(x)
 \ge e^{-4s}(s_x^2-o(1))/2 ,
$$
usando $\max_p\beta_p(x)=o(1)$. Por tanto la esperanza de $w$ está separada de cero. Como $w\le s+o(1)$, también es posible esa separación en alguna realización sin centros altos.

### 7.3. Reglas y primer fallo puntual

En $s_0$ las dos salidas son $\{C,r\},\{C,r'\}$. En $t,t'$ salen las parejas de productos $A,A'$. En $x_a,x'_a$ salen $\{p,q\},\{p,q'\}$ y en $z_a$ ambas entradas se mandan a una misma pareja de relleno. Todas las transiciones respetan la disyunción. En (4) basta usar $i=0$, con hoja de entrada 1 y hojas de salida 3 y 4 en la bifurcación, hoja de entrada 1 y salida 3 en los cambios intermedios, y hojas de entrada 1 y 2 con la misma salida 4 al finalizar. La numeración se fija en los sitios, sin cambiarla al cambiar de lista. Las palabras de índices son $(1,1,1,2)$ y $(2,1,1,1)$.

La propiedad (7) vale también en el último sitio. En cada pareja de sitios consecutivos no puede sobrevivir una tercera etiqueta. En $s_0$ solo están las letras de $e_0$, $C,r,r'$ y relleno propio. En $t$ están $C,r$, los factores de $A$ y relleno propio, y análogamente en $t'$. En $x_a$ no reaparecen $C,r$ porque $x_a-t=aA$ ni $r'$ si lo excluimos al seleccionar $p$, lo que cuesta a lo sumo un $a$ por la congruencia $s_0\equiv t+aA\pmod{r'}$. Hago la exclusión simétrica en $x'_a$ al elegir $p$. En $z_a$ se excluyeron $C,r,r'$ y los factores de $A$ no pueden sobrevivir desde $x_a$ al lado de $p,q$, ni los de $A'$ desde $x'_a$. Se evitó también todo nuevo acierto de $e_0$ y de las etiquetas de relleno.

Aquí $k=|A-A'|$ en (11), $g=b$, y el centro común de (10) es $Y$. Para esos estados previos y palabras fijas, las dos últimas entradas uniformes distintas sin reemplazo, tras fijar $1,c$, dan probabilidad al menos
$$
                 H/((B-2)(B-3))=n^{v/2-2\xi-o(1)}                      \tag{18}
$$
de reencuentro. Se alcanza el exponente del §5.1. El primer fallo al exigir una segunda unicidad es que $p$ varía con $a$ y el factor cancelado $k$ ya contiene $b$. La disyunción de etiquetas de los diferentes $x_a$ no suprime ninguno de esos $a$.

El ejemplo no realiza una sucesión con $w\to0$. Solo se acredita un origen y un prefijo de multiplicadores. No representa una fracción positiva de los estados ni de los prefijos de la ley de C.5 y no refuta una estimación promediada en esa ley. Su función es precisar el alcance de una cota **uniforme por rival**.

## 8. Consecuencia y relevo matemático

Por (14) hay más historias que estados finales disponibles incluso admitiendo el registro auxiliar. Para una contradicción bastaría que, en masa fija de listas y luego de estados iniciales, la multiplicidad dentro de $\mathcal G$ por estado y registro fuese $\le n^{\epsilon-\eta}$ para alguna $\eta>0$. Bastaría también llevar la exclusión hasta una potencia estrictamente mayor que $2v+\xi$ con $l$ ajustado por (2). El exponente obtenido sin la restricción de (11) es menor que $0{,}3395$ al crecer $\xi$ hasta $0{,}262$. En esa misma escala los desplazamientos se acercan a exponente uno. El caso de (13) tampoco llega al umbral. No deduzco de estas estimaciones una nueva cota para $w$.

Si se excluyera $w\to0$ para asignaciones de toda la banda en cualquier sucesión, habría $\omega>0$ con $w\ge\omega$ eventualmente para toda asignación, por extracción. La franja está por encima de $1/e$ por la suma de los términos de la serie de $e$ hasta $1/6!$. Para $c_*=\exp(-1-\omega/2)$ la capacidad de los primos en $(n^{c_*},n]$ es $\le(1+\omega/2+o(1))n$ por la cuenta de §2 y $\pi(n)=o(n)$. El exceso no disminuye al añadir clases. Restar $\omega n$ dejaría huecos y daría $\limsup\varepsilon_n\le c_*<1/e$. Esta implicación se mantiene condicional. No resuelve las partes I ni II.

**Primer ensayo pendiente.** Medir el caso $g>n^\rho$ antes de sumar en las historias. Para dos rivales en un centro común de (10), los dos valores $t'_j-t$ de sus diferencias, al exponer el bloque inmediatamente anterior, tienen forma $u_j+c v_j$. Su máximo común divisor divide $u_1v_2-u_2v_1$. Si este entero no se anula y el divisor es coprimo con algún $v_j$, cada divisor candidato obliga a una clase de $c$. Quedan las pendientes ya iguales antes de ese bloque y los divisores heredados simultáneamente por los $u_j,v_j$. El ensayo sería acotar en media la masa de esos divisores heredados entre los rivales que dan un mismo centro con muchos $a$, en vez de pedir una cota por rival que (18) impide. El argumento del determinante por sí solo no controla esas dos excepciones.

## 9. Fuentes, comprobaciones y entrega

La idea de conservar los productos de cierre incidentes y probar dos ventanas comunes procede del orquestador. El antecedente para las listas y la cuenta de ramas es B-299 de `mezcla_planos`, con el recorte por emparejamientos y el orden uniforme de C.5 de `lectura_mezcla`. Rehice las cuentas de las columnas, el borde y (R5). Las estrellas, los registros, el uso de centros en (9)–(13) y la construcción de (16)–(18) son las aportaciones de esta entrega. He usado el recuento de clases y la idea del corte de etiquetas por centro de `paseo_doble`, con otra banda y otras alturas, y el límite de ternas recortadas de `copias_filas` con su alcance adoptado. B-292 fija la fila antes del módulo y B-298 trabaja con matrices de desplazamientos. Sus alcances son antecedentes de comparación, sin usar sus estimaciones como premisas.

Leí las fuentes de la ficha y las demostraciones utilizadas, incluido el informe de B-253. La lectura del catálogo fuera de la ficha, de otros relevos, del diario, de los intentos históricos y de los programas ajenos fue parcial. Consulté AGENTS.md, autoresearch.md, el procedimiento, el estado, el obstáculo y las asignaciones. No se repitió el sorteo. Git sin remoto, con `main` coincidente con la copia al comienzo. En un cotejo al cierre `main` estaba en `7a3dfed61b3545b14439d843f8a4ac481fdf39c0`, versiones 115/14/240, sin cambios en B-305, las fuentes ni los controles utilizados. El nuevo estado de B-303 y el giro de prioridades hacia los certificados finitos no cambian estas premisas.

Huellas SHA-256 en la copia examinada, con rutas desde la raíz.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
14b2366260a7bfc5b8e24e902be654c312724dd4c427d023fd39e7410bb13fa7  research/packets/mezcla_planos/alcance.md
cb322303081b68f3dc2f761a93f56712cf1e051573a254a7573a2f93a1546e70  research/packets/mezcla_planos/informe.md
2681dbae85d226ebf42be2550b61652630f69602fadfb05f9d19908287ee3b2b  research/reviews/lectura_mezcla/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
c8715ad9bc84e0d36d9acdab26a1c45351654ecddee5afe92f5172f63292ea1f  research/packets/entropia_p/alcance.md
c1ff5fce3a4d08854eba74c42666b9667ca9e254d4ca2c821df5c4c526d7c162  research/packets/fases_por_pareja/alcance.md
9936a9fb5c726392609408aa0926c52302cdbe29465c2969ce46f992fb815800  research/packets/paseo_doble/informe.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
b8ad3d18cb07cdaca45d8ab6f8eb58b0e91cba6116e027c343ef90bbf8932615  research/packets/mezcla_planos/verificar.py
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
c56bd96953314556d0cefb8b714ebcbb29d8b6f0ab35b14de4ee885c51c621d0  research/packets/entropia_p/verificar.py
6854225806ee3d66e5b5a611016301d6eb229087a2687e18cf1feb2783136269  research/packets/fases_por_pareja/verificar.py
ba3a12bbbb76ede4260d8ccecc861e739f8d59cb96f14c6ea93e3d3551fe50a6  research/packets/paseo_doble/verificar.py
463c595ba0e2e2dcb38279c8ffddc09a8953cfde9fd7e9f2f905c29b9fc7fa10  research/reviews/lectura_mezcla/control.py
124d3431354ee8315709455e15d77451fcbda6cd3e0ddcbf2a5d97d13cdfe750  research/packets/vuelta_larga/verificar.py
~~~

Linux x86_64, Python 3.12.14 y Git 2.56.1. Órdenes equivalentes desde la raíz de la copia.

~~~sh
for f in research/packets/{mezcla_planos,copias_filas,entropia_p,fases_por_pareja,paseo_doble,vuelta_larga}/verificar.py research/reviews/lectura_mezcla/control.py
do
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/vuelta_larga --allow-no-receipt --strict-warnings
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
git diff --check
git diff --no-index --check /dev/null research/packets/vuelta_larga/informe.md
git diff --no-index --check /dev/null research/packets/vuelta_larga/verificar.py
~~~

En los siete programas obtuve códigos 0, 0, 10, 10, marcadores de éxito y detección de la mutación, salidas idénticas byte por byte al optimizar y sin diagnósticos en stderr. Se usaron límites de ocho segundos y 2 000 000 000 bytes por ejecución. En una serie del control propio se midieron 2,275 y 2,752 segundos en los positivos y 20 968 KiB de memoria residente máxima de las cuatro ejecuciones. La compuerta del paquete pasó con cero errores y cero avisos. El control público de esta copia contó 2708 archivos, 487 módulos, 286 lemas y objetivos, 163 investigaciones y 3 reservas. El control de espacios de Git no dio diagnósticos, incluidos los dos archivos nuevos cotejados con el archivo vacío.

~~~text
CONTROL_OK (19669, 6300, 3240) (127, 711112, 3424) (248, 288, 1, 8928, 11232, 8352) (77, 2430) (1565, 48) (9, 31, 704, 985391759657538170590)
VIOLATION: etiqueta 13 perdida al reducir -15/2
~~~

* Se verifican 19 669 congruencias con denominador invertible, 6300 excepcionales y 3240 comparaciones con un primo entrante compartido. La mutación exige conservar incluso el factor compartido en (10) y fracasa en el ejemplo de 13.
* En las estrellas se contrastan 127 combinaciones de grado y número de giros, con 711 112 aristas. Al renumerar cuatro letras en 13 hay 3424 asignaciones con alguna de las cuatro marcas ensayadas. La cuenta con multiplicidad se coteja con la media que justifica (5).
* En 248 centros sintéticos hay 288 incidencias con las hojas consideradas y a lo sumo una etiqueta común. Para la reducción del divisor se recorren 8928 casos con $g\le2$ y 11 232 con $g>2$, con 8352 repeticiones que se ahorran en el primer grupo. Esta prueba algebraica no exige productos semiprimos. El control de consulta usa 30 vectores de ensayo, fijos al recorrer $j$. Cada uno de 77 sitios recibe 2430 copias en total. El de dos bloques cuenta 1565 ternas de prefijo y sumas con multiplicidad máxima 48 en las listas de cinco entre nueve.
* Para $n=10^{19}$, $B=45\,144$, $K=2$ y $c=15\,048$ se prueban dos ramas reales de (17) para nueve valores de $a$, sobre 31 sitios y 704 primos. Se comprueba la banda por potencias enteras. Hay un centro exterior $Y=985391759657538170590$. Se verifica (7), se siguen los índices de (4) en ambas ramas y se contrasta el primer regreso a estado con $g=b$. Los primos restantes pueden evitar las 31 posiciones, al ser menos posiciones que residuos. No se enumeran todas las clases de la banda ni todos los centros altos en esa muestra.

Estos cálculos discriminan errores finitos. La prueba asintótica es escrita y de autor, pendiente de revisión independiente. No se ejecutó Lean ni se modificó el estado del proyecto.
