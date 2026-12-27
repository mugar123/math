# B-246 · Criba cuadrática en un intervalo de enteros

**Resultado comprobado en Lean.** Para $A,H,D\in\mathbb N$ con $1\le D\le A$, sea
$B=\sum_{1\le d\le D}\mu(d)^2/d$. El [teorema `prime_bound`](../../../ShortSieve.lean#L44) da
$$
\#\{p\in(A,A+H]\mid p\text{ primo}\}\,B^2\le HB+D^4.
$$
La longitud $H$ puede ser cero. El extremo inferior es estricto y el superior está incluido. No se impone relación entre $H$ y $A$. La [definición `mass D`](../../../ShortSieveWeights.lean#L20) representa $B$ en los reales. La firma usa `Erdos688.ShortSieve.prime_bound A H D hD hA` con `hD : 1 ≤ D` y `hA : D ≤ A`.

## Motivación y antecedentes

En [B-236, `slice_card`](../../../GapBudget.lean) se cuentan todos los enteros al presupuestar los nuevos primos al bajar el corte. Junto con B-247, esta criba permitiría ahorrar un logaritmo en el coste de esa operación. El primer ensayo fue recuperar las coordenadas $\mu(r)/r$ por inversión sobre los divisores del cociente y diagonalizar mediante $\sum_{r\mid n}\varphi(r)=n$. El objetivo de B-246 termina en la desigualdad finita.

El antecedente escrito es el cuadrado de Selberg de [B-240 §6](../efectivo/informe.md), con [revisión independiente en §5](../../reviews/lectura_efectivo/informe.md). Allí se eligen coordenadas $\mu(r)/(\varphi(r)G)$ con $G=\sum_{d\le D}\mu(d)^2/\varphi(d)$ y $b_1=1$. La ficha B-246 propone usar el denominador $r$ y $b_1=B$. Así basta la cota trivial de cada sumando del peso. Se obtiene un error total $D^4$ y queda fuera de esta prueba la constante $2{,}11$ de (19) de B-240.

## Demostración

1. **[Inversión](../../../ShortSieveWeights.lean).** Para $I=\{1,\ldots,D\}$ y $v$ real arbitraria definimos
   $$
   b_k=k\sum_{\substack{d\in I\\ k\mid d}}\mu(d/k)v(d).
   $$
   En $\sum_{k\in I,\ r\mid k}b_k/k$ se cancela $k>0$ y se suman primero los términos de un mismo $d$. Si $r\nmid d$ no hay contribución. Si $d=rt$, la aplicación $j\mapsto rj$ lleva biyectivamente los divisores de $t$ a los $k$ con $r\mid k\mid d$, todos en $I$. La suma interior es $\sum_{j\mid t}\mu(t/j)=\mathbf1_{t=1}$ por `Nat.sum_div_divisors` y `ArithmeticFunction.moebius_mul_coe_zeta`. Queda exactamente $v(r)$ para cada $r\in I$.

2. **Elección de los pesos.** Tomamos $v(d)=\mu(d)/d$. Se tiene $b_1=B$. Si $k\mid d$ y $d\in I$, el valor absoluto de $k\mu(d/k)\mu(d)/d$ es a lo sumo $k/d\le1$. Por tanto $|b_k|\le D$ y $(\sum_{k\in I}|b_k|)^2\le D^4$. La inversión se ha demostrado para todos los índices, incluidos los que tienen factor cuadrado.

3. **[Término principal](../../../ShortSieveKernel.lean).** En la expansión del cuadrado se conservan todos los pares ordenados. Como cada divisor común de $k,l\in I$ pertenece a $I$, `Nat.sum_totient` da $\sum_{r\mid k,\,r\mid l}\varphi(r)=\gcd(k,l)$. Usando $\gcd(k,l)[k,l]=kl$ con $[k,l]$ el mínimo común múltiplo,
   $$
   Q=\sum_{k,l\in I}\frac{b_kb_l}{[k,l]}
   =\sum_{r\in I}\varphi(r)\left(\sum_{\substack{k\in I\\r\mid k}}\frac{b_k}{k}\right)^2
   =\sum_{r\in I}\frac{\varphi(r)\mu(r)^2}{r^2}\le B.
   $$
   La última comparación usa $\varphi(r)\le r$ y $r>0$.

4. **[Error bilateral](../../../ShortSieveInterval.lean).** Para $m>0$ la biyección $q\mapsto qm$ cuenta los múltiplos de $m$ en $J=(A,A+H]$ por
   $N_m=\lfloor(A+H)/m\rfloor-\lfloor A/m\rfloor$. La cota $|N_m-H/m|\le1$ implica $N_mt\le H(t/m)+|t|$ para cualquier $t$ real. Usando esta vez el desarrollo del cuadrado sobre los múltiplos comunes y poniendo $t=b_kb_l$, se obtiene
   $$
   \sum_{x\in J}\left(\sum_{\substack{k\in I\\ k\mid x}}b_k\right)^2
     =\sum_{k,l\in I}N_{[k,l]}b_kb_l
     \le HQ+\left(\sum_{k\in I}|b_k|\right)^2.
   $$

5. **[Primos](../../../ShortSieve.lean).** Si $p\in J$ es primo, entonces $p>A\ge D$, de modo que $1$ es su único divisor en $I$. En $p$ el cuadrado vale $B^2$. Los demás enteros aportan cantidades no negativas. La comparación anterior da el resultado, pues $H\ge0$.

## Controles de fallo

* Con $D=2$ los pesos son $3/2,-1$. En $(2,3]$ el término de la pareja $(1,2)$ vale cero. Multiplicar la cota superior $N_2\le1/2+1$ por $-3/2$ sin invertir el signo daría la desigualdad falsa $0\le-9/4$. La diagonal $(2,2)$ cuenta un múltiplo en $(3,4]$ gracias al extremo derecho.
* En $(1,2]$ y $D=2$ falla $A\ge D$. El primo $2$ aporta $1/4$ en vez de $9/4$. Esto refuta la extensión de la comparación puntual, sin decidir la desigualdad con el término $D^4$ en ese dominio.
* Ejecuté el [verificador previo](../efectivo/verificar.py) con `python3 -B research/packets/efectivo/verificar.py`. Pasaron 96 intervalos, 264 casos y 65 840 traslados. Con `--self-test` la omisión de la diagonal en el ensayo de cruces se detectó con código 10 y $1/6>0$ en $n=6$. Estos controles corresponden a B-240.
* Para los pesos de B-246 repetí la inversión, las dos expresiones de $Q$, el error firmado por pareja y la desigualdad final con fracciones exactas de Python 3.12.14. Pasaron 528 coordenadas, 160 intervalos y 57 200 parejas ordenadas. Este es el cálculo reproducible, ejecutado con `python3 -B -` sin optimización.

~~~python
from fractions import Fraction as Q
from math import gcd, isqrt, lcm
mu = {1:1}
for d in range(2, 33):
    mu[d] = -sum(mu[i] for i in range(1, d) if d % i == 0)
phi = {d:sum(gcd(i,d) == 1 for i in range(1, d+1)) for d in mu}
def prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p)+1))
cases = coords = pairs = 0
for D in range(1, 33):
    I = range(1, D+1)
    B = sum(Q(mu[d]**2, d) for d in I)
    b = {k:k*sum(Q(mu[d//k]*mu[d], d) for d in I if d % k == 0) for k in I}
    assert b[1] == B and max(map(abs,b.values())) <= D
    for r in I:
        assert sum(b[k]/k for k in I if k % r == 0) == Q(mu[r],r)
        coords += 1
    F = sum(b[k]*b[l]/lcm(k,l) for k in I for l in I)
    assert F == sum(phi[r]*Q(mu[r],r)**2 for r in I) <= B
    E = sum(map(abs,b.values()))**2
    assert E <= D**4
    for A,H in ((D,0),(D,1),(2*D,D+1),(D**2+1,2*D+8),(10**4+D,2*D)):
        J = range(A+1, A+H+1)
        S = sum(sum(b[k] for k in I if x % k == 0)**2 for x in J)
        L = Q(0)
        for k in I:
            for l in I:
                m,t = lcm(k,l),b[k]*b[l]
                N = (A+H)//m-A//m
                assert N == sum(x%m == 0 for x in J)
                assert abs(N-Q(H,m)) < 1 and N*t <= H*t/m+abs(t)
                L += N*t
                pairs += 1
        assert L == S and abs(S-H*F) <= E
        assert sum(map(prime,J))*B**2 <= S <= H*B+D**4
        cases += 1
print("D",D,"coordenadas",coords,"intervalos",cases,"pares",pairs)
~~~

## Verificación y relevo

Codex, agente `criba_cuadrado`, 27 de diciembre de 2026. Rama `r20/criba_cuadrado`, sin remoto. Reserva `748c1f924afd60ed6d305589df801b1e50b52703` y copia `d5a38acb1509ae0403ff58a884c0d0c1be86cb70`, versiones 76/11/125. Entre reserva y copia solo se añadieron reservas al catálogo. Al comparar con `main` en `515e0d6286c1e7ca03494dea6a8a7c3370182e7d`, versiones 77/11/129, se mantenían las fichas y reservas B-246 y B-247, sus fuentes y las 33 entradas de evidencia de los relevos B-236 y B-240.

Leí las cuatro fuentes de la ficha. Las consultas a los antecedentes auxiliares fueron parciales, en particular [B-209 §5.1](../cola_exacta/informe.md), [B-227 §3.4](../energia_espectral/informe.md), la revisión de B-240 y las identidades de Mathlib utilizadas. Los cuatro módulos dependen de Mathlib y entre sí. No incorporan como premisa las estimaciones escritas ni los resultados asintóticos del proyecto.

| Fuente de B-246 | SHA-256 cotejado |
|---|---|
| [GapBudget](../../../GapBudget.lean) | `96e3c49fb20315bc2bdc78ee91200442e575e3b4d7c691e1df3cdd4ab142c4a5` |
| [OutsideCharge](../../../OutsideCharge.lean) | `8d7b140bf4bac137acbe4317c2c69a1305bd38dba8e2a7984d0995d72376f9f4` |
| [PrimeBridge](../../../PrimeBridge.lean) | `e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8` |
| [B-240](../efectivo/informe.md) | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |

Compilé en serie con Lean 4.36.0 y la revisión de Mathlib indicada en `lake-manifest.json`. En el entorno de la ronda usé los siguientes comandos.

~~~sh
set -e
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH LEAN_NUM_THREADS=1
export LEAN_PATH=/workspace/scratch/round20/oleans246:$(cat /workspace/scratch/round20/leanpath242)

for MOD in ShortSieveWeights ShortSieveKernel ShortSieveInterval ShortSieve
do
  flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o /workspace/scratch/round20/oleans246/$MOD.olean $MOD.lean
done
git diff --check
python3 tools/check_public.py
~~~

Los 17 teoremas compilaron sin avisos. Las 17 consultas `#print axioms` en orden mostraron solo `propext`, `Classical.choice` y `Quot.sound`. Un `example` temporal con las dos apariciones de la suma explícita en lugar de `mass D` se cerró con `exact Erdos688.ShortSieve.prime_bound A H D hD hA`. Retiré ese ejemplo y repetí la compilación de los cuatro módulos. Pasaron `git diff --check` y los controles individuales `git diff --no-index --check /dev/null RUTA`, sin diagnósticos y con el código 1 por diferencia en estos últimos. El control público local dio 2 321 archivos, 440 módulos, 239 lemas y objetivos, 105 investigaciones y 8 reservas.

| Módulo en orden de compilación | Teoremas | SHA-256 |
|---|---:|---|
| `ShortSieveWeights.lean` | 5 | `3b8b4474c9fb35e024a9e13309930a9a39c441eac89ba9367bfbc3f2d08b4534` |
| `ShortSieveKernel.lean` | 4 | `9bd5d6027c119368dfe7d55b12d6ce847636c0f5fc2622f47182367377072b83` |
| `ShortSieveInterval.lean` | 4 | `94396acf0d73eedc4c242af3dea9f4149bed2715044e8ca015bb6cd54278aef6` |
| `ShortSieve.lean` | 4 | `a70999c751e14f52dff35420c5f8644513750f4e9aa4947cc2ffabe3d6dfec88` |

**Siguiente paso.** Aplicar `prime_bound` a B-247 con $D=\lfloor H^{1/4}\rfloor$ para usar su estimación inferior de $B$. Quedan para integración la lectura independiente, la reproducción global y la comprobación de ese enlace. Esta criba por sí sola no cambia la cota general de Erdős 688.
