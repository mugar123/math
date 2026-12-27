# B-243 · Decisión tras la lectura del precio en el salto

**Acepto los cinco teoremas de [JumpPriceFinite](../../../JumpPriceFinite.lean) y [JumpPrice](../../../JumpPrice.lean).** El [dictamen independiente de Codex](../../reviews/lectura_salto/informe.md) describe la procedencia de las 71 huellas de antecedentes, revisión y producción. Se cotejaron las tres fuentes de la entrega y los dos archivos del lector. La reproducción de [su control](../../reviews/lectura_salto/control.py) en modo ordinario y optimizado dio 35.922 familias y 271.161 comparaciones. Omitir el coste del primo repuesto falla ya en $n=6$, $r=2$, con $12/5\ge2$ y código 10. Los dos módulos compilaron también en la integración por Lake.

Para cada $C>11/4$ fijo, si $n$ es suficientemente grande, cada certificado estricto de la imposibilidad fraccionaria en el extremo $F$ tiene $w_i<C/n$ para **todo** $i\in[1,n]$. El umbral solo depende de $C$. No se supone optimalidad de los pesos. Los primos usados por el certificado son los de $(n^F,n]$. La hipótesis de cobertura con el primo repuesto concierne al conjunto que lo vuelve a incluir.

La desigualdad finita usa $Q=(n/3,n]\cap\mathbb P$ y $T=(n/2,n]\cap\mathbb P$ en la aplicación, con $T\subseteq Q$. Los módulos generales de la desigualdad deben cumplir las hipótesis de tamaños y de certificado allí especificadas. La longitud de una clase del primo repuesto se mide con el cociente entero que representa el techo. Su coste en la escala $n/\log n$ tiende a cero. La holgura límite al suponer $nw_i\ge C$ es
$$
 \frac23(C-2)+\frac12-1=\frac{4C-11}6.
$$
Para $C=11/4$ el argumento deja de contradecir los límites. El ensayo del lector con una franja adicional queda aparte. La [cota de B-228](../brecha_entera/informe.md) usa otras premisas y no se emplea en esta prueba.

La aplicación [Mobile.prepared](../../../MobileInput.lean) usa la consecuencia $w_i\le8/n$ sobre los mismos pesos y el conjunto completo de primos. Esta estimación, por sí sola, no fuerza la pérdida de un número lineal de sitios.
