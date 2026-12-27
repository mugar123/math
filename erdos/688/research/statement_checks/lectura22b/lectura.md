# Lectura independiente — B‑177, versión `c649604…`, revisiones 23/6/39

## 1. Objetos y notación

Escribo $W(S)=\sum_{p\in S}p^{-1}$ (`Sync.weight`), $\Delta(S)=\sum_{p\in S}p^{-2}$ (`Sync.diag`), $d_a(x)=\#\{p\in P: a_p\equiv x \pmod p\}$ (`degree`), e $I_a(x)$ el conjunto correspondiente (`incident`). Nótese que $a:\mathbb N\to\mathbb N$ es **arbitraria** (no se exige $a_p<p$) y que `IsPrime` es una definición local, distinta de `Nat.Prime`.

`Admissible n p` dice: $p$ primo (local), $p\le n$ y $n^9<p^{25}$, es decir $p>n^{9/25}$. El exponente está elegido para que el producto de tres primos admisibles supere $n^{27/25}>n$: esto es exactamente lo que hace plausible `position_unique` (tres congruencias simultáneas con módulos coprimos obligan $x\equiv y$ módulo un número $>n$, y $|x-y|\le n$).

`B d = C(d,2)-(d-1)` con resta truncada; para $d\ge 1$ es $(d-1)(d-2)/2=C(d-1,2)$, y $B\,0=0$. `triples S` son los 3‑subconjuntos de $S$ que contienen el mínimo de $S$; por eso $\#\,\mathrm{triples}(S)=B(|S|)$. `edges L P a` es la unión sobre $x\in[1,L]$ de esos triples, y `position_unique` da la disyunción de la unión, de donde `edges_card`: $\#E_L=\sum_{x\le L}B(d_a(x))$ cuando $L\le n$. `edges_cut` es la descomposición prefijo/cola.

`lost n P a` $=\sum_{x=1}^{n}(d_a(x)-1)_+$ (resta truncada; el índice `(List.range' 1 n).toFinset` es $\{1,\dots,n\}$). Como $C(d,2)-B(d)=(d-1)_+$, `edges_add_lost` es una identidad término a término.

## 2. Bloques y su contenido

**Estimaciones de cribado elemental.** `degree_round` y `pairs_round` son el recuento habitual de progresiones aritméticas: $\sum_{x\le L}d_a(x)=L\,W\pm |P|$ y $2\sum_{x\le L}C(d_a(x),2)=L(W^2-\Delta)\pm|P|^2$ (CRT para pares de primos distintos). De ahí `edges_round`, `pairs_tail` y `edges_trim`, que acotan la pérdida al pasar de $[1,n]$ a $[1,n-H]$ por $HW^2/2+|P|^2$. Estas usan `p.Prime`, no `Admissible`.

**Traslaciones.** `translate` desplaza los residuos en $h$; `accepted` filtra los $p$ cuyo residuo desplazado cae en el "menú" $M_p$; `success` es su indicador. `translation` dice que las aristas de $E_{n-H}$ contenidas en $A$ se inyectan, vía $x\mapsto x+h$, en lo contado por $\sum_{x\le n}B(d)$ del sistema trasladado y restringido a $A$. `menu_translation` es el caso $A=\mathrm{accepted}$ (el producto de indicadores es el indicador de $T\subseteq A$) y `sum_translations` suma en $h<H$.

**Cauchy–Schwarz geométrico.** `order_edges` da una presentación ordenada e inyectiva de cada arista como triple de primos distintos; `square_budget` convierte una cota $\sum_r\delta(p,q,r)^2\le V$ en $\sum_{T}\mathrm{cost}(T)\le\sqrt{\#E\cdot|P|^2V}$.

**Núcleo analítico.** `QuadraticBound H P g D` es una desigualdad de tipo gran criba: la matriz $(g_{h,p})$ tiene norma de operador al cuadrado $\le D$; `dual` es su transpuesta. Con $g=$ `centered` $=\mathbf 1_{\text{aceptado}}-\theta_p$, `mass_square` (tomando $c_p=p^{-1}$ y `flag_sum`) da $\sum_{h<H}(W(\mathrm{acc}_h)-\mathrm{target})^2\le D\Delta(P)$. `err_eq` descompone $\mathrm{tally}\{p,q,r\}=\mathrm{err}+\mathrm{pairTotal}(p,q)\,\theta_r$; con `paired_sq` y `dual` se obtiene $V=D\cdot U$, y `square_budget` cierra `total_retained`:
$$\#E_{n-H}\cdot(Lb_0)\;\le\;\sum_{h<H}\mathrm{retained}_h+\sqrt{\#E_{n-H}\,|P|^2DU}.$$

**Selección.** `retained_le` acota $\mathrm{retained}_h\le \tfrac n2W(\mathrm{acc}_h)^2+|P|^2$; `oversized` es un lema real elemental ($t\le s(1-1/c)\Rightarrow s^2\le c^2(s-t)^2$); juntos con `mass_square` dan `capped_total`. `select_shift` es la contraposición: si el margen se cumple, existe $h<H$ con $W(\mathrm{acc}_h)\le m$ **y** $\mathrm{retained}_h>K$.

**Instanciación finita.** `pair_round` (vía `two_classes`, CRT en dos módulos) da $\mathrm{pairTotal}=H\,\rho_p\rho_q\pm|M_p||M_q|$, de donde `finite_pair` con $L=Hb_0^2-Z^2$, $U=Hb_1^2+Z^2$. `finite_edges` encaja $\#E_{n-H}$ entre `lowerCount` y `upperCount`. `Margin` sustituye $\#E$ por estas cotas con la monotonía correcta (requiere $Lb_0\ge0$, de ahí `hL`).

## 3. Resultado al enlazar

El encadenamiento ya está cerrado y produce exactamente `finite_shift`: **bajo** (i) $P$ formado por primos admisibles para $n$, (ii) menús $M_p\subseteq[0,p)$ con densidad en $[b_0,b_1]$ y $|M_p|\le Z$, (iii) $\mathrm{lost}\le W$, (iv) $Z^2\le Hb_0^2$, (v) la cota cuadrática $D$ para los indicadores centrados en $\theta=\rho$, (vi) la condición de hueco con $c\ge1$ y (vii) `Margin`, **existe** $h<H$ y $A\subseteq P$ con $W(A)\le m$, $A\subseteq\mathrm{accepted}$ y $\sum_{x\le n}B(d_{\tau_h a}(x))>K$. Es un enunciado **condicional y puramente combinatorio**; cuantificadores: $\exists h$, $\exists A$, tras $\forall$ sobre todos los parámetros reales.

## 4. Qué queda fuera

Ninguna de las hipótesis (v)–(vii) se demuestra aquí: la gran criba $D$, el control de `lost`, la existencia de menús con densidades prescritas y, sobre todo, la satisfacibilidad de `Margin`, son datos. Tampoco hay nada que garantice $P\neq\emptyset$ ni que exista alguna elección de $(n,H,P,M,a)$ con las hipótesis simultáneamente ciertas: el teorema podría ser vacuo. No hay interpretación aritmética de la conclusión ni conexión con enunciado externo alguno, y `Blueprint` sólo aporta `IsPrime`.

## 5. Dudas para la revisión de pruebas

1. **Puente `IsPrime` ↔ `Nat.Prime`**: `finite_shift` supone `Admissible` pero invoca lemas con `p.Prime`; el lema de `PrimeBridge` no se muestra. Verificarlo.
2. **`position_unique` en casos degenerados** ($n\le1$, $P$ pequeño) y que $|T|\ge3$ dé tres primos *distintos*.
3. **`translation`**: $A$ es arbitraria, no $\subseteq P$. La inyección sólo funciona si el mínimo de $I_a(x)$ pertenece a $T\subseteq A$ y el conteo se hace contra $C(d'-1,2)\le B(d)$; conviene comprobar ese paso y los extremos $x+h\in[1,n]$. También la discrepancia `h ≤ H` vs `h < H`.
4. **`square_budget`**: signo de `cost` fuera de triples distintos y consistencia del par $(p,q)$ elegido por `order_edges`; papel asimétrico de $r$ en `total_retained`.
5. **`capped_total`**: caso $c=1$ (fuerza `target` $\le0$) y uso de `oversized` con $s=W(\mathrm{acc}_h)\ge0$.
6. **`origin`/`origin_iff`**: aquí `a : ℕ` es escalar, mientras `individual` usa `a : ℕ → ℕ`; `origin` no es consumida por ninguna firma mostrada.
7. **Restas truncadas** ($n-H$, `B`, `lost`) y ausencia de $H\le n$: comprobar que las cotas no se vuelven triviales o falsas cuando $H>n$.
