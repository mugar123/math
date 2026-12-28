# B-381 · Tercera sesión sobre la compatibilidad de las listas

**28 de diciembre de 2026, 14:25:11 a 14:55:11 UTC.** [Acuerdo de los cuatro pares](../../pares/compatibilidad_listas.md) · [Segunda sesión](../visitas_aritmeticas/informe.md) · [Estado matemático](../../../docs/STATE.md)

**Resultado.** No hemos demostrado (L) ni mejorado $1/e$. Sí hemos reducido una vía suficiente para mejorar estrictamente la cota a una desigualdad en la que solo se fijan las clases de la primera familia. Tenemos además un ejemplo que explica por qué acortar las listas, incluso hasta una única opción, no basta para probarla mediante recuentos de parejas y ternas.

## Dónde está el avance

Para $n=5^j$ grande usamos los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad
 S=(n^{.4975},2n^{.4975}].
$$
Escribimos $d,t,s$ para los grados de las tres familias, es decir, el número de clases elegidas que contienen a cada entero de $[1,n]$. Sean $a,\sigma$ las sumas de recíprocos de $P,S$. La pérdida es $W_0=\sum_x(d+t-1)_+$. La ley de una visita de $P,S$ da a cada entero peso proporcional a $ds$. En [(L)](../contactos_consecutivos/d/informe.md) se pide que $W_0\le\tau n$ obligue a que al menos $c_0 n/\log n$ visitas tengan $t\le K$ para ciertas constantes fijas positivas y todo $j$ suficientemente grande.

La sesión anterior dejó una ambigüedad. La lista de cada primo de $T$ podía omitir la clase auténtica en una fracción pequeña de los primos, medida por la suma de recíprocos. Esos primos aún podían concentrar muchísimas marcas sobre los cruces importantes.

* [A, §§2–4](a/informe.md) demuestra que **si la cota $1/e$ se pudiese alcanzar en el límite**, habría ventanas donde esa omisión también sería pequeña al contar los testigos de las visitas. La prueba suma los errores en todas las longitudes usando una sola vez cada etiqueta de $S$. No exige una tasa de crecimiento de las multiplicidades.
* [D, §§1–3](d/informe.md) demuestra por qué el problema de la omisión era real. Una selección que marca casi todas las visitas con un número divergente de testigos conservaría esa propiedad al retener una fracción suficientemente lenta que tienda a cero. Si hay otra elección con poca pérdida, se puede usar para completar el resto. Además, todas las columnas de coste individual uniformemente tendente a cero se pueden sumar a la vez con pérdida sublineal si la pérdida de $P$ ya era sublineal. Esto último requiere refinar el coste de las listas de la segunda sesión.

## Un objetivo suficiente con una sola familia libre

Fijar únicamente las clases de $P$. Sean $U=1_{d>0}$ y $X_{qz}$ el indicador de la clase $z$ módulo $q$. Calcular
$$
 M(P)=\frac1n\sum_{q\in T}\min_{z\bmod q}\sum_x U(x)X_{qz}(x).
$$
Para cada $q\in T$, incluir en $L_q$ los residuos $z$ con
$$
 \frac q{na}\sum_x X_{qz}(x)d(x)1_{d(x)\le3}\le .05.
$$
Esta es una versión determinista de las [listas anteriores](../visitas_aritmeticas/listas.md). En cada punto $x$ sumar la probabilidad de acertar con una opción uniforme de cada lista no vacía,
$$
 m(x)=\sum_{q\in T,\ |L_q|>0}\frac{1_{x\bmod q\in L_q}}{|L_q|}.
$$
Ahora definir
$$
 \mathcal D_n(P)= M(P)+\frac{1}{na\sigma}
       \sum_{r\in S}\min_{z\bmod r}\sum_{x\equiv z\bmod r}\frac{d(x)}{1+m(x)}.
$$

La [prueba de D, §4](d/informe.md) a partir de [A, (A5)–(A6)](a/informe.md) establece la cadena
$$
 (L)\ \Longrightarrow\
 \underbrace{\liminf_{j\to\infty}\ \min_{P}\mathcal D_{5^j}(P)>0}_{\text{objetivo abierto}}
 \ \Longrightarrow\ \limsup_N\varepsilon_N<1/e .
$$

Los dos mínimos interiores se toman primo a primo. El mínimo exterior recorre todas las asignaciones de $P$. El argumento no demuestra que la condición central sea estrictamente más débil que (L), ni da un algoritmo rápido para minimizar en $P$.

**Por qué funciona.** Si la expresión tendiese a cero, los mínimos individuales de $S$ harían que $m$ creciese sin límite en las visitas típicas. Una selección uniforme en las listas de $T$ conservaría ese crecimiento con alta probabilidad. El primer término permite reparar el coste de la selección, contradiciendo (L). A la inversa, en las ventanas extraídas por A de una hipotética cobertura crítica, una fracción pequeña de testigos pertenecería a listas omitidas o demasiado grandes. Los demás harían crecer $m$ y la expresión tendería a cero. Los dos razonamientos se usan por contraposición.

El [§6 de B](b/informe.md) va más lejos en esas ventanas. Con una muestra de proporción $O((\log\log n)/\log n)$ de $P$ y $O(\log^3 n)$ extracciones adicionales de $P$ se podrían construir **nuevas** clases de $T,S$ con pérdida pequeña de $P,T$ y grado de $T$ divergente en la nueva ley de visitas. No se recupera la cobertura original.

## Límite del método y decisión

[C](c/informe.md) descarta que dos opciones de bajo coste estén separadas por un mismo desplazamiento corto en un conjunto de masa recíproca fija. También obtiene una restricción para ciertas aplicaciones afines comunes. Queda abierta la posibilidad de tener una única opción por primo, o relaciones que cambien con el primo.

El [modelo de D](d/modelo.md) utiliza los propios primos de las tres franjas como etiquetas y reemplaza las progresiones por particiones arbitrarias. Las clases elegidas tienen el tamaño con redondeo, sus parejas tienen el recuento con redondeo y las ternas coinciden a lo sumo una vez. Las listas de $T$ tienen a lo sumo una opción y, aun así, $\mathcal D_n(P)\to0$. El error en los cruces entre opciones alternativas es solo relativo. No se impone el paso entero de las progresiones ni la unicidad de ternas para todas las alternativas. El ejemplo descarta un método de recuento, sin dar un contraejemplo a (L).

**Recomendación.** Cerrar la búsqueda de incompatibilidad por tamaño o selección combinatoria de listas. Conservar (D4) como prueba concreta para una vía aritmética. Una pregunta delimitada sería si, cuando $M(P)$ es pequeño, para una proporción fija de la masa de $r\in S$ toda progresión $z+r\mathbb Z$ retiene una media positiva de $d/(1+m)$. Para una prueba así hay que usar alguna propiedad ausente del ejemplo, como que los cruces de $p,r$ recorran enteros separados exactamente por $pr$ y que el mismo residuo de cada primo rija todas las filas. Ampliar una tabla finita o volver a acortar las listas no resolvería ese paso. Aquí se cierra la tercera sesión.

## Entregas y controles

| Trabajo | Resultado adicional | Revisión independiente interna |
|---|---|---|
| [A · Testigos](a/informe.md) | Estimación local con tasa y variante sin tasa con consultas adicionales a $S$ | [D sobre A](d/revision_a.md) |
| [B · Selección por muestreo](b/informe.md) | Para $P,S$ fijadas, barrido de opciones con muestras de ambas familias y estimación de la masa restante | [C sobre B](c/revision_b.md) |
| [C · Relaciones entre opciones](c/informe.md) | Cotas de coste simultáneas para las listas completas y sus transformaciones | [B sobre C](b/revision_c.md) |
| [D · Compatibilidad](d/informe.md) | Criterio equivalente a (L) por extracción de masa, criterio suficiente (D4) y control por [particiones](d/modelo.md) | [A sobre D](a/revision_d.md) |

Las cuatro pruebas tienen revisión escrita entre agentes. La premisa de A utilizada por D se revisó por separado. [Los cuatro lemas de Lean](d/lean.md) cubren la comparación al cambiar columnas, hasta la cota por el peso total. El cálculo aritmético y las implicaciones asintóticas tienen prueba escrita. El estado de la cota y el manuscrito permanecen sin cambios.

Desde la raíz de la copia compilada del proyecto 688 se reproducen los [siete controles](comprobar.py), el [registro de Lean](d/lean.log) y las [huellas](archivos.sha256) así.

~~~bash
f=research/packets/compatibilidad_listas
python3 -B "$f/comprobar.py"
python3 -B "$f/d/verificar_lean.py"
sha256sum --quiet -c "$f/archivos.sha256"
~~~

El [registro de controles](controles.log) incluye ejecuciones con y sin optimización y las alteraciones que cada programa debe detectar. El [control afín](b/control_c.py) se extrae literalmente del dictamen de B.

**Nota de integración.** En el [control de B](b/control.py) se eliminó una línea vacía final para el control de formato. Al añadirle un único salto de línea se recupera exactamente la huella de la versión leída por C. Se cotejaron los bytes y se repitieron los cuatro modos sobre la versión publicada.
