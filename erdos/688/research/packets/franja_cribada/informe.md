# B-250 · Cuántos huecos puede cubrir la franja añadida

Codex, agente `franja_cribada`, 27 de diciembre de 2026 UTC. Reserva `ae80b9ecbd9873a6aba22c3c671590365a3bd4b3`, copia `42d13d45854ac89fd35d6ff921592578ee75e923`, versiones 77/11/133.

## Objetivo y ensayo

Para $n>1$ entero y $a\colon\mathbb N\to\mathbb N$, escribo $g(c,a)$ para el número de sitios de $[1,n]$ fuera de todas las clases $a(p)\bmod p$ con $p$ primo de $(n^c,n]$. Sean $L=\log n\ge40$, $d\le1$, $v>0$, $vL\le1/8$ y $n^{1/5}\le n^d vL$. En [SieveSlice](../../../SieveSlice.lean#L46) queda probado en Lean
$$
 g(d,a)\le g(d-v,a)+640nv
$$
para cada $n,d,v,a$ bajo esas condiciones. La misma elección $a$ sirve en ambos cortes.

El ensayo de la ficha consiste en enlazar B-246 y B-247, ampliar la franja por la derecha y cobrar las clases de la franja original mediante B-236. Dos fallos posibles serían redondear hacia abajo la longitud o excluir un primo igual a $n^d$. La desigualdad se demuestra sin hipótesis residuales de criba. La aplicación a la separación de exponentes se trata aparte.

## Demostración en Lean

El teorema `Erdos688.SieveSlice.cost` admite cualquier corte de partida en el dominio, aunque queden huecos en el de llegada. La hipótesis $d\le1$ interviene al cobrar cada clase, después de contar los primos.

### 1. Recuento de primos independiente del cambio de corte

Sean $A,H$ naturales, $H\le A$ y $\log H\ge8$. El [teorema `prime_count_le`](../../../SieveSliceCount.lean#L16) da
$$
 P(A,H)=\#\{p\text{ primo}\mid A<p\le A+H\}
 \le \frac{16H}{\log H}.
$$

En [B-246](../criba_cuadrado/informe.md) y [B-247](../masa_criba/informe.md) la masa es la misma suma real $B(D)=\sum_{d=1}^D\mu(d)^2/d$. El nombre `ShortSieve.mass` se despliega a la misma expresión que `SieveMass.mass`. Así, [`ShortSieve.prime_bound`](../../../ShortSieve.lean#L44) aporta directamente el primer argumento de [`SieveMass.prime_count_le`](../../../SieveMass.lean#L66).

El paso que asegura el signo de las divisiones es el siguiente. B-246 da $P(A,H)B(D)^2\le HB(D)+D^4$ para $1\le D\le A$. En el cuadrado de la criba se acota el error de cada recuento de múltiplos en valor absoluto antes de multiplicar por pesos de signo variable. B-247 escribe los enteros $m\le D$ positivos como $dt^2$ con $d$ libre de cuadrados. Por la inyección a los pares $(d,t)$, la suma armónica hasta $D$ es a lo sumo $B(D)\sum_{t=1}^D t^{-2}\le2B(D)$. Para $D=\lfloor\sqrt{\lfloor\sqrt H\rfloor}\rfloor$ se tiene $1\le D\le H\le A$, $D^4\le H<(D+1)^4$ y
$$
 8\le\log H\le 4\log(D+1)\le8B(D).
$$
Por tanto $B(D)\ge1$, el error $D^4$ se paga con $HB(D)$ y, tras cancelar un factor $B(D)$, queda $P(A,H)\log H\le16H$. La igualdad $A=H$ es admisible. El extremo izquierdo sigue excluido.

### 2. Suelos y longitud real

Escribo $y=n^d$, $x=n^{d-v}$, $w=yvL$. La tangente $e^{-vL}\ge1-vL$ da $y\le x+w$ en [`width`](../../../SieveSlice.lean#L15). Además
$$
 w\le y/8,\qquad x\ge y-w\ge7y/8,\qquad
 2w\le x,\qquad y\le2x.
$$
Se tiene $w\ge n^{1/5}\ge1$ y $\log w\ge L/5\ge8$. En particular, $L=40$ bastaría en la comparación logarítmica.

En [`padded_count`](../../../SieveSliceCount.lean#L21) tomamos $A=\lfloor x\rfloor$ y $H=\lceil w\rceil$. Entonces $1\le w\le H<w+1\le2w\le x$, luego $H\le A$. El nuevo extremo superior cumple
$$
 \lfloor y\rfloor\le\lfloor x+H\rfloor=\lfloor x\rfloor+H.
$$
Esta identidad con un sumando entero evita tener que suponer que $x$ o $y$ son enteros. [`Bands.band`](../../../Bands.lean#L17) toma exactamente los primos de $(\lfloor x\rfloor,\lfloor y\rfloor]$. Si $x$ es primo queda fuera. Si $y$ es primo queda dentro. El intervalo ampliado solo se utiliza en la cota superior. Por monotonía del logaritmo y $\log H\ge\log w>0$ obtenemos en [`band_count`](../../../SieveSlice.lean#L24)
$$
 \#\{p\text{ primo}\mid x<p\le y\}
 \le \frac{16H}{\log H}\le\frac{32w}{\log w}
 \le\frac{160yvL}{L}=160yv.
$$
La igualdad $w=n^{1/5}$ basta. Para anchuras menores esta demostración pierde la cota $\log w\ge L/5$.

### 3. Una clase por primo

Todo hueco que desaparece tiene un testigo en $(x,y]$, porque los primos de $(y,n]$ conservan su clase. [`Gap.old_holes`](../../../GapBudget.lean#L14) cobra la unión por la suma de las longitudes de esas clases. Cada primo original de la franja satisface $x<p\le y\le n$. Una clase tiene a lo sumo $\lfloor(n+p-1)/p\rfloor\le2n/p\le2n/x$ miembros por [`PrimeBridge.class_upper`](../../../PrimeBridge.lean#L102), [`Outside.one_price`](../../../OutsideCharge.lean#L53) y [`Gap.slice_class`](../../../GapBudget.lean#L45). Así
$$
 g(d,a)-g(d-v,a)\le 160yv\cdot\frac{2n}{x}\le640nv .
$$
No se cobra ninguna clase del intervalo adicional $(y,A+H]$. El resultado es uniforme en $a$, incluida la elección de representantes naturales mayores que el módulo.

## Controles de los extremos

Elegí $d=\log y/L$ y $v=w/(yL)$, de modo que $x=y\exp(-w/y)$. Probé dentro del dominio los cuatro casos siguientes. Para los tres primeros, $m$ cuenta primos en $(x,y]$ y $M$ en $(A,A+H]$.

| $n$ | $y$ | $w$ | $A$ | $H$ | $m$ | $M$ |
|---|---:|---:|---:|---:|---:|---:|
| $2^{60}$ | 2147483647 | 4096 | 2147479551 | 4096 | 184 | 184 |
| $2^{60}$ | 2147483647 | 16385/4 | 2147479550 | 4097 | 184 | 184 |
| $2^{120}$ | 1000000007 | 16777216 | 983362744 | 16777216 | 803437 | 810199 |
| $2^{60}$ | $2^{60}$ | $2^{57}$ | 1017449656738713795 | $2^{57}$ | — | — |

* Las filas primera y tercera dan $w=n^{1/5}$. En la segunda, $A+\lfloor w\rfloor=y-1$ y $A+\lceil w\rceil=y$. El suelo perdería el primo $y=2^{31}-1$. Esto refuta esa inclusión defectuosa.
* En la tercera, $16H/\log H<y-A=16\,637\,263$. Ya hay un ahorro frente a contar todos los enteros, incluso tras ampliar el intervalo.
* En la cuarta se prueban a la vez $d=1$ y $vL=1/8$. Solo se comprobaron las hipótesis, los redondeos y la inclusión.

El cálculo usa el polinomio alternado de $e^{-u}$, con $0<u=w/y\le1/8$. Los grados 15 y 16 encierran $x$ tras multiplicar por $y$ y arrojan el mismo suelo. Los intervalos racionales para los logaritmos son de [B-240](../efectivo/verificar.py). El marcado de múltiplos empieza en $A+1$, mayor que todos los primos usados para marcar. Ejecuté este bloque con Python 3.12.14 mediante `python3 -B -` desde la raíz y con las aserciones habilitadas.

~~~python
from fractions import Fraction as Q
from math import ceil, factorial, floor, isqrt
from research.packets.efectivo.verificar import es_primo, log_inf, log_sup

def caso(n, y, w):
    u = Q(w, y)
    assert 40 <= log_inf(n) and y <= n and 0 < u <= Q(1,8) and n <= w**5
    def t(k):
        return y * sum((-u)**j / factorial(j) for j in range(k+1))
    A, H = floor(t(15)), ceil(w)
    assert A == floor(t(16)) and H <= A and y <= A + H
    assert 8 <= log_inf(H) and H <= 2*w
    if y == n:
        assert u == Q(1,8)
        return print(y, A, H)
    assert es_primo(y) and A > isqrt(A+H)
    tabla = bytearray([1])*H
    for p in range(2, isqrt(A+H)+1):
        if es_primo(p):
            i = (-A-1) % p
            tabla[i::p] = bytes(len(range(i,H,p)))
    m, M = tabla.count(1,0,y-A), tabla.count(1)
    assert tabla[y-A-1] == 1
    assert m <= M <= 16*H/log_sup(H) <= 16*H/log_inf(H) <= 160*w/log_sup(n)
    assert Q(2*m*n,A) <= 640*n*u/log_sup(n)
    print(y, A, H, y-A, m, M)
    if w != floor(w):
        assert A+floor(w) == y-1 and A+H == y
    if n == 2**120:
        assert 16*H/log_inf(H) < y-A

caso(2**60, 2**31-1, 4096)
caso(2**60, 2**31-1, Q(16385,4))
caso(2**120, 10**9+7, 2**24)
caso(2**60, 2**60, 2**57)
~~~

También reproduje dos controles anteriores.

~~~sh
python3 -B research/statement_checks/lectura27b/anexo.py
python3 -B research/statement_checks/lectura27b/anexo.py --self-test
python3 -B research/packets/efectivo/verificar.py
python3 -B research/packets/efectivo/verificar.py --self-test
~~~

El [anexo de B-236](../../statement_checks/lectura27b/anexo.py) dio 494 asignaciones, 14 622 cambios de corte, 32 770 traslaciones y 52 088 balances. Omitir el primo del extremo se detectó en $n=3$ con $2>0$. El control de B-240 dio 96 intervalos, 264 casos, 65 840 traslaciones y 257 ensayos con dos centros. La omisión de la diagonal de apoyo se detectó en $n=6$ con $1/6>0$. Ambos programas dieron código 0 en modo normal y 10 al provocar el fallo. Las pruebas de tamaños pequeños comprueban identidades auxiliares fuera del dominio de la cota final.

## Verificación y relevo

Trabajé en la rama `r20/franja_cribada` sin remoto. Entre la reserva y la copia solo cambiaron las asignaciones del catálogo. La versión de la copia de `docs/research/priority-state.json` tiene SHA-256 `afccff1b095da616c9d2dfc38e9e56898590b33511727842619216fee2e72874`. Al cotejar con `main` en `86efd62574e89744637b89ababbbc85c9a0f78b7`, versiones 81/11/138, coincidían la ficha y la reserva de B-250. Verifiqué en ambas revisiones las diez huellas de la ficha y las 40 entradas de evidencia de los relevos de B-236, B-240, B-246 y B-247, 41 archivos distintos. Los dos módulos de B-250 ya tenían en esa referencia las huellas de la tabla.

Leí las diez fuentes de la [ficha B-250](../../../docs/research/priority-state.json), el [informe de B-236](../brecha_lean/informe.md), la [revisión de B-240](../../reviews/lectura_efectivo/informe.md), los dos controles citados y las pruebas sobre clases y pertenencia de las que depende [GapBudget](../../../GapBudget.lean). La lectura del diario, los intentos, Mathlib y las fuentes auxiliares de la aplicación asintótica fue parcial. El ensayo procede de la ficha del orquestador. Las constantes y los resultados de B-246 y B-247 se usan según sus fuentes formales. El antecedente en [B-240 §6](../efectivo/informe.md) tiene otros pesos de criba y otros umbrales.

| Orden | Fuente en `Erdos688.SieveSlice` | Teoremas públicos | SHA-256 |
|---:|---|---|---|
| 1 | `SieveSliceCount.lean` | `prime_count_le`, `padded_count` | `e83c897c66c8d8a48f6ac4d6fc663d09e10249def16a525ef6342114f4d0a458` |
| 2 | `SieveSlice.lean` | `width`, `band_count`, `cost` | `fe5d27165c8b359a723d5defe44eb1aa90bc99aeec68109051b59ed0a99ed6c8` |

Usé Lean 4.36.0, revisión `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, y Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` según el manifiesto. Estos son los comandos de reproducción con las dependencias ya compiladas.

~~~sh
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH LEAN_NUM_THREADS=1
export LEAN_PATH=/workspace/scratch/round20/oleans250:$(cat /workspace/scratch/round20/leanpath242)
for MOD in SieveSliceCount SieveSlice
do
  flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o /workspace/scratch/round20/oleans250/$MOD.olean $MOD.lean
done
sha256sum SieveSliceCount.lean SieveSlice.lean
git diff --check
python3 tools/check_public.py
~~~

Ambas compilaciones acabaron con código 0 y sin avisos. Comprobé los cinco tipos con `#check` y repetí las cinco consultas `#print axioms` desde un módulo temporal que importaba los resultados. Solo aparecieron `propext`, `Classical.choice` y `Quot.sound`. Lean aceptó, entre otras, estas comprobaciones en el espacio de nombres del trabajo.

~~~lean
import SieveSlice
import PassWindow
namespace Erdos688.SieveSlice
open Finset Bands Gap Filter

example (D : ℕ) : ShortSieve.mass D = SieveMass.mass D := rfl
example (A H : ℕ) (hA : H ≤ A) (hH : 8 ≤ Real.log H) :
    (((Ioc A (A + H)).filter Nat.Prime).card : ℝ) ≤
      16 * (H : ℝ) / Real.log H := prime_count_le H hH A hA
example (n : ℕ) : Pass.Cost n := cost n
example : ∀ᶠ n : ℕ in atTop, Pass.Cost n := Eventually.of_forall cost
example : (Ioc 2 5).filter Nat.Prime = {3,5} := by decide

end Erdos688.SieveSlice
~~~

Las pruebas tercera y cuarta usaron también `PassWindow` de B-251, disponible en la base compilada y en `main` con SHA-256 `87b0f03a743a17159b39e7e24b4ceddf75133907795fc5ed3ee2e9eca734829b` para `PassWindow.lean`. Los dos módulos entregados son independientes de B-251.

El control público dio 2 357 archivos, 462 módulos, 241 lemas y objetivos, 108 investigaciones y 7 reservas. Pasaron `git diff --check` y, para cada fichero nuevo, `git diff --no-index --check /dev/null RUTA` sin diagnósticos, con código 1 por diferencia en estos últimos. La revisión independiente y la reproducción global corresponden a la integración.

## Alcance para Erdős 688

B-236 cuenta todos los enteros al acotar el coste. La criba elimina el factor $L$ en el rango de B-250. No se obtiene aquí una cota inferior de huecos en el corte inicial, ni un tamaño efectivo para separar los supremos, ni una mejora de la constante de primer orden $1/e$. Las dos preguntas originales siguen abiertas.

**Paso siguiente en B-252.** Usar `Eventually.of_forall cost` para la hipótesis `hc` de `Pass.power_scale` y aportar por separado la cota de huecos en el supremo fraccionario $F$ con B-248 y B-249. Para $v=3V/2$, el gasto a descontar es $960nV$. Si se parte de más de $1000nV$ huecos para toda elección y se cumplen las hipótesis de la ventana, quedan más de $40nV$. La reserva de $V/2$ permite comparar estrictamente los supremos sin suponer que el supremo entero se alcance.
