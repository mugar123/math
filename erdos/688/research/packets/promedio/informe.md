# B-177 · Un solo traslado con masa pequeña y muchas ternas

Orquestador, revisión de trabajo `284335a04ca0a47b559d651b4c24766a68dce0e7`, estado 23/6/36. Se usan las huellas de la ficha B-177 para [B-171](../ofertas_fijas/informe.md) y [B-175](../ternas_lean/informe.md). La pregunta era si bastaba una estimación cuadrática por pareja de etiquetas. La respuesta es afirmativa. La conclusión finita [finite_shift](../../../AnchorCriterion.lean) llega hasta la selección de una misma parte de masa pequeña que supera un tope prescrito. El criterio conserva una hipótesis de criba.

## Enunciado que se formaliza

Sean $P$ un conjunto de $N$ primos con $n^9<p^{25}$ y $p\le n$, $s=\sum_P1/p$, $\Delta=\sum_P1/p^2$. Se parte de una clase $a_p$ arbitraria por primo. Sea $W$ una cota superior para su pérdida total $\sum_{x=1}^n(D_P(x)-1)_+$. Por cada primo se fija un conjunto de residuos $M_p\subseteq[0,p)$, con $|M_p|\le Z$ y $b_0\le \theta_p=|M_p|/p\le b_1$. Para $0\le h<H$ sea $F_p(h)=1_{\{(a_p+h)\bmod p\in M_p\}}$. La hipótesis de criba es la siguiente desigualdad para **todos** los coeficientes reales $z_p$.

$$
\sum_{0\le h<H}\left(\sum_{p\in P}z_p(F_p(h)-\theta_p)\right)^2
 \le D\sum_{p\in P}z_p^2. \tag{1}
$$

Definimos
$$
 E_-=\frac n2(s^2-\Delta)-\frac H2s^2-\frac32N^2-W,\quad
 E_+=\frac n2s^2+\frac12N^2,\quad
 L=Hb_0^2-Z^2,\quad U=Hb_1^2+Z^2.
$$
Con $D,K,b_0,L\ge0$, $c\ge1$ y $c b_1s\le(c-1)m$, supongamos que
$$
 H(K+N^2)+\frac n2 c^2D\Delta+\sqrt{E_+N^2 D U}
 < E_- L b_0. \tag{2}
$$
Entonces existe $0\le h<H$ y una parte $A\subseteq P$ con $\sum_A1/p\le m$, todas sus clases $(a_p+h)\bmod p$ en las listas y
$$
 \sum_{x=1}^n B(D_A(x))> K,\qquad
 B(d)=\binom d2-(d-1)_+.
$$
El grado $D_A$ aquí es el de las clases trasladadas. La prueba toma todos los primos aceptados en ese traslado. La conclusión existencial admite una parte y no exige identificarla con todos los aceptados. No se cuenta el número total de subconjuntos de tres en cada posición.

## Prueba y correspondencia con los módulos

1. Por B-175, el conjunto $\mathcal E$ de ternas ancladas de las primeras $n-H$ posiciones, con resta natural, tiene cardinal entre $E_-$ y $E_+$. Para $p\ne q$ y una etiqueta de cada lista, el resto chino da un error de a lo sumo uno en el recuento en $h$. [AnchorPair](../../../AnchorPair.lean) traslada el intervalo a $1\le h+1\le H$ escogiendo como origen $z+1+p-(a_p\bmod p)$ para el residuo $z$. Sumar sobre las listas da $L\le\sum_h F_pF_q\le U$. También se deduce $\Delta\le u s$ si $1/p\le u$ en la banda.
2. [AnchorFibers](../../../AnchorFibers.lean) elige una ordenación de cada terna, inyectivamente. Si $\sum_r\delta(p,q,r)^2\le V$ para cada pareja distinta, la suma de los errores absolutos de las ternas así ordenadas es $\le\sqrt{|\mathcal E|N^2 V}$. En la prueba se cargan a cada pareja todas sus terceras etiquetas, antes de aplicar la cota uniforme. No se necesita que dos ternas conserven el mismo orden en las etiquetas comunes.
3. [AnchorAverage](../../../AnchorAverage.lean) deduce de (1) por dualidad la estimación anterior con $\delta=\sum_hF_p F_q(F_r-\theta_r)$ y $V=D U$. Incluye $r=p,q$ en la cota cuadrática. Los términos principales de las ternas son al menos $L b_0$ cada uno. B-175 conserva las ternas de tres éxitos al trasladar en $h$. En consecuencia el recuento total en todos los traslados es al menos $E_- L b_0-\sqrt{E_+N^2DU}$.
4. [AnchorSelect](../../../AnchorSelect.lean) usa (1) con $z_p=1/p$ para obtener $\sum_h(s_{A_h}-t)^2\le D\Delta$, donde $t=\sum_p\theta_p/p$ y $A_h$ son los aceptados. Si $s_{A_h}>m$, entonces $s_{A_h}^2\le c^2(s_{A_h}-t)^2$ por $ct\le(c-1)m$. En esos traslados se aplica el recuento de parejas $\le n s_{A_h}^2/2+N^2$. Si en todos los demás el recuento fuera $\le K$, su total sobre los $H$ traslados sería a lo sumo $H(K+N^2)+nc^2D\Delta/2$, contradicción. [AnchorCriterion](../../../AnchorCriterion.lean) reúne las cotas.

El argumento no divide por el cardinal de las ternas, el tamaño de las listas, $H$ ni $D$. Si $H=0$ o si no hay ternas, el margen estricto (2) es imposible. A igualdad en el límite de masa el traslado se admite. La restricción $z<p$ en las listas evita cobrar dos veces una clase mediante representantes distintos.

## Aplicación escrita y límites

Tomamos $P$ en $(n^{0.37},n^{0.495}]$, $Q=\lceil n^{0.495}\rceil$, $H=\lfloor n^{0.995}\rfloor$, $\alpha=n^{-1/300}$ y $|M_p|=\lfloor\alpha p\rfloor$. Entonces $b_1=\alpha$, $b_0=\alpha-n^{-0.37}$, $Z=Q\alpha$, $c=40$, $m=0.3\alpha$. La condición de masa vale finalmente, pues $s\to\log(99/74)<0.2911<39\cdot0.3/40$ por la serie de B-171. Por (7) de B-171, $D=(H+3Q^2)\alpha$ es admisible. De hecho basta $D=O(H\alpha)$.

Con $K=n\alpha^3/d_0$ se divide (2) por $Hn\alpha^3$. El lado izquierdo es $1/d_0+o(1)$ porque $N^2/(n\alpha^3)=O(1/\log^2n)$, $\Delta/\alpha^2=o(1)$ y el radicando normalizado es $O(N^2/(n\alpha^3))$. En el derecho $L/(H\alpha^2)\to1$, $b_0/\alpha\to1$ y $E_-/n=s^2/2-W/n+o(1)$. Así, para $d_0=49$ y $W/n\le0.021671248+o(1)$ el margen límite inferior supera $0.291^2/2-0.021671248-1/49>0.000261$. Para $d_0=24$ y $W=o(n)$ supera $0.291^2/2-1/24>0.0006738$. El primer caso incluye la pérdida permitida con exponente $0.36$ y $n/50000$ huecos. En los dos casos el resultado contradice (13) **si se dispone de las listas**.

Las cinco fuentes formalizan el paso finito bajo (1) y (2). El paso asintótico, la prueba de (1) y la existencia de las listas no se afirman como teoremas de estos módulos. La última cuestión permanece abierta incluso en la prueba escrita. Un siguiente ensayo de formalización es demostrar (1) con constante absoluta por separación de las frecuencias $k/p$.

**Controles del autor.** Cada módulo se comprobó en orden con Lean 4.36.0 y `-DwarningAsError=true`. Las 22 declaraciones sometidas al control de axiomas solo emplearon los tres axiomas estándar o un subconjunto. El control de B-171 volvió a aceptar 16383 máscaras, 95 ternas, 50 interiores, 4520 traslaciones, 1008 discrepancias y 1142 renovaciones. La compuerta del proyecto y la revisión independiente de los tipos se reservan para integración.
