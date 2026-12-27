# Revisión ciega R106 · perfil lineal por tramos (B-106)

Digest SHA256SUMS: c06fa2876bcded3871e66e33b4133f6504e217d05bd6aa5d697152a077eec918

## Primer veredicto (2026-12-26T06:15:49Z, tras leer solo enunciado.txt, informe.md y verificar.py)

Provisional: la estructura (cota de dualidad LP con peso w, sum_i w(i/n) d_i <= sum_p M_w(p/n)) es correcta en principio y da
una cota superior de segundo orden para epsilon_n. Puntos a comprobar: (a) la integral de J incluye t in (1/M... ) y la cola
t<1/M; (b) si el barrido anclado en nudos realmente da M_f(t); (c) la contabilidad del término (min w) W - (max w) h frente
a la normalización Q; (d) la clave entera floor(aM^2/d) para ordenar; (e) la cota de cola. Sin objeción decidida todavía.

---

Revisor: claude-opus-5 (familia Anthropic), seat de revisión R106. Fecha: 2026-12-26. Tiempo: unos 40 min.

Entradas leídas: SHA256SUMS (digest c06fa2876bcded3871e66e33b4133f6504e217d05bd6aa5d697152a077eec918, `sha256sum -c` OK para los 9 ficheros), enunciado.txt, paquete/informe.md completo, paquete/verificar.py, paquete/gate0_receipt.json, revision-2350.md. De 688_estado.txt, 688_map.tsv y 688.md solo hice un grep breve buscando una definición de la «constante continua de la ronda 5» y no la encontré. No leí 195-serial.log ni ningún otro material.

## Controles ejecutados

| Control | Resultado |
|---|---|
| `python3 -I verificar.py --self-test` | `VIOLATION: valor directo 0 199930 2`, exit 10. El fallo sembrado se detecta como debe. |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | PASS, exit 0, 5,1 s |
| stdout_sha256 del revisor y del recibo congelado | 7636b837…1e17 en ambos: coinciden |
| script_sha256 del revisor, del recibo congelado y de SHA256SUMS | 9336a970…8878 en los tres: coinciden |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | PASS (0 errores, 0 avisos); constants.json no se suministra |
| `python3 -O verificar.py` | Misma salida, CONTROL_OK. Usa `need()` y no `assert`, así que `-O` no cambia nada. |

Mis comprobaciones independientes (en coma flotante, solo como contraste; los scripts están en esta carpeta):
- `indep.py`. (a) El máximo de las sumas ancladas en los 59 nudos coincide con el máximo sobre 20 000 fases equiespaciadas en 300 pasos aleatorios, con una diferencia de 4·10⁻¹⁴ como mucho. Esto apoya la completitud del anclaje. (b) Se cumple 0 ≤ E(t) ≤ 0,44 en [1/200, 1]. (c) Por el método del punto medio con 4·10⁵ nodos, ∫_{1/50}^1 M_f/A − log 50 = 0,148275457. El barrido exacto del verificador para M=50 da 0,148275456: coinciden a 10⁻⁹.
- `cmp.py`. Las cotas del verificador para M=50, 200 y 1550 son 0,151402, 0,149360 y 0,1492304045. Decrecen de forma coherente y la diferencia de colas cubre el tramo intermedio. Además log_bajo(1550) coincide con log 1550 en doble precisión.
- `tail.py`. Comprueba la cota puntual de la cola, E(t) ≤ [f(0)(⌈1/t⌉−1/t) + tRΣ|c_j|/16]/A, en 500 valores de s=1/t de [1550, 8000]. Solo falla en s=1560 exactamente, que es un recíproco entero. Ahí la fórmula con techo no vale (hay ⌊s⌋+1 = s+1 puntos), pero el informe excluye esos puntos y no tienen medida. En todos los demás valores la cota se cumple con margen.

## Revisión por secciones

**Enunciado (§1).** ε_n de enunciado.txt usa n^ε < p ≤ n. El conjunto de ε admisibles es descendente: un corte mayor deja menos primos, y una cobertura en ε lo es también en cualquier c < ε. Por tanto basta con descartar la cobertura en c = 1/e + ξ/L para obtener ε_n ≤ c. La afirmación limsup L(ε_n − 1/e) ≤ J/e es una cota superior de segundo orden y no es vacía. El conteo trivial n ≤ Σ⌈n/p⌉ ≤ nΣ1/p + π(n) da solo eξ ≤ 1, es decir ξ ≤ 1/e ≈ 0,368, y aquí se obtiene 0,0549. **No resuelve (i) ni (ii)**, y el informe lo dice bien («deja abierta…»). La versión fraccionaria es correcta: una cobertura fraccionaria da h=0, y añadir primos con masa arbitraria solo aumenta d_i. «Supremo fraccionario» no está definido en el paquete, aunque el análogo es obvio (cosmético).

**Dualidad y paso a primos (§2).** Σ_i w(i/n)d_i = Σ_p Σ_r μ_p(r)Σ_{i≡r} w(i/n) ≤ Σ_p M_w(p/n). Las progresiones {i/n : i≡r (mod p), 1≤i≤n} tienen paso p/n ≤ 1 y están contenidas en [0,1]. Comprobé:
- nΣ_{n^c<p≤n}1/p = n − eξQ + O(n/L²), por Mertens con resto O(1/log²) y log(1/c) = 1 − eξ/L + O(L⁻²).
- 0 ≤ E(t) ≤ C. La media sobre fases es exactamente (1/t)∫f, y el exceso está acotado por la variación de la extensión por cero.
- E es continua salvo en los t = 1/k. En cada rango de longitud máxima fija, cada máximo por longitud k es un máximo sobre un compacto no vacío. Por tanto E es Riemann-integrable en [δ,1], y la convergencia de Q⁻¹Σδ_{p/n} a la medida de Lebesgue en [δ,1] basta, porque el límite no tiene átomos.
- La contribución de t<δ es ≤ Cπ(δn)/Q = O(δ).
- Lado izquierdo: Σw(i/n) = n + O_w(1). Al escribir d_i = 1 + (d_i−1)_+ − (1−d_i)_+ salen los términos min w·W y max w·h con el signo correcto.
- Las cotas no dependen de la asignación, así que el o(1) es uniforme. El orden de límites (primero n, luego δ) es correcto.

Sin objeción.

**Barrido anclado (§3).** Puntos verificados:
- *Suficiencia del anclaje.* Para T fijo, S(x) = Σ_k g̃(x+kT) es lineal a trozos en x. Con la extensión por cero y el intervalo cerrado, g̃ ≥ 0 es semicontinua superiormente, así que el supremo sobre cada trozo se alcanza en un extremo, donde algún punto cae en un nudo (0 y R incluidos). La simetría exacta g(R−X) = g(X), que el reflejo garantiza, reduce el problema a las 30 anclas de la mitad izquierda. Para la cota superior solo hace falta max_i S_i ≥ M_f, y queda establecido.
- *Eventos.* Comprobé la fórmula c_j(a−dT) en los cuatro casos (nudo a la derecha o a la izquierda, interior o extremo). En los extremos, el término +y_j junto con c_0 = s_R y c_last = −s_L reproduce la entrada del punto en [0,R]. El rango 1 ≤ d ≤ aM/R da T ≥ R/M. El último evento es R/M porque a=R, d=M siempre existe (`need(M*a==R*b)`).
- *Ordenación.* Dos fracciones distintas con denominadores ≤ M distan ≥ 1/M², así que ⌊aM²/d⌋ es estrictamente monótona entre fracciones distintas y constante en las iguales. El código comprueba además c·r = d·x en cada grupo.
- *Pendientes.* Son enteras exactas porque D = mcm de los anchos.
- *Integral de la envolvente.* La fórmula del trapecio (md+n'b)(ad−bc)/(a₂(bd)²) es correcta con A = a₂/(2R). Observación que refuerza el argumento: entre eventos la envolvente es un máximo de rectas, luego es convexa, y en cada nodo (extremos y cortes) el código usa el máximo verdadero (`hit`). Por eso la integral calculada es una cota superior aunque la subdivisión no fuera la envolvente exacta. La recursión de cortes solo afina el valor. Su terminación es correcta: la pendiente del ganador queda estrictamente entre las otras dos. Un corte fuera del intervalo aborta (`need`).
- *Redondeo.* Se hace hacia arriba (+1 por suelo).

Sin objeción.

**Cola (§4).** La descomposición f = f(0)·1_{[0,1]} + F es válida: F es continua tras extenderla por cero porque f(1) = f(0) por simetría. El número máximo de puntos es ⌊1/t⌋+1 = ⌈1/t⌉ fuera de los recíprocos, y ∫_M^∞(⌈s⌉−s)s⁻²ds ≤ Σ_{j≥M}1/(2j²) ≤ 1/(2(M−1)). El defecto trapezoidal de un cambio de pendiente unidad es s(t−s)/2 ≤ t²/8. La suma de los saltos positivos de F′ es RΣ|c_j|/2, porque las pendientes exteriores son nulas y la suma de los saltos es cero. Sale tΣF − ∫F ≤ t²RΣ|c|/16, e integrando en (0, 1/M) queda RΣ|c|/(32M²). Las unidades del código (yy escalado por D, 1/A = 2R/a₂) son coherentes. Sin objeción.

**Comparaciones (§5).** log_bajo usa 19 términos positivos de la serie atanh, lo que da una cota inferior. Σ_{i≤12}1/i! < e va en la dirección correcta para J < 0,0548988·e. Las desigualdades de min w y max w se comprueban en enteros sobre nudos (w lineal a trozos): min w ≈ 0,071534 y max w ≈ 1,432071. La masa 1000000014020 cuadra con RA/D. El margen frente a 0,14923041 es de unos 5,5·10⁻⁹, estrecho pero decidido en aritmética exacta.

## Hallazgos

1. [wording] §2, frase final: la «constante continua C de la ronda 5» no está definida en el paquete. La deducción esbozada, B − log(1/δ) ≤ ∫_δ^1 E ≤ J usando E ≥ 0, es correcta para lo que parece significar, pero no puede verificarse sin la definición. No afecta a (1). Reparación: definir C o retirar la frase del alcance revisado (comprobado: la eliminación no toca ningún paso de la prueba principal).
2. [cosmetic] §5: «el modo alterado suprime los cambios de pendiente». En realidad suprime solo la actualización B (la pendiente en T de cada recta) y mantiene A. Lo detecta igualmente el control directo con M=8.
3. [cosmetic] §1: «supremo fraccionario» se usa sin definición formal (el análogo obvio funciona).
4. [cosmetic] §4: la cota puntual con techo falla en los recíprocos enteros (lo confirmé numéricamente en s=1560). El informe ya los excluye y no tienen medida.

No hay gaps ni errores en la cadena (1) ⇒ limsup L(ε_n − 1/e) ≤ J/e < 0,0548988.

## Veredicto final

**Sin objeción** para el digest c06fa287…eec918 en lo que afirma: J(w) < 0,14923041, J(w)/e < 0,0548988, la desigualdad (1) y limsup (log n)(ε_n − 1/e) ≤ 0,0548988 para el supremo entero y el fraccionario. Tiene los matices de redacción anteriores. «Sin objeción» no equivale a «correcto»: es una revisión en prosa sin Lean, y el resultado no resuelve las partes (i) ni (ii) del problema 688.

**Separación pedida.**
- Auditoría del proyecto: hashes OK, recibo reproducido bit a bit.
- lean_gate: no aplica y no se ha ejecutado, porque el paquete no contiene Lean.
- Revisión entre familias: esta revisión es Anthropic.
- Estado del problema original: abierto (solo hay una mejora del segundo término de la cota superior).

## Qué no comprobé
- El teorema de los números primos con resto O(x/log³x): lo tomo como estándar sin cotejar una fuente.
- La optimalidad del perfil (el informe tampoco la afirma).
- La definición y la cota de la «constante C de la ronda 5».
- Una reimplementación exacta independiente del barrido para M=1550. Solo contrasté M=50 por cuadratura en coma flotante y la completitud del anclaje en pasos aleatorios.
- Ninguna formalización en Lean.
