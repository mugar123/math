# B-235 · Un traslado común para la masa de pares

**Lectura independiente de Codex, agente lectura_giro.** He revisado el módulo y el informe de media_traslados. Reserva `0b4cd2146d4353753751cc3b7cdb285b0cac14da`, rama `r20/lectura_giro`, copia y referencia local inicial `main` en `cedf16ea88153fa1ac753758536ab0bf31962225`, sin remoto. Versiones de estado, prioridad y catálogo 70, 10 y 114. La diferencia entre reserva y copia solo afecta al catálogo.

## Reconstrucción previa al cotejo del informe

Mi prueba de refutación inicial consiste en cambiar el representante de la clase por uno mucho mayor que el sitio y concentrar el peso en un extremo. Compruebo también que el coste de redondear cubre las parejas fuera de la diagonal. El criterio de cierre es justificar la elección de un solo índice para la aplicación a B-236 o identificar la primera implicación falsa.

En [GapTranslate.lean](../../../GapTranslate.lean) leo la siguiente afirmación. Sean $n,h$ naturales con $h\ge1$, $S$ un conjunto finito de primos, $a$ una función de naturales en naturales y $w$ una función real en los naturales. En $I=[1,n]\cap\mathbb N$ se exige $w_m\ge0$ y $\sum_{m\in I}w_m=1$. Escribo

$$
d_j(m)=\#\{p\in S:m\equiv a_p+j\pmod p\},\qquad
A=\left(\sum_{p\in S}1/p\right)^2-\sum_{p\in S}1/p^2,\qquad
P_j=\sum_{m\in I}w_m d_j(m)(d_j(m)-1).
$$

Para cada $\kappa\in\mathbb R$ con $|S|^2\le h(A-\kappa)$, `pick` da algún $j\in\{1,\ldots,h\}$ con $P_j\ge\kappa$. El índice puede depender de la asignación y del peso completos. Se usa el mismo índice en todos los sumandos. La cota es agregada. No presupone cobertura ni $h\le n$, cota superior del peso o admisibilidad especial de los primos. Si $n=0$, la condición de masa es imposible. Si $|S|\le1$, se fuerza $\kappa\le0$ y todos los $P_j$ son cero.

**Cuenta directa.** Fijo $m$. Por cada par ordenado $p\ne q$ de $S$, las dos ecuaciones para $j$ tienen una clase de soluciones módulo $pq$. En efecto, partiendo de una solución módulo $p$ y sumando múltiplos de $p$, se recorren una vez todas las clases módulo $q$ en $q$ pasos por coprimalidad. La diferencia de dos soluciones es múltiplo de $pq$. En $1,\ldots,h$ hay exactamente $\lfloor h/(pq)\rfloor$ soluciones más una si el representante positivo mínimo está en $[1,h\bmod pq]$. En particular, el residuo cero aparece por primera vez en $pq$. Sumando y usando que cada sitio aporta un término por **cada orden**,

$$
\sum_{j=1}^h d_j(m)(d_j(m)-1)
\ \ge\ \sum_{p\ne q}\lfloor h/(pq)\rfloor
\ \ge\ hA-|S|(|S|-1)\ \ge\ hA-|S|^2\ \ge\ h\kappa.
$$

El redondeo más fino se deduce aquí por cuenta directa. En Lean se emplea el margen $|S|^2$. Multiplico por $w_m\ge0$ y sumo sobre $I$. Al conmutar sumas resulta $\sum_j P_j\ge h\kappa\sum_m w_m=h\kappa$. Si todos los $P_j$ fuesen menores, la suma de los $h\ge1$ términos sería estrictamente menor. Esta elección se hace **después** de ponderar.

**Correspondencia con la fuente.** Para el cálculo por filas de `degree_swap`, el representante natural $r_p=(p-1)a_p+m$ cumple $a_p+r_p=pa_p+m$ porque $p\ge2$. Sumar y cancelar $a_p$ en la congruencia da $r_p\equiv j\iff a_p+j\equiv m$. Por tanto ambos filtros de `Energy.degree` coinciden en cada primo. En `pair_real`, $d=0$ da cero incluso con resta truncada de naturales y $d\ge1$ permite convertir el producto de `Erdos688.pairs` en $d^2-d$ real.

En [OverlapKernel.lean](../../../OverlapKernel.lean), `off_sum` anula $p=q$ en el producto doble. Con indicadores de incidencia, el cuadrado de cada indicador es él mismo y `off_hit` resta el grado de $S\cap S=S$. Con recíprocos, `off_weight` resta $\sum 1/p^2$. En ambas identidades quedan exactamente los mismos pares ordenados. En `off_row` la diagonal ya es cero. Para $p\ne q$, `prime_iff_isPrime` permite aplicar [pair_bounds](../../../PairCount.lean) a los dos primos. He seguido la construcción de la clase por coprimalidad en `crt_exists` y `pair_as_class`, y las dos cotas de [PrimeBridge.lean](../../../PrimeBridge.lean). La inferior usa el representante entre 1 y $pq$ en cada bloque completo y la superior distingue soluciones por el cociente de $j-1$ entre $pq$. El filtro sobre la lista sin repeticiones tiene la misma longitud que el cardinal de su conjunto. El error respecto de $h/(pq)$ tiene módulo a lo sumo uno, incluso para $pq>h$.

Así, `together_round` aplica dos veces la desigualdad triangular. Su lado inferior da $- |S|^2\le\sum_j d_j(m)(d_j(m)-1)-hA$. Es el signo que utiliza `at_site` al especializar ambas familias a $S$ con clases $r$. Por `Window.interval`, `List.range' 1 h` da precisamente $1\le j<1+h$, de cardinal $h$. Finalmente, `pick` usa `exists_le_of_sum_le` sobre el intervalo no vacío, con la función constante $\kappa$ a la izquierda. Solo se multiplica una desigualdad por el peso dentro de $I$.

## Cotejo y tentativas de refutación

**Dictamen favorable para el lema finito.** El [informe de media_traslados](../../packets/media_traslados/informe.md) coincide con esta lectura, incluida la dependencia del testigo. Rehice su ejemplo de $a_2=a_3=8$, $n=5$, $h=13$ y peso igual en los extremos. La suma vale uno exactamente en $j\in\{3,5,9,11\}$, por encima de $1/39$. Los siguientes ensayos separan afirmaciones próximas.

* Para $m=1,p=3,a_p=5,j=2$ hay acierto, pues $5+2\equiv1$. La resta natural truncada de $1-5$ produce cero y la inversión $5-1$ da residuo uno. Ambas perderían el acierto.
* Sean $S=\{2,3\}$, $a=0$, $n=6$, $h=30$ y peso uniforme. Cada traslado acierta con ambos primos en un sitio y $P_j=1/3$. El umbral es $1/5$. Al omitir la diagonal recíproca subiría a $101/180>1/3$. Contar parejas sin orden daría $1/6<1/5$. El mismo fallo surge al mantener el orden y reducir la masa a $1/2$.
* Para esos mismos primos, clases y $h$, con $n=2$ y peso puntual en 1 o en 2, los índices buenos para $\kappa=1/5$ se reducen, respectivamente, a $1$ o $2$ módulo 6. No existe un índice universal para todo peso, ni uno que funcione punto por punto. Con $h=0$ y $S$ vacío se cumpliría la premisa aritmética sin existir índice alguno.
* En $n=15$, $h=14$, $S=\{2,3,5\}$ y $a=0$, pongo peso cero en los pares y $(-1,-2,-2,0,-1,1,1,5)$ en los impares, por orden. La suma es uno, $A=2/3$ y el umbral es $1/42$. Los únicos $P_j$ no nulos son $P_1=P_3=-2$. Retirar la no negatividad sí invalidaría la conclusión incluso con umbral positivo.
* Sustituir primos distintos por módulos arbitrarios falla ya para $2,4$ con clases $0,1$. No pueden coincidir tras ningún traslado. Con $h=20$ la fórmula daría $1/20$.

## Qué permite el testigo en B-236

En [B-228](../../packets/brecha_entera/informe.md) consulté como antecedente los §§1, 2 y 7.2. Su promedio truncado de pesos para $0\le j<h$ puede perder masa. La prueba actual conserva el peso normalizado y traslada las clases para $1\le j\le h$. B-235 no utiliza como premisas las estimaciones de B-228.

Para aplicar [GapMoment.force_charge](../../../GapMoment.lean) se requiere además $\kappa>0$, $0\le w_m\le B$ en $I$, $B\ge0$ y $S$ formado por primos $n^{9/25}<p\le n$. Al extraer el testigo $j$ de `pick`, la desigualdad resultante es literalmente su hipótesis `hp` para la asignación `fun p => a p + j`. En particular, con $Y=\sum_{m\in I}w_m(d_j(m)-1)_+$ se obtiene $\kappa^2\le Y(B|S|^3+2\kappa)$. La compatibilidad del factor dos se ve aplicando Cauchy con medida $w_m(d_j(m)-1)_+$. Resulta $P_j^2\le Y(B|S|^3+2P_j)$ porque $d^2(d-1)_+=d(d-1)(d-2)+2d(d-1)$ y tres primos admisibles distintos tienen producto mayor que $n$, por lo que su terna ordenada coincide en un sitio como máximo. La función $x^2/(B|S|^3+2x)$ es creciente para $x>0$. Este cotejo de la interfaz deja el dictamen propio de B-234 a su revisor.

**Deducción escrita condicional para el borde.** Sean $P$ los primos antiguos, $R$ los añadidos, ambos conjuntos finitos disjuntos, y $S\subseteq P$. Supongo que el peso satisface los topes de [Certificate](../../../Fractional.lean) para $P$, con $\sum_{p\in P}M_p<1$. Si $G$ son los huecos originales de $P\cup R$, traslado **todas** sus clases con el mismo $j$. Para $m>j$ el grado total trasladado $D'_m$ coincide con el original en $m-j\in I$. Por inyectividad de $m\mapsto m-j$ en ese tramo, los huecos de la asignación trasladada tienen peso a lo sumo $B(|G|+j)$. Incluso cuando $j>n$ la cota sigue siendo válida. El exceso total domina el de $S$ y $D'_m=1-\mathbf{1}_{D'_m=0}+(D'_m-1)_+$. En [Weighted.row](../../../WeightedRows.lean) hay que pasar el representante reducido $(a_p+j)\bmod p$ para invocar el tope de cada primo antiguo. Cada clase añadida ocupa a lo sumo $\lceil n/p\rceil$ posiciones. Con $L_R=\sum_{p\in R}\lceil n/p\rceil$,

$$
 1-B(|G|+j)+Y\ \le\ \sum_{m\in I}w_mD'_m
 \ \le\ \sum_{p\in P}M_p+B L_R\ <\ 1+B L_R.
$$

Como $j\le h$, se sigue
$$
 \kappa^2 < B(|G|+h+L_R)(B|S|^3+2\kappa).
$$
Esta consecuencia usa las premisas adicionales indicadas. No se presupone cota previa sobre el número o la distribución de los huecos iniciales. En el problema original, al bajar de $c_*$ a $c\le c_*$ entran precisamente los primos $n^c<p\le n^{c_*}$ si $0\le c_*\le1$, incluido el extremo superior cuando es primo y $c<c_*$. Para cortes mayores basta extender las asignaciones al corte menor, donde el número de huecos solo puede disminuir.

**Siguiente paso.** Formalizar la desigualdad anterior, empezando por la inclusión de huecos trasladados en $[1,j]\cup(G+j)$ y la reducción del representante para los precios. Para $1/e<u<v<3/8$ fijos, si $S$ es la banda $(n^u,n^v]$ contenida en $P$ y $h=\lfloor n^{4/5}\rfloor$, basta la hipótesis usual $\sum_{p\in S}1/p\to\log(v/u)$. En efecto $\sum_{p\in S}p^{-2}\le n^{-u}\sum_{p\in S}p^{-1}$ y $|S|^2/h\le 2n^{2v-4/5}$ para $n$ grande, de modo que cualquier $0<\kappa<\log^2(v/u)$ fijo sirve eventualmente. Esto identifica el margen preciso que necesita el traslado. Quedan fuera de esta revisión la construcción del certificado en el supremo, los límites de banda, las cotas uniformes de $B$ y $L_R$ y el paso al exponente. B-235 por sí solo no resuelve B-236 ni las preguntas del #688.

## Comprobaciones reproducibles y alcance

En [control.py](control.py) usé Python 3.12.14 con enteros y fracciones. Para $n=5$ recorrí todos los subconjuntos de $\{2,3,5\}$ y todas sus asignaciones de residuos reducidos, repitiendo cada asignación no vacía tras añadir $10^{20}p$ a cada representante. Resultaron 143 asignaciones. Para cada sitio comparé los filtros, el recuento por pares ordenados y el obtenido a partir de la primera solución positiva por pareja. Verifiqué cada prefijo $1\le h\le31$, incluido el paso por períodos completos. Para cada vector no nulo en $\{0,1,2\}^5$, dividido por la suma de sus entradas, comprobé máximo, media y umbral exacto $A-|S|^2/h$. Las desigualdades se comparan eliminando denominadores positivos.

El ensayo de enlace usa $n=200$, $h=160$, $S=\{7,11,13\}$, $P=S\cup\{17,19\}$ y $R=\{5\}$ como familias de prueba. Da $j=17$ con $P_j=26/199$ y $Y=13/199$ para $\kappa=911/160160$. Comprueba el precio de cada clase, el borde y la desigualdad condicional en esta familia restringida. Estos cálculos finitos son pruebas de regresión. La demostración general es la reconstrucción anterior.

Ejecuté el fichero directamente y con Python ordinario y optimizado desde `research/reviews`, pasando la ruta absoluta. Desde la raíz de la copia se reproducen con

```sh
python3 -B research/reviews/lectura_giro/control.py
python3 -B research/reviews/lectura_giro/control.py --self-test
python3 -B -O research/reviews/lectura_giro/control.py
python3 -B -O research/reviews/lectura_giro/control.py --self-test
git diff --check
python3 tools/check_public.py
```

En cada modalidad el control ordinario terminó con código 0 y la omisión deliberada de la diagonal con código 10. Ambas salidas fueron por la salida estándar.

```text
CONTROL_OK asignaciones=143 casos=1072786 κ_positivo=377036 enlace_j=17 exceso=13/199
VIOLATION: máximo 1/3 < κ = 101/180
```

El control de espacios terminó sin incidencias, también al contrastar cada fichero nuevo con `git diff --no-index --check`. El control local dio código 0 para 2.246 archivos, 419 módulos, 227 lemas y objetivos, 94 investigaciones y 6 reservas. Esta revisión cubre la lectura de la fuente y el argumento matemático. No compilé Lean ni comprobé objetos binarios. La reproducción formal corresponde a integración.

## Huellas SHA-256

Cotejé los dos archivos del relevo de B-235 y las cinco fuentes de su ficha. Añado las dependencias auxiliares, las interfaces consultadas y el programa de control. Al contrastar con `main` en `709bd15b86817e35b657a82481f090f08a7cacad` (70, 10, 115), los cambios afectaban a otras dos revisiones y al catálogo. Ninguna de estas fuentes matemáticas cambió.

| Fichero | SHA-256 |
|---|---|
| `GapTranslate.lean` | `d5e82a1637725aa014d849b97e5565b0e39faf4f142fbf92c36b068b43b42d4d` |
| `research/packets/media_traslados/informe.md` | `734bcfe39ecf3140da5f4d35955de13d3eca2e5d4c8768ec1eabbea855196eb5` |
| `OverlapKernel.lean` | `36aa7bb772db01d891e517a128f228075a8e679164a5eb3c07f8b16f5a15a119` |
| `Energy.lean` | `a86cc36d44d99608b67f7783e1da1274448024fb29ec8ee855f1539de27a8faf` |
| `WindowBound.lean` | `1f4b55185a84b3a13b2b059bc0c1e9873b0e512e636080483ba9eead515dfa46` |
| `RealBridge.lean` | `61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc` |
| `research/packets/brecha_entera/informe.md` | `91e2fbe354de2eeeb636603f6eb55bef9356d1be7b249fd572a8a6d2a892a585` |
| `Overlap.lean` | `ce96172bde5ceea5dd3075fd1f66f217644a1e884145373cb3140e56f5ad2adb` |
| `PairCount.lean` | `0cff126990dd193d9b85f84174ecb3ab08f0abbde6010837bb952cba2e2e7cb1` |
| `PrimeBridge.lean` | `e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8` |
| `Blueprint.lean` | `12674160fac212935bc5789853dfa612b9c9f90a65dc1235bd4c4a4c9f08ff0f` |
| `GapMoment.lean` | `9ab1f31d3f410e92f85a9eca9677a746c81daa5d454ed44682d4253a1da43884` |
| `Redundancy.lean` | `81e833f2411438fe3aafb04725c217fc5aea79aa47153490623ad34a05b889ea` |
| `concentracion/Centers.lean` | `6ea0d6943f7fc2f2073f05b930d7f397c8372bd1074073ba9020251593d2e5b9` |
| `Fractional.lean` | `e71b6981e0567960eecdea624b54c67f6a85949d512c71eac1b95d56a8b53d25` |
| `WeightedRows.lean` | `ee3b12b6f740c1b9383475ec24e80abe638caee5c76c8af3b5bf8aa2771a5c80` |
| `research/reviews/lectura_giro/control.py` | `42ac0245fd938249be9bae7765605713e2371a4400c72be3d30b0515f0685cdd` |
