# Revisión ciega · RC23 · C-23 «criba de orden correcto con centro exterior lejano»

Revisor: asiento revisor de Orca (tarea task_5c1d663ca86a), familia Anthropic (Claude Opus). Fecha: 2026-12-26. Tiempo: unos 40 minutos.

**Digest revisado:** `SHA256SUMS` con SHA-256 `e503ba055225d994116ac9807c6c44dbafb85693ab11e78bef46844631be2c6f` (cotejado). Las once entradas del manifiesto dan OK con `sha256sum -c`, antes y después de la revisión. Las copias de originales de `originales.txt` coinciden: `bounded.pdf` 8c776cd1…b28d6 y `bounded.txt` b72d6927…096ad.

Material leído: `paquete/informe.md` completo, `paquete/verificar.py`, `paquete/gate0_receipt.json`, `enunciado.txt`, `documentacion.txt`, `originales.txt`, el teorema 2.3 y la sección 5 de `bounded.txt` (Alweiss y Luo, 1707.05437v1), y `688.md`, `revision-2350.md`, `688_estado.txt`, `688_map.tsv` y `195-serial.log`. De estos cinco últimos solo leí el contexto. No he leído ningún otro texto de investigación, Kanvas, chat ni historial.

## Primer dictamen (2026-12-26T05:08:05Z, antes de ejecutar controles)

Tras leer el enunciado y la prueba no encuentro ningún paso falso. El peso recae en (6)–(11): un mayorante de Brun por bandas, combinado con el minorante Y del teorema 2.3, controla el coste del redondeo con m grande. Lo segundo en importancia es la recuperación de masa (13)–(14) mediante cofactores 𝒢-lisos. Apunto como riesgo la dependencia de un teorema externo cuya prueba publicada es un esbozo.

## Auditoría del enunciado

* El teorema afirma (2) para todo 𝒫 ⊆ primos ≤ n, todas las clases y todo centro b exterior con a, K que cumplan (1), con σ, c y C absolutas. El umbral de n depende de B. Las clases de los primos ≤ Z son arbitrarias. Las excepciones 𝓔 son los primos de 𝒫 en (Z, n] cuya clase no es la de b, y τ = Σ_{𝓔} 1/p. La cota inferior no es vacía: el término −2nτ la hace trivial cuando τ ≳ V log K / L, y el corolario lo declara con la condición τ ≤ c_η V.
* No es un enunciado sobre ε_n ni sobre las partes (i) o (ii) del `enunciado.txt`. Estudia el modelo de centro exterior con 𝒫 arbitrario. La §6 lo reconoce explícitamente: no concluye nada para centros de altura arbitraria. El alcance está bien delimitado.
* La traducción a distancias es correcta. Si b<0 las distancias recorren (a, a+n] con a = −b. Si b>n, con a = b−n−1. La clase de b corresponde al residuo 0.

## Insumo externo: teorema 2.3 de Alweiss y Luo (p. 8)

Lo he cotejado contra la copia congelada. (i) da Y(n) ≤ 1_primo para enteros de [2, x). (ii) da Σ_{y−z0<n≤y} Y ≫ z0/log x para x/2 ≤ y < x. (iii) da Σ_{q≤Q} max_{(a,q)=1} max_{h≤z} max_{x/2≤y<x} |E_Y| ≪_A z(log x)^{−A}, con x^{0,525} ≤ z ≤ x y Q ≤ z x^{−0,525+ε}. E_Y usa como término principal (h/z0)/φ(q) por la suma de Y en (y−z0, y]. Coincide exactamente con λH/φ(d) de (5) si y = v y h = H. Y depende de x, y el paquete lo trata así: un Y_X por cada k. θ = 21/40 = 0,525 es exactamente el exponente del teorema. **Signo del peso:** λ > 0 por (ii), y (8) lo usa correctamente. El signo de Y no interviene en otro sitio, porque (7) solo necesita Y ≤ 1_primo y U ≥ 0. Comprobé (7) a mano: si l es primo, la desigualdad equivale a U(1−Y) ≥ 0, y si no lo es, a 0 ≥ YU. El rango l ∈ (v−H, v] ⊂ [n, X) cae dentro del dominio donde vale (i).

## Comprobaciones por sección

**§2 (criba superior (3)).** Es correcta. El producto de los primos de un término cumple Σ_j(2+2j)2^{−j} = 8. El error por módulo d es ≤ ∏h_p ≤ d, y la suma de errores es ≤ Z^{16}. U_l(ν) = C(ν−1, l) para ν>0 y l par. log(1−v) ≥ −3v para v ≤ 2/3. La e_{l+1} de las probabilidades es ≤ C_0^{l+1}/(l+1)!. C_0 es uniforme en las bandas bajas por Mertens. Las condiciones h_p ≤ 2 y h_p ≤ 2p/3 cubren 2 (h=1) y 3 (h=2). Sin objeción.

**§3 ((5)–(8)).** Correcta. Los módulos son libres de cuadrados y distintos, de tamaño ≤ Z^{2m+4} = n^{ε0(2m+4)/(4m+40)} ≤ n^{ε0} ≤ X^ε ≤ zX^{−θ+ε}. Cada residuo es reducido porque las clases prohibidas son no nulas. La media independiente con g(p) = 1/φ(p) es ≥ V_𝒬 por U ≥ I. Al crecer z/H ≪ L^B el error es ≪ H L^{B−A}, frente a un término principal ≫ H/(σL²). Basta A > B+2, y el paquete pide A > B+3. c_1 depende solo de la constante de (ii) y no de m. Sin objeción.

**§4 (coste del mayorante, (9)–(11)).** Correcta. (9) se obtiene expandiendo ∏(I_j + D_j) con 0 ≤ D_j ≤ E_j. Los productos seleccionados cumplen ≤ Z^{2m+6}, y d determina J. La aplicación de (3) en la progresión usa h_p = 1 (clase 0) fuera de 𝒯 y h_p = 2 en 𝒯 ⊆ impares. Para el 3, h = 2 ≤ 2. Se cumple 1−2/p = (1−1/p)(1−g(p)). La suma sobre selecciones da ∏(1+a_j) − 1 ≤ exp(Σa_j) − 1. La pérdida 1/σ = (4m+40)/ε0 es lineal en m, frente a un decaimiento factorial C_0^{m+1}/(m+1)!: m existe y C_2 no depende de m. **Potencias del error de redondeo:** Z^{2m+22} = n^{ε0(2m+22)/(4m+40)} < n^{ε0} para todo m, mientras que H V_𝒬/L ≥ n^{1−σ}/(σL²). Sin objeción.

**§5 (recuperación de masa).** Correcta.
* Unicidad: si kl = k′l′ con l, l′ > n > K, entonces l = l′.
* Clases: el 2 se cubre con e y j impar. 𝒟 no divide kl. Los primos de 𝒫 en (Z, n] con clase 0 no dividen k ≤ Z ni l > n. Los de 𝒮 que dividen k quedan evitados porque su clase es ≠ 0. El resto prohíbe un residuo reducido de l.
* Hipótesis de (6): X = 3v/2. Se cumple X ≤ (3/2)(nL^B)^{40/21} ≤ n² y X ≥ n. Además H = n/k ≥ n/Z, v−H = a/k ≥ n y z/H ≤ 1 + (3/2)^θ K^{1−θ}(a+n)^θ/n.
* (14): el argumento de Markov con E[log j] = Σ log p/(p−1) ≤ ¼ log K + O(1) es correcto, igual que el recorte ∏_{K^{1/4}<p≤Z}(1−1/p) ≫ log K/log Z. **Control independiente propio** (`control14.py`, Z = 3000, K ∈ {4, 16, 100, 1000, 3000}, familias adversas de 𝒢 —vacía, todos, solo grandes, solo (K^{1/4}, K], al azar—): el cociente LHS/RHS se mantiene ≥ 0,60.
* La identidad ∏_𝒮/∏_𝒢 = ∏_{𝒫, 2<p≤Z}/∏_{2<p≤Z} es exacta, porque 𝒢∖𝒮 = impares ≤ Z fuera de 𝒫. De ahí ≫ V log Z.
* Excepciones: cada p ∈ 𝓔 destruye ≤ ⌈n/p⌉ ≤ 2n/p huecos. Es correcto y no requiere hipótesis sobre 𝓔.
* Cota superior: (3) con h_p ∈ {0, 1}, y ∏_{Z<p≤n}(1−1/p) ≍ σ. C depende de σ, que es absoluta.

**Límites y corolario.** Con K = n^{min(σ, η/2)}, (1) se reduce a θη > (1−θ)η/2, es decir θ > 1/3. El intervalo de alturas no es vacío si y solo si η < (1/θ−1)/2. En el borde a = nK, l > n es estricto. En el borde a ≈ n^{40/21}L^{B0}, (1) vale con K = L y B = B0 + 1. **§6:** V ≍ log y/L. La masa en (n/y^λ, n] es −log(1−λ/u) + O(1/L) ≪ λ/u, y 1/L = o(1/u) en la escala de Dickman. En el segundo punto, τ = O(1/L) y log L/u ≍ log log L → ∞. Ambas afirmaciones son correctas para cada elección de las clases libres.

## Hallazgos

1. **[wording / dependencia]** §1 y §3: el teorema 2.3 está publicado (Res. Number Theory 4, 2018), pero el artículo solo **esboza** su prueba («we outline a proof», §5 de la copia). Es una síntesis de Kumchev, Baker–Harman–Pintz y Harman–Watt–Wong. No audité ese esbozo. Reparación propuesta (comprobada en el argumento, no en la fuente): el texto usa θ solo en 1/θ < 2, en θ > (1−θ)/2 y en el nivel de (5). Por eso todo vale igual con el teorema 2.2 de Kumchev, θ = 0,53, que tiene prueba completa en su artículo original. El rango pasa de n^{40/21} a n^{100/53}. Conviene que el informe lo diga como respaldo. No cambia la validez condicionada al teorema 2.3.
2. **[cosmetic]** §3: basta A > B+2. A > B+3 también es válido.
3. **[cosmetic]** `verificar.py`, `support`: las comparaciones `ll < 2m+4` y `rr < 2m+6` usan sumas truncadas a 32 términos, así que son triviales. No detectarían un límite mal calculado. Las identidades exactas Σ(m+2j)2^{−j} = 2m+4 y Σ(m+2j+1)2^{−j} = 2m+6 las he comprobado a mano.
4. **[wording, menor]** El enunciado dice «uniformemente en todas las elecciones». Conviene precisar que el umbral de n depende de B, y en el corolario de η. El texto lo dice, pero lejos de (2).

No encuentro ningún gap, error ni contraejemplo.

## Controles ejecutados (Gate 0)

* `verificar.py` ordinario (`python3 -I -O`): CONTROL_OK, salida 0. Con `-O` sigue comprobando, porque usa `SystemExit` y no `assert`.
* Los cuatro controles negativos fallan como deben, con salida 10. `--self-test`: VIOLATION en la comparación con signo. `--nivel`: error de redondeos. `--sin-movidos`: producto. `--paridad`: clase baja.
* `packet_gate.py run --script …/paquete/verificar.py --out research/reviews/exteriorlejano/recibo_revisor.json --timeout 10 --mem 2G`: PASS. El `stdout_sha256` 3edb7fda…14df y el `script_sha256` 3623998f…bbf1 **coinciden** con `gate0_receipt.json`.
* `packet_gate.py check --packet-dir …/paquete --strict-warnings`: PASS, 0 errores y 0 avisos. Se omite constants porque no se suministran.

El verificador solo comprueba identidades finitas y la asignación en n = 64. No sustituye ninguna estimación asintótica.

## Dictamen final

**No objection** sobre el digest e503ba05…2c6f, condicionado al teorema 2.3 de Alweiss y Luo tal como está publicado. Solo hay hallazgos de redacción y cosméticos. «No objection» no significa «demostrado».

## Separación pedida

* **Auditoría del proyecto:** el manifiesto y los originales están íntegros, y el paquete no se ha modificado.
* **lean_gate:** no aplica. No hay Lean en este paquete y no lo ejecuté. El `195-serial.log` se refiere a otros módulos.
* **Revisión entre familias:** esta revisión es de la familia Anthropic. Solo cuenta como revisión entre familias si el autor es de otra familia, cosa que no he comprobado. En prosa sin Lean, el estatus máximo alcanzable es `claimed-ai-reviewed`.
* **Problema original:** las partes (i) y (ii) de Erdős 688 siguen abiertas. Este resultado trata solo el modelo de centro exterior con altura ≤ n^{40/21}L^{B0}.

## Qué no he comprobado

* La prueba esbozada del teorema 2.3 y sus fuentes (Kumchev, BHP, HWW).
* El artículo de Kumchev para la reparación con θ = 0,53.
* Valores explícitos de σ, c y C.
* Las estimaciones de Mertens, más allá de su forma estándar.
* La forma publicada en RNT frente a la v1 de arXiv.
