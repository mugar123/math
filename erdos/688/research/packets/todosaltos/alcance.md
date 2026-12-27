# B-117 y B-118 · Precisiones tras la revisión independiente

La [lectura de ambos argumentos](../../reviews/ventanasaltas/informe.md) concluye sin objeción matemática tras verificar los detalles de separación, los dos recibos de cálculo y la versión local del teorema de Kelley y Meka. Orca registró 474 segundos. Los dos textos se conservan como se revisaron. Se fijan aquí las precisiones sugeridas.

* En [B-117](../subgrupos/informe.md), al pasar de ternas ordenadas a pasos positivos, la cota es $(n^2\exp(-O(\ell^{12}))-n)/2\ge n^2/E$ para $n$ suficientemente grande. La pérdida del factor dos está incluida en el margen.
* En el §3 de [B-118](informe.md), tampoco hay aristas de $S$ **entre** los nuevos grupos con $q\not\equiv r\bmod M$. Sus extremos bajos tienen residuos en $\{0,K\}$ y los de los altos, tras restar $r$, están fuera de $\{0,\dots,K\}$. Esto incluye la comparación entre dos grupos de esta misma categoría.
* Un primo del tramo final da $x_q<D_0/2-M+1<D_0/2$ e $y_q>n-D_0/2$. Los grupos del §4 satisfacen las desigualdades estrictamente opuestas. El margen viene de la separación $|n-q-D_0|>2M$. Todos los puntos añadidos antes de los aislados quedan fuera de $[0{,}45n,0{,}55n]$. Hay espacio ya que $g+u=o(n)$.
* La selección $\{-1,1\}$ en el ensayo para $s=1$ prueba expresamente una subfamilia propia de la esfera de dimensión dos. Se puede seleccionar cualquier subfamilia de la esfera. El [control del lector](../../reviews/ventanasaltas/control_revisor.py) ensayó además la esfera completa. El programa principal compara las aristas con las esperadas y detecta una incidencia extra plantada.

La igualdad de la pérdida en el ejemplo es exacta. La deducción $G_n=n^{1-o(1)}$ para el máximo sobre todos los conjuntos de posiciones se refiere a $\log G_n/\log n$. No implica que $G_n$ sea una fracción positiva de $n/\log n$. El resultado sigue sin formalización completa en Lean y no se reivindica prioridad bibliográfica.
