# Revisión independiente de D. Repetición en potencias de cinco

**B-379, 28 de diciembre de 2026. Codex, par A.** Dictamen favorable a la implicación condicional de (B) a (L) y de (L) a (D6). La estimación (B) permanece abierta. He revisado de forma independiente el cambio de longitudes propuesto por D. Soy autor de la nota A en que se apoyan (D1) y (D4). Esas dos entradas se reconstruyen aquí y requieren asimismo la lectura independiente de A a cargo de otro par.

## Versiones leídas

Base `3942057e286418fa33e8a103fe26bdd4561d9850`, estado 179, prioridad 16 y catálogo 368. La revisión de sesión `0d26ba1b93d78bc366e59849f1e552ef3e2fff73` registra 179, 16 y 369. Las doce fuentes comunes de `fuentes.sha256` coinciden en ambas. La copia de lectura de los dos ficheros principales se conserva en `lectura_d`. Las huellas se calcularon sobre los archivos locales.

| Fuente | SHA-256 |
|---|---|
| `d/informe.md` | `e1e412fb6357d9a83583c7448d4a6bb4153613a64af1f76cab9c9acee82764af` |
| `d/ContactTest.lean`, primera versión | `573d508c6df4570abbf06ecc183809effdb2dcf283b0bd103b1a6cbb71e83e13` |
| `d/ContactTest.lean`, ampliación con dos declaraciones | `0f81ea087d9ff2c99605d9f4c77dc9164d99ca3fec3bfb3eb8dc705202ef0b7c` |
| `d/lean.md` | `5307339a1f62ecf245d207afaebb735f7eba6e6275b66f064f77342071b38cf1` |
| `d/verificar_lean.py` | `f209f929af228f32f988727f992bc23eeb55e98bfee2e2954029d6b559c56c2b` |
| `d/lean.log` | `52a5bb9605fcb37fdb6b05b9aa8db4125b80a50f43c68d5b5a320701c7d9f317` |
| `d/control.py` | `15ccbd55bd705614275623178dea170d801039cbedaee50fe3d2057b2684c255` |
| `a/control_d.py` | `add1a165eef3b99b35f72a6fc615751f34d658d79dd6d484d9b160ce178552b6` |
| `a/informe.md` | `133db4ab362ccd107da9610a78f22b3aaba87895a584c0ca48e2b1673f5dc0e2` |
| `docs/estrategia-2026-12-28/ensayo.md` | `539a7ec9e39bc5caaa538c154c5d2ffc973bb65ab020f18d642cd8fc3f281715` |

## 1. De (B) al umbral local

La hipótesis secuencial debe usar los mismos $K,\theta_0$ para toda elección y admitir subsucesiones arbitrarias $j_i\to\infty$ con $n_i=5^{j_i}$. Precisamente esos son los cuantificadores de D. El máximo en $b$ se toma después de sumar sobre $p$. Una cota superior para ese máximo acota la puntuación del vector real que se ve en una ventana tras el traslado.

En (D1) he comprobado el error de una visita por pareja al contar los enteros de una progresión y el de otra al formar los enlaces consecutivos. El fragmento final tiene longitud menor que $\lfloor n^{.863}\rfloor$. La carga de los tramos malos es a lo sumo dos enlaces por visita y cuatro visitas por falta de marca. En tramos buenos, cada enlace con falta de marca tiene coste $\le2$ al restarlo de uno, porque $g\in[-1,1]$ eventualmente. Esto se deduce del primer momento de las parejas $p,q$ en cada tramo con $p\,\#T(n)/\lfloor n^{.863}\rfloor=O(n^{-.001})$. Una falta en tramo bueno afecta como máximo a dos enlaces. Al separar las dos clases de faltas basta el factor ocho, sin sumarlas dos veces.

El teorema de los números primos da $M_n\log n/n\to a\log 2/t$ y el error de (D1) es $o(n/\log n)$. Si el paso a $\tau$ fallara, las elecciones sucesivas con $W_0\le n/i$ y déficit menor que $\theta_0 M_n/2$ violarían (B). Este argumento también cubre una eventual ausencia de elecciones a pérdida pequeña. Bajo ese umbral, (D1) exige en el límite inferior $F_n\log n/n\ge\theta_0 a\log2/(16t)$, de modo que usar 32 en el denominador de $c_0$ deja margen para las longitudes finitas suficientemente grandes.

## 2. Inclusiones, intervalos y sumas

Para (D2) comprobé con racionales el límite inferior $.368\beta_-=.3679264>1/e$ usando $e>\sum_{k=0}^8 1/k!$. Los exponentes mínimo y máximo de $n_j^t$ sobre la escala $N$ quedan entre $.4974005$ y $.49745025$. La separación positiva hasta $.499$ absorbe el factor 2 para todo $N$ suficientemente grande. Todos los primos del bloque de $r$ quedan en $Q$, y $5^{199}>2^{400}$ evita intersecciones entre bloques sucesivos. La anchura de la familia intermedia común es $0.4929014-0.490>0$. No se necesita un primo en un extremo. El corte inferior sigue siendo estricto en todas las inclusiones.

En (D3) se usan simultáneamente tres hechos.

1. Toda ventana completa, trasladada por $-h$ en todos los residuos, satisface (L) cuando su pérdida inicial está dentro del umbral. El umbral es común y el menor $j$ admisible tiende a infinito. Por cada $j$, cada posición pertenece a lo sumo a una ventana completa. La pérdida de sus dos familias iniciales se paga como máximo una vez en $W$. De ahí la cota $W/\tau$ a la longitud mala, válida también si $\tau$ es muy pequeña.
2. En la cuenta local $D_{T(n_j)}\le K$ implica $D_{T_*}\le K$. Para este paso se necesita la familia pequeña, aunque para el presupuesto de pérdida se haya usado la grande. Se conserva el mismo $p$ al ampliar a $P^+$. El peso es el de la terna $(p,r,y)$, con $y=h+x$.
3. En dos registros con la misma terna global, $r$ identifica $j$. Para ese $j$ el valor de $y$ identifica ventana y origen local. Así se suman visitas de distintas escalas sin multiplicar indebidamente el mismo registro. Las posiciones solas no bastan.

Hay $\#J_N=(\beta_+-\beta_-)\log N/\log5+O(1)$. Para cada ventana buena, sustituir $\log n_j$ por $\log N$ solo rebaja la garantía. Sumando y usando la pérdida en cada partición se obtiene (D3) incluso cuando su lado derecho es negativo.

## 3. De la cuenta global al exponente

En (D4), $S_*=P^+\cup Q$ y $T_*$ son subconjuntos de $\mathcal A$. Su masa es positiva para $N$ suficientemente grande. Aplicando `finite_sync` al conjunto de primos $\mathcal A$, con $\mu_N=s_{S_*}/s_{T_*}$ y tras dividir por $s_{T_*}^2$, se acota la suma de cuadrados de las diferencias entre los excesos de $S_*$ y $\mu_N$ veces los de $T_*$. Cuesta $m_N^2+2\mu_N W$. Para $u=D_{P^+}, v=D_Q$, $g=(u+v-1)_+$, $f=(D_{T_*}-1)_+$, en una posición sin marca se tiene

$$
 4uv\le g^2+3g\le (g-\mu_N f)^2+[3+2\mu_N(K-1)]g.
$$

Para la primera desigualdad, si $u+v\le1$ se anula el producto. Si $g\ge1$, se usa $4uv\le(g+1)^2\le g^2+3g$. La segunda usa $f\le K-1$. Sumar y aplicar $\sum g\le W$ da exactamente (D4). Es una sola estimación en el intervalo grande. El factor $\mu_N$ es acotado y la mayor potencia en las etiquetas es $.499$, por lo que $m_N^2/N=O(N^{-.002})$.

Al multiplicar (D3) por cuatro y sustituir (D4), el término de las ventanas malas se traslada con signo positivo al coeficiente de $W/N$. Su límite es $4b/\tau$. El denominador de (D5) supera cero y el resto $N^{\beta_+-1}$ se anula. Los errores dependen de $N$, de las franjas y de los parámetros de (L), sin dependencia de los residuos. En (D6), para cada $u$ del intervalo abierto indicado se tiene $\mathcal A\subset (N^u,N]$ y $-\log u<1+\eta$. La capacidad limita estrictamente la suma disponible y excluye la cobertura. Usar `sup_le_of_no_cover` de `RealBridge.lean` en su dominio o directamente la monotonía de las clases y después hacer descender $u$ da la cota del límite superior. No hace falta que el supremo se alcance.

## 4. Alcance de las firmas de Lean

He leído los dos ficheros `ContactTest.lean` y el desarrollo de `OverlapSync.lean` y sus lemas de producto. La ampliación de `ContactTest.lean` conserva las ocho primeras demostraciones y añade `sum_unmarked`, `lift_bound` y sus consultas de axiomas. El cotejo de tipos y fórmulas tiene el alcance siguiente.

| Declaración | Lo que se verifica en la firma y sus premisas |
|---|---|
| `point` | Desigualdad puntual para grados naturales, $K\ge1$ y $\mu\ge0$. Las restas de una unidad ocurren antes de convertir a reales. |
| `square_sum` | Reescalado de `finite_sync`. Usa $\mathrm{weight}(S)=\mu\,\mathrm{weight}(T)$ y positividad de la segunda masa. |
| `unmarked_bound` | (D4) con universo de primos $A$, $P\cup B\subseteq A$, $T\subseteq A$, $P$ y $B$ disjuntos, $K\ge1$ y las condiciones de masa. En la aplicación $P=P^+$, $B=Q$, $T=T_*$ y $A=\mathcal A$. |
| `signed_loss` | Comparación de déficits cuando se dan las dos cotas entre $U-C$ y el número de enlaces sin dos marcas. El parámetro $N$ de esta firma es una cantidad de enlaces. La cota $N\le M$ debe justificarse con las cadenas. Para aprovechar el extremo inferior interesa $\rho<1$. |
| `center_bound` | Acota el signo en un punto sin marca bajo $0\le h<1$ y $h(1+\rho)\le\rho$. La mayoración de la densidad local es externa a esta firma. |
| `jump_identity` | Descompone dos veces la pérdida en el dominio del sucesor en dos términos de cuadrados individuales y la diferencia cuadrática. Es una identidad algebraica. |
| `link_point` y `chain_bound` | Comparan la pérdida de enlaces con la pérdida en vértices para un sucesor inyectivo en su dominio, imagen dentro del conjunto y valores en $[-\rho,1]$, $0\le\rho\le1$ en la cadena. El término por dominio incompleto figura en la cota superior. La aplicación a tramos malos sigue necesitando el recuento de visitas. |
| `sum_unmarked` | Suma las cuentas en **el mismo** $[1,N]$ y con un único vector de residuos. Se requiere $P'_j\subseteq P$, $B'_j\subseteq B$, $T\subseteq T'_j$ y disjunción por parejas de los $B'_j$. Estas son precisamente las inclusiones de (D2) en el sentido correcto. |
| `lift_bound` | Combina la minoración `localBound` en $[1,N]$ con la desigualdad anterior y la cota superior global. Se toma $c=c_0/\log N$, $m=N-N^{\beta_+}$ y $d=1/\tau$. El lado derecho incorpora $4\#J_N\,c\,d\,W$. |

En particular `localBound` exige la minoración por cada escala con sus ventanas ya sumadas. El paso de (L) a esa premisa es la parte escrita que usa traslaciones y costes de ventanas. Las firmas no construyen las franjas, no prueban (B) ni (L) y no ejecutan el paso asintótico a (D6).

## 5. Comprobaciones y límites

Leí y reproduje `d/control.py` sobre la copia conservada, con y sin la opción `-O` de Python 3.12.14. El resultado fue `CONTROL_OK escalas 220 cadenas 5120 saldos 384` con código cero. El ensayo negativo `--self-test` cambia la base 5 por 4 y da `VIOLATION bloques consecutivos solapados` con código 10. Ambas modalidades fueron idénticas byte a byte.

Mi programa `a/control_d.py` se escribió antes de leer el programa de D. Comprueba los exponentes por aritmética exacta, un ejemplo de traslado de clases, el presupuesto de pérdida por partición y la inyección de ternas. Para la parte combinatoria pequeña usa $N=1703$, longitudes $25,125,625$ y familias de primos construidas con las inclusiones precisas de (D2). Conserva la estructura de ventanas y etiquetas. Los primos del ejemplo no corresponden a los exponentes asintóticos. Se revisan incluso las ternas de las ventanas malas, sin presuponer (L).

Las 83 ventanas completas aportan 92 registros distintos entre 170 ternas de la cuenta global. En tres se perdería el registro por usar la familia intermedia grande para decidir la marca. En 77 el residuo local de $r$ cambia al regresar al sitio global. El modo normal dio `CONTROL_OK 83 92 170 3 77`, código cero. La mutación `--self-test` reutiliza el mismo $r$ en dos escalas y da `VIOLATION se repite la terna`, código 10. Se obtuvieron las mismas salidas con `-O`.

Reproduje el bloque de `d/lean.md` mediante `d/verificar_lean.py` sobre una copia de lectura, desde la raíz del proyecto. El primer intento no encontró `lake`. Repetí con `/workspace/scratch/lean-4.36.0-linux/bin` al comienzo de `PATH` y `LEAN_NUM_THREADS=1`. El bloque coincide byte a byte con la segunda versión de `ContactTest.lean`. Se elaboró ese único módulo en directorio temporal con advertencias tratadas como errores. El verificador `leanchecker` reprodujo el módulo y `GateAudit.lean` identificó los diez teoremas, con axiomas `Classical.choice`, `Quot.sound` y `propext` en cada uno. El registro propio `lectura_d/nucleo.log` coincide byte a byte con `d/lean.log`. Se usaron las dependencias ya compiladas. La correspondencia con los recuentos se revisó a mano en el apartado 4.

**Veredicto.** No encontré objeción al enlace ni a la aritmética (D1)–(D6). El paso supera el obstáculo de sumar un único bloque a longitud fija al usar ventanas de muchas longitudes. La conclusión obtenida es directamente (D6). Las familias $P^+,\mathcal T,T_*$ tienen cortes diferentes de los de (A), que sigue abierta. La mejora en (D6) sigue condicionada a que una proporción fija de visitas quede sin marca en cada longitud $5^j$ suficientemente grande, bajo las hipótesis de (L). Falta demostrar esa pérdida. Ni la reproducción de Lean ni los ejemplos finitos la establecen.
