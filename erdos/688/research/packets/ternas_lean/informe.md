# B-175 · Ternas con el menor primo incidente

Autor de la formalización, `ternas_lean`, agente de Codex. Base local `254a132fd9cde7d4537c309f62f43f650c7ea2f0` de `r20/ternas_lean`, estado 20, prioridades 5 y catálogo 32. Sin remoto. La prueba escrita es del orquestador, [B-171, §§1–3](../ofertas_fijas/informe.md).

## Objetivo del ensayo

Para todo $n$ natural, todo conjunto finito $P$ de primos `Admissible n p` y una asignación arbitraria $a$ de una clase por primo, contar una sola vez cada terna de aciertos que contiene el menor de los aciertos de su posición en $[1,n]$. El objetivo exacto es $\sum_{x=1}^n B(D_P(x))$ con $B(d)=\binom d2-(d-1)_+$. Ensayo primero la biyección que retira el menor y conserva el par restante. La unicidad entre posiciones debe deducirse de `Centers.one_center`.

Para (9) hay que conservar las ternas incluidas en una parte elegida al trasladar todas sus clases en el mismo $h$, con $0\le h<H$ y orígenes en $[1,n-H]$. Pruebas adversas previstas para los grados 0, 1 y 2, la supresión del mínimo y el olvido del recorte final. El criterio de parada es verificar el recuento y la desigualdad global en las clases reales, incluido el caso de ofertas fijas. El vínculo con el problema 688 es la conservación de una cantidad cuadrática que se relaciona con la pérdida por solapamiento. La criba grande y la existencia de menús con el control exigido en (13) quedan fuera de esta entrega.

## Mecanismo y alcance finitos

En [AnchorTriples](../../../AnchorTriples.lean) se usa $S_x=$ `Ten.incident P a x`, el filtro de $P$ por $a(p)\bmod p=x\bmod p$. Su cardinal es `Energy.degree P a x`. Las colecciones son conjuntos finitos de conjuntos finitos. No se guarda una etiqueta de posición ni se permiten permutaciones de una misma terna.

1. `mem_triples` exige $T\subseteq S_x$, $|T|=3$ y un elemento de $T$ menor o igual que **todo** elemento de $S_x$. En un conjunto no vacío hay un único mínimo $p$. Según `triples_eq_image`, insertar $p$ en los subconjuntos de dos elementos de $S_x\setminus\{p\}$ da exactamente estas ternas. Borrarlo recupera la pareja, lo que prueba la inyectividad. `card_triples` da $B(|S_x|)$ incluso si $S_x$ es vacío. `B_eq` y `B_add` proceden de la recurrencia de Pascal y tratan la resta truncada en los naturales.
2. Para `Admissible n p` se exige primalidad, $n^9<p^{25}$ y $p\le n$. En [Centers](../../../concentracion/Centers.lean) tres de esos primos tienen producto mayor que $n$. Si son distintos y comunes a dos posiciones, su producto divide la diferencia. `position_unique` aplica `Centers.one_center` a cualquier conjunto de tres o más primos incidentes en ambos puntos. `edge_source` da la existencia y unicidad de la posición común de cada terna en el intervalo entero. `edges_card` suma una unión disjunta. Se puede reducir $[1,n]$ a $[1,L]$ con $L\le n$ manteniendo la admisibilidad original. `edges_cut` da el coste exacto de excluir $(n-H,n]$, con $n-H$ truncado en cero.
3. En [AnchorTranslation](../../../AnchorTranslation.lean), `incident_translate` prueba por congruencias en ambos sentidos que la incidencia de $P\cap A$ en $x+h$ con las clases trasladadas es $S_x\cap A$. Si $p=\min S_x$ se retiene, las ternas incluidas en $A$ son todas las que se extraerían de $S_x\cap A$. Si se pierde, ninguna sobrevive. `triples_filter` y `retained_card` formalizan ambas alternativas. Para $S_x$ vacío la cuenta siempre es cero.
4. `surviving_edges` envía las ternas retenidas como los mismos conjuntos de tres primos al intervalo final, pues $1\le x\le n-H$ y $h\le H$ implican $1\le x+h\le n$. Funciona con cualquier $P,A$ finitos. La inclusión se prueba para $P\cap A$, donde el mínimo original sigue siendo mínimo si sobrevive. `translation` usa la monotonía de $B$ para pasar al grado de $A$. Esto evita exigir $A\subseteq P$ o afirmar que el mínimo sigue siendo el mismo al añadir primos externos. Para esta desigualdad basta que el cardinal de una unión sea a lo sumo la suma de cardinales. La admisibilidad sí interviene en la igualdad inicial.
5. `accepted` retiene precisamente $A_h=\{p\in P:(a(p)+h)\bmod p\in M_p\}$. `count_success` identifica el cardinal filtrado con la suma de productos de los tres indicadores. `menu_translation` es (9) sin dividir por $n$. `sum_translations` suma para $0\le h<H$ e intercambia las sumas sobre $h$ y las ternas de una colección fija. No se suponen densidades ni independencia.

En [AnchorTail](../../../AnchorTail.lean) se mantiene explícita la diagonal $\Delta_P=\sum_{p\in P}p^{-2}$ junto a $s_P=\sum_{p\in P}p^{-1}$ y $N=|P|$. Para primos arbitrarios `degree_round` y `pairs_round` dan

$$
\left|\sum_{x\le L}D_P(x)-Ls_P\right|\le N,\qquad
\left|2\sum_{x\le L}\binom{D_P(x)}2-L(s_P^2-\Delta_P)\right|\le N^2
$$

con $x\ge1$. El primer error se obtiene contando cada fila entre suelo y techo. El segundo reescribe el término de `Sync.together_round` mediante $d(d-1)=2\binom d2$. Bajo admisibilidad, `edges_add_lost` y `edges_round` reemplazan la suma de pares por el cardinal de las ternas más la pérdida `Redundancy.lost`. En `pairs_tail` se restan los dos intervalos iniciales de longitudes $n$ y $(n-H)_+$. Los dos errores $N^2$ se dividen por dos y la diagonal solo puede disminuir el término principal. Como $B(d)\le\binom d2$, `edges_trim` prueba

$$
|\mathcal E_n|\le |\mathcal E_{(n-H)_+}|+Hs_P^2/2+N^2.
$$

La cobertura no es una hipótesis de ninguna de estas cuentas. En particular, el control no presupone la abundancia de ternas retenidas para algún desplazamiento.

## Controles finitos

Se reprodujo el [control de B-171](../ofertas_fijas/verificar.py) con `python3 -B research/packets/ofertas_fijas/verificar.py` y el mismo comando con `--self-test`. El primero salió con código 0 y el segundo con el fallo previsto, código 10. Se repitieron ambos añadiendo `-O` con idénticos resultados.

~~~text
CONTROL_OK máscaras=16383 ternas=95 interiores=50 traslaciones=4520 discrepancias=1008 renovaciones=1142
VIOLATION: independencia de tres éxitos 0
~~~

Control adicional de autor. En $n=11$ se probaron todos los perfiles de $P=\{3,5,7,11\}$, todas las partes de $P\cup\{2\}$ con la clase externa de 2 fijada en 0, cuatro tamaños de recorte y todos los desplazamientos hasta el extremo incluido. Se calcularon los grados trasladados directamente. En $n=600$ se usaron cuatro primos de la franja del §7 de B-171. Con las cuatro clases centradas en 600, el desplazamiento $h=1<H=2$ invalida la cuenta sin recorte. Por separado, al quitar el 11 sin desplazar se obtiene una desigualdad estricta en el único centro de grado cuatro.

~~~bash
python3 -B - <<'PY'
from fractions import Fraction
from itertools import combinations, product
from math import comb

def B(d):
    return comb(d, 2) - max(d - 1, 0)

def row(P, a, x, h):
    return [p for p in P if (a[p]+h) % p == x % p]

def edges(S):
    return {(S[0], q, r) for q, r in combinations(S[1:], 2)}

n, P = 11, (3, 5, 7, 11)
assert all(n**9 < p**25 and p <= n for p in P)
parts = [A for k in range(6) for A in combinations((2,)+P, k)]
s = sum(Fraction(1, p) for p in P)
tests = 0
for residues in product(*(range(p) for p in P)):
    a = {2: 0, **dict(zip(P, residues))}
    rows = [row(P, a, x, 0) for x in range(1, n+1)]
    E = [edges(S) for S in rows]
    assert all(len(e) == B(len(S)) for e, S in zip(E, rows))
    full = set().union(*E)
    assert len(full) == sum(map(len, E))
    for H in (0, 2, 11, 12):
        kept = set().union(*E[:max(n-H, 0)])
        assert len(full)-len(kept) <= H*s*s/2 + len(P)**2
        for h in range(H+1):
            for A in parts:
                good = sum(all(p in A for p in t) for t in kept)
                assert good <= sum(B(len(row(A, a, x, h))) for x in range(1, n+1))
                tests += 1
print("cotas", tests)
n, P = 600, (11, 13, 17, 19)
assert all(n**37 < p**100 and p**200 <= n**99 for p in P)
a = dict.fromkeys(P, n)
E = [edges(row(P, a, x, 0)) for x in range(1, n+1)]
assert not any(E[:-1]) and len(E[-1]) == 3
assert sum(B(len(row(P, a, x, 1))) for x in range(1, n+1)) == 0
assert all(11 in t for t in E[-1]) and B(len(row(P[1:], a, n, 0))) == 1
print("sin recorte", 3, ">", 0, "sin mínimo", 0, "<", 1)
PY
~~~

~~~text
cotas 1071840
sin recorte 3 > 0 sin mínimo 0 < 1
~~~

## Fuentes y reproducción

Las cuatro fuentes de la ficha B-175 se leyeron completas. El argumento de inserción y borrado en [RowTriples](../../../RowTriples.lean), la unión disjunta de [ElevenSets](../../../ElevenSets.lean) y el recuento de [Redundancy](../../../Redundancy.lean) sirvieron de antecedentes. Aquí se fija el menor de todos los incidentes en la posición antes de extraer las ternas. También se leyeron las definiciones y pruebas locales usadas para los grados, las clases y los momentos. De B-166 se consultaron solo el §1 y el inicio del §2 como contexto histórico. Su argumento probabilístico no es premisa de los módulos.

La ficha está reservada desde `c7c776c9bc70a13bc50d448f0ad60d6b40b3a377`. Al comparar la base de trabajo con `main` en `d618f0bfb31dc5bd25f9acdeb508db9bac785503` (21/6/33) no había cambios en archivos Lean ni en las fuentes de la ficha. En esa revisión se leyeron además `research/packets/ofertas_fijas/alcance.md` (`dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0`) y `research/reviews/listas_fijas/dictamen.md` (`0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3`). Evalúan la prueba en prosa de B-171. Esta entrega de Lean requiere su propia revisión de tipos.

Huellas SHA-256 de las cuatro fuentes de la ficha, antecedentes y dependencias locales directas de la prueba.

~~~text
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203  research/packets/ofertas_fijas/verificar.py
6ea0d6943f7fc2f2073f05b930d7f397c8372bd1074073ba9020251593d2e5b9  concentracion/Centers.lean
ed0f39b05887a5d9aee5815b86bd3b0e579b87541b33445c6392761f58667745  ElevenSets.lean
77df1fea0c615d14252f89ee379f53e208cd8c961b3342add95c00c10b167fa0  RowTriples.lean
81e833f2411438fe3aafb04725c217fc5aea79aa47153490623ad34a05b889ea  Redundancy.lean
ecd58533162793473fcceb638705a6df379a010c3e6b51a2fb42a72bb431f748  TenLocal.lean
a86cc36d44d99608b67f7783e1da1274448024fb29ec8ee855f1539de27a8faf  Energy.lean
e25e45bb10994dec4ad61a63a7fb80c7f9bfd25690a36e2494577314a256eee8  PrimeBridge.lean
12674160fac212935bc5789853dfa612b9c9f90a65dc1235bd4c4a4c9f08ff0f  Blueprint.lean
61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc  RealBridge.lean
0cff126990dd193d9b85f84174ecb3ab08f0abbde6010837bb952cba2e2e7cb1  PairCount.lean
36aa7bb772db01d891e517a128f228075a8e679164a5eb3c07f8b16f5a15a119  OverlapKernel.lean
b4ae4c060783c86e3dbf94d35a0525049e65bdcfeaeed2875e5a7874a99c88e7  OverlapMoment.lean
c81dc1a77b996c655462831db4fc883a9024deb9c228feea1679582cd8d792ee  RowMass.lean
2c8b583fa26212cb1434a818ecd0cd2644ec65fe27a56e1592c3e3e441ab4980  BandLoss.lean
1f4b55185a84b3a13b2b059bc0c1e9873b0e512e636080483ba9eead515dfa46  WindowBound.lean
9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c  research/packets/poisson_minimo/informe.md
~~~

Para reproducir la comprobación focalizada en la instalación compartida de Lean y Mathlib 4.36.0, se usó para cada módulo el comando equivalente al siguiente bucle serial. Los objetos preparados por integración se leen del proyecto de referencia y los nuevos se escriben fuera de las fuentes.

~~~sh
cd /workspace/Erdos688
export PATH=/workspace/scratch/lean-4.36.0-linux/bin:$PATH
export LEAN_NUM_THREADS=1
export ROOT175=/workspace/scratch/round20/ramas/ternas_lean
export OUT175=/workspace/scratch/round20/oleans175
for module in AnchorTriples AnchorTranslation AnchorTail; do
  flock /workspace/scratch/lean.lock lake env bash -c '
    export LEAN_PATH="$OUT175:$LEAN_PATH"
    lean --root="$ROOT175" -DwarningAsError=true -o "$OUT175/$1.olean" "$ROOT175/$1.lean"
  ' bash "$module" || exit 1
done
~~~

Resultado focalizado con `-DwarningAsError=true` y salida 0 para los tres módulos. La primera pasada sobre `AnchorTriples` detectó dos nombres obsoletos. Se sustituyeron por `ite_eq_left` e `ite_eq_right`, se amplió la unicidad a cualquier conjunto de al menos tres aciertos y se repitió la comprobación. Se imprimieron las dependencias de axiomas de los 27 teoremas públicos. `B_eq` y `B_add` solo usan `propext`. Los otros 25 usan `propext`, `Classical.choice` y `Quot.sound`.

| Módulo | Teoremas públicos | Importaciones directas |
|---|---:|---|
| `AnchorTriples` | 13 | `TenLocal` |
| `AnchorTranslation` | 8 | `AnchorTriples` |
| `AnchorTail` | 6 | `AnchorTriples`, `Mathlib.Data.Nat.Choose.Cast` |

Huellas SHA-256 de las fuentes y objetos comprobados localmente. Las de los objetos corresponden a esta instalación.

~~~text
8c251bd9c0da9c21b005048c28b7e62d09e34245bd01251da626e8dabb21ba89  AnchorTriples.lean
658c550103f3a9a4160f290bf7fb9e6f8b5048ce484bec0c0859231a1b9b825f  AnchorTranslation.lean
668f0bd5d2b503c8eb27ec1611863b2710e0bc928e2d671234b0d6dc75fcea49  AnchorTail.lean
cd886ed8ee56cff8c9a3db44f97c83b22bed961298602ca02211fe20db5f14d9  AnchorTriples.olean
8eb9fdd8d4ca52f1688e4967023065ed271b903bbc07a0fdb50c2f6a935fa623  AnchorTranslation.olean
968c3dc4fb504166777a51a731f490859eea148a96d639f1cb3325da49eb09fe  AnchorTail.olean
~~~

La revisión `1117dd5c6170b94d02279f4cafae68c7c179beed` de `main` (23/6/33) seguía sin cambios respecto de la base en los cuatro archivos de la ficha, los módulos Lean, el procedimiento y la configuración de Lake. En la copia asignada, Python 3.12.14 y Git 2.56.1, pasaron `git diff --check` y `python3 -B tools/check_public.py`. Para incluir los ficheros nuevos se revisó también cada uno con `git diff --no-index --check /dev/null RUTA`, sin diagnósticos de espacios y código 1 por la diferencia contra el fichero vacío.

~~~text
1675 archivos, 325 módulos, 158 lemas y objetivos, 33 investigaciones y 5 reservas. Control local OK.
~~~

## Límites y primer paso siguiente

El resultado es un recuento finito sin hipótesis de cobertura y una transferencia determinista para cada desplazamiento. La cantidad controlada crece cuadráticamente en el grado de un punto. La definición por filtro de subconjuntos de tamaño tres facilita caracterizar las ternas. No se afirma una cota sobre el tiempo de enumeración. El resultado no implica que haya tantas posiciones como ternas.

El primer paso siguiente hacia (10) es ordenar canónicamente cada terna de `sum_translations` como $p<q<r$, agrupar por $(p,q)$ y expresar la suma sobre $r$ como término principal más discrepancias centradas. Esa reindexación permitiría aplicar la cota dual (8) cuando esté formalizada. No se verificaron aquí la criba grande, los límites asintóticos ni la existencia de sistemas de ofertas que satisfagan (13). Tampoco cambia la cota general del problema 688. La revisión independiente de los tipos, la integración en Lake y la verificación global quedan para el orquestador.
