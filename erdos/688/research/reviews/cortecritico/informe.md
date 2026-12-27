# Revisión ciega independiente · R110 · B-110 (umbral de cobertura aleatoria por una clase de cada primo grande)

Revisor: worker Orca `orca_session_id:3d7a7675-dbb0-4c67-8073-014f458de704`, familia Claude (Opus). Fecha: 2026-12-26. Tiempo: unos 40 minutos.

**Digest revisado:** `SHA256SUMS` = `d448ea4a0677f414eb0a1497ba7777951606232d09854058b643116f6e841686` (coincide con el indicado). `sha256sum -c SHA256SUMS`: los 10 ficheros dan OK. `paquete/informe.md` tiene el hash `6f5779fd…0176e1` y `paquete/verificar.py` el hash `b1303337…6e9eb6e`.

**Ficheros leídos:** la guía `.agents/skills/blind-review/SKILL.md` y, del paquete congelado y su manifiesto, `enunciado.txt`, `documentacion.txt`, `paquete/informe.md` (entero), `paquete/verificar.py`, `paquete/gate0_receipt.json`, `688.md`, `688_estado.txt`, `688_map.tsv` (solo las filas de las rutas `azar` y `capa`), `195-serial.log` y `revision-2350.md`. No he leído nada de Kanvas, del chat compartido ni de otras investigaciones.

**Primer veredicto** (2026-12-26T06:31Z, antes de leer el resto del manifiesto y de ejecutar nada; está en `primer_veredicto.md`): sin objeciones matemáticas, solo observaciones de redacción.

---

## A. Auditoría del paquete y Gate 0

| Comprobación | Resultado |
|---|---|
| `sha256sum -c SHA256SUMS` | 10/10 OK |
| `python3 -I verificar.py` | `CONTROL_OK 3125 24 32`, código de salida 0 |
| `python3 -I verificar.py --self-test` | `VIOLATION: grado condicionado 3/10`, código 10. El fallo sembrado se detecta. |
| `python3 -I verificar.py --auxiliar` | `VIOLATION: producto [0]`, código 10. Sin las marcas auxiliares falla la identidad de producto. |
| `python3 -O -I verificar.py` | igual que sin `-O`. El script usa `exigir`/`SystemExit`, no `assert`. |
| `packet_gate.py run --script …/paquete/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS` |
| `stdout_sha256` de mi recibo frente al congelado | ambos `3456615040fa64ca454a04b54b771f6d29ccef6db6e2a6fb2fd1913f165937b5`: coinciden |
| `script_sha256` de mi recibo frente al congelado frente al disco | los tres `b13033378a0ae040c1630ccacd79ec71f6ba779a00a1789fa224fa1b92d9eb6e`: coinciden |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`. `constants.json` no se aporta, así que esa parte se omite. |

**Alcance del control finito.** Comprueba con aritmética exacta tres cosas:

1. El muestreo sistemático (§4.3) en {0..4}^5 con 4 desplazamientos.
2. La reducción de §4 y las esperanzas de grado tras la restricción (§5), en un juguete con X={1..7}, P=(3,5,7) y r=3/10.
3. Las desigualdades de una ronda de §6 en un hipergrafo de 5 vértices.

No toca §2, §3 ni las asintóticas de §4–§6. El informe lo dice explícitamente en §7.

**Control adicional del revisor.** Lo hice en `estres_ronda.py` (SHA-256 `115ed2ad…333c1c`). Recorre 300 hipergrafos aleatorios con α ∈ {1/2, 1/7, 1/50}, es decir, 900 casos exactos, y comprueba tres desigualdades:

* 0 ≤ P(A sobrevive) − s^{|A|} ≤ α Σ_f w_f (|A∩f|−1)_+ ≤ α Σ_f w_f C(|A∩f|,2);
* la pérdida está acotada por α(1−d_v)+Kα²;
* E Y_v ≥ d_v.

Resultado: `ESTRES_OK`.

## B. El enunciado (comprobado antes de atacar la prueba)

* **Qué dice.** H ⊂ [1,n] es aleatorio, con densidad r=(log T+c)/L, T=L/ℓ. Se usa una clase por primo con dn/T<p≤n, que es el corte d·n·log log n/log n de la fila UT del mapa. Por encima de b(d) no hay siquiera cobertura fraccionaria; por debajo hay cobertura entera, en ambos casos con alta probabilidad. La igualdad c=b(d) queda excluida, d es fijo y positivo, y b(0) se entiende como límite iterado. La definición de capacidad (masa unidad por primo y masa ≥1 en cada punto de H) es la natural y está bien planteada.
* **No es vacuo.** b(d) es finito por (1). Para d≥1 la fórmula b(d)=C−log d es la definición con m=0. La cota inferior C+1−d se obtiene tomando m=dq dx, que cumple m≤dq dx/q y m_q≤dq. La cota superior C−log d sale de W_w≤1. La cota superior γ+1−d sale de la masa total, con ∫_{1/N}^1⌈1/t⌉dt=H_N−1/N. Rehíce las tres cuentas.
* **Alcance.** Es un teorema sobre subconjuntos aleatorios. No dice nada de ε_n ni de las partes (i) y (ii) del problema 688. El propio informe lo advierte en §1 y §7: los huecos de 688 no son aleatorios, y una clase ya elegida para un primo cercano a n^{1/e} no corta el conjunto de huecos. He comprobado la observación de §7: (1−r)^{n^{1−1/e}} es superpolinómicamente pequeño. No hay sobreafirmación.

## C. Conclusiones por sección

**§2 · Dualidad y paso al límite.** Correcto.

* *Compacidad.* Hay finitos valores de k (k≤1+1/η). La aplicación λ↦D_λ es débilmente continua porque (t,k,x)↦Σ_{j<k}φ(x+jt) es continua.
* *Dualidad débil.* Con F=q·dm/(dq dx) se tiene 0≤F≤1 y ∫F dx≤q, de donde se obtiene la desigualdad.
* *Dualidad fuerte.* Se separa un compacto convexo de un cerrado convexo en (M[0,1], débil*). El funcional resulta no negativo porque el ínfimo sobre ν≥0 es finito, y es no nulo, así que puede normalizarse. La selección medible es correcta: lista numerable densa con tolerancia, y relleno por nivel para W.
* *Intercambio de ínfimo y límite en (3).* Verifiqué cada cota:
  * ‖w‖_∞ ≤ 2(γ+1+η+log 2) < 8;
  * w_h vive en [0,1], tiene masa 1, es continua, se anula en 0 y en 1, y su variación es ≤ 2/h;
  * M_{w_h}(t) ≤ a^{-1}M_w(t/a) para t≤a, por consecutividad con paso t/a≤1;
  * para t>a quedan como mucho dos puntos x<h y x+t>a, y sus pesos suman ≤ (8/(ah))(1−t) ≤ 8/a, así que la cota 8/a es correcta aunque haya dos términos;
  * el tramo (0,aη) aporta ≤ 2η/h;
  * cambiando de variable en (aη,a] se recupera ∫_η^1(M_w−1/t);
  * W_{w_h}(q) ≤ W_w(min(1,q/a)) por convexidad de W en w y cambio de variable.
* *Monotonía.* Las fases uniformes dan que B_η+log η crece cuando η baja, y C ∈ [0,γ].

**§3 · Imposibilidad (máximo por clase).** Correcto.

* La suma ponderada de H tiene varianza normalizada O(ℓ/Q).
* La cota M_w(t) ≤ 1/t+Var(w̃) controla el tramo p≤ηn con O_w(η).
* La suma parcial da L log(L/(L−log(T/D))) = log(T/D)+O((log T)²/L).
* Para el tramo de transición, 2^{⌈T/d⌉} r^{(1+ε)T} = n^{−1−ε+o(1)}, con 2^{T/d}=n^{O(1/(dℓ))} y T log(1/r)=L(1−log ℓ/ℓ+o(1/ℓ)). De hecho, la unión sobre todos los primos ya da que con alta probabilidad no hay ninguno excepcional; el informe solo usa «casi todos».
* La cota por celdas (T/q)W_w(min(1,(1+ε)q))+O_w(1) es correcta: el error es (Var(w)+‖w‖_∞) por clase, multiplicado por O(Q/T) primos, es decir o(Q).
* La desigualdad dual requiere w≥0, y lo es.

**§4 · Construcción de cargas.** Correcto, con la salvedad de redacción del hallazgo 1.

* *Reducción a carga exacta r.* El aclarado independiente da carga exactamente r, solo reduce tamaños y masas, y eliminar los subconjuntos vacíos no cambia nada.
* *§4.1.* (6) se sigue de convolucionar D_λ+m_x ≥ B dx con K_h en [h,1−h]. F_h conserva 0≤F_h≤1 y ∫F_h ≤ q.
* *§4.2.* El número de primos en (ηn,n] es (1−η)Q y cada parte mide (1+o(1))/Q, así que ν_n→D_λ. La carga es (n/S)(ν_n*K_h)(i/n) con S=Σ_a K_h(a/n)=n(1+o(1)).
  * La masa por clase es O_h(1/n): para x fijo, traslaciones distintas con |a|<hn dan residuos distintos porque 2hn<ηn<p, y los sucesos {⌊nx⌋≡c−a} son disjuntos.
  * En los bordes, (1−η)ρ/(2h)=B.
* *§4.3.* ∫G_p ≤ (1−3ε)(q_p+o(1)), así que el tamaño esperado es ≤ (1−3ε)T(1+o(1))+O_h(1) < R. El muestreo sistemático da marginales exactas y como mucho ⌈λ⌉≤R puntos. La carga es (1−3ε)∫_d^1F_h dq/q+o(1) uniformemente, porque q≥d y |q−q_p|=o(1). La masa por clase es ≤ T/(dn).
* *§4.4.* La pérdida por truncar a R es ≤ log(T/R)+o(1). El aporte de clases completas es L·Σ1/p = log T+log η−log D+O((log T)²/L). La reserva cuesta O_h(β) porque cada primo >ηn da a cada punto como mucho O_h(1/n). El balance contra (5) cierra: c+6τ−τ−τ−τ = c+3τ.

**§5 · Restricción a H (estimación de grados).** Correcto.

* *Esperanzas.* El grado de un primo tiene esperanza ≤ 1. El de un punto, condicionado a su presencia, tiene esperanza exactamente 1.
* *Independencia.* Para un primo se agrupa por clases disjuntas. Para un punto se agrupa por primos, porque pp' > (dn/T)² > n.
* *Cota (7).* r^{−R} ≤ n^{1−ε}, así que cada sumando y cada codegrado es ≤ n^{−ε+o(1)}, de forma determinista.
* *Bernstein.* Con t=n^{−ε/5}, t²/M = n^{3ε/5−o(1)}, lo que basta para la unión sobre 2n vértices. Tras dividir por 1+t, los grados de los puntos quedan ≥ 1−2t.

**§6 · Redondeo con rango creciente y déficits.** Correcto.

* *Probabilidades por ronda.* La marca auxiliar es admisible porque ∏(1−αw_e) ≥ 1−αd_v ≥ s, y la supervivencia es exactamente s. Para (8): condicionado a que e se active, cada vértice de e tiene otra causa de borrado con probabilidad 1−s/(1−αw_e) ≤ α.
* *Fórmula de supervivencia.* La fórmula exacta P(A)=s^{|A|}∏_f(1−αw_f)^{−(m_f−1)} da 0 ≤ P(A)−s^{|A|} ≤ αΣw_f(m_f−1) ≤ αC(|A|,2)Δ_*. La cota con C(m,2) del informe es válida, aunque algo más débil.
* *Varianza.* Var Y_v ≪ KΔ_*+αK²Δ_* ≪ K²Δ_*. Los términos con |e|=1 no aparecen, porque toda arista tiene un primo y al menos un punto.
* *Recorte.* Cada unidad recortada aumenta el déficit de como mucho K vértices, más la desviación propia; de ahí el factor (K+1).
* *Exponentes.* Δ_* = n^{−ε/2}·ℓ^{3K(1+o(1))} = n^{−ε/2+o(1)}. Los tres términos finales valen O(Qℓ^{−2}), O(Q log ℓ/L³) y Q·n^{−ε/5+o(1)}, todos o(Q).
* *Condicionamiento.* Las estimaciones se condicionan a la historia, y Δ_* es una cota determinista.

**§7 · Conclusión.** Correcto.

* Las aristas del emparejamiento tienen primos distintos y cada una fija una única clase. Los o(Q) puntos restantes, menos de βQ, se cubren con la reserva.
* Para el tamaño fijo se acopla con binomiales con c' entre c y b. Basta la monotonía: la cobertura entera es decreciente en H y la falta de cobertura fraccionaria es creciente.

## D. Hallazgos

1. **[wording] §4.4, «elegimos una clase uniforme de tamaño k».**
   * *Problema.* Si se lee como «uniforme entre las clases del tamaño máximo ⌈n/p⌉», se rompe la cota de masa por clase n^{−1+o(1)}. Por ejemplo, si n≡1 (mod p), una sola clase tiene ese tamaño y recibe masa 1. Con ello fallan (7) y la concentración de §5.
   * *Reparación.* Leer «una clase uniforme módulo p, de tamaño k ∈ {⌊n/p⌋,⌈n/p⌉}, y en ella un subconjunto uniforme de tamaño min(k,R)». Así la masa por clase es 1/p ≤ T/(Dn).
   * *Comprobada:* sí. Es la única lectura compatible con el cálculo de carga que hace el propio §4.4: 1/p por punto, y pérdida solo si p<n/R.
2. **[cosmetic] §3, (4) escrita como igualdad.** La imposibilidad solo necesita «≤». La igualdad también es cierta, porque el tramo (0,η) aporta entre 0 y Var(w̃)·η.
3. **[cosmetic] §1/§3, «casi todos estos primos».** En realidad, con alta probabilidad ningún primo de transición tiene una clase con (1+ε)T puntos: la unión da (Q/T)·n^{−ε+o(1)}→0. La afirmación del informe es más débil y suficiente.
4. **[cosmetic] §6, cota del producto con C(|A∩f|,2).** Puede afinarse a (|A∩f|−1)_+ (comprobado en `estres_ronda.py`). No cambia nada.
5. **[wording, alcance] Velocidad de convergencia.** Los o(1) del teorema provienen de términos como log ℓ/ℓ y (log T)²/L, que convergen con extrema lentitud. El enunciado es puramente asintótico, sin tasa, y el informe no afirma ninguna. No es una objeción, pero el teorema no debe usarse como información cuantitativa para n concretos.

No he encontrado ningún error, contraejemplo ni hueco que no se repare con lo indicado arriba.

## E. Veredicto final

**Sin objeción** sobre el digest `d448ea4a0677f414eb0a1497ba7777951606232d09854058b643116f6e841686`, con las observaciones de redacción 1–5. «Sin objeción» no equivale a «correcto»: es una prueba en prosa revisada por una familia de modelos y, como mucho, eleva el resultado a «claimed-ai-reviewed» cuando converjan otras familias. Se necesita un revisor humano para hablar de «demostrado».

## F. Separación pedida

* **Auditoría del proyecto.** El paquete está íntegro y el digest coincide. Gate 0 da PASS, mi recibo reproduce stdout y script hash, y el self-test detecta el fallo sembrado.
* **lean_gate.** No aplica a B-110: no hay ninguna declaración Lean de este teorema. `195-serial.log` muestra `RESULT: PASS` sobre otros 195 módulos del proyecto y no cubre este resultado. No lo he ejecutado.
* **Revisión entre familias.** Esta es una revisión de la familia Claude, sin objeción. Hace falta la convergencia de otra familia sobre el mismo digest.
* **Estado del problema original.** Erdős 688 (i) y (ii) siguen abiertos. B-110 es un resultado sobre conjuntos aleatorios y no implica nada sobre ε_n.

## G. Lo que no he comprobado

* El enunciado exacto del teorema de los números primos con resto O(x/log³x) y su uniformidad en intervalos de escala n/T. Lo he tomado como estándar.
* Una verificación formal de la separación de Hahn–Banach y de la selección medible con todo detalle. Las revisé a nivel de argumento.
* Ninguna parte en Lean.
* Que el umbral sea nuevo respecto a la literatura de cubrimientos aleatorios o de emparejamientos en hipergrafos tipo Pippenger–Spencer/Kahn. No forma parte del encargo.
