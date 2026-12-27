# B-242 · Primera lectura de los tipos

Codex `lectura_cruce`, revisor independiente. En esta fase solo he usado para la parte matemática `tipos.txt` (SHA-256 `e75f1f1dbe1b990450b09d63827a8ce33661fdaba26e3049bcfb8b070358386e`), `premisas.txt` (`04ef005f725ee21b69d047b032293286357bd7997a8cb20d2911fff62114fbbb`) y los manifiestos de esta carpeta. No he consultado la intención, los informes, las demostraciones ni los ficheros Lean. La copia local tiene `HEAD = main = 515e0d6286c1e7ca03494dea6a8a7c3370182e7d`, versiones 77/11/129, sin remoto ni cambios iniciales. La base de reserva comunicada es `e34fca380878c11c21025a31ad3d6cbb5fd0d59f`.

## Dominio y premisas

Sea \(I_n=\{1,\ldots,n\}\) en los naturales. Todos los conjuntos de números son finitos. Con `mem_band`, la banda \(B(n,u,v)\) son los primos \(n^u<p\le n^v\), con parte entera natural en ambos topes en la definición. `modules_pos` da positividad para \(v=1\). `prime_iff_isPrime` identifica las dos nociones de primo. Escribo «admisible» para primo con \(n^9<p^{25}\) y \(p\le n\). La condición inferior es estricta.

Una asignación \(a:\mathbb N\to\mathbb N\) da **una** clase \(a(p)\bmod p\) por módulo. `mem_classMembers` restringe esa clase a \(I_n\). Escribo \(d_U(i)\) para su número de aciertos con módulos en \(U\), \(q_U(i)=(d_U(i)-1)_+\) para la repetición y \(G_U(a)\) para el número de huecos en \(I_n\). `mem_missed` caracteriza los puntos sin aciertos de un conjunto cualquiera y `mem_holes` los especializa a \(I_n\). `shift_card` dice \(G_U(a+j)\le j+G_U(a)\) para cualquier \(j\) natural, sumado a todas las clases. `degree_add` da inclusión-exclusión puntual y `degree_mono` monotonía por inclusión. Las restas en los recuentos naturales se truncan antes de pasar a reales. Así \(F_2(d)=d(d-1)\) y \(F_3(d)=F_2(d)(d-2)\) cuentan pares y ternas **ordenados** de aciertos distintos.

Escribo \(s=|S|,\ t=|T|,\ W(U)=\sum_{p\in U}1/p,\ D(U)=\sum_{p\in U}1/p^2\). Para primos en \(S,T\), `together_round` aproxima \(\sum_{I_n}(d_Sd_T-d_{S\cap T})\) por \(n(W(S)W(T)-D(S\cap T))\) con error absoluto \(\le st\). Para \(S\) admisible, `triple_moment` da \(\sum_{I_n}F_3(d_S)\le s^3\) y `energy_bound` da \(\sum_A d_S^2\le s(s+2|A|)\) para todo \(A\) de naturales \(\le n\). Ambas cotas son uniformes en \(a\).

La banda crítica aquí es \(B=B(n,e_n,1)\). El real \(e_n\) es el supremo de los \(c\) para los que en \(B(n,c,1)\) se pueden distribuir por módulo masas no negativas de suma uno sobre sus residuos con carga total en cada punto de \(I_n\) al menos uno. `single` representa una asignación entera entre esas mezclas. La definición de supremo por sí sola no concede factibilidad en el extremo.

Denoto por \(E_X f=\sum_{i\in X}w(i)f(i)\) y \(E=E_{I_n}\). Un certificado de nivel uno para módulos \(U\) y puntos \(X\) exige \(w\ge0\) en \(X\), masa uno y, para cada módulo, una cota \(M(p)\) alcanzada para las masas de sus clases, con \(\sum_U M(p)<1\). Para módulos positivos, `charge_bounded` da \(E_X d_U<1\), `charge_le_holes` da \(E_X q_V<b\,|\operatorname{missed}(X,U,a)|\) si \(V\subseteq U\) y \(w\le b\) en \(X\), y `weight_cap` da \(w\le b\) en \(X\) si \(1\le |U|b\). `critical_certificate` proporciona algún certificado para \(B,I_n\) cuando \(n>1\). No especifica \(w\le8/n\).

## De los momentos a los huecos

Los 37 teoremas de `Mix` se leen como implicaciones universales en los datos descritos, salvo las existencias explícitas. Las sumas ponderadas se toman con los mismos pesos en cada desigualdad.

1. `product_cube` vale para cualquier conjunto finito de índices y \(w,x,z\) reales no negativos en él. Da
   \[
   (E_X(xz))^3\le E_X(x^3)\,E_X(z^2)\,E_X(z).
   \]
   No exige masa uno.
2. `kept` retiene \(y\) si el natural \(x\) es positivo, y cero en otro caso. `kept_le` acota `kept` de \(x,d_T\) por \(q_{S\cup T}\) si \(x\le d_S\) y \(S,T\) son disjuntos. `kept_square` acota su cuadrado por \(F_2(y)+\operatorname{kept}(x,y)\). Así `mixed`, para pesos no negativos en cualquier \(X\), conjuntos disjuntos y naturales \(x(i)\le d_S(i)\), da
   \[
   (E_X(xd_T))^3\le E_X(x^3)(E_X F_2(d_T)+E_X q_{S\cup T})E_X q_{S\cup T}.
   \]
   Aquí no se exige primalidad.
3. `cube_count` afirma \(x^3\le4F_3(x)+8\) para naturales. `cube_of_count` pasa de \(\sum_X F_3(x)\le L\) a \(E_X(x^3)\le4bL+8\) para masa uno y \(0\le w\le b,\ b\ge0\). `cube_total` lo aplica a \(d_S\) en \(I_n\) con \(S\) admisible y \(L=s^3\).
4. `positions` identifica la ventana con \(I_n\). Defino \(A=b(nW(T)^2+t^2)\). `support_pairs` da \(E F_2(d_T)\le A\) para \(T\) primo, \(w\le b,\ b\ge0\), incluso sin positividad de \(w\). `of_moments` añade \(w\ge0\), disjunción de \(S,T\), \(x\) natural \(\le d_S\), \(0\le\kappa\le E(xd_T)\), \(E(x^3)\le X_0\), \(E q_{S\cup T}\le C\) y concluye
   \[
   \kappa^3\le X_0(A+C)C .
   \]
   No exige \(S\) admisible ni masa uno.
5. Para primos disjuntos \(S,T\) y \(st\le h(W(S)W(T)-r)\), `at_site` da en cada punto natural \(i\) una suma \(\ge hr\) de \(d_S(i)d_T(i)\) al usar sucesivamente \(a+j\) para \(1\le j\le h\). Con \(h\ge1\) natural y pesos de probabilidad en \(I_n\), `pick` da para cada \(a,w\) **algún** \(j\in I_h\) que alcanza \(E(d_Sd_T)\ge r\) con la misma traslación en todos los puntos y ambos conjuntos. En estos dos tipos \(r\) puede ser cualquier real. No se afirma que un solo \(j\) sirva para todas las asignaciones.
6. Para módulos positivos \(U\), certificado de nivel uno sobre \(U,I_n\), \(w\le b,\ b\ge0,\ V\subseteq U,\ 0\le j\le h\) naturales, `charge_shift` acota estrictamente \(E q_V\) de la asignación trasladada por \(C(G_U(a))\), donde \(C(G)=b(h+G)\) usa los huecos **originales**. Tomo en adelante \(h\ge1\), \(S\) admisible, \(T\) primo, \(S,T\) disjuntos, \(S\cup T\subseteq U\) y \(\kappa\ge0\). Con la condición del punto 5 para \(r=\kappa\), `shift_bound` da para cada \(a\)
   \[
   \kappa^3\le K(s^3,G_U(a)),\qquad K(L,G)=(4bL+8)(A+C(G))C(G).
   \]
7. `cost` es \(K(s^3,G)\). `cost_mono` dice que para \(b\ge0,\ 0\le G\le H\), el coste en \(G\) no supera el de \(H\). `critical` aplica el punto 6 a \(U=B\) y, si \(K(s^3,H)<\kappa^3\), concluye \(G_B(a)>H\) para **toda** asignación \(a\). `by_size` sustituye certificado y tope puntual por \(n>1,\ |B|b\ge1\), manteniendo \(b\ge0\) y las demás hipótesis. No se impone \(H\ge0\) en estos dos criterios. Un valor negativo da una conclusión trivial.

## Variante con recorte

8. `cut` conserva \(d_S\) cuando \(d_S^2\le4s\), incluido el empate, y lo anula en caso contrario. `high` hace lo complementario. `cut_le` y `parts` dicen que la primera parte no supera el grado y ambas suman el grado. Para \(S\) admisible, `removed_squares` da \(\sum_{I_n}\operatorname{high}^2\le2s^2\) y `removed_mass` da \(E(\operatorname{high}^2)\le2bs^2\) con \(w\le b,\ b\ge0\).
9. Para \(T\) primo contenido en \(U\) positivo con certificado y tope como en el punto 6, `support_square` da \(E(d_T^2)\le A+1\). Añadiendo \(S\) admisible, `removed_cross` da \((E(\operatorname{high}\,d_T))^2\le2bs^2(A+1)\). `kept_cross` asegura \(E(\operatorname{cut}\,d_T)\ge\kappa\) si \(E(d_Sd_T)\ge\kappa+\delta\), \(\delta\ge0\) y \(2bs^2(A+1)\le\delta^2\). Este paso aislado no exige disjunción, \(S\subseteq U\) ni \(\kappa\ge0\).
10. `trimmed` cuenta \(\sum_{I_n}F_3(\operatorname{cut})\). `trimmed_eq` lo identifica con la suma de \(F_3(d_S)\) en los puntos con \(d_S^2\le4s\). `trimmedCost` es \(K(L,G)\). `trimmed_bound` recupera las hipótesis del punto 6 con \(r=\kappa+\delta\), las dos condiciones sobre \(\delta\) del punto 9 y
    \[
    \forall c:\mathbb N\to\mathbb N,\quad\operatorname{trimmed}(n,S,c)\le L.
    \]
    Entonces \(\kappa^3\le K(L,G_U(a))\) para cada \(a\). El tope debe servir también para la asignación trasladada elegida en `pick`. `trimmed_cost_mono` extiende la monotonía del punto 7 a \(L\ge0\). `trimmed_critical`, con \(U=B\), las hipótesis de `trimmed_bound` y \(K(L,H)<\kappa^3\), concluye \(\forall a,\ G_B(a)>H\). La cota universal implica \(L\ge0\).

## Escala y resultados finales

Ahora \(P>0\) es real y designa una escala. En los tipos anteriores el nombre `P` podía designar el conjunto de módulos \(U\).

11. `mass_floor` da \(W(S)\ge s/(2P)\) para \(0<p\le2P\) en \(S\). `round_scale` añade \(W(T)\ge1/10\) y \(40Pt\le h\) para obtener la condición del punto 5 con \(r=2s/(80P)\). No se exige \(P<p\).
12. Con \(n>0,\ W(T)\le1,\ t^2\le n,\ b=8/n\), `side_cost` da \(A\le16\). `trim_scale` añade \(1740800P^2\le n\) y da \(2bs^2(A+1)\le(s/(80P))^2\). La constante se lee como \(16\cdot17\cdot80^2\).
13. `cube_scale`, con reales \(0<n\le L\), da \(4(8/n)L+8\le40L/n\). En la escala de `side_cost`, `cost_scale` exige \(s>0,\ n\le L,\ h\le H\le n\) y \(20000000000\,HP^3L\le n^2s^3\). Obtiene \(K(L,H)<(s/(80P))^3\). En efecto \(C(H)\le16H/n\le16\) y \(40\cdot32\cdot16\cdot80^3=10485760000<20000000000\). `power_scale` usa \(n\le s^3\), \(L=s^3\) y \(20000000000\,HP^3\le n^2\) para la versión sin recorte. Estas cotas algebraicas no exigen certificado.
14. `quantitative` y `quantitative_trimmed` fijan \(n,h\) naturales positivos, \(S,T\) disjuntos dentro de \(B\), \(S\) admisible, \(T\) primo, certificado de nivel uno para \(B,I_n\) con \(w(i)\le8/n\) en \(I_n\), y reales \(P>0,H\). Para cada \(p\in S\) se requiere \(p\le2P\). Además
    \[
    1/10\le W(T)\le1,\quad t^2\le n,\quad 40Pt\le h\le H\le n .
    \]
    La primera versión requiere \(n\le s^3\) y \(20000000000\,HP^3\le n^2\). La segunda requiere \(s>0,\ 1740800P^2\le n\) y un real \(L\ge n\) que domine `trimmed` **para toda asignación** y satisfaga \(20000000000\,HP^3L\le n^2s^3\). En ambos casos se concluye
    \[
    \forall a:\mathbb N\to\mathbb N,\qquad
    H<\#\{i\in I_n:\forall p\in B,\ i\not\equiv a(p)\pmod p\}.
    \]
    Esto equivale a por lo menos \(\lfloor H\rfloor+1\) huecos. El paso sin recorte puede rebajar \(r\) a \(s/(80P)\). El recortado reserva la otra mitad para \(\delta\).

## Qué habría que comprobar

Mi ensayo de falsación será buscar un cambio de banda o de asignación, pérdida de un extremo, trueque de un «para todo» por un «existe», o uso de un certificado sin el tope requerido. Las conclusiones son condicionales en datos finitos. Los tipos no construyen esos datos para una sucesión de \(n\), ni suministran una cota mejorada de ternas recortadas. El criterio por cardinal solo daría directamente \(8/n\) si \(|B|\ge n/8\). Incluso en `quantitative`, \(s>0\) y la admisibilidad fuerzan \(P>n^{9/25}/2\), así que el presupuesto solo admite \(H<(8/20000000000)n^{23/25}\). No se obtiene aquí por sí solo un resultado asintótico para todas las bandas o un exponente entero. Concluyo la primera fase en la interpretación de las 37 firmas y 16 premisas, sin juicio todavía sobre su correspondencia con el objetivo externo.
