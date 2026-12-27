# B-187 · Dictamen de revisión matemática, segunda fase

## 0. Identificación y alcance de la lectura

- **Copia de trabajo y versiones.** La copia es `fb8d815…` y las versiones son 29/6/48. El informe del autor declara otra base: copia `cf8b1c4…`, versiones 28/6/47. He revisado los ocho módulos con las huellas que figuran en el encargo. El orquestador debe confirmar que esos textos son los que el autor compiló.
- **Lectura completa.** He leído íntegramente:
  - `MenuScale`, `MenuData`, `MenuLimits`, `MenuMargin`, `MenuLoss`, `MenuCapacity`, `MenuNumber` y `MenuTarget`;
  - `SieveConclusion`, `RealBridge` y `AnchorCriterion` (definiciones, `finite_edges` y `finite_shift`);
  - el informe del autor, el alcance de B-171, el contraste de B-181 y mi lectura ciega registrada.
- **Lectura solo de tipos (parcial).** De las piezas siguientes he leído únicamente el enunciado:
  - `tendsto_band_mass`, `tendsto_band_ceil` y `tendsto_band_length_pow` (`BandLimit`);
  - `lost_le`, `mem_band`, `degree_mono` y `diag_small`;
  - `quadratic`/`select_shift` (`SieveQuadratic`, `AnchorAverage`) y el módulo `Baseline`;
  - los lemas de Mathlib `Real.sum_range_le_log_div` y `Real.sum_le_exp_of_nonneg`, que identifico solo por su nombre y uso.

  Las uso como premisas admitidas: B-181 en su alcance y los resultados de bandas y capacidad ya auditados.
- **Lo que no he hecho.** No he ejecutado nada. No he comprobado la compilación ni los axiomas. Sí he contado las órdenes `#print axioms` de los ocho módulos: 2 + 9 + 8 + 6 + 4 + 4 + 6 + 6 = 45, cifra que coincide con la del informe.

## 1. Correspondencia entre la lectura ciega y las fuentes

| Punto de la lectura ciega | Fuente | Estado |
|---|---|---|
| `P n` son los primos de $(n^{0{,}37},n^{0{,}495}]$; $\alpha=n^{-1/300}$; $n\alpha^3=Q^2=n^{99/100}$ | `mem_band` (suelos naturales, equivalencias exactas) y `cap_identity` | Confirmado |
| $B(d)=\binom{d-1}{2}$ para $d\ge1$ y $B(0)=0$; solo penaliza grados $\ge3$ | Coincide con $\binom{\max(0,j-1)}2$ del informe y de B-171 (13) | Confirmado |
| `lost` $=\sum_{m\le n}(\deg-1)^+$ | Resta natural; `lost_le`: $n+\text{lost}\le\sum\lceil n/p\rceil+\text{huecos}$ | Confirmado |
| `Lists`: $\exists M\ \forall A\ \forall b$, con $M$ dependiente de $n$; $d$ mayor da una condición más fuerte | `MenuData`: docstring y definición | Confirmado |
| `limsup_le_threshold` sale de `sup_eventually` por elección de $c$ | Contradicción con $c\in(\tau_d,\min(u,\limsup))$ | Confirmado |
| `bound24`/`bound49`: la segunda conjunción es redundante | La prueba la obtiene de la primera cota o de `gain24>0` | Confirmado |
| `holes49` es una instancia de `holes_eventually` con `room49` | `MenuTarget` | Confirmado |
| `translated_necessary` niega la cláusula 3 de `Lists` con $b=$ `translate a j`; implica `holes_eventually` | `menu_shift` con $K=n\alpha^3/d$ | Confirmado. Ambos se prueban por separado y son coherentes |
| Cifras numéricas | §3 | Mis valores de $s$, de $\tau_{49}$ y de varios márgenes estaban **mal estimados**. Corregido en §3 |

## 2. Reconstrucción de la cadena

### 2.1 Hipótesis de `loss_forced` y `menu_shift` en la instancia

Los parámetros son $P=P_n$, $H=H_n$, $W=nw$, $c=40$, $m=3\alpha/10$, $K=n\alpha^3/d$, $b_0=\alpha r$, $b_1=\alpha$, $Z=\alpha Q$ y $D=(2+8\pi^2)H\alpha$.

- **Admisibilidad.** $p>n^{0{,}37}\ge n^{9/25}$ y `rational_cut_iff` da $n^9<p^{25}$. Además $p\le n^v\le n$.
- **Producto de primos.** $pq\le Q^2=n^{0{,}99}\le n^{0{,}995}\le H$, incluida la diagonal. Es el caso exigido por B-181.
- **Densidades.** Cada densidad está en $[\alpha r,\alpha]$, con $\alpha r=\alpha-n^{-u}$, y $\lfloor\alpha p\rfloor/p>\alpha-1/p\ge\alpha-n^{-u}$. El tamaño de lista cumple $|M_p|\le\alpha p\le\alpha Q$.
- **Cota de pares** `hL`. $(\alpha Q)^2\le H(\alpha r)^2$ equivale a $z\le r^2$, que vale eventualmente porque $z\to0$ y $r\to1$.
- **Exceso de masa** `hgap`. $40\alpha s_n\le39\cdot0{,}3\,\alpha$ equivale a $s_n\le117/400$. `mass_upper` prueba $e^{0{,}2925}>99/74$ con la suma de grados 0 a 5 (≈ 1,339772 frente a 1,337838). Después se usa $s_n\to s$ con desigualdad estricta.
- **Paso de `Lists` a `hcap`.** De $d\sum\le n\alpha^3$ y $d>0$ sale $\sum\le n\alpha^3/d$.

### 2.2 Escalado (`scale_margin`)

Sustituyo $N^2=n\alpha^3y$, $\Delta=\alpha^2e$, $Q^2=Hz$ y $H=nt$:

- $H(K+N^2)=Hn\alpha^3(k+y)$;
- $\tfrac n2\cdot40^2\cdot D\Delta=Hn\alpha^3\cdot\tfrac12 40^2Fe$;
- el radicando vale $n^2\alpha^6H^2(s^2/2+\alpha^3y/2)\,yF(1+z)$, lo que reproduce `scale_root`;
- `lowerCount` $=n\,[(s^2-\alpha^2e)/2-ts^2/2-3\alpha^3y/2-w]$;
- $(Hb_0^2-Z^2)b_0=H\alpha^3(r^2-z)r$.

El margen equivale exactamente a $Hn\alpha^3\cdot\text{left}<Hn\alpha^3\cdot\text{right}$. La fórmula (2) del informe es correcta, con $F=2+2(2\pi)^2=2+8\pi^2$.

### 2.3 Límites

- **Lado izquierdo.** Tiende a $k$. Esto requiere $y=(N/Q)^2\to0$, que da `tendsto_band_length_pow` con exponente exacto $v$.
- **Lado derecho.** Tiende a $s^2/2-w$.
- **Cotas auxiliares.** $z\le n^{-1/200}$, $t\le n^{-1/200}+1/n$ y $e\le n^{-(u-2\sigma)}s_n$, con $u-2\sigma>0$.
- **Prueba de sensibilidad.** Con $y=1$ el lado izquierdo supera $1+\sqrt{Fs^2/2}$, mientras el derecho es como mucho ≈ 0,042. La observación del autor sobre $N=o(Q)$ es correcta.

### 2.4 De la pérdida a los huecos y al exponente

- **Paso a la banda completa.** `extended_loss` se obtiene por monotonía del grado y de la resta truncada, pues $P_n\subseteq$ `band n c 1` cuando $c\le u$.
- **`holes_eventually`.** Se toma $w\in(h+\log(1/c)-1,\ g_d)$. Eventualmente nominal $<(1+w-h)n$. Entonces
$$n+nw<n+\text{lost}\le\text{nominal}+\text{huecos}<(1+w-h)n+\text{huecos},$$
de donde huecos $>nh$. Es correcto.
- **`no_cover_eventually`.** $c>\tau_d$ equivale a $1+g_d+\log c>0$, lo que permite $h=0$. `missing_empty` traduce bien la cobertura: $a_p\equiv m$ coincide con `a p % p = m % p`, y $m\in[1,n]$.
- **Límite superior y valores convencionales.** Para $n\ge1$ se cumple $0\le\varepsilon_n\le1$ (`sup_nonneg`, `admissible_bounded`). Por tanto el `limsup` de Lean es el verdadero y no un valor convencional. La cota inferior 0 es el testigo de acotación que usa `limsup_le_of_le`.
- **Uniformidad.** El umbral eventual depende solo de $d$, $c$ y $h$. No depende de $a$ ni de $M$. Se conservan **una clase por primo** y un **mismo traslado** $j<H$ para todos los primos de $A$.

Normalización: la pérdida, los huecos y el nominal se dividen por $n$, no por $n/\log n$, que es lo adecuado aquí. El margen se normaliza por $Hn\alpha^3$.

## 3. Cotas numéricas reconstruidas

Aritmética a mano. Las comprobaciones con el cuadrado exacto $29105475^2=847128674975625$ son de enteros.

| Cantidad | Valor reconstruido | Cota del lema | Margen |
|---|---|---|---|
| $s=\log(99/74)$ | 0,2910547570 | $>0{,}29105475$ | ≈ $7\cdot10^{-9}$. Lectura ciega: $4\cdot10^{-8}$, **error** |
| Serie atanh, 5 términos, $x=25/173$ | ≈ 0,2910547568 (resto ≈ $1{,}06\cdot10^{-10}$) | — | Certifica `mass_lower` |
| $g_{24}$ desde la cota racional de $s$ | 0,000689767082 | $>0{,}00068976$ | $7{,}1\cdot10^{-9}$ |
| $g_{49}$ desde la cota racional de $s$ | 0,021948270483 | $>0{,}02194827$ | **$4{,}8\cdot10^{-10}$** |
| $\tau_{24}$ | 0,36762578 | $<0{,}3676258$ | ≈ $2{,}3\cdot10^{-8}$ |
| $\tau_{49}$ | 0,35989309 | $<0{,}3598931$ | ≈ $1{,}3\cdot10^{-8}$ (logarítmico $3{,}6\cdot10^{-8}$). Lectura ciega: 0,35989290, **error** |
| $\log(25/9)$ | 1,0216512475 | $<1{,}02165125$ | $2{,}5\cdot10^{-9}$ |
| $1+g_{49}-\log(25/9)$ | 0,000297025 (certificado ≥ 0,00029702) | $>0{,}000297$ | ≈ $2\cdot10^{-8}$ |

- **Restos de las series exponenciales.** Los restos de 13 términos en $x\approx1{,}0007$ y en $x\approx1{,}022$ son ≈ $2\cdot10^{-10}$, por debajo de cada margen relativo (≥ $3\cdot10^{-8}$ y ≥ $2{,}4\cdot10^{-9}$ en `room49`).
- **Validez.** Todos los certificados son racionales exactos y unilaterales en la dirección correcta: la serie atanh por defecto y $e^x\ge$ suma parcial. El ajuste extremo no afecta a la validez.
- **Implicaciones de exponente.**
  - $g_d>0\iff d>2/s^2\approx23{,}609$; 24 es el menor entero útil.
  - $\tau_{24}<1/e$ y $\tau_{49}<0{,}3599$.
  - Ambos umbrales son menores que $u=0{,}37$, como exige `limsup_le_threshold`.
  - $c=9/25$ cumple $\tau_{49}<c\le u$, y $\text{room}=\log(c/\tau_{49})$.
  - **Techo del método.** Con estos $u$ y $v$ el techo es $\lim_{d\to\infty}\tau_d=e^{-1-s^2/2}\approx0{,}3526$.

## 4. Falsación en casos límite

- **$d\le0$.** `Lists` sería trivial, pues $d\sum\le0\le n\alpha^3$. Con $d=0$, en Lean $1/0=0$, de modo que $\tau_0=e^{-1-s^2/2}\approx0{,}3526$ daría una cota incondicional injustificada. La hipótesis `hd : 0 < d` está en todos los enunciados que la necesitan y se usa en `le_div_iff₀`. **Es imprescindible y está presente.**
- **$w=g_d$.** Los límites de (2) coinciden y no se obtiene la desigualdad estricta. `exists_between` mantiene $w<g_d$.
- **$c>u$.** `subband` falla. La hipótesis `hu` está presente. **$c=u$** está permitido y es correcto.
- **$c\to0$.** Queda excluido por $0<c$ en `holes_eventually`. En `no_cover` se cumple automáticamente, porque $\tau_d>0$.
- **$n\in\{0,1\}$.** $\varepsilon_0=\varepsilon_1=0$ por convención. No influye en enunciados eventuales.
- **$A=\emptyset$.** Siempre es admisible y la condición se cumple trivialmente. No hay testigos vacíos espurios en `translated_necessary`, porque la conclusión es estricta con $n\alpha^3>0$.
- **Listas vacías.** Si $\alpha p<1$, $M_p=\emptyset$; no ocurre, pues $\alpha p>n^{0{,}366}$. Existen familias estructurales, por ejemplo $\{0,\dots,\lfloor\alpha p\rfloor-1\}$, así que la cuantificación sobre $M$ de `translated49` no es vacía.
- **Hipótesis de pocos huecos en `translated49`.** La cuenta de incidencias da solo huecos $\ge n(1-\log(25/9))+\dots<0$, de modo que no la vuelve insatisfacible. No puedo decidir si es vacía.
- **B-171 frente a B-187.** B-171 hablaba de $h\le n/50000$ en 0,36. B-187 da $297n/10^6\approx n/3367$, que es más fuerte e implica lo anterior. No hay contradicción.

## 5. Reservas de la primera fase

1. **Vacuidad condicional.** *Se conserva como cuestión abierta, no como defecto.* Ningún módulo afirma `∀ᶠ n, Lists n d`. El informe y la docstring de `MenuTarget` lo declaran expresamente.
2. **Márgenes de $10^{-7}$ a $10^{-8}$.** *Resuelta.* Los márgenes son aún menores de lo que estimé, hasta $4{,}8\cdot10^{-10}$ en `gain49`. Todos están certificados con racionales exactos y restos de serie controlados.
3. **Redundancias.** *Resuelta.* Son inocuas y se prueban como consecuencias.
4. **`mass_upper` frente a `mass_gap`.** *Resuelta.* Son la misma desigualdad, $s<117/400$, aplicada de forma eventual y estricta.
5. **`≤` frente a `<`.** *Confirmada.* La estrictez de `bound24` y `bound49` proviene solo de `threshold*_lt`.

## 6. Cuestión combinatoria abierta (separada)

Para todo $n$ grande, ¿existe una familia $M_p\subseteq\mathbb Z/p$ con $|M_p|=\lfloor n^{-1/300}p\rfloor$ para los primos $p\in(n^{0{,}37},n^{0{,}495}]$ tal que, **para toda** parte $A$ de masa recíproca $\le0{,}3\alpha$ y **toda** elección de una clase por primo, se cumpla
$$\sum_{x\le n}\binom{\max(D_A(x)-1,0)}2\le n^{99/100}/d,$$
con $d=24$ o $d=49$?

**Escalas.**
- Para una elección fija de tipo aleatorio, la esperanza es del orden de $n\,w(A)^3/6\le0{,}0045\,n\alpha^3$, que está bajo el tope incluso con 49.
- La dificultad es la uniformidad frente a la elección adversaria de $A$ y de $b$.
- Las coincidencias de parejas son de escala $n\alpha^2$, un factor $1/\alpha$ por encima del tope. La condición exige que casi ninguna se agrupe en ternas.
- Como $pqr>n$, cada terna coincide a lo sumo una vez en $[1,n]$.

**Alcance de lo probado.** `translated49` prueba la dirección inversa: una asignación casi cubridora a corte 0,36 viola la condición en *toda* familia. El fallo de `Lists` no implica que existan asignaciones casi cubridoras. B-187 no avanza sobre la existencia y no lo pretende.

## 7. Dictamen

- **Correspondencia.** Los enunciados Lean coinciden con el informe y con B-171 (13): el mismo $B$, el tope $n\alpha^3=n^{99/100}$, la restricción de masa $0{,}3\alpha$, el tamaño $\lfloor\alpha p\rfloor$ y el orden de cuantificadores $\exists M\,\forall A\,\forall b$. La tabla del informe describe bien `bound24`, `bound49`, `holes49` y `translated49`. Mi lectura ciega era correcta en estructura y errónea en tres cifras, ya corregidas.
- **Validez matemática.** He reconstruido sin encontrar fallos todos los pasos propios de B-187: escalado, límites, márgenes, pérdida, huecos, exponente y certificados. Dependen solo de las premisas admitidas: `menu_shift`/`loss_forced` de B-181 en su alcance (densidad $\le b_1$, $pq\le H$ con diagonal), los límites de banda, `lost_le` y `sup_le_of_no_cover`. No hay hipótesis asintóticas ocultas en los teoremas finales.
- **Alcance.**
  - `bound24`, `bound49`, `holes49` y `limsup_le_threshold` son **condicionales** a la existencia eventual de las listas.
  - `translated_necessary` y `translated49` son **incondicionales**, con umbral no efectivo.
  - No se calcula ningún $n_0$.
- **Pendiente para el orquestador.** La compilación y los axiomas, y la coincidencia de huellas con la base del autor. No puedo confirmar por lectura el éxito de tácticas concretas, por ejemplo `positivity` con $d$ y $\alpha_n$ en contexto, aunque las desigualdades subyacentes son ciertas.

**Opinión:** se recomienda admitir B-187 con el alcance condicional indicado y separar en ficha propia la existencia de `Lists n 24` y `Lists n 49`.

## 8. Primer paso siguiente

Abrir una ficha sobre la cuestión del §6. El primer ensayo discriminante sería acotar, para listas aleatorias, el máximo sobre $(A,b)$ de las ternas *coincidentes* mediante una cota de unión sobre configuraciones $x\equiv b_p\equiv b_q\equiv b_r$. Hay que comprobar si la entropía de las elecciones supera el factor $1/\alpha$ disponible.
