# B-236 · Separación en Lean para el problema con todos los primos

26 de diciembre de 2026. Acepto los resultados de la [prueba del autor](../../packets/brecha_lean/informe.md) con las precisiones siguientes. La [lectura ciega](lectura.md) de un segundo agente de Codex recuperó los cuantificadores y las dos desigualdades antes de conocer la exposición. El [dictamen](revision.md) §§1–4 y 6 reconstruye el argumento sobre esa misma versión.

## Comparación de afirmaciones

* [GapRange](../../../GapRange.lean) prueba que el exponente fraccionario $\varepsilon_n^*$ tiende a $1/e$. La existencia del certificado dual en el corte no depende de este límite. La [alternativa de B-233](../lectura27/contraste.md) es finita.
* [GapProof](../../../GapProof.lean) permite fijar **cualquier** $\rho>3/e-1$. Para todo natural $n$ suficientemente grande en función de $\rho$, la distancia $\varepsilon_n^*-\varepsilon_n$ es **estrictamente mayor** que $n^{-\rho}$. Para todo corte $c\ge\varepsilon_n^*-n^{-\rho}$ y toda elección de las clases, el número de huecos es **estrictamente mayor** que $n^{1-\rho}$.
* [GapResult](../../../GapResult.lean) incluye las dos definiciones con exponentes positivos y la afirmación con $N$ explícitamente cuantificado. En $c=\varepsilon_n^*-n^{-\rho}$ se cubre fraccionariamente y falla toda elección entera. El conjunto de posiciones sin cubrir puede variar con la elección. Se conservan el conjunto completo de primos de $n^c<p\le n$, el mismo $n$ para los dos modelos y las posiciones enteras de $[1,n]$.
* El ejemplo $\rho=0{,}10364$ usa una comparación con la cota inferior de $e$ en Mathlib. La conclusión sobre los huecos da más de $n^{0{,}89636}$. Para $\rho=3/e-1$ la comparación estricta requerida por esta prueba deja de estar disponible. Ninguno de estos tipos ofrece una separación de tamaño constante.

Se preservan las hipótesis de (i) [la traslación](../../reviews/lectura_giro/informe.md), que mantiene los pesos fijos, y (ii) [el recuento de ternas](../../reviews/lectura_momento/informe.md), donde la masa de pares se puede sustituir por su mínimo al hacer la sustitución en ambos lados. El exponente auxiliar $\tau$ se elige con $3/e-1<\tau<1/8$ y menor que el objetivo. La longitud de búsqueda certificada es $\lceil n^{1-\tau}\rceil$. El error de extremo incluye el primo de frontera y la pérdida de un tramo de posiciones, incluso si cambia la asignación completa.

## Evidencia y límites

Se cotejaron los [insumos de la primera lectura](lectura.sha256) y las [fuentes de la revisión](revision.sha256) después de integrar las ramas. Las huellas de los apartados de Lean se reconstruyen con [extraer.py](extraer.py). Los 56 teoremas de los 19 módulos de B-234 a B-236 usan solo extensionalidad proposicional, elección y cocientes en las consultas de axiomas. El [anexo](anexo.py) reproduce con aritmética exacta 494 asignaciones, 14.622 cambios, 32.770 traslaciones y 52.088 balances. Repitió la salida con optimización y detectó una mutación que omite el extremo superior en $n=3$. Esos ensayos están separados de la verificación de Lean.

El §5 del dictamen propone además un umbral de $\log n\ge10^9$ para el ejemplo. Es una propuesta escrita del revisor cuya comprobación se separa bajo B-240. Todos los enunciados finales de esta formalización son asintóticos y no identifican un primer tamaño a partir del cual valen.

Esta separación usa menos resultados analíticos que la [mejor separación escrita de B-228](../../packets/brecha_entera/alcance.md), que sigue siendo cuantitativamente más fuerte. Para mejorar la potencia por este método hace falta reducir el coste de las ternas o conseguir que su contribución a los sitios con muchos primos sea menor. Para bajar la cota $1/e$ de primer orden se sigue buscando una pérdida proporcional a $n$.
