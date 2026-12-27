# Revisión ciega R63 · B-63, seis contactos con un primo común

Revisor: worker Orca `orca_session_id:2e1338ef-ff65-4569-bc67-75bfb6f2ecf2` (tarea task_0e913b383186), familia Claude (claude-opus-5-6, esfuerzo alto). Fecha: 2026-12-26. Tiempo dedicado: unos 45 minutos.

**Digest revisado:** `SHA256SUMS` = `2cdd35d2503c23b868d9fb1ccfeca7c42058ea98b98d596668101322bc5d69ca`, en /workspace/Erdos688/.jobs/revision_comun/. Lo cotejé con `sha256sum` antes y después de la revisión: los nueve ficheros dan OK y no he modificado nada del paquete.

**Ficheros leídos:** las guías de revisión (.agents/skills/blind-review/SKILL.md) y los ficheros del manifiesto: paquete/informe.md (completo), paquete/verificar.py, paquete/gate0_receipt.json, enunciado.txt, 688.md, 688_estado.txt, 688_map.tsv, revision-2350.md y las primeras líneas de 195-serial.log. De los cuatro últimos solo saqué contexto (estado del problema y antecedentes) y no contienen ningún veredicto sobre B-63. No he leído Kanvas, el chat compartido, el historial del ítem ni los textos que cita §6 (`concentracion/ronda*`, `research/packets/bloques/informe.md`).

**Veredicto inicial:** está en `veredicto_inicial.md` (2026-12-26T00:32:59Z), escrito antes de los controles propios. Decía que no veía errores y que faltaba comprobar las masas y las desigualdades de §2 con portadores adicionales.

---

## 0. Separación de planos

| Plano | Resultado |
|---|---|
| Auditoría del paquete (Gate 0) | PASS. Detalle en §A. |
| lean_gate | No aplica: B-63 no tiene formalización en Lean y no la he ejecutado. Pendiente. |
| Revisión entre familias | Esta revisión, de familia Claude. No conozco la familia del autor ni he visto otras revisiones. |
| Problema original (Erdős 688) | Sin cambios. Es un lema estructural condicional que no da contradicción ni cota nueva sobre ε_n. El propio informe lo dice. |

## A. Controles ejecutados

1. `python3 -I verificar.py --self-test` dio `VIOLATION: retroceso plantado 2` y código 10. El control plantado (afirmar E=0 en una arista aislada) se detecta.
2. `python3 -I verificar.py --self-test-cost` dio `VIOLATION: poda 9680 13/1000 1501/1500` y código 10. Con ℓ=0,013 el presupuesto de poda supera 1 y se detecta.
3. `packet_gate.py run --script /workspace/Erdos688/.jobs/revision_comun/paquete/verificar.py --out research/reviews/comun/recibo_revisor.json --timeout 10 --mem 2G` dio `RESULT: PASS`, exit 0 y 1,49 s.
   * script_sha256 `14d36b55…073c9f`: coincide con el recibo congelado y con SHA256SUMS.
   * stdout_sha256 `181267dd…a828202`: coincide con el recibo congelado. stdout_bytes 391 en ambos.
4. `packet_gate.py check --packet-dir …/paquete --strict-warnings` dio `RESULT: PASS (0 error(s), 0 warning(s))` y exit 0. No se aportó constants.json y el gate lo omite.
5. `python3 -I -O verificar.py` da la misma última línea, `CONTROL_OK grafos 1354`. El script usa `check()` y no `assert`, así que `-O` no cambia nada.
6. **Control propio de masas** (`controles/masas.py`, mpmath con 30 dígitos, independiente de la serie atanh del autor):
   * r = 0,02167125.
   * M₃(0,967) = 0,0218430; M₃(0,968) = 0,0221564; M₃(0,980) = 0,0260543; M₂(1) = 0,0132137.
   * (M₃(0,968) − r)/2 = 0,00024255, por encima de 0,00021.
   * Coste de las reglas 1 y 2: 2ρM₃ = 4,43·10⁻⁶, por debajo de 5·10⁻⁶.
   * Balance final: 0,000242 − 0,0001 − 0,0000044 ≈ 0,000138 > 0,0001.
   * Las cotas de la tabla de §1 quedan por debajo de los valores reales y la cota superior 0,02219568 queda por encima, como debe ser.
7. **Control propio del lema de §2** (`controles/lema_traza.py`, aritmética exacta con P = D⁻¹A, semejante a B):
   * Generé 300 grafos aleatorios de 7 a 11 vértices. Cada color tiene de 2 a 5 portadores, un emparejamiento dentro de ellos y unicidad de pares de portadores entre colores. En total aparecieron 436 hexágonos buenos.
   * Por separado comprobé: cada una de las 9 repeticiones de vértice y de las 15 de color pesa ≤ E; cada uno de los 12 conflictos pesa ≤ √(T₂T₃)/δ; todo paseo malo cae en alguna clase; en un paseo simple con colores distintos la «segunda arista» nunca está portada; además T₃ ≥ 1, T₂³ ≤ N·T₃², E·δ ≤ T₂ y la cota final del número de hexágonos.
   * Resultado: `LEMA_OK grafos 300 hexágonos buenos 436`, exit 0.
   * Control plantado `--plant` (se elimina la unicidad de portadores conjuntos): `VIOLATION: segunda arista portada`, exit 10. La hipótesis de unicidad es necesaria y el control la detecta.
   * Hashes: masas.py `36e7fe46…`, lema_traza.py `6b22d155…`, salidas en `controles/*.out`.

Son controles finitos y no sustituyen la prueba. Los controles finitos del autor (como mucho seis vértices) casi nunca contienen 6-ciclos, así que solo comprueban las desigualdades intermedias. El control 7 añade casos con hexágonos reales y portadores adicionales.

---

## 1. Enunciado (comprobado antes de atacar la prueba)

* **Correspondencia con el problema.** El enunciado usa primos n^a < p ≤ n, cada uno con una clase, y [1,n]. Coincide con `Erdos688Prop` de enunciado.txt: p > n^ε estricto, p ≤ n, a p ≡ m [MOD p].
* **Hipótesis.** El punto a = 9/25 = 0,36 queda por debajo de 1/e ≈ 0,3679, que es la cota de capacidad formalizada (claim A del mapa). Por tanto una casi cobertura con como mucho n/50000 huecos no está excluida por lo conocido. El régimen es el pertinente, aunque podría ser vacío. En ese caso el lema sería cierto por vacuidad y conservaría su papel de paso intermedio.
* **Conclusión.** Las propiedades de los hexágonos se siguen del lema y de la definición de los portadores:
  * siete primos distintos y seis enteros distintos;
  * aciertos exactos entre esos siete;
  * p_i < q y q·p_i^{4/3} ≤ n^{0,968};
  * x_i − x_{i−1} = q·p_i·h_i y Σ p_i h_i = 0;
  * 0 < |h_i| ≤ n^{0,989}/(q p_i) en una celda-intervalo.

  En concreto, x_{i−1} y x_i están ambos en R_q ∩ R_{p_i}, y la suma telescópica se anula. El primo común sale de una selección y no se garantiza para un primo prescrito. Ese alcance está declarado.
* **Alcance.** La versión precisa (tabla > 0,00021n, núcleo > 0,0001n tras borrar 0,0001n, L testigos disjuntos, celdas, vetos, cuadrículas, ≫ n^{1,34} hexágonos y ≫ n disjuntos en aristas) es exactamente lo que demuestran §§1–5. No encuentro afirmaciones de más, salvo las precisiones de redacción W1–W3.

## 2. §1 · Presupuesto y orientación: correcto

* R = Σ_x (t_x−1)_+ = Σ_p |R_p ∩ [1,n]| − (n − h). Con Mertens, Σ_{n^a<p≤n} 1/p = log(25/9) + o(1), y π(n) = o(n). Así R ≤ (r + o(1))n.
* **Paso clave.** En cada x, el menor primo de H_x tiene d = 0. Por tanto hay como mucho t_x − 1 centros con d_q(x) impar, y 2m ≥ Σd − R. Correcto.
* **Grafo simple propiamente coloreado.** Cada color es un emparejamiento. Dos vértices distintos p, r portan conjuntamente como mucho un color con q, porque pqr > n^{1,08} > n. Esto se cumple también para aciertos no emparejados. Correcto.
* **Masa.** Para u < v ≤ z − (1+1/j)u, Mertens en una región acotada lejos de u = 0 da el resultado. El error de CRT es O(1) por fila y hay como mucho n^{z−a/3} filas, porque qp ≤ n^z/p^{1/3}. Correcto.
* **Tabla.** Comprobada con el control 6 y por el verificador, que usa cotas racionales dirigidas correctamente:
  * cota inferior: floor de los términos;
  * cota superior: +22 por los 21 floors más el floor de la cola geométrica.
* El párrafo de la banda (t⌊(t−1)/2⌋, log²(b/a)/2 − r) es correcto pero no se usa.
* La observación M₂(1) < r está bien acotada al método.

## 3. §2 · Lema de hexágonos con aciertos exactos: correcto

**Definición de portador.** El lema solo exige que S_x contenga los extremos de las aristas de color x, que cada color sea un emparejamiento y que dos vértices distintos porten conjuntamente como mucho un color. No usa |S_x|.

En la aplicación, S_x son todos los aciertos de x entre los vértices del grafo de q, es decir, los primos p con fila permitida (q,p), y solo para colores con acierto de q. Como los seis p_j son vértices, «sin portadores adicionales» equivale a la exactitud entre los siete primos. El primo q acierta por construcción y los primos fuera del grafo de q no están cubiertos por la afirmación. Esto último está bien declarado: «entre esos siete».

Paso por paso:

* T₃ ≥ 1 por el autovector √d. La cota T₂ ≤ T₃^{2/3} N^{1/3} sale de Hölder. Además (B²)_{uu} ≤ 1/δ, de donde E ≤ T₂/δ.
* **Desigualdad de interpolación.** tr(M B^i M B^{s−i}) ≤ tr(M B^b M B^{s−b}) para b y s−b pares e i ∈ [b, s−b]. Lo comprobé en base propia: se acota por módulos y se aplica media geométrica-aritmética ponderada. Los dos extremos son sumas iguales por la simetría u↔v de M̃. Vale también con i impar.
* **Repeticiones de color.** Se toma M = B_x, s = 4, b = 0. Σ_x B_x² = diag((B²)_{uu}) porque cada color es un emparejamiento, así que cada repetición cuesta ≤ E.
* **Repeticiones de vértice.** Se toma M = P_u, s = 6, b = 2, y cada repetición cuesta ≤ E.
* **Recuento de clases.** Hay 15 pares de posiciones de aristas (6+6+3) y 9 pares de vértices a distancia 2 o 3 (6+3). Son 24, por debajo de 30 (véase C1).
* **Conflictos.** Que un vértice porte la segunda arista contradice la unicidad con su primer vecino, y lo confirmé en el control 7. Quedan 12 conflictos: dos aristas por vértice y seis vértices.
* **Biyección parcial.** Fijado a, el par (a,c) determina el color y, con él, d; y (a,d) determina c. Por eso Cauchy da ≤ δ⁻¹√(T₂T₃) sin multiplicidad. Todas las entradas de B^k son ≥ 0, así que sobrecontar paseos no simples no afecta.
* **Cobertura.** Todo paseo que no es un hexágono bueno cae en alguna de las clases. No hay bucles, así que la distancia 1 es imposible.
* **Conclusión.** #buenos ≥ (δ⁶/12)·T₃(1 − 30N^{1/3}/δ − 12N^{1/6}/δ), usando T₂/T₃ ≤ N^{1/3}T₃^{−1/3} ≤ N^{1/3}.
* **Corolario O(N^{4/3}).** Al podar vértices de grado < e/N se pierden menos de e aristas. Las hipótesis se heredan, con los portadores restringidos a los vértices que quedan. La exactitud solo depende de los vértices del ciclo.

## 4. §3 · Poda simultánea con alternativas y vetos: correcto, con precisiones de redacción

* N_q acota el número de vértices y N_q ≥ n^a para los centros con filas. Además Σ N_q^{4/3} ≤ n^z Σ 1/q. Correcto, y en realidad se tiene log log n donde el texto pone log n.
* **Argumento de historial y muestreo.** La gráfica muestreada solo contiene aristas borradas por la regla 3. Sea H un hexágono del lema en esa gráfica, con todas sus aristas en una misma celda, y sea e la primera arista de H que se borró, en el instante t.
  * Las otras aristas estaban vivas en t.
  * Sus tipos, registrados más tarde, eran válidos en t por monotonía, porque las cuadrículas vivas solo disminuyen.
  * En cada vértice, los tipos coinciden con el tipo aleatorio del vértice.
  * Las listas de veto son función de la arista y su tipo, y ningún elemento vetado sobrevive mientras todo H sobrevive.
  * La exactitud es intrínseca al ciclo.

  Por tanto H era admisible para e con la elección registrada, y por maximalidad su camino corta los cortes de e. Esos cortes no sobreviven, lo que es una contradicción.
* **Probabilidad de conservar una arista.** Es ≥ s³K⁻²(1 − O(c)). Los cortes excluyen los extremos y el color de e, y los vetos de §4, x+δ con δ ≠ 0, son ajenos a ellos. Usando E V^{4/3} ≤ (E V²)^{2/3} ≪ (Ns)^{4/3}, válido porque Ns ≥ n^{0,348}c ≥ 1, se obtiene D ≪ N^{4/3} L^{5/3}.
* **Exponente.** 0,968 + 0,011 + 0,02 = 0,999 < 1. Lo comprobé y lo comprueba también el verificador, que tiene un control plantado para ℓ = 0,013.

## 5. §4 · Recurrencia en el mismo núcleo: correcto

* **Szemerédi bidimensional para un producto k×k.** La derivación es estándar y correcta:
  * se elige una anchura W para densidad ρ/2;
  * al menos una fracción ρ/2 de las filas es densa;
  * se aplica el palomar sobre las ≤ W² progresiones;
  * se elige una altura para la densidad ρ/(2W²);
  * se usa un múltiplo común para la partición.
* **Cuadrículas.** La fila (q,p) es una progresión de paso P, así que el índice es lineal en la posición. Con R = ⌊n/(BP)⌋ + 1 + ⌈T⌉B se cubren todos los índices con v < B. Se cumplen d = bP ≤ BP, g = b'RP > n/B y g ≥ RP > ⌈T⌉BP ≥ Td.
* **Coste de la regla 1.** Como mucho ρn/P por fila.
* **Coste de la regla 2.** Los contactos de un bloque cargados a esa fila no contienen un producto: el primero en borrarse lo habría tenido vivo. Su densidad es < ρ por bloque, lo que da ρB(R+B) = ρ(n/P + O_{B,T}(1)). Los vacíos de relleno no se cargan. Gracias al emparejamiento, cada incidencia paga una sola arista.
* **Suma.** 2ρ Σ 1/P · n + o(n) ≤ 2·10⁻⁴·0,0222·n < 5·10⁻⁶ n.
* **Regla 3.** Se reduce a §3. Los tipos (b,b',i,j) son K = B²k² opciones constantes y son monótonos.
* **Vetos.** Los vetos de solapamiento x + Δ, con Δ el conjunto de diferencias no nulas de offsets en ambas filas, tienen tamaño ≤ 2((2k−1)² − 1) ≤ 2k⁴. Garantizan que las dos cuadrículas del mismo tipo en la fila (q,p_i) sean traslaciones disjuntas.
* **Balance.** 0,000222 − 0,0001 − 0,000005 − o(1) > 0,0001.
* **Centros.** Cada centro q aporta ≪ n/q, así que hay ≫ n^{0,36} centros vivos. Correcto.

## 6. §5 · Número de testigos: correcto

* Fijada una cuadrícula por extremo, se retienen colores con probabilidad s y tipos uniformes, lo que da E f ≥ c₀ s e.
* Tras podar a grado mínimo f/(2N), el lema da ≥ c₁((f/N − CN^{1/3})_+)⁶ hexágonos. Por ejemplo valen c₁ = 1/24·2⁻⁶ y C = 168.
* La función (x − a)_+⁶ es convexa y creciente, así que se aplica Jensen. Además P(sobrevivir) ≤ s⁶.
* **Exponente.** Si e ≥ n^{0,02} N^{4/3}, entonces (e/N)⁶ ≥ e·n^{0,1}·N^{2/3} ≥ e·n^{0,34}. Las celdas pequeñas suman O(n^{0,999} log n).
* **Selección voraz.** Una familia maximal disjunta en aristas deja un resto sin testigos. La misma estimación se aplica a cualquier subconjunto de aristas del núcleo, así que el resto es o(n) y hay ≫ n hexágonos disjuntos en aristas. El informe advierte que los enteros sí se reutilizan.

## 7. §6 · Comparación y controles

* No puedo evaluar las comparaciones con `concentracion/ronda*` ni con `research/packets/bloques/informe.md` porque están fuera de mi alcance. Quedan sin verificar por mí.
* La descripción de verificar.py coincide con el código. Hay una salvedad: los controles de grafos solo verifican las desigualdades intermedias y uno de los 12 tipos de conflicto, que basta por simetría. Están bien descritos como controles finitos.
* La frase final («no se deduce una contradicción, una mejora incondicional del corte ni una solución de Erdős 688») es exacta.

---

## Hallazgos

1. **[wording] Resultado, segunda viñeta, y §3: los vetos.** El texto dice «vetar hasta L posiciones en el resto de su hexágono, con vetos dirigidos». El argumento de muestreo de §3 solo funciona si la lista de vetos de una arista es función de la arista y de su tipo registrado. No puede depender del hexágono concreto, y debe ser ajena a sus extremos y a su color. Si la lista dependiera del hexágono, la contradicción de §3 no se sostendría. §3 lo dice implícitamente («listas de O(L) colores ajenos vetados por arista»), pero el enunciado lo deja ambiguo. **Reparación:** escribir «una lista fija, de como mucho L posiciones distintas de x y de los extremos, que depende solo de la arista y de su tipo; un hexágono es admisible si ninguno de sus otros elementos está en la lista de alguna de sus aristas». Comprobado: con esta formulación, los argumentos de §3 y de §5 pasan tal cual, porque en §5 la condición de supervivencia implica la de vetos dirigidos.
2. **[wording] Celdas.** Hay que precisar que la asignación de celdas a aristas es fija antes del proceso de borrado, o al menos que no depende del muestreo. **Reparación:** añadir «fijada de antemano». Comprobado: es lo que usa la prueba.
3. **[wording] §4, regla 2.** Conviene decir explícitamente si las cuadrículas admitidas pueden salirse de un bloque. La prueba solo necesita que toda cuadrícula dentro de un bloque cuente como cuadrícula viva, y que el tipo más el contacto determinen la cuadrícula. Ambas cosas se cumplen. Es cosmético.
4. **[cosmetic] §2, «la unión cuesta a lo sumo 30E».** La enumeración real da 15 + 9 = 24 clases de coste ≤ E. La constante 30 es una sobrecota segura, pero el texto no dice de dónde sale. **Reparación:** enumerar las clases. No cambia nada.
5. **[cosmetic] §3.** Donde pone Σ_q N_q^{4/3} ≪ n^z log n, en realidad es ≪ n^z log log n (suma sobre primos). Es inocuo.

No encuentro ningún **gap**, **error** ni **contraejemplo**.

## Veredicto final

**Sin objeción** sobre el digest `2cdd35d2503c23b868d9fb1ccfeca7c42058ea98b98d596668101322bc5d69ca`, con las precisiones de redacción 1 a 3 recomendadas para una revisión siguiente. «Sin objeción» no significa «correcto». Es la revisión de una sola familia de una prueba en prosa sin Lean.

## Lo que no he comprobado

* La forma finita de Szemerédi y la fórmula de Mertens, que se usan como teoremas externos estándar.
* Las constantes explícitas de la cota en Szemerédi, que no hacen falta porque B solo debe existir.
* Las comparaciones y la novedad frente a otros textos del proyecto (§6), que están fuera de mi alcance de lectura.
* lean_gate y cualquier formalización: no existe ninguna para B-63.
* La no vacuidad de la hipótesis (que existan casi coberturas con ≤ n/50000 huecos en 9/25), que es una pregunta abierta.
* Los detalles completos de 195-serial.log, que solo hojeé y que corresponden a otros módulos.
