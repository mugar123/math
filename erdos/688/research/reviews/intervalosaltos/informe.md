# Revisión ciega R95 · B-95 «Dilataciones y centros por intervalos de primos altos»

Revisor: Claude Opus (familia Anthropic), trabajador Orca task_d9d0b4063d79. Fecha 2026-12-26. Tiempo aproximado: 40 min.
Digest revisado: `SHA256SUMS` = `875f17c7af00a0639a045105c247fe9079e21e550c71b56441140c76884df9c5` (verificado con `sha256sum`; `sha256sum -c` OK para los 9 ficheros, también al terminar; nada alterado).
Entradas leídas: `enunciado.txt`, `paquete/informe.md` (sha256 72bdcf1d…), `paquete/verificar.py` (ad473fdd…), `paquete/gate0_receipt.json` (16338601…), la guía blind-review. No leí `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` ni `revision-2350.md`: no hacían falta para juzgar el argumento y así no veo ningún veredicto previo. Tampoco leí Kanvas, el chat ni otros textos de investigación.
Primer veredicto (antes de los controles): `primer_veredicto.md`, 2026-12-26T03:06:45Z. Provisionalmente, ninguna objeción matemática.

## 0. Enunciado

- El problema original (enunciado.txt) define ε_n como el supremo de ε tal que con clases a_p para primos n^ε < p ≤ n se cubre [1,n]. Pregunta por el orden de ε_n y si ε_n = o(1). B-95 **no** responde a ninguna de las dos preguntas, y lo dice expresamente al final del §6. Es un resultado estructural: los primos de 𝒬=(n^α,n^β] cuyas clases salen de un menú de b centros por intervalo fino (M=⌈n^δ⌉ intervalos por bloque diádico) tienen masa m ≪ (W/n)^{1/3}+o(1).
- No es vacío ni trivial. Las asignaciones constantes por intervalos (b=1) entran en la clase y dan m = log(β/α)−o(1), así que el resultado fuerza W ≫ n, algo que no se sigue de contar. Que un primo aislado elija su clase libremente no se restringe, como reconoce el texto.
- Corolario «c→1/e y o(n) huecos ⇒ masa retenida o(1)». Comprobado: Σ_{n^c<p≤n}⌈n/p⌉ = n·log(1/c)+O(n/log n)+o(n), de modo que W = ΣD_tot − #cubiertos = o(n). Como 1/e < 0,37, P acaba incluida. Es condicional: no afirma que ε_n→1/e.
- Ejemplo α=0,70, β=0,85, δ=0,04: se cumplen 3α−2=0,1>δ y (1−β)/3=0,05>δ. Los márgenes 3/50, 3/200 (θ=0,9), 11/100 y 4/25 coinciden con los míos.

## 1. Conclusiones por sección

- **§2, gran criba (2) y criba (3).** (2) es la forma estándar de Gallagher/Sobolev, con constante λ^{-1}+4πN válida. La cota inferior de Montgomery con funciones de media cero, frecuencias primitivas de denominador r y Cauchy es correcta. La cota inferior de L=Σ_{r≤z}∏ν/(ℓ−ν) mediante el modelo probabilístico y Markov es correcta para ν_ℓ ≤ k ≤ 3, y el caso ν_ℓ=ℓ es trivial. Correcto.
- **§3, reducción, centros con muchas clases bajas, varianza (4) y (5).**
  - La reducción a un centro por intervalo cuesta 2b: se elige una opción y un lado, y la reflexión x↦n+1−x conserva W.
  - Centro con masa s ≥ t/2 de primos bajos: pares ordenados n(s²−Σp^{-2})+O(|P|²), a lo sumo dos etiquetas fuera de C porque p₁p₂p₃>n^{1,11}, luego W ≥ ns²/2−o(n). Correcto.
  - En (4), 0<d≤T/5<n^{1/3}<p da J clases distintas, la media cuadrática es exactamente 1/(Jp)−1/p², la separación es ≥1/(pp′) ≥ n^{-0,8} y la gran criba dual da (Q+n^{0,8})/(QJ) ≪ n^{β−1}+n^{-0,2}.
  - La masa excepcional es ≤ M·n^{-min(1−β,0,2)}·log n = o(1), uniforme en todo.
  - (5) es correcto: n/6 ≤ dq ≤ 2n/5 y C ≤ (n+1)/2 dejan x dentro de [1,n].
- **§4, criba de k filas.**
  - Centros distintos: dos primos altos no pueden dividir 0 < x−C < n. Variación de d_i: O(T_i/M) tanto en x como en q. Longitud en u: ≥ n^{3α−2−δ} ≥ z².
  - Las raíces de las formas módulo ℓ corresponden a los levantamientos módulo ℓ^{r+1}, de modo que la densidad exacta es ℓ^{-r}(1−ν_ℓ/ℓ).
  - La conversión 1/L = ℓ^{s−r}/∏d_i se ha tratado así: ℓ∤Δ con ℓ>z exige s=r. Para ℓ|Δ con ℓ>z hay ≤3/ε primos y f ≥ ℓ^{s−r}(1−k/ℓ). Para ℓ∤Δ con ℓ≤z, f ≤ 1 o ≤ (1−1/ℓ)^{-k}.
  - (7) es correcto, con una constante que depende de ε (y por tanto de α y δ).
- **§5, promedio (8)–(11).**
  - (9) se cumple exactamente: es la suma sobre v de las probabilidades ℓ-ádicas de valoraciones exactas en un mismo x.
  - La inversión multidimensional F = Σ_{e|d} h(e) es correcta. Hay que incluir los primos de Δ que no dividen ningún d_i (b_ℓ(0) ≠ 1), y el texto lo hace.
  - Para ℓ∤Δ, h se anula fuera de {0,1}^k y el factor local es 1+O(ℓ^{θ−2}).
  - Para ℓ|Δ: f ≤ 2^kℓ^{s−r}, s−r no decrece en cada coordenada y |h| ≤ 4^kℓ^{s−r}. El factor local es ≤ (1−1/ℓ)^{-k}+O(ℓ^{θ−1}) y el producto sobre ω(Δ) ≪ log n/log log n primos es exp(O((log n)^θ)) = n^{o(1)}.
  - (11) es igual a ∏_ℓ E b_ℓ(V) ≪ 1, uniformemente en Δ.
  - El error de las cuentas de múltiplos es ≪ M^k ∏e^{-1}(mcm/T_*)^θ en los dos casos y en total n^{3δ−θ(1−β)+o(1)}. Correcto.
- **§6, del tercer momento a W.** Σ(H)_k ≪ n para k ≤ 3 y Σ_{H≤K}HD ≤ K·W, porque D ≤ D_tot−H ≤ (D_tot−1)_+ allí donde H ≥ 1. Con Cauchy y la elección K=(n/W)^{2/3} se obtiene a ≪ (W/n)^{1/3}+o(1), y m ≤ 2b·a. Los casos W=0, W ≥ n y el de muchos centros bajos están cubiertos. Correcto.

## 2. Hallazgos

1. **[wording]** §1, asignaciones constantes por tramos con «o(M) saltos». El descarte «contando incluso todos los enteros» solo da o(1) si el número de saltos es o(M) **en total**. Si fuera o(M) por bloque diádico, contar enteros daría o(log n). Reparación: decir «o(M) saltos en total», o con o(M) por bloque usar Brun–Titchmarsh (masa ≪ 1/(M log n) por intervalo fino, ya que la longitud Q/M ≥ n^{α−δ}). Comprobada: con cualquiera de las dos lecturas la conclusión vale.
2. **[cosmetic]** La constante implícita en (1) depende también de ε y θ, aunque ambos se fijan en función de (α,β,δ). Conviene decirlo, además de que el o(1) es explícito y uniforme: ≪ n^{δ−min(1−β,0,2)}log n + n^{3δ−θ(1−β)+o(1)}.
3. **[cosmetic/verificador]** En `verificar.py`, `major()` devuelve el propio valor cuando p|Δ. Por tanto la cota f ≤ 2^kℓ^{s−r} del §5 no se comprueba allí directamente, solo de forma indirecta a través de |h| ≤ 4^kℓ^{s−r}. La comprobé aparte con un script propio (`control_independiente.py` en esta carpeta): 400 tuplas aleatorias con p∈{2,3,5}, k≤3 y centros en [0,200), sin fallos en la cota de f, en la de |h| ni en la cola geométrica ≤ k·p^{-(R+1)}.

No encontré errores, contraejemplos ni huecos que afecten a (1).

## 3. Controles ejecutados (resultados separados)

- `python3 -I -B verificar.py --self-test`: código 10, «VIOLATION: factor local 2 (0, 2) (0, 0) 2 1», el caso plantado esperado. Lo mismo con `-O`. El verificador usa `check()` y no `assert`, así que `-O` no le afecta.
- `packet_gate.py run --script <ruta abs>/verificar.py --out research/reviews/intervalosaltos/recibo_revisor.json --timeout 10 --mem 2G`: RESULT: PASS, exit 0. `stdout_sha256` fdd453ea8d35e1d6f3a0967629f3f6fd59a82c552ebacd8eb601686a43534846 y `script_sha256` ad473fdde227156c2b6620ae224f394d636eac0d2e61175d1142038ccde797a8 **coinciden** con el recibo congelado.
- `packet_gate.py check --packet-dir paquete --strict-warnings`: RESULT: PASS (0 errores, 0 avisos). Constants: no suministrado.

## 4. Veredicto final

**Sin objeción** al enunciado (1) y a su prueba en el digest 875f17c7…, con los hallazgos de redacción 1 y 2. «Sin objeción» no significa «correcto»: es la opinión de una sola familia sobre una prueba en prosa.

Separación de estados:
- Auditoría del proyecto: no realizada por mí.
- lean_gate: no aplicable y no ejecutado; no hay Lean en el paquete.
- Revisión entre familias: esta es una revisión de la familia Anthropic. Faltan otras familias sobre el mismo digest.
- Problema original de Erdős 688: abierto. B-95 no lo resuelve.

## 5. Qué no comprobé

- Constantes numéricas explícitas: todo es ≪ con constantes no calculadas.
- La prueba completa de la desigualdad (2) más allá del esbozo, aceptada como estándar.
- Los ficheros del manifiesto ajenos al paquete (688.md, 688_estado.txt, 688_map.tsv, 195-serial.log, revision-2350.md), no leídos a propósito.
- Las referencias B-77, B-87 y OR, que no se usan como premisas.
- Comparación con la literatura (no se hizo búsqueda de antecedentes).
