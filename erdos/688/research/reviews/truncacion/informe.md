# R114 · Revisión ciega de B-114 (truncación de pesos, brecha fraccionaria y familias sin cruces)

Revisor: worker Orca `orca_session_id:5671fcf6-2b55-4ea1-98bf-ed585f96b4b9` (tarea `task_5c9cb5244eaa`). Familia de modelos: Anthropic Claude (Opus 5.x). Fecha: 26 de diciembre de 2026. Tiempo: unos 20 minutos.

**Digest revisado:** `SHA256SUMS` = `56a932f6802d1a8319188b5a6ca8f3ef9521bd6c81478eedc116c7d8f92de354`. He comprobado con `sha256sum -c` los 12 ficheros del manifiesto: todos dan OK. No he modificado nada en `.jobs/revision_truncacion/`.

**Qué he leído:** `paquete/informe.md` completo, `paquete/verificar.py`, `paquete/gate0_receipt.json`, `enunciado.txt` y `documentacion.txt`. Del resto del manifiesto he leído `huecosaltos-informe.md` (el §3 se cita en B-114), `huecosaltos-alcance.md` y `revision-2350.md`. No he usado `688.md`, `688_estado.txt`, `688_map.tsv` ni `195-serial.log`. Fuera del paquete solo he leído la guía `.agents/skills/blind-review/SKILL.md`. No he leído Kanvas, el chat ni otras revisiones.

**Primer veredicto:** quedó registrado antes del análisis detallado en `primer_veredicto.md` (con la marca de tiempo que contiene). Decía: «Plausible, pendiente de verificar línea a línea.»

## 0. Controles mecánicos (auditoría del paquete)

| Control | Resultado |
|---|---|
| `sha256sum -c SHA256SUMS` y digest del manifiesto | OK, el digest coincide |
| `python3 -I verificar.py --self-test` | `VIOLATION: F con nu entera 14 13 …`, código 10, que es el resultado esperado |
| Mismo self-test con `python3 -I -O` | Idéntico, código 10. Los controles no dependen de `assert` |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`, `exit_code 0`, `CONTROL_OK 876 instancias, B-109 13 14 3 4 margen 1.0` |
| `stdout_sha256` del revisor frente al recibo congelado | `01c33cf7…5f77`, idénticos |
| `script_sha256` frente al recibo y al fichero | `d8fcd6a1…c5c2`, idénticos |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. No se suministró ningún `constants.json` |

Comprobaciones propias en `comprobaciones_revisor.py` (SHA-256 `f4ac5208…ec2b`). El script es independiente del paquete y usa los programas lineales y MILP de HiGHS en coma flotante, con tolerancia 1e-7:

- La identidad (1) se cumple en 400 instancias aleatorias con 8 ≤ n ≤ 40, alternando pasos primos y enteros de la mitad superior. En ellas I sale de un MILP directo sobre clases, F de un LP directo sobre clases, ν de un MILP de emparejamiento y W de un LP. 39 de esas instancias tienen brecha F−I > 0.
- El ejemplo de 81 da (I, F, ν, W) = (13, 14, 3, 4).
- 240 de los 876 casos con n ≤ 6 entran en la rama T < W con tope 1/4, así que el control de caja e inducido del paquete no es vacío.
- En unas 3000 instancias aleatorias con n ≤ 60 y topes 1/4, 1/3 y 1/5, la rama truncada se ejercita 5870 veces. En todas se cumplen la saturación (c_e < 1 ⇒ q_e = tope), la masa barata ≥ dW/2, la caja con L ≥ dW/(6K²), la condición de que todo cruce tiene tres índices distintos y precio < 1, el número de aristas inducidas ≤ L/tope y la ausencia de cruces tras el borrado.
- Salida: `CONTROL_OK`, código 0 (`repeticion.log`). El self-test con una mutación plantada da `VIOLATION: F81 …`, código 10 (`selftest.log`).

Todo esto son comprobaciones finitas que no sustituyen la prueba. Por ejemplo, ninguna usa el tope real κ(t), del orden de 10⁻⁸.

## 1. Enunciado (§1 y §5): qué afirma y si es vacuo

- **Definiciones.** I es el máximo de puntos de H cubiertos eligiendo una clase por primo de P. F es el máximo de Σ_x min(1, d_x) con masa exactamente uno por primo. La «fracción cubierta» de cada punto es min(1, d_x). Las definiciones son coherentes con su uso en el §2 y con el verificador, cuyo LP permite presupuesto sin gastar. Eso es equivalente, porque el sobrante no reduce ningún min(1, ·).
- **Qué afirma.** El resultado es condicional: si F − I ≥ εQ, existe una familia de r ≥ c(ε)Q triples sin soluciones cruzadas. No dice nada directamente sobre ε_n ni sobre las partes (i) y (ii) de Erdős 688, y el informe lo reconoce en el §5. El enunciado no es vacuo: el ejemplo de 81 tiene brecha 1 > 0. No he encontrado ningún argumento de que brechas de orden Q existan o no existan, y el informe tampoco lo afirma.
- **Constantes.** Del enunciado (3) se pasa al §1 con t = G/(2W) ≥ εQ/(4Q) = ε/4, usando W ≤ m ≤ 2Q. Después basta la monotonía: κ(t) es creciente, ⌈4/t⌉ ≤ ⌈16/ε⌉ y G ≥ εQ. Lo he comprobado. La restricción ε ≤ 2 es inocua, porque G ≤ m ≤ 2Q.
- **Disjunción entre las listas de puntos.** Si x + p = y con p > n/2 e y ≤ n, entonces x < n/2 < y. Es correcta.
- **Cota de primos.** Los primos de (n/2, n], salvo quizá ⌈n/2⌉ si n es impar, dividen a C(n, ⌊n/2⌋) ≤ 2ⁿ. De ahí m ≤ 1 + n log 2 / log(n/2) ≤ 1 + 2 log 2 · Q. Con Q ≥ e se obtiene m ≤ 2Q para n ≥ 4. Correcto.

**Conclusión del apartado:** el enunciado está bien formulado y su alcance se describe correctamente.

## 2. Identidad de las dos coberturas, I = min(h, m+ν) y F = min(h, m+W)

- **Hipergrafo.** Con p > n/2, cada clase contiene a lo sumo dos puntos de [1, n], separados por exactamente p y situados en mitades distintas. El hipergrafo tripartito es lineal, porque dos coordenadas determinan la tercera. Toda clase de cualquier primo puede «apuntar» a cualquier punto, la clase x mod p.
- **Fórmula de I.** La cota superior sale de asignar cada punto cubierto a un único primo. La inferior, de tomar un emparejamiento máximo y repartir los primos libres. Correcto.
- **Cota superior de F.** En cada punto se conserva la fracción min(1, 1/d_x) de cada aporte, lo que da créditos c_x, c_y ≤ μ(clase). El solapamiento de los subintervalos iniciales es min(c_x, c_y) =: w_e, y la clase aporta c_x + c_y ≤ μ + w_e. Así, w es un emparejamiento fraccionario: en cada punto, Σ w ≤ min(1, d_x) ≤ 1, y en cada primo, Σ w ≤ 1. Por tanto F ≤ m + W. Correcto.
- **Cota inferior de F.** Primero se pone la masa w_e en la clase de cada arista e, lo que da 2W créditos con cargas ≤ 1. Después se transporta min(m − W, h − 2W), lo que es posible porque el grafo de transporte es completo. Los impactos adicionales solo aumentan cargas, y min(1, ·) es monótono. Se usan m ≥ W y h ≥ 2W, ambos ciertos. Correcto.
- **Cotas de la brecha G.** La cota G ≤ min{W − ν, (h − m)₊, m, h/2} es correcta, y también las consecuencias que el informe extrae de ella.

**Conclusión del apartado:** sin objeción. El verificador y mi script confirman (1) en todos los casos probados.

## 3. Ronda de redondeo con recorte (§3): el paso que carga el peso

He comprobado cada desigualdad, con a = t/9, s = 1 − a ≥ 8/9 y t ≤ 1.

- **Activación auxiliar.** Su probabilidad está en [0, 1] porque Π(1 − a w_e) ≥ 1 − a d_v ≥ s. Con ella, cada vértice sobrevive con probabilidad exactamente s.
- **Aristas ganadoras.** Una arista activada e no recibe otra activación en ninguno de sus vértices con probabilidad Π_{v∈e} s/(1 − a w_e) ≥ s³ ≥ 1 − 3a. Aquí la linealidad hace que las aristas que pasan por vértices distintos de e sean distintas, y eso da la independencia. Las ganadoras de una ronda son disjuntas entre sí y con todo lo que sobrevive. Correcto.
- **Supervivencia conjunta.** Se tiene P(A sobrevive) = s^{|A|} / Π_e (1 − a w_e)^{|A∩e|−1}, que es ≥ s^{|A|}. Cada supresión de una copia repetida aumenta un producto que todavía contiene otra copia de (1 − x) en a lo sumo x. Por linealidad, el total se acota por a·C(|A|, 2)·η. Correcto.
- **Segundo momento.**
  - Fuera de la diagonal, e∖v y f∖v son disjuntos, y E[(Z_e − s²)(Z_f − s²)] ≤ E[Z_e Z_f] − s⁴ ≤ 6aη.
  - En la diagonal, como 1 − 2s² < 0, se obtiene ≤ s²(1 − s²) ≤ 2a.
  - Sumando, s⁻⁴(2aη d_v + 6aη d_v²) ≤ (9/8)⁴ · 8 aη d_v ≈ 12,8 aη d_v ≤ 14 aη d_v. Correcto.
- **Recorte.**
  - Si Y_v > 1, entonces d_v ≥ s² > 1/2, de donde (Y_v − 1)₊ ≤ 2d_v |Y_v − d_v|.
  - Por Cauchy–Schwarz, el exceso esperado es ≤ 2√14 · d_v · √(aη) ≤ 8 d_v √(aη).
  - La masa recortada es a lo sumo la suma de los excesos iniciales, porque los excesos solo decrecen.
  - Con Σ d_v = 3M se obtiene (2). Correcto.
- **Número de rondas y constantes.**
  - J es el mínimo con s^J ≤ t/3. De s^{J−1} > t/3 se sigue η_{J−1} < κ(3/t)² = a(t/72)², y entonces 24√(aη) ≤ at/3 = s − b.
  - El reescalado multiplica los pesos por s⁻² en cada ronda y el recorte no los aumenta, así que la cota η_i = κ s^{−2i} es determinista.
  - Se itera E[M_{i+1} | estado] ≥ b M_i y se suman las victorias con E[victorias] ≥ a(1 − 3a) M_i, que vale porque tras el recorte los grados son ≤ 1. Así se obtiene a(1 − 3a)T(1 − b^J)/(1 − b), con 1 − b = a(1 + t/3) y b^J ≤ s^J ≤ t/3.
  - El resultado es T(1 − t/3)²/(1 + t/3) ≥ (1 − t)T, porque (1 − t/3)² − (1 − t)(1 + t/3) = 4t²/9 ≥ 0.
  - El paquete comprueba la condición «tope» exactamente en la forma 24²aκ ≤ (at/3)²(t/3)², que es lo que se necesita.

**Conclusión del apartado:** el lema de redondeo es correcto tal como está enunciado, para hipergrafos lineales 3-uniformes finitos cualesquiera, sin hipótesis de tamaño ni de grados mínimos.

## 4. Dualidad de la truncación, precios y extracción (§4)

- **Defecto relativo.** De d = (W − T)/W ≥ t se tiene T − ν ≤ tT ≤ tW = G/2 y W − T ≥ G − G/2. Correcto, con t ≤ 1/2.
- **Dual y precios.** El dual de max Σw sujeto a Σ_{e∋v} w_e ≤ 1 y 0 ≤ w ≤ κ es min Σu + κΣz sujeto a c_e + z_e ≥ 1, con «precio» c_e = Σ_{v∈e} u_v. La identidad de holgura complementaria es exacta: al desarrollarla queda Σu + κΣz − Σq = 0. Por tanto, c_e < 1 ⇒ z_e > 0 ⇒ q_e = κ, y en cada vértice hay ≤ 1/κ aristas con precio < 1. Correcto. Es el control local decisivo, y lo he comprobado numéricamente en las 5870 ejecuciones.
- **Masa barata.** Σ w_e c_e = Σ_v u_v deg_w(v) ≤ Σu ≤ T. Las aristas baratas, con c_e < 1 − d/2, tienen masa X que cumple dW ≤ X + (W − X)d/2, de donde X ≥ dW/2. Correcto.
- **Cajas.** En una arista barata, cada u < 1, así que ⌊Ku⌋ ∈ {0, …, K − 1} y hay a lo sumo K² cajas. Véase el hallazgo C1. Además L ≥ dW/(6K²), porque los 3L vértices de un emparejamiento maximal cubren la caja y soportan masa ≤ 1 cada uno. Correcto.
- **Familia inducida.** Es el hipergrafo inducido por los 3L vértices del emparejamiento maximal de la caja elegida. Toda arista inducida tiene la forma (x_i, p_j, y_k), y en ella u_{x_i} + u_{p_j} + u_{y_k} < c_{e_k} + 2/K < 1 − d/2 + d/2 = 1. Véase el hallazgo C2. Por tanto todas las inducidas tienen q = κ. Contando en las x_i salen ≤ L/κ aristas inducidas. Que dos índices iguales fuercen el tercero se sigue de la linealidad y de que las listas son inyectivas. Correcto.
- **Extracción aleatoria.** Con ρ = √(κ/3), la esperanza es ≥ ρL − ρ³L/κ = (2/3)ρL, y el borrado elimina todos los cruces supervivientes. De ahí sale (3), con dW ≥ G/2 y K ≤ ⌈4/t⌉. Correcto.
- **Observaciones finales del §4 y §5.** La variante con G = W − ν es correcta. También lo es la observación de que, restringidos a las listas, W = ν = r, de modo que la familia no certifica brecha.

**Conclusión del apartado:** sin objeción de fondo.

## 5. Escala y alcance (§5 y §6)

- Las afirmaciones de alcance son exactas. Hasta (3) solo se usan la linealidad, el tamaño tres y la longitud de las clases. La primalidad solo entra en m ≤ 2Q. No se resuelve Erdős 688. La implicación «cota uniforme o(Q) para familias sin cruces ⇒ F − I = o(Q) uniformemente» es el contrapositivo correcto del §1.
- **Exploración descartada.** Probé si con pasos enteros existen familias sin cruces de tamaño ≫ Q mediante conjuntos sin progresiones de tres términos, con x = a, p = a + C, y = 2a + C. La construcción funciona, pero la densidad de Behrend, e^{−c√log N}, es o(1/log N), así que solo da o(Q). No es una objeción.
- El §6 describe fielmente lo que hace el verificador. Una matización: el verificador elige la caja con el emparejamiento greedy más largo, no la de mayor masa. Así comprueba una consecuencia más débil de la cota de L, lo cual es válido.

## Hallazgos

1. **[cosmético] §4, cajas (C1).** La cuenta de a lo sumo K² cajas usa implícitamente que u_v < 1 en los vértices de aristas baratas, pues de lo contrario ⌊Ku⌋ podría valer K. **Reparación:** añadir «como c_e < 1 y u ≥ 0, cada u_v < 1». Comprobado: sí, basta.
2. **[cosmético] §4, cadena de precios inducidos (C2).** En la cadena «< c_{e_k} + 2/K ≤ 1», el último paso necesita c_{e_k} < 1 − d/2 (arista barata) y 2/K ≤ d/2. La desigualdad c_{e_k} + 2/K ≤ 1 no es cierta como cota aislada, aunque sí lo es en el contexto. **Reparación:** escribir «< 1 − d/2 + 2/K ≤ 1». Comprobado: sí.
3. **[cosmético] §3, aristas ganadoras.** «Por independencia de las demás» debería decir explícitamente que la linealidad hace disjuntos los conjuntos de aristas incidentes en los tres vértices, lo que da el factor ≥ s³ ≥ 1 − 3a. Sin reparación necesaria.
4. **[redacción, alcance] §1.** La constante es extremadamente pequeña: con ε = 1, r ≳ 6·10⁻⁹ Q. Es correcta, pero conviene no presentarla como cuantitativamente útil. Sin reparación necesaria.

No he encontrado ningún hueco, error ni contraejemplo.

## Veredicto final

**Sin objeción** sobre el digest `56a932f6802d1a8319188b5a6ca8f3ef9521bd6c81478eedc116c7d8f92de354`. Solo hay los cuatro comentarios cosméticos o de redacción anteriores, que no afectan a la validez. «Sin objeción» no equivale a «correcto»: es una revisión en prosa de una sola familia de modelos.

Separación pedida:

- **Auditoría del proyecto o paquete:** hashes OK. Gate 0 reproducido con el mismo `stdout_sha256` y el mismo hash del script. `check --strict-warnings` PASS. Self-test con código 10 en el modo normal y con `-O`.
- **lean_gate:** no aplica y no se ejecutó. B-114 no tiene formalización en Lean y nada de lo dicho aquí está verificado en Lean.
- **Revisión entre familias:** esta es una revisión de la familia Claude. La familia del autor no consta en el paquete, aunque el informe hermano de B-109 lo firma Codex. La convergencia requiere al menos otra familia independiente sobre el mismo digest.
- **Estado del problema original:** Erdős 688 (i) y (ii) siguen abiertos. B-114 es una reducción condicional que traslada la brecha fraccionaria y entera de la capa superior a la exclusión de familias grandes sin cruces, y esa exclusión queda abierta.

## Qué no he comprobado

- No he formalizado nada en Lean.
- No he comprobado numéricamente la ronda del §3 en hipergrafos grandes ni con el tope real κ(t). Mi revisión del §3 es algebraica, y los controles del paquete y los míos solo usan topes de 1/5 a 1/3.
- No he comprobado si las brechas F − I de orden Q pueden darse en los conjuntos H que realmente quedan tras las clases inferiores.
- No he juzgado la existencia ni la imposibilidad de familias grandes sin cruces con pasos primos.
- No he leído con detalle los ficheros del manifiesto ajenos al argumento: `688.md`, `688_estado.txt`, `688_map.tsv` y `195-serial.log`.

## Ficheros de esta revisión

| Fichero | Contenido |
|---|---|
| `primer_veredicto.md` | Veredicto previo, SHA-256 `7ce51525…24e6` |
| `recibo_revisor.json` | Recibo de `packet_gate run`, SHA-256 `22e1a2fd…07c` |
| `comprobaciones_revisor.py` | Script del revisor, SHA-256 `f4ac5208…ec2b` |
| `repeticion.log` | Salida normal del script (`f14c4b8d…f4df`) |
| `selftest.log` | Salida del self-test (`8adee1c9…5729`) |
