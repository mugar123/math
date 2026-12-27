# Revisión matemática independiente · R119 · B-119 «Cuántos huecos se pueden reparar bajando el corte»

Revisor: trabajador de revisión ciega, familia Anthropic (Claude). Fecha: 2026-12-26.
Tiempo empleado: aproximadamente 50 minutos.

**Digest del manifiesto revisado.** `SHA256SUMS` de `/workspace/Erdos688/.jobs/revision_reciclado/`
con SHA-256 `9de5f4b6acab51f16b0ac0f54332fb6c4e11a3b00bf52a978e82c05b3ab9c75d`.
`sha256sum -c SHA256SUMS`: las doce entradas verifican (OK). Ficheros del paquete:

- `paquete/informe.md` `d7540d881b54c0d2cbb5dcc8ddb4588c3d6a26969d50216df565e25161e1d6b4`
- `paquete/verificar.py` `65c3c7759b662af31e05a21f47af8593173f599381d4ac8dcfeb0c88f4da79ca`
- `paquete/gate0_receipt.json` `82016b171a879878a5c80ca4f52a14d048577587f86090bd3e4afa842110ceff`

**Entradas leídas.** `.agents/skills/blind-review/SKILL.md`; `SHA256SUMS`; `paquete/informe.md`;
`paquete/verificar.py`; `paquete/gate0_receipt.json`; `enunciado.txt` (`-RealBridge.lean`, leído solo
como definiciones); `documentacion.txt`; y, ya después de registrar el veredicto inicial,
`statement_checks-parte-II.md`, `688.md` y `revision-2350.md`. No leí el estado de Kanvas, el chat
compartido ni el historial del ítem. De `688_estado.txt` solo vi la cabecera del mapa de lemas y no
la usé como evidencia; `688_map.tsv` y `195-serial.log` no entran en mi juicio.

**Veredicto inicial** (registrado en `primer_veredicto.txt`, 2026-12-26T07:06:22Z, antes de leer nada
más que el enunciado, el informe, el verificador y el recibo): sin objeción a los teoremas 1 y 3 ni al
corolario 2; la cadena (5) → (4) → (6) → (1) parece correcta y el punto delicado de (7) —uso del error
*relativo* en `s/r` en vez de un error aditivo frente a `H_n(y)/Q` no acotado— parece correcto.
Candidatas a objeción apuntadas entonces: uniformidad del `o(1)` de (6) sobre pares `(z,y)` variables;
exclusión del rango `y>n^{1/2}` en `D_n`; dirección de `k_p ≤ ⌈n/p⌉`; validez de Mertens con error
relativo cuando `log z/log y → 0`. Las cuatro quedaron resueltas a favor del autor tras el examen.

## Veredicto final

**Sin objeción.** No he encontrado ningún paso falso, ninguna laguna que invalide un enunciado ni
ningún contraejemplo. «Sin objeción» no es «correcto»: abajo digo qué no comprobé. Las afirmaciones
están además bien delimitadas: el informe no pretende resolver ninguna de las dos partes del problema
688 y lo dice explícitamente en tres sitios (final de §1, final de la nota de la parte I en §5, y la
etiqueta «La afirmación es condicional» de la consecuencia).

## 1. El enunciado antes que la prueba

- `H_n(y)` = mínimo de enteros de `[1,n]` sin cubrir eligiendo una clase por primo `y<p≤n`, corte real
  y desigualdad estricta. Coincide con `Erdos688Prop`/`epsilonFunction` de `-RealBridge.lean`
  (`(n:ℝ)^ε < p ∧ p ≤ n`, una función `a` común, testigo `p` dependiente de la posición, supremo con la
  convención real de Lean). `h_n(a)=0 ⟺ Erdos688Prop n a`, y `ε_n = sup{a : h_n(a)=0}` corresponde al
  `sSup`. La parte II del archivo Lean (`epsilonFunction =o[atTop] 1`) es exactamente `ε_n → 0`.
- **Monotonía**, que el informe usa sin demostrar y que es correcta: si `a<a'` entonces
  `(n^{a'},n] ⊂ (n^a,n]`, y extender una asignación con clases arbitrarias solo puede cubrir más; luego
  `h_n` es no decreciente en `a` y `{a : h_n(a)=0}` es un intervalo inicial. De ahí que `a<ε_n` implique
  `h_n(a)=0`, que es lo que exige el corolario 2 y el paso `ε_n ≤ D_n`.
- **No vacuidad y degeneraciones.** `h_n(1)=n>0` (no hay primos admisibles), luego `ε_n ≤ 1`; y §5
  prueba `ε_n L → ∞`, luego el conjunto no es vacío para `n` grande. Los casos degenerados `n ≤ 2`
  quedan fuera por «n suficientemente grande».
- El enunciado del teorema 1 no es vacuo: para `C < Φ(α)` da cobertura completa, y `Φ(1/2)=1-\log 2`
  exactamente (comprobado numéricamente: ambos `0.3068528194400547`).

## 2. Las dos implicaciones del corolario 2

Ambos sentidos son correctos y van en la dirección anunciada.

- **Parte II ⇒ (2)**, por contrarrecíproco: si (2) falla para algún `a∈(0,1)`, hay una subsucesión con
  `h_n(a) ≤ CQ`; como `Φ(r)→∞` cuando `r→0⁺`, existe `α>0` fijo con `C<Φ(α)`, y (1) da `h_n(αa)=0` en
  los términos grandes de esa subsucesión, es decir `ε_n ≥ αa>0`: `ε_n ↛ 0`. Correcto, y la negación
  usada («subsucesión con el cociente acotado») es la negación exacta de `h_n(a)/Q→∞`.
- **(2) ⇒ parte II**, también por contrarrecíproco: si `ε_n ↛ 0`, hay `a>0` fijo y una subsucesión con
  `ε_n > a`; por monotonía `h_n(a)=0`, luego `h_n(a)L/n = 0` no tiende a infinito y (2) falla.
- La tercera frase («`h_n(a)=o(Q)` en una subsucesión obliga a `liminf ε_n ≥ a`») es correcta: para
  cada `α<1` fijo se tiene `o(1)<Φ(α)` a la larga, luego `ε_n ≥ αa`; se toma `liminf` y después `α→1`.
  El orden de los límites que indica el texto es el necesario.
- *Observación de presentación* (no objeción): para `a>1/e` la condición (2) es automática por el
  recuento `Σ⌈n/p⌉ ≥ n`, de modo que el contenido real de (2) está en los `a` pequeños; por monotonía,
  (2) para todo `a≤a₀` implica (2) para todo `a∈(0,1)`. Enunciarlo así aclararía dónde está la carga.

## 3. El criterio elemental (3)

Correcto como criterio **suficiente**, y la aritmética asintótica cuadra.

- `m=π(n)-π(n/2)`, `m/Q→1/2` por el teorema de los números primos.
- Cada primo borrado `p>n/2` cubría a lo sumo `⌈n/p⌉=2` puntos, luego tras el borrado hay a lo sumo
  `h+2m` posiciones libres. La hipótesis `n^a<n/2` es la que garantiza que los primos nuevos
  `(n^b,n^a]` y los borrados `(n/2,n]` son disjuntos, y los de `(n^a,n/2]` conservan su clase.
- La elección voraz deja a lo sumo la fracción `1-1/p`; el producto se acota por
  `∏(1-1/p) ≤ \exp(-Σ1/p)`, que es la dirección correcta para que (3) sea suficiente.
- Mertens: `exp(-Σ_{n^b<p≤n^a}1/p) → b/a`, y con `h≤CQ`, `m∼Q/2`, la condición `(C+1)(b/a)<1/2` es
  exactamente `b/a<1/(2+2C)`. Coincide con lo escrito.
- La reparación final asigna un primo borrado por posición libre, lo que exige «restantes ≤ m», que es
  literalmente (3). Sin circularidad con el teorema 1.

## 4. Las asignaciones simultáneas y la desigualdad (4)

El argumento probabilístico me parece correcto, y lo he comprobado además de forma exhaustiva en
tamaños pequeños contra el **mínimo verdadero** `H_n(z)` (véase §8).

- La atribución disjunta es el ingrediente que permite borrar los `R` primos liberados **a la vez**:
  los puntos atribuidos a un primo no liberado siguen cubiertos por su propio primo, y los atribuidos
  a un primo liberado han quedado cubiertos por las clases nuevas. Sin atribución disjunta el borrado
  simultáneo sería falso; el informe lo usa en el lugar exacto donde hace falta.
- `E(U)=s·h` es una igualdad exacta (cada hueco sobrevive con probabilidad `∏(1-1/q)=s`); no se usa
  independencia, solo linealidad. `E(R) ≥ Σ_p [(1-s)^{k_p}-E]_+` porque la probabilidad es `≥0` y `≥`
  la cota (5).
- El orden de operaciones es el que el informe reivindica: se elige una realización con `U-R` no mayor
  que su esperanza y **después** se toma la parte positiva, usando que `x↦[x]_+` es monótona. No hay
  intercambio de esperanza y parte positiva.
- La reasignación cubre `min(R,U)` huecos distintos (un primo por hueco; que alguno cubra dos solo
  ayuda), luego quedan `[U-R]_+`.
- Las dos relajaciones anunciadas son válidas y en la dirección correcta: `k_p ≤ ⌈n/p⌉` y `(1-s)^k`
  decreciente en `k` hacen que sustituir `k_p` por `⌈n/p⌉` **debilite** la cota; y restringir la suma a
  un subconjunto predeterminado (determinista, no dependiente del azar) también, por no negatividad de
  los sumandos. `k_p=0` con la convención `(1-s)^0=1` es coherente: ese primo se libera con
  probabilidad uno.

## 5. La comparación condicional de (5)

Es el paso que más me interesaba y lo doy por correcto.

- En el experimento auxiliar cada punto queda cubierto con probabilidad `1-s` **independientemente**
  entre puntos (las marcas son independientes por par `(q,punto)`), luego la probabilidad de cubrir
  `k` puntos es exactamente `(1-s)^k`.
- El híbrido sustituye un primo cada vez y condiciona en todos los demás (mezcla de primos ya
  sustituidos y aún auxiliares); la independencia entre primos se mantiene en ambos experimentos, y el
  número `j` de puntos pendientes queda determinado por el condicionamiento.
- `j=0` y `j=1` no cambian la probabilidad condicional (en `j=1` ambas valen `1/q`); para `j≥2` el
  auxiliar vale `q^{-j} ≤ q^{-2}` y el real es `≥0` (vale `1/q` si los `j` puntos son congruentes
  módulo `q`, lo que solo ayuda). La pérdida por primo es `≤ q^{-2}` y telescopia a `E`.
- No se usa equidistribución ni coprimalidad de las diferencias, como afirma el texto, y la cota es
  uniforme en `k`.
- **El término `-E` no es prescindible.** En mi comprobación exhaustiva propia, con `n=9` y un único
  primo nuevo `q=2`, el conjunto `S={1,2}` tiene probabilidad real `0` frente a `(1-s)^2=1/4`, y la
  holgura de (5) es exactamente `0`: `E=1/4` se consume por completo. El `--self-test` del autor
  detecta precisamente ese caso.

## 6. Mertens en intervalos variables y el cálculo (6)

- `s=(1+o(1))\log z/\log y` con `z→∞` es un enunciado de error **relativo**, y eso es lo que da el
  tercer teorema de Mertens: `∏_{p≤x}(1-1/p)=e^{-γ}/\log x\,(1+O(1/\log x))`; el cociente deja
  `(\log z/\log y)(1+O(1/\log z))`. Es uniforme en `y>z` y **no se degrada cuando `log z/log y → 0`**,
  que es justamente el régimen que §5 necesita. `E=Σ_{q>z}q^{-2}=o(1)` por la misma hipótesis `z→∞`.
- La descomposición por `k=⌈n/p⌉` es correcta: `⌈n/p⌉=k ⟺ n/k ≤ p < n/(k-1)`, y por el teorema de los
  números primos el recuento normalizado tiende a `1/(k-1)-1/k=1/(k(k-1))`. Para `k` fijo, todos esos
  primos superan `y` porque `y=o(n)`. El caso `k=1` aporta a lo sumo un primo.
- Los tres errores están bien acotados y en ambos sentidos: el recorte por `E` da
  `0 ≤ Σ(1-s)^{k} - Σ[(1-s)^{k}-E]_+ ≤ E·π(n)`, con `E·π(n)/Q=o(1)`; la cola `k>K` equivale a `p<n/K`
  y se acota por `π(n/K)/Q → 1/K`, que coincide con la cola `Σ_{k>K}1/(k(k-1))=1/K` de la serie; y los
  coeficientes `(1-s)^k ≤ 1` dan la uniformidad en `s∈[0,1]`. El paso `K→∞` es el intercambio de
  límites habitual; el informe lo escribe muy comprimido pero es correcto.
- La suma de la serie es exacta: `Σ_{k≥2}u^k/(k(k-1)) = u+(1-u)\log(1-u)`, que con `u=1-s` es
  `1-s+s\log s=F(s)`. Lo verifiqué simbólicamente y numéricamente (`s=0,0.1,0.5,0.9,1` coinciden a
  ocho decimales con `F(s)`), y la identidad de truncamiento que usa el verificador
  (`alt - v = t^{40}/40`) la reproduje con fracciones exactas.
- Comprobación numérica directa de (6) con primos reales hasta `n=10^7`: la convergencia es la
  esperada y el residuo lo domina `E ≈ 1/(z\log z)`, es decir, se degrada cuando `z` es pequeño
  (p. ej. `a=0.3, b=0.05` todavía está a `0.17` de `F(s)` en `n=10^7`), y es rápida cuando `z` crece
  (`a=0.4, b=0.3`: diferencia `-0.0002`). Esto es coherente con la hipótesis `z→∞` y **no** es una
  objeción, pero indica que cualquier versión efectiva de (1) necesitará `z` con `\log z` grande.
- El paso de (4)+(6) a (1) con `z=n^b`, `y=n^a`, `s→α=b/a`, `F(s)→F(α)` por continuidad, es correcto,
  y la forma `(α+o(1))h_n(a)` es legítima porque el `o(1)` acompaña a `s` de modo multiplicativo
  exacto.

## 7. El supremo suavizado, (7) y su consecuencia

Es la parte más delicada y la doy por válida.

- `Φ(r)=1/r-1+\log r` es continua y estrictamente decreciente en `(0,1]` (`Φ'(r)=(r-1)/r^2<0`), con
  `Φ(1)=0` y `Φ(0^+)=+∞`, luego `r(t)` está bien definida para `t≥0` y `r(0)=1`. Verificado
  numéricamente también.
- `ε_n L→∞`: con el centro `c=⌈n/2⌉` y la clase de `c` para `y<p≤n/2`, un punto `x≠c` queda sin cubrir
  exactamente cuando `|x-c|` es `y`-liso (nótese que `|x-c| ≤ n/2`, por lo que ningún factor primo
  puede caer en `(n/2,n]` y el argumento cierra); el recuento
  `≤ 1+2(1+L/\log 2)^{π(y)}` es polilogarítmico en `n` para `y` fijo, luego `o(Q)`, y los `m∼Q/2`
  primos de `(n/2,n]` bastan para taparlos uno a uno. Correcto.
- `\limsup ε_n ≤ 1/e`: de `Σ_{n^a<p≤n}⌈n/p⌉ ≥ n` y `Σ n/p + π(n) = n(\log(1/a)+o(1))`. Correcto, y es
  lo que garantiza que el rango `y ≤ \sqrt n` del supremo contiene todos los cortes relevantes, de
  donde `ε_n ≤ D_n` usando `r(0)=1`. También hace falta `n^a ≥ 2`, que lo da `ε_n L→∞`.
- La contradicción: con `z=y^{λ r}` se tiene `\log z = λ r\log y > λ(1+η)ε_n L → ∞` y `z<y≤\sqrt n`,
  luego las hipótesis de §4 se cumplen **a lo largo de esa subsucesión**, que es todo lo que (6)
  necesita (no hay doble límite oculto). La identidad
  `F(s)-sH_n(y)/Q = 1-t+s\log t` con `t=s/r` y `H_n(y)/Q=Φ(r)` es exacta: la verifiqué
  algebraicamente y con 200 000 ternas aleatorias `(r,t)`, sin discrepancias, igual que la desigualdad
  `1-t+s\log t ≥ F(t)` (que solo usa `s=tr≤t` y `\log t<0`).
- **La afirmación clave sobre los errores es correcta.** En toda la cadena se usa el `s` exacto de (4)
  delante de `H_n(y)`, de modo que un `H_n(y)/Q` no acotado nunca se multiplica por un error aditivo;
  el único error que toca a `r` es el **relativo** de Mertens dentro de `t=s/r → λ`, y el único error
  aditivo, el `o(1)` de (6), va frente a `Q`. Si el autor hubiera sustituido `s` por `\log z/\log y`
  con error aditivo, el argumento se rompería exactamente aquí; no lo hace.
- De `F(t)→F(λ)>0` sale `H_n(z)=0` a la larga, es decir `ε_n ≥ \log z/L > λ(1+η)ε_n > ε_n`, absurdo.
  Como el razonamiento vale para cada `η>0` y ya se tiene `ε_n ≤ D_n`, se concluye (7). Correcto.
- **Consecuencia condicional.** `r(h_n(a)/Q) ≤ D_n/a` exige `n^a∈[2,\sqrt n]`, de ahí la restricción
  `a ≤ 1/2`, que el informe sí enuncia. Si la parte II es cierta, `D_n→0`, luego `r→0`, y de
  `rΦ(r)→1` sale `h_n(a)/Q=Φ(r) ≥ (1-o(1))/r ≥ (1-o(1))a/D_n = (1-o(1))a/ε_n`. Correcto, y el carácter
  condicional está declarado. La restricción `y ≤ \sqrt n` del supremo es, por tanto, un ingrediente
  cargado y no un detalle cosmético: es la razón de que la consecuencia se limite a `a ≤ 1/2`.

## 8. Controles ejecutados

**Verificador del paquete.**

- `python3 -I .../paquete/verificar.py --self-test` → `VIOLATION: sustitución 9 [2] 3 0`, salida 10.
  El autoensayo planta un fallo real (anula `E`) y el control lo detecta; el caso detectado es
  justamente el extremo donde (5) es ajustada.
- `packet_gate.py run --script <abs>/verificar.py --out research/reviews/reciclado/recibo_revisor.json
  --timeout 10 --mem 2G` → `RESULT: PASS (0 error(s), 0 warning(s))`, salida 0. Mi recibo da
  `stdout_sha256 = 8fc909709183014708f7823e81b3dad133ee9e55b24a29078b3a3eff093cc3e1` y
  `script_sha256 = 65c3c7759b662af31e05a21f47af8593173f599381d4ac8dcfeb0c88f4da79ca`, **idénticos** a
  los del recibo congelado `gate0_receipt.json`; la única diferencia entre ambos recibos es
  `wall_seconds` (0.367 frente a 0.517 en una segunda ejecución de control, lo que confirma que la
  ejecución es real y no una copia del recibo).
- `packet_gate.py check --packet-dir .../paquete --strict-warnings` → `RESULT: PASS (0 error(s),
  0 warning(s))`; `constants` se salta por no haberse suministrado.
- Lectura del verificador: usa `Fraction` (aritmética exacta), no toca red ni ficheros, y sus
  comprobaciones pasan por `exigir(...)`, no por `assert`, de modo que **siguen activas bajo
  `python3 -O`**; lo confirmé ejecutándolo con `-O` (sigue dando `CONTROL_OK` y sigue fallando el
  `--self-test`). `control` comprueba (5) sobre todos los subconjuntos de `[1,n]` y la igualdad exacta
  `E(U)=s·h`; `reparar` comprueba la desigualdad en esperanza y la existencia de una realización que
  alcanza `max(0, esperado)`, es decir (4); `productos` comprueba la identidad de la serie con una
  identidad de truncamiento exacta. No veo teatro de verificación.

**Comprobaciones propias, con código escrito por mí y aritmética exacta.**

- (5) reverificada por fuerza bruta con enumeración por residuos (no por máscaras de bits) para
  `(n,primos) ∈ {(9,[2]), (9,[2,3]), (10,[3,5]), (12,[2,3,5]), (11,[2,3,5,7]), (13,[3,5,7])}` y todos
  los subconjuntos de tamaño `≤4`: se cumple siempre; holgura mínima `0` en `(9,[2])`. Además verifiqué
  la supervivencia exacta de un hueco con probabilidad `s`.
- (4) **de extremo a extremo** contra el mínimo verdadero: calculé `H_n(y)` y `H_n(z)` por búsqueda
  exhaustiva sobre todas las asignaciones y comparé con la cota (4) evaluada sobre todas las
  asignaciones óptimas y las dos atribuciones por orden, para
  `(n,z,y) ∈ {(8,1,3),(9,1,3),(10,2,5),(11,1,5),(11,2,5),(12,2,5),(13,2,7),(13,3,7),(14,3,7),(15,3,7)}`.
  Se cumple en los diez casos (p. ej. `n=13,z=3,y=7`: `H=5` frente a cota `6.565`). Este control es más
  fuerte que el del paquete, porque usa el mínimo real de `H_n(z)` y no solo la construcción.
- Identidad de la serie de §4, monotonía y límites de `Φ`, `rΦ(r)→1`, `Φ(1/2)=1-\log 2`, identidad y
  desigualdad de §5: todas verificadas (detalles en §6 y §7).
- (6) con primos reales hasta `n=10^7` para cinco pares `(a,b)`: comportamiento compatible con el
  enunciado, con el residuo dominado por `E`.

Los guiones están en `/tmp/revchk/` (temporales); los recibos que conservo son
`research/reviews/reciclado/recibo_revisor.json` y `primer_veredicto.txt`.

## 9. Hallazgos clasificados

1. [cosmético] §1, corolario 2: para `a>1/e` la condición (2) es automática; por monotonía bastaría
   enunciarla para `a` pequeño. No afecta a la validez. Reparación: una frase. No es necesaria.
2. [cosmético] §4, paso `K→∞`: el intercambio de límites se enuncia en una línea. Es el argumento
   estándar de tres épsilones y lo reconstruí sin dificultad, pero una formalización en Lean tendrá que
   escribirlo entero. Comprobado: sí.
3. [redacción] §5: la restricción `y ≤ \sqrt n` del supremo es la causa de que la consecuencia se
   limite a `a ≤ 1/2`. El informe lo enuncia correctamente, pero no señala que es la misma restricción;
   decirlo evitaría que un lector intente extender la consecuencia a `a>1/2` sin tocar `D_n`.
4. [redacción] §5: `\limsup ε_n ≤ 1/e` ya figura en antecedentes públicos (el informe de
   erdosproblemaday recogido en `688.md`). El texto la presenta como «cota elemental», sin reclamar
   novedad, de modo que no hay sobreafirmación; conviene mantener esa redacción en cualquier publicación.
5. [sin hallazgo] No encontré ninguna laguna, error ni contraejemplo en (3), (4), (5), (6), (1), (7) ni
   en la consecuencia condicional.

**Alcance de lo que el paquete demuestra.** Una equivalencia (corolario 2) y dos herramientas
cuantitativas (teoremas 1 y 3). No demuestra la parte II, no da la estimación de la parte I, y la
consecuencia final es condicional. El informe no afirma lo contrario en ningún punto.

## 10. Qué no he comprobado

- No he comprobado nada en Lean: no ejecuté `lean_gate.py`, no elaboré `-RealBridge.lean` ni revisé
  axiomas o `sorry`. Leí ese archivo solo como definiciones, para cotejar el enunciado. El estado
  formal queda íntegramente para el orquestador.
- No he verificado las fuentes externas de `688.md`/`revision-2350.md` (403 del catálogo, búsqueda web
  no configurada, PR de formal-conjectures con error 422). No hay acceso a red en este encargo y por
  tanto no puedo pronunciarme sobre prioridad ni sobre si (2), (1) o (7) son nuevas.
- No he auditado `688_map.tsv`, `195-serial.log` ni el resto de `688_estado.txt`; no intervienen en mi
  juicio.
- Mis comprobaciones exhaustivas de (4) llegan a `n=15` con cortes pequeños; nada en ellas descarta un
  problema que solo aparezca en regímenes asintóticos, y por construcción ninguna comprobación finita
  puede validar los `o(1)` de (1), (6) y (7). Mi juicio sobre esos pasos es analítico, no computacional.
- No he intentado optimizar las constantes ni comprobar si (1) es ajustada; solo si es correcta.
- No he comprobado la hipótesis del corte 9/25 que mencionan otros documentos del repositorio, ajena a
  este paquete.
