o declara correctamente («La deducción por (4) no cubre toda la escala de (1)»).

**(17) por bloques.** La descomposición es legítima. Para cada $x\in Y_0$ con $D_C(x)=d$, los índices $d_p(x)$ recorren exactamente $0,\dots,d-1$ al ordenar por primos crecientes; como $\theta_i$ es **constante** en $i$ dentro de cada régimen ($\ell_i$ no depende de $i$ en ninguno de los dos, pese a la notación), la sucesión $k_j$ es única y el cargo total del punto es $\sum_{j<d}k_j\in[\mathbf 1_{d>0},\,\mathbf 1_{d>0}+2\eta]$. El exceso se acota por $2\eta D_B$ y $ED_B\le2$. La monotonía $G_{i+1}\le G_i$ permite cargar el peso del **primer** acierto. Los errores por bloque son no negativos y suman $O_a(\eta+r_0)+o(1)$. ✔

**Iteraciones.** (18): $\bigcup_i(Y_i\setminus Y_{i+1})=Y_0\setminus Y_*$ son disjuntos, $G_i(D_B)\le D_B$, y añadir $v\le E(\mathbf 1_{Y_*}D_B)$ da el $1+s_C$. (19): $(1+s_{C_i})v_{i+1}\le v_i+e_i$ con factores $\le1$, $\prod(1+s_{C_i})^{-1}=e^{-s_C}+o(1)$ por $\max_i s_{C_i}\ll_a1/L$ (Chebyshev), $v_1\le s_B+o(1)$ y valor final $\ge v$. Ambas cadenas son correctas y no hay pérdida de un logaritmo.

**Cierre.** $h/n=E\mathbf 1_{Y_*}-v$ con $E\mathbf 1_{Y_*}=e^{-s_C}E\mathbf 1_{Y_0}+o_{\mathbb P}(1)$. Esta es la única entrada externa no reprobada aquí, y está dentro de lo aceptado en `alcance.md` (ley conjunta de $(D_H,D_C)$ en $(\sqrt n,n]$ con $H$ hasta la raíz, bajo (1) en cada banda interior). La criba (15) es la (4) de B-163, también aceptada. **Verifico que B-180 no usa el segundo momento de B-163**, cuya extensión a toda la franja está explícitamente no aceptada: es un acierto de diseño y lo confirmo revisando §§3–5 línea a línea.

## 5. Aritmética del corte $0{,}36$: validada de forma independiente

Con $A=1-\log(25/18)=0{,}671495933027964$ y $B=\log2=0{,}693147180559945$, calculé a mano con 12–15 dígitos y control de truncamiento:

- $e^{-t_1}=0{,}978407171316$ para $t_1=0{,}021829365$; $Ae^{-t_1}=0{,}656996436383$; $(B-t_1)/(1+t_1)=0{,}656976437118$; luego $f(t_1)=1{,}9999265\cdot10^{-5}$, es decir $1/50000-f(t_1)\approx 7{,}35\cdot10^{-10}$.
- $f'(t_1)=\frac{1+B}{(1+t_1)^2}-Ae^{-t_1}=1{,}62158-0{,}65700=0{,}96458$, de donde $f(t_2)-1/50000\approx 2{,}30\cdot10^{-10}$ para $t_2=0{,}021829366$.

Esto **reproduce** los márgenes declarados ($>733$ y $>230$ billonésimas; mi 735 frente a 733 es la diferencia esperable por el truncamiento conservador del programa). La monotonía está bien probada: $f'>0\iff A(1+t)^2e^{-t}<1+\log2$, y $(1+t)^2e^{-t}$ crece hasta $t=1$ con valor $(1+\log2)^2/2$ en $t=\log2$, luego basta $A<2/(1+\log2)=1{,}1812$, y $A=0{,}6715$. ✔ La implicación (3) solo necesita el segundo margen, que es una constante fija positiva frente a un $o_{\mathbb P}(1)$.

Comprobé también la identidad con B-163: $e^{-s}(1-\log(25/9)+s)=1/50000$ se resuelve en $s=\log(25/9)-1+2\cdot10^{-5}e^{s}=0{,}02167169$, coincidente con $0{,}021671686$. Y $\log(25/9)-1=0{,}021651248$ es exactamente el exceso de capacidad del `bottleneck-brief`: estas cotas dicen que la masa que puede aprovechar las ofertas no supera el déficit de capacidad más $O(h/n)$. Es una coincidencia estructural, **no** una cota sobre $W$.

## 6. Qué comprueba el verificador finito

Leído el programa (sin ejecutarlo):

- `log_bound` es un encierro correcto de $\log y$ por $2\,\mathrm{arctanh}$ con cola geométrica; `exp_alt` usa paridad del truncamiento. **Las direcciones de redondeo de `thresholds` son rigurosas**: `lhs` mayora $f(t_1)$ (usa $1-a\ge A$, truncamiento par que sobreestima $e^{-x}$, y $c\le\log2$ que minora el sustraendo) y `rhs` minora $f(t_2)$. Las dos comprobaciones son por tanto pruebas, no indicios.
- `finite_coefficients` reconstruye $A\cdot$(coeficientes de $f$) a partir de $e^{-Az/(1-z)}=\sum_i\mathrm{tail}[i]z^i$ con $\mathrm{tail}[i]=\sum_{j\le i}\frac{(-A)^j}{j!}\binom{i-1}{j-1}$; verifiqué esa expansión. El uso de un encierro racional de $e^{-20}$ y la evaluación solo en los extremos son legítimos porque cada $q_d$ es una función de Möbius real del parámetro sin polo en el intervalo (polo en $-19$), luego monótona.
- `inverse_trials` comprueba, para $d\le15$ y tres tasas: la inversión binomial exacta, $q_0=1$, la cola $\ell^2$ truncada, $16/(A-1)^2<\eta$, $\mathbb E[r^Kw_K]=m^dq_d$, $k_0\ge1$, Cauchy–Schwarz, (9), el presupuesto $\sum k_d\le1+2\eta$, el desarrollo por producto independiente para $d\le4$ y la propiedad de prefijos de §4. El `--self-test` desplaza el índice para incluir la fila propia y falla con $d=1$: es el control de fallo adecuado.
- `positions` comprueba, con $n=115$ y primos cuyo producto mínimo $143>n$, que ninguna moneda se repite en dos posiciones de una clase, cuenta los casos $p=q$ como contraensayo, y valida la identidad de la unión muestreada $\mathbb E[\mathbf 1_{\exists}]/\omega=G_\omega(D_B)$, la monotonía $\mathbf 1_{d>0}\le G_{2\omega}\le G_\omega\le d$ y el telescopio de (17)→(19).

**No cubre**, y el informe lo dice: la cota $|w_j|\le\exp(O_\eta(1)/\theta)$ (el punto analítico que hace $M=n^{o(1)}$), la cola de Parseval para $d>15$, Bernstein, el conteo (11), la criba (15) y toda la uniformidad probabilística. `positions` no tiene mutación propia en `--self-test`. Mi juicio: el control es honesto y bien dirigido a los puntos donde un signo o un índice se equivocan fácilmente, pero no es evidencia del teorema.

## 7. Búsqueda de contraejemplos

Probé tres ataques y ninguno prospera.

1. **Concentrar $B$ en $Y_*$** (centro común elegido tras ver todo). Es el caso que haría $E(\mathbf 1_{Y_*}\mathbf 1_{D_B>0})\approx s_B$ y violaría (2). Falla porque, para $p\in C$ que acierta en $x$, ese $x$ no está en $Y_*$: si $B$ evitara sistemáticamente las clases de $C$, las consultas $y_{p,z_p}$ quedarían por debajo del umbral y $p$ caería en la lista, cuya masa está acotada por (10). El mecanismo es coherente y el ejemplo de ajuste del §5 (centro uniforme) cumple (2) con holgura, pues $\frac{s_B}{1+s_C}\ge e^{-s_C}s_B$.
2. **Elegir la familia de máscaras tras ver los menús**, el fallo que el dictamen `tapado` §4 exhibe para B-170 (5). Aquí no hay familia enumerada de máscaras: las listas se indexan por palabras prefijadas y la única información «retrospectiva» es el entero $\lfloor Eg_i/\eta\rfloor$, cuyo rango es $O_\eta(1)$. El ataque no tiene superficie.
3. **Grados libres enormes** (centros con $D_B\gg\log^4 n$, el contraejemplo de B-163 §6 y de B-170 §5). Aquí no hay hipótesis de momento que romper: el peso $G_i(D_B)\le\omega_i^{-1}$ está truncado por construcción y el cargo se hace **una sola vez** por punto. Esta es precisamente la ganancia frente a B-170, y la comprobé en el paso (17).

## 8. Límites respecto a la pregunta original

- (1) **no** se satisface ofreciendo todas las clases: si toda clase está siempre disponible, $\Pr(z\in\mathcal M_p\mid\cdot)=1>\beta_nn/p^2$. El resultado restringe a quien *aprovecha ofertas aleatorias*, no a las asignaciones libres del #688. No se deduce nada sobre exponentes libres y la cota universal sigue en $1/e$. El informe lo declara sin ambigüedad.
- (3) acota $s_C$, no $h$, no $W$ ni el número de cruces. No toca el umbral $W/n\ge0{,}021651248$ del `bottleneck-brief` ni la vía de $J_{\le4}$ de B-154. La coincidencia numérica con $\log(1/c)-1$ es estructural (déficit de capacidad), no una contribución a esa vía.
- Comparación honesta con B-79: en **banda fija**, (5) admite menús polinómicos ($\Pr\le n^{1-b-\xi}/p$) donde B-79 §6 pide $R=n^{o(1)}$, y eso es nuevo. Pero al recortar extremos hacia la franja completa, $b\to1$ fuerza $\xi$ y el tamaño admisible hacia $n^{o(1)}$, de modo que **(5) en la franja completa es sustancialmente la cota de B-79 §6 con $a=0$**, que ya da la misma función $e^{-s}(1+s-\log(25/9))$ y la misma cifra $0{,}021671686$. La aportación genuina para el corte es (2) y su $0{,}021829366$, que mejora el $0{,}062107466$ de B-163 bajo el régimen débil (1) y sin condición de momento.

## 9. Reservas reales

1. **Holgura numérica mínima.** El margen que sostiene (3) es $2{,}3\cdot10^{-10}$. Es una constante fija y basta formalmente, pero la novena cifra de $0{,}021829366$ no tiene resistencia alguna a un retoque de las constantes de entrada. Recomiendo publicar $s_C<0{,}0218294$ (margen $\approx3{,}4\cdot10^{-8}$) y conservar la cifra fina solo como dato del verificador.
2. **Entradas de terceros.** No he podido cotejar `criba_altos/informe.md` ni `ley_altos/informe.md`; acepto (15) y la ley conjunta solo por lo fijado en `alcance.md`. Si el alcance de la ley conjunta en $(\sqrt n,n]$ se revisara, (2) y (5) caen con él. B-170 y su dictamen no son premisas: (10) se reprueba aquí, y lo verifiqué.
3. **Alcance de §4 (notación).** El subíndice de $\theta_i$ y $\ell_i$ sugiere dependencia del bloque, cuando el argumento de (17) **exige** que sean constantes. Es correcto en ambos regímenes pero conviene fijar la notación, porque una futura variante con $\ell_i$ dependiente de $i$ rompería el conteo del primer acierto sin aviso visible.
4. **No cuantificado.** No hay tasa uniforme en $\beta_n$ ni en $\epsilon,\eta,r_0,u-a$; el enunciado es un límite diagonal. Declarado en §1, pero impide encadenar (2) con cualquier resultado que necesite velocidades.
5. **No sumadas.** (3) y la cifra bajo (4) son garantías bajo hipótesis distintas; el informe se abstiene correctamente de combinarlas.

## 10. Clasificación y primer paso siguiente

- **Hipótesis:** (1) en cada banda interior (y (4) para la variante fuerte); $H,B,C$ disjuntos con $B,C$ sobre $\sqrt n$; elección posterior a ver todos los menús.
- **Demostración escrita y verificada por mí:** §§2.1, 2.2, 3.1–3.3, 4 completos, incluidos (6)–(11), (13)–(19) y la monotonía de $f$.
- **Evidencia computacional:** identidades finitas y los dos encierros racionales; el margen $730/230$ lo reproduje a mano.
- **Límites:** nada sobre asignaciones con todas las clases disponibles; nada sobre $W$ ni sobre el $1/e$; (5) en la franja completa no supera a B-79.
- **Primer paso siguiente** (coincido con el informe, y lo concretaría): atacar el obstáculo de (18), es decir, sustituir $G_i(D_B)\le D_B$ por el peso truncado también en el régimen 1, lo que exige controlar $Eg^2$ con $g=\mathbf 1_{Y_*}G_i(D_B)$ sin la ganancia polinómica de (4). Un ensayo discriminante concreto: en una banda fija con $\beta_n$ apenas $o(1)$, decidir si la masa de listas puede absorberse usando $g_i=\mathbf 1_{Y_{i+1}}\min(D_B,M)$ con $M$ fijo —la idea de (A)–(C) del §7 de `tapado`, aquí sin condición de momento—, y comparar con el ejemplo de los $n^{3/5}$ centros, que ya separa las condiciones globales.
