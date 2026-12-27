# Revisión ciega · B-111 (primos extensos)

Revisor: Claude Opus (familia Anthropic), trabajador Orca ea7a64ff. Fecha: 2026-12-26.

Paquete: /workspace/Erdos688/.jobs/revision_primosextensos/, SHA256SUMS con digest
4c8c54800acff3fe4ddcfa2bcf4706eca9832452892d95194d2b0348c2c189c6.

## Primer veredicto (antes de los controles, 2026-12-26T06:58:31Z)

Tras una primera lectura completa de paquete/informe.md y de la premisa B-110: el enunciado es coherente
(las dos regiones son disjuntas porque 1-σ ≤ e^{-σ}); la necesidad se reduce a un balance oferta/demanda
con un peso de (3) de B-110 y la suficiencia a una criba aleatoria baja más la construcción de B-110 para
los primos altos. No he encontrado todavía un paso falso. Puntos que hay que verificar con detalle: la
fórmula (2) (residuos distintos), la concentración por diferencias acotadas en §4, la transferencia de los
parámetros del lema de redondeo de B-110 y los ejemplos del §1. Veredicto provisional: sin objeción
matemática, pendiente de comprobación línea a línea.

## Entradas leídas

- SHA256SUMS (digest verificado: `4c8c5480…2c189c6`; `sha256sum -c` da OK en los 12 ficheros).
- paquete/informe.md (B-111, completo), paquete/verificar.py, paquete/gate0_receipt.json.
- transicion-informe.md (B-110, premisa), transicion-alcance.md (precisión de B-110), documentacion.txt,
  enunciado.txt (enunciado Lean del #688), revision-2350.md (recomprobación de antecedentes).
- No he leído 688.md, 688_estado.txt, 688_map.tsv ni 195-serial.log (figuran en el manifiesto, pero no hacen
  falta para el juicio matemático y prefiero no ver estados ni veredictos ajenos). Tampoco Kanvas, chat ni
  otras revisiones.

## Controles ejecutados (auditoría del paquete)

| Control | Resultado |
|---|---|
| `sha256sum` de SHA256SUMS | 4c8c54800acff3fe4ddcfa2bcf4706eca9832452892d95194d2b0348c2c189c6, coincide |
| `sha256sum -c SHA256SUMS` | 12/12 OK |
| `python3 -I verificar.py` | `CONTROL_OK 48 15 21 8/15 6288/17017 11790/17017`, salida 0 |
| `python3 -I -O verificar.py` | idéntica (no depende de `assert`; usa `need` con `SystemExit(10)`) |
| `verificar.py --self-test` (fallo plantado: V^m en lugar de ∏(1-m/q)) | `VIOLATION: supervivencia [10, 17] 1/5 64/225`, salida 10 (detecta) |
| `verificar.py --punto` (fallo plantado: no ignorar el propio punto en A_x) | `VIOLATION: se debe ignorar el propio punto…`, salida 10 (detecta) |
| `packet_gate.py run --script …/verificar.py --out recibo_revisor.json --timeout 10 --mem 2G` | PASS; stdout_sha256 `8256e4d4…0f3aefb9` y script_sha256 `8bd5f0eb…f040675`, ambos iguales al recibo congelado |
| `packet_gate.py check --packet-dir …/paquete --strict-warnings` | PASS (0 errores, 0 avisos); constantes no suministradas |

Mi recibo: `recibo_revisor.json`. Comprobaciones propias: `comprobaciones_revisor.py` y su salida
`comprobaciones_revisor.out` (fórmula (2) exacta en otra criba, n=60, bajos {7,11,13}, altos 31…59: 529
subconjuntos, 0 fallos; control negativo con q ≤ |j|: 130 fallos, como debe; exponentes asintóticos y
ejemplo 1 evaluados numéricamente).

El verificador solo contrasta identidades finitas en un ejemplo de juguete (clases completas con peso 1/p,
no las distribuciones de B-110). No verifica nada asintótico; el autor lo dice así. Ni este control ni la
puerta Gate 0 sustituyen el juicio matemático.

## Revisión por secciones

### Enunciado (§1)

- Definición de cobertura: una clase a_p por cada primo P<p≤n; cobertura entera de H si cada x∈H está en
  alguna clase elegida; fraccionaria si se reparte masa 1 por primo y cada x∈H recibe ≥1. Es la definición
  natural y la que usan las pruebas (§2 usa solo la desigualdad oferta ≥ demanda, válida para fraccionarias).
- σ=log(L/log P) coincide con Σ_{P<p≤n}1/p salvo O(1/log P). Correcto.
- No vacuidad y coherencia: como 1-σ ≤ e^{-σ}, las dos regiones son disjuntas y dejan un hueco que se anula
  en orden σ²Lr; para σ=o(1/√ℓ) y Lr=O(ℓ) el hueco es o(1). Correcto.
- Ejemplo 1: P=n^{1-λ/ℓ} cumple n^a ≤ P=o(n/T) (n/P=e^{λT}); σ=λ/ℓ+O(1/ℓ²), σLr=λ+o(1), umbral b_0+λ.
  Comprobado (también numéricamente; la convergencia es lenta, del orden de log ℓ/ℓ).
- Ejemplo 2: P=n/L^α con α≥1 cumple P=o(n/T) (para α<1 no); σ=O(ℓ/L), umbral b_0. Correcto.
- Ejemplo 3: P=n^a, e^{-σ}=a, 1-σ=1+log a>0 si y solo si a>1/e. Correcto; a=1/e queda vacía.
- Transferencia a muestras uniformes por monotonía y acoplamiento binomial: correcta, con desviación
  O(√(Qℓ)) frente a separaciones de orden Q.
- Alcance: el texto declara explícitamente que no supone que los huecos del #688 sean estas muestras. Es un
  resultado sobre un modelo aleatorio; no afecta a ε_n ni a las partes (i)/(ii) del enunciado Lean.

### Necesidad (§2, segunda desigualdad)

- ‖w‖_∞ ≤ 10: J(w) ≥ ‖w‖_∞/2 - log 2, coste ≤ b(d)+ζ ≤ γ+2, luego ‖w‖_∞ ≤ 2(γ+2+log 2) ≈ 6.5. Correcto.
- b(d) ≤ b_0: por (3) de B-110, b es no creciente en d (el integrando W_w ≥ 0 y el intervalo [d,1] crece).
  Correcto.
- Altos: el argumento del §3 de B-110 solo depende de r en la cota 2^{⌈T/d⌉}r^k = n^{-1-ε+o(1)}, que sigue
  valiendo con r ≤ Cℓ/L (log(1/r) ≥ ℓ - log ℓ - log C). Correcto.
- Intermedios: clases de ≤ L^{3/2}+1 puntos; (e(L^{3/2}+1)r/k)^k con k=⌈9T⌉ da exponente
  -9L/2 + 18L·log ℓ/ℓ + O(L/ℓ). La unión sobre n² clases requiere exponente < -2L, cierto solo
  asintóticamente (numéricamente, aún falla en L=10^12). No es un error, pero subraya que todo es asintótico.
  Número de primos ≤ (d+o(1))Q/T, oferta ≤ 90d+o(1). Correcto.
- Bajos: media μ_p=r(n/p+O_w(1)) uniforme; varianza ≤ 10μ_p; Bernstein con K(√(Lμ_p)+L) para K grande
  supera 3L en el exponente en ambos regímenes (μ_p ≥ L y μ_p < L). (1) por Mertens con resto clásico;
  log U = L - (3/2)ℓ da σ_* = σ + O_a(ℓ/L). Σμ_p = σLrQ + o(Q) y el error de Cauchy
  Q(√(ℓ/L^{1/2}) + L^{-1/2}) = o(Q). Correcto.
- Balance: Lr ≤ log T + b(d) + 2ζ + 90d + σLr + o(1), y con 2ζ<ω/4, 90d<ω/4 se obtiene la conclusión.
  Correcto.

### Suficiencia (§3, primera desigualdad, dependencias entre cribas)

- Reducción por monotonía a Lr = e^σ(log T+b_0-ω) y r_0=rV con Lr_0 = log T + b_0 - ω + o(1). Correcto
  (V=e^{-σ_*}(1+O(n^{-a})) y (1)).
- Aplicación de la premisa B-110: con d fijo tal que b(d)>b_0-ω/2, la carga diana r_0 corresponde a
  c=b_0-ω+o(1)<b(d)-ω/2, y B-110 §4.4 admite carga r+o(1/L). Las propiedades usadas (masa por primo ≤ 1,
  masa por clase n^{-1+o(1)}, carga exacta, |S| ≤ R, reserva βQ) son exactamente las enunciadas allí.
  Requiere P<dn/T, garantizado por P=o(n/T).
- (2): dos puntos de una clase alta difieren en jp con |j| < T/d < n^a ≤ P < q, y q ≠ p porque q ≤ U < dn/T.
  Luego S tiene residuos distintos módulo cada primo bajo y P(S⊂D)=∏(1-m/q) exactamente. El paso a
  V^m(1+O(R²n^{-a})) requiere m/q ≤ 1/2, cierto porque R=O(T)≪n^a (no está escrito; cosmético).
  Comprobado exactamente en otra criba y con control negativo.

### Uniformidad de los grados (§4)

- A_p y A_x son las esperanzas condicionales correctas (r/r_0 = 1/V); A_x ignora el propio x, que es lo que
  hace falta, y el fallo plantado `--punto` lo confirma en el juguete.
- E A_p ≤ 1+O(R²n^{-a}), E A_x = 1+O(R²n^{-a}): de (2) y la carga exacta r_0. Correcto.
- Oscilación al cambiar la clase del primo bajo q: ≤ 2⌈n/q⌉ posiciones; en A_p cada posición toca una
  clase de p, coste ≤ n^{-1+o(1)}V^{-R}, y V^{-R}=exp(O_a(T))=n^{o(1)}; en A_x cada z≠x comparte clase con x
  para a lo sumo un primo alto (dos primos altos > √n). Σ_q c_q² ≤ n^{o(1)}Σ_{q>P}q^{-2} ≤ n^{-a+o(1)}.
  McDiarmid con t=n^{-a/4} da exp(-n^{a/2-o(1)}), unión sobre ≤ 2n índices. Correcto. La uniformidad de
  n^{o(1)} en q es necesaria y se cumple (solo depende de a, ε, d).

### Conclusión (§5)

- Condicionado a D, H∩D es Bernoulli(r) sobre D; independencia por clases (primos) y por primos (puntos)
  como en B-110 §5. Cota de sumando y codegrado n^{-1+o(1)}r_0^{-R}=n^{-ε+o(1)}. Correcto.
- Paso al lema de redondeo de B-110 §6 con parámetro ε' < min(a,ε)/2: he comprobado que el lema usa ε solo
  a través del déficit inicial 2n^{-ε/5}, la cota de codegrado n^{-ε/2}, Δ_* en (9) y el término final
  jαN n^{-ε/5+o(1)}; con ε' las hipótesis se cumplen (n^{-a/4}+n^{-ε/5} ≤ 2n^{-ε'/5}, n^{-ε+o(1)} ≤
  n^{-ε'/2}) y la conclusión o(Q) se mantiene. K=R+1=O(T), N=O(Qℓ). Correcto.
- Cobertura final: H∖D cubierto por las clases bajas por definición de D; H∩D por el emparejamiento y la
  reserva; intermedios arbitrarios. El paso "éxito w.h.p. en el espacio conjunto ⟹ existencia w.h.p. sobre H"
  es correcto. Caso sin primos bajos (P ≥ U): V=1, σ=O(ℓ/L). Correcto.

### Extremos de los parámetros

- a fijo es esencial (McDiarmid, (1), (2)); a→0 no está cubierto y no se afirma.
- P del orden de n/T queda fuera (lo cubre B-110 con b(d)); el límite b_0 es coherente con b(d) cuando d↓0.
- σ ≥ 1 (a ≤ 1/e): la necesidad es vacía, como se declara.
- r muy pequeño: monotonía. r grande en la necesidad: la hipótesis r=O(ℓ/L) basta, y además la no
  cobertura es monótona creciente en H.

## Hallazgos

1. [wording] §1, "se determina el umbral hasta un error o(1/L) … en el sentido de constantes fijas a cada
   lado": lo que se prueba es que, para cada ω>0 fijo, el umbral en Lr queda determinado con error ±ω (sin
   velocidad). Conviene escribirlo así y precisar que las afirmaciones se leen a lo largo de sucesiones
   (P_n, r_n) con P_n=o(n/T), r_n ≤ Cℓ/L con C fijo; no se afirma uniformidad sobre la familia.
   Reparación: reformular la frase. (comprobado: sí, la reformulación coincide con lo demostrado)
2. [cosmetic] §3, "la segunda igualdad se obtiene tomando logaritmos": falta decir que m/q ≤ R/P → 0, que
   es lo que permite el desarrollo log(1-m/q) = -m/q + O(m²/q²) uniforme. Reparación: añadir esa línea.
   (comprobado: sí)
3. [cosmetic] §2, intermedios: el o(1) en -9/2+o(1) es ≍ 18 log ℓ/ℓ; la unión sobre n² clases es válida
   solo para n astronómicamente grande. No afecta al enunciado asintótico; útil señalarlo si alguien
   pretende usarlo de forma efectiva.
4. [cosmetic] verificar.py: el cálculo de `first` suma un único término (U==S) y es casi tautológico; el
   ejemplo usa clases completas de peso 1/p en vez de las distribuciones de B-110. El autor delimita bien el
   alcance del programa.

No he encontrado gaps sustantivos, errores ni contraejemplos.

## Veredicto final

**Sin objeción matemática** sobre B-111 en el digest 4c8c5480…2c189c6, con las precisiones de redacción 1–2.
"Sin objeción" no significa "correcto": es una revisión escrita de una sola familia de modelos.

Separación pedida:
- Auditoría del paquete: digest y 12 hashes coinciden; verificador ordinario, `-O`, `--self-test` y
  `--punto` se comportan como se espera; `packet_gate.py run` reproduce stdout_sha256 y script_sha256 del
  recibo congelado; `packet_gate.py check --strict-warnings` PASS.
- lean_gate: no aplicable; no hay formalización de B-111 en el paquete y no la he ejecutado.
- Revisión entre familias: esta es una revisión de la familia Anthropic (Claude Opus); no conozco otras.
- Problema original #688: no cambia su estado; B-111 es un resultado sobre muestras aleatorias y el propio
  informe excluye identificarlas con los huecos aritméticos.

## Lo que no he comprobado

- La premisa B-110 en sí (la tomé como premisa revisada, según documentacion.txt); solo comprobé que sus
  enunciados cubren los usos concretos de B-111 y que el lema del §6 admite el cambio de parámetro.
- Las constantes de Mertens/TNP con resto (estándar, no auditadas con fuente).
- Ningún resultado en Lean; ningún control asintótico por computadora más allá de las evaluaciones numéricas
  indicativas de `comprobaciones_revisor.py`.
- Antecedentes: solo leí la recomprobación revision-2350.md; no busqué literatura.

Tiempo empleado: unos 35 minutos.
