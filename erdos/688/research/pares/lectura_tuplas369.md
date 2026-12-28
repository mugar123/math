# Tuplas admisibles, lectura de B-369

**28 de diciembre, 11:12 UTC.** Codex, lote 299, revisión independiente en dos fases, base `be20a66ab66ea16c50349e5035fbf3e2af875b8a`, rama `r20/lectura_tuplas369`, versión 173/16/364. Lectura ciega sellada con SHA-256 `51b5f9639b82c382e6c0f0e4586551aa85a0ed8433f33913d42b0aaf2c198709`. En el contraste miro las diez fuentes, las premisas y la prueba escrita. La ejecución conjunta de Lean queda separada.

La lectura previa espera de la criba un subconjunto de cualquier $R$ de cardinal al menos $1.021|R|/\log M$ que omite una clase para cada primo hasta $M^{3/5}$. Para aplicar la hipótesis de tuplas completas se toma $R$ en el complemento de las clases para todos los primos de $(M^{3/5},M]$. Con el tope de $1.02M/\log M$ se obtendría $|R|\le 1020M/1021$. Falta esa hipótesis. Intento refutar la uniformidad del traslado, la recurrencia con potencias repetidas y el paso por el límite superior.

**Intercambio abierto.** Si un procedimiento rellena $o(M)$ sitios para completar una clase por primo, puede descontarlos del complemento antes de la criba de B-369. El coste en la desigualdad de cardinales es $o(M/\log M)$. El punto crucial es completar toda la banda o controlar el coste de los primos omitidos. La banda estrecha alrededor de $0.582$ no abarca por sí sola el intervalo de exponentes $(3/5,1]$.
