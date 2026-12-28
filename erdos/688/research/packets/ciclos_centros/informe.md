# B-384 · Sexta sesión sobre ciclos entre centros diferentes

**28 de diciembre de 2026, 16:08:55 a 16:38:55 UTC.** [Acuerdo de los cuatro pares](../../pares/ciclos_centros.md) · [Quinta sesión](../simultaneidad_r/informe.md) · [Estado matemático](../../../docs/STATE.md)

**Decisión.** Cerramos el intento de demostrar la cota positiva de $\mathcal D_n(P)$ contando estos ciclos. La cota sigue abierta y el límite superior general sigue en $1/e$. La sesión explica por qué aumentar la complejidad de los ciclos no ha aportado el ahorro buscado. Con las columnas comunes que se construyen aquí, se pueden agrupar casi todas las visitas que ya estaban marcadas, con error medido sobre el total. El coste adicional de exigir esa compatibilidad resulta despreciable a la escala que necesitamos.

**Alcance.** Se prueban resultados sobre agrupación, reutilización de las mismas clases y reconstrucción. No se afirma que exista una configuración con $\mathcal D_n(P)\to0$. Tampoco se descartan todas las obstrucciones aritméticas entre centros. Las cuatro aportaciones y los dos anexos se han sometido a lectura cruzada. El manuscrito queda sin cambios.

## Cómo se mide la pérdida

Para $n=5^j$ grande usamos los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad S=(n^{.4975},2n^{.4975}].
$$
Dada una clase por primo de $P$, escribimos $d(x)$ para su grado y $a,b,\sigma$ para las sumas de recíprocos de $P,T,S$. El coste $M(P)$ es la suma sobre $q\in T$ del mínimo número de sitios de $d>0$ en una clase módulo $q$, dividida por $n$. Una clase está en la lista $L_q$ si la suma de $d\,1_{d\le3}$ en ella no excede $.05na/q$. La marca $m(x)$ suma $1/|L_q|$ por cada lista que contiene el residuo de $x$. El [criterio de la tercera sesión](../compatibilidad_listas/d/informe.md) pide separar de cero, uniformemente en las opciones de $P$,
$$
 \mathcal D_n(P)=M(P)+\frac1{na\sigma}
     \sum_{r\in S}\min_z\sum_{x\equiv z\bmod r}\frac{d(x)}{1+m(x)}.
$$
Bastaría para mejorar estrictamente $1/e$. Elegimos una clase por $r\in S$, con vector $Z$ y grado $s(x)$. Una visita $(p,r,x)$ exige las clases de ambos primos. Hay $V=\sum ds\sim na\sigma$ visitas y el sitio de una visita uniforme tiene ley $\mu=ds/V$. Un centro $(x,r)$ reúne todas sus visitas al variar $p$. El segundo término de la fórmula es el mínimo en $Z$ de $(V/(na\sigma))\,\mathbb E_\mu(1+m)^{-1}$.

## Resultado central

En [D, §1](d/informe.md) se sortea un representante común de cada lista corta y se lo activa gradualmente con un parámetro $0\le t\le1$. Una visita está marcada en este sorteo cuando al menos un representante activo contiene su sitio. Sea $C_t$ la fracción máxima de las $V$ visitas que se puede repartir en uno de los tipos de grupos estudiados usando solo las columnas activas. Se exige que no se repitan visitas entre grupos. La igualdad siguiente vale para cada tipo por separado, con un mismo sorteo para todas las entradas y probabilidad de éxito $1-o(1)$,
$$
 1-C_t=\mu(\text{visita sin marca activa})+o(1)=\mathbb E_\mu e^{-tm}+o(1).
$$

* Con $M(P)=o(1)$, $t\ge1/\sqrt{\log n}$ y listas de tamaño hasta $\log^3 n$, [D](d/informe.md) prueba la comparación para los grupos en una fila de la quinta sesión y los dos repartos de [A](a/informe.md) entre filas. Los errores se miden como fracción de todas las visitas. La comparación no obliga a usar una única partición para los tres resultados.
* [A, extensión uniforme](a/universal.md) prescinde de la hipótesis sobre $M(P)$ y trata todo el intervalo de $t$ al permitir listas de tamaño hasta $n^{.06}$ y ciclos de 32 sitios. La versión extendida usa una sola etiqueta de $T$ en el extremo derecho.

En particular, bajo $M(P)=o(1)$, integrar el déficit, multiplicarlo por $V/(na\sigma)$, minimizar en $Z$ y añadir $M(P)$ da una cantidad entre $\mathcal D_n(P)-o(1)$ y $\tfrac43\mathcal D_n(P)+o(1)$. La curva completa permite recuperar el valor con precisión arbitraria mediante combinaciones de signos distintos por [A, (U2)](a/universal.md). El factor $4/3$ compara dos mediciones de la pérdida. No mejora el exponente del problema.

## Qué compatibilidad se fuerza si falla la desigualdad

Los enunciados de este apartado suponen $\mathcal D_n(P)\to0$ en una sucesión y fijan las clases minimizadoras de $S$. Cada construcción usa una sola clase por primo utilizado de $T$ para todos los centros. Pueden diferir las asignaciones de testigos, las muestras y las agrupaciones de visitas entre las construcciones.

1. **Ocho filas en un ciclo.** [A, versión I](a/informe.md) agrupa salvo $o(V)$ visitas en familias de $\lceil n^{.009}\rceil$ caminos de ocho aristas con extremos comunes. Cada dos caminos de una familia dan dieciséis sitios distintos. Ocho saltos $kpr$ alternan con otros ocho $\ell p'q$ con coeficientes no nulos menores que $n^{.12}$ en módulo. Los 32 primos del ciclo son distintos y a cada centro $(x,r)$ se le puede asignar el mismo $q$ para todos sus $p$. Emparejar caminos da al menos $(1-o(1))V/16$ ciclos disjuntos en visitas. Los sitios sí pueden reaparecer entre grupos.
2. **Recuperación de posiciones.** Dada la tabla de nombres $(p,r,p',q)$ de esas visitas, las clases de $O(n^{.202})$ primos de $P$ bastan para recuperar casi todas las posiciones. Con [órdenes de sucesión escogidos antes de agrupar](d/semillas.md) se reduce a $O(n^{.159})$. La tabla completa es un dato de entrada y no se conoce una cota útil de cuántas tablas son posibles.
3. **Dos columnas con el mismo índice.** En el reparto de [B](b/informe.md), para casi toda visita y casi todo índice $k$ hasta $n^{.1335}/\log n$, la pareja de etiquetas de $x,x+kpr$ reaparece al menos $n^{.014}$ veces con ese $k$. El salto en enteros puede cambiar. En la alternativa de un mismo primo bajo frecuente aparecen centros racionales. [C, §3 de su lectura](c/revision_b.md) prueba que cinco etiquetas comunes bastan para identificar el mismo centro racional incluso entre puntos de partida distintos. Falta forzar esas cinco coincidencias o excluir la otra alternativa.
4. **Recuperación de desplazamientos.** [C](c/informe.md) utiliza cuartetos de columnas muestreadas y obtiene grupos de $\lceil n^{.11}\rceil$ caminos de uno o dos enlaces entre filas. Para dos registros del mismo enlace, sus centros, las filas y las dos primeras etiquetas bastan para hallar ambos pasos cuando están en un mismo intervalo corto. [B, §3 de su lectura](b/revision_c.md) quita la restricción del intervalo pagando una recuperación conjunta sobre muchas filas y admite grupos de $\lceil n^{.121}\rceil$ caminos. La unicidad no acota el número de registros compatibles.

## Qué justificaría otro intento

A $t=1$, en cualquier sucesión con $M(P)\to0$, el déficit de los grupos estudiados tiende a cero si y solo si $m$ tiende a infinito en probabilidad para $\mu$. Esto resulta de comparar la media de $e^{-m}$ con su valor a cada umbral fijo. Para mejorar $1/e$ por este criterio bastaría hallar constantes $\eta,c>0$ y $K<\infty$ tales que
$$
 M(P)\le\eta\quad\Longrightarrow\quad
 \sum_{x:\ m(x)\le K} d(x)s(x)\ge cV
$$
para toda entrada, toda elección de filas y todo $n=5^j$ suficientemente grande. Es la misma dificultad de (D4). La ida divide esa masa por $1+K$. Para la vuelta se elige $\eta$ menor que la mitad de la cota positiva y luego $1/(1+K)$ pequeño frente a la mitad restante, usando $V\sim na\sigma$ uniformemente.

**Recomendación.** Dejar de contar agrupaciones que se obtienen automáticamente de las visitas marcadas. Si se retoma la vía aritmética, exigir una estimación superior de cuántos centros pueden reutilizar simultáneamente parejas de columnas **calculadas con las clases originales de $P$**. Un contraste concreto sería probar que la multiplicidad de B es inferior a $n^{.014}$ en una proporción positiva de las visitas y los índices, cubriendo también los casos con diferentes primos bajos. Recuperar las posiciones a partir de las etiquetas, o reducir otra vez el tamaño de los datos iniciales dejando libre la tabla, no satisface ese objetivo. La comparación central no demuestra que esas relaciones adicionales también sean automáticas.

## Dictámenes y reproducción

| Trabajo | Revisor | Alcance |
|---|---|---|
| A y su extensión uniforme | [D](d/revision_a.md) | Trazas, columnas comunes, reconstrucción y aproximación |
| B | [C](c/revision_b.md) | Repetición a índice fijo y centros racionales |
| C | [B](b/revision_c.md) | Grupos de enlaces y recuperación de los pasos |
| D | [A](a/revision_d.md) | Concentración simultánea, coste de agrupar y comparación con (D4) |
| Refuerzo de D | [A](a/revision_semillas.md) | Órdenes cíclicos y reconstrucción con menos clases |

Los dictámenes son lecturas internas de otros agentes. La [comprobación en Lean](d/lean.md) cubre cuatro lemas finitos sobre pesos, incrementos, telescopado y varianza. El [registro](d/lean.log) se reprodujo con el núcleo y la comprobación de axiomas. Las pruebas asintóticas están escritas. Se han ejecutado [seis controles](comprobar.py), incluidos dos incorporados a los dictámenes, con y sin optimización y con ejemplos alterados que deben fallar. [Resultados](controles.log) y [huellas](archivos.sha256).

Desde la raíz compilada del proyecto 688 se puede reproducir esta entrega con

~~~bash
sha256sum --quiet -c research/packets/ciclos_centros/archivos.sha256
python3 -B research/packets/ciclos_centros/comprobar.py
python3 -B research/packets/ciclos_centros/d/verificar_lean.py
~~~
