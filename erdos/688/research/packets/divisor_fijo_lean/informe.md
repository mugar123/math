# B-363 · Del divisor fijo a la densidad de una franja

Orquestador de Codex, lote 273, 28 de diciembre de 2026 UTC. Base 042912d72e70f2079ce95eede1d599288ab55081, copia de trabajo 04835e783230080aad9d59889fdfec56dc8c31e2, rama r20/divisor_fijo_lean, versiones 160/15/336. Enunciados del espacio de nombres `Erdos688.Fixed`.

## 1. Pregunta y respuesta

El [apartado 1 de B-357](../denominadores_intervalos/informe.md) cambia una elección de clases por un problema sobre el máximo común divisor de los valores enteros de un polinomio. El primer objetivo es verificar las dos direcciones en Lean y enlazarlas con la [transferencia de B-356](../umbral_general_lean/informe.md). Para el logaritmo del divisor completo doy además una condición sobre **un solo tamaño de conjunto**, en vez de pedir la cota para todos los conjuntos de tamaño al menos un umbral.

Sea $I=\{1,\ldots,M\}$, $T\subseteq I$ y
$$
 N(T)=\gcd_{z\in\mathbb Z}\ \prod_{x\in T}(z-x).
$$
Fijados $0<t<1$ y $\gamma>t^2/(e-1)$, basta demostrar, para todo $M$ suficientemente grande, que
$$
 \boxed{\quad |T|=\lfloor tM\rfloor\quad\Longrightarrow\quad
      \log N(T)\ge\gamma M\log M\quad\text{para todo }T\subseteq I.\quad} \tag{1}
$$
La conclusión es $\limsup_n\varepsilon_n<1/e$. Con $t=6/7$ y $\gamma>4/7$ la conclusión es incluso $\limsup_n\varepsilon_n<0.359986$. Estas dos implicaciones se encuentran en [FixedSlice.lean](../../../FixedSlice.lean). La cota universal de (1) **sigue abierta** con los parámetros requeridos. El hecho de poder elegir $t$ de antemano y el factor cuadrático no demuestran que la condición sea alcanzable.

## 2. Qué pasa cuando hay muchas raíces en un resto

En [FixedDivisor](../../../FixedDivisor.lean) se usa el valor absoluto para pasar al máximo común divisor natural. Los divisores comunes se buscan entre los de la evaluación en $-1$, distinta de cero para cualquier conjunto de raíces naturales. Su mínimo común múltiplo es positivo. `divisor_spec` da la equivalencia de divisibilidad con los productos originales con signo, para todas las evaluaciones enteras, incluidas las raíces.

Para $p$ primo escribo $k_c=\#\{x\in T:x\equiv c\bmod p\}$ y $m_p=\min_c k_c$. Dos propiedades no requieren condición de tamaño en $p$.
$$
 m_p\le v_p N(T),\qquad m_p=0\ \Longrightarrow\ v_p N(T)=0.       \tag{2}
$$
En cada evaluación al menos $m_p$ factores son múltiplos de $p$. De haber una clase vacía se evalúa en un representante de ella y el producto es primo con $p$. Son `least_le_order` y `order_zero_of_miss`. Así se evitan las valuaciones de una evaluación nula.

Si $M<p^2$, se tiene
$$
                         m_p=v_p N(T).                               \tag{3}
$$
La prueba de [FixedLift](../../../FixedLift.lean) toma una clase **mínima**, con $p m_p\le |T|\le M<p^2$. De sus $p$ representantes en $[0,p^2)$ queda libre al menos uno $z$. Para cada raíz $x$, el entero $|z-x|$ está entre 1 y $p^2-1$. Su exponente es uno en la clase elegida y cero en las demás. El producto en $z$ da la cota superior. La elección de $z$ puede depender de $p$. Por ejemplo, si $p=2$ y $T=\{1,2,3\}$, la clase impar tiene dos raíces y la mínima solo una. Si $T=\{1,2,3,4\}$ y $p=2$, se tiene $m_p=2$, mientras que el divisor fijo es $4!=24$ y tiene exponente tres.

## 3. Mínimo exacto sin requerir (3)

Sea $\mathcal P=\mathcal P(M,a,b)$ el conjunto de primos de $M^a<p\le M^b$ y $U_z=\bigcup_{p\in\mathcal P}\{x\in I:x\equiv z(p)\bmod p\}$. Se obtiene para todo $M\ge0$ y toda franja
$$
 \min_z|U_z|=
 \min_{S\subseteq I}\left(|S|+\sum_{p\in\mathcal P}v_p N(I\setminus S)\right).   \tag{4}
$$
En [FixedCost](../../../FixedCost.lean), `minimum_le_cost` elige para cada primo una clase con el menor número de términos fuera de $S$. La unión tiene cardinal a lo sumo el lado derecho sin minimizar, por (2). En la otra dirección basta $S=U_z$ para una elección óptima. Todo primo de la franja tiene una clase sin raíces en el complemento, con lo que el coste es exactamente $|U_z|$. El argumento sirve si la franja está vacía y para $S=I$. Distingue la igualdad de los dos mínimos de la identidad individual para cada primo.

## 4. La parte de una franja

Defino $P_{a,b}(T)=\prod_{p\in\mathcal P}p^{v_p N(T)}$. Para $a>0$, escribo $F_{a,b}=\liminf_{M\to\infty}\min_z |U_z|/M$. [FixedLog](../../../FixedLog.lean) y [FixedCriterion](../../../FixedCriterion.lean) dan
$$
\begin{split}
 F_{a,b}>0\quad\Longleftrightarrow\quad
 \exists\epsilon,\eta>0\quad \forall M\text{ grande}\quad
 \forall S\subseteq I,\quad |S|\le\epsilon M\ \Longrightarrow\
 \log P_{a,b}(I\setminus S)\ge\eta M\log M.                              \tag{5}
\end{split}
$$

Si $F_{a,b}>\delta>\epsilon>0$, se puede tomar $\eta=a(\delta-\epsilon)$. En efecto (4) exige al menos $(\delta-\epsilon)M$ factores primos contados con repeticiones. La dirección inversa da $F_{a,b}\ge\epsilon$, pues la unión de densidad menor que $\epsilon$ violaría la desigualdad al tomarla como $S$. Para el extremo exacto $F_{a,b}\ge\delta$, `density_iff` pide la condición para todo $\epsilon<\delta$, con $\eta$ y el umbral de $M$ permitidos en función de $\epsilon$.

En $0<a<b\le1$ la parte derecha de (5) implica mejora estricta en $1/e$ si $a\ge 1/(e-1)$, e incluso si $a>(1-\epsilon)/(e-1)$ por el argumento de completar la franja de B-356. Con $a=3/4$, $b=99/100$ y $\epsilon=10504/100000$ da menos de $9/25$. Todas las elecciones de clases de la franja se consideran de nuevo para cada $M$. El enlace con el exponente original se hace por `RowFraction.strict`, `shifted` y `below36`.

## 5. Un solo tamaño de conjunto

Una evaluación en cero muestra que $N(T)\mid M!$. Para el tamaño de las raíces uso la afirmación más fuerte
$$
                               N(T)\mid |T|!.                             \tag{6}
$$
En [FixedFactorial](../../../FixedFactorial.lean) se aplica el operador de diferencia hacia delante de paso uno al producto mónico de grado $d=|T|$. Su diferencia de orden $d$ es la constante $d!$. La divisibilidad de todos los términos se conserva al restar. En particular el caso vacío no requiere grado positivo.

Los [lemas de Legendre](../../../PrimeMassFactorial.lean) y [de Mertens](../../../PrimeMass.lean) dan para $0\le a\le1$, $M\ge1$,
$$
 \log N(T)\le |T|(a\log M+\log4+2)+\log P_{a,1}(T).                     \tag{7}
$$
En [FixedHead](../../../FixedHead.lean) se suman los exponentes de $d!$ para los primos hasta $M^a$ con todas sus potencias. Para $p>M^a$ se usa la parte de la franja y que ningún primo mayor que $M$ divide $N(T)$.

El [primer corolario](../../../FixedTotal.lean) pide una cota $\gamma M\log M$ para el logaritmo completo siempre que $|I\setminus T|\le\epsilon M$. Con $a+\eta<\gamma$, (7) y $|T|\le M$ dan la cota de (5). Sirve $\gamma>(1-\epsilon)/(e-1)$ con $\epsilon,\gamma>0$. Esto permite también la igualdad en el umbral clásico $\gamma=1/(e-1)$ si la hipótesis se tiene con $\epsilon$ fijo positivo.

Para [el segundo corolario](../../../FixedSlice.lean) elijo cualquier $0<a<1$ con $at<\gamma$. Si alguna asignación de clases para $M^a<p\le M$ ocupase menos de $(1-t)M$ sitios, podría escoger entre los libres un $T$ de cardinal $\lfloor tM\rfloor$. Entonces $P_{a,1}(T)=1$ por (2), luego por (7)
$$
 \log N(T)\le t M(a\log M+\log4+2).
$$
Esto contradice (1) en cuanto $(\gamma-at)\log M>t(\log4+2)$. Por tanto $F_{a,1}\ge1-t$. Para obtener la mejora estricta de $1/e$ elijo
$$
             \frac{t}{e-1}<a<\min(1,\gamma/t).
$$
Tal elección existe bajo (1), y se aplica B-356 con $\delta=1-t$. Para la meta numérica uso $t=6/7$, $a=2/3$, de donde $at=4/7$, $F_{2/3,1}\ge1/7$. Se aplica directamente la desigualdad comprobada en `RowFraction.cut_seventh`. Esta especialización del criterio para $0.36$ se refiere a conjuntos de tamaño exacto. No exige una mejora puntual para todos los tamaños mayores.

## 6. Controles y alcance

En la rama de trabajo, con Lean 4.36.0 y las dependencias del proyecto, se añadieron los nueve módulos al principio de la ruta de búsqueda en un directorio de compilación independiente. El único módulo de Mathlib que faltaba en la copia de construcción se preparó con `lake build Mathlib.Algebra.Group.ForwardDiff`. Las fuentes del proyecto importadas de la ronda 31 son las mismas que las compiladas. Desde una copia con la caché de dependencias y las importaciones de la ronda 31 construidas, se puede repetir la comprobación específica así.

~~~sh
set -eu
carpeta=$(mktemp -d)
export LEAN_PATH="$carpeta:$(lake env printenv LEAN_PATH)"
for m in FixedDivisor FixedLift FixedCost FixedLog FixedCriterion FixedFactorial FixedHead FixedTotal FixedSlice
do
  lean -DwarningAsError=true -o "$carpeta/$m.olean" "$m.lean"
  leanchecker -v "$m"
done
~~~

Elaboré los módulos en orden de dependencia y después reproduje cada uno con el núcleo. Se corrigieron un argumento sin uso y una reescritura en la dirección equivocada antes del resultado final. Los nueve pasaron y las 51 declaraciones públicas imprimieron solo subconjuntos de `propext`, `Classical.choice` y `Quot.sound`. El [extractor](../../statement_checks/lectura32/extraer.py) fija los [enunciados](../../statement_checks/lectura32/tipos.txt) y [premisas](../../statement_checks/lectura32/premisas.txt) por separado para una lectura independiente. La integración completa se registra aparte.

El [contraste entero](verificar.py) usa exclusivamente la biblioteca estándar de Python. Para calcular el divisor fijo de un polinomio de grado $d$ bastan $d+1$ argumentos consecutivos. La diferencia de orden $d+1$ se anula y expresa cada evaluación siguiente o anterior como combinación entera de las demás en esa ventana. Esto justifica el algoritmo finito. La definición de Lean cuantifica directamente sobre todos los enteros.

~~~text
CONTROL_OK [8191, 46549, 4294, 30693, 78] [138, 10579, 48, 48, 44] 1/20000 [8191, 5652, 75, 5577]
VIOLATION: igualdad, corte, extremo, vacío, margen, grado
~~~

* Para $0\le M\le12$ se verifican 8.191 conjuntos, con dos ventanas de evaluación, y 46.549 contrastes de valuaciones. En 4.294 la desigualdad de (2) es estricta. Se verifica la igualdad en las 30.693 comparaciones con $p^2>M$. En 78 de ellas hay alguna clase con al menos $p$ raíces.
* Se comparan los dos mínimos de (4) en 138 franjas de primos consecutivos, también vacías, y 10.579 asignaciones. En las 48 franjas que empiezan en un primo pequeño el conjunto vacío de puntos iniciales no minimiza el coste. La comprobación se refiere solo a estos ejemplos. El dictamen independiente encontró que la primera versión del control usaba el índice de $S=I$ en lugar de $S=\varnothing$. En la corrección del 28 de diciembre, el coste en `costs[-1]` se contrasta con la suma de las valuaciones de $M!$. En 44 de las 48 franjas difiere de `costs[0]`. Una sexta perturbación recupera el índice erróneo y el control la detecta por primera vez en $M=4$ con el primo 2, donde el coste correcto es 3 y el erróneo es 4. La corrección no cambia las declaraciones de Lean.
* Para la cota desplazada el programa usa $\sum_{j=0}^9 1/j!<e<11/4$. La cota superior se obtiene, por ejemplo, sumando hasta el término de índice tres y acotando el resto por $(1/24)/(1-1/5)$. Con $\gamma=3/4+1/10000$ la mitad de la holgura en el corolario de [FixedTotal](../../../FixedTotal.lean) es $1/20000$.
* El último vector cuenta 8.191 pruebas de (6) con signo y 5.652 casos donde se puede extraer el subconjunto exacto de los huecos. En 75 el tamaño es cero y en 5.577 el tamaño es positivo y la franja tiene primos. La negativa impone la igualdad universal en (2), altera por separado los extremos de la franja, quita el margen en el logaritmo y reduce el grado del factorial en una unidad.

Ejecuté el programa, los de B-356 y B-357 y los dos controles de sus lectores con y sin `-O`, tanto en positivo como con `--self-test`, cada proceso con límite de siete segundos y 2.000.000.000 bytes. Códigos cero y diez respectivamente, texto idéntico al cambiar la optimización. También pasaron los dos recibos de B-356 y B-357 con `python3 -B research/comprobar.py --kit denominadores_intervalos umbral_general_lean`.

**Límite y siguiente ensayo.** La cota $1/2-o(1)$ de B-357 (21) se refiere a conjuntos a los que se retiran $o(M)$ puntos. No se aplica a una proporción fija como $1/7$. La reducción (1) sugiere buscar una cota para el logaritmo mínimo en función de $t$ y, en la dirección contraria, una forma de elegir mejor los $\lfloor tM\rfloor$ puntos en el argumento del §5. Por ejemplo se puede buscar un traslado $x+h$ que tenga un factor primo grande y usar el tamaño del cofactor en vez del factorial completo. Es el problema separado de B-367. Ninguno de estos pasos ha demostrado por sí solo un margen constante en el #688.

## 7. Fuentes

* [B-357](../denominadores_intervalos/alcance.md), §§1 y 6 del [informe](../denominadores_intervalos/informe.md) del orquestador y [dictamen independiente](../../reviews/lectura_divisor357/informe.md). Se utilizan como referencia matemática y se reconstruyen los pasos en Lean.
* [B-356](../umbral_general_lean/alcance.md), producción de Codex y [dictamen](../../reviews/lectura_fraccion356/informe.md). Las importaciones fijan las definiciones de los sitios y del límite inferior, las dos reducciones y las instancias numéricas. El [estado](../../../docs/STATE.md) se actualiza después de revisión.
* Mathlib en la versión fijada por el proyecto. Se emplean en particular los lemas sobre productos de polinomios mónicos y la fórmula `Polynomial.fwdDiff_iter_degree_eq_factorial` de las diferencias. Los ficheros [fuentes](../../statement_checks/lectura32/fuentes.sha256) y [premisas](../../statement_checks/lectura32/premisas.sha256) recogen las huellas SHA-256 de las fuentes de los enunciados. Estas son las de la entrega del autor.

~~~text
9b213b3873dc4092eb4b6245f811b08617fa7df35c3f75611cecac0723bbc701  FixedDivisor.lean
6ae0d46885fe6da54121288da4513fd2eb45e18dcb1fccde7c687f3dce238e0e  FixedLift.lean
875435c4377f071d435082710caa69b4133e1cc29a88b312feb918cc4e7f417d  FixedCost.lean
9fd234caf8dd47361da656017c03a93b2acb1c9932db49a243843d2f5397e6c4  FixedLog.lean
a46d5da4956b144c0a62381b9676ecabc7e03ab46f5c44f9a1cb29165b2f7043  FixedCriterion.lean
4c13582f3eadc5f3caa71b4125331cf0bc5effdf86eb175d48bfeb3c4d3fa2bc  FixedFactorial.lean
2030bd9a1e01c50507dd48d649611856f5788efd8b770aaf686208264202dc72  FixedHead.lean
5b0bd49940916c677682cb571236595942f1156e144b7e4c45fbf5e2c5ea6fcf  FixedTotal.lean
ee6074a736e4ce0d4a34bfbf1760faa26c0eca90ff4e143e4891bdf656e5df4d  FixedSlice.lean
a98de3e5d7b79cfd9d51d3fc816e521fb41922180d872c02d28a1fcfc1bff4fa  research/packets/divisor_fijo_lean/verificar.py
~~~
