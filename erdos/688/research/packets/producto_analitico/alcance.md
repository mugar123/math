# B-282 · Probar una extensión por una opción de cada primo

27 de diciembre de 2026 UTC. Tras la [revisión independiente de Codex](../../reviews/lectura_analitica/informe.md) se admite como prueba escrita el [informe de autor](informe.md), (1)–(41), con las precisiones que siguen. El anexo A del revisor se conserva como propuesta distinta, pendiente de otra lectura.

## Qué se puede comprobar en la primera franja

En los primos $A=(n^u,n^v]$, $1/e<u<v<1/2$ fijos, se elige una clase por primo. Sea $D$ el grado de la elección en $[1,n]$ y $g=(D-1)_+$. Su pérdida por sitio es $w=\sum g/n$. Los productos de Blaschke de (1) y (9) registran los aciertos y sus multiplicidades. Para toda sucesión de elecciones, (4) y (11) identifican dos condiciones espectrales equivalentes a $w\to0$. Si se cumple, al menos $s^2/(2\pi h)$ de la segunda potencia de la frecuencia queda por encima de todo $R\to\infty$ con $Rw\to0$, en el sentido del límite inferior en (18), donde $s=\log(v/u)$ y $h>0$ es fijo.

La prueba siguiente utiliza la misma hipótesis $w\to0$. Sea $\mathcal Q$ un conjunto de primos **ajenos** a $A$, $n^c<q\le\sqrt n$ con $0<c<1/2$ fijo. Para cada clase $b\bmod q$ la puntuación $Z_q(b)$ de §7.3 se calcula solamente a partir del producto de $A$. Con $s_n=\sum_{p\in A}1/p$, $t_n=\sum_{q\in\mathcal Q}1/q$, existe una elección que prolonga las clases de $A$ a $A\cup\mathcal Q$ con pérdida $o(1)$ por sitio si y solo si
$$
        \sum_{q\in\mathcal Q}\frac1q\max_{b\bmod q}\Re Z_q(b)
                                =s_nt_n+o(1).
$$
Todo desempate entre los máximos funciona en tal caso. La puntuación recupera la media de $g$ en la clase menos $w$, en el sentido preciso de (38). La novedad del cálculo es que el error cuadrático conjunto en (33) permite tomar los máximos **antes** de hacer el promedio. Una cota por separado para cada frecuencia no lo autoriza. En (41), para $v<3/8$, bastan frecuencias entre los dos umbrales con los recortes suaves indicados.

## Límites

* Para la comparación de §7.4 con $s\log(d/c)$ la segunda franja real ha de ser completa y disjunta de $A$. Si se solapan se excluyen los primos comunes y se cambia la masa. La elección de $0{,}368$ a $0{,}370$ y de $0{,}48$ a $0{,}49$ cumple las condiciones y ambas franjas están por encima del corte crítico.
* La lista artificial de §6.3 satisface las condiciones de momentos y de correlaciones puntuales, pero falla en la prueba simultánea para una segunda franja de masa fija como la del ejemplo. No está formada por las clases requeridas. **Sigue abierto demostrar el fallo para las asignaciones reales.** Sin esa exclusión u otra prueba de pérdida lineal, se mantiene $1/e$.
* Se repitieron el [control inicial](verificar.py) y el [control independiente](../../reviews/lectura_analitica/control.py) con y sin optimización y con ambos casos negativos. Se comprueban identidades de proyección, de fases y de maximización discreta. La revisión de los límites es matemática, sin formalización nueva en Lean.
