# Revisión ciega · C-19 «Cribar los productos de un primo y un liso» (RC19)

Revisor: Claude (familia Anthropic, Opus 5.x), worker Orca `task_9c0f0db5eea2`. Fecha: 2026-12-26 (UTC). Esta revisión no ha cambiado el estado del ítem ni Kanvas, no ha usado Git ni la red y no ha modificado archivos compartidos.

**Digest del paquete revisado: `4b02d0b89de504f293c270c7b8b87a506573729515d3f5f5169b32b2873860ce`** (SHA-256 de `SHA256SUMS`). `sha256sum -c SHA256SUMS` da OK para los nueve ficheros:

| Fichero | SHA-256 |
|---|---|
| paquete/informe.md | 871c53a4327ecc634a0134f52fb4e878e4526c1ac73317fe6f19ce958c625525 |
| paquete/verificar.py | 84ac92b17ab429f936c190b0de6492b754f90972c2fca321b17aca3c54f7855f |
| paquete/gate0_receipt.json | 29e44758d90c47f24d92cab110dfbfb04e24a3e4b32f0ab051f2070edff9b0d7 |
| enunciado.txt | a01b12e14f5c57271b3a7d8f67d0237aaafde32aab37551e2a5c87cbe1bb0fb3 |
| 688.md, 688_estado.txt, 688_map.tsv, 195-serial.log, revision-2350.md | coinciden con el manifiesto |

**Ficheros leídos:** `.agents/skills/blind-review/SKILL.md` y los ficheros del manifiesto. Leí primero `enunciado.txt` e `informe.md`. Después leí el resto del manifiesto, que solo aporta contexto: antecedentes, mapa de lemas, registro de Lean y una nueva comprobación de antecedentes. Ninguno de ellos contiene un dictamen sobre C-19. No he leído Kanvas, el chat compartido, el historial del ítem ni otras revisiones.

**Primer veredicto** (marca 2026-12-26T03:56:07Z, guardado en `primer_veredicto.md` antes de leer el resto del manifiesto): no hay objeción matemática de fondo. Quedaban por comprobar las constantes de (4), el verificador y las grietas de redacción.

---

## 0. Controles mecánicos (Gate 0)

| Control | Resultado |
|---|---|
| `python3 -I verificar.py --self-test` | Falla como se esperaba: `VIOLATION: order 3600 5 [] 1 [...]`, código 10. Sin las igualdades de las hojas, la separación por árboles deja de ser exacta. |
| `python3 -I -O verificar.py` | `CONTROL_OK`, código 0. Usa `SystemExit` y no `assert`, así que `-O` no desactiva los controles. |
| `packet_gate.py run --script <abs>/verificar.py --out receipt_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`. `stdout_sha256 = 492b7e74…83208a4` y `script_sha256 = 84ac92b1…3208a36029`, idénticos al recibo congelado. La salida es la misma: `cortes 54`, `rectángulos dobles 2720`, `igualdades 1726`, `márgenes 284`, `palabras 9216`, `ramas [33, 75, 728]`. |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. Omite las constantes porque el paquete no incluye `constants.json`. |

**Mutaciones propias** (hechas en copias dentro de `/tmp`, sin tocar el paquete):

- **M1.** Si se invierte el signo de los hijos en la identidad de Buchstab, falla con `indicator`.
- **M2.** Si se relaja el nivel de las hojas de Selberg, falla con `level`.
- **M3.** Si se activan ramas inferiores con argumento ≤ 2, el control **pasa**. Es lo correcto, porque la identidad sigue dando una minorante puntual válida. Esto muestra que el verificador no comprueba nada de las medias U_h y D_h ni de los errores asintóticos, como ya dice §6 del envío.

---

## 1. Enunciado (§1): conclusión

**Definición del conjunto.** Los elementos de 𝓑 son los b = pm ≤ X con p ∈ 𝓟 ⊂ (y, n^{3/10}] y P⁺(m) ≤ y. Como p > y ≥ P⁺(m), p es el único factor primo de b mayor que y, contando multiplicidades. Por tanto la representación es única y 𝓑 es un conjunto bien definido. La uniformidad en 𝓟 es real, porque ninguna cota depende de 𝓟. El caso 𝓟 = ∅ es trivial.

**(1).** Los módulos son libres de cuadrados, mayores que 1 y con todos sus primos mayores que y. Si un b ∈ 𝓑 no es coprimo con d, entonces p | d. El término principal |𝓑|/φ(d) incluye esa diferencia, y §2 la acota por XL/y.

**(2).** Z = n^{1/4}y^{3/4}, así que z = log_n Z = 1/4 + 3r/4. Las clases prohibidas son no nulas y arbitrarias. Si un primo de criba q coincide con el p de algún b, ese b nunca cae en la clase prohibida módulo q. El modelo con g(q) = 1/(q−1) lo ignora, pero la diferencia ya está cargada en (1). Lo comprobé.

**Alcance y no vacuidad.** Con 𝓟 igual a todos los primos de (y, n^{3/10}] se tiene |𝓑| ≍ n·ρ(u)·log u = n·L^{−1+o(1)}, porque u^u = L^{1+o(1)} cuando u ≍ log L/log log L. Entonces c|𝓑|/u² ≫ nL^{−B} para B ≥ 2, y (2) no es vacía. Para 𝓟 muy escaso, (2) puede ser vacía, pero sigue siendo cierta. Hay que decirlo al usarla.

**Relación con el problema original.** C-19 es un lema auxiliar. No afirma nada sobre ε_n, ni sobre las partes (i) y (ii) de `enunciado.txt`, ni novedad bibliográfica. La redacción respeta ese alcance.

---

## 2. Distribución (§2): conclusión, sin objeción

- **Criba grande (3).** Es la desigualdad multiplicativa estándar, con caracteres primitivos y el lema de Gallagher. El esbozo es correcto: para χ primitivo, la suma de Gauss se anula en las no unidades, y |τ| = √d. La ortogonalidad da el factor φ(d)/d. La separación de las fracciones es 1/(4Q²). La constante exacta no importa.
- **Reducción de caracteres.** χ mod d = fe es inducido por χ* primitivo mod f, con f > 1 y (f, e) = 1. Como f | d, sus primos son mayores que y, de modo que f > y. Entonces χ(b) = χ*(b)·1_{(b,e)=1}. Como m es y-liso, (m, e) = 1 automáticamente, y la única condición es p ∤ e. Ponerla antes de tomar módulos es correcto. Se cumple 1/φ(f) ≪ 1/Q porque φ(f)/f ≥ (1 − 1/y)^u → 1. Ampliar a todos los conductores de la franja es legítimo porque los términos son no negativos. **El ahorro en los conductores pequeños viene de f > y y no necesita Siegel–Walfisz.** Lo verifiqué: el término RS/Q ≤ 2X/y supera cualquier potencia de L, porque y = exp(L/u).
- **Tramo b ≤ X^{9/10}.** Se obtiene O(X^{9/10} + QX^{9/20}) ≤ n^{0,95}. Correcto.
- **Corte en √X.** Como p ≤ n^{3/10} < √X, siempre hay que añadir algún factor. La biyección b ↔ (a, k) es exacta. Si j(a) ≤ P⁻(k), la lista ordenada de los factores de b es la de a seguida de la de k, y el primer prefijo que alcanza √X es a, porque a/j(a) < √X. Los factores repetidos no rompen el argumento. Los rangos √X ≤ a < y√X y X^{2/5}/y < k ≤ √X son correctos, y k ≠ 1.
- **Separación en dos árboles.** Un árbol trata j(a) ≤ P⁻(k) y el otro trata a ≤ U/k, para U = X y U = X^{9/10}. Cada nivel produce rectángulos cuyas proyecciones son disjuntas en cada eje. Al intersecar un nivel de cada árbol, la disjunción se conserva para cada par (i, i′). Cauchy da Σ√(R_iS_i) ≤ √(RS). Hay O(L) niveles por árbol, porque el árbol está equilibrado sobre a lo sumo O(X) valores. El verificador confirma exactamente esta separación, igualdades incluidas, en 54 casos.
- **Cuentas finales.** Se tiene √((Q²+R)(Q²+S)RS)/Q ≤ RS/Q + RS(R^{−1/2} + S^{−1/2}) + Q√(RS). Con S ≫ X^{2/5}/y y R ≥ √X/2:
  - RS/√S ≪ X^{4/5}√y;
  - RS/√R ≪ X^{3/4};
  - Q√X ≤ nL^{−C}.

  Las pérdidas por niveles, cajas, franjas y la suma en e son O(L⁶), y C = B + 10 basta. La variante para los lisos solos es análoga y uniforme en n^{7/10} ≤ X ≤ n.

---

## 3. Funciones de criba y desigualdad auxiliar (4) (§3): conclusión, correcta

- **Funciones F₀ y f₀.** Son las funciones de la criba lineal: sF₀ = 1 en (0, 3] y sf₀ = log(s−1) en [2, 4]. La identidad s(F₀ − f₀) = ρ(s−1) es correcta. El argumento del «primer fallo» de monotonía funciona, aunque está muy condensado. Si F₀′(s₁) = 0 en el primer fallo, entonces f₀(s₁−1) = F₀(s₁). Esto contradice f₀(s₁−1) < f₀(s₁) < F₀(s₁), y el caso de f₀ es simétrico. El límite común es ℓ = e^{−γ}/2.
- **Identidades de B₀.** Se cumple xB₀′ = B₀(x−1): en la cara Σtᵢ = x se multiplica por Σtᵢ. También B₀(x) = (x+1)(F₀ + f₀)(x+1), por unicidad del problema con retardo y dato 1 en [0, 1]. Ambas son correctas.
- **Desigualdad (4) con λ = 301/200.**
  - En [0, 1] se usa 0,57·(1 + λ/2) < 1.
  - En [1, 2], B₀ = 1 + log x es cóncava, y se usa log 2 > 2/3.
  - Se tiene 1/2 ≤ 2ℓ ≤ 0,57, con la tangente y 0,57·e^{0,57} > 1.
  - Para j ≥ 2, la oscilación cumple ω_j ≤ ω_{j−1}/(j+1), y los rangos están anidados porque b(x) es una media ponderada de b(j) y de valores de b en [j−1, j].
  - Entonces (j+2)ω_j ≤ (4/3)·0,07 = 0,0933 < 0,12375 = (1 − λ/2)/2 ≤ 2ℓ(1 − λ/2).

  **Comprobación numérica independiente** (`b0_numerico.py`, integración de la ecuación con retardo): el mínimo de B₀(x) − 2ℓ(x + λ/2) en [0, 40] es +0,0160, alcanzado en x = 1. ω₁ = 0,0671 ≤ 0,07 y ω₂ = 0,0036. El λ máximo admisible es ≈ 2(e^{γ} − 1) ≈ 1,562, así que el margen de λ = 1,505 es real, aunque pequeño.

---

## 4. Mayorantes cuadráticas (§4): conclusión, correcta, con un detalle cosmético

- **Selberg.** La inversión de Möbius da g(d)λ_d = μ(d)·Σ_{d|j∈𝒟} a(j)/G, porque 𝒟 es cerrado por divisores. Por tanto λ₁ = 1 y |λ_d| ≤ a(d)/g(d) ≤ (1 + 1/(y−2))^u ≤ 2. La identidad 1/g = 1 ∗ (1/a) en libres de cuadrados (q − 1 = 1 + (q − 2)) da media 1/G. El número de pares con [d, e] = m es 3^{ω(m)}, así que los coeficientes son ≤ 4·3^{ω}. La mayoración es puntual, porque E_q² = E_q y E_dE_e = E_{[d,e]}.
- **G = B₀(x) + O(u²/L).** Requiere que el prefijo contenga todos los primos ≤ n^{h/2}, y eso se cumple porque h ≤ 2v. El error se obtiene sustituyendo variable a variable con discrepancia O(u/L) y sumando Σ_k k/k!·(log x)^{k−1} ≍ x ≤ u. Es correcto.
- **Paso final.** 1/G ≤ r/(ℓ(h + λr)) ≤ U_h(v) usa sF₀(s) ≥ 1 para todo s, porque (sF₀)′ = f₀(s−1) ≥ 0. Esto vale también cuando (h + λr)/v > 3, como puede ocurrir con v cerca de r. Es correcto.

---

## 5. Recursión, ramas inferiores y error del modelo (§5): conclusión, correcta

- **Signos puntuales.** La identidad del primer acierto es exacta. Insertar una minorante del prefijo abierto da una mayorante, e insertar una mayorante da una minorante, porque E_q ≥ 0. El nivel se conserva: q·n^{h−a} = n^h.
- **Condiciones en las ramas.** Una rama inferior solo se pide con h ≥ v. Desde una rama superior con h > 2v, el hijo (a, h−a) cumple h − a > a. Desde una rama inferior, el hijo superior (a, h−a) tiene h − a ≥ 0 y usa Selberg si h − a ≤ 2a, o la identidad en otro caso. Se usa cero si D_h(v) = 0, es decir, si (h + λr)/v ≤ 2. La recursión termina porque cada hijo tiene un prefijo estrictamente más corto.
- **Identidades de las medias.** Calculé ambas:

  −U_h′(a) = r·f(s−1)/a² = D_{h−a}(a)/a, y −D_h′(a) = r·F(s−1)/a² = U_{h−a}(a)/a, con s = (h + λr)/a.

  Las dos requieren s > 2. En el caso superior, h > 2v ≥ 2a. En el caso inferior activo, (h + λr)/v > 2 y a ≤ v. Ambos están garantizados. Los puntos de partida U_h(r) ≥ 1, porque F ≥ 1, y D_h(r) ≤ 1, porque f ≤ 1, cierran la desigualdad integral en la dirección correcta.
- **Variación acotada.** D_{h−a}(a) es producto de dos funciones decrecientes en [0, 1]. U_{h−a}(a) es producto de r/a por F(s−1) ≤ F(1) = 1/ℓ, con s − 1 > 1. Con la discrepancia de Mertens O(u/L) y las masas abiertas o cerradas O(1/y), la pérdida local es O(u/L), o O(u²/L) en las hojas de Selberg.
- **Error sumado sobre las ramas.** La pérdida de un nodo se multiplica por Π g(antepasados). Las listas de antepasados son estrictamente decrecientes y Σ_listas Π g ≤ Π_{y<q≤Z}(1 + g(q)) ≈ z/r ≈ u/4. El total es O(u³/L) = o(r²), porque u⁵ = o(L). Es correcto.
- **Error de equidistribución.** Es decisivo que (1) se aplique **una sola vez** al polinomio final, coeficiente por coeficiente, y no rama por rama. Cada monomio E_m tiene una sola clase reducida, por el teorema chino de los restos. Su coeficiente es ≤ (ω+1)(1 + 4·3^{ω}) = L^{o(1)}, porque para cada profundidad j la lista es la de los j mayores primos de m. El error total es L^{o(1)}·nL^{−B−2}. Es correcto. El término d = 1 es exacto.
- **Parámetros finales.**
  - H + λr − 2z = r/400.
  - n^{H} = n^{1/2}·exp(−L/(400u)) ≤ √n/L^{C}, porque L/u ≫ log L.
  - D_H(z) = (r/z)·log(1 + r/(400z))/(ℓs).

  Numéricamente, D_H(z)/r² vale 0,050 con u = 16 y 0,071 con u = 1000, así que D_H(z) ≫ r² con una constante absoluta. La conclusión es (2), con c ≈ 0,05 para n grande. «Prohibir solo parte» y «añadir las demás» son monotonía trivial.

---

## Hallazgos

1. **[redacción / alcance] §1.2, clases nulas.** El enunciado excluye la clase 0. **Reparación:** si a_q = 0, los b ∈ 𝓑 alcanzados son exactamente los que tienen p = q. Basta sustituir 𝓟 por 𝓟 ∖ {q : a_q = 0}, gracias a la uniformidad en 𝓟, y la cota pasa a ser c|𝓑′|/u² − O(nL^{−B}). (Comprobada: sí.) Conviene añadirlo si el resultado se usa con elecciones arbitrarias de Erdős 688.
2. **[redacción] §1.2, no vacuidad.** La cota solo tiene contenido si |𝓑| ≫ u²nL^{−B}. Para 𝓟 completo, |𝓑| = nL^{−1+o(1)}, y se cumple. Conviene decirlo explícitamente. (Comprobada: sí.)
3. **[redacción] Hipótesis sobre u.** La prueba usa solo cuatro hechos: u → ∞, u⁵ = o(L), 3^u = L^{o(1)} y L/u ≥ 400(C+1)·log L. Todos se cumplen con u ≍ log L/log log L. Convendría enunciarlos, porque fijan qué variantes de u admite el lema.
4. **[cosmético] §4, tuplas con un primo repetido.** El coste correcto es O(u²/y) y no O(u/y): falta el factor e^{log x} ≍ x ≤ u. Es irrelevante. (Comprobada: sí.)
5. **[cosmético / hueco de exposición] §3.** La monotonía de F₀ y f₀ y la existencia del límite común están muy condensadas. El argumento del primer fallo que reconstruí arriba lo completa, o bien puede citarse la teoría estándar de la criba lineal. (Comprobada: sí.)
6. **[alcance del verificador, no es un defecto de la prueba]** El `--self-test` solo planta un fallo en la separación por árboles. Las mutaciones M1 y M2 muestran que los controles de signo y de nivel de la criba sí detectan errores. M3 muestra que el verificador no comprueba nada de U_h, D_h, de (4) fuera de los extremos racionales ni de los términos de error. Esa parte descansa solo en la prueba escrita, como declara §6. Mi revisión de §§3–5 cubre esa parte en papel y con la comprobación numérica de (4).

No encontré ningún error (paso falso) ni ningún contraejemplo.

## Veredicto final

**Sin objeción** para el digest `4b02d0b89de504f293c270c7b8b87a506573729515d3f5f5169b32b2873860ce`. Las reparaciones de redacción 1–3 se recomiendan pero no afectan a la validez. «Sin objeción» no significa «correcto»: esto es una revisión en prosa de una sola familia, y el resultado no está formalizado en Lean.

**Estado del problema original:** C-19 no resuelve ni cambia el estado de Erdős 688 (i) ni (ii). La ganancia es Z = n^{1/4}y^{3/4}, con exponente que tiende a 1/4.

## Lo que no comprobé

- La relación con la «prueba del extremo anterior» citada (`extremo_cuarto.md`), que está fuera del paquete. No la necesito, porque C-19 es autocontenido.
- Las constantes concretas de la criba grande y de Mertens. Solo se usan como O(·) estándar.
- Ninguna formalización en Lean de C-19. No hay ninguna y no me corresponde.
- El uso posterior de C-19 dentro del mapa de lemas.
- La novedad bibliográfica, que el envío no afirma.

Artefactos de esta carpeta: `primer_veredicto.md`, `receipt_revisor.json` (recibo de `packet_gate run`) y `b0_numerico.py`.
