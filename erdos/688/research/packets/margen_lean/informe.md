# B-187 · De una condición finita sobre listas a una cota del exponente

Orquestador, 26 de diciembre de 2026. Base `424f01f60ac84ac344467fff0bd162be85650193`, copia `cf8b1c41998d35c50e4108f1dfb024b0540859ec`, versiones 28/6/47. El objetivo es aislar el requisito combinatorio de [B-171 (13)](../ofertas_fijas/alcance.md) sin añadir al teorema final ninguna estimación asintótica como hipótesis.

## 1. Qué afirman los resultados

Se fijan $u=37/100$, $v=99/200$, $\sigma=1/300$, $P_n=\{p\text{ primo}:n^u<p\le n^v\}$, $s=\log(v/u)$ y $\alpha=n^{-\sigma}$. El grado $D_A(x)$ de una elección de clases en $A\subseteq P_n$ cuenta los primos que aciertan en $x$. Ponemos $B(j)=\binom{\max(0,j-1)}2$.

La propiedad [Lists](../../../MenuData.lean) para $n,d$ es la existencia de una familia de listas $M_p\subseteq\{0,\ldots,p-1\}$, $|M_p|=\lfloor\alpha p\rfloor$ por primo de $P_n$, con
$$
 d\sum_{x=1}^{n} B(D_A(x))\le n\alpha^3
 \quad\text{para todas las partes }A\subseteq P_n,\quad
 \sum_{p\in A}1/p\le 3\alpha/10,                                             \tag{1}
$$
y para toda elección de **una** clase de $M_p$ por primo de $A$. La condición de masa restringe las partes en (1). Se puede omitir cualquier primo. Las listas son fijas para todas las elecciones a un mismo tamaño. En Lean se usan funciones totales de naturales y las condiciones solo se imponen en los primos que intervienen.

Sean $g_d=s^2/2-1/d$ y $\tau_d=\exp(-1-g_d)$. Para $d>0$ con $\tau_d<u$, [limsup_le_threshold](../../../MenuCapacity.lean) da
$$
 \big(\forall n\ \text{suficientemente grande, Lists}(n,d)\big)
 \quad\Longrightarrow\quad
 \limsup_n \varepsilon_n\le \tau_d .
$$

[MenuTarget](../../../MenuTarget.lean) contiene las consecuencias siguientes.

| Teorema | Hipótesis sobre las listas | Conclusión |
|---|---|---|
| `bound24` | (1) con $d=24$ para todo $n$ grande | $\limsup\varepsilon_n<0{,}3676258$ y $\limsup\varepsilon_n<1/e$ |
| `bound49` | (1) con $d=49$ para todo $n$ grande | $\limsup\varepsilon_n<0{,}3598931$ y por tanto $<0{,}3599$ |
| `holes49` | (1) con $d=49$ en el tamaño considerado | Para todo $n$ suficientemente grande en que se cumpla (1), quedan más de $297n/10^6$ huecos a corte $9/25$ en cada asignación libre |
| `translated49` | Solo el rango y tamaño de cada lista | Para todo $n$ suficientemente grande, cada asignación con a lo sumo $297n/10^6$ huecos a corte $9/25$ fuerza una violación estricta de (1) con $49$ en **cada** familia de listas |

La última conclusión da más que la negación de (1). Para cada familia existe un entero $0\le j< H=\lfloor n^{199/200}\rfloor+1$ que sirve simultáneamente para todos los primos de la parte elegida. En el primo $p$ la clase testigo es $(a_p+j)\bmod p$ donde $a$ es precisamente la asignación con pocos huecos. La suma que viola (1) se evalúa en el intervalo entero $[1,n]$. Se permite que las listas dependan de $a$ y que $j,A$ dependan de las listas.

**No se ha demostrado la existencia de las listas de (1).** Las conclusiones sobre el exponente son condicionales. La afirmación para toda familia desde pocos huecos no necesita suponer que las listas sean buenas.

## 2. Cómo se hace desaparecer el margen de la hipótesis

[MenuData](../../../MenuData.lean) da $p q\le H$ para todos los primos de la banda, incluidos los iguales, y $n^9<p^{25}$, $p\le n$. Se elige $H$ una unidad por encima del suelo para facilitar la desigualdad inferior sin perder $H/n\to0$. Usamos $Q=n^v$, $a=\alpha$, $r=1-n^{-(u-\sigma)}$ y $m=3a/10$. Cada densidad está en $[ar,a]$ porque $a r=a-n^{-u}$, y el tamaño de lista es a lo sumo $aQ$. En [B-181](../criba_lean/informe.md) se toma $c=40$ para controlar el exceso de masa, distinto del exponente de cobertura. Es admisible eventualmente, pues $40s<39\cdot 3/10$.

Para comprobar el margen de [B-177](../promedio/informe.md) supongamos por el momento que la pérdida de una elección libre es a lo sumo $nw$. Escribimos $N=|P_n|$, $s_n=\sum_{p\in P_n}1/p$, $\Delta=\sum_{p\in P_n}1/p^2$, $F=2+8\pi^2$, $k=1/d$. Usamos los parámetros
$$
 t=H/n,\quad y=N^2/(na^3),\quad z=Q^2/H,\quad e=\Delta/a^2.
$$
[MenuScale](../../../MenuScale.lean) demuestra que la desigualdad siguiente implica el margen requerido al multiplicar por $Hna^3>0$.
$$
 k+y+\frac{40^2 F e}{2}+
 \sqrt{(s_n^2/2+a^3y/2)yF(1+z)}
 <
 \left(\frac{s_n^2-a^2e}2-\frac{t s_n^2}2-\frac{3a^3y}2-w\right)(r^2-z)r.      \tag{2}
$$
[MenuLimits](../../../MenuLimits.lean) prueba $s_n\to s$, $r\to1$ y $a,t,y,z,e\to0$. La identidad exacta $na^3=Q^2$ exige usar $N=o(Q)$, pues la desigualdad $N\le Q$ por sí sola no bastaría. Se aplica [BandLimit](../../../BandLimit.lean) con la lista de primos de la banda. Las cotas auxiliares son $z\le n^{-1/200}$, $t\le n^{-1/200}+1/n$ y $e\le n^{2\sigma-u}s_n$. La diagonal se estima con [diag_small](../../../AnchorPair.lean).

El lado izquierdo de (2) tiende a $k$ y el derecho a $s^2/2-w$. Para cada $w<g_d$ fijo, [MenuMargin](../../../MenuMargin.lean) verifica (2), $z\le r^2$ y el margen de masa para todo $n$ grande. El tamaño a partir del cual vale el resultado no depende de la elección de las listas ni de las clases.

## 3. Pérdida, huecos y exponente

[MenuLoss](../../../MenuLoss.lean) combina la parte anterior con [loss_forced](../../../SieveConclusion.lean). Para cada $w<g_d$, en todo $n$ grande la hipótesis (1) fuerza una pérdida estrictamente superior a $nw$ en la banda. Para cada corte $0<c\le u$, al añadir el resto de los primos de $(n^c,n]$ la pérdida no disminuye. Si $h_n$ cuenta los huecos en esa banda completa, la [cuenta de incidencias](../../../BandLoss.lean) da
$$
 n+\text{pérdida}\ \le\ \sum_{n^c<p\le n}\lceil n/p\rceil+h_n .
$$
Por [tendsto_band_ceil](../../../BandLimit.lean) la suma dividida por $n$ tiende a $\log(1/c)$. Dado $h<1+g_d-\log(1/c)$ se escoge $w$ entre $h+\log(1/c)-1$ y $g_d$. Se obtiene $h_n>nh$ bajo (1). En la dirección inversa $h_n\le nh$ da la pérdida a lo sumo $nw$ en la banda de las listas, lo que permite aplicar [menu_shift](../../../SieveConclusion.lean) a cualquier familia. Son [holes_eventually](../../../MenuCapacity.lean) y [translated_necessary](../../../MenuTarget.lean).

Cuando $\tau_d<c\le u$ se puede tomar $h=0$. Se excluye la cobertura en ese corte y por monotonía se usa [sup_le_of_no_cover](../../../RealBridge.lean) para el supremo, aun si el conjunto de exponentes que cubren es vacío. Escogiendo $c$ estrictamente entre $\tau_d$ y el menor de $u$ y un supuesto límite superior mayor se obtiene la conclusión.

## 4. Certificados y falsaciones

[MenuNumber](../../../MenuNumber.lean) usa cinco sumandos de la serie impar de $\log((1+x)/(1-x))$ con $x=25/173$ y trece términos del exponencial. Todo el redondeo en las desigualdades estrictas se certifica con racionales. Se obtiene
$$
 s>0{,}29105475,\quad g_{24}>0{,}00068976,\quad g_{49}>0{,}02194827,\qquad
 \log(25/9)<1{,}02165125.
$$
La última línea deja más de $0{,}000297$ para huecos con el factor 49. Se mantuvo la dirección estricta en (2), en la pérdida y en la conclusión para las ternas. Tomar $w=g_d$ daría igualdad en el límite de (2) y no permitiría aplicar la prueba. Otra prueba de sensibilidad es sustituir $N=o(Q)$ por $N\le Q$ y usar $y=1$ en el margen, lo que hace imposible el resultado. Omitir el tope de (1) tampoco da las conclusiones de exponente.

## 5. Reproducción del autor

Ocho módulos comprobados en orden de dependencia con Lean 4.36.0 y avisos como errores, usando las bibliotecas de la integración y un directorio aislado para las salidas. Se corrigieron las declaraciones de las constantes reales y cuatro pasos de simplificación de los límites. Las 45 consultas de axiomas dieron solo los axiomas estándar. Para reproducir la comprobación en el proyecto integrado se usan los comandos siguientes.

```sh
lake build MenuTarget
for m in MenuScale MenuData MenuLimits MenuMargin MenuLoss MenuCapacity MenuNumber MenuTarget
do
  lake env lean -DwarningAsError=true "$m.lean" || exit 1
done
```

La comprobación externa de axiomas y la lectura independiente de los tipos se efectúan por separado en la integración. Las cifras de esta prueba se refieren al límite superior y a afirmaciones eventuales. No se calcula un primer tamaño a partir del cual se puedan usar.
