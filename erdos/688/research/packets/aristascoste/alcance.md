# B-114 · Reducción a familias de sumas sin cruces

La [revisión entre familias](../../reviews/truncacion/informe.md) del [argumento escrito](informe.md) terminó sin objeción. Comprobó la cadena de constantes y repitió los cálculos del paquete. Se añaden las precisiones siguientes sin cambiar el argumento.

* En las aristas de coste $<1-d/2$, cada uno de los precios es menor que uno por no negatividad. Los dos precios usados para formar las cajas tienen partes enteras tras escalado entre 0 y $K-1$. De aquí salen a lo sumo $K^2$ cajas.
* En la desigualdad que excluye aristas cruzadas se usa $2/K\le d/2$ junto con el coste estrictamente menor que $1-d/2$ de la arista elegida.
* La linealidad del hipergrafo implica que una arista distinta no toca dos vértices de una arista fijada. Así los conjuntos de ensayos independientes que deciden las otras incidencias en esos vértices son disjuntos.
* El factor explícito de la conclusión es muy pequeño. Es suficiente para una reducción asintótica de orden de magnitud. La implicación se aplica incluso a subconjuntos de los primos altos. No se ha demostrado la implicación recíproca ni que el tamaño máximo de las familias sin cruces sea $o(n/\log n)$.

La revisión duró 410 segundos según el registro de Orca. Esta reducción sigue sin formalización completa en Lean.
