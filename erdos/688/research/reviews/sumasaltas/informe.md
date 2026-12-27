# Revisión ciega R115 · B-115 «Muchos saltos primos entre extremos emparejados»

Revisor: trabajador Orca `task_824ab0693f24` (Claude Opus, familia Anthropic). Fecha: 2026-12-26. Tiempo dedicado: unos 50 minutos.

## Insumos y su integridad

- `SHA256SUMS`: el digest SHA-256 es `db14c8c0febc4e37fd9631f64b8ec458fe8012814670227d19d8edc2ea51dbc0` y coincide con el del encargo. `sha256sum -c` da OK en los 9 ficheros: `paquete/informe.md` (01890180…7f1d), `paquete/verificar.py` (e87b8784…13c8), `paquete/gate0_receipt.json` (94dc77b5…f8b4), `enunciado.txt`, `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` y `revision-2350.md`.
- Leí completos `paquete/informe.md`, `enunciado.txt` y `verificar.py`. De los demás ficheros del manifiesto solo consulté lo necesario para situar la afirmación: las filas UD, UI y UL del mapa y las primeras líneas de los otros. No leí Kanvas, el chat ni otras revisiones. No he modificado nada de lo recibido.

## Veredicto inicial

Lo escribí antes de consultar los demás ficheros del manifiesto y está guardado en `veredicto_inicial.md` (2026-12-26T07:56:49Z). En resumen: el lema parece correcto y la objeción principal afecta a la «Consecuencia» (1) y a la condición (12), que usan una hipótesis que no enuncian. La revisión completa lo ha confirmado.

## Gate 0 (re-ejecución por el revisor)

| Comprobación | Resultado |
|---|---|
| `python3 -I -O verificar.py --self-test` | `VIOLATION: covarianza_cruzada (3, 0, 1, Fraction(1, 2), Fraction(0, 1))`, salida 10, como se esperaba |
| `python3 -I -O verificar.py` | `CONTROL_OK 16241`, sha256 de stdout `bbeebef8…e67c` |
| `packet_gate.py run --script <ruta absoluta>/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | PASS, salida 0. `stdout_sha256` y `script_sha256` coinciden con `gate0_receipt.json` (bbeebef8… y e87b8784…) |
| `packet_gate.py check --packet-dir <paquete> --strict-warnings` | PASS, con 0 errores y 0 avisos. La comprobación de constantes se omitió porque el paquete no las incluye |

El verificador usa `check()` y no `assert`, así que es válido con `-O`, y trabaja solo con aritmética exacta (`Fraction`). Solo comprueba identidades en casos diminutos (3×5, 2×3, n≤20) y márgenes de exponentes. La prueba planted del self-test cambia un único valor objetivo, de modo que es débil como control de sensibilidad. No toca ningún paso asintótico, como el propio informe reconoce.

## Enunciado (comprobado antes de atacar la prueba)

Planteo el lema con L=log log n y E_b=(log n)^b. Sean X,Y⊂[1,n] con al menos n/E_a parejas (x_i, x_i+p_i), donde los x_i son distintos, los y_i son distintos y los p_i son primos distintos mayores que n/2. Entonces Σ_{x∈X,y∈Y} λ(y−x) ≥ n²/E_b.

- El enunciado no es vacuo para a>1. Para a≤1 es vacuo, porque solo hay ~n/(2 log n) primos en (n/2,n]. Esto es cosmético.
- No supone densidad absoluta ni equidistribución de la lista, y la prueba no lo usa. La forma con peso log d equivale a contar n²/E_{b+1} pares.
- El enunciado no trata del problema original. Erdős 688 (i) y (ii) siguen abiertos, como dice el propio informe. En el mapa la afirmación figura como UL, unchecked.

## Revisión por secciones

**§1 Recorte y poda.** Lo verifiqué. Los primos en (n/2, n/2+n/E_{a+2}] son pocos frente a n/E_a, y por eso el recorte es correcto. El reparto en intervalos se hace por casillas. Todas las diferencias cruzadas caen en (n/2, n), porque y≤n y x≥1. El coloreado rojo/azul para p≤L conserva 1/4 en cada paso, ya que x_i≢y_i (mod p), y el producto 4^{−π(L)} es E_{−o(1)}. La poda bilateral funciona así: si se fija un lado módulo p, el otro lado es b+p_i≢b, porque p<p_i. La cota d^{1/2−c}≲E_{a_0} lleva a d≤E_{4(a_0+1)}, y el salto de un solo paso se controla porque E_{2H} es o(n). Es correcto.

**§2 Peso de una partición en I, (2).** Lo verifiqué línea a línea.
- La ley condicionada de U=V∪{z} es la uniforme multiplicada por ν(ΠU)/Π(|U_p|/p). Lo comprobé a mano: el patrón A queda determinado por los tamaños.
- La cota de ≥r salidas es correcta. De hecho Σ1/s_p=O(log D) basta, mejor que el O(log L) indicado, y r!≥(r/e)^r da e^{−KL(1−o(1))}.
- El paso de dispersión (spread) es correcto con κ=L^{1/8} y δ≍1/log r. La pérdida por ronda es ≤(4/(δ²κ))^{k/2}→0, y la densidad total es 1/20<1/8. El acoplamiento con la ampliación uniforme también es correcto.
- La recuperación por condicionamiento en R es correcta: compara (1/2)m_0 con ν(ΠR)·N_r10^rΠ(s_p/t_p).

**§3 Momentos, (3)–(4).** Lo verifiqué.
- La desigualdad unidimensional se cumple porque u²≥6t y (2t)^t≤u^t. La iteración en suma directa da exactamente (4).
- La cota de H_S es correcta: la sección es d_S^{1−c} veces la proyección de la medida derivada, y la composición de fijaciones es coherente (d_B^c d_S^c, R/(d_Bd_S)).
- El bootstrap es válido. La integral de g es la energía sin el término vacío, Hölder con μ≤E_F·unif da el factor E_F^{1/t}=O_F(1), y la comparación por CRT da un error n^{−1+o(1)}.

**§4 Particiones en J, (5).** Lo verifiqué. Calculé E[ξ^Xξ^Y]=p/(p−1)·1_{z≠z'}−1 a partir de los pares y la terna, y el verificador lo confirma para p=3 y p=5. Σ_z w_p=p, así que C_p anula las constantes, y ‖C_p‖≤12. El orden del segundo momento es 12^{|T|}‖f_T‖²/d_T. Como 48u²≤L⁴ para L≥139, (5) se sigue de (3).

**§5 Positividad, (6)–(9).** Lo verifiqué. Las piezas tienen d_B≤E_g y satisfacen las hipótesis de (3) con Q=Wd_B. El error de (6) solo contiene d_U>E_{H−g}, y la ortogonalidad incluye los factores ξ_p(b_p), que son centrados. (7) da Σ‖f_U‖²≤E_f(1+o(1)) por Cauchy bajo σ. (8) es aritméticamente correcto y el umbral 48u²≤L³ es L≥19200. El recorte a [0,2] cuesta O(L^{−10})^t. Las cotas de clase para v⁺ usan la poda mixta hasta E_{2H}, y la unión sobre E_{4DK} clases se controla con la potencia t. El factor 3^{|B|}=E_{o(1)} se omite en la cota puntual de (9), pero queda absorbido.

**§6 Promedio, (10).** Lo verifiqué. E_J[Z_X Z_Y]=K_J, porque los índices distintos dan media cero. La identidad E_R[1_R(z)1_{R^c}(z')]/Π(…)=K_I(z'−z) es correcta. Basta aplicar (2) a R y a R^c con la cota de unión, y la vuelta a los vectores firmados cuesta O(E_{−N}‖K_I‖_∞).

**§7 Transferencia, (11).**
- Los insumos son correctos y uniformes en el rango usado. Siegel–Walfisz se aplica para q≤(log x)^{U+1} con constantes ineficaces. La estimación de Vaughan, (Nq^{−1/2}+N^{4/5}+√(Nq))log⁴N con |θ−a/q|≤q^{−2}, coincide con la que recuerdo de Davenport, cap. 25. No pude cotejar la fuente porque no tengo acceso a la red.
- El desarrollo de K_* incluye exactamente los coeficientes μ(q)/φ(q) para todo q libre de cuadrados ≤E_U, porque todos los primos ≤E_H están en K_0, en K_I o en K_J y H>U. Los denominadores son n^{o(1)}, y la separación también.
- La cota final por inversión y Cauchy es correcta: ‖μ‖_2²≤1/M y n/(M E_{T_0})≪E_{−2C}.

## Hallazgos

1. **[error tal como está escrito; gap reparable] Las secciones «Consecuencia» (1), los ejemplos que la siguen y la «condición local» (12) usan una hipótesis que no enuncian.** Las pruebas usan que Σ_{X'×Y'} h ≤ n log n («por la exclusión de soluciones mixtas»), es decir, que la subfamilia sea inducida (sin cruces). Además, «m» no está definido y «la lista»/«la ficha» remiten a definiciones ajenas al paquete. Sin esa hipótesis, (1) es falso. Contraejemplo: sea P el conjunto de todos los primos de (n/2,n] y w≡1. Se emparejan los primos de (n/2+2ℓ, n−ℓ], con ℓ=n/E_{A+2}, en E_A grupos de x consecutivos en intervalos de longitud ℓ. Así quedan n/E_2 parejas diagonales cubiertas por E_A rectángulos dentro de la banda. El resto de primos se empareja por Hall de forma voraz con x,y distintos. Entonces h−λw≡0 en la mitad superior y el supremo de (1) es 0. Lo mismo ocurre con «una lista que ocupe casi toda la mitad superior debe omitir…» y con (12).
   **Reparación:** añadir al enunciado de (1) y de (12) esta hipótesis: «para las subfamilias diagonales usadas no hay ninguna pareja cruzada (x_p, x_q+q) con p≠q cuya diferencia esté en P». Una variante más débil también basta: «para cada p∈P hay O(1) pares de X'×Y' a distancia p». También hay que definir m=|P|, que solo sirve para garantizar n/E_A diagonales. Comprobé la reparación: con ella, Σh≤O(n log n), y las pruebas de (1) y (12) se cumplen con B=A+b(2A)+2 y B'=b(4A+4)+A+3. δ_S≥E_{−A}/2 es incluso holgado. El incremento de densidad posterior es correcto, porque |r_S|≤λ.
2. **[gap menor, reparado] En el argumento por rondas de §2,** la ley de cada ronda debe definirse condicionada a las muestras B ya realizadas. Si se promedia sobre B, la frase «la unión contiene algún conjunto original» no se sigue. Reparación: aplicar todo de forma condicional. Las cotas de inclusión se conservan porque cada salida está contenida en su entrada, y Markov controla la pérdida. Lo he comprobado.
3. **[cosmético]**
   - Σ1/s_p=O(log D), no O(log L).
   - La justificación «pues P_0^r≤E_H» es irrelevante para (2) en sí.
   - ‖K_I‖_∞≤2P_0 es una cota muy holgada.
   - En la cota puntual de (9) falta escribir el factor 3^{|B|}.
   - El lema es vacuo para a≤1.
   - En §9 se escribe t=2L, pero en §3 es t=2⌈L⌉.
4. **[evidencia]** El self-test solo cambia un valor objetivo y los controles finitos no comprueban ninguna estimación asintótica. No es un defecto de la prueba, pero ese control no aporta ningún apoyo al lema.

## Veredicto final

- **Lema de recuento (§1–§7): sin objeción.** No encontré ningún paso falso. Las estimaciones que soportan el peso, (2), (3)/(4), (5), (8)/(9), (10) y (11), cuadran con las constantes elegidas para n suficientemente grande, con un umbral ineficaz por Siegel–Walfisz.
- **Consecuencia (1), ejemplos y condición (12): objeción 1.** Tal como están escritos son falsos. Con la hipótesis de familia inducida explícita son correctos.
- **Alcance:** el resultado no acota εₙ ni resuelve Erdős 688. El propio informe deja abierta la cota o(n/log n).

«Sin objeción» no significa «correcto». Este estatus no es más que una revisión de IA de una sola familia.

## Lo que no comprobé

- No cotejé las fuentes de Siegel–Walfisz ni de Vaughan (no tengo red).
- No leí la ficha original con la definición de «lista», «familia inducida» y «exclusión de soluciones mixtas», porque no está en el paquete.
- No verifiqué numéricamente las estimaciones asintóticas más allá de rehacer las cuentas a mano.
- No hay Lean, lean_gate ni auditoría del proyecto.
- Falta la revisión de otra familia de modelos.

## Separación pedida

- Auditoría del proyecto: no realizada.
- lean_gate: no aplica y no se ejecutó.
- Revisión entre familias: esta es una sola (Anthropic). Falta la convergencia con otra familia sobre este mismo digest.
- Estado del problema original: Erdős 688 (i) y (ii) siguen abiertos.
