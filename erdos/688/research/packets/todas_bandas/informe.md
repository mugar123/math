# B-220 · El presupuesto de redondeo de la banda alta y la escala $n/\log n$

**Autor:** productor `todas_bandas`. Copia `ed8654886fd104af173be3df69ae87719f291e0e`, base `b81c7463d7c896fa1b36cb570940fb94e4adb5cf`, versiones 55/8/90. Argumento escrito para revisión independiente.

**Lectura.** Leí íntegras las seis fuentes adjuntas (obstáculo actual, B-196 alcance, B-210 informe, B-211 alcance e informe, B-87 informe) y las instrucciones. No consulté material citado indirectamente (rondas 3, 5 y 8, B-72, B-102, B-146, B-150, B-154, dictámenes): la lectura de esas dependencias es **parcial**. No ejecuté ningún comando ni verificador; todas las cifras de abajo son aritmética escrita, marcada como pendiente de control finito en §7. No uso en ningún paso el resto chino para parejas de producto mayor que $n$.

## 1. Una identidad exacta de capacidad, con el redondeo explícito

Sea $I=\{1,\dots,n\}$, $P$ un conjunto de primos, una clase $a_p\in\{0,\dots,p-1\}$ por cada $p\in P$, $D(x)=\#\{p: x\equiv a_p\ (p)\}$, $U=1_{D>0}$, $g=(D-1)_+$, $W=\sum_{x\in I}g(x)$ y $V=\#\{x\in I: D(x)=0\}$ (huecos).

Escribo $n=q_pp+r_p$ con $0\le r_p<p$, de modo que $\{n/p\}=r_p/p$. El cardinal exacto de la clase en $I$ es
$$\ell_p=\#\{x\in I: x\equiv a_p\ (p)\}=q_p+\eta_p,\qquad \eta_p=\mathbf 1[1\le a_p\le r_p]\in\{0,1\},$$
pues para $a_p=0$ la clase son los múltiplos de $p$ ($q_p$ elementos), para $1\le a_p\le r_p$ el último término es $a_p+q_pp\le n$ y para $r_p<a_p<p$ no lo es. Hay exactamente $r_p$ residuos «largos».

Como $\sum_x D=\sum_p\ell_p$ y $\sum_x D=(n-V)+W$, se obtiene sin ningún error:

> **Teorema 1 (identidad de capacidad con redondeo).** Para toda elección,
> $$\boxed{\;W-V=n\Big(s_P-1\Big)+\Phi,\qquad s_P=\sum_{p\in P}\frac1p,\quad \Phi=\sum_{p\in P}\big(\eta_p-\{n/p\}\big).\;}$$

Es una identidad entre enteros y racionales, válida para todo $n$, todo $P$ y toda asignación, sin hipótesis de bandas ni de tamaño de $pq$. Reemplaza a la desigualdad del obstáculo actual («capacidad $\le(-\log c+o(1))n$»): el término $\Phi$ es exactamente lo que ese $o(1)$ oculta, y **tiene signo variable y está bajo control del adversario**.

## 2. El presupuesto de redondeo vale $\gamma\,n/\log n$

Sea $P=\{p: n^c<p\le n\}$, $0<c<1$ fijo. Por la forma fuerte de Mertens (con término de error de tipo PNT), $s_P=\log(1/c)+O(e^{-a\sqrt{\log n}})$, de modo que $n(s_P-1)$ en $c=1/e$ es $o(n/\log^A n)$ para todo $A$. **Advertencia para la revisión:** la forma elemental de Mertens, con error $O(1/\log x)$, daría un término $\asymp n/\log n$, del mismo orden que todo lo que sigue; aquí es imprescindible la versión con PNT.

> **Teorema 2.** $\displaystyle\sum_{n^c<p\le n}\{n/p\}=(1-\gamma)\frac{n}{\log n}+O_c\!\left(\frac{n}{\log^2 n}\right)$, y por tanto
> $$-\,(1-\gamma+o(1))\frac{n}{\log n}\;\le\;\Phi\;\le\;\gamma\,\frac{n}{\log n}+O_c\!\left(\frac{n}{\log^2n}\right),$$
> alcanzándose ambos extremos (todas las clases cortas, resp. todas largas). Aquí $\gamma=0{,}5772156649\ldots$

*Prueba.* Parto los primos por $k=\lfloor n/p\rfloor$: en el bloque $p\in(n/(k+1),n/k]$ la función $\{n/p\}=n/p-k$ es monótona de variación total $1$. Para $k\le K=\log n$, sumación parcial contra $\pi(t)=\operatorname{li}(t)+O(te^{-a\sqrt{\log t}})$ da, con error total $O(n\log n\,e^{-a'\sqrt{\log n}})$,
$$\int_{n/(k+1)}^{n/k}\Big(\frac nt-k\Big)\frac{dt}{\log t}=\frac{n}{\log n}\Big[\log\big(1+\tfrac1k\big)-\tfrac1{k+1}\Big]\Big(1+O\big(\tfrac{\log k}{\log n}\big)\Big).$$
Como $\sum_{k\ge1}\big[\log(1+1/k)-1/(k+1)\big]=\lim_K\big[\log(K+1)-H_{K+1}+1\big]=1-\gamma$ y los sumandos son $\asymp k^{-2}$, el factor logarítmico de error y la cola $k>K$ aportan $O(n/\log^2n)$; los primos con $k>K$, es decir $p\le n/K$, son a lo sumo $\pi(n/\log n)=O(n/\log^2 n)$ en número y contribuyen $\{n/p\}\le1$ cada uno. $\square$

Dos consecuencias de localización, inmediatas de la última frase de la prueba:

* **El presupuesto vive arriba del todo:** $\Phi=\sum_{p>n/\log n}(\eta_p-\{n/p\})+O(n/\log^2n)$. Los primos de la banda inferior $(n^c,\sqrt n]$ aportan a $\Phi$ a lo sumo $\pi(\sqrt n)=O(\sqrt n)$: **son irrelevantes para el redondeo**.
* Los primos de $(n/2,n]$, que son $\sim n/(2\log n)$, tienen media de $1-\{n/p\}$ igual a $2-2\log 2=0{,}6137\ldots$, luego aportan $\approx 0{,}307\,n/\log n$, **más de la mitad del presupuesto total**. Para ellos $\eta_p=1$ significa literalmente que la clase es un par $\{a_p,a_p+p\}$ con $a_p\le n-p$, en vez de un punto suelto.

## 3. Respuesta al objetivo en el corte crítico

Tomo $c=1/e$ (o, mejor, $y_n$ con $\sum_{y_n<p\le n}1/p=1$), de modo que $n(s_P-1)=o(n/\log^2n)$.

> **Corolario 3.** En el corte crítico, si la asignación **cubre** $I$ ($V=0$), entonces
> $$W=\Phi\le \gamma\,\frac{n}{\log n}\,(1+o(1))=0{,}5773\ldots\frac{n}{\log n}.$$
> En particular $\#\{x:D(x)\ge2\}\le W\le\gamma n/\log n$: la cobertura es una **partición de $[1,n]$ salvo a lo sumo $0{,}578\,n/\log n$ puntos**, y además $W_A+W_T+|U_A\cap U_T|\le W$, luego cada uno de esos tres sumandos —en particular el coste $M$ de B-210— está acotado por $\gamma n/\log n$.

Esto responde la pregunta del encargo con un **no** preciso: una cobertura al corte $1/e$ no sólo no exige pérdida de orden $n$, sino que la **prohíbe**; su pérdida es exactamente el superávit de redondeo, de orden $n/\log n$ y nunca mayor. La dicotomía correcta no es «$W=o(n)$ frente a $W\asymp n$», sino «$W\le\gamma n/\log n$ frente a $W>\gamma n/\log n$». La normalización por $n$ del obstáculo actual es ciega a toda esta escala.

El reverso es la ganancia programática: **basta forzar $W\ge(\gamma+\varepsilon)n/\log n$**, o $M\ge(\gamma+\varepsilon)n/\log n$, uniformemente en las elecciones, para excluir la cobertura en el corte crítico. Es un objetivo más débil por un factor $\log n$ que el margen $\rho n$ de `FirstMargin`.

**Qué significa y qué no.** Un margen $\rho_n\asymp1/\log n$ corresponde a mover el extremo inferior de la banda en un **factor constante**, no en el exponente: excluiría la cobertura con los primos de $(Kn^{1/e},n]$ para $K$ fijo, pero no da $\limsup\varepsilon_n<1/e$. La implicación de B-210 ($\mathrm{FirstMargin}\Rightarrow\limsup\varepsilon_n\le e^{-1-\rho}$) necesita $\rho>0$ **fijo**; con $\rho_n\to0$ el paso por cortes estrictamente intermedios se degrada y sólo sobrevive el enunciado de corte exacto. No reclamo mejora del exponente.

## 4. Dos casos adversos, refutados por términos distintos de la misma identidad

**(a) Clase cero en todos los primos altos** (falsación exigida por la ficha). Si $a_p=0$ para todo $p>\sqrt n$, entonces $D_T(x)=\#\{p>\sqrt n: p\mid x\}\le1$ para $x\le n$, luego $W_T=0$ **exactamente**: la banda alta es un empaquetamiento perfecto y su unión son los enteros no $\sqrt n$-lisos, de densidad $\log 2$, igual a su propia masa recíproca. Ninguna cota inferior sobre la pérdida interna de la banda alta puede existir. Sin embargo $\eta_p=0$ para todo $p\in T$, de modo que $\Phi\le-\,(1-\gamma)n/\log n+O(\sqrt n+n/\log^2n)$ y el Teorema 1 da, **sin ninguna hipótesis sobre las clases inferiores**:

> **Teorema 4.** Con la clase cero en todos los primos de $(\sqrt n,n]$ y elección arbitraria en $(n^{1/e},\sqrt n]$, hay al menos $(1-\gamma+o(1))\,n/\log n=0{,}4227\ldots n/\log n$ huecos, para todo $n$ grande.

**(b) Banda alta centrada.** Si todas las clases de $T$ pasan por un punto común $x_0$, $W\ge D_T(x_0)-1=|T|-1=(1+o(1))n/\log n>\gamma n/\log n$: el Corolario 3 excluye la cobertura, con margen $(1-\gamma)n/\log n$. Lo mismo vale si hay $j$ centros con $j\le(1-\gamma-\varepsilon)n/\log n$, pues $W_T\ge|T|-j$.

**Comparación pedida.** Centrar la banda alta cuesta exactamente $|T|-j$ en el término $W$; no centrarla (clase cero) cuesta $(1-\gamma)n/\log n$ en el término $\Phi$. **Los dos extremos mueren a la misma escala pero por sumandos distintos de la identidad**, y el único régimen superviviente exige simultáneamente empaquetamiento casi perfecto *y* mayoría de clases largas: $\sum_{p\in T}\eta_p\ge\sum_{p\in T}\{n/p\}+W$, es decir, al menos $(1-\gamma+o(1))|T|$ de las clases altas deben elegirse en el intervalo aritmético $[1,\,n\bmod p]$.

Esta última es la **condición adicional** que la casi partición impone arriba de la raíz, y es un test nuevo: no se deduce de ningún enunciado sobre el coste de la banda inferior (que aporta $O(\sqrt n)$ a $\Phi$), depende de los residuos $n\bmod p$ y no de las clases inferiores, y no es un promedio sino una restricción exacta de conteo.

## 5. Diferencia frente a B-211 y a B-210

B-211 trabaja en bandas **estrictamente interiores** a $(1/e,1/2)$ con $u_0>1/3$; sus estimaciones (1), (2), (4) y (5) usan que dos clases de primos distintos fijan una clase módulo $pq$ con $pq\le n^{2v}<n$, es decir, resto chino con error sumable. Para $p,q>\sqrt n$ ese recuento no existe: la intersección es $0$ o $1$ punto y el segundo momento no está acotado (todas las clases altas por un punto dan $E D_T(D_T-1)\asymp n/\log^2n\to\infty$). Mi argumento no toca correlaciones ni mapas afines, no normaliza por $s^2$ y vive por completo en la escala $n/\log n$, invisible para los errores $O(w+\rho)$ de B-211 y para las pérdidas $O(n)$ de B-150/B-154. No es, por tanto, una reexposición ni un cambio de notación de las transformaciones afines de los grados inferiores.

Frente a B-210: su identidad y su cota $\beta W\le C(r)M+E_r/2$ se formulan con sumas enteras y son compatibles con el Teorema 1; lo que añado es el lado **derecho** de la cadena, es decir, el techo exacto de $W$ en una cobertura, con el término de redondeo que su «capacidad nominal» absorbe en el $o(1)$.

## 6. Separación de escalas: una advertencia cuantitativa

$-1-\log(0{,}36)=0{,}0216512475319814\ldots$ y la constante usada en el obstáculo y en B-210 es $0{,}021651248$; el margen es $4{,}680\cdot10^{-10}$. Por el Teorema 2, el término de redondeo es $\gamma/\log n$ por unidad de $n$, y $\gamma/\log n<4{,}68\cdot10^{-10}$ exige $\log n>1{,}233\cdot10^{9}$. El enunciado «para todo $n$ suficientemente grande» es correcto, pero el umbral es astronómico y, sobre todo, **ningún control finito ni formalización puede tratar ese $o(1)$ como despreciable**: para la holgura «$>4n/10^{10}$» de `FirstTarget` el umbral sube a $\log n>8{,}5\cdot10^{9}$. Sugiero registrar $\gamma n/\log n$ como término explícito en esos enunciados.

## 7. Pasos que requieren revisión y controles finitos sugeridos

Requieren segunda lectura: (i) el uso de Mertens con error de tipo PNT en §2, insustituible por la versión elemental; (ii) la sumación parcial por bloques $k\le\log n$ y el control de la variación total, que es donde podría esconderse un $n/\log n$ parásito; (iii) la identificación $\#\{$residuos largos$\}=r_p$ incluido $a_p=0$ y $p>n/2$; (iv) la monotonía $W_A+W_T+|U_A\cap U_T|\le W$; (v) la afirmación de que un margen $\rho_n\asymp1/\log n$ **no** propaga a una mejora del exponente por el argumento de cortes intermedios de `FirstBands`.

Controles finitos propuestos (aritmética exacta, sin punto flotante): **C1** para $n\le10^5$ y asignaciones aleatorias y extremas, verificar $W-V=n s_P-n+\Phi$ como identidad racional exacta; **C2** verificar $\ell_p=\lfloor n/p\rfloor+\mathbf 1[1\le a_p\le n\bmod p]$ recorriendo todos los residuos para $p$ a ambos lados de $n/2$, $n/3$ y $\sqrt n$; **C3** tabular $\sum_{n^c<p\le n}(1-\{n/p\})\cdot\log n/n$ para $n$ hasta $10^8$ y $c\in\{1/e,0{,}36\}$ y comparar con $\gamma$, midiendo la convergencia lenta $O(1/\log n)$ prevista; **C4** confirmar con fracciones que $\sum_{k\le K}[\log(1+1/k)-1/(k+1)]\to1-\gamma$ y encerrar $-1-\log(0{,}36)$ y $\gamma$ en racionales para reproducir los umbrales $1{,}233\cdot10^9$ y $8{,}5\cdot10^9$; **C5** caso adverso (a): comprobar $D_T\le1$ y $V\ge\sum_{p\in T}\{n/p\}-$ (elección inferior óptima por programación entera) en $n$ pequeños.

**Primer paso siguiente.** Explotar que el presupuesto vive en $p>n/\log n$: para esos primos la clase es un conjunto de $\le\log n$ puntos y la condición «larga» es $a_p\le n\bmod p$. Un contraste prometedor es contar, en la hipótesis de casi partición, los puntos de $[n-\sqrt n\,,n]$ cubiertos por clases largas y compararlo con la equidistribución de $n\bmod p$; si se forzara que una proporción positiva de los primos de $(n/2,n]$ no puede ser larga sin crear un cruce con $U_A$, se superaría $\gamma n/\log n$ y caería el corte exacto. Queda abierta, y no la toco, la reducción incondicional del exponente $1/e$.
