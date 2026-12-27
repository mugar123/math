# B-313 · Los cortes 11 y 13 y dos obstrucciones para prefijos de tres primos

Orquestador de Codex, lote 190, 27 de diciembre de 2026 UTC. Base 7cba35888a7bec8ad5ddf5a5ced5f1ef7aff2d75. Copia con reserva 889be7664a5524f3b5c6bff3e7a924ff91c73348, estado 115, prioridad 14 y catálogo 244. Se prosigue la [vía de los certificados finitos](../../prior_work/parciales-27.md) a petición del usuario.

## 1. Resultado

Para un tamaño entero $n$ y un primo $q$ se permiten exactamente los primos de $[q,n]$, una sola clase de resto por primo. El resultado de imposibilidad cubre **todas** las elecciones de esas clases en los dos intervalos.

| Corte inclusivo | Exclusión por el descuento de la primera intersección | Exclusión por ventanas | Listas de pesos de las ventanas |
|---|---|---|---:|
| 11 | 11–952 | 953–1290 | 416 |
| 13 | 13–1788 | 1789–2410 | 782 |

Para $n<q$ no se dispone siquiera de un primo y el intervalo es no vacío para $n\ge1$. Así, el primer tamaño que admite el 11 es al menos 1291. El primer tamaño que admite el 13 es al menos 2411. En particular, la cobertura de 1879 desde el 11 probada en [B-310](../mascara_primos/informe.md) determina ahora el corte máximo $L(1879)=11$. Si se utilizan también los testigos de B-308, la misma igualdad se obtiene en los **540 tamaños** de 1871 a 2410. Con extremo estricto esto da $\varepsilon_n=\log(11)/\log(n)$ como supremo. Estas deducciones requieren la evidencia de existencia de esas aportaciones.

La propuesta a refutar era que el método de precios aplicado tras fijar los tres primeros primos bastaría hasta 2477. Se demuestra que **falla** para el 13 en 2477 y para el 11 en 1321, incluso si se permiten precios reales arbitrarios no negativos. Ambos fallos se certifican con mezclas fraccionarias tras la elección del prefijo en el centro. El intervalo de exclusión no se puede prolongar hasta esos ejemplos con el mismo prefijo y una sola desigualdad de precios ordinaria por elección. Esto no equivale a afirmar que los ejemplos sean cubribles con el corte entero que se intenta descartar. B-314 toma el relevo de 2411 a 2477.

## 2. Cálculo para tamaños pequeños

Se generaliza el descuento de [B-306](../testigos_siete/informe.md). Para descartar un tamaño $n$, sea $b$ el mayor primo a lo sumo $n$. Una cobertura de $[1,n]$ se restringiría a $[1,b]$ con los mismos primos. En $[1,b]$ tomamos $h=\lfloor b/3\rfloor$, $k=b+1-h$ y $w_x=\min(x,b+1-x,h)$. La suma de los pesos es $hk$. En efecto, $w_x$ cuenta las parejas $1\le i\le h$, $0\le j<k$ tales que $i+j=x$.

Sean $h=pu+s$ y $k=pv+t$ con $0\le s,t<p$. Al reducir cada intervalo módulo $p$, sus multiplicidades se descomponen en una parte constante y un incremento en un arco. Para un resto de la suma, la contribución constante es $F=puv+ut+vs$ y el resto es el tamaño de la intersección de dos arcos de longitudes $s,t$ tras una reflexión y un traslado. Para cualquier módulo $p\ge1$ esto da las cotas

$$
A^-_p=F+\max(0,s+t-p),\qquad A^+_p=F+\min(s,t).
$$

Se cobra primero el primo $q$. Al cobrar cada primo $p>q$ se puede restar como mínimo $A^-_{pq}$, ya que el solapamiento con $q$ coincide con una clase módulo $pq$ por el teorema chino de los restos. Cada copia descontada corresponde a una incidencia del propio $p$. El argumento sigue siendo válido si todos los solapamientos ocurren en el mismo sitio. El coste de la unión queda acotado por

$$
\sum_{q\le p\le b} A^+_p - \sum_{q<p\le b} A^-_{pq},
$$

donde los sumatorios son sobre primos. El [verificador](verificar.py) comprueba que es estrictamente menor que $hk$ para cada uno de los 157 inicios primos del primer tramo de 11 y los 272 del primer tramo de 13. Los márgenes mínimos son 24 y 36 respectivamente.

## 3. Ventanas y prueba conjunta de los prefijos

Para $b\le n\le r$ se fija un prefijo $P$ de dos o tres primos consecutivos desde el corte $q$. Sean $S=\prod_{f\in P} f$ y $R$ la lista de primos entre $\max P+1$ y $r$. Cada elección para el prefijo equivale a una fase $u$ módulo $S$. La clase del primo $f$ es $u\bmod f$. Para una hoja con ancla $a$, longitud $m$ y cotas $c_p$, el control exige

$$
\begin{gathered}
0\le a<S,\quad \max P\le m\le b,\quad w_x\in\mathbb Z_{\ge0},\\
w_x=0\quad\text{si }x\equiv a\bmod f\text{ para algún }f\in P,\\
\sum_{\substack{1\le x\le m\\x\equiv j\bmod p}}w_x \le c_p
\qquad (p\in R,\ 0\le j<p),\\
\sum_{x=1}^{m}w_x>\sum_{p\in R}c_p.
\end{gathered}
$$

Por el principio de los precios de Balsa y Beltran, si se cubriese la ventana se cobraría a la derecha al menos todo el peso de la izquierda. Se permiten incluso todos los primos hasta $r$, que pueden ser más de los disponibles en $n$. Para cada $0\le t\le b-m$ se aplican los cambios $x\mapsto x+t$ y $x\mapsto m+1-x+t$. Cada uno transforma clases en clases y da la exclusión en las dos fases $a+t$ y $m+1-a+t$. Se cotejan todos los residuos módulo $S$, sin presumir que los prefijos estén centrados. El número de fases es 143 o 2431 para el 11, 221 o 4199 para el 13. Las ventanas se reúnen sin huecos en nueve bloques del primer corte y trece del segundo.

## 4. Dos mezclas que impiden cerrar el argumento con tres clases fijadas

Para un prefijo escogido, $U$ es el conjunto de sitios que deja al descubierto y $R$ la lista de primos libres. Se toma una unidad $d=10\,000$. De cada primo libre $p$ hay $d$ fichas que se pueden repartir entre las clases módulo $p$. Una ficha de la clase $a$ da un crédito a cada sitio $x\in U$ con $x\equiv a\bmod p$. La lista comprimida almacena ternas $(p,a,f)$ con el número $f$ de fichas de esa clase. Escribamos $L_p$ para las fichas del primo $p$ que aún no se usaron e $I_x$ para los créditos recibidos por el sitio $x$. El control comprueba

$$
L_p\ge0\quad(p\in R),\qquad \sum_{x\in U}(d-I_x)_+\le \sum_{p\in R} L_p.
$$

Basta destinar una ficha disponible cualquiera a la clase de un sitio deficitario. Al hacerlo la suma de déficits disminuye al menos una unidad. Se repite hasta completarlos y se distribuyen las fichas sobrantes arbitrariamente. Dividir por $d$ produce una combinación convexa de clases para cada primo. La suma de los créditos normalizados en cada sitio es al menos uno.

| $q$ | $n$ | Prefijo centrado en | $\#U$ | Primos libres | Ternas | Déficit | Fichas libres | Holgura |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11 | 1321 | 661 | 1042 | 209 | 1172 | 480434 | 499810 | 19376 |
| 13 | 2477 | 1239 | 2038 | 359 | 2286 | 852074 | 870224 | 18150 |

En los dos casos se fija para cada uno de los tres primeros primos la clase del centro indicado. Para cualesquiera pesos no negativos sobre $U$, el máximo precio de cada primo libre domina la media de los precios con los coeficientes de su mezcla. Al sumar, la media total es al menos el peso de $U$. Así es imposible la desigualdad estricta de §3 para esos prefijos, incluso si se considera una subventana, extendiendo sus pesos por cero. Se puede ramificar sobre otro primo. Al fijar una clase en él se restringen las mezclas permitidas.

## 5. Comprobación y búsqueda

Los [datos](datos.json.xz) contienen los bloques $(q,b,r,k,\mathrm{filas})$ con $k=\max P$, seguidos de las dos mezclas. Cada fila es $(a,w,C)$, con las posiciones en orden creciente y los máximos en el orden de los primos libres. Son 1198 filas y **347 012 máximos**. SHA-256 del archivo 5b9f25db7ed0d0aae0d113fa67bee63352957e387e9ba79cd122589dc98341cb.

~~~sh
python3 verificar.py --detalle
python3 -O verificar.py --directo --detalle
python3 verificar.py --self-test
bash busqueda/repetir.sh
~~~

El verificador solo necesita la biblioteca estándar de Python. El modo directo acumula los pesos en las casillas $x\bmod p$ y exige el máximo exacto. En el modo rápido basta una cota superior. Se empaquetan los pesos con palabras de $e=16$ o $32$ bits y se comprueba que tanto la suma máxima posible de una clase como la cota propuesta son menores que $2^{e-1}$. Para plegar por un primo $p$ se suman los bloques de $p2^j$ posiciones, de mayor a menor, sin acarreo entre cifras. El bit alto de cada palabra de $2^{e-1}+c_p-S_i$, donde $S_i$ es la suma por clase, queda encendido si y solo si $c_p\ge S_i$. No hay préstamos, aunque una comparación falle. Los índices empiezan en cero en el empaquetado. Esto permuta las clases sin cambiar sus máximos. Para $p\ge m$ se compara directamente con el máximo de la lista. Ambas vías dieron los mismos resultados en cada tramo. La prueba adversaria rechaza siete alteraciones y termina con código 10.

La búsqueda es opcional. [adaptar.py](busqueda/adaptar.py) amplía el dominio del [buscador de B-307](../tabla_fija/busqueda/dual.cpp). Este intenta reducir una aproximación suavizada al coste menos el peso mediante gradientes proyectados. [buscar.py](busqueda/buscar.py) y [rapido.py](busqueda/rapido.py) redondean los pesos, ensayan acortar la ventana por los extremos y escogen otra fase sin excluir. [mezcla.py](busqueda/mezcla.py) agrupa las clases simétricas alrededor del centro y usa programación lineal para obtener candidatos a las mezclas. [reunir.py](busqueda/reunir.py) calcula los máximos enteros para una verificación posterior separada. No se usa un criterio de convergencia del optimizador como parte de la demostración.

Reproducción de autor con Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, g++ 14.2 y enteros de 32 bits en orden de bytes de menor a mayor. El guion crea un directorio temporal y la segunda búsqueda reprodujo el archivo comprimido byte a byte. En otros equipos las decisiones de coma flotante pueden variar. El control de los datos fijados es entero y no depende del equipo de búsqueda.

**Límites y relevo.** Es una prueba finita apoyada en cálculo. Hace falta la revisión matemática separada. Para avanzar con el 11 interesa probar todas las clases de 19 en las fases residuales, sin extender la ramificación a los prefijos que ya se excluyeron. Para el 13, B-314 ensaya el 23. Ninguna de estas comprobaciones extrapola una pérdida de proporción fija para el problema asintótico.
