# Revisión ciega independiente · R122 · B-122 «Dos reparaciones por primo en promedio»

Revisor: trabajador de revisión ciega, familia Anthropic (Claude). Fecha: 26 de diciembre de 2026.
Tiempo empleado: unas dos horas de trabajo efectivo.

## 0. Paquete e integridad

Paquete congelado: `/workspace/Erdos688/.jobs/revision_dosporprimo/`.

* Digest del manifiesto `SHA256SUMS`: `53ad32e19bde535130d8524693ad6891eb8fe85683961b3a43b5334917b6e596`. Coincide con el solicitado.
* `sha256sum -c SHA256SUMS`: las nueve entradas dan `OK`. En particular
  `paquete/informe.md` = `59d1bfdd7c8b90380e99b0283ab2fffb9389b4da61bf5153226361117d4f47e6`,
  `paquete/verificar.py` = `88f519c9bec977f4c44ea67482d09bd01fa7cd45f54e0bc792e4337581249226`,
  `paquete/gate0_receipt.json` = `ca9203b1b6906f2d2c24f7e74c58b25edda985da8d88b4fbed7fccca437ebf72`.
* Entradas leídas: `.agents/skills/blind-review/SKILL.md`, `enunciado.txt`, `paquete/informe.md`,
  `paquete/verificar.py`, `paquete/gate0_receipt.json`, y después del veredicto previo `688.md` y
  `revision-2350.md`. No he leído Kanvas, el chat, el historial del ítem ni ningún otro material del proyecto.
* Veredicto previo registrado antes de leer nada más: `veredicto_previo.md` (26-12-2026, 07:38:06 UTC).

### Reejecución del verificador (fuera del directorio del autor)

* `python3 -I .../paquete/verificar.py` → `CONTROL_OK`, código 0.
* `python3 -I .../paquete/verificar.py --self-test` → `VIOLATION: reparacion 7 {5: {5}, 7: {7}} {3, 6} 3 2`, código 10.
  Es decir, el autocontrol plantado falla ya en n = 7, como anuncia el informe. He comprobado ese caso a mano:
  huecos {1,2,4}, ningún primo libre, ningún emparejamiento posible, cota real 3; exigir una reparación extra
  la baja a 2 y la viola. La prueba no es un adorno: la cota es ajustada en ese caso.
* `packet_gate.py run --script .../paquete/verificar.py --out research/reviews/dosporprimo/recibo_revisor.json
  --timeout 10 --mem 2G` → `RESULT: PASS (0 error(s), 0 warning(s))`.
  Mi recibo reproduce exactamente el congelado: `script_sha256` `88f519c9…9226` y
  `stdout_sha256` `a36563211658d63d616b84d306a67199c9def3aa7bfb983e5d7cb857b04ab11a`, `exit_code` 0,
  139 bytes de salida. Sin deriva.
* `packet_gate.py check --packet-dir .../paquete --strict-warnings` → `RESULT: PASS (0 error(s), 0 warning(s))`;
  `constants` se salta por no haberse suministrado `constants.json`.

Nada pendiente de ejecución. No he modificado ningún fichero recibido.

## 1. Comprobación del enunciado antes de atacar la prueba

El enunciado congelado (`enunciado.txt`) define `Erdos688Prop n ε` como la existencia de clases `a p` para los
primos `n^ε < p ≤ n` que cubran todo `[1,n]`, y `epsilonFunction n` como el supremo de esos `ε`. El informe
trabaja con `h_n(a)` = mínimo de posiciones sin cubrir en el corte `a`; `h_n(b) = 0` equivale exactamente a
`Erdos688Prop n b`, luego la conclusión «cobertura completa eventualmente» equivale a `ε_n ≥ b` para todo `n`
grande. La correspondencia es correcta y el informe no afirma nada sobre las partes (i) y (ii); §5 lo dice de
forma explícita y correcta.

Dos precisiones de alcance que el informe no hace y que conviene dejar escritas (apartado 5).

## 2. Lectura sección por sección

Todo lo que sigue lo he rehecho por mi cuenta, no me he apoyado en el verificador para ningún paso asintótico.

### §1 Contabilidad

* **Contabilidad combinatoria.** Correcta. Con propietarios disjuntos `D_p`, primos libres `|D_p∩S| = 0`
  y utilizables `|D_p∩S| ≤ 1`, un emparejamiento de `M` aristas con `j` primos libres deja
  `|H'| − 2M + (M−j) − (F−j) = |H'| − F − M` posiciones. La clave que hace válido el argumento es que los
  extremos están en `H`, luego no pertenecen a ningún `D_p`, de modo que las posiciones perdidas son distintas
  entre sí y distintas de los extremos. El informe lo dice y es cierto. Los `62 790` casos de fuerza bruta del
  verificador comprueban justo esta desigualdad contra la unión real, incluyendo filas antiguas solapadas.
* **Ley conjunta de supervivencia.** Correcta. `P(sobreviven r posiciones) = ∏_q (1 − ν_q/q)`; `ν_q = r` salvo
  para los primos que dividen alguna de las ≤ `r²` diferencias no nulas, y cada diferencia no nula menor que
  `n` tiene menos de `1/b` divisores primos mayores que `n^b`; con `Σ 1/q² = O(n^{-b})` el logaritmo vale
  `−r Σ_q 1/q + o(1) = r log α + o(1)`, uniforme en las posiciones porque ambas cotas lo son. La suma
  `Σ_{n^b<q≤n^a} 1/q = log(a/b) + o(1)` sale por sumación parcial del teorema de los números primos, sin
  Mertens y sin distribución en progresiones, como se afirma. Inclusión-exclusión con `2^r` términos da la ley
  conjunta.
* **Relleno ficticio.** Legítimo y conservador: añadir indicadores independientes de parámetro `α` solo puede
  reducir las probabilidades de libertad y utilizabilidad, luego `F` y `M` estimados así son cotas inferiores
  de los reales. Además es el truco que compra la independencia entre la utilizabilidad de `p` y la
  supervivencia de los extremos de las aristas, puesto que `x, y ∈ H` no están en ningún `D_p`.
* **Constantes.** He rehecho las sumas: `P(libre) = t^{k+1}`, `f_k = t^{k+1} + (k+1)α t^k`,
  `#{p : n/(k+1) < p ≤ n/k} = (1 + o(1))Q/(k(k+1))`, y
  `R_K = Σ_{k≤K} t^{k+1}/(k(k+1)) → R = t + α log α`. La suma telescópica `1/(k(k+1)) = 1/k − 1/(k+1)` con
  `Σ t^k/k = −log α` da exactamente `R = t + α log α`. Verificado además numéricamente para
  `α ∈ {0.05, 0.25, 0.5, 0.75, 0.95}`. `R > 0` en `(0,1)`.
* **Primera transferencia.** `h_n(b)/Q ≤ [u − R]_+ + o(1)` con `u = αc`: correcta, es el argumento de reserva
  clásico, y la concentración por segundo momento (diagonal `O(Q)`, covarianzas `o(1)` uniformes por la ley
  conjunta, luego `o(Q²)`) está bien planteada.

### §2 Criterio de cargas y redondeo

* **Recorte previo.** Correcto: bajar pesos en los vértices sobrecargados cuesta `o(Q)` porque los factores
  `α²f_k` están acotados inferiormente para `K` fijo, y bajar un peso solo reduce cargas ajenas.
* **Concentración del peso superviviente.** Correcta. Esperanza `B + o(Q)`; varianza: pares de aristas
  disjuntas con covarianza `o(1)` uniforme sobre `(Σw)² = O(Q²)`, pares que se tocan acotados por
  `Σ_v (Σ_{e∋v} w_e)² = O(Q)`.
* **Carga condicionada en un vértice.** Correcta. Ignorando el propio indicador la esperanza es `≤ 1 + o(1)`;
  en la varianza, dos aristas que comparten solo ese vértice se factorizan, y las que comparten otro son a lo
  sumo dos por arista («dos vértices fijados determinan a lo sumo dos aristas», cierto: fijados `x` e `y` el
  primo es `y − x`; fijados `x` y `p` el otro extremo es `x ± p`), lo que cuesta `O(max w_e) = o(1)`. De ahí
  `Σ_v E[exceso_v] ≤ Σ_v √Var_v = o(Q)` y Markov.
* **Lema de redondeo (nibble).** He verificado las cuatro cuentas. Aisladas:
  `E ≥ τ(1−3τ)W` por unión sobre los tres vértices con cargas `≤ 1`. Supervivencia de un vértice
  `r_v = ∏(1−τw_e) ≥ 1 − τ = s`, luego la moneda correctora `s/r_v ≤ 1` es legítima. Para `|A| ≤ 5` la
  identidad `P(A sobrevive)/∏ r_v = ∏_{e∩A≠∅}(1−τw_e)^{1−|e∩A|}` es exacta, el producto es `≥ 1` y su
  logaritmo está acotado por una constante por la suma de pesos sobre los `≤ 10` pares de `A`, es decir
  `O_τ(δ)`. Reescalar por `s^{-2}` deja esperanza `≥ sW` y carga condicionada `1 + O_τ(δ)`; la varianza es
  `O_τ(δ)` con la fórmula de cinco vértices; recortar cuesta `O_τ(N√δ)`. `J` rondas dan
  `(1−3τ)(1−s^J)W − o(Q)` y `W ≤ N/3` convierte `τW` en `τN`. Es la forma estándar del nibble de
  Frankl-Rödl / Pippenger para emparejamientos fraccionarios con codegrados pequeños y la demostración
  esbozada es correcta.
* **Aplicación.** En el grafo real `δ ≤ 2 max w_e = O(L²/n) = o(1)` porque cada par de vértices está en a lo
  sumo dos aristas. Correcto.

### §3 La condición (E)

* **Desigualdad bilineal.** `Σ_z (Σ_x g(x)h(x+z))² = Σ_w c_g(w)c_h(w) ≤ √(E(g)E(h))`. La he rehecho: se
  agrupa por la diferencia `w` de las dos variables interiores y se aplica Cauchy. Correcta.
* **Energías auxiliares.** `E(h) ≤ m³` para un indicador de `m` elementos (máximo de la correlación `≤ m`,
  suma `= m²`); `E(d·1_J) ≤ d⁴n³`. Ambas `O(Q³)`. Correcto.
* **Contabilidad de los errores.** Con `E(g_I) = o(n³/L⁷)` sale `√(E(g)E(h)) = o(n³/L⁵) = o(QD²)` y, sumando
  en valor absoluto sobre `O(Q)` índices con Cauchy, `o(QD)`; al dividir por `D = n/L²` queda `o(Q)`. Las
  potencias cuadran exactamente: el exponente `7` de (E) es justo el necesario. He comprobado que el mismo
  cálculo funciona tanto sumando sobre primos como sumando sobre `x ∈ H`, que es el caso que hace falta para
  las cargas, porque ambas listas tienen `O(Q)` índices y en ambos casos la suma interior es una correlación.
* **Equidistribución.** `|Σ g_I|⁴ ≤ 2n E(g_I)` por Cauchy sobre los `≤ 2n` desplazamientos, luego
  `|H ∩ I_n| = (c|I| + o(1))Q`. Correcto, y es consecuencia de (E), no hipótesis adicional.
* **Fuerza de (E).** Para un conjunto aleatorio centrado de densidad `d = c/L` la energía esperada es
  `Θ(n²d²) = Θ(n²/L²)`, con margen `n/L⁵` respecto del umbral; para los enteros pares la energía es
  `Θ(n³d⁴) = Θ(n³/L⁴)`, que supera el umbral por un factor `L³`. Es decir, (E) es bastante más débil que
  «aleatorio» y aun así excluye el contraejemplo de §5. He comprobado que (E) tolera una parte estructurada
  de tamaño relativo hasta `L^{-3/4}`, que aporta `o(Q)` huecos y por tanto no estropea la conclusión.
  Coherente.
* **La tabla de cargas.** La he rederivado entera y coincide, constantes incluidas:
  carga en `x` `= u∫A(X,Y)f(Y−X)dY`, carga en `p` `= u²∫A(X,X+z)dX`,
  `B/Q = u²∬A f`. El orden de los pasos (escalones primero, continuas después, usando que el peso bruto del
  rectángulo completo suma `O(Q)`) es el correcto y no es circular: el caso de escalones se prueba primero.
  La partición de `A` por bandas es legítima porque la condición de banda solo afecta a `p` y las sumas ya
  están separadas por bandas.

### §4 La medida de parejas

* **Reducción.** Con `A = m/(u²f)` las tres cargas son `marginal_X/u`, `marginal_Y/u` y `ρ_m(z)/f(z)`, y
  `β = ∬m`. Exacto. El soporte `0 < X < 1/2 < Y < 1` evita que una posición sume dos papeles; el informe lo
  dice y es necesario.
* **Capacidad.** `f` es creciente en `z` porque `f_k − f_{k+1} = (k+1)α²t^k > 0`, luego
  `g(z) = f(min(z,1−z)) ≤ f(z)`. La masa `G = 2Σ_{k≥2} f_k/(k(k+1))` vale exactamente `t²`: con
  `Σ_{k≥1} f_k/(k(k+1)) = R − α log α` y el término `k = 1` igual a `t²/2 + αt` sale
  `G = 2R − t² − 2α log α − 2αt = 2t − t² − 2αt = t(2 − t − 2α) = t(1 − α) = t²`. Rehecho a mano y
  numéricamente (`α = 0.05, 0.25, 0.5, 0.75, 0.95`). También
  `t² − R = α(−log α − t) > 0` porque `−log α > 1 − α`.
* **Capas.** La descomposición de `g` en capas constantes de altura `f_k − f_{k+1}` sobre los intervalos
  centrados en `1/2` de radio `r_k = 1/2 − 1/(k+1)`, `k ≥ 2`, es correcta: dentro de la banda `j` entran
  exactamente los índices `k ≥ j` salvo en los extremos, de medida nula, y la suma telescopia a `f_j`.
* **Construcción esférica.** Correcta y elegante. Con `U` uniforme en `S²` y `|v| = |w| = 1/4`, el teorema de
  Arquímedes da `X = 1/4 + v·U` uniforme en `[0,1/2]`, `Y = 3/4 + w·U` uniforme en `[1/2,1]` y
  `Y − X = 1/2 + (w−v)·U` uniforme en `1/2 ± |w−v|`, con `|w−v|` recorriendo `[0,1/2]` al variar el ángulo;
  `r_k < 1/2` siempre. La justificación del área `dh dθ` es la correcta.
* **El `u/2`.** Pesando cada capa con masa `2r_k(f_k − f_{k+1})` la densidad de la diferencia reproduce la
  altura de la capa, y las marginales son uniformes de densidad `2T` con `T` la masa total; la restricción
  `marginal ≤ u` da exactamente `T ≤ u/2`. Es decir, el óptimo `u/2` se alcanza porque la construcción satura
  la marginal, lo que equivale a emparejar fraccionariamente **todos** los huecos supervivientes. No hay
  trampa: `M ≤ |H'|/2` es también la cota superior trivial, de modo que el `u/2` no puede mejorarse.
* **Regularizaciones.** Reducir radios a `r_k − 3η`, convolucionar con ruido de soporte `[−η,η]`, cortar cerca
  de los bordes y pasar al ínfimo por cuadrados: todas preservan las cotas superiores (el ínfimo es
  puntualmente menor, luego marginales y densidad de la diferencia solo bajan) y pierden masa arbitrariamente
  pequeña. El orden de los parámetros (`K` primero, luego `η`, luego la malla, todos antes de `n`) está bien
  elegido y se respeta.
* **Conclusión.** `β → min(u/2, t²)` y `h_n(b)/Q ≤ [u − R − min(u/2,t²)]_+ + o(1)`. En el régimen de la
  afirmación destacada solo actúa la rama `u/2`, porque `u < 2R < 2t²`, y entonces `u/2 − R < 0` equivale a
  `u < 2R`. En la rama `t²` se necesita `u < R + t²`, implicado por `u < 2R` dado `R < t²`. La afirmación
  «en igualdad solo se concluye `o(Q)`» es la correcta y el informe no la exagera.

### §5 Alcance

Correcto y honesto: el contraejemplo de los pares muestra que el tamaño por sí solo no basta, (E) lo excluye,
la conclusión es condicional y no decide ninguna de las dos preguntas originales, y no se invocan resultados
externos salvo el teorema de los números primos. La descripción del verificador coincide con el código línea
por línea (62 790 casos, `α = i/20`, capas hasta diez, longitudes 2 a 9, cuadrado latino de orden dos,
aritmética exacta, `check` con `SystemExit` y no `assert`, luego inmune a `python -O`).

## 3. Hallazgos

1. **[alcance] La clase de hipótesis puede ser vacía, y cualquier instancia suya resolvería la parte (ii) en
   sentido negativo.** Con `a` y `b` fijos, `h_n(b) = 0` para todo `n` grande significa `ε_n ≥ b`, es decir
   `ε_n ≠ o(1)`. Por tanto exhibir una sucesión de asignaciones en un corte fijo `a` con `|H| = O(n/log n)`
   que cumpla (E) resolvería la parte (ii) de 688, y además lo haría ya con la **primera** transferencia, sin
   (E): al hacer `b → 0` con `a` y `c` fijos se tiene `α → 0`, `u = αc → 0` y `R → 1`, luego `u < R`. El valor
   real del enunciado es más bien su contrarrecíproco: bajo (E) para los cortes implicados, toda asignación en
   el corte `a` cumple `|H| ≥ (2R/α)Q`, que al hacer `b → 0` fuerza `h_n(a)/Q → ∞`. Recomiendo decirlo
   expresamente en el apartado de alcance, porque cambia cómo se debe usar el resultado.
   Reparación: añadir un párrafo. No afecta a la corrección. (comprobado: sí)
2. **[alcance] La hipótesis obliga a `a ≤ 1/e + o(1)`, cosa que el enunciado `0 < b < a < 1` no refleja.**
   Contando capacidad, lo cubierto es a lo sumo `Σ_{n^a<p≤n} ⌈n/p⌉ = n log(1/a) + (1+o(1))Q + o(n)`, luego
   `|H| ≤ cQ` exige `log(1/a) ≥ 1 − o(1)`. Para `a > 1/e` los dos enunciados son vacuamente ciertos. Esto es
   consistente con la cota superior `limsup ε_n ≤ e^{-1}` que figura en los antecedentes.
   Reparación: restringir el rango o anotarlo. (comprobado: sí)
3. **[wording] La aportación de (E) es un factor 2 en una constante, no un cambio cualitativo.** El informe lo
   dice («La duplicación se refiere al umbral suficiente de este procedimiento»), pero conviene que quede
   claro que la conclusión cualitativa ya se obtiene sin (E) y que lo que (E) compra es duplicar el `c`
   admisible. No es un defecto; es una precisión de redacción para que nadie cite de más.
4. **[gap menor, reparable] §3 afirma «error total absoluto `o(Q)` en cada una de las tres listas de
   vértices» sin exhibir la cuenta.** Es la pieza que sostiene (C), y la forma de la cota `ℓ¹` no es
   automática: hay que observar que la suma sobre `x ∈ H` de valores absolutos de sumas sobre `p` también es
   una correlación, con los papeles de los índices intercambiados, para poder aplicar la misma desigualdad
   bilineal. La he reconstruido y funciona, con el mismo exponente `L⁷`. Reparación: escribir medio párrafo
   con los dos casos (índice externo primo, índice externo posición). (comprobado: sí)
5. **[gap menor, reparable] El lema de redondeo concluye `W − o(Q)` con `τ` y `J` fijos.** Tal como está
   escrito se obtiene, para cada `τ` y `J` fijos, `(1−3τ)(1−s^J)W − O_τ(N√δ)`. Pasar de ahí a `W − o(Q)` exige
   un argumento diagonal a lo largo de la sucesión (fijar `ε`, elegir `τ` y `J`, y usar `δ → 0`). Es estándar
   y el informe elige el orden correcto de los cuantificadores, pero no lo dice. Reparación: una frase.
   (comprobado: sí)
6. **[cosmético] La calibración de §3 dice `O(n²)` cuando el cálculo da `Θ(n²d²) = Θ(n²/L²)`.** La cota
   escrita es válida y la calibración está declarada ajena a la prueba, pero la versión fina es más
   informativa: deja ver que (E) tiene `n/L⁵` de margen sobre lo aleatorio y solo `L³` sobre la estructura
   par que debe excluir.
7. **[cosmético] `G = t²` no es la capacidad óptima.** La reflexión `g(z) = f(min(z,1−z))` tira capacidad en
   `z > 1/2`. Solo importaría en el régimen `u > 2t²`, ajeno a la afirmación destacada, pero vale la pena
   anotarlo por si alguien quiere empujar el umbral más allá de `2R`.

No he encontrado ningún error ni contraejemplo. Los hallazgos 1 y 2 son de alcance, 4 y 5 son huecos de
redacción que he cerrado yo mismo al revisar, 3, 6 y 7 son menores.

## 4. Veredicto final

**Sin objeción** a las afirmaciones tal como están enunciadas, entendidas como enunciados condicionales sobre
una sucesión arbitraria de asignaciones en el corte `a` con `|H|/Q → c`. Las identidades `R = t + α log α`,
`G = t²`, `t² > R` y la equivalencia «`u < 2R` ⟹ cobertura completa eventual» son correctas; la contabilidad
combinatoria, la ley de supervivencia, el criterio (C), el lema de redondeo, la tabla de cargas bajo (E) y la
construcción de la medida de parejas resisten el examen. «Sin objeción» no es «correcto»: la prueba es un
esbozo denso y varios pasos (los hallazgos 4 y 5) requieren que el lector reconstruya la cuenta.

Recuerdo que esto es prosa, no Lean: según la propia guía de revisión, la convergencia de familias solo puede
elevar esto a «revisado por IA», nunca a «demostrado».

## 5. Lo que no he comprobado

* Si existe alguna asignación que cumpla la hipótesis (`|H| = O(n/log n)` en un corte fijo con (E)). No lo he
  buscado y el informe no lo afirma.
* Si (E) se deduce de la optimalidad de `H`. El informe dice expresamente que no se ha deducido.
* Nada en Lean: no he elaborado ni auditado `enunciado.txt`, ni la entrada de Palomar
  `PALOMAR-2026-12-05-000041`, ni ningún otro resultado del proyecto.
* Las fuentes de antecedentes que fallaron en `688.md` y `revision-2350.md` (página del problema con 403,
  búsqueda web no configurada, PRs con error 422). La búsqueda de antecedentes no certifica prioridad, y este
  resultado es condicional, luego no he intentado contrastar novedad.
* La optimalidad de las constantes `R`, `t²` y del exponente `L⁷` de (E), más allá de comprobar que son
  consistentes y suficientes.
* El resto de los ficheros del proyecto, el tablero, el chat y el historial del ítem: no los he leído, por
  independencia.
