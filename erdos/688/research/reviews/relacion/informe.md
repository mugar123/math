# Revisión ciega R57 · B-57 «Contactos de grado polinómico en una banda»

Revisor: trabajador Orca `task_688df8792674`, familia Claude (Anthropic), modelo configurado `claude-opus-5-6`, esfuerzo alto. No conozco la familia del autor.
Fecha: 2026-12-26. Tiempo dedicado: unos 45 minutos.

**Digest revisado.** El fichero `SHA256SUMS` de `/workspace/Erdos688/.jobs/revision_relacion/` tiene SHA-256
`4d07d2ca9159ebfa3c0689084f214e084c4c083e16c89c706b0669aa1f18bd31`. Coincide con el encargo, y `sha256sum -c` da OK para los 14 ficheros.
Ficheros clave: `paquete/informe.md` `976fdd55…6bd5`, `paquete/verificar.py` `8259216e…8b83`, `paquete/gate0_receipt.json` `a3f627a7…e8`.

**Insumos leídos.** Solo los ficheros del manifiesto: `paquete/informe.md` (entero), `paquete/verificar.py`, `paquete/gate0_receipt.json`, `enunciado.txt`, los cinco `Grid*.lean.txt`, `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` y `revision-2350.md`. Los cinco últimos los leí después de fijar el primer veredicto. No he leído Kanvas, el chat compartido, el historial del ítem ni otras revisiones del proyecto.

**Primer veredicto** (guardado en `primer_veredicto.md` con marca 2026-12-26T00:03:11Z, antes de leer los demás ficheros del manifiesto): sin objeción matemática a las secciones 1 a 3. Hay observaciones de redacción y de alcance.

---

## A. Auditoría del paquete y controles mecánicos

| Control | Resultado |
|---|---|
| `sha256sum SHA256SUMS` | `4d07d2ca…bd31`, coincide |
| `sha256sum -c SHA256SUMS` | 14/14 OK; nada alterado antes ni después de la revisión |
| `python3 -I verificar.py --self-test` | `VIOLATION: resto=[(2, 3), (2, 5), (3, 5)] ordenadas=6 limite=4`, código 10 (el control negativo se dispara como se describe) |
| `packet_gate.py run --script …/paquete/verificar.py --out research/reviews/relacion/recibo_revisor.json --timeout 10 --mem 2G` | `RESULT: PASS`, exit 0, `status: pass` |
| `stdout_sha256` del revisor frente al congelado | `6a49babe41a66bf34d5b45aa7c41777c6613676e217d0b0dad0199bea5e60093` en ambos, **idénticos** (400 bytes) |
| `script_sha256` del revisor frente al congelado y al fichero en disco | `8259216ee07df17f3dced82651f70b01c8b364bbc47d24f447012f80966f8b83` en los tres, **idénticos** |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; lint de 1 script y recibo comprobados; `constants` omitido porque no se aporta `constants.json` |

**Lectura del verificador.** Toda la aritmética decisoria es racional (`Fraction`). No hay `assert`: `check` usa `SystemExit(10)`, así que el resultado no cambia con `python -O`. Para el logaritmo se usa `log(a/b)=2·atanh((a−b)/(a+b))` con 18 términos. La cola está acotada por `2t^37/(37(1−t²))`, lo cual es correcto porque se trata de una serie de términos positivos dominada por una geométrica de razón `t²`. Las direcciones de redondeo son conservadoras: `r` usa la cota superior de `log(25/9)`, `s` la inferior, y la escalera usa truncamientos por abajo de factores positivos.

**Lo que el verificador no comprueba**, como reconoce el propio informe: Mertens, Roth, la cota uniforme por filas, la poda real sobre primos y la geometría de los rectángulos. Las pruebas aritméticas usan 4 a 6 primos y calculan `R` solo sobre esos primos, sin casi cobertura. La afirmación de §5 de que el self-test «detecta errores en el factor de orientación» va algo más allá de lo que hace: solo ejercita `fee=2` en el triángulo (hallazgo 5).

**Control independiente del revisor** (`control_revisor.py` en esta carpeta, mpmath a 40 dígitos y simulación exacta):
- `r = 0.0216712475…`. Corte crítico `a·exp(√(3r)) = 0.4645559…`, dentro de (0.4645, 0.4646) ✔.
- Las siete filas de la tabla dan `c_*` = 7508.996, 426.462, 346.577, 211.132, 96.454, 7.070 y 12.096 (×10⁻⁶). Todas superan el valor «utilizable» declarado ✔.
- `L = 0.0653159888…`. La masa exacta de la región `{u,v∈(0.36,0.49], u+v≤0.87}` es `∫∫du dv/(uv) = 0.0654621…`. Por tanto L es una cota inferior, como debe ✔. `(L − 2log(49/36)/5000 − 3r)/4 = 44.731·10⁻⁶ > 44·10⁻⁶` ✔.
- `log²(49/36) = 0.09505 < 7(log(25/9)−1) = 0.15156` ✔.
- Simulación con **todos** los primos admisibles `n^{9/25}<p≤n` y residuos aleatorios: 20 semillas con n=2·10⁴ y 3 con n=2·10⁵, banda `≤n^{0.49}` y también con recorte `pq≤n^{0.87}`. Se cumplen `2·resto ≤ 3(t_x−1)_+` en cada columna y `4m ≥ M−3R`. No hay aristas repetidas, los colores son distintos en cada vértice y las etiquetas de cada vecindad cerrada son disjuntas. Ninguna violación. Los residuos aleatorios dejan muchos huecos, así que esto es solo un control de las desigualdades finitas.

---

## B. Enunciado (comprobado antes que la prueba)

El enunciado de cabecera es una afirmación estructural condicional sobre clases `a_p` para `n^{9/25}<p≤n` con a lo sumo `n/50000` huecos. **No** es una afirmación sobre `ε_n` ni sobre las partes (i) y (ii) de `enunciado.txt`, y el informe lo dice explícitamente («No se deduce una contradicción aritmética», «siguen abiertas»). No es vacuo: la hipótesis incluye las coberturas exactas, y la simulación del revisor y los testigos de `verificar.py` producen grafos con contactos y grado ≥ 2. Que en el corte 9/25 no existan coberturas es justamente lo abierto, así que el enunciado no se cumple trivialmente.

Las cuantificaciones son correctas cuando se leen con §2 y §3: existen `A,B` (según δ); para todo `T`, para todo `n ≥ n₀(T,δ,κ)`, uniformemente en las clases y en las exclusiones de masa ≤ 1/5000. Esta lectura solo aparece en §3 y no en la cabecera (hallazgo 4).

«Las propiedades pedidas» no se definen dentro del paquete (hallazgo 1). He verificado la lista explícita que el texto sí demuestra: grafo simple; cada arista tiene un único color; colores distintos en las aristas incidentes a un vértice; etiquetas de cada vecindad cerrada mutuamente disjuntas; dos colores de una fila comparten exactamente sus dos primos; y los números de aristas y vértices de las viñetas. De ahí se sigue además, de forma trivial, la condición `Resilient` de `GridCycle`: aristas − vértices ≥ 4·10⁻⁵n − n^{0.98} > n/250000.

---

## C. Revisión por secciones

### §1 Recuento finito: correcto
- `R = Σ(t_x−1)_+ = ΣN_p − (n−h)` es exacto, y `N_p ≤ n/p+1` da la cota ✔.
- Por el TRC, cada par coprimo `e={p,q}` define una sola clase módulo `pq` en `[1,n]`, de longitud `⌊n/Q⌋` o `⌈n/Q⌉`. Esto da `M ≥ 2nΣ1/Q − 2|V|` ✔.
- Paso clave, el recuento local. El emparejamiento ávido es maximal en el grafo de disjunción, así que el resto es una familia de 2-conjuntos que se cortan dos a dos: o una estrella (a lo sumo `t_x−1` filas) o un triángulo `{ab,ac,bc}` (3 filas y `t_x≥3`; ninguna cuarta fila corta a las tres). Por tanto `2·resto ≤ 3(t_x−1)_+`, con igualdad en el triángulo, y `M = 4m + 2Σresto ≤ 4m+3R` ✔. El factor 3 es óptimo localmente ✔. Vale para cualquier subfamilia `V`, de modo que excluir etiquetas no afecta a `R` ✔.
- Producto triple. Los dos contactos de `e` tienen colores `x≠y` porque `e` se empareja como mucho una vez por columna. Si los otros extremos comparten `r ∉ e`, entonces `pqr | x−y` con `0<|x−y|<n` y `pqr>n^{27/25}`: contradicción ✔. Esto excluye aristas repetidas y bucles, y da las vecindades cerradas disjuntas ✔.

### §2 Transferencia asintótica: correcta
- `Σ_{n^{9/25}<p≤n}1/p = log(25/9)+o(1)` y `|P|=o(n)` dan `R/n ≤ r+o(1)` ✔.
- Masa de banda `s−η+o(1)`. `2Σ_e1/Q_e = (Σ1/p)² − Σ1/p²` con diagonal `o(1)`; `|V| ≤ n^{2b}/2 = o(n)` porque `b<1/2` ✔. `c_* = ((s−η)²−3r)/4` ✔. La condición sobre `u` es la despejada ✔.
- Uniformidad. Los `o(1)` dependen solo de `n` (Mertens, `π(n)`, `Σ_{p>n^{a}}1/p²`), no de las clases ni de `E` ✔.
- Tabla: los siete valores se confirman de forma independiente (§A).
- **Recorte por producto.** Los rectángulos `(i/2000,(i+1)/2000] × (0.36, min(980,1739−i)/2000]` tienen exponente de producto ≤ 1740/2000 = 0.87 y son disjuntos en la primera coordenada ✔. Mertens en 260 intervalos fijos más la diagonal `o(1)` ✔. Cada par no ordenado de `V` aparece a lo sumo en dos orientaciones dentro de la región, así que la masa ordenada de la región ≤ `2Σ_V 1/Q` (la desigualdad va en la dirección correcta) ✔. `|V| ≤ n^{0.87}` por factorización única ✔. La pérdida por exclusión, por unión en las dos coordenadas, es ≤ `2η·log(49/36)+o(1)` ✔. El margen de 44.73·10⁻⁶ está confirmado.

### §3 Cuadrículas, grado mínimo y poda: correcta
- **Definición de cuadrícula.** `{x+id+jg : i,j∈{0,1,2}}`, igual que `tile`/`line` de `GridShape`. Con `d=kQ`, `k≤A`, y `g=lQJ`, `1≤l≤B`, se tiene `g ≥ QJ > Q(T+3)A ≥ (T+3)d > 2d`: nueve puntos distintos ✔. Además `Bg ≥ BQJ > BQ·n/(QB) = n` ✔. Cumple cada cláusula de `GridShape.Shape` (`0<d`, `Q|d`, `d≤AQ`, `Q|g`, `(T+3)d<g`, `n<Bg`, card 9, `z∈tile⊆S`). Es incluso más restrictiva, porque fija `g` en múltiplos de `QJ`.
- **Cota uniforme para una fila**, comprobada línea a línea. Bloques de longitud `A = N₀^{Roth}(δ/2)`. Los bloques poco densos más el resto aportan ≤ `δN/2 + A`, y si `N ≥ 4A/δ` hay ≥ `δN/(4A)` bloques densos. Por palomar en `k ≤ A` salen ≥ `ρN` inicios distintos, `ρ = δ/(4A²)`. Clases de índices módulo `J`: `N ≤ BJ` y `N/J → B` uniformemente, porque `n/Q ≥ n^{1−2b} → ∞` con `A,B,T` fijos. Las clases tienen entre `B−1 ≥ B/2` y `B` elementos. Por promedio, alguna clase tiene densidad de inicios ≥ ρ, y Roth (B/2 ≥ N₀(ρ)) da tres inicios en progresión de paso `lJ`, con `2l<B`. `A` y `B` no dependen de `T`, así que el orden ∃A,B ∀T ∀ᶠn es legítimo ✔.
- **Poda.** Cada vértice borrado aporta menos de `D₀` aristas. Argumento temporal: si el conjunto `L_e` de colores cargados a `e` por fallo de cuadrícula contuviera una cuadrícula, su primer color borrado tendría, en ese momento, los nueve presentes (cada uno se borra una única vez, y precisamente con cargo a `e`), luego no fallaría en `e`. Esto es una contradicción, y el argumento también vale si se borra por rondas simultáneas ✔. Cada arista se carga una sola vez, porque el color es único en cada extremo ✔. Total ≤ `D₀|V| + δΣN_e`, con `ΣN_e ≤ nΣ1/Q+|V|` ✔. En el recorte por producto: `D₀|V| ≤ 10⁻⁶n` y `ΣN_e ≤ n`, porque `Σ_V1/Q ≤ ½(Σ_{n^{.36}<p≤n^{.51}}1/p)² < 0.07`. Quedan ≥ (44.73−2)·10⁻⁶n − o(n) > 4·10⁻⁵n ✔. Al terminar, cada vértice superviviente tiene grado ≥ `D₀` y cada color superviviente tiene una cuadrícula completa de supervivientes en ambos extremos ✔.
- «Dos colores distintos en una fila comparten exactamente sus dos primos admisibles» es correcto por el producto triple ✔. La correspondencia con `common` requiere que `primes n` sean exactamente los admisibles (no lo puedo ver; véase «No comprobado»).
- Para cada línea de la tabla, con `D₀ = κn^{1−2b}`: `D₀|V| ≤ κn/2` y `δΣN_e ≤ δn`. Basta `δ+κ < c_*−c` ✔.

### §4 Alcance frente a GridResult: veredictos de aplicación correctos y prudentes
- Las negaciones de alcance son veraces: no se obtienen las 8 etiquetas autorizadas, las 4 cuadrículas por punto, el umbral de columna de `Network` ni la abundancia de diferencias de `Rich`.
- El esbozo del umbral 7 es correcto. Con `j ≤ 7` etiquetas, `j(j−1) ≤ 7(j−1) ≤ 7(t_x−1)`. El coste es ≤ `7R + 2δΣN_e` (el argumento temporal se aplica por orientación). En una columna viva, cada sentido deja un resto ≤ `j−1 ≤ t_x−1`, porque para `t_x ≥ 8` el triángulo (3 filas) también queda por debajo. Como hay `> 7(t_x−1)` incidencias, se mueven ≥ 5/7 de ellas. Tomando el sentido mayoritario, `M−7R ≥ εn` da ≥ `(5/28)(εn − 2δΣN_e)` contactos ✔. El informe solo afirma «contactos lineales dentro de ese núcleo de filas», sin cuadrículas sobre los contactos, y es correcto no afirmar más.
- La comparación `log²(49/36) < 7(log(25/9)−1)` se confirma. La conclusión «el déficit no prueba imposibilidad» es correcta.

### §5 Comprobación reproducible
Las afirmaciones se reproducen (32768 = 2¹⁵ familias, 81 residuos, poda 81 → 0 en 2 rondas) salvo el matiz del hallazgo 5.

---

## D. Hallazgos

1. **[wording]** Cabecera: «se obtiene un grafo simple con las propiedades pedidas». Las propiedades no se enumeran en el paquete.
   *Reparación:* enumerar las propiedades que §1 y §3 demuestran (lista en §B) y, si se pretende `Cyclic`, añadir la línea `aristas − vértices > n/250000`. *Comprobada:* sí; todas se siguen del texto.
2. **[wording / alcance]** El grafo se construye sobre pares no ordenados, representados en sentido creciente, excluyendo **ambas** etiquetas. En Lean, `Rich`/`Compatible` distinguen sentido (`e.1 ∈ labels∖E`, `e.2 ∈ hits`). No es un error porque el informe no reclama `Cyclic` ni `Rich`, pero cualquier transferencia tendría que fijar la orientación.
   *Reparación:* declarar que todas las filas tienen orientación creciente común. La disjunción de etiquetas no depende de la orientación. *Comprobada:* parcialmente; la definición de `Compatible` no está en el paquete.
3. **[wording]** En el recorte por producto, «banda original/inicial» no está definida.
   *Reparación:* basta cualquiera de las dos lecturas, `(n^{9/25},n^{1/2}]` o todos los admisibles. La prueba solo usa `Q ≤ n^{0.87}`, `p,q > n^{9/25}`, rectángulos contenidos en `(0.36,0.49]²` y `ΣN_e ≤ n`. *Comprobada:* sí.
4. **[wording]** El orden de cuantificadores de la tercera viñeta (∃A,B dependientes de δ = 10⁻⁶; ∀T; umbral de `n` dependiente de T) aparece solo en §3.
   *Reparación:* trasladarlo a la cabecera. *Comprobada:* sí.
5. **[cosmetic]** §5 dice que el self-test «detecta … errores en el factor de orientación», pero solo prueba `fee=2` en el triángulo.
   *Reparación:* rebajar la frase o añadir un caso negativo específico. *Comprobada:* sí (ejecutado).
6. **[alcance, no objeción]** El conjunto `Z` de posiciones excluidas de `robust_network`/`rich_network` (`|Z|² ≤ K²n`) no se trata. Quitar columnas de `Z` no está acotado sin un argumento adicional, porque el número de contactos por columna no está controlado. El informe no lo reclama.

Ningún hallazgo es un error ni un contraejemplo. No encontré ninguna grieta en el factor 3, en el producto triple, en la diagonal, en la escalera ni en el argumento temporal de la poda.

---

## E. Veredicto final

**Sin objeción matemática** al lema B-57 tal como se demuestra en §1 a §3 (con las tres viñetas y sus constantes) ni a los veredictos de alcance de §4, con las observaciones de redacción 1 a 6. «Sin objeción» no significa «correcto»: es una revisión en prosa de una sola familia, apoyada en resultados clásicos (Mertens y Roth cualitativo) que no he re-demostrado.

### Separación pedida
- **Auditoría del proyecto y del paquete:** digest correcto, 14/14 ficheros íntegros y paquete inalterado. `packet_gate run` da PASS con `stdout_sha256` y `script_sha256` idénticos al recibo congelado. `packet_gate check --strict-warnings` da PASS con 0 errores y 0 avisos.
- **lean_gate:** no ejecutado por mí; el encargo lo reserva al orquestador. B-57 no tiene formalización Lean en el paquete. `195-serial.log` registra un PASS sobre **otros** módulos (`GridCycle`, `GridResult`, etc.) y no certifica este lema.
- **Revisión entre familias:** esta es **una** revisión ciega completa de la familia Claude sobre el digest `4d07d2ca…bd31`. Hace falta al menos otra familia sobre el mismo digest para hablar de convergencia.
- **Estado del problema original:** las partes (i) y (ii) de Erdős 688 siguen **abiertas**. B-57 no implica nada sobre `ε_n`.

## F. No comprobado
- Las definiciones de `PrimeBridge.Admissible`, `long`/`spread`/`distant`, `kept`, `primes n`, `labels`, `hits`, `Compatible` y `Network` no están en el paquete. Por eso no puedo confirmar «exactamente la escala de `long`», «punto fijo de `kept`» ni que `primes n` sean los admisibles. Las cuadrículas propias del informe satisfacen `Shape` con independencia de `long`.
- No he re-demostrado Mertens ni Roth; los uso como resultados clásicos con la forma cualitativa citada.
- No he ejecutado Lean ni `lean_gate`, ni he consultado fuentes externas.
- La simulación del revisor tiene muchos huecos y no explora el régimen de casi cobertura.
