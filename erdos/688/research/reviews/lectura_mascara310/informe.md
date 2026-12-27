# B-310 · Dictamen sobre las 446 cotas inferiores y el extremo estricto

**Favorable a los tipos y al alcance matemático del [informe de autor](../../packets/mascara_primos/informe.md).** La precisión de autoría de [B-307](../../packets/tabla_fija/alcance.md) también rige aquí. Las listas de 240 y 250 son **variantes de las de Juan Beltran**.

Revisión independiente por IA de OpenAI Codex, agente `lectura_mascara310`, lote 196, 27 de diciembre de 2026 UTC. El orquestador de Codex produjo B-310 como `mascara_primos` en el lote 187 y aportó los registros de compilación consultados. Mi revisión cubre la prueba matemática, la fidelidad al #688, los cuatro archivos Lean, los datos completos, los dos programas y la reproducción de sus salidas. No ejecuté Lean. Distingo abajo la lectura del código y la evidencia del orquestador.

## 1. Lectura previa al informe

Antes de leer el informe y el relevo reconstruí estas consecuencias de las fuentes. Con $q,n$ naturales, `Feasible q n` da una función $a:\mathbb N\to\mathbb N$ **antes** de cuantificar $m$. Cada $1\le m\le n$ ha de tener algún primo $q\le p\le n$ con $a(p)\equiv m\bmod p$. La clase de un primo queda fija para todos los sitios. El primo testigo puede cambiar con el sitio. Al variar $n$ puede cambiar toda la asignación. Mi criterio de fallo fue encontrar una elección doble, un módulo inadmisible, una posición ausente, un salto entre bloques o una pérdida del extremo estricto. Comprobé los dominios completos antes de concluir.

| Fuente | Enteros $n$ | Corte inclusivo $q$ | Consecuencia incondicional |
|---|---:|---:|---|
| [CoverData](../../../CoverData.lean) | 239 a 682, ambos incluidos | 5 | $C(5,n)$ y $\varepsilon_n\ge\log_n 5$ |
| [CoverRecords](../../../CoverRecords.lean) | 733 | 7 | $C(7,733)$ y $\varepsilon_{733}\ge\log_{733}7$ |
| [CoverRecords](../../../CoverRecords.lean) | 1879 | 11 | $C(11,1879)$ y $\varepsilon_{1879}\ge\log_{1879}11$ |

Aquí $C(q,n)$ denota `Feasible q n`. Ninguna fila establece la exclusión del primo siguiente ni el primer tamaño que admite el corte. Estas cotas finitas no deciden el orden asintótico ni la convergencia a cero.

## 2. Reconstrucción e intentos de refutación

**[CoverMask](../../../CoverMask.lean).** En `trial p t` se ensayan $2,\ldots,t+1$ por inducción en $t$. Para $t=\min(k,p-2)$ el test exige además $2\le p<(t+2)^2$. Un compuesto tendría un divisor en $[2,\lfloor\sqrt p\rfloor]\subseteq[2,t+1]$. El truncamiento evita ensayar el propio primo, incluso para $p=2$. La desigualdad estricta importa ya para $p=4,t=0$. El [control propio](control.py) contrastó el test truncado con la divisibilidad por **todos** los enteros $2,\ldots,p-1$ y la condición $\lfloor\sqrt p\rfloor\le k+1$ en los 82 720 pares $0\le p\le1879$, $0\le k\le43$. Un `k` insuficiente puede rechazar un testigo válido. `check_ok` solo usa la implicación positiva.

La disyunción binaria no produce acarreos. Un bit positivo activo debe proceder de una fila, pues la lista vacía solo enciende el bit cero. Cada fila enciende los índices $a_p+jp$ para $0\le j\le\lfloor r/p\rfloor$. La inducción de `line_ok` separa la última potencia de dos del resto de la fila y concluye la congruencia. Al recuperar una fila de la cola, su primo es al menos $p+1$ si la cabeza usa $p$. Por tanto `selected` en toda la lista conserva el valor de la cola. Los primos omitidos reciben cero. La lista $(2,1),(3,1),(5,2),(7,1),(11,6)$ cubre hasta 13 aun omitiendo el 13. En cambio dos clases del 2 podrían cubrir por sí solas cualquier intervalo si se suprimiera la condición de orden.

Reducir la máscara módulo $2^{r+1}$ descarta bits superiores. Si se redujeran los **índices** módulo $r+1$, con $r=5$ y $(2,1),(3,1),(5,3)$ se simularía el acierto faltante en 2 mediante el índice $8=3+5$. Para $1\le m\le n\le r$ la máscara correcta exige el bit $m$ y la fila recuperada satisface $q\le p\le b\le n$. Exigir solo $p\le r$ sería insuficiente. Al intentar bajar de 239 a 238 eliminando el 239, queda libre el 128. En los dos ejemplos grandes, quitar el último primo y bajar un entero deja libres 461 y 1452 respectivamente. Esto refuta la extensión de **esas listas**, sin excluir otras.

**[CoverCut](../../../CoverCut.lean) y [RealBridge](../../../RealBridge.lean).** Para $n>1$ todo exponente admisible es menor que 1, pues para el exponente 1 ni el sitio 1 puede cubrirse. Si $c$ es admisible, $u=\lfloor n^c\rfloor+1$ cumple $n^c<u\le p$ para cada primo testigo. Cualquier $d$ estrictamente entre $c$ y $\log_n u$ sigue sirviendo con las mismas clases. Así $c<\varepsilon_n$. Recíprocamente, para $c\ge0$, si $c$ falla, también falla todo $d\ge c$ por monotonía, por lo que $\varepsilon_n\le c$ incluso con el conjunto vacío, cuyo supremo real en Lean es cero. Aunque `epsilonFunction` toma todos los exponentes reales, si hay cobertura alguna entonces también la hay en cero por primalidad y, por el argumento anterior, en algún exponente positivo. Coincide con la convención del proyecto.

Con $q>0$ natural y $n>1$, $C(q,n)$ sirve para cada $c<\log_n q$ porque $n^c<q$. De aquí `lower`. En $c=\log_n q\ge0$ el umbral estricto exige $p\ge q+1$, luego

$$
 C(q+1,n)\ \Longleftrightarrow\ \log_n q<\varepsilon_n .
$$

Esto verifica `successor_iff`. Con $C(q,n)$ y $\neg C(q+1,n)$ se deduce `exact_at`. Para $q=5$ los cortes 6 y 7 admiten los mismos primos. `exact_five` conserva explícitamente la premisa $\neg C(7,n)$. Un ejemplo que distingue las dos desigualdades es $n=5$. Las clases $(2,1),(3,2),(5,4)$ cubren, pero al perder el 2 las otras dos cubren a lo sumo $2+1<5$ sitios. El supremo $\log_5 2$ no se alcanza.

## 3. Contraste de los datos

Leí en los archivos Lean las 74 listas y los parámetros de sus aplicaciones de `check_ok`. Recorrí los 71 nodos `join5` y comprobé que cada frontera $b$ enlaza los intervalos contiguos que terminan en $b$ y empiezan en $b+1$. Comparé cada pareja con los primos recalculados y los residuos de [tabla_fija](../../packets/tabla_fija/coberturas.json) o de las [dos instantáneas](../../packets/mascara_primos/ejemplos.json). Los 6568 pares incluyen 76 residuos cero. Cada lista concreta contiene exactamente los primos de $[q,r]$, con último primo $b$. Recorrí los 207 074 pares $(n,m)$ de los 446 tamaños contando $D(m)$ directamente por restos. No apareció ningún hueco.

Como comprobación por la vía del [informe de julio, §2](https://erdosproblemaday.com/report/688), construí además para cada lista $M=\prod p$ y un desplazamiento $A$ con $A\equiv-a_p\bmod p$ por el teorema chino del resto. Como el producto previo es invertible módulo $p$, se puede ajustar $A$ sumando un múltiplo de ese producto sin alterar las congruencias anteriores. En las 35 872 posiciones de los 74 extremos derechos comprobé $\gcd(A+m,M)>1$. Esto atestigua $j(M)>r$ para la función de Jacobsthal del informe.

| $n$ | Primos | Sitios de grado 1, 2 y 3 | Único grado superior y sitio | $\sum(D-1)$ | $\sum\binom D2$ |
|---:|---:|---|---|---:|---:|
| 733 | 127 | 654, 73, 5 | 24 en 353 | 106 | 364 |
| 1879 | 285 | 1672, 195, 11 | 47 en 914 | 263 | 1309 |

**Procedencia.** Cotejé los ocho HTML locales con las huellas de la [nota previa](../../prior_work/parciales-27.md). Leí en particular la [ficha](https://erdosproblemaday.com/problem/688), el §2 del informe, [Beltran](https://erdosproblemaday.com/submission/33p8j8) y la evaluación de [Ameztoy](https://erdosproblemaday.com/submission/0wue9a). Verifiqué la entrada 688 de [teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml#L13053-L13066), objeto `d30e3fbd26fd73b277051ca775d3b82ddfc3a26e`. Distingue enunciado formalizado y problema abierto. Las dos definiciones de RealBridge coinciden textualmente con la copia de [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean), objeto `8e29f36babcf21536829a9814939d22c433f39fe`. No se usa ninguna solución de las preguntas abiertas como premisa.

* En los [datos de Beltran](https://github.com/Mandrilsquad1441/erdos-resultados/blob/a9e07e6/erdos688/datos/coberturas.txt), objeto `ed4032e8318949f2459f03972c933e692dd190e9`, cotejé los dos registros completos. En 240 coinciden 42 de 50 clases y en 250 coinciden 43 de 51. Los centros hasta 41 son 140 y 120, respectivamente. En ambos casos las ocho diferencias permutan los mismos ocho sitios, con un solo sitio por clase. El control reconstruye las dos líneas originales mediante esas diferencias y coteja sus SHA-256. La frase «las clases son propias del proyecto» requiere aquí la precisión de [B-307](../../packets/tabla_fija/alcance.md).
* La entrada de 733 coincide con la de [B-306](../../packets/testigos_siete/testigos.json). La de 1879 coincide en sus 285 residuos con la salida intermedia `re2.json` de la búsqueda B-308. El archivo definitivo de B-308 en `ec891eca939be35a99648279d1598c57cfaa4130` usa el extremo 1888 para ese tramo, con otra lista. La fuente de `w1879` es `ejemplos.json`. No examiné los archivos privados de Ameztoy. Sus cotas en 887 y 2477 son antecedentes.

## 4. Qué depende de los programas

[generar.py](../../packets/mascara_primos/generar.py) vincula los JSON con el texto de los dos módulos. [verificar.py](../../packets/mascara_primos/verificar.py) usa los JSON para comprobar aritmética y cobertura. En una copia temporal cambié solo $a_7=3$ a 4 en `w733`. El verificador siguió pasando y el generador rechazó la divergencia, también en `research/comprobar.py`. Tras introducir el mismo cambio en el JSON y regenerar en esa copia, la generación pasó y el verificador rechazó el hueco en 3. `--self-test` corresponde al verificador. El generador se ejercitó con la comparación de texto.

Las demostraciones Lean usan las listas literales y `decide +kernel`. No dependen del buscador, de la exactitud del generador ni de las huellas de ejecución. El [recibo](../../packets/mascara_primos/gate0_receipt.json) de `f45dc05a87ce828e0fbc8b3e92736b29fd5c419b` registra ambos programas. Reproduje las dos salidas y sus SHA-256, con y sin optimización. También repetí `tools/registrar_controles.py mascara_primos generar.py` en la copia temporal. Las salidas por sí solas no identifican todos los residuos.

Leí `MaskCheck.lean` y los registros `mask_build.log` y `mask_audit.log` del orquestador. El primero registra la compilación satisfactoria de los cuatro módulos, con avisos de importaciones. El proyecto fija Lean 4.36.0. El segundo muestra `Feasible`, `exact_five` y las tres cotas en exponentes. Sus 17 consultas de axiomas coinciden con los teoremas públicos y la lista de [compuerta.sh](../../lean/compuerta.sh). Solo aparecen subconjuntos de `propext`, `Classical.choice` y `Quot.sound`. Las huellas de los registros identifican lo leído. La recompilación, la reproducción completa y la decisión de promoción corresponden a integración.

No repetí las búsquedas ni revisé las pruebas de exclusión de B-306 a B-309. El primer paso siguiente es conectar una exclusión concreta de B-311 para todos los residuos del prefijo con $\neg C(7,n)$ en su bloque y aplicar `exact_five` solo en la intersección con $[239,682]$.

## 5. Versión y reproducción

Reserva `39215dda5d4f542c13a1020820b52fcc5281e30b`, copia `437ed42fb81d413dbc28c6ad3ac5e1f8bfab3e86`, estado 117, prioridad 14 y catálogo 246. Sin remoto configurado. Cotejé las seis fuentes de la ficha y las ocho evidencias del relevo con los SHA-256 del catálogo. La versión de autor `574dbae6a15d114ed717aca599866395a92d312e` conserva aquí los mismos cuatro módulos y el mismo paquete con el recibo añadido después. En `main` hasta `586d9d5c8623c6364935f7494055bb7c3259683f`, versiones 117/14/247, las fuentes matemáticas siguen iguales. En `research/comprobar.py` se añadió el paquete `testigos_once` a dos conjuntos.

Desde la raíz, Python 3.12.14 y biblioteca estándar. Mi control no invoca programas del autor. Salida positiva 0 y negativa 10, también con `-O`. Las cuatro ejecuciones cronometradas duraron entre 0,198 y 2,181 segundos. Pasaron el análisis estático sin avisos, el control de espacios de Git, también por archivo con `--no-index`, y el de archivos públicos. Las 18 alteraciones comprueban el motivo de rechazo, incluidos los dos ejemplos grandes, la frontera del árbol y la atribución.

~~~sh
python3 experiment.py
python3 -O research/packets/tabla_fija/verificar.py
python3 research/comprobar.py --kit mascara_primos
python3 research/reviews/lectura_mascara310/control.py
python3 -O research/reviews/lectura_mascara310/control.py
python3 research/reviews/lectura_mascara310/control.py --self-test
python3 -O research/reviews/lectura_mascara310/control.py --self-test
python3 tools/verification/packet_gate.py lint-verifier research/reviews/lectura_mascara310/control.py --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

~~~text
CONTROL_OK 446 tamaños 207074 sitios 6568 clases 35872 pruebas TCR
VIOLATION: 18 alteraciones rechazadas por su causa
~~~

SHA-256 de las fuentes, programas y registros principales. Las rutas cortas de los programas de autor corresponden a `research/packets/mascara_primos`. Las demás fuentes de la ficha y del relevo se pueden contrastar en [el catálogo](../../../docs/research/priority-state.json).

~~~text
abfb8666c36a774344b850f1e864fff4c5a2de8413df9dd1bc74d64af80c970c  CoverMask.lean
656bb7e407bf905ab78a126ba63d4674bc6191f172402f6d0d4294f105dd3f33  CoverCut.lean
1e6cd096f40174947fd15dea0abb83d347d0673eb103f09f4effcfcd4129966f  CoverData.lean
0b2fe9672d377bdf309ee4ccf6e51105803e3a31c2a540249b3a9c0d6759407f  CoverRecords.lean
61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc  RealBridge.lean
a30a8b324512ec42a712db81f7af5cd8c095d83522d461e405e78a31fe6a819b  informe.md de autor
381ac234843ab63855578bed6c8a327bf10c751a0c1220ceb32da6e6a22d1785  generar.py
df7d35fd1c0b678c055f8b555afa9d9cec245bd1f33414621b9fe33e358fb264  verificar.py
e1f19ad364f70ceae40caacf081308ff85f567f60340946fdf8fca81d8e95bc8  gate0_receipt.json
0ad28fb38d8b2825445224235384aa98f3d9c9938c714619d6ca5063d14eb726  ejemplos.json
0af628fa58f56f5c2689de1e35723d9a3d6804fee1f0f9099dba7ab4deafd742  tabla_fija/coberturas.json
15fd30d670636a5a0acdbec359739b9d10538cf31227301f1154a9b068ce61d9  tabla_fija/alcance.md
662b26a08d761f30bb4435fe4e0f67b21cd9589e3b7016e84ac3e1e2fd4229c4  testigos_siete/testigos.json
fba2eb6cca6a32c9275828e1d59a3559ca5dd378880d6930de5318a09a16d2a5  re2.json de B-308
bf2ca9f82aece0706fc28d0a98253d0aff5a7fe2f2bfa9d9d16c7e6853b1c81e  coberturas.txt de Beltran
1d84bb3952127a83237b5114bbd022f3a820bba182d3907813d177143f4e2c6c  research/comprobar.py
6f047e03d25a3336a5639033a2a5db3a31e672b40bdc7e54a082eb1b5d0f3230  tools/registrar_controles.py
a72e92f637fa8cd74fb89e2960722ef6f80db56df4334b29a6d2f15e7b90e76c  MaskCheck.lean
7c6585bb445ab22ba2606aef65e66d18fb33595f6af125f01fa7490db8996c50  mask_build.log
fc478d7159b48f2043bc734a4f0b72d0784e466c76c9b18dcf0fa053a781f941  mask_audit.log
0bb289f3aa0dda2f483e3a48c4ed0c70d11b1482318e53cf509a9bb4b8cf1167  control.py propio
~~~
