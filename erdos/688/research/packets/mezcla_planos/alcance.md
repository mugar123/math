# B-299 · Una sola consulta y el movimiento de una pareja

27 de diciembre de 2026 UTC. Tras la [revisión independiente de Codex](../../reviews/lectura_mezcla/informe.md) se admiten como prueba escrita (1)–(30) del [informe de autor](informe.md), con los dominios de la tabla inicial del dictamen y la precisión sobre (21) que damos abajo. Se han repetido los controles del [autor](verificar.py) y del [revisor](../../reviews/lectura_mezcla/control.py) en los dos modos, incluidos los casos de falsación. No se incluyen los anexos A–C del lector en esta promoción.

## Qué deja de ser decisivo

Se distribuyen los planos de [B-295](../rango_producto/alcance.md) entre grupos de filas. En los dos niveles iniciales se eligen inyecciones que evitan el vector cero. Las dos leyes de las semillas usan la misma tabla. En la ley principal, para **cada** consulta y simultáneamente para todas las etiquetas y parejas distintas, (18) da la precisión relativa por pareja $O(q^{-2})$ y por etiqueta $O(q^{-6{,}48})$. Si $q^5$ divide $n$ la primera precisión alcanza la segunda. La ley completa tiene el error y la excepción que explicita (18). La versión en media (20) no quita ninguna semilla.

La tabla alcanza la ley de error (21) para rango común a todas las columnas y norma euclídea puntual a lo sumo uno. En la cota inferior se proyecta primero sobre la imagen de $F$ para calcular el producto con $F$. Para aplicar Cauchy al error se proyecta sobre **la suma de las imágenes** de $F$ y del candidato, de rango a lo sumo $r_0+m$. El §3 del dictamen da los dos pasos. El límite con $\delta/H_i\to1$ es $\sigma/2$. Esto confirma que la dificultad persiste aun con la uniformidad por etiqueta que faltaba en B-295. La pérdida del modelo tiende a cero. La proporción de huecos tiende a $1-\sigma$.

## Qué distingue a las progresiones

En (22) se fija una semilla de la ley principal. Si se mueve la primera posición a otra distinta y común a todas las filas, solo una fracción $O(q^{-1})$ de las filas que acertaron la pareja conserva ambos aciertos. Con las biyecciones de (23) se obtiene $O(q^{-3})$ para la misma semilla y $O(q^{-2})$ si también se cambia a cualquier otra semilla. En las clases de enteros, fijada la consulta y desplazada una posición por $pp'$, la pareja se conserva exactamente donde ambas posiciones son admisibles.

Los pasos (24)–(29) precisan la frecuencia en las consultas de enteros, las marcas fijadas antes de consultar y las listas elegibles después. En particular, si la pérdida de la banda tiende a cero, (30) obliga a que algún desplazamiento admita muchas representaciones distintas por recorridos de longitud $\lceil\log n\rceil$ con multiplicadores elegidos antes del estado inicial. **Falta demostrar una cota superior incompatible con esa multiplicidad.** No se ha excluido una sucesión de casi coberturas ni se ha mejorado $1/e$. La prueba es escrita. La verificación en Lean del problema completo sigue abierta.
