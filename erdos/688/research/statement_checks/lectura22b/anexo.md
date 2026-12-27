# Anexo de revisión B‑177 — segunda entrega de dependencias

**Base.** Revisión `c64960401f3f4e6aa3dcc90f8dcacbbd9b5fd382`, catálogo 23/6/39, posterior a `c56fd4a8…`. Se añaden `OverlapKernel.lean`, `OverlapMoment.lean`, `RowMass.lean`, `WindowBound.lean`, `PrimeBridge.lean`, `RealBridge.lean`, `concentracion/Centers.lean`, `PairCount.lean`, `Blueprint.lean`, con las huellas indicadas. No repito la auditoría general del §1–§5.

**Tres niveles, separados.** (a) *Lectura de firmas*: comparar el enunciado de `premisas.txt` con el que ahora figura en la fuente. (b) *Argumento matemático*: reconstruir a mano la verdad del enunciado y la validez del paso. (c) *Reproducción automática*: que `simp`, `omega`, `linarith` cierren esos pasos en Lean. Solo (a) y (b) están a mi alcance; (c) sigue íntegramente pendiente del orquestador.

## 1. Identidad de las siete dependencias

Las siete constan ahora con demostración completa, en los espacios de nombres anunciados, y sus enunciados coinciden literalmente con las firmas de `premisas.txt`:

| firma | fuente | coincidencia |
|---|---|---|
| `Centers.one_center` | `Centers.lean` | exacta; se apoya en `triple_gt` (de `n^9<p^25` tres veces sale `n^{25}\le n^{27}<(pqr)^{25}`, luego `n<pqr`; usa `1\le n` vía `2\le p\le n`) |
| `Sync.together_round` | `OverlapKernel.lean` | exacta |
| `Sync.off_row` | `OverlapKernel.lean` | exacta |
| `Sync.degree_mono` | `OverlapMoment.lean` | exacta (`card_le_card` sobre filtros) |
| `RowMass.length_bound` | `RowMass.lean` | exacta salvo que `A` es `variable` implícita de sección, no parámetro explícito: misma cuantificación universal |
| `PrimeBridge.class_lower` | `PrimeBridge.lean` | exacta; inyecta `u+1+pj`, `j<n/p`, en `classMembers` |
| `prime_iff_isPrime` | `RealBridge.lean` | exacta; se reduce a `Nat.prime_def`, cuyo lado derecho es sintácticamente `Blueprint.IsPrime` |

Verifiqué además que la `interval` usada por `RowMass.row`, por `Sync.off_row` y por `two_classes` es la misma `Window.interval n = (List.range' 1 n).toFinset`, y que `AnchorTail.interval_eq` la identifica con `Icc 1 n`. No hay homonimia dañina: `PrimeBridge.testPrime_iff` es otro puente, no este.

## 2. El paso `he` de `two_classes`

`off f p q = if p=q then 0 else f p * f q` y `hit a m p = if a p % p = m % p then 1 else 0` ya no son símbolos ausentes. El paso `he` se descompone en dos piezas, ambas auditables a mano:

1. **Reindexación.** `sum_bij` con `h ↦ h+1` entre `range H = {0,…,H−1}` y `interval H = {1,…,H}`. Inyectiva por cancelación; sobreyectiva con `x−1` para `x≥1`. Es una biyección, no una inclusión.
2. **Identidad puntual.** Con `b t := if t=p then origin (a p) p z else origin (a q) q w` y `p≠q`:
 `off (hit b (h+1)) p q = hit b (h+1) p · hit b (h+1) q`, y `hit b (h+1) p = 1 ↔ origin (a p) p z % p = (h+1) % p ↔ (a p + h) % p = z`, que es `individual a p z h`; análogamente en `q` con `w<q`. La equivalencia central es `origin_iff`, ya verificada en la primera fase (`origin + a%p = z+1+p`), cuyo uso exige **exactamente** `z<p` y `w<q`, hipótesis presentes.

El truco es legítimo y conviene nombrarlo: el promedio sobre desplazamientos `h` se convierte en un **recuento de posiciones** `m∈[1,H]` para una asignación *artificial* `b`, constante en el tiempo. `b` solo se evalúa en `p` y `q`; su valor en los demás argumentos es irrelevante. Luego `off_row H b p q` entrega el error `≤1` por CRT (`pair_bounds` sobre `pairMembers H b (p,q)`), con `H` en el papel de `n`.

**Identificación de intervalos y clases.** Shifts `[0,H)` ↔ posiciones `[1,H]`; clase de `p` = residuo `origin (a p) p z mod p`, que es el trasladado de `z` por `−a p −1`. El desfase `+1` no es cosmético: sin él el extremo se desplaza y el recuento cambia (véase §3).

## 3. Contraensayo elegido

`p=2, q=3, H=6, a p=a q=0, z=w=1`.
*Lado de los shifts*: `individual a 2 1 h = [h≡1 (2)]` → `h∈{1,3,5}`; `individual a 3 1 h = [h≡1 (3)]` → `h∈{1,4}`; producto sumado: **1**. `H·(pq)^{-1}=1`, error 0 ≤ 1.
*Lado de las posiciones*: `origin 0 2 1 = 4`, `4%2=0`; `origin 0 3 1 = 5`, `5%3=2`. Las `m∈[1,6]` con `m≡0 (2)`, `m≡2 (3)` son `m≡2 (6)`: solo `m=2 = h+1` con `h=1`. **Coinciden.**
*Control de fallo 1 (el desfase)*: si la biyección fuese `h↦h`, se evaluaría `m=1`, con `1%2=1≠0`, y el recuento daría 0≠1. El `+1` es necesario y va en el sentido correcto.
*Control de fallo 2 (la hipótesis `z<p`)*: con `p=2,q=3,z=2,w=0,a≡0,H=12`, el lado izquierdo es 0 (nunca `(0+h)%2=2`) mientras `H/(pq)=2`, luego `|0−2|=2>1`: el enunciado sería **falso**. Y en efecto `origin 0 2 2 = 5`, `5%2=1`, que sí marca `h` par: `origin_iff` se rompe sin `z<p`. La hipótesis `M p ⊆ [0,p)` que `pair_round` propaga (`hp'`, `hq'`) hace trabajo real.

## 4. Dictamen sobre las reservas 1 y 2 del §6

- **Reserva 2 (ausencia material de `off`/`hit`): resuelta** al nivel de enunciado y argumento. Las definiciones están exhibidas, el paso `he` es una reindexación más una identidad puntual que he reconstruido sin apoyarme en `simp`, y el enunciado de `two_classes` es correcto con sus cuantificadores y extremos (`h∈[0,H)`, `m∈[1,H]`, `z<p`, `w<q`, `p≠q`, ambos primos). Queda fuera de mi alcance que el `simp only [...]` cierre efectivamente la igualdad: eso es reproducción automática.
- **Reserva 1 (dependencias solo como firmas): resuelta** en identidad y en contenido: las siete firmas corresponden a teoremas demostrados en las fuentes aportadas, con los enunciados que suponía, y he reconstruido los argumentos de `one_center`, `class_lower`, `off_row`, `together_round` y `degree_mono`. Persiste una dependencia menor de lectura: `Nat.prime_def` y el resto de mathlib se admiten como ciertos.

**No se modifica el dictamen global.** Las reservas 3 (`QuadraticBound`), 4 (holgura) y 5 (puente aritmético) del §6, y las asunciones (i)–(vi) del §5, quedan intactas; el resultado sigue siendo condicional. **Siguiente paso:** sin cambios, formalizar (7)/(8); subsidiariamente, comprobar en integración que `two_classes` compila con el `simp only` indicado, que es ahora la única pieza de este anexo no cubierta por lectura ni por argumento.
