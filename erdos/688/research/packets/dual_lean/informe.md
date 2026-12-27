# B-233 · El precio que certifica el último salto

**Orquestador, 26 de diciembre de 2026.** Rama r20/dual_lean. Base 286e1e224ffa393c4067ca2e05c42813611184f2, copia 46434dcdbebb52158ecd4fb18403356c1a10d19b. Versiones 68/10/109 en la reserva. Se comparó después con 74e42671c7fddd4450612c16ba103855ee6af4c0, versiones 70/10/110. Se mantienen los antecedentes de la ficha. La pregunta procede de [B-228, §2](../brecha_entera/informe.md) y de [la interpretación geométrica de la ronda 5](../../../concentracion/ronda5/capacidad_geometrica.md).

## 1. Qué hace falta formalizar

Una asignación fraccionaria $\mu$ para un conjunto finito $P$ de módulos positivos pone probabilidades en las $p$ clases de cada $p\in P$. No se asume independencia. El grado en $i$ es $\sum_{p\in P}\mu_p(i\bmod p)$. ¿Puede un solo vector de pesos certificar que ningún reparto alcanza un nivel $t$ en todos los sitios, con un precio estrictamente menor que $t$? La prueba falla si no normaliza los pesos, si pierde módulos que desaparecen justo en el corte, si una fila no alcanza el tope o si solo excluye los repartos enteros. El primer ensayo fue separar la imagen compacta de las distribuciones del ortante de niveles y confrontar el resultado con el supremo estricto.

## 2. Alternativa finita en Lean

[Fractional](../../../Fractional.lean) parte de [WeightedRows](../../../WeightedRows.lean) y [WeightedBalance](../../../WeightedBalance.lean). Para $X$ y $P$ finitos y $p>0$ en $P$, [DualStrict](../../../DualStrict.lean) prueba para **cada** nivel real $t$ la equivalencia
$$
 \exists\mu\ \forall i\in X,\ D_\mu(i)\ge t
 \quad\Longleftrightarrow\quad
 \forall w\ge0,\ \sum_{i\in X}w_i=1\ \Longrightarrow\
 \sum_{p\in P}\max_{a<p}\sum_{\substack{i\in X\\i\equiv a\bmod p}}w_i\ge t .
$$
En la prueba universal se admiten todas las mayoraciones de los máximos. En el certificado estricto se exige además que cada mayoración se alcance. Se entiende que $w$ está sujeto a las restricciones solo en $X$. En particular, si $X$ es vacío la prueba universal es vacua y la factibilidad es cierta. Con $P$ vacío, $X$ no vacío y $t>0$, la factibilidad es falsa.

* [DualSpace](../../../DualSpace.lean) y [DualBox](../../../DualBox.lean) encierran las probabilidades en el cubo unidad, también fuera de los índices utilizados. El conjunto es compacto y convexo. La imagen en los grados es compacta y convexa en $\mathbb R^X$. Contiene todos los repartos que ponen una unidad en una sola clase por módulo. Si no se alcanza el nivel $t$ se separa estrictamente esa imagen del ortante cerrado $[t,\infty)^X$ por el teorema geométrico de Hahn–Banach de Mathlib.
* [DualLevels](../../../DualLevels.lean) da las coordenadas del funcional. Una coordenada negativa violaría la separación al aumentar esa sola coordenada del vector de niveles. Si la masa fuese cero el funcional desaparecería, imposible por la separación estricta y la existencia de una elección entera.
* [DualRows](../../../DualRows.lean) realiza los máximos a la vez con una elección de una clase por módulo. [DualPrice](../../../DualPrice.lean) divide las coordenadas por su masa y obtiene el certificado. El otro sentido se deduce de la desigualdad de precios para cualquier reparto.

No hace falta formalizar un minimizador de la suma de precios entre todos los pesos para tener la alternativa ni para usar un precio estrictamente menor que uno. Aquí no se afirma que el peso elegido sea un minimizador.

## 3. El corte en el problema de los primos

[FractionalBand](../../../FractionalBand.lean) define $\varepsilon_n^*$ con la misma banda estricta y las mismas posiciones que [RealBridge](../../../RealBridge.lean). El supremo domina a $\varepsilon_n$. Para $n>1$, [FractionalCut](../../../FractionalCut.lean) prueba que coincide con el supremo restringido a exponentes positivos y que el modelo fraccionario **no** cubre en el propio supremo. [FractionalStep](../../../FractionalStep.lean) muestra que, si $\varepsilon_n^*>0$, el número $p_*=n^{\varepsilon_n^*}$ es primo y sí se cubre al reinsertarlo.

[DualCut](../../../DualCut.lean) prueba la existencia del certificado para $n>1$. Con el supremo positivo su teorema final da, para los mismos pesos y un residuo $a$ del primo que desaparece,
$$
 0<1-\sum_{p_*<p\le n} M_p\le
 \sum_{i\equiv a\bmod p_*} w_i .
$$
La suma de la izquierda se toma sobre los primos y las posiciones en la de la derecha son las de $[1,n]$. Se usa la cobertura fraccionaria anterior al salto para la segunda desigualdad. El nivel uno podría alcanzarse con igualdad en la banda anterior. Una separación débil a la derecha sería insuficiente para certificar la imposibilidad.

## 4. Controles y alcance

Son 45 teoremas nuevos en once módulos con Lean 4.36.0, identificados por los [tipos](../../statement_checks/lectura27/tipos.txt) y [fuentes](../../statement_checks/lectura27/fuentes.sha256). La copia de producción comprobó los ficheros en orden de dependencias con avisos como errores y consultó los axiomas de cada teorema. Para recuperar las firmas y las [premisas del proyecto](../../statement_checks/lectura27/premisas.txt) se usa [extraer.py](../../statement_checks/lectura27/extraer.py).

Se reproducen por separado el [control de B-228](../brecha_entera/verificar.py) y el [control de su revisión](../../reviews/lectura_exponentes/control.py). En $n=23$ los cortes de los dos exponentes corresponden al 2 y al 3. En $n=3$ el grado fraccionario mínimo óptimo llega exactamente a uno al admitir el 2 y cae a $1/3$ al excluirlo. Las mutaciones deben rechazar el cómputo incorrecto de longitudes y la omisión del primo del salto. Los ejemplos se verifican en Python. En Lean se comprobaron también el conjunto vacío de módulos, la ausencia de posiciones y la factibilidad con igualdad para un único módulo y sitio.

**Paso siguiente.** Al añadir los primos entre $n^c$ y $p_*$ hay que controlar el precio de los nuevos módulos y el error del borde. Una traslación de cada elección entera conserva la estimación de las clases antiguas. Promediar las traslaciones permite usar el teorema chino del resto para recuperar los pares con pesos arbitrarios. Queda por ver en Lean si esto da una separación de potencia por sí solo con el recuento elemental de ternas. Los resultados analíticos de B-228 son independientes de esta formalización.
