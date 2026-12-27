# B-188 · Alcance de las dos transferencias a intervalos cortos

26 de diciembre de 2026. Acepto el [informe del autor](informe.md), ecuaciones (1)–(17) y podas del §3.5, como prueba escrita en el alcance del [dictamen independiente](../../reviews/restriccion/informe.md). Se cotejaron 22 huellas, la [comprobación de autor](verificar.py), su recibo y la [falsación independiente](../../reviews/restriccion/control.py) con y sin optimización. No se ha formalizado en Lean.

En la banda de exponentes $(0{,}368,0{,}3685]$ se obtiene (4) para las dos elecciones de parámetros y para los menús y las tablas prescritos en el §1. El máximo de llegada se toma sobre la familia de perfiles con masa y discrepancia de (2), después de fijar el diseño. En la medición del grado se usan residuos de $y$ en las dos variantes. El cambio $x+y^2$ interviene en la prueba de transferencia. La clase elegida en cada primo de llegada tiene una sola rama, no se usan a la vez dos clases simétricas. En la referencia de la discrepancia se mantiene el menú de cada compañero.

* Con $Y=\lfloor n^{0{,}735}\rfloor$ se cuentan las posiciones de grado exactamente tres, con escala $Y\beta^3\sim n^{0{,}411}$. La poda de dispersión tiene su propio coste constante.
* Con $Y=\lfloor\sqrt n/\log n\rfloor$ se suma $\sqrt{(D_C-2)_+}$, con escala $Y\beta^3\sim n^{0{,}305}/(8\log n)$.

En ambos casos cada pareja de etiquetas tiene como máximo un acierto común en $[1,Y]$. Si el máximo normalizado de (4) estuviera acotado por $A$ para una de las variantes y un diseño por cada tamaño suficientemente grande, (6) acotaría la cola del segundo momento por $6A(K+1)^2/(K^2(K-1))$ para todo $K\ge3$ fijo. Esto bastaría para mejorar $1/e$. No se conoce ese tope.

En (17) la fase común de estabilidad puede depender de $n$. El [modelo en cuerpo finito](../../../concentracion/ronda8/campoTernas.md) del §5 da $q^5$ encuentros por cada pareja reparada y unicidad de la posición de cada terna, sin unicidad por pareja. Estos resultados no excluyen las clases de residuos del problema general.
