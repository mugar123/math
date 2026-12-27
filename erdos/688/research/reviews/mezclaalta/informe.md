# RC28 · Revisión independiente de C-25 (extaltura) y C-28 (paquete)

Revisor: Claude (Opus, familia Anthropic), trabajador Orca `task_a9b15f43afc1`. Fecha: 26 de diciembre de 2026, unos 45 minutos.

**Paquete revisado:** `/workspace/Erdos688/.jobs/revision_mezclaalta/`, `SHA256SUMS` con digest SHA-256
`c4121dac251471b494e6f3953c44f7301b5244d9fae5310fcbf41d49eb4f66fb` (coincide con el encargado). `sha256sum -c SHA256SUMS` da OK en los 18 ficheros. Las dos copias de `originales.txt` coinciden: `thorner.pdf` `a488d139…c006d581` y `thorner.txt` `3aa8d26e…f762d2a`, idénticas a las huellas listadas. No he modificado nada del paquete.

**Lecturas:** `paquete/informe.md` (C-28) y `extaltura-informe.md` (C-25) completos. De las notas auxiliares he leído `nivel-informe.md` y `nivel-alcance.md` (C-19), `cribasigno-informe.md` y `cribasigno-alcance.md` (C-23), `enunciado.txt`, `documentacion.txt`, `revision-2350.md` y los dos verificadores con sus recibos. En `thorner.txt` he leído el pasaje de (1.4) y la referencia [21]. No he leído ningún otro texto del proyecto ni Kanvas. Las notas C-14 y C-18, que extaltura cita, no figuran en el manifiesto. He comprobado directamente los dos hechos que se toman de ellas (ver H4).

**Primer veredicto:** queda en `primer_veredicto.md` (sha256 `fec8c1ca…b459`), escrito a las 05:24 UTC según el reloj del sistema, antes de ejecutar ningún control. Era «sin objeción, bajo la entrada de Timofeev tal como la resume Thorner». Lo mantengo.

---

## 0. Enunciado y alcance

* **El problema original** (`enunciado.txt`) pide estimar ε_n y decidir si ε_n = o(1). Exige que **todos** los primos de (n^ε, n] tengan clases elegidas libremente. Ninguna de las dos propuestas trata esa cuestión, y ambas lo dicen (C-25, último párrafo de «Resultado»; C-28, final del §4). Son cotas inferiores para el número de huecos h en un **modelo restringido**: las clases de una franja de primos están forzadas a la del centro exterior b, la altura cumple a ≤ n^A con A < 12/7 y las excepciones tienen masa recíproca τ pequeña. Por tanto ningún resultado implica una cota para ε_n en ninguna dirección. Esa afirmación no aparece en el texto y no la he encontrado.
* **Definiciones.** Si b<0, a=−b; si b>n, a=b−n−1. Las distancias |i−b| con i∈[1,n] recorren (a,a+n] exactamente una vez. Es correcto. La clase «de b» en p es la clase cero en la coordenada distancia. Las clases libres pueden elegirse con conocimiento de todas las demás. Los dos enunciados son uniformes en todas las elecciones, porque la criba admite cualquier residuo reducido prohibido.
* **Que no sean vacíos.** C-25: para A=3/2, s<1/8 y nL ≤ a ≤ n^{3/2} hay centros admisibles; la cota (n/L)(t/u) es superior a la trivial n/L. C-28: la cota inferior es positiva cuando τ < c·V·log(a/n)/(2L), y el corolario con λ pequeño lo garantiza. Ninguno de los dos es vacuo.
* **Cuantificadores.** En C-28 el orden es: se fijan A y s; las constantes c_{A,s} y C_{A,s} y el umbral para n dependen solo de A y s; la cota vale para todo P, toda elección de clases y todo a en [2n, n^A]. En el corolario, λ y la expresión «τ/V suficientemente pequeña» dependen de (A,s,η). En C-25 la constante depende de (A,s) y la cota es uniforme en a∈[nL, n^A] y en las clases libres. He comprobado que las pruebas respetan este orden: los parámetros auxiliares (H, H_0, d_0 o η, ξ y la partición) son fijos y se eligen antes que n, y u, m e y_0 dependen solo de n.

## 1. La entrada externa: Timofeev según Thorner

En Thorner, arXiv:1405.5486v6, p. 2, (1.4) se lee Σ_{q≤x^θ} max_{(a,q)=1} max_{y≤h} max_{x/2≤N≤x} |ψ(N+y;q,a)−ψ(N;q,a)−y/φ(q)| ≪ h/(log x)^D, con h ≥ x^{1−δ}. El texto atribuye a Timofeev [21] (Izv. Akad. Nauk SSSR 51 (1987)) la validez para 0≤δ<5/12 con θ<1/2−δ si δ<2/5 y θ<9/20−δ si 2/5≤δ<5/12. La transcripción que hacen C-25 (1) y C-28 §2 es fiel: coinciden los extremos, el punto de cambio 2/5 dentro del segundo tramo, la cota y la uniformidad de la constante en (δ,θ,D). El tramo 1/2−δ hasta 1/2 aparece en Thorner como predicción de la hipótesis de densidad. Las propuestas no lo usan, salvo en el comentario condicional de C-25, que está marcado como tal.

**Conclusión de la sección:** se usa de forma correcta, como hipótesis bibliográfica de segunda mano. Ni el autor ni yo hemos cotejado el original de Timofeev (H1).

## 2. Los dos rangos de δ, el punto 5/3 y el presupuesto de niveles

Hay que verificar que para x=a/k con α=log_n x∈[1,A] se tiene Y=n/k ≥ x^{1−δ}, que d ≤ n^H ⊂ d ≤ x^θ y que θ>0 y δ<δ_* con parámetros fijos.

* Con c=1/2 la altura α necesita δ>1−1/α, así que θα < α(1/2−1+1/α) = 1−α/2. El nivel decrece con α y el peor caso es α=A, de donde T=1−A/2. Que δ_*=2/5 sea admisible equivale a 1−1/A<2/5, es decir a A<5/3. Con c=9/20, T=1−11A/20 y 1−1/A<5/12 equivale a A<12/7. Como la criba lineal necesita nivel mayor que 2s, S=T/2. **Las fórmulas de S(A) son correctas.** También lo son el límite izquierdo 1/12 en 5/3, el valor 1/24 en 5/3 y el límite 1/35 en 12/7. El salto se debe a que en A≥5/3 la franja superior exige δ≥2/5. Usar c=9/20 en toda la partición cuando A≥5/3 es un debilitamiento válido en las franjas con δ<2/5, porque 9/20−δ<1/2−δ. No hace falta decidir de qué lado del salto cae cada a/k.
* Con δ=1−1/B+d_0 y θ=c−δ−d_0 se cumple δ<δ_* (pues d_0 < (δ_*−1+1/A)/2), Bθ = 1−(1−c)B−2Bd_0 ≥ T−2Ad_0 > 0 y αθ ≥ T−(2A+1/2)d_0 > H (pues d_0 < (T−H)/6 y 2A+1/2 < 6). Además x^{1−δ} ≤ n^{(1/B−d_0)B} = n^{1−Bd_0} ≤ n^{1−ξ} ≤ Y, porque ξ < d_0/2 ≤ Bd_0. En C-25 la condición equivalente es n^{1−Bη} ≤ n/L. **Todo es correcto.** La partición es finita y los parámetros no dependen de n.
* **Potencias de primos.** Para cada módulo y clase, la masa de p^j con j≥2 hasta 2n^A es O_A(n^{A/2}L^2). Sumada sobre d≤n^H da O(n^{H+A/2}L^2). Como H+A/2 ≤ H+(1−c)A = 1−(T−H) y T−H > 12ξ, esto es o(n^{1−ξ}L^{−D}) ≤ o(Y L^{−D}). En C-25 basta H+A/2 < 1 con Y ≥ n/L. **Correcto.** El paso a pesos log l·1_primo, no negativos, es legítimo.
* **Robustez (comprobada).** Si el original de Timofeev solo diera la estimación para h = x^{1−δ} exactamente, y no para todo h ≥ x^{1−δ}, bastaría trocear (x,x+Y] en ≤ Y/x^{1−δ}+1 bloques. Cada bloque empieza en un N con N∈[X/2,X] para X=2x, y la suma de máximos es a lo sumo la suma de las sumas por bloque, de modo que se obtiene la misma cota con δ ligeramente mayor y margen fijo. El argumento no depende de la forma «h ≥».

**Control propio** (`control_revisor.py`, `control_revisor.log`). En aritmética exacta recorre 38 alturas en (1,12/7), incluidas 5/3−10^{−3}, 5/3 y 12/7−10^{−3}, con s = S·{1/10, 1/2, 99/100}, y **todas** las franjas con los dos extremos de cada una: 126 539 franjas, CONTROL_REVISOR_OK. La variante plantada `--plantado`, que fuerza c=1/2 por encima de 5/3, falla como debe (VIOLATION en A=42/25, código 10). El verificador del autor solo examina B∈{1,A} y se apoya en un argumento de monotonía. Mi recorrido completo confirma ese argumento en la malla.

## 3. Construcción de los dos polinomios (C-28 §3; C-25 «Criba y coste agregado»)

* **F_1 (primos de (y_0, n^s]):** es la recursión de C-19 §§3–5 con raíz de nivel H_0 > 2s y prefijo s < 1/4. He revisado los cambios de rama. En la rama inferior j≥v se conserva, y si j+λr ≤ 2v se devuelve cero. En la rama superior con j>2v, la cota inferior del prefijo abierto tiene nivel j−w ≥ w. Si j ≤ 2v se usa Selberg con divisores hasta n^{j/2}, y x = j/(2r) ≤ su ≤ u da G = B_0(x)+O(u^2/L). Las identidades −U_h' = D_{h−a}/a y −D_h' = U_{h−a}/a solo requieren (h+λr)/a > 2, y eso se cumple en ambas ramas. Los valores iniciales cumplen U_h(r) = F(·) ≥ 1 y D_h(r) = f(·) ≤ 1. La pérdida acumulada es O(u^2/L)·∏(1+g) ≪ u^3/L. Los coeficientes son O((u+1)3^u) = L^{o(1)}, porque la cadena decreciente queda fijada por los mayores factores y por su longitud, y en la hoja Selberg el coeficiente es ≤ 4·3^ω. Los módulos son ≤ n^{H_0}. La media es ≥ (r/s)f((H_0+λr)/s) − O(u^3/L) ≫_{A,s} r, porque H_0/s > 2 es fijo y f > 0 después de 2. La hipótesis de C-19 u ≍ log L/log log L se cumple con la definición de C-28 y con el valor de Dickman en C-25. **Correcto.**
* **U_0^\*, E_0^\* (primos de [3, y_0]):** son las bandas de C-23 §2 con órdenes m+2j y m = 2⌈√u⌉. Por telescopia, ∏U_j − ∏I_j = Σ_j (U_j−I_j)∏_{i<j}I_i∏_{i>j}U_i ≤ E_0^\*, ya que 0 ≤ I_i ≤ U_i. Los módulos son ≤ y_0^{2m+6} = n^{O(u^{−1/2})} = n^{o(1)}. Los coeficientes son ±1 y en E_0^\* el módulo identifica la banda. Se tiene E E_0^\* ≤ V_0·e^{O(C_0)}·Σ_j C_0^{m+2j+1}/(m+2j+1)! = V_0·exp(−Ω(√u log u)) = o(V_0/u). **Correcto.** Con p=3, g=1/2 y log(1−v) ≥ −3v en v ≤ 2/3, la cota V_j ≥ e^{−3C_0} se mantiene.
* **Combinación.** I_0I_1 ≥ I_0F_1 = U_0^\*F_1 − (U_0^\*−I_0)F_1, y (U_0^\*−I_0)F_1 ≤ (U_0^\*−I_0)I_1 ≤ U_0^\*−I_0 ≤ E_0^\*. Por tanto U_0^\*F_1 − E_0^\* ≤ I_0I_1 puntualmente, sea cual sea el signo de F_1. La media es E U_0^\*·E F_1 − E E_0^\* ≥ V_0·c/u − o(V_0/u) ≫ 1/L, porque V_0 ≍ u/L. Los módulos son ≤ n^{H_0+o(1)} ≤ n^H, los residuos son reducidos por el teorema chino y los coeficientes son L^{o(1)}. Con D=4 el error es L^{o(1)}·Y·L^{−4} = o(Y/L). Al dividir por log(2n^A) sale (3). **Correcto.** El control finito del autor (5832 configuraciones y 270 módulos) comprueba las dos desigualdades puntuales y la identificación de bandas. Lo he reproducido.

## 4. Compleción de las clases

Para un subconjunto 𝒬 se elige en cada primo impar ausente un residuo no nulo uniforme e independiente. Como l es primo y l > n > Z, l mod p es un residuo no nulo fijo, así que la probabilidad de sobrevivir a las prohibiciones añadidas es exactamente ∏(1−1/(p−1)). La cota completa vale para cada elección. Al promediar se obtiene #𝒬 ≥ c(Y/L)∏_{todos}(1−1/p)/∏_{añadidos}(1−g(p)) ≥ c(Y/L)∏_{𝒬}(1−1/p), porque (1−1/p) ≥ (1−g(p)). **Correcto.** La mutación `--probabilidad`, que usa 1/p en lugar de 1/(p−1), falla como corresponde.

## 5. Suma sobre cofactores (C-28 §4) y aplicación de C-25

* Con K = min(n^ξ, a/n) se tiene l > a/k ≥ a/K ≥ n, así que l es el mayor factor primo de kl y las distancias no se repiten. Los primos de 𝒟 (centrados, ≤ Z) no dividen k, porque k solo tiene factores en 𝒢, ni l. Para los de 𝒮 que dividen k, kl ≡ 0 es distinto de la clase prohibida, que no es nula. Para los de 𝒮 que no dividen k se prohíbe un residuo reducido de l. Los centrados mayores que Z no dividen kl. El primo 2 se controla con e. Los primos de ℰ cuestan a lo sumo ⌈n/p⌉ ≤ 2n/p cada uno, lo que da 2nτ. He comprobado (13) y (14) de C-23 con la desigualdad de Markov sobre la medida 1/j en los enteros con factores en 𝒢∩[2,K^{1/4}], con E log j ≤ (1/4)log K + O(1), y el caso de K acotado. También la identidad ∏_𝒮/∏_𝒢 = ∏_{P∩(2,Z]}/∏_{(2,Z]} ≫ V log Z. Además log K ≥ min(1, ξ/(A−1)) log(a/n). La cota superior por C-23 (3) en n^{1/100} es correcta. **El teorema (1) de C-28 queda demostrado bajo la hipótesis H1.**
* **Corolario de C-28.** Con P = (y,n] se tiene V ~ 1/u. Si se fija el centro en (n^s, n/y^λ], entonces τ = −log(1−λ/u) + O(1/L) ~ λ/u, que es ≤ cηV/4 para λ pequeño en función de (A,s,η). Así h ≍ n/u. **Correcto**, con la condición n^{1+η} ≤ a ≤ n^A heredada de la frase anterior (ver H3).
* **C-25.** Usa k impar ≤ L (k < y, sin primos forzados), a ≥ nL y una criba solo sobre (y, n^s] con F_1. Los ceros se sustituyen por prohibiciones ficticias no nulas, lo que solo cuenta un subconjunto. El principal es ≫ Σ_k (n/k)·r ≫ ntr. Al dividir por L quedan ≫ (n/L)(t/u) posiciones, todas de paridad opuesta a b. Los primos libres de (n/4, n/2] cubren a lo sumo 2 de esas posiciones, porque la separación es 2p > n/2, y los de (n/2, n] cubren a lo sumo 1. El coste es (1+o(1))n/L = o((n/L)(t/u)). **Correcto.** El verificador de C-25 (18 018 configuraciones y 67 704 nodos) reproduce el recibo.

## 6. Hallazgos

1. **[gap externo, no objeción] H1 · Timofeev de segunda mano.** Toda la cota inferior de ambas propuestas depende de (1.4) con los rangos de Timofeev tal como los transcribe Thorner, que es un preprint en arXiv (v6). Ni el autor ni yo hemos cotejado el original de Izv. 1987. Reparación: cotejar el teorema de Timofeev, incluida la forma del máximo en N, en y≤h y en el residuo. El troceado del §2 hace el argumento insensible a la variante «h = x^{1−δ}» frente a «h ≥ x^{1−δ}» (comprobado). Mientras no se coteje el original, el estado correcto es «condicionado a la cita de Timofeev en Thorner».
2. **[cosmético] H2 · Notación.** En C-25, j designa a la vez el residuo de (1) y el nivel de la recursión. En C-28, v designa el residuo en (2) y el extremo del prefijo en §3, y u es el parámetro auxiliar log L/log log L en §3 y el valor de Dickman en §4. Las dos elecciones son ≍ entre sí y ambas cumplen la hipótesis de C-19, de modo que no hay error. C_{A,s} en la cota superior es en realidad absoluta. A paquete/informe.md le falta la línea de autoría y fecha que sí tiene C-25.
3. **[redacción] H3 · Corolario de C-28 §1.** La frase «Para 𝒫 = (y,n] … se obtiene h ≍ n/u» debe leerse con n^{1+η} ≤ a ≤ n^A. Con a cercano a 2n, log(a/n)/L → 0 y la cota inferior no da n/u. El texto lo implica por contexto, pero conviene escribirlo.
4. **[cosmético] H4 · Citas fuera del manifiesto.** C-25 se apoya en C-14 para u ~ t/log t y en C-18 para el recuento por paridad en (n/4, n]. Ninguna de las dos notas está en el paquete. Ambos hechos son elementales y los he comprobado directamente: u log u ~ log L, y la separación 2p > n/2 da a lo sumo 2 aciertos de paridad fija. No afecta al dictamen.
5. **[redacción] H5 · Alcance del control finito de C-28.** «21 pares de parámetros» solo prueba B∈{1,A} y supone monotonía. El texto ya reconoce que las relaciones asintóticas no se verifican. Mi control recorre todas las franjas y confirma el presupuesto en la malla indicada. El comentario de C-25 sobre la «frontera» (H=T, t/u^2 → 0) es heurístico y no se presenta como teorema.

No he encontrado errores, contraejemplos ni pasos falsos.

## 7. Controles reproducidos

| Control | Resultado |
|---|---|
| `sha256sum -c SHA256SUMS` | 18/18 OK; digest del fichero c4121dac…6fb |
| `paquete/verificar.py` normal | CONTROL_OK, código 0 |
| `paquete/verificar.py --self-test` / `--sin-coste` / `--probabilidad` | VIOLATION, código 10 en los tres |
| `packet_gate.py run` (paquete, --timeout 10 --mem 2G) → `recibo_paquete.json` | PASS; script_sha256 `1f1f4c9f…b82` y stdout_sha256 `2213dbf1…029` **iguales al recibo congelado**; el fichero es idéntico byte a byte (`cf049298…ac`) |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | RESULT: PASS (0 errores, 0 avisos); constants no suministrado |
| `extaltura-verificar.py` normal / `--self-test` | CONTROL_OK código 0 / «VIOLATION: rama sin holgura 5/3 1/2 0» código 10 |
| `packet_gate.py run` (extaltura) → `recibo_extaltura.json` | PASS; script_sha256 `40ed5a41…745` y stdout_sha256 `5b1c7874…bd9` **iguales** a `extaltura-gate0_receipt.json` |
| `control_revisor.py` (propio) normal / `--plantado` | 126 539 franjas OK / VIOLATION código 10 |

No he ejecutado `packet_gate.py check` sobre extaltura, porque no tiene carpeta de paquete propia; su recibo se ha repetido con `run`.

## 8. Dictamen

* **C-25 (extaltura):** sin objeción, condicionado a H1. Para 1<A<12/7, 0<s<S(A) fijo y nL ≤ a ≤ n^A, con las clases de (n^s, n/4] centradas, se obtiene h ≫_{A,s} (n/L)(t/u).
* **C-28 (paquete):** sin objeción, condicionado a H1, con las correcciones de redacción H2 y H3. La cota (1) c·nV·log(a/n)/L − 2nτ ≤ h ≤ C·nV vale para todo P y todas las clases en 2n ≤ a ≤ n^A, 1<A<12/7 y 0<s<S(A).
* **Por separado (AGENTS.md):** (i) Auditoría del proyecto: las huellas y los recibos coinciden y no he modificado el paquete. (ii) lean_gate: no aplica, porque ninguna de las dos propuestas tiene Lean y no hay nada que declarar verificado en Lean. (iii) Revisión entre familias: esta revisión de la familia Anthropic no encuentra objeción en el digest c4121dac…6fb; «sin objeción» no significa «correcto». (iv) Problema original: Erdős 688 (i) y (ii) siguen abiertos; estos resultados no los resuelven ni dan una cota para ε_n.

**Lo que no he comprobado:** el artículo original de Timofeev; la prueba completa de C-19 §2 (no se usa: su distribución se sustituye por Timofeev); la constante concreta de C-19 (4) más allá de leer su argumento; un valor numérico de las constantes c_{A,s} y C_{A,s}; el texto de C-14 y C-18 (no están en el manifiesto); ninguna formalización en Lean.
