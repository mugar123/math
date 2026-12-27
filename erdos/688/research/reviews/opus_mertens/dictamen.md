# Revisión matemática independiente de B-244

**Revisor:** `opus_mertens` (agente de revisión, distinto del autor `suma_prima`).
**Fuentes leídas:** `PrimeMassFactorial.lean` (SHA-256 `b958e1…98815`), `PrimeMass.lean` (SHA-256 `389d4c…12ef2`), `research/packets/suma_prima/informe.md` (SHA-256 `b5e37d…b549a`), y las tres fuentes de procedimiento.
**Lectura parcial declarada:** no he tenido acceso a `BandLimit.lean`, `GapRange.lean`, `docs/STATE.md`, `priority-state.json`, los informes B-228/B-236/B-240 ni al árbol de Mathlib. Todo lo relativo a antecedentes, a las firmas exactas de Mathlib y a la compilación queda fuera de mi dictamen. **No he compilado nada**; trabajo exclusivamente sobre el texto de los módulos.
**Procedencia:** el encargo cita base `e34fca38…` / copia `515e0d62…`, versiones 77/11/129; el informe declara base `36ece321…` / copia `e3185e7f…`, versiones 73/11/124. Las dos huellas SHA-256 de los ficheros Lean citadas en el informe coinciden con las de las fuentes que se me entregan, de modo que el objeto matemático es el mismo pese al desplazamiento del catálogo (124→129). No puedo verificar nada más sobre esa deriva.

---

## 1. Enunciados reconstruidos y veredicto

Escribo $T(X)=\sum_{p\le \lfloor X\rfloor}\frac{\log p}{p}$, $v_p=v_p(n!)$, $\vartheta(n)=\sum_{p\le n}\log p$.

| # | Declaración | Enunciado exacto (cuantificadores) | Veredicto |
|---|---|---|---|
| 1 | `log_factorial_bounds` | $\forall n\in\mathbb N$ (sin hipótesis): $n(\log(n+1)-1)\le\log n!\le n\log n$ | **Correcto** |
| 2 | `log_factorial_eq` | $\forall n\in\mathbb N$: $\log n!=\sum_{p\in\mathrm{primesLE}\,n}v_p\log p$ | **Correcto** |
| 3 | `valuation_bounds` | $\forall n\in\mathbb N,\ \forall p$ primo (**sin** exigir $p\le n$): $n/p\le v_p+1$ y $v_p\le n/(p-1)$, con resta **real** | **Correcto** |
| 4 | `power_remainder_le` | $\forall n\ge1$: $\sum_{p\le n}\frac{\log p}{p(p-1)}\le2$ | **Correcto** (hipótesis $n\ge1$ innecesaria pero inocua) |
| 5 | `mertens_upper` | $\forall n\ge1$: $T(n)\le\log n+\log4$ | **Correcto** |
| 6 | `mertens_lower` | $\forall n\ge1$: $\log(n+1)-3\le T(n)$ | **Correcto** |
| 7 | `mertens_bounds` | $\forall X\in\mathbb R,\ X\ge1$: $-3\le T(X)-\log X\le\log4$ | **Correcto** |
| 8 | `mertens_explicit` | $\forall X\ge1$: $|T(X)-\log X|\le3$ | **Correcto** |
| 9 | `mertens` | $\exists C,\ \forall^{\infty}X$: $|T(X)-\log X|\le C$ | **Correcto** (testigo $C=3$; orden de cuantificadores sano: $C$ fuera del `eventually`) |

**No he localizado un primer error, ni una hipótesis omitida, ni una inversión de cuantificadores.** Las reconstrucciones que siguen justifican el veredicto y acotan lo que el resultado *no* da.

### Reconstrucción de los pasos delicados

**Incremento logarítmico.** Para $x>0$, $x\log\frac{x+1}{x}\le x\!\left(\frac{x+1}{x}-1\right)=1$. Válido en todo $x>0$; es la única entrada analítica.

**Factorial, extremo inferior.** Inducción: basta $(n+1)(\log(n+2)-\log(n+1))\le1$, que es el incremento en $x=n+1>0$. En $n=0$: $0\le\log 1=0$. Obsérvese que $n\log(n+1)-n\le n\log n-n+1$ (porque $n\log(1+1/n)\le1$), es decir, el enunciado es **más débil** que la cota estándar $\log n!\ge n\log n-n+1$: no hay riesgo de sobreafirmación. Extremo superior: $n!\le n^n$, con $0^0=1$ en $\mathbb N$ y $0\cdot\log 0=0$.

**Identidad de soporte.** $\mathrm{primeFactors}(n!)=\{p\le n: p\text{ primo}\}$ usa $p\mid n!\iff p\le n$ para $p$ primo. Correcta también en $n=0,1$ (ambos conjuntos vacíos, $\log 1=0$).

**Legendre y las dos truncaciones.** $v_p=\sum_{j\ge1}\lfloor n/p^j\rfloor$. Hacia abajo se retiene **sólo** $j=1$: $n/p<\lfloor n/p\rfloor+1\le v_p+1$ (la versión Lean es no estricta; la estricta es la que comprueba el control en Python del autor). Hacia arriba se suma **toda** la serie geométrica: $v_p\le\sum_{j\ge1}n/p^j=n/(p-1)$. El paso de la resta natural $p-1$ a la resta real está hecho explícitamente vía $p\ge1$; el enunciado público usa resta real, que es lo correcto y evita la trampa de la sustracción truncada. Para $p>n$ ambas desigualdades siguen siendo ciertas con $v_p=0$ ($n/p\le1$), por eso no falta la hipótesis $p\le n$.

**Suma telescópica.** Con $A(x)=(\log x+2)/x$, la desigualdad `power_step` equivale, tras multiplicar por $x(x+1)>0$, a $(x+1)(\log(x+1)-\log x)\le2$. Se descompone como $x\Delta\le1$ (incremento) más $\Delta\le x\Delta\le1$ (válido **porque $x\ge1$** y $\Delta\ge0$). Aquí la hipótesis $x\ge1$ es esencial y está presente. La inducción desde $n=1$ mantiene el invariante $\sum_{k\in(1,n]}\frac{\log k}{k(k-1)}+A(n)\le2$, con base $0+A(1)=2$. Se amplía de primos a enteros por positividad (denominadores $\ge2$, pues $k=1$ queda excluido por `Ioc 1 n`).

**Montaje superior.** $n\,T(n)=\sum_p \frac np\log p\le\sum_p(v_p+1)\log p=\log n!+\vartheta(n)\le n\log n+n\log4$. El redondeo se paga exactamente una vez por primo con $\vartheta$.

**Montaje inferior.** $\frac1{p-1}=\frac1p+\frac1{p(p-1)}$ (identidad exacta, $p>1$), luego $\log n!\le n\big(T(n)+\sum_p\frac{\log p}{p(p-1)}\big)\le n(T(n)+2)$; con $n(\log(n+1)-1)\le\log n!$ y cancelación de $n>0$ sale $T(n)\ge\log(n+1)-3$.

**Paso por el suelo.** Con $m=\lfloor X\rfloor\ge1$: $T(X)=T(m)$, $\log m\le\log X\le\log(m+1)$. El diseño con $\log(n+1)$ en el extremo inferior hace **gratuito** el paso al suelo; con $\log n$ habría costado $\log(1+1/m)\le\log2=0{,}693$. La observación del docstring es exacta y el ahorro está acotado por $\log 2$, realizado en $X\to2^-$. En $1\le X<2$ la suma es vacía: $-3\le-\log X\le\log4$ ✓.

---

## 2. Hipótesis, por procedencia

* **Importadas (Mathlib, no verificadas por mí):** `Nat.factorization_factorial` (Legendre con cota de rango $\log_p n<b$), `Nat.factorization_factorial_le_div_pred`, `Nat.Prime.dvd_factorial`, `Nat.prod_primeFactors_pow_factorization`, `Nat.primesLE_eq_filter_{Icc,Ioc}_one`, `Chebyshev.theta_eq_sum_primesLE_log` y `Chebyshev.theta_le_log4_mul_x` ($\vartheta(x)\le x\log4$, $x\ge0$). El único punto con contenido aritmético real es este último; procede del primorial $\prod_{p\le m}p\le4^m$ y **no** usa el teorema de los números primos ni $\pi(X)$, como afirma el informe. Quien integre debe confirmar la firma exacta y que el fichero `Chebyshev` no arrastre dependencias analíticas.
* **Lean (demostradas en los módulos):** las nueve de la tabla. Hipótesis reales: $n\ge1$ en #4–#6, $X\ge1$ en #7–#8, ninguna en #1–#3.
* **Texto del informe, no formalizado:** la comparación con el ensayo de lectura 27b (“el error se encierra entre $-6$ y $4$”), las cifras del control en Python (`257 7797`), la reproducción de B-240 (96 intervalos, 264 casos, 65 840 traslados), la compilación con Lean 4.36.0 y las consultas `#print axioms`. Nada de esto puedo confirmar; **no afecta** a la corrección de los nueve enunciados, que es puramente deductiva.
* **Matiz textual:** “El caso inicial $m=0$ usa $0!=1$ y la convención `Real.log 0 = 0`”. En el extremo **inferior** esa convención no interviene ($0\cdot(\log1-1)=0\le0$); sí interviene, junto con $0^0=1$, en el extremo **superior**. Imprecisión menor, sin consecuencias.

---

## 3. Cuentas manuales (aritmética a mano, ±0,005)

* $T(100)\approx3{,}3695$, $\log100=4{,}60517$ ⇒ $T-\log X\approx-1{,}236$. Límite real $-E=-1{,}332582$. Dentro de $[-3,\ \log4]$ con holgura $1{,}76$ por abajo y $2{,}62$ por arriba.
* Casos de frontera del extremo superior: $X=1$ da $0\le\log4=1{,}3863$ (holgura mínima); $X=2$: $-0{,}3466$; $X=3$: $-0{,}3858$. **El máximo de $T(X)-\log X$ se alcanza en $X=1$ y vale $0$**, luego $\log4$ sobra pero el enunciado no falla en ningún punto.
* Pérdidas del método en el extremo inferior: $\sum_p\frac{\log p}{p(p-1)}\approx0{,}7553$ frente a la cota $2$ ⇒ pérdida $1{,}2447$. La ampliación de primos a enteros cuesta $\approx1{,}25-0{,}755=0{,}50$ y el telescopio $\approx2-1{,}25=0{,}75$. Pérdida residual del paso geométrico: $3-1{,}3326-1{,}2447\approx0{,}42$.
* Telescopio parcial: $A(4)=0{,}8466$, $A(10)=0{,}4303$, $A(20)=0{,}2498$. Primos $\le20$: $0{,}71374$; total $0{,}71374+0{,}24979=0{,}96353<1$.

---

## 4. Abel: qué se deduce y qué falta

Con $c(k)=\frac{\log k}{k}\mathbf 1_{k\ \text{primo}}$, $A(t)=T(t)=\log t+E(t)$, $f(t)=1/\log t$ y $1<X\le Z$:
$$\sum_{X<p\le Z}\frac1p=\log\frac{\log Z}{\log X}+\frac{E(Z)}{\log Z}-\frac{E(X)}{\log X}+\int_X^Z\frac{E(t)}{t\log^2t}\,dt .$$
Con $|E|\le3$ el error total es $\le \frac3{\log Z}+\frac3{\log X}+3\big(\frac1{\log X}-\frac1{\log Z}\big)=\frac6{\log X}$: **la meta $6/\log X$ del informe es correcta**. La afinación propuesta también lo es, y conviene explicitar por qué: escribiendo $E=\kappa+e$ con $\kappa=\frac{\log4-3}{2}=-0{,}8069$ y $|e|\le\frac{3+\log4}{2}=2{,}193$, los términos en $\kappa$ **se cancelan exactamente** (frontera $\kappa/\log Z-\kappa/\log X$ contra integral $\kappa(1/\log X-1/\log Z)$), de modo que el error queda $\le\frac{3+\log4}{\log X}=\frac{4{,}386}{\log X}$. Esto exige las cotas en **todo real** $t\in[X,Z]$, no sólo en enteros: es exactamente lo que `mertens_bounds` aporta y lo que una versión sólo entera no daría.

Para el #688 con umbral móvil $X=n^{u}$, $Z=n^{v}$: $\log\frac{\log Z}{\log X}=\log(v/u)$ y el error es $\le\frac{4{,}386}{u\log n}$, **uniforme en $(u,v)$**. Esto basta para fijar la masa de banda en el límite siempre que $u\log n\to\infty$; localiza el umbral crítico con precisión $O(1/\log n)$ en $\log(v/u)$, es decir, $u$ determinado salvo factor $1+O(1/\log n)$.

**Lo que falta, en orden de gravedad:**

1. **Limitación estructural, no reparable con mejores constantes.** Un primer Mertens con error sólo *acotado* da **cocientes** $\log(v/u)$, nunca constantes absolutas: la constante $M$ de $\sum_{p\le y}1/p=\log\log y+M+o(1)$, el $E=1{,}3326$ y el $e^{-\gamma}$ de Mertens III quedan indeterminados. Si el $1/e$ de `GapRange` procede de un cociente de logaritmos ($v/u=e$), B-244 es entrada suficiente; **si procede de $e^{-\gamma}$ o de $M$, B-244 no lo alcanza y hará falta $E(t)\to-E$ con $o(1)$**, lo que exige un argumento de tipo Mertens completo. Esta es la pregunta que el relevo debería responder antes de invertir en B-245.
2. El propio paso de Abel no está formalizado aquí (es B-245), ni el lema de banda $T(Z)-T(X)=\sum_{X<p\le Z}\log p/p$ (trivial: $\lfloor X\rfloor<p\le\lfloor Z\rfloor\iff X<p\le Z$, pero ausente).
3. El paso de $\sum 1/p$ a $\prod(1-1/p)$ exige $\sum_{p>X}\big(-\log(1-1/p)-1/p\big)\le\sum_{p>X}1/p^2=O(1/X)$: elemental, no presente.
4. El salto combinatorio: de una masa de banda a **todas** las asignaciones enteras de una clase por primo. Es no analítico y B-244 no lo toca; el procedimiento lo advierte expresamente.
5. Régimen de validez: si $\log X$ no diverge (umbral constante), el error no decae; si $X=(\log n)^A$, decae como $4{,}386/(A\log\log n)$, demasiado lento para cualquier discriminación de orden $o(1/\log\log n)$.

---

## 5. Mutaciones discriminantes propuestas

1. **Constante del extremo inferior $3\to1{,}3$** en `mertens_lower`/`mertens_explicit`: debe volverse **falsa** para $n$ grande, pues $T(n)-\log n\to-1{,}332582$. Separa “límite real” de “pérdida del método”. Con $3\to1{,}76$ el enunciado sigue siendo verdadero pero **inalcanzable por esta ruta** (el método tope en $1+0{,}7553+0{,}42$).
2. **`power_remainder_le`: $2\to0{,}7$** debe fallar (suma real $0{,}7553$); **$2\to1$** debe seguir siendo cierta pero no demostrable con el telescopio desde $n=1$.
3. **`valuation_bounds` (a): quitar el $+1$** falla en $n=3,p=2$ ($3/2>v_2=1$); **(b): $p-1\to p$** falla en $n=4,p=2$ ($v_2=3>2$). El control en Python del autor ya cubre ambas.
4. **Abel: sustituir $\log X$ por $\log Z$ en el denominador de la meta** debe fallar: el término dominante vive en el extremo inferior.

---

## 6. Veredicto global y siguiente ensayo

Los nueve teoremas son **matemáticamente correctos con las hipótesis declaradas**; no hay hipótesis omitida ni conflicto con el propósito de estimar la suma ponderada en un umbral real móvil: la uniformidad en $X\ge1$ y el orden de cuantificadores son los adecuados para cortes variables. El reproche no es de corrección sino de **calibre**: la anchura del intervalo de restos, $3+\log4=4{,}386$, es casi 3,3 veces la holgura necesaria y se traslada íntegra al error de banda.

**Siguiente ensayo concreto (barato y discriminante):** sustituir la inducción del telescopio por un arranque en $m=20$ más evaluación finita de los primos $\le20$, lo que demuestra $\sum_p\frac{\log p}{p(p-1)}\le0{,}964<1$ (cifras del §3) y baja la constante inferior de $3$ a $2$. Después, reemplazar $\log n!\le n\log n$ por $\log n!\le n\log n-n+1+\log n$ y verificar a mano $n\le7$ (máximo de $T(n)-\log n$ igual a $0$ en $n=1$), lo que deja la constante superior en $\approx0{,}77$ para $n\ge8$. Anchura proyectada $\approx2{,}8$ en lugar de $4{,}386$: error de banda $\approx2{,}8/(u\log n)$. **Antes de ejecutarlo**, decidir el punto 1 del §4 (si el $1/e$ de `GapRange` es cociente o constante absoluta); si es constante absoluta, ninguna mejora de la constante resuelve la ficha y el esfuerzo debe ir a una versión con error $o(1)$.
