# B-247 · Masa de la criba y recuento en un intervalo

Codex, agente `masa_criba`, 27 de diciembre de 2026 UTC. [SieveMass.lean](../../../SieveMass.lean) contiene la prueba en el espacio de nombres `Erdos688.SieveMass`.

## 1. Objetivo y resultado

Escribo $P(A,H)$ para el número de primos de $(A,A+H]$ y
$$
 B(D)=\sum_{d=1}^D\frac{\mu(d)^2}{d}.
$$
Los índices $A,H,D$ son naturales. Las desigualdades con $B$ y el logaritmo natural se evalúan en los reales.

* `log_le_mass` demuestra para todo $D$, incluido cero, que $\log(D+1)/2\le B(D)$.
* `prime_count_le` supone exactamente
$$
 \forall A,H,D,\qquad 1\le D\le A\quad\Longrightarrow
 P(A,H)B(D)^2\le H B(D)+D^4. \tag{1}
$$
Bajo esta hipótesis demuestra
$$
 \forall H,\quad 8\le\log H\quad\Longrightarrow
 \forall A\ge H,\qquad P(A,H)\le\frac{16H}{\log H}. \tag{2}
$$

El encargo termina en esta implicación. (1) es la entrada que debe aportar B-246. Este módulo solo importa Mathlib. El umbral de (2) es independiente de $A$.

## 2. La comparación armónica

El primer ensayo de la [ficha](../../../docs/research/priority-state.json) funciona con una sola elección por entero. Por `exists_sq_mul_squarefree`, para cada $m\in[1,D]$ elegimos $(d,t)$ con $t^2d=m$ y $d$ libre de cuadrados. Ambos índices dividen a $m$, de modo que pertenecen a $[1,D]$. La regla $(d,t)\mapsto t^2d$ recupera $m$ y prueba que la elección es inyectiva. Para $m=1$ se usa $(1,1)$.

Por `ArithmeticFunction.moebius_sq_eq_one_of_squarefree`, el peso $\mu(d)^2/(dt^2)$ del par es exactamente $1/m$. Los demás pesos del producto cartesiano son no negativos. `Finset.sum_le_sum_of_injOn` da la cota superior
$$
 \log(D+1)\le \sum_{m=1}^D\frac1m
 \le B(D)\sum_{t=1}^D\frac1{t^2}\le 2 B(D).
$$
La primera desigualdad procede de `log_add_one_le_harmonic`, convirtiendo la suma racional de `harmonic_eq_sum_Icc` a reales. Para la última se aplica por inducción $1/t^2\le 2/t-2/(t+1)$ desde $t=1$, lo que da $2-2/(D+1)$ como cota de la suma de cuadrados inversos. Para $D=0$ las sumas son vacías y $\log 1=0$.

## 3. La raíz cuarta y el coste del error

Como $\log H\ge8$, se tiene $H>0$. Para $D$ tomamos la raíz cuarta entera, calculada con `Nat.sqrt (Nat.sqrt H)`. Dos aplicaciones de la caracterización entera de la raíz dan
$$
 1\le D\le H\le A,\qquad D^4\le H<(D+1)^4 .
$$
En particular, si $H=k^4$ se usa $D=k$. Al pasar a reales obtenemos
$$
 8\le\log H\le4\log(D+1)\le8B(D).
$$
Así $B(D)\ge1$ y $D^4\le H\le H B(D)$. Por (1) se tiene $P(A,H)B(D)^2\le2H B(D)$. Cancelamos un factor estrictamente positivo y usamos $P(A,H)\ge0$ para deducir $P(A,H)\log H\le8P(A,H)B(D)\le16H$. La división por $\log H$ es legítima.

## 4. Aplicación y límites

Al bajar el corte de $v$ a $u\le v$ en Erdős 688 se añaden los primos de $(n^u,n^v]$. En [Bands](../../../Bands.lean) la banda es exactamente el filtro de primos entre ambos suelos, con el izquierdo excluido y el derecho incluido. En [GapBudget](../../../GapBudget.lean), `slice_card` cuenta todos los enteros posibles. Si $A=\lfloor n^u\rfloor$ y $H=\lfloor n^v\rfloor-A$ satisfacen las dos condiciones de (2), este resultado permite ahorrar un factor logarítmico en esa cuenta. Para $H$ demasiado pequeño hará falta agrandar el intervalo o acotarlo aparte.

En [B-240, sección 6](../efectivo/informe.md) y [su revisión, sección 5](../../reviews/lectura_efectivo/informe.md) se usa $\sum\mu(d)^2/\varphi(d)$ y se alcanza la constante $2{,}11$ con otro error y otro umbral. La estimación $\log(D+1)\le B(D)$ fallaría ya en $D=12$, pues $B(12)=1951/770<64/25<\log13$. Esta diferencia impide importar aquella minoración para la masa de B-247. Aquí la constante es 16. Quedan fuera de esta prueba la separación de exponentes y la resolución de las dos preguntas del problema.

**Siguiente paso.** Aplicar `prime_count_le` a la prueba de (1) de B-246 después de cotejar ambas definiciones. Para la banda móvil, usar el intervalo de enteros que acaba en $\lfloor n^v\rfloor$ y justificar su longitud, su inclusión y las dos hipótesis de (2) antes de cobrar el precio de cada clase añadida.

## 5. Comprobaciones del autor

**Base.** Rama `r20/masa_criba`. Reserva `748c1f924afd60ed6d305589df801b1e50b52703`, copia `d5a38acb1509ae0403ff58a884c0d0c1be86cb70`, versiones de estado, prioridades y catálogo 76/11/125. Solo cambió el registro de asignaciones entre ambas. Sin remoto. En `main`, revisión `515e0d6286c1e7ca03494dea6a8a7c3370182e7d`, versiones 77/11/129, se mantienen las fichas y reservas de B-246 y B-247. Verifiqué en ambas copias 36 huellas distintas de las fuentes de esas dos fichas y la evidencia de los relevos de B-236 y B-240.

**Lectura y crédito.** Leí las tres fuentes de la ficha y el control de B-240. Consulté en lo pertinente su dictamen, el diario, los intentos y las pruebas de Mathlib citadas. El argumento de partida se debe a la ficha B-247 del orquestador. No he auditado toda Mathlib ni la demostración de (1).

**Lean.** Versión 4.36.0, revisión `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, de acuerdo con el manifiesto. En la copia asignada ejecuté en serie

~~~sh
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH LEAN_NUM_THREADS=1
export LEAN_PATH=/workspace/scratch/round20/oleans247:$(cat /workspace/scratch/round20/leanpath242)
flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o /workspace/scratch/round20/oleans247/SieveMass.olean SieveMass.lean
~~~

El proceso terminó con código 0 y sin avisos. Las dos consultas `#print axioms` dieron únicamente `[propext, Classical.choice, Quot.sound]`. Como controles temporales, comprobé los tipos con `#check` y apliqué `prime_count_le` a una hipótesis escrita con ambas sumas completas en vez de `mass`. Lean aceptó la aplicación por igualdad definicional. También aceptó $B(0)=0$, $B(1)=1$, los primos $\{3,5\}$ de $(2,5]$ y las raíces cuartas enteras $7,8,8$ de $4095,4096,4097$. En esta última prueba `decide` no reducía `Nat.sqrt` y se usaron `Nat.eq_sqrt'`, `Nat.le_sqrt'` y `Nat.sqrt_lt'` con `norm_num`. Recompilé la fuente final sin esos ejemplos temporales.

**Aritmética.** Reproduje el siguiente contraste en Python 3.12.14 desde la raíz con `python3 -B`. Los intervalos racionales de [verificar.py](../efectivo/verificar.py) encierran el logaritmo por la serie en $(x-1)/(x+1)$ tras reducir $x$ a $[1,2]$ y mayorar la cola por una progresión geométrica. Este control distingue el factor de la masa y los saltos de la raíz.

~~~python
from fractions import Fraction as Q
from math import isqrt
from research.packets.efectivo.verificar import log_inf, log_sup

seen = set()
B = S = T = Q()
for m in range(1, 257):
    t = max(k for k in range(1, isqrt(m)+1) if m % (k*k) == 0)
    d = m // (t*t)
    assert 1 <= d <= m and not any(d % (k*k) == 0 for k in range(2, isqrt(d)+1))
    assert (d,t) not in seen and d*t*t == m
    seen.add((d,t))
    B += Q(int(t == 1),m)
    S += Q(1,m)
    T += Q(1,m*m)
    assert S <= B*T and T <= 2-Q(2,m+1)
    if m == 12:
        assert B < Q(64,25) < log_inf(13)
        print('B(12)', B, 'log 13 > 64/25')
for H in range(65537):
    D = isqrt(isqrt(H))
    assert D**4 <= H < (D+1)**4
assert log_sup(2980) < 8 < log_inf(2981)
print('pares',len(seen),'raíces',65537,'primer H',2981)
~~~

Pasaron las pruebas de los 256 pares y de las 65 537 raíces. El primer $H$ que cumple el umbral es 2981. También ejecuté

~~~sh
python3 -B research/packets/efectivo/verificar.py
python3 -B research/packets/efectivo/verificar.py --self-test
git diff --check
git diff --no-index --check /dev/null SieveMass.lean
git diff --no-index --check /dev/null research/packets/masa_criba/informe.md
python3 tools/check_public.py
~~~

El control previo de B-240 dio `CONTROL_OK` con 96 intervalos, 264 casos, 65 840 traslados y 257 pruebas de dos centros. La mutación de la diagonal produjo el código 10 esperado en $n=6$. Estos ensayos usan los pesos de B-240. Los controles de Git no dieron diagnósticos, con código 1 por diferencia en cada comparación con `/dev/null`. El control local dio 2 318 archivos, 437 módulos, 239 lemas y objetivos, 105 investigaciones y 8 reservas. La integración, la reproducción completa y la lectura independiente de los tipos corresponden al orquestador y al revisor.

| Fuente | SHA-256 |
|---|---|
| `SieveMass.lean` | `c6b7c54c66f2e8218aacf77e01bdbc8afd61cd2b613762ef6d3918288ac7b2c9` |
| `GapBudget.lean` | `96e3c49fb20315bc2bdc78ee91200442e575e3b4d7c691e1df3cdd4ab142c4a5` |
| `Bands.lean` | `8ae0a659fb62648b659794a73f9b72e959bd9439eed7545de294c5b72a847c8b` |
| `research/packets/efectivo/informe.md` | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |
| `research/packets/efectivo/verificar.py` | `5b2ddc24a45bf606cb8c9902a5a0d546e07fd0fe04407e602abcbc4eed64a379` |
| `research/reviews/lectura_efectivo/informe.md` | `a60b81c154481cb7d7f10db1d2c76e4222debb8c1533a5f14a093a9e445787ed` |
