# Informe de lectura independiente — B-175, versión 284335a0, revisiones 23/6/36
Huella del fragmento: `0ffca20a…40ee`. Solo dispongo de las definiciones y firmas listadas; no hay pruebas, ni informe de autor, ni el contenido de `PrimeBridge` más allá de `Admissible`.

## 1. Objetos

**Primalidad y ventana.** `IsPrime p` es la definición artesanal usual (`2 ≤ p` y todo divisor es `1` o `p`), equivalente a `Nat.Prime` pero *sintácticamente distinta*. `Admissible n p` pide `IsPrime p ∧ n^9 < p^25 ∧ p ≤ n`, es decir, los primos de la ventana $n^{9/25} < p \le n$ (desigualdad estricta por abajo, no estricta por arriba). Para $n \le 1$ no hay primos admisibles, luego todo enunciado con `hP : ∀ p ∈ P, Admissible n p` es vacuo allí salvo por $P = \varnothing$.

**Incidencia.** Fijada $a:\mathbb N\to\mathbb N$, `incident S a m = {p ∈ S : a p ≡ m (mod p)}` y `degree` es su cardinal. Nada exige primalidad en la definición (con $p=0$ la condición degenera a $a\,p = m$).

**Pesos.** `weight S` $=\sum_{p\in S}1/p$, `diag S` $=\sum 1/p^2$, ambos reales.

**Pérdida.** `lost n P a` $=\sum_{m=1}^{n}(\deg(m)\dot- 1)$ sobre `(List.range' 1 n).toFinset`, que es exactamente $\{1,\dots,n\}$ (sin duplicados). La resta es truncada en $\mathbb N$: los $m$ con $\deg=0$ aportan $0$, no $-1$. Así `lost` $=\sum_{\deg\ge1}(\deg-1)$: exceso de cobertura, no defecto.

**Tripletas ancladas.** `triples S` son los subconjuntos de $S$ de cardinal 3 que contienen un elemento $\le$ todos los de $S$, o sea el mínimo de $S$. Su número es $\binom{|S|-1}{2}$, y `B d = C(d,2) ∸ (d-1)` coincide con $\binom{d-1}{2}$ para todo $d\ge 0$ gracias a la resta truncada (`B 0 = B 1 = B 2 = 0`). `edges L P a` es la unión sobre $x\in[1,L]$ de `triples (incident P a x)`; al ser `biUnion`, una tripleta repetida se cuenta **una vez**.

## 2. Lectura de las firmas

`position_unique`: si $T$ tiene $\ge 3$ primos admisibles y es simultáneamente incidente en $x$ e $y$, con $x,y\le n$, entonces $x=y$. El mecanismo es CRT: tres primos distintos de la ventana dan producto $>n$ (de $(pqr)^{25}>n^{27}\ge n^{25}$), y $|x-y|\le n$. Obsérvese que admite $x=0$ y no exige $T.card = 3$.

`edges_card`: para $L\le n$, $|{\rm edges}\,L| = \sum_{x=1}^{L} B(\deg x)$; es `position_unique` convertida en disyunción de la unión.

`edges_add_lost`: $|{\rm edges}\,n| + {\rm lost} = \sum_{x=1}^n \binom{\deg x}{2}$, identidad en $\mathbb N$ compatible con las dos restas truncadas.

`degree_round` y `pairs_round` son los momentos primero y segundo, con hipótesis `p.Prime` (¡no `Admissible`!): error $\le |P|$ por un $\pm1$ en cada $\lfloor L/p\rfloor$, y error $\le |P|^2$ por un $\pm 1$ en cada par ordenado distinto, siendo $\sum_{p\ne q}1/(pq) = w^2-{\rm diag}$. `edges_round` es su composición con `edges_add_lost` en $L=n$. `pairs_tail` se obtiene restando dos instancias de `pairs_round` ($[1,n]$ menos $[1,n-H]$), descartando $-{\rm diag}$ y sumando errores; `edges_trim` acota la cola de aristas por la de pares vía $B(d)\le\binom d2$.

`translate a h p = (a p + h) % p` desplaza el sistema de residuos; `accepted` filtra los $p$ cuyo residuo trasladado cae en el "menú" $M\,p$; `success` es su indicador. `translation` dice: las tripletas de `edges (n-H) P a` contenidas en un $A$ **arbitrario** (sin hipótesis `A ⊆ P` ni primalidad) son a lo sumo $\sum_{x=1}^{n} B(\deg_A(\text{translate }a\,h)\,x)$. La lectura que la hace creíble: ${\rm incident}\,A\,(\text{translate }a\,h)\,(x+h) = {\rm incident}\,A\,a\,x$, la asignación $T\mapsto x+h$ es inyectiva en $x$ tras fijar $h$, y $B(d)=\binom{d-1}{2}$ acota el número de 3-subconjuntos que pasan por **un elemento fijo** (el ancla original), aunque ese elemento ya no sea el mínimo dentro de $A$. `menu_translation` es `translation` con $A={\rm accepted}$ (el producto de indicadores vale 1 exactamente cuando $T\subseteq{\rm accepted}$, pues $T\subseteq P$), y `sum_translations` es Fubini sobre $h<H$.

## 3. Qué sale al enlazarlas

Con $P$ admisible y $w=$`weight P`, $\delta=$`diag P`, obtengo la cadena
$$\sum_{h<H}\sum_{x=1}^{n} B\big(\deg_{{\rm accepted}(h)}(\text{tr }a\,h)\,x\big)\;\ge\;\sum_{T\in{\rm edges}(n-H)}\#\{h<H: T\subseteq{\rm accepted}(h)\},$$
con la cota inferior
$$|{\rm edges}(n-H)|\;\ge\;\tfrac{n(w^2-\delta)}{2}-{\rm lost}-\tfrac{H w^2}{2}-\tfrac32|P|^2 .$$
Es decir: un balance entre masa de tripletas ancladas y éxitos por traslación, con errores $O(|P|^2)$ y penalización `lost`.

## 4. Qué queda fuera

No hay cota **inferior** de los éxitos ni promedio sobre $a$ o $M$; nada sobre existencia de un $h$ bueno; ninguna cota de `lost`, $|P|$ o $w$; ninguna elección de $H$; la ventana $n^9<p^{25}$ solo se usa (visiblemente) en `position_unique`.

## 5. Dudas que comprobaría en las pruebas

1. El puente `IsPrime → Nat.Prime`: `degree_round`, `pairs_round` y `pairs_tail` piden `p.Prime`, el resto `Admissible`; sin ese lema no componen.
2. Casos degenerados $H\ge n$ y $H=0$ en `pairs_tail`, `edges_trim`, `translation` (resta truncada $n-H$; `Icc 1 0 = ∅`).
3. El desajuste `h ≤ H` (en `translation`) frente a `h < H` (en `menu_translation`): con $h=H$ y $x=n-H$ se alcanza el extremo $x+h=n$.
4. Si `translation` realmente prescinde de `A ⊆ P`, o si el ancla usada es el mínimo de `incident A` (entonces la firma sería más débil de lo que parece o requeriría hipótesis).
5. Aritmética de `∸` en `B`, `lost` y `edges_add_lost`, y los castings $\mathbb N\to\mathbb R$ en `edges_round`.
6. Nitidez de los errores $|P|$ y $|P|^2$ (¿se usa $|P|(|P|-1)$ y se relaja?) y la aplicación de CRT para $p\ne q$.
