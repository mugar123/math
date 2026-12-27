# En busca de construcciones para 810

Estado inicial, 27-XII-2026. Trabajo en la reformulación bipartita con n filas, n columnas y a lo sumo n colores. Una tabla propia de densidad d da un grafo admisible sobre 2n vértices con densidad d/4 respecto al cuadrado del número de vértices. Una sucesión de tales tablas con cocientes consecutivos acotados basta para todo tamaño grande mediante vértices aislados. No se ha demostrado aún que exista.

## Un criterio suficiente mediante automorfismos

Fijado un soporte bipartito A, llamemos compatible a un emparejamiento M en el que para cada par de aristas de M al menos uno de los dos cruces no está en A. Todos los subconjuntos de M son compatibles. Una tabla propia admisible con soporte A equivale a cubrir A con n emparejamientos compatibles. En una cobertura con repeticiones se escoge una sola copia por arista.

**Proposición.** Sean |A| ≥ d n², |M| ≥ c n, con M compatible. Si un grupo de automorfismos del grafo actúa transitivamente sobre las aristas, existe una tabla admisible de tamaño n con al menos d(1−exp(−c)) n² celdas ocupadas.

**Prueba.** Tómense n imágenes independientes y uniformes de M bajo el grupo. La probabilidad de cubrir una arista dada es 1−(1−|M|/|A|)^n ≥ 1−exp(−c). La media da una elección suficiente. Se retiene exactamente la unión de las imágenes y se asigna a cada celda el primer índice que la cubre. La compatibilidad se conserva al borrar aristas. □

La hipótesis de transitividad se puede sustituir por una distribución de probabilidad sobre emparejamientos compatibles para la que al menos d n² celdas tengan probabilidad marginal ≥ c/n. Recíprocamente una tabla admisible de densidad d proporciona tales marginales con c=1 eligiendo un color uniforme. Esto no exige extender las aplicaciones parciales a permutaciones.

**Versión en grupos.** Para subgrupos H,K de un grupo finito G, sean las partes G/H, G/K. Se declaran adyacentes dos clases laterales que se cortan. Las aristas son los pares (gH,gK), el grupo actúa transitivamente en ellas y la densidad es |HK|/|G|. La familia asociada a representantes g_i es un emparejamiento compatible si y solo si g_i⁻¹g_j no pertenece a HK ∩ KH para i ≠ j. En efecto, el cruce (g_iH,g_jK) existe exactamente cuando g_i⁻¹g_j ∈ HK, mientras que el otro cruce equivale a g_i⁻¹g_j ∈ KH. Esta exclusión también evita repeticiones de filas o columnas. El criterio requiere índices comparables y una familia de tamaño comparable con ellos.

**Caso de traslaciones.** En un grupo abeliano de orden n sea A(x,y) equivalente a y−x ∈ S. Basta una familia de cn pares (h(d),h(d)+d) con d ∈ D ⊆ S, d distintos y, para d ≠ e en D,

    d + h(d) − h(e) ∉ S    o    e + h(e) − h(d) ∉ S.

Las n traslaciones simultáneas dan n colores sin solaparse y cubren exactamente las celdas con diferencia en D. Podemos reducir S a D. Para S un subgrupo multiplicativo de un cuerpo finito, las transformaciones simultáneas x ↦ a x + b, a ∈ S, son transitivas en aristas. Entonces caben diferencias repetidas en el criterio aleatorio.

## Tres obstáculos probados

1. **Productos.** Todo rectángulo R × C íntegramente ocupado debe tener |R||C| ≤ n, pues cualquier par de sus celdas tiene distinto color por propiedad de fila, columna o rectángulo. Si A es un producto directo de soportes cuadrados A_i de tamaños n_i ≥ 2 y densidades d_i, su mayor rectángulo tiene al menos el producto de los tamaños de sus respectivos mayores rectángulos. En cada factor hay un rectángulo de al menos d_i n_i celdas por una fila. Si d_i ≥ 7/8, las dos filas con menor número de huecos tienen en total a lo sumo 2(1−d_i)n_i huecos. Con sus columnas comunes forman un rectángulo con al menos (4d_i−2)n_i ≥ 3n_i/2 celdas. Si el producto de densidades es ≥ d > 0, llamando t al número de factores con d_i ≥ 7/8, forzosamente d(3/2)^t ≤ 1, y el número de los demás está acotado por log(d)/log(7/8). En particular, el número de factores no triviales está acotado en función de d aun si la coloración final no es un producto. El argumento requiere que el soporte sea el producto íntegro.

2. **Intersecciones de conjuntos.** Sea A la relación |X ∩ Y| = t sobre las dos copias de los k-subconjuntos de un conjunto de m puntos. Cualquier emparejamiento compatible tiene a lo sumo

    binom(m,t) 4^{k−t}

aristas. Se agrupan las parejas por el conjunto exacto I=X∩Y. Los pares de restos U=X∖I, V=Y∖I son disjuntos y de tamaño k−t. Dos parejas del mismo grupo deben presentar algún cruce de restos no disjunto, o ambos cruces originales tendrían intersección exacta I. Para un subconjunto aleatorio Bernoulli(1/2) del universo, los sucesos «contiene U y evita V» son mutuamente excluyentes y de probabilidad 4^{−(k−t)}. Esto prueba la cota. El mismo argumento vale para un soporte que admita varias cardinalidades de intersección, sumando sobre ellas. En particular, si k≈√m y t fijo el cociente respecto a binom(m,k) tiende a cero. No se obtiene un emparejamiento lineal por esta vía.

3. **Rango de un soporte.** Si B es una matriz sobre cualquier cuerpo, exactamente no nula en las celdas de A, entonces |M| ≤ rango(B)² para cualquier emparejamiento compatible. En las filas y columnas de M, reordenadas en paralelo, el producto entrada a entrada de B con su traspuesta es diagonal e invertible. Su rango está acotado por el producto de los dos rangos, descomponiendo B en matrices de rango uno. Así, por ejemplo, sobre F_p con p fijo, los soportes gobernados por un polinomio de grado acotado en las coordenadas de F_p^r × F_p^r y una condición de pertenencia a un subconjunto de F_p tienen rango polinómico en r por interpolación, insuficiente para un emparejamiento de orden p^r.

## Comparación bibliográfica posterior

La vía abeliana de traslaciones y empaquetamiento se encuentra en [Xiuzhi Yang, informe del 25-XII-2026](https://github.com/HandsomeSteven666/math-physics/tree/main/erdos-810-rainbow-c4/stage-report-2026-12-25), identificado por el principal al volver a cotejar prioridades. Véase la [comparación detallada](transversales.md). Para el primer obstáculo de esta nota hay también un [resultado de Yang sobre productos completos](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/full-product-nonamplification/proof.md), que incluye la extracción de una subtabla densa coloreable en cualquier factor a partir de una coloración del producto. El argumento elemental de rectángulos de esta nota sólo da un límite al número de factores.

## Referencias de contexto

- El enunciado se leyó en `sources/ErdosProblems/810.lean` y `sources/ledger810.json`, y las notas previas en `RESEARCH.md`. El estatus de abierto en esas fuentes no certifica que no existan otros avances.
- Las cotas de los dos últimos apartados usan técnicas clásicas de pares de conjuntos y de *fooling sets* en complejidad de comunicación. No se afirma novedad de estas herramientas.
