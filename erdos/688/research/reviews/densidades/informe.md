# Revisión ciega RC13 · transferencia de grados con centro hasta n/4

Revisor: worker Orca `task_dad26925ce69` (familia Claude, Opus). Fecha: 2026-12-26. Duración: unos 45 minutos.
Digest revisado: **SHA256SUMS = c173c34c3ed5760d73021dfa1db8874e2b0bb0140055205240e5dc8845fdec1d** (en `/workspace/Erdos688/.jobs/revision_densidades/`).

## Entradas e integridad

- `sha256sum -c SHA256SUMS`: los 15 ficheros dan OK, incluidos `paquete/informe.md` (336cb07b…), `paquete/verificar.py` (65f7a3c4…) y `paquete/gate0_receipt.json` (6afbe44e…).
- `originales.txt`: las cuatro huellas de `/workspace/scratch/round3/review/{harper,tera}.{txt,pdf}` coinciden. `pdftotext -layout X.pdf - | cmp - X.txt` coincide byte a byte para ambos.
- Ficheros leídos: `enunciado.txt`, `paquete/*`, `innovacion.md`, `margen.md`, `parejas.md`, `ternas.md`, `octavo.md` §4–5 y los pasajes pertinentes de `harper.txt` (pp. 7–8, 12–16 y 31–33) y de `tera.txt` (pp. 1–2). No leí `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` ni `revision-2350.md`, porque no hacían falta para el dictamen y así no condicionaban la revisión. Tampoco leí otros ficheros de esa carpeta de scratch, Kanvas ni el chat.
- El primer dictamen, con marca de tiempo 2026-12-26T03:13:37Z, está en `primer_dictamen.md`.

## Gate 0 (re-ejecución)

| Control | Resultado |
|---|---|
| `python3 -I verificar.py` | código 0, `CONTROL_OK fibras 4431 pares6 18 proyecciones 17280 máx q*suma/tau 1 1.0` |
| `python3 -I -O verificar.py` | igual (el script no usa `assert`, usa `exigir` con `SystemExit(10)`) |
| `--self-test` | código 10, `VIOLATION: (-1, 5, 1, 0, 'corrección por razón', Fraction(9, 10))` |
| `packet_gate.py run --timeout 10 --mem 2G` → `recibo_revisor.json` | PASS. `stdout_sha256` 3297442e… y `script_sha256` 65f7a3c4… **iguales** al recibo congelado |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; constantes no suministradas (omitido) |

Control propio, sin tocar el paquete (`control_extendido.py`): las identidades de fibras del verificador valen para todos los primos 5 ≤ ℓ ≤ 257, con 88291 fibras. También se cumplen C_ℓ·E_t(1−r_ℓ)=1 y g_ℓ ≤ 3/ℓ para la mixta con v=p. Además lo comprobé a mano para ℓ general (ver §1).

## Enunciado

Lo que se afirma es (2) de `innovacion.md` para cada par de residuos módulo 6 y cada papel, con sup sobre |f| ≤ 1. Se fija un W escalonado en un número finito de rectángulos, con todas las formas en compactos positivos a escala n. De ahí se sigue la discrepancia ℓ¹ total o(n²/L) de los grados ponderados respecto de nD_v/c_v, **antes de seleccionar A**. El enunciado no es vacío y su alcance está bien declarado: no da una cota por vértice, ni nada para A adversario, ni uniformidad en mallas que dependan de n. No toca I ni II de Erdős 688.

## Hallazgos por sección

**§1 Normalización local.** Correcta. Lo comprobé a mano para ℓ ≥ 5 general.
- Mixta, v=h. Si h≡0 la suma es ℓ·(ℓ/(ℓ−1))·… = ℓ. Si h≢0 la suma es ℓ/(ℓ−1)+ℓ(ℓ−2)/(ℓ−1) = ℓ.
- Mixta, v=p sin su propio peso: 1+1+(ℓ−3)(ℓ−2)/(ℓ−3) = ℓ.
- Libre con retirado, en los tres papeles, y libre con dos lisos: también dan ℓ.
- La implementación factorizada reproduce los multiplicadores excepcionales, porque las razones son (ℓ−3)/(ℓ−2) y (ℓ−2)/(ℓ−1).
- Módulo 6: los tipos y los pares coinciden con mi recuento, incluido u≡3 cuando h≡2,4. El factor (36/3^k)·3^{k−1_v}/6 = 6/d_v es correcto.
- La precisión sobre el «uno» de la línea 55 es correcta. Es una corrección de redacción.

**§2 Fourier en progresiones.** Correcta. Contrasté las hipótesis con Harper v1:
- Major Arc Estimate 1 pide log^{c1}x ≤ y ≤ x y q ≤ y^{c2}. El informe omite el factor e^{−c2u/log²(u+1)} ≤ 1, lo cual es inocuo.
- Major Arc Estimate 2 pide q ≤ y^{1/4} y |δx| ≤ min(y^{c2}, e^{c2 log^{1/4}x}). Se cumple con R polilogarítmico.
- Con (2.1) se obtiene 1−α = L^{−1+o(1)}, así que R^{1−α} = 1+o(1).
- Fuera de los arcos rehíce la prueba de la proposición 5 con un R general.
  - Si q ≥ x^{0.48} se aplica Fouvry–Tenenbaum, que ahorra una potencia de x.
  - Si q < x^{0.48}, entonces q²y³(1+|xδ|)² ≤ 4x^{0.96}y³ ≤ x/4, y r(1+|xδ|) > R porque θ está fuera de los arcos. Como 1−α ≤ 1/30, el exponente −1/2+(3/2)(1−α) es ≤ −0.45, y queda Ψ·R^{−0.45}L^{7/2}.
  - La parte completa cumple D_x ≪ x/R.
- El suavizado con H = n/L² da LΨ(x,y)/(κx) = 1+O(L^{−1+o(1)}) en [cn,n] sin usar la variación de Dickman, y no es circular.
- La fórmula de F(θ) está bien. Los centros proyectados están separados por más de R^{−2} > 2mR/x. El recuento de preimágenes da a lo sumo g por cada denominador qg, porque (m/g,q)=1. Por tanto Σ1/r ≤ τ(m)/q.
- Con Parseval y B > D+10 se obtiene (1). La sustitución por Hölder, con invariancia bajo θ↦2θ, es correcta.
- El orden K → D → B → R → A → n es coherente: D = 512(4K+6)+1 cubre d ≤ w^{4K+6}.

**§3 Sustitución de primos.** Correcta, bajo el teorema 1.1 de Teräväinen tal como está escrito.
- Hipótesis: k=3, a_3 = 2^{−5}, ε = 1/10, y piezas (X₀,X₀+H] con H ≍ X₀ y H ≤ X₀. Además w = L^{512} ≤ exp((log X₀)^{1/10}), así que w^{−1/32} = L^{−16}.
- El modelo Λ_w = (P/φ(P))1_{(n,P)=1} coincide con B_w.
- Siegel con q ≤ w da 1−β ≫ L^{−1/2}, luego n^{β−1} ≤ e^{−c√L}. Es inefectivo, como se declara.
- Las fases e(jm/6) conservan la norma U³ en ℤ. El factor de cubos ‖1_I‖ es ≍ |I|^{1/2}. La elevación a ℤ/N con 10n < N < 20n funciona.
- Las cuatro formas son dos a dos independientes, con determinantes ±1 y ±2, así que tienen complejidad 2 y basta U³.
- El coste es O(n²L^{−13}). Las potencias propias cuestan O(n^{3/2}L^5).
- El paso a (v,t) es unimodular en todos los papeles. El encaje con f ≥ 0 está bien.

**§4 Criba.**
- r_ℓ ∈ [0,1] y se anula fuera de a lo sumo tres clases. La identidad g_ℓ = 1−1/C_ℓ y la cota g_ℓ ≤ 3/ℓ son correctas, también para un v liso con v≡0 (ℓ).
- Cada caso de lisos restantes elige un t con coeficiente ±1 en el liso restante, y el coeficiente 2 de u = q−2sh se trata en Fourier.
- **La reparación de la línea 103 es necesaria y basta.** Con v = P en la libre de dos lisos quedan x y z; no hay primos sustituidos, de modo que r_ℓ ≡ 0 y solo interviene d=1. La sustitución por Hölder vale igual que en la mixta. Revisé todos los papeles y no queda ningún otro caso con dos lisos.
- Bonferroni con r_ℓ fraccionarios (como eventos independientes auxiliares) está bien.
  - Se cumple el encaje ∏U−ΣE_j∏_{i≠j}U_i ≤ ∏P ≤ ∏U.
  - La cota d ≤ w^{4K+6} es correcta (Σ(2K+2j+1)2^{−j} = 4K+6).
  - La suma de errores es ≪ n²L^{−1/3+o(1)}.
  - Normalizar por C(v) = 1/∏P_j(g) da una anchura ≤ e^{Σa}Σa, con P_j(g) ≥ e^{−5C₀/2} porque g ≤ 3/5.
  - El orden de límites (n, luego K, luego la malla) es correcto.

**§5 Grados.** Correcta.
- El promedio de pares da 1/s₀ y 1/2. Los grados resultan 6nW_v/(κs₀) = nW_v/c_v y nW_v log v/L.
- Al elegir f igual al signo de la discrepancia se obtiene la ℓ¹ total o(n²/L), porque el error es uniforme en f.
- Las limitaciones (ninguna cota por vértice, nada sobre la selección de A) están declaradas.

**§6 Control.** El verificador hace lo que dice: identidades exactas para ℓ ≤ 47, pares módulo 6 y preimágenes. No mide asintóticas.

## Clasificación de hallazgos

1. [gap menor] Premisa de soporte: todas las formas (también h, u, x, z cerca de 0 y P ≤ n) deben estar en [cn, n] con c > 0 fijo. Si no, las constantes de los prefijos y de Teräväinen dejan de ser uniformes. El informe lo declara como hipótesis. Su verificación depende del certificado (`innovacion.md` l. 41, márgenes respecto de las celdas, incluida la de 0), que no se audita aquí. Reparación: exigir explícitamente ese margen en el certificado escalonado. (Comprobado: con esa premisa la prueba basta.)
2. [wording] La línea 103 original («Solo ocurre en mixtas») es falsa. El informe la corrige bien (ver §4).
3. [wording] El «uno» de la línea 55 de innovación solo se refiere a los factores ℓ ≥ 5. La aclaración del informe es correcta.
4. [cosmetic] En la cita de Major Arc Estimate 1 falta el factor e^{−c2u/log²(u+1)} ≤ 1. En §2, el exponente −1/2+(3/2)(1−α) ≤ −0.45 se resume como «por (2.1)»; es correcto, pero se agradecería explicitarlo.
5. [wording] La conclusión es una discrepancia total antes de seleccionar A. No debe citarse como una cota máxima por vértice ni como algo válido tras seleccionar A.

No encuentro errores (pasos falsos) ni contraejemplos.

## Dictamen final

**Sin objeción** a la transferencia (2) ni a la discrepancia total o(n²/L) de la línea 115, en la versión completa con las dos ampliaciones y la reparación de la línea 103. La condición es la premisa del hallazgo 1 y que valgan los enunciados citados de Harper (v1) y Teräväinen (2610.03707v2). «Sin objeción» no equivale a «correcto».

Separación pedida:
- **Auditoría del proyecto:** las huellas y el manifiesto coinciden y el paquete no se ha alterado.
- **Gate 0 / packet_gate:** PASS. El stdout y el hash del script coinciden con el recibo congelado.
- **lean_gate:** no aplica y no se ha ejecutado. No hay ninguna declaración en Lean en este paquete.
- **Revisión entre familias:** esta es una revisión de familia Claude. No conozco la familia del autor y lo dejo para que lo confirme el orquestador.
- **Problema original:** I y II de Erdős 688 siguen abiertos. Este resultado es un paso interno de una prueba escrita de una cota inferior de orden ya conocido.

## Qué no comprobé

- Las demostraciones de Harper y de Teräväinen. Este último es un preprint sin arbitrar. Tampoco si las constantes y condiciones de Major Arc Estimates 1 y 2 cambian en la versión publicada de Harper.
- Fouvry–Tenenbaum y Hildebrand en sus fuentes originales (solo tal como los cita Harper). Siegel, Brun–Titchmarsh y Mertens se toman como clásicos.
- El certificado continuo (94 filas), su engrosamiento y los márgenes de soporte. También la selección aleatoria de A, la coloración de Pippenger–Spencer y el cierre (`innovacion.md` l. 117–122).
- La búsqueda en GitHub de formalizaciones de los teoremas externos (sin acceso a red).
