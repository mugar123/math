**Dictamen complementario B-203 — revisión independiente, parcial**

Base declarada: copia 97feb70a…, sobre 97b9a6dc…, versiones 46/6/75. Alcance leído a fondo: §§1–2 del informe de autor y §9 más los módulos Lean adjuntos; §§3–8 solo para cotejar constantes. No se ejecutó nada. §§3–10 quedan al dictamen previo.

## 1. Validez de §§1 y 2 — **VÁLIDO** (reservas de autocontención)

Reconstruido: insesgadez del estimador por momentos factoriales de J∼Bin(d,θ) con J=D^a_{S∖{p}} (la marca de p no interviene; el truncamiento depende solo de a). Rama de grado alto: Chernoff multiplicativo con δ=n^{−γ/4} y μ=θd≥n^γ/2 da fallo 2exp(−n^{γ/2}/6); cada factor (J−j)/θ es d(1+O_r(n^{−γ/4}+r n^{−γ})) porque n^γ≤d^{1/2} en esa rama, y el producto de ≤r factores conserva la forma. Rama de grado bajo: diferencias acotadas con |cambio|≤C_G n^{3rγ}, resto chino pE X_{p,z}X_{q,a_q}≤1/q+p/n≤2n^{−κ} (usa **ambos** extremos de la banda), Σ_q de intersecciones truncadas ≤2n^{2γ}, luego Σc_q²≪n^{(6r+2)γ−κ} y exponente κ−(6r+5/2)γ≥κ/2 con γ=κ/(16(r+1)). La absorción de C_G y de n^{−γ/4} en η=n^{−γ/5} es correcta con r fijo y n grande. Coherencia externa: δ=γ/2=κ/(32(r+1)) coincide con el presupuesto de §6.1; ε=O((log r)²/r) coincide con §5.4 al ser K≍(r/log₂r)²/10⁴; con N≍n^v/log n, N n^{−δ}log n≍n^{v−δ}. No hallo paso inválido ni contraejemplo.

Reservas: (a) el δ de §1 no se justifica dentro de §§1–2, depende de §6.1; (b) la simultaneidad es gratuita en grado alto (el suceso no depende de f,z,G), pero en grado bajo exige unión sobre pesos y clases y, al ser adaptativo, condicionar a la historia de cada consulta: §2 lo enuncia y solo §5.4 lo argumenta; (c) constantes y umbral n₀ dependen de r y κ, (2) no es uniforme en r; (d) «número polinómico de pesos» requiere además tamaño binario polinómico, garantizado en §§3 y 6.2.

## 2. Identificación de los huecos de §9 con `Few`/`Robust` — **CORRECTA bajo (18)**, con una ambigüedad

`Few n a C` equivale, por `mem_band`, `missed` y `normFactor = log n/n`, a: existe una clase por primo en {p primo : n^a<p≤n} con huecos en [1,n] ≤ C·n/log n. Luego ¬`Few n u C` ⟺ H_n(u)>C n/log n, y `Robust` ⟺ para todo a∈(0,1), H_n(a)·log n/n→∞ (el ∀f sustituye al mínimo, que existe por finitud efectiva de las clases).

De (18), a (u,v) fijos: H_n≤H'_n y H_n≥H'_n−o(n/log n); normalizando, H'_n(u,v)→∞ ⟺ H_n(u)→∞. Con H_n(a)≥H_n(u) para a≥u (menos primos, más huecos), los racionales pequeños cubren todo a<1. Así el lado derecho de (19) equivale exactamente a `Robust`. No se requiere uniformidad: ambos enunciados son «para cada (u,v), eventualmente».

Ambigüedad a fijar: «H_n(u), el mínimo sin restricción» debe leerse sobre la misma franja (n^u,n]; con la lectura «todos los primos ≤n» la identificación con `Few n u C` fallaría.

No acreditable con estas fuentes: la otra mitad de (19) (ε_n→0 ⟺ `Robust`) usa `Blueprint.TargetII`, `epsilonFunction`, `Erdos688Prop`, `patch`, `freePrimes`, `exponent_le_sup`, definidos en módulos no adjuntos; `RepairLimit` no incluye `#print axioms`, de modo que la ausencia de `sorry` o axiomas extra queda pendiente.

**Siguiente paso:** adjuntar RepairReserve/Blueprint con `#print axioms targetII_iff_robust`, y precisar en §9 la franja de H_n(u).
