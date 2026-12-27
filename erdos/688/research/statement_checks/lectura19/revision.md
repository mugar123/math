# Informe de revisión B-154 — fase 2 (auditoría)

Versión 21dbfbf6a8d5872763d126de9721789be8913cc4, revisiones 8/3/14. No he ejecutado ni compilado nada; me apoyo en que el orquestador compiló Lean y comprobó el caso finito. Admito como lemas los teoremas importados listados en `premisas.txt`, pero coteje cada tipo con su uso.

## 1. Lo que la fase 1 dejó indeterminado y ahora se resuelve

**`Rows.redundancy`.** `premisas.txt` sitúa `redundancy` en `Erdos688.Rows` y `lost` en `Erdos688.Redundancy`; son los dos símbolos de `tipos.txt`. Luego `lost_le_total` dice: $\sum_{m\in[1,n]}(\deg_S(m)\dot-1)\le\sum_{m\in[1,n]}(\mathrm{total}(m)\dot-1)$. La prueba suma término a término (mismo índice `(List.range' 1 n).toFinset`), usa `degree_mono hs` y `degree_hits … (primes_nodup n)` para identificar `degree (primes n).toFinset = total`. **Correcto**, y la objeción 3 de la fase 1 queda levantada.

**Las tres nociones de primo.** También quedan cerradas: `testPrime_iff`, `prime_iff_isPrime` y `exists_covers_iff_prop` (`(∃a, Covers n a) ↔ Erdos688Prop n (9/25)`) están entre las premisas. La estrictez del extremo inferior es coherente: `Admissible` pide $n^9<p^{25}$, `mem_band` pide $n^u<p$, y `primes_eq_band` las identifica con $u=9/25$, $v=1$.

## 2. Reconstrucción aritmética independiente

*Punto.* `low_degree` con $T=4$ da `coefficient 4` $=16/12=4/3$, luego $jk\le\frac43(j+k-1)$ cuando $j+k\le4$; el máximo se alcanza en $(2,2)$ con igualdad $12=12$. Para $j+k\le1$ ambos lados son $0$ con la resta truncada. `point` es correcto.

*Presupuesto.* Encadenando $3\,\mathrm{low}\le4\,\mathrm{lost}(A\cup B)\le4\,\mathrm{redundancy}$ y `redundancy_le` ($\mathrm{redundancy}+n\le C+h$) se obtiene $3\,\mathrm{low}+4n\le4(C+h)$. Correcto; `low_le_lost` usa `degree_add` con $A\cap B=\emptyset$, legítimo por `hd`.

*Cota con cobertura.* Con `zero_holes` ($h=0$) y $10^9C\le1021651248\,n$:
$$3\cdot10^9\,\mathrm{low}\le 4\cdot1021651248\,n-4\cdot10^9 n=86604992\,n,$$
es decir $\mathrm{low}\le0.0288683\,n$. **La constante cuadra exactamente.**

*Huecos.* Si $1000\,\mathrm{low}\ge29n$ entonces $3\,\mathrm{low}\ge0.087n$ y $4h\ge0.087n+4n-4.086604992n=0.000395008\,n$, o sea $10^9h\ge98752\,n$. **Cuadra**, y el margen del informe ($3\cdot29/4000-21651248/10^9$) es el correcto.

*Franjas.* `split_disjoint` es inmediato por ser `Ioc` contiguos ($n^{0.42}$ pertenece solo a `left`). `split_subset` necesita $1\le n$ para la monotonía en el exponente y lo obtiene de `hn : 1 < n`; los dos casos usan $9/25\le42/100$ y $42/100,57/100\le1$. Correcto. Los literales se elaboran en ℝ (argumentos de `band`), así que no hay división natural.

**No he encontrado ningún error aritmético, de cuantificadores ni de extremos en `CrossCut.lean`.**

## 3. La incompatibilidad real: la hipótesis $h$ no es una condición suficiente, es el problema

Este es el hallazgo de la auditoría, y matiza el encuadre del informe del autor («basta demostrar que…»).

De `eventual_cover_bound`, para $n$ grande y **toda** $a$ que cubra, $1000\,\mathrm{low}\le28.8683\,n<29n$. La conclusión de $h$ es $29n\le1000\,\mathrm{low}$. Luego, eventualmente y para $n\ge1$:

$$h \iff \text{no existe } a \text{ con } \texttt{Covers}\ n\ a,$$

y por `exists_covers_iff_lt_sup` eso es exactamente $\varepsilon_n\le9/25$. La prueba de `eventual_sup_of_low` lo confirma literalmente: obtiene una cobertura, obtiene `hlo` y `hhi` y cierra con `omega`, es decir, deriva $\bot$. **La «reducción» es una equivalencia, no un debilitamiento.** Lo que queda realmente probado de forma incondicional son solo dos desigualdades de incidencias (`low_le_budget` y sus dos corolarios eventuales); todo lo referente a `epsilonFunction` sigue condicionado.

Consecuencia práctica, y aquí discrepo del «siguiente ensayo» propuesto: **(1) no puede verificarse sobre una cobertura real**, porque bajo cobertura es demostrablemente falsa. Cualquier demostración de $h$ ha de ser por reducción al absurdo global; el cálculo heurístico del 61,6 % no describe una cobertura, sino una asignación genérica.

## 4. El margen es de 0,28 puntos porcentuales

He rehecho el cálculo asintótico del informe. Para las franjas fijas, $\sum_x j(x)k(x)=\sum_{p\in A,q\in B}(n/(pq)+O(1))$; el número de parejas es $O(n^{0.99})=o(n)$ y Mertens da el factor $\log(7/6)\log(19/14)=0.1541507\cdot0.3053816=0.0470748$. **Correcto**, y obsérvese que ese total **no depende de $a$**: la pregunta es solo qué fracción vive en grado conjunto $\le4$.

- $h$ exige una fracción $\ge 0.029/0.0470748=61.604\%$.
- `eventual_cover_bound` prohíbe, bajo cobertura, pasar de $0.0288683/0.0470748=61.325\%$.

El contraargumento entero descansa sobre **0,28 puntos porcentuales (0,45 % relativo)**. Además la constante $1.021651248\ge\log(25/9)=1.0216512475$ es prácticamente insuperable: $\lceil n/p\rceil\le n/p+1$ y $\pi(n)=o(n)$, de modo que no hay holgura por ahí. Toda la holgura disponible está en el umbral $T$ y en los extremos $u,v$ de las franjas, no en la capacidad.

## 5. Observaciones menores

- El informe atribuye $3J+4n\le4(C+h)$ a `Rows`; es `CrossCut.low_le_budget`, que usa `Rows.redundancy_le`. Imprecisión de atribución, no de contenido.
- `eventual_holes` es redundante dada `eventual_cover_bound` + `zero_holes`; no aporta a la cadena hacia el limsup, como ya notó la fase 1.
- `limsup_of_split` se sigue de `limsup_of_low` por `split_disjoint`/`split_subset`; su hipótesis es estrictamente más fuerte y sigue abierta.
- Sigue sin existir **ninguna cota inferior** para `epsilonFunction`; la conclusión $\limsup\le9/25$ es compatible con el valor basura $0$. Esto no es un defecto de las pruebas, pero debe constar en cualquier promoción de estado.
- El contraste finito $n=17$ es coherente: $17^{9/25}\approx2.77$, luego $3,5,7,11$ son admisibles; con todas las clases $=1$ solo $x=1$ tiene $j=k=2$, `low` $=4$ y la igualdad puntual $12=12$. Ilustra la saturación de `point`, no una cobertura.

## Dictamen

**Formalización correcta; encuadre del informe demasiado optimista.** Los once enunciados de `CrossCut.lean` son coherentes con sus pruebas y con los tipos importados; la aritmética de las constantes $86604992$, $98752$ y $1021651248$ es exacta; la objeción pendiente de la fase 1 sobre `Rows.redundancy` queda resuelta. Lo realmente probado es: (i) $3\,\mathrm{low}+4n\le4(C+h)$ para todo $A,B$ disjuntos dentro de `primes n`; (ii) bajo cobertura y para $n$ grande, $\mathrm{low}\le0.0288683\,n$; (iii) su contrapositiva en términos de huecos. **Nada incondicional sobre $\varepsilon_n$.** La hipótesis $h$ es equivalente a la tesis, de modo que B-154 **no reduce** el problema: lo reformula en el lenguaje de incidencias, con un margen de 0,45 % relativo.

## Paso siguiente

Antes de buscar (1), formalizar o al menos calcular por escrito la **optimización conjunta sobre $T$ y sobre los extremos $u,v$**: con `coefficient T = T²/(4(T-1))` ($T=3\Rightarrow9/8$, $T=5\Rightarrow25/16$), comparar en cada caso el techo bajo cobertura, $\frac{\mathrm{coefficient}\,T}{T-1}\cdot\!$(exceso de capacidad)$\,\cdot n$, con la masa total $n\log\frac{v_1}{u_1}\log\frac{v_2}{u_2}$ de la partición elegida, y decidir si algún $(T,u,v)$ abre un margen mayor que los 0,28 puntos actuales. Si ninguno lo hace, la vía del corte de grado está agotada y debe registrarse como obstrucción, no como hipótesis abierta.
