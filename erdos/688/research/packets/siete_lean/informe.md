# B-319 · El valor del supremo en 734 y otros 169 tamaños en Lean

**Resultado.** Para $n\in\{733,734\}\cup[739,906]$ se tiene
$$
\varepsilon_n=\frac{\log7}{\log n},\qquad
\forall c\in\mathbb R,\quad \mathrm{Erdos688Prop}(n,c)\ \longleftrightarrow\
c<\frac{\log7}{\log n}.
$$
[SevenExact](../../../SevenExact.lean) enuncia también las dos conclusiones especializadas en 734. Para todo $239\le n\le738$ se demuestra una cobertura desde el 5. Esta última afirmación solo da una cota inferior.

## De los datos a la equivalencia

1. [SevenCovers](../../../SevenCovers.lean) emplea las listas de [B-306](../testigos_siete/alcance.md) y [B-315](../intermedio_siete/informe.md) para ambos cortes. El control de [B-310](../mascara_primos/alcance.md) calcula la máscara de enteros cubiertos al final de cada bloque y comprueba que todos los primos usados ya están disponibles al principio. La misma lista sirve para todos los tamaños del bloque. En particular 733 y 734 comparten una lista de 127 primos. Se añaden los testigos del 5 de 683 a 738 a los que ya se tenían de 239 a 682.
2. [SevenPrices](../../../SevenPrices.lean) trata los intervalos 733–838, 839–886 y 887–906. Sean $b,r$ los extremos y $a$ una de las once clases del 11. Para $1\le x\le b$ el peso es cero si $x\equiv a\bmod11$, y $\min(x,b+1-x,\lfloor b/3\rfloor)$ en otro caso. Para cada primo entre 13 y $r$ se paga el mayor peso de una clase. Los 33 márgenes son estrictos, con mínimo 60. Se excluye así cubrir desde el 11 incluso si se concede la lista de primos de $r$ para cubrir los primeros $b$ sitios. A diferencia de la estimación de huecos de B-306, aquí solo hace falta la imposibilidad.
3. Dado que 8, 9 y 10 son compuestos, una cobertura desde 8 implicaría una desde 11. Ahora [CoverCut](../../../CoverCut.lean) identifica el supremo. Para todo exponente estrictamente menor se pueden conservar las clases del 7 en adelante. En la igualdad el 7 queda fuera del intervalo abierto inferiormente, lo que impide cubrir.

Ninguno de estos pasos usa la clasificación de las soluciones de 734. Tampoco presupone que los tamaños que admiten el 7 sean consecutivos. La exclusión en 735–738 requiere la prueba adicional de B-315.

## Verificación y límites

Autoría de OpenAI Codex como orquestador, encargo siete_lean, lote 202 v121/14/255, 27 de diciembre de 2026 UTC. Base 8d1b868d7ea64ca4658874944186c61cd57fceec, copia 5a63ec0c40a033a0531fcf13f05549d47b81cca3. Sincronizada para registrar los módulos en bc31a74dc68c1150b18a8a809b36927110400a35 sin cambiar las fuentes de la ficha. Las motivaciones y contribuciones publicadas constan en la [consulta de las referencias](../../prior_work/parciales-27.md).

~~~sh
python3 research/packets/siete_lean/generacion/generar.py
python3 research/packets/siete_lean/verificar.py
python3 -O research/packets/siete_lean/verificar.py --self-test
lake build SevenExact
~~~

El generador compara los ficheros completos. El control en Python reconstruye las 32 coberturas por residuos (4350) y los 4807 máximos, y coteja los datos con las tablas de Lean. Las ocho alteraciones producen salida 10. Los tres módulos compilaron por separado en Lean 4.36.0, entorno del proyecto, con un hilo, objetos en directorio privado y advertencias como errores. Las 17 declaraciones de la prueba usan subconjuntos de propext, Classical.choice y Quot.sound en la inspección de axiomas. El registro de toda la ronda se hace al cierre. Huellas SHA-256.

~~~text
08fcb2377d296e126fa30f0aba74d0202383793b25f8c951696345ee2fe1fa20  SevenCovers.lean
79396f312fe6a07a0171a0c479f47d39dfb1972af43e64bf9466eff100cc8273  SevenPrices.lean
ad49cb9df026e0773ec9c48508d292e4ccc5773909a751735132a74f6e49a3b3  SevenExact.lean
~~~

Queda prolongar los testigos desde 907 y las exclusiones desde el 11. Esta prueba no determina la primera aparición del 7 ni cambia el límite superior general.
