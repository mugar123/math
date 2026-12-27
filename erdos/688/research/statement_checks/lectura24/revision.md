# Revisión independiente B-194 · Fase 2 (tipos y demostraciones)

Revisor B-194 (segunda fase), 26 de diciembre de 2026. Copia `6440168365cf…`, creada de `a02ea372…` sobre base `77a060a0…`, versiones 37/6/60. No ejecuté comandos, no compilé, no verifiqué huellas ni axiomas por mi cuenta: todo lo que sigue es reconstrucción matemática a mano sobre los textos suministrados.

## 1. Qué releí entero y qué tomo de premisas

Releí íntegros, con sus demostraciones, los doce módulos `RecoverScore`, `RecoverChoice`, `RecoverMix`, `RecoverStop`, `RecoverRows`, `RecoverBound`, `RecoverTransfer`, `RecoverField`, `RecoverExtend`, `RecoverCeiling`, `RecoverDeficit`, `RecoverCriterion`; el informe B-194; la lectura ciega de fase 1; y las partes de B-190 (§§1–5, §7.1–7.2), de su dictamen (§§2–6) y del alcance que intervienen en la aplicación.

Tomo como ya verificadas por sí mismas, sin rehacerlas: las premisas aritméticas de `OverlapKernel`/`OverlapMoment`/`OverlapSync` (`off_row`, `hit_sum`, `together_round`, `cross_lower`, `diag_cost`) y las estimaciones escritas previas de B-190 ((1)–(4), el lema de muestreo y su concentración, el coste polinómico por palabra, Mertens con error). De esas premisas sí rehice **cómo se consumen**: signos, instanciaciones de subconjunto y dirección de cada desigualdad.

## 2. Dictamen

Los doce módulos son internamente correctos en todo lo que pude reconstruir, y el informe B-194 describe sus enunciados con fidelidad. La lectura ciega de fase 1 es exacta en su álgebra; corrijo o preciso cuatro puntos, ninguno de ellos un error matemático de las fuentes. No encuentro contraejemplo. La aplicación escrita a B-190 §7.1 es correcta bajo los insumos escritos que indico en §6.

## 3. Cotejo del informe de fase 1 contra las pruebas

Rehice y confirmo: `charge_sq` (casos $d=0$ y $d\ge1$), `point_score`, `score_identity` y las dos ramas de `score_bounds` (la superior consume `hg`); `two_anchors`, cuya forma equivalente $(2+f-d)^2+d(z+2-d)\ge0$ es la que reconstruyó la fase 1, con `hz` provisto exactamente por `omit_two`; la contabilidad de errores $4e\to6e\to12e$; `dist_chain` como el reparto $(1+t,1+1/t)$ con $t=5$; `dist_scale`, donde la forma cuadrática diagonal se cancela vía `diag_cost P A r 1` y los redondeos se agrupan exactamente en $(|P|+r|A|)^2$; `dist_ratio` (el término $n(w_P-rw_A)^2$ se anula por `hw`); `field_energy` y `deficit_reverse`, cuya reducción a $r^2[\sum\text{field}^2+\text{cost}+\text{mean distSq}+n\,d_A]\le n w_P^2+r^2|A|^2$ es literalmente la fase 1; `vertex_polar` (la desigualdad puntual es $v\cdot u\le v\cdot D$ con $v\ge0$ y `charge_le_degree`); `charge_erase` y `gain_ceiling`.

Confirmo también las lecturas de enunciado: `Best` compara contra **toda** `b : ℕ → ℕ` gracias a `gain_reduce`; `recover_five` fija el índice antes de cuantificar sobre `a` y pierde `distSq`; `recover_prefix` da factor $\ge15$ en $r=5/3$; `subfamily_bound` descarta $|S|\,r|A|\ge0$ y solo se debilita; `deficit_criterion` (iii) es incondicional respecto de muestreo y parada, y (ii) minimiza sobre **todo** $z:\mathbb N$, no solo $z<p$.

Dos observaciones de la fase 1 quedan resueltas a favor de las fuentes:

- **`weight ≤ 1`.** Es correcto que `test_upper` es el único consumidor, y en fase 2 se comprueba que todas las cadenas lo instancian en $A$: `field_fit` llama a `recover_mean` con la familia $A$, y `RecoverExtend`, `RecoverDeficit` y `RecoverCriterion` arrastran `hs : weight A ≤ 1` junto con `Sampled`/`RowsBound`/`Stationary` sobre $A$. Que `weight P = r·weight A` pueda exceder 1 no toca ningún paso.
- **`deficit_certificate` con `2 ≤ r`.** Confirmado: la hipótesis solo se usa a través de `hr₀ : 0 ≤ r` (para `score_bounds`), y `deficit_reverse` no pide signo alguno sobre $r$. Con $r<2$ el sumando $r(r-2)\,\text{cost}$ del lado izquierdo es negativo y la desigualdad sigue siendo cierta. Es hipótesis más fuerte de lo necesario, como se sospechaba.

## 4. Correcciones y precisiones a la lectura ciega

1. **Vacuidad con lote degenerado (§4 de la fase 1).** Con `T.ids = ∅` se tiene `total ≡ 0`, luego `Stationary` es trivial y `Sampled` se reduce a `together n P P a ≤ e` (más la condición estructural, vacía). Ese conjunto **no** es en general vacío: cualquier perfil sin coincidencias en $[1,n]$ lo cumple ya con $e=0$. Por tanto `recover_five`, `recover_prefix` y la cláusula (iv) no se vuelven «vacuamente verdaderas»; se vuelven *débiles*, dominadas por $2|P|^2+12e$. La conclusión práctica (régimen útil solo si $|P|^2\ll$ pérdida) sí es correcta.
2. **`off`, `hit`, `cross` no son material residual.** En las fuentes completas `off` sostiene `off_row`, `off_sum`, `off_hit` y es el vehículo de `gain_ceiling`; `hit` aparece en `pay_split`, `unmarked_sum` y `gain_ceiling`; `cross` es el objeto de `cross_lower`, consumido por `dist_scale`. Son portantes, no restos.
3. **«No hay aproximación al óptimo» (§6.3 de la fase 1).** Exacto como lectura de tipos, pero el puente existe fuera de Lean: por el lema de muestreo de B-190 §3, **para cada** perfil (incluido un minimizante) hay una palabra que lo sirve; al minimizar sobre palabras la comparación alcanza el mínimo libre. La carencia es de los tipos, no del argumento.
4. **Cuantificador de `RowsBound`.** La fase 1 no lo señala, pero conviene fijarlo: Lean exige $\forall p\in P,\ \forall z<p$, mientras que la tercera línea de (4) de B-190 se enuncia para todo residuo $0\le z<q$ con $q\in A$. Coinciden tras instanciar $P:=A$; el uso en `test_upper` pasa por `query_reduce`/`gain_reduce` para alcanzar $y\,p$ arbitrario.

## 5. El 7/2, la fórmula del margen, las dos direcciones y los cuantificadores

**El 7/2.** Rehice `deficit_bound`. Promediando `vertex_polar`, usando `pay_mean` y `dist_mean`, y con $r w_A=w_P$ se obtiene la identidad exacta
$2n w_P^2-\text{center }P-r^2\,\text{center }A=n(d_P+r^2 d_A)$,
de donde $2\Gamma\le 6\,\text{allowance}+L_P+(|P|+r|A|)^2+n(d_P+r^2d_A)$. El cierre con $7\,\text{margin}$ equivale a $L_P+(|P|+r|A|)^2\le \text{allowance}$, es decir $(2r-2)L_P+\tfrac{r^2}5(2|A|^2+12e)\ge0$: **ahí y solo ahí** entra `hr : 1 ≤ r`. Además el 7 es óptimo para esta ruta: el término de redondeo $(|P|+r|A|)^2$ entra una vez en `allowance` y otra en la polarización, así que ningún $c<7$ sirve, cualquiera que sea $r$. El margen no tiene holgura decorativa: ambas diagonales son forzadas por la identidad anterior, no un colchón.

**La fórmula del margen.** `margin = allowance + n(diag P + r² diag A)` con `allowance = (2r−1)·lost P + (|P|+r|A|)² + r²(2|A|²+12e)/5`. Verifiqué que $\text{allowance}\le n\,X$ y $\text{margin}\le n\,X$ con el $X$ de B-190 §5 (usando $|A|\le|P|$, $d_A\le d_P$ y $2|P|^2/n\le3R$), de modo que la afirmación del autor «$M$ no excede $n$ veces el $X$ de B-190» es correcta y legitima la comparación $7/2$ frente al $16$ de (13)–(14).

**Las dos direcciones.** Son íntegras y no circulares. Directa: `deficit_certificate` acota $L(b)+\|H-g_b\|^2+r(r-2)E_B$ por $2\Gamma(b)+(|P|-r|A|)^2$ sin muestreo ni parada, para **cualquier** $b$; con `best_exists` se toma $b$ minimizante por primo, que es un perfil legítimo porque `Best` incluye $b_p<p$. Inversa: `deficit_bound` acota $\Gamma(a)$ por $\tfrac72\,\text{margin}$ para toda $a$ admisible, y la minimalidad puntual da $\Gamma(b)\le\Gamma(a)$. La primera recorre todas las palabras, la segunda necesita una sola palabra buena; por eso el mínimo sobre palabras es legítimo en ambos sentidos. Precisión útil: tal como está empaquetado, `deficit_criterion` arrastra `hb : Stationary` y `A ⊆ P` también para la cláusula (iii); para la dirección directa sobre palabras arbitrarias hay que citar `deficit_certificate`, que no los pide.

**Cuantificadores algorítmicos.** Los enunciados con salida independiente del perfil oculto son `recover_five`, `recover_extension`, `recover_prefix` y `deficit_criterion`: en los cuatro el testigo precede al $\forall a$. `recover_mean`/`recover_member` fijan $a$ primero y no son «algorítmicos». Ninguno afirma coste: `best_exists` es existencia clásica sobre `range p` mediante `exists_max_image`. La aritmética de la aplicación ($\gamma_n=\min_{\text{palabra}}\sum_p\min_z\gamma_p(z)/n$) es computable en tiempo polinómico por palabra, pero eso es afirmación escrita.

## 6. ¿Provee B-190 las hipótesis?

Sí, con $e=n\delta$, y el encaje es exacto: `total n T 1 = n\,\mathbb EF`, `together n A A a = n\,C(D_A)`, `lost n A a = n\,w_{D_A}`, y la tercera línea de (4) multiplicada por $n/q$ da literalmente `query ≤ gain + 2e·p⁻¹`. `Stationary` recoge la regla de parada: la derivada de $\mathcal L$ hacia un competidor $y$ es $\mathbb E\sum_\iota F_\iota (f^\iota_y-f^\iota_z)/(2+f^\iota_z)$, y maximizar por primo sobre el producto de símplices equivale a maximizar sobre vértices, de modo que «brecha $\le\delta$ contra el mejor» implica el $\forall y:\mathbb N\to\mathbb N$ de Lean. La mezcla sale del registro de vértices y coeficientes que el algoritmo conserva; `field = G` y `cost = E_B` son entonces las cantidades de B-190 §4.

Un punto que conviene no perder: la cláusula estructural de `Sampled` («masa positiva $\Rightarrow$ grado positivo») **no** está en (4) de B-190. La suministra el hecho de que la palabra se extrae de $D$ (sus dos anclas aciertan, luego $D_A\ge2$ en el soporte) y, en la lectura amplia, la precisión del §3 del dictamen de B-190 sobre cocientes finitos, recogida en el alcance. Lean es aquí deliberadamente más estricto que el texto: la clase de perfiles «servidos» en Lean es algo más estrecha que la de (4), lo cual no afecta a la aplicación (basta una palabra extraída del minimizante) pero sí matiza la afirmación de B-190 §5 de que una misma palabra sirve simultáneamente a muchos perfiles.

La aplicación escrita de §4 del informe es correcta: con prefijo tal que $r\to r_0\in(2,\infty)$ se obtiene $w_*\le2\gamma_n+(|P|-r|A|)^2/n$ y $\gamma_n\le\tfrac72[(2r-1)w_*+o(1)]$, bastando $|P|^2/n\to0$, $d_P\to0$, $e/n\to0$ y $r$ acotado. El viaje de ida y vuelta da $7(2r-1)$, algo peor que el $12r-5$ de (18), a cambio de no filtrar palabras por norma ni por coste: el intercambio está correctamente descrito.

## 7. Prefijo y estados de parada

`A` nunca se usa como prefijo: entra solo por `A ⊆ P` (en `dist_scale`/`dist_ratio` vía `cross_lower` con ambiente $P$, en `deficit_bound`, `subfamily_bound` y `deficit_criterion`) y por `r·weight A = weight P`. `deficit_certificate` y `deficit_reverse` no piden ni siquiera la inclusión. La estructura de prefijo es, pues, un insumo del texto (Mertens, $r\to r_0$), no de la formalización. Los estados de parada se usan siempre sobre $A$ y nunca sobre $P$, coherentemente con que las consultas también son sobre $A$; `omit_two` tolera anclas repetidas o ajenas a $A$. No veo uso incorrecto en ninguno de los dos frentes.

## 8. El §6 del dictamen de B-190 y el texto final

El alcance de B-190 deja el §6 del dictamen fuera de lo aceptado, «pendiente de otra revisión» y a contrastar con B-194. En fase 2 puedo afirmar que B-194 formaliza su lema clave —el techo por clase $\langle\Psi,X_{q,z}\rangle\le s/q+r|A|/n$, que es exactamente `gain_ceiling`/`deficit_nonneg`— y lo usa por otra ruta: en vez de polarizar con (9) y restar el techo sobre $P\setminus T$ (lo que obliga al sumando $2r|A||P\setminus T|/n$), suma déficits no negativos sobre $S\subseteq P$ y no paga nada por el complemento. El resultado supera al §6: constante $7/2$ frente a $6$, y sin la dependencia de (9). El crédito que da el informe («la idea de retirar una etiqueta antes del resto chino… del revisor de B-190») es ajustado. La constante 6 del §6 sigue sin formalizar y queda superada en uso.

## 9. Qué cubre Lean y qué no

Cubierto por los módulos: todas las identidades y desigualdades finitas anteriores, incluidas $7/2$, `allowance`, `margin`, el certificado y el criterio. **No** cubierto, y por tanto dependiente de insumos escritos: la existencia de $T$, $B$, $e$ con las tres propiedades (lema de muestreo y terminación del ascenso), el coste polinómico y el número de palabras, toda la asíntota ($r\to r_0$, $|P|^2/n\to0$, $d_P\to0$, Mertens), el puente entre `lost` y huecos no cubiertos ($\#\text{no cubiertos}=n-\sum\deg+\text{lost}$) y la comparación de capacidad que traslada $\liminf w_*>0$ al $\#688$, y cualquier cota inferior positiva de $\gamma_n$. La observación de la fase 1 de que el extracto mide redundancia y no huecos sigue siendo la delimitación correcta.

## 10. Primer paso siguiente

Antes de intentar la separación positiva uniforme, formalizar el puente escrito $\;n+\text{lost}=\sum_{m}\deg+\#\{m:\deg=0\}$ sobre `interval n`, que es elemental y convertiría `subfamily_bound` en una afirmación sobre cobertura; y, en paralelo, reemplazar `2 ≤ r` por `0 ≤ r` en `deficit_certificate`, cambio que las pruebas ya admiten tal como están escritas.
