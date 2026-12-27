# Informe de revisión B-154: lectura independiente (fase 1)

Versión 21dbfbf6a8d5872763d126de9721789be8913cc4, revisiones 8/3/14. Solo he leído los enunciados. No he ejecutado ni compilado nada.

## 1. Significado de las definiciones

Escribo $\theta = 9/25$ y $[1,n]=\{1,\dots,n\}$. Esto coincide con `List.range' 1 n` y con `interval n`.

- **`testPrime p`** comprueba que $2\le p$ y que ningún $j\in[2,p-1]$ divide a $p$. Matemáticamente equivale a `IsPrime p`, pero **ningún enunciado mostrado lo afirma**.
- **`Admissible n p`** significa: $p$ primo, $n^9<p^{25}$ (es decir, $p>n^\theta$ estricto) y $p\le n$. **`primes n`** es la lista de esos primos, definida con `testPrime`.
- **`Covers n a`**: para todo $m\in[1,n]$ existe un $p$ admisible con $a(p)\equiv m \pmod p$.
- **`total`** y **`degree`** cuentan cuántos primos de la familia "alcanzan" a $m$. **`holes n a`** lista los $m\in[1,n]$ con `total = 0`.
- **`capacity n`** vale $\sum_{p} \lceil n/p\rceil$ sobre los primos admisibles. Es el máximo de elementos de $[1,n]$ en una clase de cada uno.
- **`lost`** y **`redundancy`** valen $\sum_m (\deg(m)\dot-1)$. La resta es truncada, así que un $m$ con grado 0 aporta 0, no $-1$.
- **`low`** vale $\sum_{x\in[1,n]} d_A(x)\,d_B(x)\cdot[d_A(x)+d_B(x)\le 4]$. Los $x$ con grado conjunto $>4$ no cuentan.
- **`band n u v`** son los primos $p$ con $n^u<p\le n^v$. Con $u,v:\mathbb R$, $\lfloor\cdot\rfloor_+<p \iff n^u<p$ y $p\le\lfloor n^v\rfloor_+\iff p\le n^v$. Los literales `9/25`, `42/100` se elaboran en ℝ, así que no hay división natural.
  - **`left`**: primos en $(n^{0.36},n^{0.42}]$.
  - **`right`**: primos en $(n^{0.42},n^{0.57}]$.
  - Los primos de $(n^{0.57},n]$ quedan fuera de ambas.
- **`Erdos688Prop n ε`**: existe $a$ tal que todo $m\in[1,n]$ tiene un primo $p$ (`Nat.Prime`) con $n^\varepsilon<p\le n$ (potencia real) y $a(p)\equiv m \pmod p$.
- **`epsilonFunction n`** es $\sup\{\varepsilon : \text{Erdos688Prop } n\,\varepsilon\}$ en ℝ.

## 2. Valores basura y extremos

- Por convención de `sSup` en ℝ, un conjunto vacío o no acotado da **0**.
  - Para $n=0$ la propiedad es vacuamente cierta para todo $\varepsilon$, y el valor es 0.
  - Para $n=1$ y $n=2$ no hay recubrimiento posible, y el valor es 0.
- Para $n\ge2$ el conjunto es cerrado hacia abajo y está acotado por 1. Si no es vacío, contiene a 0. Por tanto $\text{epsilonFunction}\in[0,1]$ y el `limsup` en ℝ no cae en valores basura por falta de acotación.
- **Riesgo de malinterpretación:** las cotas superiores ($\le 9/25$) son compatibles con el valor basura 0. No distinguen "no hay recubrimiento para ningún $\varepsilon$" de "el supremo es pequeño". Ningún enunciado da una cota inferior.

## 3. Resultados enunciados como teoremas (sin hipótesis abiertas)

Suponiendo que las pruebas existen y compilan, cosa que no he verificado:

1. **`point`**: desigualdad aritmética para $j,k\in\mathbb N$.
2. **`low_le_lost`**: si $A,B$ son disjuntos, $3\,\text{low}\le 4\,\text{lost}(A\cup B)$.
3. **`lost_le_total`**: la conclusión usa **`Rows.redundancy`**. Ese símbolo no está entre las definiciones dadas. No puedo afirmar que coincida con `redundancy`, así que el enunciado queda **indeterminado** con el material disponible.
4. **`low_le_budget`**: $3\,\text{low}+4n\le 4(\text{capacity}+|\text{holes}|)$, para todo $a$.
5. **`eventual_cover_bound`**: para $n$ suficientemente grande (umbral no explícito), si $a$ recubre y $A\cup B\subseteq$ `primes n` con $A,B$ disjuntos, entonces $\text{low}\le \frac{86604992}{3\cdot10^9}n\approx 0.028868\,n$.
6. **`eventual_holes`**: para $n$ grande y todo $a$, si $\text{low}\ge 0.029\,n$ entonces $|\text{holes}|\ge 9.8752\cdot10^{-5}\,n$. No supone `Covers`.
7. **`split_disjoint`** (para todo $n$) y **`split_subset`** (para $n>1$).

## 4. Resultados condicionales

`eventual_sup_of_low`, `limsup_of_low` y `limsup_of_split` dependen de una hipótesis $h$ que **no se demuestra en ningún enunciado mostrado**. Por tanto **no se concluye incondicionalmente nada sobre `epsilonFunction`**.

Observación central: como $0.028868 < 0.029$, `eventual_cover_bound` contradice directamente la conclusión de $h$ para cualquier $a$ que recubra. Así, eventualmente:

$$h \iff \text{para } n \text{ grande no existe } a \text{ con } \texttt{Covers } n\,a.$$

La hipótesis $h$ es, módulo un teorema ya enunciado, equivalente a la afirmación principal. No es un lema auxiliar débil. Además, `eventual_holes` no es necesario para esta implicación.

Por otro lado, el $h$ de `limsup_of_split` es el caso particular $A=$`left`, $B=$`right`. Por los puntos 7, ese caso implica el $h$ general, de modo que `limsup_of_split` se sigue de `limsup_of_low`. Su hipótesis es más concreta, pero sigue abierta.

## 5. Puntos de fácil malinterpretación

- **Tres nociones de primo.** `Covers` usa `IsPrime`, `primes` y `holes` usan `testPrime`, y `Erdos688Prop` usa `Nat.Prime`. Las equivalencias necesarias (por ejemplo, `Covers` ⇒ `holes = []`, o `Covers n a` ⇔ testigo de `Erdos688Prop n θ`) son matemáticamente ciertas, pero no figuran como enunciados.
- **Estrictez del extremo inferior.** En `Covers` el extremo inferior es estricto ($p>n^\theta$) y coincide con el de `Erdos688Prop`. Para pasar de "no hay recubrimiento" a $\text{epsilonFunction}\le\theta$ basta que todo testigo para $\varepsilon\ge\theta$ sea un recubrimiento, lo cual es cierto por monotonía.
- **Restas truncadas** en `lost`, `redundancy` y `point`.
- **`low` omite los $m$ de grado conjunto $>4$** y no cuenta los $m$ de grado 1 aportado por un solo lado.
- **Cuantificadores `∀ᶠ … atTop`.** Son eventuales y no dan umbral efectivo. En `eventual_cover_bound` la cuantificación sobre $a$, $A$ y $B$ es interior al "eventualmente", así que el umbral es uniforme en ellos.
- **`limsup ≤ 9/25`** no afirma convergencia, ni igualdad, ni que el valor no sea basura.

## 6. Conclusión de la fase 1

**Se puede concluir**, condicionado a las pruebas: una cota eventual de `low` para recubrimientos y una cota eventual de huecos cuando `low` es grande.

**No se puede concluir**:
- ninguna cota incondicional de `epsilonFunction`;
- el significado de `lost_le_total`, por depender de `Rows.redundancy`;
- ninguna cota inferior;
- la no trivialidad de la cota frente al valor basura 0.
