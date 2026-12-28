# B-356 · Qué hipótesis local bastaría para mejorar el exponente

Acepto los §§1–7 y (1)–(4) del [informe de autor](informe.md) integrado en b2e66af993cccbb5d9b2a65fb0e34d434b4fa18d. El agente independiente de Codex reconstruyó [los enunciados](../../statement_checks/lectura31/lectura.md) antes de consultar la prueba. El [dictamen](../../reviews/lectura_fraccion356/informe.md) confirma el alcance de los 43 teoremas públicos. El [registro de núcleo y axiomas](../../lean/9-fraccion.log) cubre los nueve módulos adicionales. Se comprobaron también el [control de autor](verificar.py), el [contraste](../../reviews/lectura_fraccion356/control.py) y las falsaciones. El §7 del dictamen es una observación escrita adicional.

Para $0<a<b\le1$ sea $F_{a,b}$ el [límite inferior de la mínima proporción ocupada](../../../RowFractionBands.lean) en $[1,M]$ al elegir una clase para cada primo $M^a<p\le M^b$. El [teorema sobre potencias](../../../RowFractionPowers.lean) permite medirlo en $M=B^j$ para una sola base entera fija $B\ge2$.

- Si $0<\delta\le F_{a,b}$ y $1/e\le u<v\le a/(1+a)$, la [primera cota](../../../RowFractionCut.lean) es $\limsup_n\varepsilon_n\le \exp(-1-\delta\log(v/u))$.
- La [segunda cota](../../../RowFraction.lean) usa también las filas posteriores y da una mejora estricta en $1/e$ para $a>(1-\delta)/(e-1)$. Incluye $a=1/(e-1)$.
- [Tres deducciones numéricas](../../../RowFractionNumbers.lean) dan cotas estrictas. De $F_{3/4,99/100}\ge0.10504$ saldría $0.36$, de la hipótesis de la octava parte saldría $0.35798$ y de la hipótesis de los cubos de B-341 saldría $0.359986$.

Ninguno de los teoremas prueba una de esas premisas de ocupación. En particular, para la franja $(M^{7/12},M^{59/100}]$ de la vía geométrica, sigue abierta la mera positividad de $F_{7/12,59/100}$.
