# Levantar a varias filas la ley de dos emparejamientos

27 de diciembre de 2026. Relación con la [barrera de Lovász](delsarte.md). La demostración llega a una cantidad logarítmica de filas, insuficiente para resolver 810. El interés es que se preserva, salvo un error exponencialmente pequeño, la ley concreta de **cada** pareja con norma no trivial $O_d(1/n)$. Se obtiene también una formulación mediante acoplamientos de tipos que puede usarse con leyes distintas de la de producto.

## 1. Objetivo de consistencia

Sea $0<d<1/2$ fijo y $s=\lfloor dn\rfloor$. Cada fila es un emparejamiento $M_i:D_i\to C_i$ de tamaño $s$ entre dos conjuntos $Y,Z$ de tamaño $n$. Para cada pareja de filas distintas queremos que no haya arista común ni camino alternante de cuatro pasos, incluido el caso de cierre en un ciclo. Es una condición más fuerte que la de 810.

En [delsarte.md](delsarte.md) se construye una ley $\mu_2$ sobre dos filas compatibles de este modo. Se toman sus dos dominios y sus dos paletas independientes uniformes. Si $p=|D_i\cap D_j|$, $q=|C_i\cap C_j|$, se eligen dos números $H_{ij},H_{ji}$ independientes de ley hipergeométrica con población $s$, $q$ elementos marcados y muestra de $p$. Se condiciona por $H_{ij}+H_{ji}\le\min(p,q)$ y se toman uniformemente dos emparejamientos compatibles con esos datos. El valor $H_{ij}$ cuenta las aristas de $M_i$ dentro del rectángulo $(D_i\cap D_j)\times(C_i\cap C_j)$.

**Proposición.** Existen constantes $c_d,\gamma_d>0$ tales que, para $n$ suficientemente grande y $2\le k\le c_d\log n$, hay una ley sobre $k$ emparejamientos compatibles dos a dos que verifica las dos propiedades siguientes.

* Para cualquier $i\ne j$ la ley de $(M_i,M_j)$ tiene distancia en variación total a $\mu_2$ a lo sumo $\exp(-\gamma_d n^{1/5})$.
* La ley conjunta de los $2k$ conjuntos $D_i,C_i$ y los $k(k-1)$ conteos $H_{ij}$ difiere en esa misma cota, ajustando la constante si hace falta, de tomar los conjuntos independientes uniformes y los conteos condicionalmente independientes con las leyes hipergeométricas indicadas.

Es importante la distinción con las construcciones de emparejamientos inducidos. En éstas los conteos interiores $H_{ij}$ son cero. Aquí son típicamente $d^3 n+o(n)$. El orden logarítmico de las filas por sí mismo no constituye una mejora frente a los tamaños de las construcciones de emparejamientos inducidos.

## 2. Tipos en los dos lados

Fijamos $d<a\le 1/2$. Se toman $D_i,C_i$ independientes y uniformes de tamaños $s$. En cada punto $y\in Y$ se consideran los índices $i$ incidentes, es decir, $y\in D_i$. Sobre cada pareja de ellos, independientemente, se escribe una flecha en un sentido con probabilidad $a$, una en sentido contrario con probabilidad $a$ y ninguna con probabilidad $1-2a$. Se procede igual, independientemente, sobre cada $z\in Z$ usando las paletas $C_i$.

Para un índice $i$ incidente en un punto $w$, su tipo en ese punto es una palabra $u^i(w)\in\{0,1,2\}^{[k]\setminus\{i\}}$. La letra correspondiente a $j$ es cero si $j$ no es incidente, dos si hay flecha $i\to j$ y uno si $j$ es incidente pero no hay tal flecha. Diremos que $u,v$ son compatibles si, en cada coordenada, al menos una letra es cero o ambas son dos.

**Observación.** Basta que cada $M_i$ empareje puntos de tipos compatibles. En efecto, si $(y,z)$ es una arista de $M_i$ con $j$ incidente en ambos extremos, se exige la flecha $i\to j$ en los dos puntos. Una arista de $M_j$ dentro del mismo rectángulo de incidencias comunes exige $j\to i$ en ambos extremos. Tales aristas no pueden tener extremo común. Esto prohíbe tanto una arista repetida como las dos aristas centrales de un camino alternante de longitud cuatro, aun cerrado.

## 3. Una tabla de transporte con holgura

La ley de una letra en el modelo independiente de cada incidencia con probabilidad $d$, condicionando que $i$ sea incidente, es
$$
 \pi=(1-d,\ d(1-a),\ da).
$$
Las letras son independientes en este modelo. Usaremos la siguiente matriz conjunta de dos letras de marginales $\pi$:
$$
 Q=\begin{pmatrix}
  (1-d)^2&d(1-a)&d(a-d)\\
  d(1-a)&0&0\\
  d(a-d)&0&d^2
 \end{pmatrix}.
$$
Su soporte son precisamente las parejas compatibles de letras. En particular, la probabilidad de dos letras no nulas es $d^2$.

Sea $\lambda$ el mínimo de $1/3$ y las entradas positivas de $Q$, y tomemos $c_d=1/(10\log(1/\lambda))$, fijando por ejemplo $a=(d+1/2)/2$. Si $k\le c_d\log n$, el número de tipos es a lo sumo $n^{1/10}$ y la masa de cada pareja permitida de tipos bajo $Q^{\otimes(k-1)}$ es al menos $n^{-1/10}$.

Para cada fila $i$ llamamos $L^i_u,R^i_u$ a los números de elementos de $D_i,C_i$ de tipo $u$ y $w_u$ a la masa de ese tipo bajo $\pi^{\otimes(k-1)}$. Salvo un suceso de probabilidad $\exp(-\Omega_d(n^{1/5}))$, simultáneamente
$$
 |L^i_u-sw_u|,\ |R^i_u-sw_u|\le 2n^{3/5}.
 \tag{1}
$$
Se puede probar primero en el modelo de incidencias independientes de probabilidad $d$. Los conteos de tipo son binomiales de media $ndw_u$, para cada $i,u$ fijo. La cota de Hoeffding y la unión sobre los tipos y filas dan el error indicado. Condicionar a que los $2k$ tamaños sean $s$ cuesta sólo un factor $\exp(O_d(k\log n))$, por la probabilidad de un valor binomial a distancia a lo sumo uno de la media. Con ello obtenemos el modelo anunciado y (1).

Sorteamos $H_{ij}$ para todas las parejas ordenadas de filas distintas, condicionalmente independientes dados dominios y paletas y con las leyes de la sección 1. Por concentración hipergeométrica de las intersecciones y luego de los conteos, con el mismo orden de error,
$$
 |H_{ij}-sd^2|\le C_d n^{3/5}\quad(i\ne j).
 \tag{2}
$$
En adelante condicionamos por el éxito simultáneo de (1) y (2).

## 4. Redondeo y ajuste exacto

Fijemos $i$. Queremos una tabla entera $F_{uv}$ con sumas de filas $L^i_u$, sumas de columnas $R^i_v$, soporte en parejas compatibles y, para cada $j\ne i$,
$$
 \sum_{u_j=v_j=2} F_{uv}=H_{ij}.
 \tag{3}
$$
Se empieza por la tabla real $sQ^{\otimes(k-1)}$. Denotemos por $0$ el tipo todo nulo. Para $u,v$ ambos distintos de $0$ tomamos la parte entera inferior. Completamos las entradas $F_{u0}$ y $F_{0v}$ con $u,v\ne0$ mediante las sumas exigidas y después $F_{00}$, que queda determinada consistentemente por la igualdad de los dos totales $s$.

Los ajustes en una fila o columna no nula tienen tamaño $O(n^{3/5}+n^{1/10})$ por (1) y el número de redondeos. En $F_{00}$ el coste es $O(n^{7/10})$ sumando esas pérdidas. Todas las entradas admitidas eran inicialmente al menos $s n^{-1/10}=\Omega_d(n^{9/10})$. Las filas y columnas del tipo nulo sólo tocan entradas admitidas. La tabla sigue siendo no negativa, y las entradas admitidas conservan al menos la mitad de su masa inicial para $n$ grande.

En (3) sólo intervienen posiciones que se redondearon a la baja. El error respecto a $sd^2$ en cada tal suma es a lo sumo $n^{1/5}$. Para corregirlo al objetivo (2), sea $e_j$ el tipo con única letra no nula un dos en $j$. Para aumentar la suma en una unidad añadimos uno en $(e_j,e_j),(0,0)$ y quitamos uno en $(e_j,0),(0,e_j)$. Para disminuirla se emplea el movimiento inverso. Se preservan las sumas de filas y columnas y no cambia ninguna suma correspondiente a otro índice. El coste total de todas las correcciones es $O_d(k n^{3/5})=o(n^{9/10})$, por lo que queda una tabla de enteros no negativos con todas las propiedades anunciadas.

Tomamos uniformemente una biyección $M_i$ que realice esa tabla de tipos. Es posible separando cada clase de cada lado en trozos con los tamaños de las entradas y emparejando los trozos correspondientes. Se pueden tomar las elecciones independientes dadas las tablas y los tipos. Por la observación de la sección 2, todos los emparejamientos son compatibles. Por (3) los conteos interiores son los sorteados.

## 5. Comparación de las leyes

Para una pareja $i,j$ y una vez fijados sus dos dominios y paletas y los conteos $h=H_{ij},h'=H_{ji}$, el grupo que preserva los cuatro conjuntos en las dos partes es transitivo sobre las parejas compatibles con esos datos. Para comprobarlo se miran los componentes de la unión como caminos con aristas marcadas $i,j$. Cada arista interior es el centro de un camino de longitud tres. Hay $h,h'$ de esos caminos según la marca central. Hay $p-h-h'$ caminos de longitud dos con centro en $Y$ y $q-h-h'$ con centro en $Z$. El número de componentes de una sola arista de cada marca queda determinado por los grados totales. También se fija el número de aislados. Un isomorfismo que conserve las partes y las marcas lleva necesariamente cada uno de los cuatro conjuntos a sí mismo.

La ley de la construcción es invariante bajo permutaciones de $Y,Z$ por separado. Condicionada por los datos de la pareja, debe ser por tanto la ley uniforme que también se usó para $\mu_2$. La diferencia entre ambas leyes proviene sólo del condicionamiento de los datos. El de (1) y (2) cuesta $\exp(-\Omega_d(n^{1/5}))$ en variación total y el de $h+h'\le\min(p,q)$ en la ley de dos filas cuesta $\exp(-\Omega_d(n))$. La desigualdad triangular demuestra la proposición.

## 6. Qué falta para la escala lineal

En el transporte anterior se han usado todas las palabras posibles de tipos, con una masa mínima exponencialmente pequeña en el número de filas. Si $k$ es lineal en $n$, no cabe aproximar esas leyes de producto en todas sus entradas. Lo que importa para la compatibilidad es que los tipos se puedan emparejar. Los objetivos adicionales de conteos hipergeométricos de (3) se impusieron sólo para comparar las leyes con la relajación de Lovász.

Más en general, basta encontrar dos distribuciones sobre subconjuntos de $[k]$ dotados de una orientación sin digones, cada una de soporte a lo sumo $Ck$. Para cada $i$, el tipo tiene una subley de masa igual a la probabilidad de que $i$ sea incidente. Se necesita un transporte, posiblemente parcial, entre las subleyes de los dos lados que use sólo parejas compatibles y transporte en promedio por índice una masa positiva independiente de $k$. Si se lograra para todos los $k$ grandes, se obtendría 810 afirmativamente, incluso con la restricción adicional de los dos sentidos.

En efecto, se toman $Lk$ muestras de cada distribución de manera independiente, con $L$ constante bastante grande. La distancia $\ell^1$ media de cada distribución empírica a su ley es a lo sumo $\sqrt{C/L}$ por Cauchy–Schwarz y la varianza multinomial. El mismo error controla cada subley, pues se puede añadir un símbolo para la ausencia y proyectar. Truncando filas y columnas del transporte se pierde a lo sumo la suma de esos dos errores. Hay una elección con masa media retenida positiva. Tras multiplicar por $Lk$, el teorema de flujo máximo integral realiza, para cada índice, al menos esa cantidad de parejas de muestras. Las parejas pueden elegirse por separado para cada índice gracias a las orientaciones prefijadas. Producen $\Omega(k^2)$ aristas sobre $O(k)$ columnas y $O(k)$ símbolos en total. Si sólo se imponen flechas en $Z$ y se exige, para $j$ común, únicamente la flecha de ese lado, el mismo argumento da exactamente la condición original de 810.

## 7. Control finito

Ejecutar *python3 -B verifica_acoplamiento.py* en este directorio. Se toma $k=3$, $n=1024$, $d=1/4$ y $a=1/2$, con semilla 810271230. Se reproducen exactamente mediante repeticiones enteras todos los tipos locales con esas probabilidades. Se alteran las seis cantidades interiores por desplazamientos de a lo sumo cuatro y se comprueba que las biyecciones resultantes cumplen exactamente los objetivos y ambas restricciones de compatibilidad. [Salida](verificacion_acoplamiento.txt). Este ensayo del transporte no verifica la aproximación asintótica en variación total.

## 8. La escala logarítmica es necesaria con dominios independientes

Si $k\le Cn$ y los dominios $D_i$ son independientes uniformes de tamaño $s=\lfloor dn\rfloor$, con probabilidad tendiendo a uno cualquier emparejamiento compatible de celdas del tablero $[k]\times Y$ tiene a lo sumo $C_d\log n$ elementos. Por tanto **ninguna** elección de las paletas ni de los colores puede realizar una tabla de 810 para $k/\log n\to\infty$ con esa ley de dominios, ni con una ley de distancia total $o(1)$ a ella.

En efecto, sea $p=d/2$. Se acopla una matriz $B$ de entradas Bernoulli independientes de parámetro $p$ al soporte de los dominios, asignando uniformes continuas independientes a todas las celdas y tomando los $s$ valores más bajos por fila para los dominios y el umbral $p$ para $B$. Salvo probabilidad $O(k\exp(-c_dn))$, el soporte de $B$ está contenido en los dominios. Para un emparejamiento prefijado de $t$ posiciones del tablero, los dos cruces de cada pareja son celdas distintas de las de cualquier otra pareja. La probabilidad de compatibilidad para $B$, sin exigir ocupación de las posiciones emparejadas, es por ello $(1-p^2)^{\binom t2}$. La unión sobre a lo sumo $(kn)^t$ elecciones prueba la afirmación con $t=\lceil C_d\log n\rceil$ para una constante grande. Es la misma cuenta usada en el [parche de latinidad](../orquestador/latinizar.md). Con $n$ colores sólo se cubren entonces $O_d(n\log n)$ posiciones frente a las $ks$ requeridas.

Esta barrera usa independencia de todos los dominios. Preservar las leyes de cada pareja sin preservar la independencia conjunta deja abierta una estrategia de levantamiento a más filas.
