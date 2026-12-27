# Revisión ciega R116 · B-116 (déficit fraccionario con todos los primos de la mitad superior)

Revisor: worker Orca task_7c8f7029dcaa, familia Claude (Opus). Fecha: 2026-12-26.

Paquete: /workspace/Erdos688/.jobs/revision_separadores/, SHA256SUMS con digest
c5a6b1a47af492a4862c27bf99e97d195ceb8dc11312fb539fe70bcfe86ea341.

## Primer veredicto (antes de cualquier otra lectura)

Leído solo paquete/informe.md, enunciado.txt y verificar.py. Primera impresión: el enunciado (1) es
coherente y no vacío; la fórmula (2) y el bloque de dos 4-ciclos con el mismo primo mayor parecen
correctos; el paso que soporta el peso es la separación por etiquetas (sección 4) y la extracción
de pares de progresiones (sección 3). Veredicto provisional: sin objeción matemática, pendiente de
comprobación línea a línea y de los controles.
2026-12-26T06:44:16Z

## Entradas leídas

Guía `.agents/skills/blind-review/SKILL.md`; del manifiesto (todas con `sha256sum -c` OK y digest del
manifiesto c5a6b1a4…6ea341 coincidente): `paquete/informe.md`, `paquete/verificar.py`,
`paquete/gate0_receipt.json`, `enunciado.txt`, `documentacion.txt`, y una ojeada a las cabeceras de
`688.md`, `revision-2350.md` (recomprobación de antecedentes), `688_estado.txt`, `688_map.tsv`,
`195-serial.log`, que no intervienen en B-116. No he leído el PDF de Bloom–Sisask citado por
`documentacion.txt` (está fuera del manifiesto).

## Controles ejecutados

| Control | Resultado |
|---|---|
| `sha256sum SHA256SUMS` | c5a6b1a47af492a4862c27bf99e97d195ceb8dc11312fb539fe70bcfe86ea341, coincide |
| `sha256sum -c SHA256SUMS` | 10/10 OK |
| `verificar.py --self-test` (fallo plantado: etiqueta duplicada) | `VIOLATION: etiquetas comparables 0 1`, salida 10 (falla como debe) |
| `verificar.py --cruce` (fallo plantado: arista prima entre ciclos) | `VIOLATION: cruce con diferencia prima 0 1 63097`, salida 10 |
| `python3 -O verificar.py` | mismo stdout (sha 0e9be5c4…), no depende de `assert` |
| `packet_gate.py run --timeout 10 --mem 2G` → `recibo_revisor.json` | PASS; script_sha256 ff822ef5…c0a6c = congelado; stdout_sha256 0e9be5c4…02d742 = congelado |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | PASS, 0 errores, 0 avisos (constants no suministrado) |
| Control propio `scripts/control_revisor.py` (sha b33586ae…) | (2) comprobada por fuerza bruta en 475 conjuntos con n≤26; bloque a escala n=110, p=107, h=18,24: \|H\|=17=m+4, I=16=m+3, F=17 por PL (HiGHS); modo `--plantado` falla como debe |

## Comprobación del enunciado

- Definiciones: P = todos los primos de (n/2,n], una clase por primo para I; masa unitaria por primo
  repartida entre clases para F, con F = max Σ min(1,d_x). Es la relajación lineal natural del problema
  de cobertura máxima; F(H)=|H| equivale a que H admita una cobertura fraccionaria completa con P.
- (1) no es vacío: |H|=F=m+4g, I=m+3g con g→∞; la brecha F−I=g es real.
- Alcance: la propia sección 1 declara que H no es un conjunto de huecos del #688 y que la pérdida es
  o(n/log n). No se afirma nada sobre εₙ. Correcto y bien acotado.

## Sección 2 (fórmula (2) y bloque)

- Toda clase de p>n/2 toca a lo sumo dos enteros de [1,n], a distancia p. Cota superior de (2):
  asignando cada punto cubierto a un único primo, los primos con dos puntos asignados forman un
  emparejamiento arcoíris, luego cubiertos ≤ m+ν y ≤|H|. Inferior: emparejamiento máximo más un punto
  libre por primo libre (todo primo tiene una clase por cualquier entero): min(|H|,m+ν). Correcto;
  verificado además por fuerza bruta.
- Colores del 4-ciclo: diferencias p−h, p, p−2h, p−h; las diferencias h dentro de X y de Y no están en P.
  Los dos emparejamientos perfectos tienen colores {p−h,p−h} (no arcoíris) y {p,p−2h}. Con dos ciclos
  de igual p y {h₁,2h₁,h₂,2h₂} de cuatro elementos (equivale a cinco colores distintos), ν del bloque
  es 3: 4 exigiría p dos veces; 3 se logra con p, p−2h₁ y p−h₂. Correcto.
- Fraccionario: ½ por arista; cada punto tiene grado 2 en su ciclo (d=1); p y p−hᵢ gastan 1, p−2hᵢ
  gastan ½. Las dos medias restantes cubren un aislado; m−5g primos enteros cubren el resto:
  g+(m−5g)=m−4g aislados. Requiere m≥5g, cierto. F=|H|=m+4g. Con colores disjuntos y sin aristas
  entre bloques ni hacia aislados, ν=3g e I=m+3g. Correcto.

## Sección 3 (colores: dos progresiones)

- k, R, g: r_k ~ k log k < L, así que r_k≤2L; log R ≤ k(ℓ+log2) ≤ (1−ℓ^{-1/2})L(1+log2/ℓ) ≤
  L−L/(2√ℓ). log g = k log2 − O(log k) = (log2+o(1))L/ℓ. Correcto.
- Primos de [3n/5,5n/8]: ~n/(40L), todos >R y por tanto coprimos; por casillas una clase a mod R con
  ≫n/(RL) de ellos; índices j∈[1,N]. Correcto.
- Lema de las dos progresiones: si para un extremo j los pasos tienen {t,2t} intersecándose dos a dos,
  cada paso es t₀/2, t₀ o 2t₀ (de hecho a lo sumo 2 a la vez); total ≤3M progresiones; muestreo 1/4 y
  borrado: conjunto sin progresiones de tamaño ≥13M/64 ≫ N/L, mientras que (3) da
  N·exp(−c(log N)^{1/12}) = o(N/L) porque log N ≥ L/(2√ℓ). Contradicción válida. La correspondencia
  índice→primo (paso t ↦ h=Rt) es correcta y R|h.
- Iteración: 5g = o(|A|) porque log g ≤ 0,7·L/ℓ ≪ L/(2√ℓ) − ℓ. hᵢ ≤ n/80 porque p−2hᵢ ≥ 3n/5 y
  p ≤ 5n/8. Correcto.

## Sección 4 (separación con etiquetas)

- CRT: x≡−p (r∈S), x≡0 (r∉S). Como R|h y r∤p (p>r), los puntos de X tienen exactamente los divisores
  auxiliares fuera de S y los de Y exactamente S. Correcto.
- Posiciones: X ⊂ [1,R+n/80], Y ⊂ [p−h+1, R+5n/8] ⊂ (3n/5, n]; amplitud de cada mitad < n/2, luego no
  hay aristas dentro de una mitad. Entre Y de etiqueta S' y X de etiqueta S≠S' (también los dos ciclos
  del mismo bloque, que tienen etiquetas distintas): r∈S'∖S divide a ambos, y la diferencia
  ≥ 3n/5−R−n/80 > 2L ≥ r, no es prima. Distinción de puntos: listas de divisores distintas. Las únicas
  aristas son las cuatro de cada ciclo. Correcto.
- Aislados en [3n/10,2n/5]: distancia ≤ R+13n/40 < n/2 a todo punto, disjuntos de los ciclos, y
  m−4g ≤ n/10 enteros disponibles. Correcto.

## Sección 5 (optimalidad del esquema)

- La matriz A_il = Π_j(u_ij − v_lj) es diagonal con diagonal no nula bajo las hipótesis; la expansión da
  2^k sumandos de rango 1, luego s ≤ 2^k. La construcción es un caso del esquema (x≢y en cada r para
  la misma pareja; r∈S'∖S para parejas cruzadas). Con producto de los módulos ≤ n, k ≤ (1+o(1))L/ℓ.
  Correcto y acotado explícitamente a este esquema; no es una cota inferior general.

## Sección 6 y verificador

El verificador comprueba las instancias n=10⁵, 2·10⁶, 3·10⁷ (g=3,5,10): grafo inducido completo entre
los 8g puntos, testigos de divisibilidad, intervalo de aislados, óptimo entero 3 por bloque por
enumeración, grados y masa del reparto ½. Supuesto oculto declarado: I y F se imprimen por las fórmulas
m+3g y m+4g (vía (2) y el reparto explícito), no por una optimización global; esto es coherente con la
prueba y mi control independiente confirma (2) y F por PL a escala pequeña. Permite clases distintas
mod R por bloque, lo que el texto declara y no afecta a la prueba (solo se usa R|h). El verificador no
sustituye la parte asintótica, como el propio informe dice.

## Hallazgos

1. [cosmetic] Sección 3, (3): el teorema 1 de Bloom–Sisask (arXiv 2302.07211) da, según recuerdo,
   exponente 1/9; el 1/12 corresponde a Kelley–Meka. La forma citada es más débil y por tanto queda
   implicada, así que no hay error, pero la atribución "teorema 1" con 1/12 es imprecisa. No lo he
   cotejado con el PDF (fuera del manifiesto). Observación: bastaría cualquier cota
   N/(log N)^{1+δ}, δ>0 (p. ej. Bloom–Sisask 2020), porque log N ≍ L/√ℓ.
   Reparación: citar Kelley–Meka para 1/12 o escribir 1/9. (checked: no contra la fuente)
2. [cosmetic] Sección 3: "a lo sumo tres opciones por extremo" es correcto pero holgado (son a lo sumo
   dos). Sin efecto.
3. [wording, menor] Sección 5: la hipótesis "producto a lo sumo n" se motiva por R|h≤n/80 de la propia
   construcción; conviene decirlo para que la optimalidad no se lea como general. El texto ya limita
   el alcance en su última frase.

No he encontrado gaps, errores ni contraejemplos.

## Veredicto final

Sin objeción matemática sobre el digest c5a6b1a47af492a4862c27bf99e97d195ceb8dc11312fb539fe70bcfe86ea341.
El teorema (1) es correcto tal como está enunciado, bajo (3) y el teorema de los números primos.
"Sin objeción" no es "correcto": es una revisión de una sola familia.

Separación de estados:
- Auditoría del paquete: manifiesto y hashes OK; verificador reproduce el stdout congelado; fallos
  plantados detectados.
- packet_gate: run PASS y check --strict-warnings PASS (no es lean_gate; no hay Lean en este paquete).
- lean_gate: no aplicable / no ejecutado por mí.
- Revisión entre familias: esta es una revisión (familia Claude); la convergencia requiere otras
  familias sobre el mismo digest.
- Problema original #688: sin cambio; B-116 trata un conjunto H aislado, no huecos de una selección
  de los primos bajos, y no dice nada sobre εₙ.

## Lo que no he comprobado

- El enunciado exacto del teorema 1 de Bloom–Sisask contra el PDF.
- La familia del autor (no conocida); no he leído otras revisiones ni Kanvas.
- Una optimización global de I y F en las instancias grandes del verificador (solo por fórmula y a
  escala n=110 por PL).
2026-12-26T06:45:47Z
