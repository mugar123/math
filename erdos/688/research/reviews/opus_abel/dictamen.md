# B-245 · Revisión matemática independiente de `AbelPrime.lean` (revisor `opus_abel`)

## Base y alcance

- **Versión revisada:** reserva `eed5cc51c843b11d9dd5711255b9347c842e8cf6`, copia `213561e5523927d06cb47a32353f0effe68bfcc9`, versiones 77/11/134.
- **Fuentes y huellas:** son las que figuran en el encargo. No las he recalculado.
- **Tipo de revisión:** solo lectura matemática. No he compilado ni ejecutado nada.

**Lectura completa:**
- `AbelPrime.lean` (`1e25bd04…`), el informe del productor (`b76be10c…`), `PrimeMass.lean` (`389d4c65…`), `PrimeMassFactorial.lean` (`b958e10c…`), `GapUniform.lean`, `GapRange.lean` y `Bands.lean`.

**No leído:**
- El informe de B-240, que es necesario para cotejar la identidad (6).
- `Sync`, `Fractional`, `GapPrices` y `MassLower`, y las definiciones de `exponent`, `below`, `upper_of_failure` y `tendsto_band_ceil`.
- Las firmas exactas de los lemas de Mathlib. Las tomo tal como las usa el fichero.

Ignoré las indicaciones operativas del informe del productor. Solo valoré sus afirmaciones matemáticas.

## Veredicto por afirmación

| Afirmación | Origen | Veredicto |
|---|---|---|
| `sum_inv_eq` (fórmula de Abel con dos bordes) | Lean | **Correcta.** La reconstruí de forma independiente, signos incluidos |
| `abs_sum_inv_sub_log_log_le_of_bounds`, con cota $(b-a)/\log x$ | Lean | **Correcta.** La hipótesis en $[x,y]$ basta y se usa entera |
| `abs_sum_inv_sub_log_log_le`, con cota $2C/\log x$ | Lean | **Correcta.** `_hC` es redundante, como dice el informe |
| «`sum_inv_eq` es la identidad (6) de B-240 §2» | texto | **No comprobada** (fuente no leída) |
| Enlace con `mertens_bounds`, que da $(3+\log4)/\log x$ | texto y ejemplo Lean | **Correcto matemáticamente.** Los tipos coinciden por lectura y la compilación queda pendiente del orquestador |
| En franjas $(n^u,n^v]$: término central $\log(v/u)$ y denominador $u\log n$ | texto | **Correcto** para $n>1$ y $0<u\le v$ |
| Compilación, axiomas, salida de Python y huellas | texto | **Fuera de mi alcance.** No los verifico |

No encontré ningún primer error, ninguna hipótesis omitida ni ningún conflicto con el uso en un umbral móvil. La única limitación de alcance es que el error crece como $1/(u\log n)$ (§5).

## 1. Enunciados reconstruidos

**Notación.** En todo el informe $p$ recorre primos.

- $T(t)=\sum_{p\le\lfloor t\rfloor}\frac{\log p}{p}$ (`weightedSum`).
- $E(t)=T(t)-\log t$.
- $S(x,y)=\sum_{\lfloor x\rfloor<p\le\lfloor y\rfloor}\frac1p$.
- $L=\log\log y-\log\log x$.
- $K(t)=\frac{1}{t\log^2 t}$.

**Teoremas.** Los tres cuantifican universalmente, al mismo nivel, sobre $x,y\in\mathbb R$ (y sobre $a,b$ o $C$).

1. $1<x\le y\ \Rightarrow\ S=\dfrac{T(y)}{\log y}-\dfrac{T(x)}{\log x}+\displaystyle\int_{(x,y]}K\,T$.
2. Si $1<x\le y$ y $E(t)\in[a,b]$ para todo $t\in[x,y]$, entonces $|S-L|\le (b-a)/\log x$. No se pide $a\le b$, porque se sigue de tomar $t=x$.
3. Si $1<x\le y$, $0\le C$ y $|E(X)|\le C$ en $[x,y]$, entonces $|S-L|\le 2C/\log x$.

En el tercero la hipótesis se escribe con la suma desplegada. Es definicionalmente `weightedSum`.

**Constantes uniformes.** Como $C$, $a$ y $b$ se cuantifican junto con $x$ e $y$, la uniformidad debe venir de fuera. B-244 la aporta, porque sus constantes valen para todo $t\ge1$.

**Suelos.** Para $x\ge0$ se tiene $\lfloor x\rfloor<p\iff x<p$ y $p\le\lfloor y\rfloor\iff p\le y$. Por tanto $S$ suma sobre los primos de $(x,y]$:
- un extremo izquierdo primo queda fuera;
- un extremo derecho primo queda dentro.

$T$ es continua por la derecha y salta $\frac{\log p}{p}$ en cada primo $p$.

## 2. Pruebas reconstruidas

### 2.1 Fórmula de Abel

**Coeficientes.** Sea $c_k=\frac{\log k}{k}$ si $k$ es primo y $c_k=0$ en otro caso. Entonces $\sum_{k\le\lfloor t\rfloor}c_k=T(t)$, porque los primos son $\ge2$ y da igual empezar en $0$ o en $1$.

**Función.** Sea $f(t)=1/\log t$. Es $C^1$ en $[x,y]\subset(1,\infty)$ y su derivada es $f'=-K$. Además $f(p)c_p=1/p$ en cada primo y $0$ en los demás $k$.

**Fórmula de Stieltjes.** Como $f$ es continua y $T$ es un escalón continuo por la derecha,
$$\textstyle\sum_{x<k\le y}f(k)c_k=f(y)T(y)-f(x)T(x)-\int_x^y f'(t)T(t)\,dt.$$
Ahí:
- el salto en $x$ no entra, porque $T(x)$ ya lo contiene;
- el salto en $y$ sí entra;
- $-\int f'T=+\int KT$.

Esto coincide con el enunciado de `sum_inv_eq`. La diferencia entre integrar en $\mathrm{Ioc}$ o en $\mathrm{Icc}$ tiene medida nula.

### 2.2 Integrales del núcleo

Las derivadas son $(\log\log t)'=\frac1{t\log t}$ y $(-1/\log t)'=K(t)$. Por tanto
$$\int_x^y K(t)(\log t+d)\,dt=L+d\Big(\frac1{\log x}-\frac1{\log y}\Big).$$

`kernel_mul_log` cubre el caso $\log t=0$, que no aparece en $[x,y]$.

### 2.3 Signos y bordes

Se usan $K\ge0$ y $\log t>0$ en $[x,y]$.

**Cota superior:**
- borde derecho: $T(y)/\log y\le 1+b/\log y$;
- borde izquierdo: $-T(x)/\log x\le-1-a/\log x$;
- integral: $\int KT\le L+b(\frac1{\log x}-\frac1{\log y})$.

La suma da $L+(b-a)/\log x$.

**Cota inferior:** se intercambian los papeles de $a$ y $b$ y sale $L-(b-a)/\log x$.

**Uso de la hipótesis:**
- los bordes la usan en $t=x$ y en $t=y$;
- la integral la usa en $(x,y]$;
- la integrabilidad de $KT$ viene de `integrableOn_mul_sum_Icc`.

Esto concuerda con `hxu`/`hyl`/`hl` y con `hyu`/`hxl`/`hu`. Los términos en $1/\log y$ y las traslaciones comunes de $a$ y $b$ se cancelan.

### 2.4 Caso simétrico y caso degenerado

**Caso simétrico.** Con $a=-C$ y $b=C$ se obtiene $b-a=2C$. Además, $|E(x)|\le C$ ya implica $C\ge0$.

**Caso $x=y$.** $S=0$ y $L=0$, y la cota $(b-a)/\log x\ge0$ se cumple.

## 3. Hipótesis por origen

- **Importadas de Mathlib (sin auditar):**
  - `sum_mul_eq_sub_sub_integral_mul`
  - `integrableOn_mul_sum_Icc`
  - `Real.deriv_inv_log`
  - `Real.differentiableOn_inv_log`
  - `integral_inv_div_log`
  - `integral_inv_div_log_sq`
  - `setIntegral_mono_on`

  Mi reconstrucción coincide con su forma matemática estándar.
- **Lean:** solo las hipótesis explícitas de los tres teoremas. No hay `sorry` ni axiomas propios a la vista. El resultado de `#print axioms` es una afirmación del productor.
- **Texto:** la correspondencia con B-240 (6), los controles realizados y el comentario de que no se usa el teorema de los números primos. Este último es cierto en este fichero.

## 4. Qué permite deducir exactamente B-244

**Cotas de B-244.** `mertens_bounds` da $-3\le E(t)\le\log4$ para todo real $t\ge1$. Reconstruí las dos cotas:

- **Superior.** $nT(n)\le\log n!+\theta(n)\le n\log n+n\log4$, y además $\log\lfloor X\rfloor\le\log X$.
- **Inferior.** Como $\frac1{p-1}=\frac1p+\frac1{p(p-1)}$, se tiene $n(\log(n+1)-1)\le\log n!\le n(T(n)+2)$. La cola $\sum\frac{\log k}{k(k-1)}$ es telescópica con coste $\le2$, gracias a $(n+1)(\log(n+1)-\log n)\le2$. Además $\log(\lfloor X\rfloor+1)>\log X$.

La cadena es coherente, pero revisar B-244 no forma parte de este encargo.

**Composición con B-245.** Con $a=-3$ y $b=\log4$, y sin hipótesis nuevas porque $t\ge x>1$:
$$\forall\,1<x\le y:\quad |S(x,y)-L|\le\frac{3+\log4}{\log x}.$$
La constante $3+\log4$ es menor que $6$, porque $\log4\le 3$ por $\log z\le z-1$, con desigualdad estricta.

**Aplicación a las franjas.** `band n u v` es por definición $S$ con $x=n^u$ e $y=n^v$. Para $n\ge2$ y $0<u\le v$ se cumple $1<n^u\le n^v$ y $L=\log(v/u)$, como en `he` de `Bands`. Por tanto
$$\Big|\sum_{p\in\text{band }n\,u\,v}\tfrac1p-\log\tfrac vu\Big|\le\frac{3+\log4}{u\log n}.$$

**Umbral móvil.** La cota es uniforme en $u\ge u_0>0$, de modo que admite umbrales móviles $u=u_n$ siempre que $u_n\log n\to\infty$. Si $u_n\asymp1/\log n$ el error es $O(1)$. Cerca de $1/e$ no hay ningún problema. `Bands.eventually_band_mass` solo daba una cota eventual sin constantes.

## 5. Qué falta para localizar el exponente fraccionario

Sean $N=\log n$, $\delta_1=(3+\log4)/N$ y $\delta_2=(3+2\log4)/N$.

**Lado inferior (cobertura).**
- Por §4, $\sum_{\text{band }n\,u\,1}\frac1p\ge\log\frac1u-\frac{\delta_1}u$.
- Si $\log\frac1u\ge1+\frac{\delta_1}u$, esa suma es $\ge1$.
- Entonces `uniform_cover` da `Covers n u`, siempre que `Sync.weight` (band) sea $\sum 1/p$. Esto se infiere de que `GapRange.above` le pasa la salida de `eventually_band_mass`, si `GapRange` compila.
- Ejemplo concreto: $u=e^{-1-\eta}$ con $\eta=2e\delta_1\le\log2$ cumple la condición, porque $\delta_1e^{1+\eta}\le2e\delta_1$.

**Lado superior (fallo de cobertura).**
- Para $p$ en la franja se tiene $p>n^u$, luego $\log p>uN$.
- Si la franja no es vacía, $\#\text{band}\cdot uN<\sum_{\text{band}}\log p\le\theta(n)\le n\log4$. La última desigualdad es el lema de Chebyshev que ya usa B-244.
- Como $\lceil n/p\rceil=(n+p-1)/p\le n/p+1$:
  $$\sum_{\text{band}}\lceil n/p\rceil<n\Big(\log\tfrac1u+\tfrac{\delta_1}u\Big)+\tfrac{n\log4}{uN}.$$
- Si $\log\frac1u+\frac{\delta_2}u\le1$, la suma es $<n$. Eso contradice `nominal_price`, así que no se tiene `Covers n u`. Si la franja es vacía, la suma vale $0<n$ y se llega a la misma conclusión.
- Ejemplo concreto: $u=e^{-1+\eta'}$ con $\eta'=e\delta_2<1$ cumple la condición.

**Ventana resultante.** Módulo `below` y `upper_of_failure`, quedaría
$$e^{-1-2e\delta_1}\le\text{exponent}(n)\le e^{-1+e\delta_2},$$
una ventana explícita de anchura $O(1/\log n)$.

**Piezas que faltan:**
- (i) Leer las definiciones de `Sync.weight`, `Fractional.Covers`, `exponent`, `below` y `upper_of_failure`. Hay que fijar si la desigualdad es estricta, si `exponent` es un supremo y si `Covers` es monótona en $u$.
- (ii) Un lema Lean que reescriba `band` como la suma de `AbelPrime` y que extraiga `he` como lema independiente.
- (iii) Un lema que acote el cardinal de la franja mediante $\theta$.
- (iv) La versión cuantitativa de `upper_of_failure`.

B-245 no cubre el coste de los techos ni la cobertura entera, como el propio informe reconoce.

## 6. Comprobación manual exacta y mutaciones

**A. Identidad con $x=2$, $y=3$.**
- Lado izquierdo: $S=1/3$.
- Valores de $T$: $T\equiv\frac{\log2}2$ en $[2,3)$ y $T(3)=\frac{\log2}2+\frac{\log3}3$.
- Lado derecho:
  $$\tfrac{\log2}{2\log3}+\tfrac13-\tfrac12+\tfrac{\log2}2\big(\tfrac1{\log2}-\tfrac1{\log3}\big)=\tfrac13.\ ✓$$

| Mutación | Resultado | Por qué falla |
|---|---|---|
| **M1:** cambiar el signo de la integral, que es el error típico de la derivada | $\frac{\log2}{\log3}-\frac23$ | Igualaría $1/3$ solo si $\log2=\log3$ |
| **M2:** sumar sobre $[2,3]$, con el extremo izquierdo incluido | El lado izquierdo pasa a $5/6\ne1/3$ | El borde izquierdo usa $T(x)$, no $T(x^-)$ |

**B. Cota sobre un intervalo sin primos, $(8,10]$.**
- $T\equiv c=T(8)>0$ en $[8,10]$ y $S=0$.
- La identidad da $0=\frac{c}{\log 10}-\frac c{\log8}+c\big(\frac1{\log8}-\frac1{\log10}\big)$ ✓.
- **M3:** quitar el término integral deja $S=c(\frac1{\log10}-\frac1{\log8})<0$, absurdo.
- El rango de $E$ es exactamente $[c-\log10,\,c-\log8]$. La cota óptima $a$ se alcanza en $y$ y la cota óptima $b$ en $x$, así que hacen falta los dos extremos del intervalo cerrado. Queda $b-a=\log(10/8)$.
- Sean $X=\log8$, $Y=\log10$ y $z=Y/X>1$. Entonces $|S-L|=\log z\le z-1=(b-a)/\log x$ ✓.

**M4:** poner el denominador en $\log y$. La cota pasaría a ser $1-1/z$, pero
$$\log z=\int_1^z\frac{dt}{t}>\frac{z-1}{z}=1-\frac1z,$$
de modo que M4 es falsa en este caso, sin necesidad de calcular ningún número. El denominador $\log x$ es el correcto, y la constante 1 es óptima cuando $y\to x$.

## 7. Siguiente ensayo

1. Leer las definiciones de `Sync`, `Fractional` y `Gap` citadas en §5.
2. Formalizar `band_mass_explicit`: para $n\ge2$ y $0<u\le v$, $\big|\sum_{\text{band}}p^{-1}-\log(v/u)\big|\le(3+\log4)/(u\log n)$. Se obtiene con `abs_sum_inv_sub_log_log_le_of_bounds` y `mertens_bounds`.
3. Formalizar el lema del cardinal mediante $\theta$ y las dos condiciones de §5.

**Refutación posible:** que `Sync.weight` no coincida con $\sum1/p$ sobre `band n u 1`, o que `exponent` no sea monótono en el sentido supuesto. En ese caso solo sobrevivirían las cotas de masa de §4.

**Pendiente para el orquestador:** compilar el fichero, comprobar los tipos con `mertens_bounds`, cotejar la correspondencia con B-240 (6) y verificar las huellas.
