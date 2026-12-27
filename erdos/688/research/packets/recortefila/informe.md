# B-104 · Recorte simultáneo de tramos y seis posiciones prescritas

Codex, asiento recortefila, 26 de diciembre de 2026. Argumento escrito del autor, pendiente de revisión. No se ha ejecutado Lean.

**Resultado parcial.** Acoto el número de tramos con muchas coincidencias después de quitar su mejor término. Se permiten orígenes, saltos y tramos elegidos tras ver las clases. El recuento cubre simultáneamente todos los saltos y da una mejora de potencia bajo una condición cuantitativa de concentración de los primos compañeros. Para clases libres queda una barrera concreta. Casi todos los primos pueden tener seis términos prescritos de grado por encima de la potencia crítica, incluso dentro de ventanas estrechas de primos, sin raíces gigantes en esos términos. No he conseguido mejorar incondicionalmente el exponente de W.

## 1. Tramos elegidos después de ver la fila

Sean $P=n^{0.369}$, $K=n^{0.262}$, $L\asymp PK$. En $[1,L]$ hay una clase por primo de $(P,2P]$. Escribo $R$ para cualquier lista de $s\ge1$ primos de ese bloque. Para un primo q del bloque, en un acierto x suyo, sea $w_q(x)$ el número de primos de $R\setminus\{q\}$ que aciertan allí. Como $L<P^2$, cada compañero r contribuye a lo sumo una vez en toda la progresión de q.

Un tramo es $x_i=y+ihq$, $0\le i<k$, con $k\ge2$, $h\ge1$ entero y todos los términos en la fila de q. Su puntuación es
$$ U=\sum_i w_q(x_i)-\max_i w_q(x_i). $$
Tomemos una colección de tramos de la misma longitud k, disjuntos en términos para cada par fijo $(q,h)$. **Se admite el solapamiento completo entre saltos diferentes.** Para $n$ suficientemente grande y $D\ge10^6\sqrt{sk}$, el número T de tramos con $U\ge D$ cumple
$$ \boxed{T\le 10^6 s^2 k/D^2.} \tag{1} $$
Se puede redondear D hacia arriba. Si $D>s$ el resultado es inmediato. Con solapamiento máximo b por $(q,h)$ se multiplica la cota por b, separando las clases de índices módulo h y coloreando los intervalos en orden de inicio con el primer color libre. En particular se pueden contar *todos* los inicios con $b=k$. Las estimaciones simultáneas para las distintas k son deterministas.

Para un solo tramo por q, (1) implica $\sum_q U\ll M\sqrt{sk}+s^{3/2}\sqrt{k}$ con M primos consultados, integrando la cola. Si $M\asymp s$, se obtiene $O(s\sqrt{sk})$ incluso para el máximo sobre todos los inicios y saltos. El umbral para un tramo breve conserva la raíz de su propia longitud sin pagar por buscarlo en una fila larga. En contraste, sumar sin más las cotas independientes de $K/k$ tramos pierde $\sqrt{K/k}$ frente al tramo completo.

## 2. Prueba de (1)

Uso el cambio triangular de columnas que aparece en [pendientes, §2](../../../concentracion/ronda5/pendientes.md), con la cuenta incluida aquí. El paso adicional compara las curvas con sus trasladadas. Evita una estimación de puntos enteros en curvas que dependa de la altura de la fila completa. Uso los hechos clásicos de Bézout y la fórmula de Jensen para polinomios.

### Polinomio común de altura controlada

Cada tramo contado aporta k puntos $(X,Y)=(hq,x_j)$. Son distintos incluso entre tramos, pues $h=O(K)<P$ y X recupera q y h. Todos están en $[1,n]^2$. En cada punto se pueden marcar D primos distintos r, cada uno con
$$ Y\equiv b_r+\ell X\pmod r,\qquad \ell=j-i,\quad |\ell|<k, $$
donde $b_r$ es la clase de r. La selección de las marcas podrá cambiar más adelante.

Pongamos $a=\lceil100sk/D\rceil$, $N=\binom{a+2}2$. La matriz de monomios de grado total hasta a tiene rango menor que N. En efecto, en un menor cuadrado de orden N sea $m_r$ el número de filas marcadas en r. Para este r sustituimos en cada monomio $X^uY^v$ los bloques $Y^{2k-1}$ por $\prod_{|\ell|<k}(Y-b_r-\ell X)$. El cambio triangular tiene diagonal uno. Cada fila marcada gana al menos $\lfloor v/(2k-1)\rfloor$ factores r en esa columna. Cada nivel se repite a lo sumo $2k(a+1)$ veces. Sumando los menores niveles, la valuación es al menos $m_r^2/(4k(a+1))-m_r$. Si el menor fuese no nulo, por Cauchy y $\sum m_r=DN$,
$$ 3aN\ge \log_n|\det|\ge0.369\left(\frac{D^2 N^2}{4sk(a+1)}-DN\right). $$
La primera cota sale de $N!n^{aN}$. La última contradice $D^2\ge10^{12}sk$ y $a\ge100sk/D$.

Hay pues una relación de grado a lo sumo a. Sus N múltiplos por los monomios hasta a son independientes. Entre los $M=\binom{2a+2}2$ monomios hasta 2a el rango es por tanto $\le M-N\le3M/4$. En una base de filas evaluamos todos los vectores enteros de coeficientes entre 0 y $\lfloor n^{30a}\rfloor$. Cada coordenada de salida toma a lo sumo $n^{33a}$ valores para n grande. Por palomar dos vectores coinciden. Su diferencia da un polinomio no nulo F de grado $\le2a$ y altura (máximo coeficiente absoluto) $\le n^{30a}$ que se anula en los Tk puntos.

### Comparación de tramos solapados

Factorizamos F sobre los racionales con factores primitivos enteros, sin contar multiplicidades al enumerar componentes. Asignamos cada punto a un factor que lo contiene. Para cada uno de sus k compañeros del mismo tramo, incluido él, el traslado es $(X,Y)\mapsto(X,Y+tX)$ con $|t|<k$. Si el factor asignado al compañero, tras sustituir $Y+tX$, no es asociado al inicial, Bézout acota los puntos iniciales por el producto de grados para esa pareja de factores y ese t. Dos factores coprimos sobre los racionales siguen sin componente común sobre los complejos por conjugación algebraica. En total hay a lo sumo $8ka^2$ pares ordenados así. Los puntos con al menos $k/2$ compañeros de este tipo suman a lo sumo $16a^2$.

Los factores que dependen solo de X y contienen puntos son rectas verticales. En una vertical se fija $(q,h)$ y los tramos son disjuntos. Los compañeros primos de todos esos tramos son diferentes, por lo que hay a lo sumo $s/D$ tramos por vertical. Su coste en puntos es $\le2aks/D$.

Cada factor G restante que aún hay que contar tiene al menos $k/2$ trasladados distintos entre los factores de F, con traslaciones de módulo menor que k. En efecto, un polinomio que depende de Y no puede ser asociado a su trasladado no trivial, comparando los dos términos superiores en Y. Luego $d=\deg G\le4a/k$. Además
$$ \log_n H(G)\le 160a/k. $$
Para detallar la altura, la suma de los logaritmos en base n de las alturas de los factores primitivos es $\le34a$. En efecto la media de $\log|F|$ sobre el toro unidad es aditiva en productos y a lo sumo $\log(M H(F))$. Para cada factor de grado e la media es al menos $\log H-2e\log2$, aplicando dos veces la desigualdad univariada que acota cada coeficiente por $2^e$ veces la medida de Mahler (por las raíces y Jensen). El contenido entero tiene logaritmo no negativo. Algún trasladado tiene por tanto logaritmo de altura $\le68a/k$, y deshacer la traslación cuesta a lo sumo $\log_n((d+1)^2(1+k)^d)$. Las traslaciones enteras preservan la primitividad.

### Marcas sobre una componente

En un punto asignado a G quitamos el término i si $G(Z,x_i+(j-i)Z)$ es idénticamente cero. Solo puede ocurrir para un término, pues G sería esa recta. Siguen disponibles al menos D marcas por la definición de U. Para cada uno de los demás i el polinomio entero indicado tiene algún coeficiente no nulo de módulo $\le n^{200a/k}$, por expansión binomial y $x_i,k\le n$. Si su reducción módulo r es idénticamente cero, r divide ese coeficiente. Se pierden a lo sumo $600a/k$ primos por término, en total $600a<D/2$. Esta cuenta usa el entero real $x_i$ donde se produjo el acierto, incluso cuando $b_r$ es arbitrario.

### Segundo determinante, ahora sobre G

Contar solo pares iguales módulo r perdería un factor d en la condición de absorción. Para evitarlo supongamos que quedan más de $dt$ puntos asignados, con $t=4a$. Por Bézout las relaciones de grado hasta t en esos puntos son exactamente los múltiplos de G. Homogeneizamos con Z y evaluamos en $(X,Y,1)$. Así hay un menor no nulo de monomios de grado homogéneo t y orden
$$ B=H(t),\qquad H(v)=\binom{v+2}2-\binom{v-d+2}2 $$
donde se usa cero para cada término cuyo grado respectivo v o $v-d$ sea negativo. En particular $dt/2\le B\le d(t+1)$ y $H(v)-H(v-1)\le d$.

Fijemos r con marcas en el menor. Sea A el producto de las rectas homogéneas $Y-b_r Z-\ell X$ correspondientes a las pendientes que conservan alguna marca en r, con $c=\deg A\le2k$. Ninguna de ellas divide al homogeneizado de G módulo r, por la poda anterior. Este homogeneizado es no nulo módulo r por primitividad. En el anillo de polinomios módulo r y módulo G, multiplicar por A es inyectivo por coprimalidad, incluso si G se descompone en la reducción. En grado t, la parte divisible por $A^i$ tiene dimensión $H(t-ci)$. Cada escalón de esta filtración descendente pierde a lo sumo $cd\le2kd$ dimensiones.

Elegimos una base adaptada a la filtración, levantando cada elemento del nivel i como un múltiplo entero de $A^i$. La completamos en el espacio de formas con múltiplos de G levantados exactamente. La matriz de cambio tiene determinante unidad módulo r. Por la regla de Cramer cada columna original es combinación de las nuevas con denominadores primos a r, y las columnas múltiplos de G desaparecen al evaluar. En consecuencia el determinante original es el de las B nuevas columnas útiles multiplicado por un racional de valuación no negativa. En cada fila marcada las columnas de nivel i aportan al menos i factores r. Si $m_r$ es el número de filas marcadas, la valuación es al menos $m_r^2/(4kd)-m_r$ por la misma suma de niveles que antes.

Como $BD/2\le\sum m_r\le BD$, resulta
$$ 3t B\ge 0.369\left(\frac{B^2D^2}{16skd}-BD\right). $$
Esto es imposible por $B\ge dt/2$, $t\ge400sk/D$ y $D^2\ge10^{12}sk$. Así cada factor aporta a lo sumo $4ad$ puntos. Sumando todos los costes,
$$ Tk\le16a^2+2aks/D+8a^2\le 25a^2, $$
que implica (1). El argumento no requiere distribución de los primos en intervalos breves.

## 3. Balance y alcance para W

Escribo $p=0.369$, $u=0.262$, $\delta=(p-u)/2=0.0535$. Por el teorema de los números primos hay $S=n^{p+o(1)}$ primos en el bloque. Fijada una clase de un primo de referencia, numerar sus aciertos convierte las demás clases en la situación de §1 por invertibilidad. Cada una aporta $\asymp K$ incidencias en esos índices. Para un acierto de q, $w_q$ con todos los compañeros es el grado original menos dos.

**Criterio suficiente.** En cada fila de una proporción positiva de las filas de referencia permitamos un catálogo propio de hasta $n^{a_0+o(1)}$ listas de primos de tamaño a lo sumo $n^{p-b+o(1)}$. Las listas se pueden elegir con los datos completos. Seleccionemos tramos de $k=n^{u-c+o(1)}$ términos con $0\le c<u$, sin repetir incidencias de q entre tramos, permitiendo saltos diferentes. Cada tramo elige una lista del catálogo. Supongamos que en una fracción positiva de las $\asymp SK$ incidencias por fila así seleccionada, la lista del tramo recoge una fracción fija positiva de todos los compañeros presentes en ese punto. Entonces para
$$ 0<2\eta<\min(b-c,2b-a_0),\qquad \eta<\delta, $$
se obtiene $W\ge n^{0.9465+\eta-o(1)}$.

En efecto, si una fracción positiva de las incidencias indicadas tiene grado $\ge n^{\delta-\eta}$, hay $\gg SK/k$ tramos con $\gg k$ de ellas por promedio, y al desechar una conservan puntuación $D\gg k n^{\delta-\eta}$. El cociente $D^2/(sk)$ es al menos $n^{b-c-2\eta+o(1)}$. Por (1) sumada sobre las listas, el número de tramos dividido por $SK/k$ es a lo sumo
$$ n^{a_0+o(1)}\frac{n^{2(p-b)} k^2}{D^2 SK}
 \le n^{a_0-2b+2\eta+o(1)}=o(1). $$
Queda por tanto una fracción positiva con grado menor. Sumando las filas se cuentan $\gg S^2K=n^{1+o(1)}$ parejas ordenadas con posición. En grado g bajo, $g(g-1)\le n^{\delta-\eta}(g-1)_+$, lo que prueba la conclusión. Una pérdida $n^{-\lambda}$ en la proporción de filas resta $\lambda$ al exponente final. Por ejemplo, $c=0.02,b=0.03,a_0=0.04,\eta=0.004$ dan márgenes $0.002$ y $0.012$. El catálogo es una hipótesis adicional.

Para todas las clases sin catálogo se toma $a_0=b=0$. En la escala de grado $n^{\delta-\eta}$ el cociente anterior tiene exponente $-c-2\eta$. Recortar más empeora la condición. La disjunción de parejas por sí sola permite $S K n^\delta=n^{0.6845+o(1)}$ coincidencias frente a $S^2=n^{0.738+o(1)}$ disponibles. No hay contradicción por ese recuento. En el extremo $k\asymp K$ se recupera el umbral habitual aplicando (1) con una constante grande y retirando un término por tramo. Los bordes se pueden evitar tomando un tramo interior de longitud $\lfloor K/10\rfloor$ por primo en las filas originales, que tienen al menos $K/4-O(1)$ aciertos por primo.

## 4. Seis posiciones simultáneas con clases reales

La siguiente barrera se refiere a muestreos prefijados de pocos términos. Sea $B=7^{\lceil\log_7 n^{0.054}\rceil}$. Escojamos de dos a seis tiempos enteros $t_0,\ldots,t_{m-1}$ en $[1,L/(10P)]$, no nulos y distintos módulo 7. Pueden estar en tramos consecutivos o a separaciones de órdenes distintos, ajustando como máximo seis unidades para cada residuo. Para cada primo escribimos
$$ q=Q+g B^m+\sum_{j<m} u_j B^j,\qquad Q=\lfloor P\rfloor,\quad 0\le u_j<B, $$
y elegimos la clase de
$$ y_q=\lfloor L/2\rfloor-\sum_{j<m} t_j u_j B^j. $$
Como $B^m=o(P)$, $y_q$ y todos los $x_i(q)=y_q+t_i q$ son interiores. Se trata de un solo origen para todos los tramos. Para casi todo q simultáneamente en los m tiempos, el grado total en la fila cumple
$$ \boxed{ B/(\log n)^2\le d(x_i(q))\le 2B. } \tag{2} $$
En particular estos grados superan $n^{0.0535}$ para n suficientemente grande. Los compañeros garantizados están dentro de la misma ventana de primos de anchura $B^m$. Con seis posiciones se admite $k\ll n^{0.045}$ en la condición de anchura $P/k$, y con dos se llega a $k\ll n^{0.261}$. Los tiempos medidos desde $y_q$ son términos verdaderos, aunque $y_q$ no tenga que ser el primer acierto.

En efecto, $x_i$ no depende del dígito $u_i$. La igualdad $x_i(q)=x_i(r)$ exige igualdad de todos los demás dígitos y de g, reduciendo sucesivamente módulo B y dividiendo por B, pues $t_i-t_j$ es unidad para $j\ne i$ y $t_i\ne0$. Hay $O(P/B)$ fibras por i, cada una de tamaño a lo sumo B. Las de tamaño menor que $B/(\log n)^2$ cubren $O(P/(\log n)^2)=o(S)$ primos.

Además los aciertos accidentales r satisfacen
$$ 0\ne x_i(q)-x_i(r)=t_i(g_q-g_r)B^m+
 \sum_{j<m}(t_i-t_j)(u_j(q)-u_j(r))B^j\equiv0\pmod r. $$
Hay $O((1+P/B^m)(2B-1)^m)=O(P)$ vectores de diferencias **incluido** el dígito i. Para cada vector no nulo en valor, su valor absoluto es menor que $P^2$ y determina a lo sumo un divisor primo r del bloque. El vector completo y r recuperan q. Así hay $O(P)$ aciertos accidentales ordenados por i, y $O(P/B)=o(S)$ primos q con más de B. Esto prueba (2) sin suponer primos en intervalos breves. Incluso al recortar una raíz por progresión quedan cinco posiciones populares en el caso $m=6$. Cada par de primos sigue cortándose a lo sumo una vez.

**Variante con índices absolutos.** También se pueden prescribir cualesquiera m índices distintos no negativos con $\max t_i\le n^{0.044}$, contando desde cero en el primer acierto real. Elíjase B primo entre $n^{0.054}$ y $2n^{0.054}$, de modo que todas las diferencias sean unidades. Sustitúyase el origen por
$$ y_q=\lfloor P/2\rfloor+gB^m-\sum_j t_j u_j B^j. $$
Ahora $0<y_q<q$ porque $n^{0.044}B^m=o(P)$. En la diferencia el coeficiente de $(g_q-g_r)B^m$ pasa a ser $1+t_i$, siempre positivo. El resto de la demostración vale tal cual. Por consiguiente incluso si se prefijan seis índices en los primeros $\lfloor n^{0.044}\rfloor$ términos antes de elegir las clases, casi todos los primos pueden superar simultáneamente el umbral en los seis.

La construcción también se realiza en una fila concreta del problema original, fijando su clase de referencia y transportando las clases de índices mediante la parametrización afín. No impone ese comportamiento a la mayoría de las filas originales. Tampoco da una fracción positiva de los K términos. El número acotado de posiciones es esencial en este ejemplo, pues $B^7>P$. El resultado excluye deducir una baja multiplicidad en una de seis posiciones de índice prescritas mediante el solo acoplamiento del origen y el descarte de una raíz. No excluye una selección posterior entre muchos términos.

## 5. Control

Desde este directorio, ejecutar `python3 verificar.py` y `python3 verificar.py --self-test`. El normal comprueba ejemplos finitos, dimensiones y exponentes con enteros o racionales. El negativo exige deliberadamente un grado estrictamente menor que el número de primos de la fibra correspondiente. Se espera código 10 y una línea `VIOLATION:`. Los controles no prueban la cota asintótica ni constituyen revisión independiente.

En la ejecución local de Codex, el control normal terminó en 1,12 s con código 0 y `CONTROL_OK` bajo límite de 2 GB. El negativo dio código 10 y `VIOLATION: grado frente a fibra 160031 2560020 2 2`. Se recorrieron todas las elecciones de clases de 11, 13 y 17 en longitud 79 para los tramos disjuntos de dos términos y saltos de 1 a 3 del programa. Los 284 cálculos de rango usan la cónica $Y^2=XZ$ módulo 11. En el ensayo de seis posiciones con $P=160003$, 17 de 12924 primos tuvieron grado entre 2 y 14 en las seis a la vez. Es un testigo finito de simultaneidad, sin inferir de esa proporción la afirmación asintótica. El recibo `gate0_receipt.json` registra la ejecución normal.
