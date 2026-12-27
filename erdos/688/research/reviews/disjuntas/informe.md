# Revisión ciega R105 · B-105 «Dos retornos por parejas disjuntas»

Revisor: worker Orca `9ea646e8` (task_bb49bff49d8c), familia Claude (Opus). Fecha: 2026-12-26, de 04:43 a 04:58 UTC aproximadamente.

**Digest revisado:** SHA-256 de `SHA256SUMS` = `c1a5408300308d1e81b7c8a59439dd822586874c0fafc45cb691322ce3ab64f6` (verificado). `sha256sum -c SHA256SUMS` da OK en los nueve ficheros. Los relevantes son estos:
- `paquete/informe.md` 05e442f7ac4b0e5f29ca3ee7125cfedc90ff5c737e6c7f50cff5321e4fe06c6a
- `paquete/verificar.py` 125f9119881171396409fc9e5d05742a215a862414c66fe3dd93a3b0370aaecf
- `paquete/gate0_receipt.json` b8194fde6cb7f6e22fda579281a38bc4a4e6398d700a20ea77a9cae7647531d6

**Lecturas:** solo el paquete congelado, los ficheros de su manifiesto (`enunciado.txt`, `688.md`, `revision-2350.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log`) y la guía `.agents/skills/blind-review/SKILL.md`. No he leído Kanvas, el chat compartido, el historial del ítem ni otras revisiones. Los cuatro ficheros de contexto solo me sirvieron de fondo. Ninguno interviene en la matemática de B-105.

**Primer veredicto** (escrito a las 04:46 UTC en `veredicto_inicial.md`, antes del análisis detallado): es una afirmación auxiliar que no resuelve (i) ni (ii). El paso que soporta el peso es la combinación (2)–(3)–(4) de §§2–3, y había que vigilar la normalización 1/(AK) y la aritmética de exponentes.

## Separación exigida

| Aspecto | Resultado |
|---|---|
| Auditoría del proyecto | No realizada por mí (fuera del encargo). |
| Gate 0 / packet_gate | PASS reproducido (detalles abajo). |
| lean_gate | No aplica: el paquete no contiene Lean y yo no he ejecutado lean_gate. |
| Revisión entre familias | Esta revisión es de la familia Claude. Su valor entre familias depende de la familia del autor, que desconozco. |
| Problema original | Las partes (i) y (ii) de Erdős 688 siguen abiertas. B-105 no lo pretende y no lo hace. |

## Controles ejecutados

1. `python3 -I -B verificar.py --self-test`: código 10 con `VIOLATION: persistencia falsa 400 77 543 220 (17, 19) (11, 13)`. Con `-O`, idéntico (las comprobaciones no usan `assert`).
2. `python3 -I -B verificar.py`: código 0, `CONTROL_OK 21 3256 2004`. Con `-O`, stdout_sha256 = a5c32d3a…9c9f.
3. `packet_gate.py run --script <ruta absoluta>/verificar.py --out research/reviews/disjuntas/recibo_revisor.json --timeout 10 --mem 2G`: `RESULT: PASS`. Coinciden con el recibo congelado stdout_sha256 `a5c32d3ae528f2ef90e0a57d2c47baa5cb8705c11e2c770d4e39c73a9b399c9f` y script_sha256 `125f9119…aecf`. El SHA-256 de mi recibo es c5cee6d4…474f.
4. `packet_gate.py check --packet-dir paquete --strict-warnings`: `RESULT: PASS (0 error(s), 0 warning(s))`. Las constantes se omiten porque no se suministraron.
5. Control propio independiente: `control_revisor.py` (SHA-256 dcaab0b1…a9d), con aritmética exacta y clases semialeatorias de semilla fija. Cubre 21 configuraciones: P=10 con n∈{700,850,999} y P=22 con n∈{3000,6000,10000}. Comprueba S_x∩S_y=e exactamente, la pérdida de las cuatro etiquetas en v, la desigualdad de intervalo de §3 con M_m calculado exactamente como recorrido del paseo, la criba (4) y doce casos aleatorios de (2). Resultado: 2145 ramas, 0 violaciones, `REVISOR_OK 2145`, código 0. Su mutación `--self-test` falla como debe (`AssertionError: mutación detectada`).

## Enunciado (comprobado antes de atacar la prueba)

La afirmación tiene tres partes:
- **(1)**, incondicional y uniforme en f: el error de equidistribución del cuarto vértice v=z+y−x frente a la media en J_h, medido en norma dentro de la esperanza sobre (e,x,y,b) y restringido a raíces con D(x)≥T, es ≤ n^{−13/3000+o(1)}F.
- **Consecuencias bajo W≤n^{0.9475}**: tres vértices son altos casi siempre, Pr(cuatro altos) ≪ n^{−0.05458+o(1)}, versión por colores n^{−1/750} y versión equilibrada.
- **Separación**: hay un sistema abstracto con los mismos recuentos de pares y simples, unicidad triple, reparto local para módulos ≤n^{0.262}, W≪n^{0.9465}/log²n y probabilidad de cuatro altos separada de cero.

El enunciado no es vacío: (1) es no trivial porque el término principal no depende de la rama, y la separación muestra que (1) no se sigue de los datos combinatorios enumerados. No se afirma una mejora del exponente de W ni nada sobre ε_n. **El alcance declarado es correcto.**

## Conclusiones por sección

**§1 Experimento.**
- *Ley de muestreo.* P(e,x)=1/A, P(y|e,x)=1/(|X_e|−1), P(b|e,x)=1/C(D(x)−2,2) y z uniforme en X_b∖{x}. Los descartes con D<4 hacen que la medida sea subprobabilidad, lo que es inocuo para cotas superiores.
- *Retornos.* Como P³>n, S_x∩S_y=e exactamente.
- *Pérdida en v.* v−y=z−x≡0 (mod m_b), y y no acierta b, así que v tampoco. Del mismo modo, v−z=h≡0 (mod m_e) y z no acierta e. Lo he comprobado y es correcto.
- *Estimación elemental de primos.* Con binom(2j,j)≥4^j/(2j+1), los primos ≤2j/3 aportan como mucho θ(2j/3) y las potencias superiores O(√j log j). Da θ(2j)−θ(j) ≥ (2j/3)log2 − O(√j log j). Correcto. Así |S|≍P/log n y A≍n/log²n.

**§2 Multiplicidad del primer salto.**
- *Pesos del sexto momento.* Para b fijo, j=m_e determina e (factorización única) y hay a lo sumo una x (unicidad triple). Σa = #{x∈X_b: D≥T} ≤ |X_b| ≪ K y max a ≪ T^{−2}. Hay a lo sumo cuatro j por residuo, en realidad tres porque j<4P²<4m. Como K<P, los t∈[1,K] son unidades distintas módulo m.
- *Dominación.* La masa de residuos de h está dominada por R(c)+R(−c), con los signos de t separados.
- *Cota (2).* Parseval en (Z/m)^*, después Hölder (3/2,3) y |â|≤Σa. La he rehecho y da exactamente (ΣR²)³ ≤ (Σa²)²(Σa)²Σ(U*U*U)².
- *Cota (3).* Por τ₃(N)=n^{o(1)}, max U₃ ≤ n^{o(1)}(1+K³/m) y ΣU₃=K³, de donde se sigue (3). Correcto.
- *Pesos adversos.* La afirmación sobre pesos adversos dominados es correcta porque la dominación ocurre antes de la convolución.

**§3 Criba y combinación.**
- *Cotas uniformes de la criba (4).* La identidad Σ_c‖mΣ_class−Σ_I‖²=mΣ_{i'≠0}‖B(i'/m)‖² es correcta. La separación es 1/(16P⁴) para denominador compuesto (aparición única) y 1/(4P²) para denominador primo (≤2P apariciones). La desigualdad de Gallagher se usa con constante 2 en lugar de 1, que es más débil y válido. El 13n sale de 2·2πn con índices i≤n. La descomposición diádica tiene a lo sumo 2 bloques por nivel, con un coste de Cauchy de 2d y d copias de Σ‖f‖². La constante final coincide con (4).
- *Combinación.* El conjunto trasladado es exactamente la clase de y en J_h menos y. La partición alrededor de y da 2M+‖f(y)‖, que es correcto: el término ‖f(y)‖/(ml) no es ‖f(y)‖/l, porque Σ_J f incluye f(y) una sola vez. Además |n−ml|≤2m da 2F/l, y ‖f(y)‖≤M/(m−1) por el intervalo unitario.
- *Normalización.* Es (1/A)·(1/K)·(1/n), con la traslación c↦c+x_b biyectiva.
- *Exponentes.* Rehechos a mano: 0.738+(1.834−0.192+0.048)/3 = 1.30133 y 6·0.369−1 = 1.214. La semisuma 1.257667 menos 1.262 da −0.0043333 = −13/3000 exactamente. **(1) es correcta.**

**§4 Consecuencias.**
- *Pérdida al recortar raíces bajas.* Para 4≤D<T, C(D,2) ≤ (T/2)(D−1), así que el coste es ≤ TW/(2A) = n^{−0.0045+o(1)}.
- *Simetrías.* (x,y) es intercambiable bajo P(e,x,y)=1/(A(|X_e|−1)), y (e,b) es un par ordenado uniforme de parejas disjuntas dada x, así que z tiene la misma ley que y.
- *Media 2/3.* Σ2j(L−j)/(L(L−1)) = (L+1)/3 para todo L, sin dependencia de la paridad.
- *Cuatro altos.* |H|/n ≤ n^{−0.1005}, y con (1) para 1_H se obtiene n^{−0.1005}+n^{−0.004333−0.05025} ≍ n^{−0.054583}. Correcto.
- *Colores.* n^{0.003}·n^{−13/3000} = n^{−1/750}. El cambio de ley de b con densidad ≤B cuesta un factor B porque el integrando es no negativo. Es correcto y su limitación está bien declarada.
- *Equilibrio.* Σ_{D≥2}Σ_j(D_j−λ_jD)² ≤ 4W+O(P²) se sigue de ‖u_p‖²≤2, de Σu_p/p=0 y de C_pq=n/(pq)+O(1). La probabilidad de desequilibrio es O(n^{0.04}(W+P²)/A) = n^{−0.0125}. Los pesos λ_j≥1/(3r) valen para ambas particiones por índices porque r²=o(|S|).
- *F para f=G.* F² ≤ n^{−1}ΣD² ≪ 1/log n, ya que ΣD² = ΣA_p+2A.

**§5 Construcción abstracta.**
- *Interpolación.* Q∈(N/k,2N/k] existe por la estimación de §1, y los grupos caben en F_Q. Dos etiquetas de grupos distintos comparten exactamente B polinomios a a fijo, y tres etiquetas determinan un único polinomio de grado ≤2, lo que da unicidad triple.
- *Cotas probabilísticas.* Cada polinomio acierta en ≥k/4 grupos y, tras el recorte, quedan ≥k/16 etiquetas por bloque (Chernoff con unión sobre n^{0.893} polinomios). La desviación de los pares es < Kn^{−0.06}/10 con exponente Kn^{−0.12}/400 ≫ log n.
- *Completado.* La deuda es O(KN²/k)+O(KN²n^{−0.06}), y las incidencias de p son ≪ n/(p log n) < A_p.
- *Exceso.* W ≪ Mk+KN²/k ≍ n^{0.9465}/log²n. Los exponentes se reproducen: 2(0.3155)+0.262 = 0.893, B<Q y k>T.
- *Posiciones.* R primo de tamaño n^{0.30}, con d≤n^{0.262}<R invertible, J≍n^{0.193}/log²n→∞, J=o(R) y R≪L. Las dos etapas hipergeométricas usan la acotación de la función generadora para muestreo sin reemplazo (desigualdad de Maclaurin/Hoeffding, que es correcta). Con t=1/(4 log n) se obtiene 2exp(−μ₀/(8log²n)), y μ₀≫log⁴n cubre una unión polinómica.
- *Persistencia en el modelo.* El sorteo depende solo de las incidencias, y la inyección en U es independiente. Las tres posiciones forman una muestra ordenada de U. La región [0.4n,0.6n]×[0.4J,0.6J] tiene densidad ≈0.04 en U, y en ella v=y+z−x∈U sin vuelta de residuo. El sitio nuevo está ocupado por un bloque polinómico con probabilidad (M−3)/(|U|−3)→1/2. Los bloques desequilibrados son O(n^{0.8795}/log²n) = o(M). El promedio sobre la inyección junto con la probabilidad o(1) de fallo local da una realización con ambas propiedades. **Correcto.**

**§6 Verificador.** Reproducido (ver arriba). El control negativo invierte una propiedad ya demostrada (la pérdida de e en v). Demuestra que el camino de comprobación se ejecuta, pero no planta fallos en (2), (4) ni en la cota de intervalo. Mi control complementa esa carencia con clases semialeatorias.

## Hallazgos

1. **[wording] §5, persistencia en el cuarto vértice.** En el sistema real v pierde deterministamente las cuatro etiquetas de e∪b. En el modelo, el bloque de v es un bloque polinómico uniforme y puede contener alguna etiqueta de e∪b. La separación compara «alto (y equilibrado)», no el perfil completo del cuarto vértice real.
   - *Reparación:* añadir la condición «el bloque de v es disjunto de e∪b».
   - *Comprobado:* la fracción de bloques polinómicos que contienen una etiqueta dada es ≈ (BQ·P/p)/(BQ²) ≤ 1/Q, luego la condición cuesta ≤ 4/Q+o(1) = o(1). La separación sobrevive.
2. **[cosmetic] §2.** «A lo sumo cuatro j por residuo»: en realidad son tres, porque j<4P²<4m con m>P². No afecta a nada.
3. **[cosmetic] §3.** En la desigualdad de Gallagher bastaría 1·∫‖B‖‖B'‖. La constante 13n presupone índices i≤n sin centrar (4π<13). Es válido tal como está.
4. **[cosmetic] Notación.** «B» designa a la vez el polinomio trigonométrico de §3, la cota de densidad de §4 y el número de coeficientes principales de §5. Conviene renombrarla.
5. **[wording] §6.** El autocontrol negativo es débil, porque solo invierte una propiedad demostrada. *Sugerencia:* plantar fallos en (2) y (4), por ejemplo dividiendo su constante, y usar clases no centradas. *Comprobado:* mi control con clases semialeatorias no halla violaciones.

He comprobado expresamente los casos de paridad y signo:
- signos t>0 y t<0 de h;
- c≡−c imposible para unidades porque m es impar;
- v=x cuando y+z=2x en el modelo, contado como alto;
- la fórmula de distancia media, válida para todo L;
- el relleno diádico hasta una potencia de dos.

Ninguno abre una grieta. He revisado el rango de exponentes P³>n, K<P, K³>P², T<k/16, d<R≪L y 1−t−w > 13/3000 > 1/1000+0.003. Todos se cumplen con margen positivo, aunque estrecho: 0.0045 frente a 0.00433.

## Veredicto final

**Sin objeción** al contenido matemático de B-105 en el digest c1a54083…64f6, con las observaciones de redacción y cosméticas anteriores. Ninguna afecta a (1), a las consecuencias de §4 ni a la separación de §5. «Sin objeción» no significa «correcto»: es una revisión de prosa, sin Lean.

## Qué no he comprobado

- Ningún enunciado en Lean y ningún lean_gate, porque el paquete no los contiene.
- La desigualdad de Maclaurin para muestreo sin reemplazo y la de Gallagher las acepto como estándar. La prueba por suavizado del paquete solo la he revisado en su esquema.
- La validez de las cotas asintóticas no es comprobable numéricamente. Mis pruebas finitas solo cubren desigualdades exactas a escala pequeña.
- El contenido de los ficheros de contexto (mapa, estado, registro de Lean, antecedentes) más allá de su papel de fondo.
- La familia del autor, para valorar la independencia entre familias.
