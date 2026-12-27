# Lectura ciega B-236 · Cortes de cobertura del #688

Revisor independiente de IA `lectura_brecha`, rama `r20/lectura_brecha`. Reserva `859189038d7587c59e7c23328a8ac58590ed8b52`. Copia y `main` al empezar `02d7e93b0577192f695937ddebb9fb4f5b58f3d4`, sin remoto listado. Versiones comunicadas 70/10/116, pendientes de cotejo en el contraste. Tras leer las instrucciones de protocolo solo he consultado las dos entradas matemáticas de esta carpeta, íntegras. Huellas SHA-256 de entrada

```
2229e47fbbc2dee6582d359e6d15112a2c45626b08bb1a26bc73d9c3a3613812  tipos.txt
317b6b0434e9673a1b5fbc7478485da0cc2e3f9effd2eddfd762bd36a10fefb9  premisas.txt
```

**Pregunta previa.** ¿La separación compara los dos supremos del mismo problema de cobertura, con control de huecos para cada elección de residuos? Primero identifico las variables libres, los dos extremos de cada banda y el orden de los testigos. La lectura fallaría al permitir variar el residuo con el sitio, incluir el primo del extremo inferior, intercambiar una media por una afirmación universal o atribuir al extremo crítico una cobertura fraccionaria. Cierro esta fase tras reconstruir las conclusiones y sus límites a partir de las firmas. Las pruebas, el crédito de las fuentes y el acuerdo con la prosa quedan para la segunda fase.

## Interpretación de los objetos

Para un natural n considero X = {1,…,n} y P(c) = {p primo entero positivo | n^c < p ≤ n}. Los pisos de `band` con `Ioc` dan exactamente ese corte, por `mem_band` y `mem_primes`. El p que coincide con n^c queda fuera. Una asignación entera es una función total a de naturales a naturales. Solo importan a(p) módulo p para p en P(c). Se elige una vez para todos los x. `Erdos688Prop n c` pide que cada x de X coincida con algún a(p) módulo p. En `holes` quedan exactamente los x de X sin esa coincidencia. Los primos que nunca hacen falta para cubrir pueden recibir cualquier residuo.

En `Covers n c` cada p de P(c) recibe una distribución real no negativa sobre 0,…,p−1, con masa uno. La suma sobre p de la masa asignada al residuo de x debe alcanzar al menos uno en cada x. Es una relajación, pues concentrar cada distribución en a(p) módulo p reproduce los grados. El modelo no garantiza una elección simultánea entera que cubra. Las entradas de las distribuciones fuera de los índices usados son libres.

Escribo E(n) = `epsilonFunction n` y F(n) = `exponent n`, supremos reales de los exponentes enteramente y fraccionariamente factibles, respectivamente. Ambos se toman sobre c reales, aunque para n > 1 las firmas identifican también los supremos restringidos a c > 0. Para n > 1 y c ≥ 0, cada factibilidad equivale a c estrictamente menor que su supremo. Así, cuando F(n) ≥ 0 el corte c = F(n) falla incluso fraccionariamente. No hay derecho a sustituir supremo por máximo. El caso vacío exige cuidado con la convención del supremo real de Lean. Por ejemplo n = 2 no se cubre ni fraccionariamente con el único primo 2. Las conclusiones asintóticas evitan los casos pequeños.

## Conclusiones que leo

* `tendsto_fractional` da F(n) → exp(−1). Los tipos permiten acotar por arriba el comportamiento de E(n) mediante F(n).
* Para **cada real fijo** ρ > 3 exp(−1) − 1 existe N(ρ) tal que para todo natural n ≥ N(ρ),
  F(n) − E(n) > n^(−ρ).
  A la vez, **para todo real c ≥ F(n) − n^(−ρ)** y **para toda asignación a**, el número de huecos en X para P(c) es estrictamente mayor que n^(1−ρ). Es `separation`. La primera desigualdad de `near_holes` es débil. `separation_positive` afirma la versión estricta con los dos supremos positivos en el sentido de restringir c > 0. Su firma por sí sola no incluye el recuento de huecos.
* En el intervalo cerrado por la izquierda y abierto por la derecha [F(n) − n^(−ρ), F(n)), `separated_cut` añade simultáneamente c > 0, cobertura fraccionaria e imposibilidad entera. `witness` toma c = F(n) − n^(−ρ) antes de elegir a. El conjunto finito U de más de n^(1−ρ) sitios descubiertos puede depender de a. Para cada x de U se excluye la coincidencia frente a **todos** los primos admisibles al corte c. La firma permite que U sea un subconjunto de los huecos. No produce un U común a todas las asignaciones.
* `numerical` usa 0,10364 y 0,89636 como reales racionales exactos, con las dos desigualdades estrictas y el corte inferior inclusivo. La primera constante supera por poco 3/e − 1 ≈ 0,103638324. El intervalo 9/25 < exp(−1) < 3/8 por sí solo no basta para justificar esa sustitución numérica. Hace falta afinar la cota superior en la prueba.

## Qué habría que comprobar

Una ruta sugerida por los tipos usa el certificado dual estricto en P(F(n)), con masa total uno y precios de las clases que suman menos de uno. Cada átomo pesa menos que el inverso del número de primos si este es positivo. Las repeticiones son (grado − 1) truncado en cero. El balance entre repeticiones e incidencias obliga a pagar aquellas con masa de huecos. Los pares son **ordenados** y distintos. `pick` desplaza a todos los residuos por el mismo j entre 1 y h. `force_charge` requiere una subbanda S de primos con n^9 < p^25 y p ≤ n, no toda P(c) para un c arbitrario. La inclusión de S, la pérdida de como máximo j sitios de borde, el coste del redondeo en la ventana y la diagonal restada al cuadrado de la masa deben sobrevivir al argumento.

A escala crítica se anuncian más de n^(1−τ) huecos para 3/e − 1 < τ < 1/8. Al bajar el corte en n^(−ρ), la pérdida incluye el término de extremos 2n·n^(−c), además de 2n·(n^(F(n)−c) − 1). Hay que escoger τ < ρ con holgura y justificar la mejora de ≥ a > para la separación de supremos. Una cota de huecos en un solo corte excluye cobertura allí pero permite en principio que ese corte sea el supremo entero.

La lectura no da un umbral efectivo N, uniformidad en ρ variable, el valor crítico ρ = 3/e − 1, una brecha constante, ni una cota por debajo que acerque E(n) a 1/e. Una separación que puede decaer no decide por sí sola la igualdad de límites. En las entradas no figura la definición de `interval` de `together`. Conviene cotejarla para el uso de `together_round`. Los tipos de las conclusiones finales sí especifican X de manera explícita o mediante `holes`.

Esta lectura queda cerrada antes de abrir el catálogo, los relevos, la exposición del autor o los cuerpos Lean.
