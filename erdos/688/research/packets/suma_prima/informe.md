# B-244 · La suma de log p/p con error absoluto uniforme

Codex, agente `suma_prima`, 27 de diciembre de 2026. La reserva corresponde a la base
`36ece321dd9351053026b7526e0c9d205e932b7f` y la copia a
`e3185e7e8f7abae14e83b37783eaa5243cb3858a`, versiones 73/11/124. Entre ambas solo cambia el registro de las reservas.

## Objetivo y alcance

Para $X\ge1$ real defino
$$
 T(X)=\sum_{\substack{1\le p\le\lfloor X\rfloor\\p\ {\rm primo}}}
       \frac{\log p}{p}.
$$
El objetivo de la ficha es obtener una constante absoluta $C$ tal que, para todo $X$ suficientemente grande, $|T(X)-\log X|\le C$. En [PrimeMass](../../../PrimeMass.lean) la declaración `Erdos688.PrimeMass.mertens` tiene esa forma. Las declaraciones `mertens_bounds` y `mertens_explicit` dan más precisión. Para **todo $X\ge1$** se cumple
$$
 -3\le T(X)-\log X\le\log 4,\qquad |T(X)-\log X|\le3.
$$
La única hipótesis de las cotas explícitas es $1\le X$. El extremo superior incluye el primo cuando $X$ es primo. Todos los logaritmos son naturales.

En el #688, la masa de recíprocos de los primos en $(n^u,n^v]$ interviene en la comparación de coberturas fraccionarias con la suma de techos. [BandLimit](../../../BandLimit.lean) la trata con exponentes fijos y [GapRange](../../../GapRange.lean) obtiene el límite $1/e$ para el exponente fraccionario. El error uniforme de esta ficha es una entrada para estudiar cortes variables. Las dos preguntas originales siguen abiertas.

## Prueba

El punto de partida es la reducción por el factorial de [B-228, §7.2](../brecha_entera/informe.md) y [B-240, §2](../efectivo/informe.md), también en el [ensayo de lectura de B-236, §5](../../statement_checks/lectura27b/revision.md). En ese ensayo el error se encierra entre $-6$ y $4$. Aquí agrupo las potencias por primo desde el principio. Esto permite pagar el redondeo con $\vartheta$ y controlar las potencias de orden superior mediante una diferencia telescópica finita. Los módulos dependen exclusivamente de Mathlib. La identidad de las valoraciones permite trabajar con una sola suma sobre los primos.

En [PrimeMassFactorial](../../../PrimeMassFactorial.lean) uso para $x>0$
$$
 x\big(\log(x+1)-\log x\big)\le1
$$
por $\log t\le t-1$ en $t=(x+1)/x$. De aquí resulta para cada entero $m\ge0$
$$
 m(\log(m+1)-1)\le\log(m!)\le m\log m.
$$
En la cota inferior, al pasar de $m$ a $m+1$ se suma $\log(m+1)$ y se usa el incremento con $x=m+1$. La cota superior se deduce de $m!\le m^m$. El caso inicial $m=0$ usa $0!=1$ y la convención `Real.log 0 = 0` de Lean.

Fijo ahora $m\ge1$. Para $p$ primo, escribo $v_p$ para la multiplicidad de $p$ en $m!$. La identidad de soporte es exacta porque $p\mid m!$ equivale a $p\le m$. Legendre y la suma geométrica dan
$$
 \log(m!)=\sum_{p\le m}v_p\log p,\qquad
 \frac m p\le v_p+1,\qquad v_p\le\frac m{p-1}.
$$
En efecto, la fórmula de Legendre expresa $v_p$ como suma de $\lfloor m/p^j\rfloor$ para $j\ge1$. Basta el primer sumando en la primera desigualdad. En la segunda se acotan todas las potencias juntas. La condición $p\ge2$ justifica tanto el paso de la resta natural $p-1$ a la real como las divisiones.

Para el extremo superior,
$$
 mT(m)\le\log(m!)+\vartheta(m)
 \le m\log m +m\log4 ,
 \qquad \vartheta(m)=\sum_{p\le m}\log p .
$$
Se aplica la cota elemental de Chebyshev que se deduce de $\prod_{p\le m}p\le4^m$. Cada primo se cobra una vez en $\vartheta$.

Para el extremo inferior,
$$
 \log(m!)\le m\left(T(m)+\sum_{p\le m}\frac{\log p}{p(p-1)}\right).
$$
La segunda suma se amplía por positividad a todos los enteros $2\le k\le m$. Si $A(x)=(\log x+2)/x$ y $x\ge1$, se cumple
$$
 \frac{\log(x+1)}{(x+1)x}+A(x+1)\le A(x).
$$
Al multiplicar por $x(x+1)$, basta $(x+1)(\log(x+1)-\log x)\le2$. El incremento ponderado por $x$ es a lo sumo uno y el incremento sin peso también, por $x\ge1$ y monotonía del logaritmo. Así la suma cuesta a lo sumo $A(1)-A(m)\le2$. Se obtiene $T(m)\ge\log(m+1)-3$.

Para todo $X\ge1$, se tiene $1\le m=\lfloor X\rfloor\le X<m+1$ y $T(X)=T(m)$. Los dos extremos naturales se aplican directamente por monotonía. En particular $1\le X<2$ admite la suma vacía. Finalmente $\log4\le4-1=3$.

## Comprobaciones y procedencia

Las cuatro huellas de antecedentes coinciden con la [ficha B-244](../../../docs/research/priority-state.json). Leí los dos módulos de antecedentes y las secciones citadas de las pruebas escritas. La lectura de los manuscritos se limitó a los pasos pertinentes. Las pruebas nuevas no importan resultados del proyecto ni emplean el teorema de los números primos. Mathlib está fijada por [lake-manifest.json](../../../lake-manifest.json) en `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Las entradas aritméticas principales son `Nat.factorization_factorial`, `Nat.factorization_factorial_le_div_pred`, `Nat.Prime.dvd_factorial`, `Nat.prod_primeFactors_pow_factorization` y `Chebyshev.theta_le_log4_mul_x`.

Un control exacto independiente de los cálculos con logaritmos reconstruyó los 257 factoriales hasta $256!$ y comprobó las dos desigualdades de valoración en 7 797 pares. En $4!$, tomar solo las primeras potencias reconstruye $2^2\cdot3=12$ en vez de $24$. En $3!$ se tiene $v_2=1<3/2$, de modo que no se puede descartar el error de redondeo. La salida del siguiente control con Python 3 es `257 7797`.

~~~python
from math import factorial, isqrt, prod

def test(N):
    primes = [p for p in range(2, N + 1)
              if all(p % q for q in range(2, isqrt(p) + 1))]
    total = 0
    for m in range(N + 1):
        ps = [p for p in primes if p <= m]
        def valuation(p):
            ans, d = 0, p
            while d <= m:
                ans += m // d
                d *= p
            return ans
        v = {p: valuation(p) for p in ps}
        assert prod(p ** v[p] for p in ps) == factorial(m)
        for p in ps:
            assert (p - 1) * v[p] <= m < p * (v[p] + 1)
            total += 1
    print(N + 1, total)
test(256)
assert 2 ** (4 // 2) * 3 ** (4 // 3) == 12 < factorial(4)
assert 2 * (3 // 2) < 3
~~~

También reproduje `python3 research/packets/efectivo/verificar.py` de B-240. Dio 96 intervalos, 264 casos, 65 840 traslados y 257 pruebas de dos centros. La opción `--self-test` detectó la retirada de la diagonal en $n=6$ con código 10. Estos controles del antecedente son independientes del resultado analítico de esta ficha.

## Verificación local de Lean

Las consultas de axiomas de los cuatro teoremas públicos de [PrimeMassFactorial](../../../PrimeMassFactorial.lean) y los cinco de [PrimeMass](../../../PrimeMass.lean) devolvieron únicamente `[propext, Classical.choice, Quot.sound]`. Ambos módulos se compilaron con Lean 4.36.0 y avisos como errores. Repetí la compilación local con las mismas fuentes. Las huellas SHA-256 de los dos ficheros son

~~~text
b958e10caf32d35af34078abb49bb2eb1ef2a890f5e0099ed91417d737498815  PrimeMassFactorial.lean
389d4c65acec0f02af72b5dc96e4b6cf5a5852fb725441ba04e6406e7ca812ef  PrimeMass.lean
~~~

El directorio de objetos y el fichero con las rutas de las dependencias pertenecen al entorno de esta ronda. Los comandos de repetición fueron

~~~sh
set -e
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH LEAN_NUM_THREADS=1
export LEAN_PATH=/workspace/scratch/round20/oleans244:$(cat /workspace/scratch/round20/leanpath242)
sha256sum PrimeMass*.lean
for MOD in PrimeMassFactorial PrimeMass
do
  flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o "/workspace/scratch/round20/oleans244/$MOD.olean" "$MOD.lean"
done
sha256sum PrimeMass*.lean
git diff --check
python3 tools/check_public.py
~~~

El control local dio 2 310 archivos, 438 módulos, 236 lemas y objetivos, 102 investigaciones y ocho reservas. Se comprobó también el espacio en blanco de las tres fuentes nuevas por separado. Al cotejar con `main` en `d5a38acb1509ae0403ff58a884c0d0c1be86cb70`, versiones 76/11/125, se mantienen tanto la ficha B-244 como los SHA-256 de todos sus antecedentes. La integración, la reproducción global y la lectura independiente de los tipos corresponden al orquestador y al revisor.

## Siguiente paso

La ficha B-245, incorporada después de la reserva, aborda por separado la sumación de Abel de [B-240, (6)](../efectivo/informe.md) para $1<X\le Z$, con el extremo inferior estricto. Se puede aplicar `sum_mul_eq_sub_sub_integral_mul` con $f(t)=1/\log t$ y $c(k)$ igual a $(\log k)/k$ para los primos y cero en los demás enteros. Las sumas parciales comienzan en cero, donde $c(0)=0$. Con $C=3$, la meta de B-245 sería $6/\log X$. Si se aprovechan ambos extremos de `mertens_bounds`, una meta más precisa para el error al comparar $\sum_{X<p\le Z}1/p$ con $\log(\log Z/\log X)$ es $(3+\log4)/\log X$ por la amplitud del intervalo de los restos. Quedan fuera de esta ficha tanto ese paso como la aplicación a los exponentes.
