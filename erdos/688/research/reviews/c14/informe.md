# Revisión ciega de B-59 · R59

Revisor: Claude (claude-opus-5-6), familia Anthropic. Fecha: 2026-12-26T00:09Z. Duración: menos de una hora.
Paquete: `.jobs/revision_c14/`, digest SHA-256 de `SHA256SUMS`:
`79ef2037c8eefbbe5087c1cccfa73c7d9d9d20c0fad842bd4d793ff72cf68f41`. Coincide, igual que sus nueve ficheros.
Leído: la skill blind-review, los nueve ficheros del manifiesto (de `195-serial.log`, solo el principio y el final) y la ayuda de `packet_gate.py`. Nada más del proyecto, salvo las instrucciones de AGENTS.md que carga el entorno.

**Primer veredicto**, guardado en `veredicto_inicial.md` tras leer solo el informe y antes de abrir el verificador y los demás ficheros: la prueba de (1) parece correcta y no hay objeción provisional.

## Veredicto final: sin objeción

No he encontrado huecos, errores ni contraejemplos en la cota (1), el caso k = 7 o los corolarios. Las observaciones del final no afectan a la validez y no exigen cambiar el paquete. «Sin objeción» no equivale a «demostrado» ni a «verificado en Lean».

## Conclusiones por sección

**Enunciado y definición de ciclo.** Está bien planteado y no es vacuo: con K₂₅₆ y k = 2 la cota es positiva. «Todos los símbolos distintos» significa 2m símbolos distintos, y eso ya obliga a que los vértices lo sean. El ciclo es un subgrafo, no necesariamente inducido. Los 2m recorridos son correctos porque m ≥ 4. Las hipótesis se heredan a cualquier subgrafo. La parte positiva cubre d ≤ D.

**Grado mínimo.** Si se eliminaran los N vértices se habrían quitado menos de Nd/2 aristas, que es el total: contradicción. Queda δ ≥ d/2. La cota crece con δ, así que sustituirlo por d/2 es lícito, igual que h por N.

**Trazas.** T_k ≥ 1 por el autovalor 1. La desigualdad entre T_{k−1} y T_k es la de medias de potencias y admite autovalores nulos, porque k − 1 ≥ 1. El peso de un paseo es el producto de 1/d_x, a lo sumo δ^(−m). E ≤ T_{k−1}/δ usa que la diagonal de B^(m−2) no es negativa, lo que es cierto.

**Interpolación con signos.** Es el paso con más peso. Los productos absolutos en a son medias geométricas ponderadas de los productos en r y s − r. Como r y s − r son pares, en los extremos el valor absoluto no cambia nada, y las dos sumas coinciden por la simetría de U². Los exponentes nulos y el caso s = 2r están bien tratados. La paridad de r es imprescindible: con r impar mi control encuentra fallos.

**Conflictos.**
| Tipo | Uso | Coste por par | Conclusión |
|---|---|---|---|
| Color repetido | s = m−2, r = 0, a = g−1 | E | Correcto. Cada B_c² es diagonal y su suma es diag(B²). Incluye el retroceso. |
| Vértice repetido | s = m, r = 2, a = g | E | Correcto. Ya está incluido en el de símbolos. |
| Símbolo común | s = m, r = 2, a = g | 2E | Correcto. P_σB²P_σ es diagonal por la hipótesis de vecindad cerrada, y cada vértice tiene dos símbolos. |

A distancia 1 no hay conflicto. A distancia 2 solo puede repetirse el vértice, lo que ya se paga como color repetido. Quedan m(m−5)/2 pares a distancia al menos 3, con coste 2E cada uno. Sale C_k = binom(m,2) + m·max(0, m−5).

**Casos k = 2, 3, 7.** C₂ = 6, sin pares de símbolos. C₃ = 15 + 6 = 21, con tres pares antipodales contados una vez. C₇ = 91 + 126 = 217.

**Ejemplo de longitud 14.** 13/100 − 87/700 = 1/175 y D/d ≤ 434·10⁶·n^(−1/175). En n = 10¹⁵⁷⁵ el error es 0,434. El recuento lleva n^(91/50) y divisor 28. El umbral es explícito, pero enorme (unos 10¹⁵¹²). La arista sola con n = 4 cumple las hipótesis y justifica la reserva.

**Borrados y testigos.** Borrar b aristas resta 2b/N al grado medio, de donde sale R = N(d−D)/2. Una clase de color cuesta a lo sumo N/2 aristas y un símbolo a lo sumo N, porque las vecindades cerradas de sus portadores son disjuntas. Cada ciclo elegido cuesta mN/2 + 2mN = 5mN/2, y la maximalidad da ⌈(d−D)/(5m)⌉. La versión disjunta en aristas también es correcta.

**Listas de colores vedados.** La probabilidad de conservar una arista es al menos p(1−p)^L ≥ 1/(e(L+1)), también con listas más cortas. No hace falta independencia entre aristas, solo linealidad de la esperanza. En el subgrafo elegido ningún color presente está vedado por otra arista presente. Las variantes por salto y por posición son correctas. L = o(n^(1/175)) basta para n grande.

**Alcance.** El informe no afirma resolver Erdős 688. En el paquete no hay prueba de que el grafo del problema cumpla N ≤ n^0,87 y d ≥ 10⁻⁶n^0,13, ni de la contradicción aritmética posterior. El informe lo reconoce. El registro de Lean trata otros resultados y no lo he contado como apoyo.

## Controles ejecutados

* `verificar.py --self-test`: salida 10 y `VIOLATION`, como se espera. También con `python3 -O`.
* `packet_gate.py run` (10 s, 2G): PASS. El hash del script y `stdout_sha256` coinciden con el recibo congelado. Recibo propio: `recibo_revision.json`.
* `packet_gate.py check --strict-warnings`: PASS, 0 errores y 0 avisos. La herramienta no juzga las matemáticas.
* Lectura del verificador: usa enteros y racionales exactos, no depende de `assert`, y la conjugación y el doble recuento de `union2` son correctos.
* `control_independiente.py` (SHA-256 `52850d29976961397bb89c84b1eccb4a315370fb501a7a0b07b731c5510d2e07`), sin código común con el recibido: salida 0.
  * 227 casos con grafos, símbolos y colores, casi todos aleatorios, de 6 a 10 vértices y k = 2, 3, 4. Enumera todos los paseos y compara cada par de posiciones con E o 2E.
  * El máximo observado para símbolos a distancia al menos 3 es 181/93 de E. El factor 2 no se puede bajar a 1.
  * 20.000 casos de interpolación con matrices enteras simétricas, sin fallos. La mutación con r impar falla, como debe.
  * K₂₅₆ con color x xor y: 522.305.280 ciclos de longitud 4 frente a una cota de 329.554.828,125. Es la versión con grado mínimo δ = 255, más fuerte aquí que (1), que también es positiva porque D = 192 < 255. Los colores se repiten mucho.

## Observaciones menores

1. [cosmetic] El self-test solo altera la cota de E. No comprueba que el verificador detecte un fallo en la interpolación o en los conflictos. Reparación: añadir una mutación con r impar. Comprobado en mi control: esa mutación se detecta.
2. [cosmetic] En los grafos de hasta 5 vértices y en los ciclos, la cota (1) vale cero. Su único control con valor positivo es K₆₄, por fórmula cerrada y con colores privados. Reparación: añadir K₂₅₆ con xor. Comprobado: la cota se cumple.
3. [wording] `688.md` busca antecedentes del problema 688, no de este lema. El informe no afirma novedad. Antes de hacerlo habría que buscar resultados sobre ciclos arcoíris de longitud par, un tema con literatura previa. Lo digo de memoria y sin consultarlo, porque el encargo excluye la red.

## Lo que no he comprobado

* Ninguna formalización en Lean de este lema: el paquete no incluye ninguna.
* La enumeración con k = 7 en grafos distintos del ciclo de 14 vértices. Ese caso descansa en la prueba general y en los controles de trazas del paquete.
* Los corolarios de borrados, familias disjuntas y listas solo los he revisado a mano, salvo la desigualdad de ρ para L < 400.
* La aplicación a Erdős 688, la novedad del lema y la familia de modelos del autor.
