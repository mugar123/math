# Decimoséptima ronda · Potencias de dos, promedios y redondeo

26 de diciembre de 2026. **Las dos preguntas de Erdős 688 siguen abiertas.** La cota superior general para el límite superior de $\varepsilon_n$ sigue siendo $1/e$. La parte II, que pregunta si $\varepsilon_n$ tiende a cero, admite varias formulaciones equivalentes verificadas en Lean. El cambio de formulación permite concentrar la búsqueda de una prueba en conjuntos más pequeños de tamaños. Queda por resolver cualquiera de esas formulaciones.

## 1. Basta estudiar las potencias de dos

Sea $\varepsilon_n$ el supremo de los exponentes para los que una clase por cada primo $n^\varepsilon<p\le n$ puede cubrir todos los enteros entre $1$ y $n$. El [teorema sobre sucesiones](ScaleSequence.lean) demuestra, en particular,
$$
 \varepsilon_n\longrightarrow0
 \quad\Longleftrightarrow\quad
 \varepsilon_{2^j}\longrightarrow0.
$$
Para cada sucesión dada de enteros $u_j\to\infty$ con $u_{j+1}\le K u_j$ desde cierto índice y $K$ fijo se puede usar igualmente $\varepsilon_{u_j}$. No es necesario que la sucesión sea monótona.

### Por qué funciona

Al acortar una cobertura de longitud $n$ a su prefijo de longitud $m$ y retirar los primos mayores que $m$, se pierde como máximo un punto por cada primo retirado. Si $m\le n\le Km$, el número total retirado es a lo sumo $(K-1+o(1))m/\log m$. La [regla de reparación](RONDA_16.md) permite ahora agregar algunos primos por debajo del corte original y mover otros ya liberados.

Para $K\ge1$ fijo y $0<a,r<1$ con $K-1<\Phi(r)=1/r-1+\log r$, se obtiene para todo $m$ suficientemente grande
$$
 m\le n\le Km,\quad \varepsilon_n>a
 \quad\Longrightarrow\quad \varepsilon_m>ar .
$$
En particular, cuando $n/2\le m\le n$ se puede tomar $r=1/4$. Una sucesión de exponentes grandes en tamaños arbitrariamente altos implicaría exponentes grandes también en las potencias de dos inmediatamente inferiores. Se han verificado el [recuento de los primos retirados](ScaleDrop.lean) y la [transferencia uniforme](ScaleLocal.lean) conservando las desigualdades estrictas y los supremos reales.

## 2. El promedio también basta

Los siguientes enunciados son equivalentes a la parte II.

| Criterio | Enunciado | Teorema de Lean |
|---|---|---|
| Promedio | $n^{-1}\sum_{j=1}^n\varepsilon_j\to0$. | [mean_iff_littleO](ScaleMean.lean) |
| Frecuencia | Para cada $c>0$, la proporción de $1\le j\le n$ con $\varepsilon_j>c$ tiende a cero. | [density_iff_target](ScaleDensity.lean) |
| Cota uniforme | Existe una sola constante $\delta<1$ tal que, para cada $c>0$, esa proporción es $\le\delta$ en todo prefijo suficientemente largo en función de $c$. | [sparse_iff_littleO](ScaleFrequency.lean) |

Para ilustrar el primer criterio, si $\varepsilon_n>a$ con $a$ fijo entre cero y uno, entonces para $n$ suficientemente grande toda la mitad final de los índices tiene exponente superior a $a/4$. La media es al menos $a/8$. El último criterio permite que el umbral en $n$ dependa de $c$, pero exige usar la misma constante $\delta$ para todos los $c$.

## 3. Cuánto exponente se conserva al recortar

El [trabajo escrito de B-126](research/packets/restar/informe.md), con [precisiones y contraste numérico](research/packets/restar/alcance.md), mejora las constantes de recorte. Para $n/m\to1+d$ con $d>0$ fijo da
$$
 \liminf \frac{\varepsilon_m}{\varepsilon_n}
 \ \ge\ 1-\sqrt{2d}+\frac{11}{6}d+O(d^{3/2})\qquad(d\downarrow0).
$$
Los límites se toman en el orden indicado. El coeficiente anterior con la cota básica era $4/3$. La optimalidad de $11/6$ se limita al modelo de recuento por primo del argumento. Para una razón fija $t$ que después tiende a infinito se consigue
$$
 \liminf \frac{\varepsilon_m}{\varepsilon_n}
 \ \ge\ \frac{1}{\log t+\log\log t+1-\Delta+o(1)},\qquad \Delta>0{,}39 .
$$
Aquí se usa una densidad parabólica para elegir el inicio del intervalo. La [revisión independiente](research/reviews/proporcion/informe.md) no encontró objeciones de fondo. Las expansiones son resultados escritos. Las pruebas de Lean para los criterios de los apartados 1 y 2 utilizan solo la transferencia uniforme, que no requiere esas expansiones.

## 4. Qué limitaciones aparecen en modelos auxiliares

En [B-127](research/packets/informacionlocal/informe.md) se propone una obstrucción en un modelo de particiones donde dos clases de índices distintos se cruzan en a lo sumo un punto. Incluso al descontar posiciones que ya se saben cubiertas, condicionar a que los candidatos restantes estén dispersos puede costar demasiada información. No está demostrado que tales particiones se puedan producir con clases aritméticas.

En [B-128](research/packets/compatibilidad/informe.md) se estudia el efecto de permitir que cada marca se mueva dentro de una celda de longitud polilogarítmica. La propuesta construye coberturas en el modelo relajado para $1/e+\xi/\log n$ con $0\le e\xi<0{,}148821703710$. El movimiento puede ser diferente para cada aparición de un mismo primo, por lo que las posiciones finales podrían no pertenecer ya a una sola clase de ese primo. Esta diferencia impide trasladar la construcción a Erdős 688.

## 5. Pérdida de redondeo y sumas de tres listas

Para los primos de la mitad superior cada clase cubre a lo sumo dos puntos. Sea $G(n)$ el máximo, sobre conjuntos de puntos de $[1,n]$, de la diferencia entre cobertura fraccionaria con crédito máximo uno por punto y cobertura entera. Se incluyen **todos** los primos superiores a $n/2$ y hasta $n$. Sea $G^*(n)$ la versión que además permite elegir un subconjunto de esos primos.

Sea $M(N)$ el máximo tamaño de tres listas inyectivas $u_i,v_i,w_i\in[1,N]$ con
$$
 u_i+v_j=w_k\quad\Longleftrightarrow\quad i=j=k .
$$
La [reducción revisada de B-114](research/packets/aristascoste/alcance.md) da una cota superior en función de $M$. En esta ronda se estudia la dirección contraria.

* [B-131](research/packets/cifrasesfera/informe.md) propone ampliar las cifras de la construcción por una esfera. La constante 20 del exponente de [la ronda 16](RONDA_16.md) puede sustituirse, según la propuesta, por cualquier $c>2\sqrt{2\log 2}$.
* [B-132](research/packets/treslistas/informe.md) compara $G^*(n)$ con $M(n)$ directamente usando cinco formas primas. Con $Q=n/\log n$ se propone $M(n)/(\log n)^5\ll G^*(n)\ll Q^{9/11}M(n)^{2/11}$.
* [B-133](research/packets/todoslistas/informe.md) contiene el paso a $G$, aún con las parejas adicionales que aparecen al incorporar todos los primos altos. La estrategia consiste en reservar una pareja por cada diferencia adicional activa en ciertas ventanas y mantener inactivas las demás. Al podar por el número de representaciones de cada diferencia se consigue que las parejas reservadas se puedan separar por residuos.

El [argumento revisado de B-133](research/packets/todoslistas/alcance.md) da para $s=M(N)$ y una potencia de dos $K$ de orden $(N/s)(\log N)^7$
$$
 G(2000KN)\gg s/(\log N)^5,\qquad
 G(n)\ll Q^{9/11}M(n)^{2/11}.
$$
Implica que el ahorro de todas las potencias del logaritmo respecto del tamaño del intervalo para $G$ equivale a ese mismo tipo de ahorro para $M$. No resuelve si $G(n)=o(Q)$. Los ensayos incluyen uno con 11 520 000 posiciones y todos los 361 034 primos de la mitad superior. Hay 722 019 puntos cubiertos por pesos y 722 017 cubiertos como máximo con clases enteras. La [nota bibliográfica](research/prior_work/listas-y-primos.md) identifica la versión del corolario de Green y Tao que interviene.

En los apartados 4 y 5 se describen propuestas con comprobaciones finitas. El [mapa de lemas](research/maps/688_map.tsv) y los dictámenes archivados distinguen las que cuentan además con una revisión independiente. El objetivo principal exige optimizar también las clases de los primos inferiores. Una mala elección inicial de esas clases no descarta que exista una buena.

## 6. Reproducción

Los 27 teoremas nuevos se distribuyen en seis módulos. La [comprobación individual](research/lean/299-serial.log) reprodujo los 299 módulos y auditó externamente 237 declaraciones. El control de axiomas cubre esa lista explícita. Las pruebas de equivalencia son con el enunciado de este proyecto, cuya [correspondencia con la pregunta de Erdős](research/statement_checks/parte-II.md) se ha examinado por separado.

~~~sh
bash verificar.sh
python3 research/comprobar.py --kit restar informacionlocal compatibilidad cifrasesfera treslistas todoslistas
python3 research/reviews/comprobar.py
python3 research/packets/restar/contraste.py
~~~

El [cuaderno](Erdos688.ipynb) contiene ejemplos reproducibles en las secciones 59 a 62. La [auditoría del proyecto](AUDITORIA.md) detalla las comprobaciones formales.
