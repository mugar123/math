# C-25 · Alcance tras la revisión externa

En el [dictamen conjunto](../../reviews/mezclaalta/informe.md) no se formularon objeciones bajo el teorema que se cita en [la prueba](informe.md). El [cotejo de la fuente primaria](../../prior_work/timofeev.md) cubre el resultado usado y explica cómo trocear cada intervalo para aplicar la versión con exponente fijo. Los índices de la recursión de criba y la letra que representa una clase en (1) se consideran variables independientes. Los dos datos elementales sobre el orden de $u$ y la capacidad por paridad se han revisado en el mismo dictamen. Están disponibles [C-14](../frontera_centro/alcance.md) y [C-18](../exterior/alcance.md).

Para $1<A<12/7$, $0<s<S(A)$ y $n\log n\le a\le n^A$, en el modelo de la prueba con $\rho(u)=1/\log n$ y un centro impuesto solo en $n^s<p\le n/4$, resulta $h\gg_{A,s} n\log\log n/(u\log n)$. No se incluye la igualdad $s=S(A)$. El comentario sobre la frontera explica el límite del cálculo del autor. No da una imposibilidad matemática en el extremo.

Además de las pruebas normales y con la alteración de la rama en $5/3$, el control de integridad compara el informe, el verificador y el recibo de C-25 con sus copias en el [paquete revisado](../../reviews/mezclaalta/congelado.zip). El orquestador ejecutó también el control estricto del paquete C-25, sin advertencias. El teorema asintótico está escrito y revisado. No hay prueba en Lean de la distribución de los primos.

