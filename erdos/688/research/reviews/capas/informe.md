# Revisión matemática independiente · R69 · B-69 «Capacidad y traslaciones simultáneas de hexágonos inscritos»

Revisor: trabajador Orca `orca_session_id:7cad4c09-f40d-42b6-aeb7-098913243051`, familia Claude (claude-opus-5-6, esfuerzo alto). Fecha: 2026-12-26, de 01:55 a 02:10 +01:00 (unos 15 minutos de reloj).

**Digest revisado:** `SHA256SUMS` de `/workspace/Erdos688/.jobs/revision_capas/` = `4980cb0eba5258e7b15c4f1d814f71ad4e050f0977d682788e20e6ef4ca97f87` (coincide con el encargo). `sha256sum -c SHA256SUMS`: los 10 ficheros OK. Hashes principales: `paquete/informe.md` 5417d2d0…0567, `paquete/verificar.py` 27e9057d…3e29, `comun.md` 83d3a0c9…0fee, `enunciado.txt` a01b12e1…0fb3.

**Ficheros leídos:** la guía `.claude/skills/blind-review/SKILL.md`; `enunciado.txt`, `comun.md` (B-63), `paquete/informe.md` completo, `paquete/verificar.py` y `paquete/gate0_receipt.json`; después del veredicto inicial, los demás ficheros del manifiesto (`688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log`, `revision-2350.md`). No he leído Kanvas, el chat ni otros textos de investigación. No he modificado nada de lo recibido.

**Veredicto inicial** (guardado en `veredicto_inicial.md`, 2026-12-26T01:55:33+01:00, antes de leer los ficheros secundarios): el enunciado es condicional, con un presupuesto de n/50000 huecos, y no afirma nada directo sobre Erdős 688. La estructura parecía plausible. Quedaban por comprobar el filtrado de (2), la cola de multiplicidad alta, el muestreo de desplazamientos y el contraste aleatorio.

## Cuatro planos separados

| Plano | Estado |
|---|---|
| Auditoría del proyecto | No realizada por mí (fuera del encargo). |
| lean_gate | No aplica y no se ha ejecutado: B-69 no contiene Lean. El fichero `195-serial.log` trata de otros módulos y no lo valoro. |
| Revisión entre familias | Esta revisión es de familia Claude. No conozco la familia del autor ni he visto otras revisiones de este digest. |
| Problema original (Erdős 688) | Sigue abierto. B-69 no lo resuelve y lo declara así. |

## Gate 0 (repetido por mí)

- `python3 -I verificar.py --self-test` (ejecutado desde /tmp): `VIOLATION: capacidad t=6 b=4 coef=2`, código 10. La prueba plantada falla como debe.
- `packet_gate.py run --script /workspace/Erdos688/.jobs/revision_capas/paquete/verificar.py --out research/reviews/capas/recibo_revisor.json --timeout 10 --mem 2G` da `RESULT: PASS`, exit 0 y 0,618 s. Comparación con el recibo congelado:
  - `script_sha256` = 27e9057d4974f2ff02752ca874a21666c7c68e28b45338acf6a0d4b5f5083e29 en ambos recibos;
  - `stdout_sha256` = c1959f6868158893faf95dcb7a7a3fb50fbe944ac1e8c02526de0018e549abbc en ambos recibos;
  - 368 bytes en ambos.
- `packet_gate.py check --packet-dir …/paquete --strict-warnings` da `RESULT: PASS (0 error(s), 0 warning(s))`. Se omite el control de constantes porque el paquete no trae `constants.json`.
- El script no usa `assert`: emplea `check()` con `SystemExit(10)`, así que `python -O` no cambia nada.

Alcance del verificador: comprueba con aritmética exacta las constantes, la desigualdad puntual (t≤100, s≤500), dos controles casi tautológicos (`layers`, `finite_sets` con m=3) y un testigo de juguete con n=10^8. No toca el lema de grafos, la poda ni los argumentos probabilísticos. Esas partes las he revisado a mano y, para el lema, con un test propio (ver más abajo).

## Comprobación del enunciado

- **Hipótesis.** Una clase por primo de (n^0.36, n] y como mucho n/50000 huecos en [1,n]. `Erdos688Prop n 0.36` exige cubrir [1,n] con primos n^0.36 < p ≤ n (desigualdad estricta, igual que el intervalo abierto de B-69). Si ε_n ≥ 0,36, eso implica cero huecos y, por tanto, la hipótesis de B-69. El paso de sSup a la propiedad usa que el conjunto está cerrado hacia abajo en ε.
- **¿Hipótesis vacía?** No se sabe. La cota limsup ε_n ≤ 1/e ≈ 0,368, que el mapa del proyecto marca como formalizada, no excluye 0,36. El resultado es estructural y condicional, y solo tendría valor dentro de un argumento por contradicción. No es una objeción, pero conviene decirlo así fuera del paquete.
- **Definición de traslación.** Cada lado i de paridad j se desplaza a lo largo de su propia fila (q,p_i) en q·p_i·u_j. Los tres lados de una misma paridad se mueven, por tanto, cantidades distintas. No es una traslación rígida del hexágono y las doce posiciones no forman hexágonos, cosa que el informe dice expresamente. El título («traslaciones simultáneas de hexágonos») exagera un poco (hallazgo 3).
- **Alcance.** §5 declara que no hay Lean, ni lean_gate, ni revisión entre familias, y que no resuelve Erdős 688. Las afirmaciones del Resultado coinciden con lo que demuestran §§1–4 (detalle abajo).

## Conclusiones por sección

**§1 Capacidad y escalas de masa: correcto.**
- R/n = log(25/9) − 1 + h/n + o(1), porque cada clase aporta n/p + O(1) y Mertens da la suma.
- Desigualdad puntual: para t ≥ 2, 2(3E − LHS) = (s−t+2)(s−t+1) ≥ 0; para t ≤ 1, el lado izquierdo es ≤ 0. La igualdad en (6,4) muestra que la constante 3 es exacta.
- Se usa (t+s−1)_+ ≤ (T−1)_+, y las medias de t(t−1), ts y s(s−1) salen de forma determinista por CRT, con error π(√n)² = o(n).
- Σ_k (k−2)_+ = C(t−1,2) = E(t). El filtro hace perder como mucho una unidad por pareja prohibida, porque el conjunto permitido es un prefijo (cerrado hacia abajo en p). Las aristas en x están entre J_x/2 y J_x.
- c = 2904/7 ≈ 414,857 es el punto donde P(v) = v. F es la integral correcta de las parejas prohibidas.
- Recálculo con mpmath (`scripts/constantes.py`): E = 0,0081368833; F = 0,0059093319; **D = 0,0022275514 > 0,00222133**. La banda B es imprescindible: sin ella el valor sería −0,00376.

**§2 Cola de alta multiplicidad: correcta, con una frase ambigua (hallazgo 1).**
- Dos posiciones que comparten el ancla y otros dos primos darían tres primos dividiendo una diferencia menor que n; es imposible porque 3·0,36 > 1.
- La cuenta de Cauchy S² ≤ N_0(S + m(m−1)) ≤ N_0·S + S²/4 da S ≤ 4N_0/3.
- La cota Σ z_x(z_x−1) = O(N_0²) solo sale si cada posición excepcional se cuenta **bajo cada primo de la subbanda que la acierta**, de modo que Σ_anclas S = Σ z_x(z_x−1). Con la lectura «el menor primo» se obtendría Σ(z_x−1) = O(N_0²), y pasar de ahí a Σ z_x(z_x−1) solo da O(N_0³) ≈ n^1.24, lo que no basta.
- Σ t_x² = O(n) es determinista. La reducción a Σ_altas z_x t_x = o(n) y la masa U_l son correctas.
- Recálculo: U_414 = 4,986·10⁻⁶, U_400 = 0,0015274. Saldos: **0,0010063 > 0,0010031** (l=414) y **0,0002451 > 0,0002412** (l=400).

**§3 Lema de grafos: correcto.**
- T_3 ≥ 1, y Hölder da T_2/T_3 ≤ N^{1/3}. Se usa (B²)_uu ≤ 1/d.
- La interpolación con extremos pares (s=6, b=2 para vértices repetidos; s=4, b=0 para colores repetidos) es válida, y Σ_x B_x² = diag(B²) gracias a los emparejamientos.
- La exclusión a distancia 1 sale de la unicidad de pares. Quedan 12 conflictos, acotados por d⁻¹√(T_2T_3) mediante la biyección parcial.
- Total ≤ 30E' + 12d⁻¹√(T_2T_3) ≤ 0,42·T_3 si d ≥ 100N^{1/3}; luego hay ≥ d⁶/24 hexágonos.
- Test independiente (`scripts/lema_grafo.py`, 300 instancias con portadores |S_x∩S_y| ≤ 1 y 70 774 hexágonos válidos) con pesos exactos de paseos. Comprueba cada cota parcial (cada par de vértices ≤ E', cada par de colores ≤ E', cada conflicto ≤ d⁻¹√(T_2T_3)), la igualdad entre «sin conflictos» y «aciertos exactos», y la cuenta final. Todo OK.
- Prueba plantada (`lema_grafo_plantado.py`, sin la hipótesis de intersección): falla con `portador a distancia 1`, como debe.

**§3 Poda, regla 1 y desplazamientos de signos distintos: correcto.**
- Todas las diferencias de índice de una fila caben en [−M, M], y cada posición paga una sola arista por fila. Coste ≤ ρM + 1 por fila, en total ≤ (ρa² + o(1))n.
- Admitir ambos signos es necesario y está bien tratado. Con prioridad de la regla 1, todo conjunto guardado tiene ≥ ρM elementos de un dominio firmado de tamaño 2M, así que cada sorteo acierta con probabilidad ≥ ρ/2. Esto no depende de cómo se repartan los signos.
- Fijar el signo por paridad conserva la mitad de las opciones. En la sincronización se usa el dominio firmado completo, lo cual es coherente.

**§3 Regla 2 e historial: correcto.**
- La familia maximal con menos de K caminos da cortes de tamaño ≤ 4K y ≤ 5K, y todo testigo admisible los toca. Los conjuntos de las aristas borradas más tarde son subconjuntos de los vivos en t_0, por monotonía.
- (ρ/2)^{2k} = n^{−0,00033+o(1)} ≥ n^{−0,0005}, y η^k ≤ n^{−11,5}.
- Un hexágono queda determinado por sus seis posiciones: q es el único acierto común y p_i el segundo acierto común de x_{i−1} y x_i. Por eso basta 2n⁶ en la cota de unión (hallazgo 2).
- Las exclusiones por congruencia valen porque 2M+1 < n^0.28 < p'. Tras ellas quedan ≥ ηM − ηM/5 − 30 ≥ ηM/2.
- El muestreo de vértices y colores con (1−s)^{9K} ≥ 1 − 9/20, junto con E V^{4/3} ≤ (E V²)^{2/3} ≪ (Ns)^{4/3}, da un coste n^{0,9997}·log³n = o(n).
- Los doce trasladados son distintos por sus aciertos exclusivos, la distinción de las iniciales y la inyectividad dentro de un lado. Las ventanas O(n^{0,9999}) salen de la anchura relativa de las celdas.

**§3 Sincronización, saldo y abundancia: correcto.**
- Exclusiones O(K²) = o(M). Cada pareja sirve en esperanza a ≥ Kη²/64 ≥ 2L caminos, así que una fracción ≥ L/K de las parejas sirve a ≥ L. Se usan 10L+2 auxiliares.
- Elecciones repetidas: O(jK²) = O(n^0.099) frente a M ≥ n^0.1 (porque qH < n^0.9). Bien, aunque el margen n^0.001 debe superar constantes del orden de η⁻⁴ (hallazgo 4).
- Abundancia: Jensen y e ≥ n^0.0206·N^{4/3} dan ≥ e·n^{0,34}, porque 5·0,0206 − 6·0,0005 + 0,24 = 0,34. El resto de una familia maximal disjunta en aristas es o(n). La selección voraz da ≫ n^{1−l/1000}.
- Los hexágonos de la abundancia satisfacen la condición de desplazamientos en el evento bueno, así que la propiedad de traslación se aplica a todos los hexágonos afirmados.

**§4 Contraste con perfiles aleatorios: correcto.**
- (d−1)_+ ≤ C(d,2) y la independencia dan la cota por ternas. Z = 0,00098037 < 0,000981 por mpmath; el margen es de solo 6·10⁻⁷, pero el verificador lo acota con racionales.
- La martingala de Doob con remuestreo da Var = O(n²·Σ1/p²) = o(n²).
- La consecuencia h/n ≥ 1/50000 + 3(D−Z)/2 = 0,0018908 > 0,00188 vale para toda extensión, porque J solo depende de las clases de A.
- Subbanda 0,414: 0,414·7/3 = 0,966 < 0,968. Los primos nuevos de A son mayores que q, así que el centro q empareja exactamente {p,r}. Fracción 0,0002895 > 0,00028.

**§5 Controles: correcto, alcance honesto (hallazgo 5).**

## Hallazgos

1. **[gap reparable] §2, «Para cada primo menor de esta subbanda fijado como ancla».** La cota O(N_0²) exige contar cada posición excepcional bajo todos los primos de la subbanda que la aciertan. Con la lectura «el menor primo acertado» no se obtiene.
   Reparación: escribir «para cada primo p de la subbanda, las posiciones excepcionales que aciertan p», con lo que Σ_p S_p = Σ_x z_x(z_x−1) ≤ π(n^{l/1000})·4N_0/3. (Comprobada: sí, la propiedad de intersección vale para cualquier ancla común.)

2. **[cosmético] §3, «Hay a lo sumo 2n⁶ escrituras».** Falta justificar que un hexágono queda determinado por sus seis posiciones.
   Reparación: q es el único primo común a las seis posiciones (cada p_i solo acierta x_{i−1} y x_i), y p_i es el otro acierto común de x_{i−1} y x_i. (Comprobada: sí.)

3. **[redacción] Título y Resultado.** «Traslaciones de hexágonos» sugiere un movimiento rígido. En realidad cada lado se desplaza q·p_i·u_j dentro de su fila, en cantidades distintas por lado, y los trasladados no forman hexágonos. El cuerpo lo aclara, pero el título debería decir «traslaciones de los lados».

4. **[redacción] Efectividad.** Con η = 2^{−10⁶} y K ≈ 2^{2·10⁶+7}·L, el «n suficientemente grande» es astronómico: n^{0,001} debe superar constantes del orden de η⁻⁴. Los desplazamientos «≫ n» tienen constante η/10. Todo es correcto como enunciado asintótico, pero no debe leerse como cuantitativo.

5. **[cosmético] Verificador.**
   - En el testigo, `anchura de la celda` comprueba (p_max−p_min)/p_min ≤ n^{−1/500}. Es más estricto que la razón real 1+n^{−0,0001} y, con n = 10^8, ambas condiciones son triviales (1+n^{−0,0001} ≈ 1,998).
   - `layers` y `finite_sets` (m=3) son casi tautológicos, y la prueba plantada solo cubre una desigualdad.
   - El testigo vive en la subbanda hasta n^0.424 y no comprueba ni el núcleo ni la vitalidad. Está declarado como tal.

6. **[cosmético] §4.** No se explica para qué sirve la frase «la redundancia de la subbanda es a lo sumo (a_0²/2)n < 0,01n». Es cierta, porque Σ(z−1)_+ ≤ ΣC(z,2), pero ningún paso la usa.

No he encontrado errores, contraejemplos ni afirmaciones que excedan lo que se demuestra.

## Veredicto final

**Sin objeción matemática** a las afirmaciones de B-69 en el digest `4980cb0e…7f87`, con el gap reparable 1 (reparación comprobada) y los hallazgos de redacción y cosméticos 2–6. «Sin objeción» no significa «correcto».

Estado recomendado: el resultado sigue siendo condicional y no verificado en Lean. Si se corrige el hallazgo 1, es un digest nuevo y necesita otra revisión.

## Lo que no he comprobado

- Los detalles de la convergencia de Mertens para medidas producto de dos y tres factores y de la frontera de medida cero. Es estándar, pero no lo he redemostrado.
- Una simulación del proceso completo de poda (reglas 1 y 2), del muestreo de desplazamientos o de la sincronización. Solo los he revisado a mano.
- El conteo exacto de pares de índices detrás del «30E'». He verificado que basta con 24 o menos.
- Ninguna formalización Lean, ningún lean_gate y ninguna auditoría del proyecto.
- Los resultados de B-63 (`comun.md`) como dependencia, porque B-69 declara no presuponerlos. Tampoco las entradas de `688_map.tsv`.
- Las fuentes externas de antecedentes (`688.md`, `revision-2350.md`): solo las he leído.

## Artefactos en esta carpeta

- `veredicto_inicial.md` (con marca de tiempo)
- `recibo_revisor.json` (recibo de packet_gate run)
- `scripts/constantes.py` (mpmath)
- `scripts/lema_grafo.py` y `scripts/lema_grafo_plantado.py` (test del lema y su prueba plantada)
