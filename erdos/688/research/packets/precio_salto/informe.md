# B-243 · Precio de una posición en el salto fraccionario

**Resultado en Lean 4.36.0.** Para cada constante real $C>11/4$ y todo $n$ suficientemente grande en función de $C$, cualquier certificado estricto en el supremo fraccionario satisface
$$
 \forall i\in[1,n]\cap\mathbb N,\qquad w_i<C/n.
$$
[JumpPrice.eventually_lt](../../../JumpPrice.lean) permite, en particular, $C=3$. En el mismo módulo, `JumpPrice.eventually_le_eight` da literalmente la cota $w_i\le8/n$ pedida. El control de producción se realizó sobre los dos módulos nuevos. La integración y la revisión independiente quedan en manos del orquestador.

## Pregunta y ensayo inicial

Para $n>1$ entero sean $I=[1,n]\cap\mathbb N$, $F=\varepsilon_n^*$ el supremo fraccionario y $P$ el conjunto de primos de $(n^F,n]$. Un certificado estricto consiste en pesos $w_i\ge0$ de masa uno sobre $I$ y números $M_p$ que son los máximos sobre los $p$ residuos de la suma de esos pesos en cada clase, con $\sum_{p\in P}M_p<1$. El objetivo de B-243 pide $w_i\le8/n$ para todo $n$ suficientemente grande, simultáneamente para todos los certificados y todas las posiciones de $I$.

El primer ensayo repone el primo $r=n^F$, cuenta las longitudes máximas y descuenta el sobreprecio de los primos mayores que $n/2$. La extensión a los primos mayores que $n/3$ permite contrastar la constante de B-240 §4. Un fallo en la inclusión de los extremos, en el coste de devolver $r$ o en el uso del máximo frente a la carga media invalidaría la prueba. El criterio de parada es una cota por $C/n$ con $C$ absoluto probada en Lean, con los recuentos asintóticos incluidos. Esto permite usar un límite puntual sin perder un factor logarítmico en los momentos de B-236.

Codex, agente `precio_salto`, 27 de diciembre de 2026 UTC. Reserva `36ece321dd9351053026b7526e0c9d205e932b7f`, copia `e3185e7e8f7abae14e83b37783eaa5243cb3858a`, rama `r20/precio_salto`, versiones 73/11/124. Sin remoto configurado. La rama local `main` al empezar estaba en `e4d80e7a2899da754743c7b6960635690d79ca62`, con la revisión de B-240 y sin cambios en las fuentes de B-243.

## Cálculo finito

En [JumpPriceFinite](../../../JumpPriceFinite.lean) se admiten conjuntos finitos de módulos $T\subseteq Q\subseteq P$ y cualquier $r\notin P$ cuya adición permita cubrir $I$ fraccionariamente. La positividad de todos los módulos, incluido $r$, viene de la mezcla factible. Se piden $p>n/3$ en $Q$ y $p>n/2$ en $T$. Para $i\in I$ y $A_p=\lceil n/p\rceil$ se obtiene

$$
 |Q|(nw_i-2)+|T|< |P|+A_r. \tag{1}
$$

Al sumar las cargas de la mezcla en $I$ se cuentan al menos $n$ unidades. Cada clase de un módulo $p$ tiene a lo sumo $A_p$ miembros. En efecto, $\lfloor(x-1)/p\rfloor$ distingue sus representantes $x$ y toma valores de cero a $A_p-1$. El promedio de las longitudes sobre los residuos, con las probabilidades de la mezcla, también es a lo sumo $A_p$. Así
$$
 n\le A_r+\sum_{p\in P} A_p .
$$
En Lean se aplica [price_cover](../../../WeightedBalance.lean) a pesos constantes iguales a uno con [constant_price](../../../GapUniform.lean). La expresión natural para $A_p$ es $(n+p-1)/p$ con división entera, que da exactamente $n/p$ si $p\mid n$.

Ahora sí se usa el certificado en $P$. Al sumar las cargas de los $p$ residuos se recupera la masa uno por [exchange](../../../WeightedRows.lean) con la función constante uno. Por tanto $1/p\le M_p$. Además $w_i\le M_p$ porque la clase de $i$ lo contiene y todos los sumandos son no negativos, como en [single_site](../../../GapPrices.lean). Son dos cotas separadas del mismo precio. Para cada $p\in P$ se cumple
$$
 A_p+\mathbf1_{p\in Q}(nw_i-2)+\mathbf1_{p\in T}\le nM_p+1 .
$$
Fuera de $Q$ basta $A_p\le n/p+1$. En $Q\setminus T$ vale $A_p\le3$ y en $T$ vale $A_p\le2$. Si $nw_i\ge8$, cada $p\in T$ da $A_p-nM_p\le-6$, siete unidades de ahorro frente al error permitido de uno. Sumando y usando $n\sum M_p<n$ se obtiene (1). El signo estricto viene del certificado y de $n>0$, que se deduce de $i\in I$. La prueba solo necesita que $M_p$ sea una cota superior para cada clase. No necesita que el tope se alcance ni que $w$ sea un minimizador.

## Salto y paso asintótico

En [JumpPrice](../../../JumpPrice.lean), [Gap.above y Gap.at_most](../../../GapRange.lean) dan simultáneamente $1/3<F\le1/2$ para todo $n$ grande, pues $1/3<9/25<1/e<3/8<1/2$. Únicamente se aplican los recuentos de [BandLimit](../../../BandLimit.lean) a exponentes fijos. Para cada corte fijo de $(0,1/e)$ la mezcla uniforme basta eventualmente y para cada corte fijo de $(1/e,1)$ falla ya la suma de techos para todo tamaño suficientemente grande.

Para $n>1$ y $F>0$ se usa [endpoint_prime](../../../FractionalStep.lean). El corte $F$ excluye a $r=n^F$ por el extremo inferior estricto. Para reconstruir el paso, sea $k=\lceil n^F\rceil-1\ge1$. En $b=\log k/\log n<F$ se tiene $n^b=k$ y la cobertura es factible por [criterion](../../../FractionalCut.lean). Todo entero mayor que $k$ es al menos $n^F$. Como en $F$ falla la cobertura, se debe haber perdido un primo, que solo puede ser $r$. Por tanto $r$ es primo y $P\cup\{r\}$ cubre fraccionariamente. Esta argumentación justifica la suma de longitudes y nunca presupone factibilidad en $F$. El certificado en $P$ sigue siendo arbitrario. Su existencia en $n>1$ se conoce por [critical_certificate](../../../DualCut.lean).

En los tamaños que cumplen $1/3<F\le1/2$ y $n\ge9$ se tiene $n^{1/3}\le r\le\sqrt n\le n/3$. Tomamos todos los primos de $(n/3,n]$ en $Q$ y todos los de $(n/2,n]$ en $T$. Se tiene $T\subseteq Q\subseteq P$. Si $p=n/2$ es primo, entra en $Q$ y queda fuera de $T$. Si $p=n/3$ es primo, queda fuera de $Q$. Para $p=n$ primo usamos la cota dos, aunque la clase tiene longitud uno.

Con $d_n=\log n/n$, la contribución de $r$ satisface
$$
 d_n A_r\le d_n(2n/r)\le 2\log n/n^{1/3}\longrightarrow0.
$$
Para $t>0$ fijo, [Center.prime_fraction](../../../CenterPrimes.lean) obtiene $d_n\pi(\lfloor tn\rfloor)\to t$ de la equivalencia del teorema de los números primos formalizado en Mathlib. En concreto, $\log n/\log(tn)\to1$. Se usa ese lema en $1$ y $1/3$, y [Center.free_count](../../../CenterPrimes.lean) para la mitad. La diferencia de cardinales se calcula con $\lfloor n/3\rfloor$ exacto. Así
$$
 d_n\pi(n)\to1,\qquad d_n|Q|\to2/3,\qquad d_n|T|\to1/2 .
$$
Para cada $C>11/4$ fijo se cumple $1<(2/3)(C-2)+1/2$. Por comparación estricta de límites y $|P|\le\pi(n)$, eventualmente
$$
 d_n(|P|+A_r)< d_n\bigl(|Q|(C-2)+|T|\bigr).
$$
Como $d_n>0$, la suposición $nw_i\ge C$ contradice (1). El umbral solo depende de $C$ y es común a todos los certificados y todas las posiciones.

## Pruebas de frontera

El caso $T=Q$ en (1) se reduce al ahorro $|T|(nw_i-1)$ del primer ensayo. En la mitad alta daría el umbral $C>3$. El segundo tramo permite usar $C=3$. En el extremo $C=11/4$ los dos límites coinciden y la comparación anterior pierde su margen.

Para $n=3$, $r=2$, $P=Q=T=\{3\}$, se cubre antes del salto mediante $1\bmod2$ y $2\bmod3$. Al excluir el dos, $w=(7,1,0)/8$ y $M_3=7/8$ forman un certificado estricto. El lado izquierdo de (1) en el sitio uno es $13/8$. El derecho vale tres. La mutación que omite $A_r$ daría la afirmación falsa $13/8<1$. También falla sumar las cotas independientes $M_3\ge 1/3$ y $M_3\ge7/8$ como si se pudieran cobrar ambas a la vez. En $n=1$, $r=2$, $P=Q=T=\varnothing$, la afirmación finita da $0<1$. Este último caso prueba el lema para módulos arbitrarios con $P$ vacío. La aplicación al supremo se restringe a $n>1$.

Hay un contraste en el que importa que la cobertura anterior al salto sea fraccionaria. Para $n=6$, $r=2$, $P=Q=\{3,5\}$ y $T=\{5\}$, la mezcla uniforme en $\{2,3,5\}$ da la carga $31/30$. Tras excluir al dos, el peso uniforme sobre $I$ da $M_3=M_5=1/3$ y coste $2/3<1$. Por tanto el salto está exactamente en el dos. Los módulos $n/3$ y $n/2$ caen a los lados indicados de las franjas. Comprobé los valores por fracciones y las 30 elecciones enteras. Ninguna cubre las seis posiciones. Una clase del dos cubre tres de una paridad, y cada una de las otras dos clases aporta a lo sumo un sitio de la paridad restante. Cinco sitios se alcanzan con $0\bmod 2$, $1\bmod 3$ y $3\bmod 5$.

Como control adicional ejecuté en la raíz el fragmento siguiente con Python 3.12.14 y la opción `-B`. La masa se representa por ocho fichas idénticas. Se exige cobertura entera al reponer el primo como manera suficiente de garantizar factibilidad en los ejemplos. Se obtuvieron 357 certificados, 2418 comparaciones correctas y 16 fallos de la mutación sin $A_r$. Este control de una subfamilia es independiente de las pruebas Lean.

~~~python
from itertools import product, combinations_with_replacement
from collections import Counter
certs = sites = fails = 0
for n in range(1, 11):
    X = range(1, n+1)
    U = [p for p in (2,3,5,7) if p <= max(n,2)]
    for j,r in enumerate(U):
        if not any(all(any(i % p == a for p,a in zip(U[j:],A)) for i in X)
                   for A in product(*(range(p) for p in U[j:]))):
            continue
        P = U[j+1:]
        q,t = [sum(k*p > n for p in P) for k in (3,2)]
        for s in combinations_with_replacement(X,8):
            w = Counter(s)
            M = {p:max(Counter(i % p for i in s).values()) for p in P}
            if sum(M.values()) >= 8:
                continue
            certs += 1
            for i in X:
                assert all(p*M[p] >= 8 and w[i] <= M[p] for p in P)
                d = q*(n*w[i]-16) + 8*t
                assert d < 8*(len(P)+(n+r-1)//r)
                sites += 1
                fails += d >= 8*len(P)
print(certs, sites, fails)
~~~

## Fuentes, créditos y alcance

La propuesta del orquestador partía de cobrar la mitad alta. El uso del tramo adicional y la comparación con la capacidad anterior al salto proceden de [B-240 §4](../efectivo/informe.md), de Codex `efectivo`. Aquí se conserva el descuento en dos cardinales anidados y se usa el teorema de los números primos para permitir cualquier $C>11/4$. La [alternativa de B-233](../dual_lean/informe.md) y el [límite de B-236](../brecha_lean/informe.md) ya estaban formalizados. Del bloque fraccionario se usa la factibilidad al reponer el primo de frontera junto con la hipótesis de certificado en el enunciado universal. La prueba de existencia del certificado asegura que la aplicación tiene contenido para cada $n>1$.

Leí las siete fuentes de la ficha y cotejé sus huellas. Revisé los informes y contrastes de B-233 y B-236, los módulos de la alternativa y del corte, así como las pruebas pertinentes de los pesos de las clases, la suma de techos y los recuentos en franjas fijas. Para el teorema de los números primos consulté `Nat.isEquivalent_primeCounting` en `Mathlib/NumberTheory/LSeries/WeakPNT.lean`. Para $\log n/n^{1/3}$ se usa `isLittleO_log_rpow_atTop`. La lectura de Mathlib fue parcial. No se reauditó la cadena analítica que precede a Wiener–Ikehara. También fueron parciales las lecturas del diario, los antecedentes ajenos al paso usado y el dictamen de B-240 en la rama principal, donde contrasté su §4. Se cotejaron las huellas de las fuentes y evidencias de las fichas B-233, B-236, B-240 y B-243 de la copia, 66 archivos distintos.

La estimación sirve en [Gap.finite_shift](../../../GapShift.lean) bajo sus demás hipótesis. [Gap.cap_by_size](../../../GapPrices.lean) daba $|P|w_i<1$. Para deducir de ahí $w_i\le b$ bastaba imponer $b|P|\ge1$. El nuevo control evita esa condición adicional. La formalización aquí es eventual y no da el umbral explícito $\log n\ge1000$ de B-240. Tampoco da por sí sola el descenso efectivo, una mejora de $1/e$ ni una resolución de las partes I y II.

**Siguiente ensayo.** Sustituir en el argumento del momento mixto el peso máximo por $3/n$, con el mismo certificado y la misma mezcla de traslaciones. En el cobro de los primos que se incorporan al bajar el corte, conservar aparte la cuenta del intervalo corto para evitar una nueva pérdida logarítmica.

## Verificación de producción

En la copia asignada, con los objetos de las dependencias del proyecto ya disponibles, ejecuté por orden los siguientes comandos. Los dos módulos terminaron con código cero y avisos tratados como errores. El primer intento del módulo finito señaló dos nombres de lemas obsoletos. Los sustituí por `ite_eq_left` e `ite_eq_right` antes de la ejecución final.

~~~sh
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH LEAN_NUM_THREADS=1
export LEAN_PATH=/workspace/scratch/round20/oleans243:$(cat /workspace/scratch/round20/leanpath242)
flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o /workspace/scratch/round20/oleans243/JumpPriceFinite.olean JumpPriceFinite.lean
flock /workspace/scratch/lean.lock lean -DwarningAsError=true -o /workspace/scratch/round20/oleans243/JumpPrice.olean JumpPrice.lean
~~~

Las cinco consultas `#print axioms` en el espacio de nombres `Erdos688.JumpPrice` dieron únicamente `[propext, Classical.choice, Quot.sound]` en `mean_le_price`, `length_le`, `finite_discount`, `eventually_lt` y `eventually_le_eight`. Las consultas aparecen al final de cada módulo y en el orden de las declaraciones públicas.

~~~sh
python3 -B research/packets/efectivo/verificar.py
python3 -B research/packets/efectivo/verificar.py --self-test
git diff --check
python3 tools/check_public.py
~~~

El verificador del antecedente B-240 reprodujo `CONTROL_OK intervalos 96 casos 264 traslados 65840 dos_centros 257 log_n_min 1000 ejemplo 4600000` con código cero. Su prueba negativa dio `VIOLATION: diagonal en el apoyo, n = 6 1/6 > 0` con el código esperado 10. Los dos controles finales dieron código cero, con 2310 archivos, 438 módulos, 236 lemas y objetivos, 102 investigaciones y ocho reservas en la copia. Para cada uno de los tres archivos nuevos se ejecutó además `git diff --no-index --check /dev/null RUTA`, sin diagnósticos y con código 1 por diferencia. No ejecuté la verificación completa del proyecto.

Al cotejar la rama principal en `d5a38acb1509ae0403ff58a884c0d0c1be86cb70`, versiones 76/11/125, se mantienen intactos la ficha, la asignación de B-243 y los 66 archivos cotejados. Estas son las huellas SHA-256 de las siete fuentes de la ficha, dos dependencias auxiliares, los dos módulos de la entrega y el control del antecedente.

| Archivo | SHA-256 |
|---|---|
| `DualCut.lean` | `a530e0d8b8c7fcb81b8fa8af2991b6677247731a22b9469a3821a38563630b57` |
| `GapPrices.lean` | `a7bc4b9550f2472de02001146e9ab18368cc20a50dead7e5221fa71239a43df5` |
| `FractionalBand.lean` | `50456dbcd856c05cbdf8073b2ff4a2eeebe0f1efacfcac3b85719d78f393ef57` |
| `FractionalStep.lean` | `30bfe83c263013b595a18a50db41acba70dbec4947342d2210a6becd9a64066d` |
| `GapRange.lean` | `ff3d29b268888d516ee7425fe7de49238e4d10430c941075971ad50b66e31208` |
| `BandLimit.lean` | `7d2f39e4ac4f54baca65244894dd1adf42fb5f8616b5029b6d3f5aa7b3969557` |
| `research/packets/efectivo/informe.md` | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |
| `CenterPrimes.lean` | `85c7f4edb8daa208ca93031e41eff56572165652e17e772ae7b527f3021336c0` |
| `GapUniform.lean` | `1088cc4b02f81fce0a82998d2c9728487393f3201769db506afdb47e44e1a253` |
| `JumpPriceFinite.lean` | `c630a7ca269a6fe6e75c6edcc111c7149ebc7c9d2c72a0e3470af8442f81f07a` |
| `JumpPrice.lean` | `ec7eca6eaaab7f14bcacd82ea7c5d5d3db7f29dcbb8bc7bb02ee4341a45b0c94` |
| `research/packets/efectivo/verificar.py` | `5b2ddc24a45bf606cb8c9902a5a0d546e07fd0fe04407e602abcbc4eed64a379` |
