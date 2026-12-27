# B-240 · Revisión independiente de la separación efectiva

Revisor Codex `lectura_efectivo`, independiente del autor Codex `efectivo`. Reserva `12829dfe76d025e929e1244ab49d1129d50bcaac`, copia `09652407b0575ac70b056698ff380872c3a88e9f`, rama `r20/lectura_efectivo`, versiones 73/10/122. Entre reserva y copia solo se añadieron asignaciones al catálogo. Sin remoto configurado. Examino [la prueba](../../packets/efectivo/informe.md) y [su control](../../packets/efectivo/verificar.py).

## Pregunta y ensayo inicial

Para un entero $n>1$ pongo $L=\log n$, $I=\{1,\ldots,n\}$ y $P(c)=\{p\text{ primo}\mid n^c<p\le n\}$. Sea $g(c,a)$ el número de sitios de $I$ que quedan sin cubrir al elegir una clase $a_p\bmod p$ por cada $p\in P(c)$. Los supremos $E,F$ se refieren al mismo $n$, sobre cortes positivos, con valor cero en vacío. En $E$ se exige cobertura entera y en $F$ distribuciones de masa uno sobre los residuos de cada primo con carga total al menos uno en cada sitio. Escribo $\alpha=1/e$, $\delta=3\alpha-1$, $r=n^F$, $R=n/r^3$.

Compruebo por separado el [§5 de la lectura de B-236](../../statement_checks/lectura27b/revision.md), las cotas (1) y (2) de B-240 para todo $L\ge1000$ y el paso condicional desde (21). Mi primer ensayo es rehacer los presupuestos en sus extremos, con el mismo certificado al cambiar las clases. Examiné tres posibles fallos al rehacer las cuentas. Omitir el redondeo del nuevo tramo de primos, contar dos veces el extremo superior en la suma de techos o quitar grados del momento sin descontarlos del cruce cambiaría los presupuestos. Busqué casos que separasen estas operaciones y comprobé las constantes por intervalos racionales. El criterio de parada es aislar el primer fallo en cada implicación o justificarla para todo su dominio. Demostrar (21) con un factor creciente queda fuera de esta revisión.

## Dictamen por afirmación

**Favorable en los tres alcances indicados.** No encontré un paso inválido en la prueba escrita. La numeración (1)–(21) se refiere a B-240. Distingo las dos conclusiones incondicionales de la hipótesis del último apartado.

| Afirmación | Veredicto y dominio |
|---|---|
| B-240 §2 y B-236, ensayo del lector | Válido para todo $L\ge10^9$ con $\rho=0{,}10364$. Se prueban $F-E>n^{-\rho}$ y $g(c,a)>n^{1-\rho}$ para toda $a$ y todo $c\ge F-n^{-\rho}$. |
| B-240 §§3–6 | Válidos (1), (2) y la tabla para $L\ge1000$. El ejemplo con $\rho=0{,}10364$ vale desde $L\ge4\,600\,000$. |
| B-240 §7 | Válida la implicación desde (21) con un certificado fijo para todas las elecciones de las dos franjas. El recorte superior es esencial para el ahorro buscado en ese momento. B-240 deja abierta (21) con el factor creciente propuesto. |

En particular, con $\kappa_*=0{,}0312/8{,}3$ y $L\ge1000$ la conclusión incondicional es
$$
 \alpha-\frac{1{,}12}{L}<F\le\alpha+\frac{\log(7/4)}{L},\qquad
 F-E\ge\kappa_*R>0{,}0007n^{-\delta},
$$
$$
 0\le\kappa\le\kappa_*,\quad c\ge F-\kappa R
 \quad\Longrightarrow\quad
 \forall a,\qquad
 g(c,a)>\frac{0{,}0312-8{,}3\kappa}{3{,}05}\,nR .
$$
El cuantificador sobre $a$ permite cambiar todas las clases con $c$ y con $n$. El conjunto de huecos depende de $a$. La [conclusión en Lean de B-236](../../../GapResult.lean) es eventual, sin estos umbrales escritos.

## 1. Salto y criterio finito, (3)–(5)

[RealBridge](../../../RealBridge.lean), [FractionalBand](../../../FractionalBand.lean) y [GapHoles](../../../GapHoles.lean) usan los mismos sitios y la misma desigualdad estricta en el primo. En cada modelo se puede completar cualquier elección al bajar el corte. Si hay cobertura en $c$, se puede elegir $d>c$ con $n^d<\lfloor n^c\rfloor+1$ sin perder módulos. De aquí salen tanto la imposibilidad en el propio supremo como la equivalencia con el supremo restringido a positivos, pues cualquier cobertura en un corte no positivo también sirve en cero. En el caso vacío se conserva el convenio de cero. Para $F>0$ todo corte positivo inferior a $F$ cubre con fracciones. Al acercarse a $F$ por la izquierda solo puede desaparecer el módulo $r$. Luego $r$ es primo, $P=P(F)$ lo excluye y $P\cup\{r\}$ cubre fraccionariamente. Es la conclusión de `endpoint_prime` en [FractionalStep](../../../FractionalStep.lean). Para localizar $F$ uso las dos comparaciones de [GapUniform](../../../GapUniform.lean). La mezcla uniforme da carga $\sum 1/p$ en cada sitio y cada distribución de un primo contribuye a la carga total a lo sumo $A_p=\lceil n/p\rceil$.

**Certificado estricto.** Para rehacer [DualCut](../../../DualCut.lean) en $P$, minimizo $\sum_i(1-d_i)_+^2$ en el compacto convexo de cargas $d$, imagen del producto de símplices. En un mínimo $d^*$ pongo $z_i=(1-d_i^*)_+$. El vector $z$ es no nulo por inviabilidad. La derivada unilateral hacia cualquier otra carga $d$ da $z\cdot(d-d^*)\le0$, también cuando alguna coordenada de $d^*$ es uno. Así $w=z/\sum z_i$ cumple
$$
 \sum_{p\in P}M_p=\max_d w\cdot d
 =1-\frac{\sum_i z_i^2}{\sum_i z_i}<1,\qquad
 M_p=\max_{a\bmod p}\sum_{i\equiv a\bmod p}w_i .
$$
La igualdad usa la elección simultánea de una clase maximizante por primo. Esto concuerda con la separación por distancia del §2 y con [B-228 §2](../../packets/brecha_entera/informe.md). Para cualquier certificado (3) se tiene $M_p\ge\max(1/p,w_i)$ para todo $i$, y hasta la asignación trasladada tiene carga ponderada menor que uno. Si $b|P|\ge1$, resulta $w_i\le b$. Más adelante el tope $3{,}05/n$ se demuestra por otra cuenta.

**Traslado común.** Sean $h\ge1$ entero, $S\subseteq P$ con $p>n^{9/25}$ en $S$, $s=|S|$, $m=\sum_S1/p$, $\Delta=\sum_S1/p^2$. Fijados $i$ y dos primos distintos, el traslado $j$ debe satisfacer $j\equiv i-a_p\bmod p$ y su análoga para $q$. Al sumar múltiplos de $p$ a la primera solución se recorren los residuos módulo $q$ una vez en $q$ pasos. La cuenta en $[1,h]$ es el suelo o el techo de $h/(pq)$, incluido el caso de residuo cero. Sumando ambos órdenes y ponderando con $w_i/h$ queda la minoración $m^2-\Delta-s(s-1)/h$. Por [GapTranslate](../../../GapTranslate.lean), si $0<k\le m^2-\Delta-s^2/h$ se obtiene un solo traslado de todas las clases con
$T=\sum_i w_iD_i(D_i-1)\ge k$, donde $D_i$ es el grado trasladado en $S$.

Para $u_i=w_i(D_i-1)_+$, $Y=\sum_i u_i$, se tiene $T=\sum_i u_iD_i$. Tres primos de $S$ tienen producto mayor que $n$ y por ello una terna ordenada de primos distintos toca a lo sumo un sitio. Con $w_i\le b$,
$$
 T^2\le Y\sum_i u_iD_i^2\le Y(2T+bs^3),\qquad
 T^2(2k+bs^3)-k^2(2T+bs^3)
 =(T-k)(2Tk+bs^3(T+k))\ge0 .
$$
La identidad puntual es $D^2(D-1)_+=D(D-1)(D-2)+2D(D-1)$, también en $D=0,1$. Esto justifica el paso a $k$ en [GapMoment](../../../GapMoment.lean). El grado entero total $D_P$ cumple $D_P=1-\mathbf1_{D_P=0}+(D_P-1)_+$. Por (3), $Y$ es estrictamente menor que el peso de los huecos trasladados. Cada hueco $i>j$ procede inyectivamente de uno en $i-j$. Solo los primeros $j$ sitios escapan a esta cuenta. Se obtiene
$$
 k^2<b\bigl(g(F,a)+h\bigr)(2k+bs^3).
$$
Por eso, para todo $H\ge0$, la condición débil $b(h+H)(2k+bs^3)\le k^2$ de (4) fuerza $g(F,a)>H$. Coincide con [GapShift](../../../GapShift.lean) y [GapFinite](../../../GapFinite.lean).

Para $c\le F\le1$ restrinjo la misma elección de $P(c)$ a $P$. Solo se pierden impactos de primos en $(n^c,r]$, a lo sumo $\lfloor r\rfloor-\lfloor n^c\rfloor\le r-n^c+1$ módulos. Cada uno cuesta $\le2n/n^c$ sitios. En (5) resulta $g(F,a)\le g(c,a)+2n(n^{F-c}-1+n^{-c})$, con el término $2n^{1-c}$ de [GapBudget](../../../GapBudget.lean). La extensión de elecciones de un corte mayor al menor conserva cualquier minoración uniforme de huecos al subir el corte.

## 2. Reconstrucción del umbral anterior

Escribo $\Lambda(p^j)=\log p$ para todo primo $p$ y $j\ge1$, con $\Lambda=0$ en el resto. Pongo $\psi(x)=\sum_{d\le x}\Lambda(d)$, $\vartheta(x)=\sum_{p\le x}\log p$, $T_0(x)=\sum_{p\le x}(\log p)/p$ y $\pi(x)=\#\{p\le x\}$, reservando $p$ para los primos. En $\log\binom{2m}{m}$ el coeficiente $\lfloor 2m/d\rfloor-2\lfloor m/d\rfloor$ de $\Lambda(d)$ es cero o uno y vale uno en $(m,2m]$. Sumando $\psi(2m)-\psi(m)\le2m\log2$ hasta la primera potencia de dos $\ge x$ queda $\psi(x)\le4x$. Para $\ell(x)=\log(\lfloor x\rfloor!)$ la integral de $\log t$ da $x\log x-2x\le\ell(x)\le x\log x$. En la expansión $\ell(x)=\sum_{d\le x}\lfloor x/d\rfloor\Lambda(d)$ los suelos cuestan $\le4x$. Las potencias de orden $\ge2$ sin suelos cuestan a lo sumo $2x\sum_{j\ge2}j^{-3/2}\le4x$, usando $\log j\le\sqrt j$. Luego $-6\le T_0(x)-\log x\le4$.

En (6) la suma parcial entre $X$ y $Z$ resta $T_0(X)/\log X$ y añade $T_0(Z)/\log Z$ más la integral con núcleo $1/(t\log^2t)$. La masa positiva de esos coeficientes es $1/\log X$, igual al módulo del coeficiente negativo. El error para $S(X,Z)=\sum_{X<p\le Z}1/p$ es $\le10/\log X$ respecto de $\log(\log Z/\log X)$. Por separación en $\sqrt n$, $\pi(n)/n\le n^{-1/2}+8/L\le9/L$ desde $L_0=10^9$.

Conservo $u=0{,}36787950$, $v=0{,}36787960$, $\eta=2\cdot10^{-7}$, $y=1-\eta/2$, $\tau=0{,}1036394$, $\sigma=0{,}1036397$, $k=10^{-14}$ del [ensayo](../../statement_checks/lectura27b/revision.md). Recalculé los cuatro racionales de la tabla de B-240 y contrasté directamente los logaritmos. Los márgenes son
$$
 \log3-1>30/L_0,\quad 1+\log u>(10/u+9)/L_0,\quad
 \log(v/u)-10/(uL_0)>2\cdot10^{-7},\quad
 -\log y-10/(yL_0)>8\cdot10^{-8}.
$$
Así $1/3<F\le u$, por mezcla uniforme en $1/3$ y suma insuficiente de techos en $u$. La banda $(n^u,n^v]$ de primos es admisible y la cola $P(y)$ también está en $P$.

Los productos de $L_0$ con $\eta/2,u,1-\tau-2v,\tau+1-3v-2\eta,\tau-\eta,\sigma,\sigma-\tau,1/4-\tau$ son respectivamente $100,367879500,160601400,200,103639200,103639700,300,146360600$. Para cada uno de estos exponentes $d$, $L e^{-dL}$ decrece desde $L_0$, por lo que $n^{-d}\le qL_0/L$ con $q=2^{-100}$. Tomo $H=n^{1-\tau}$, $h=\lceil H\rceil\le2H$, $b=n^{\eta-1}$. Entonces

* $b|P|\ge n^{\eta/2}8\cdot10^{-8}>1$.
* Por $\Delta\le m n^{-u}$, para $m_0=2\cdot10^{-7}$ se tiene $m^2-\Delta\ge m_0(m_0-q)>2k$ y $s^2/h\le q<k$.
* El coste en (4) es $\le3n^{3v-1+2\eta-\tau}+6kn^{\eta-\tau}\le(3+6k)q<k^2$.

Así $g(F,a)>H$. En $c=F-n^{-\sigma}>1/4$ se tiene $Ln^{-\sigma}\le qL_0n^{-\tau}<n^{-\tau}/16$. Con $e^x-1\le2x$ en $[0,1/2]$, el objetivo $n^{1-\sigma}$ más el coste de (5), dividido por $H$, es $\le q+2(2qL_0+q)<5/8$. Sigue $g(c',a)>n^{1-\sigma}$ para todo $c'\ge c$, luego $F-E\ge n^{-\sigma}$. El paso a $\rho=0{,}10364>\sigma$ aumenta el corte mínimo y reduce ambos objetivos, lo que da las dos desigualdades estrictas.

## 3. Localización efectiva de $F$, (6)–(13)

Desde aquí $L\ge1000$. El signo en la suma de techos depende de cómo se descuentan las partes fraccionarias en los dos extremos.

### Estimaciones de primos

Con $f(x)=x\log x-x$ se tiene $|\ell(x)-f(x)|\le 1+\max(0,\log x)$, integrando hasta $\lfloor x\rfloor$ y acotando el segmento final si $x\ge1$. Para $0<x<1$ se usa $-1<f(x)<0$. En la combinación de factoriales con divisores $1,2,3,5,30$ y signos $+,-,-,-,+$, se anula la parte proporcional a $f(x)$. El coeficiente de $\Lambda(d)$ es periódico en $x/d$ porque $30-15-10-6+1=0$. En un período vale uno si la parte entera pertenece a
$$
 \{1,2,3,4,5,7,8,9,11,13,14,17,19,23,29\}
$$
y cero fuera. De aquí $\psi(x)-\psi(x/6)\le B(x)\le\psi(x)$. Para $\gamma=\log(2)/2+\log(3)/3+\log(5)/5-\log(30)/30$ verifiqué $0{,}92129202<\gamma<0{,}92129203$. El error de $B(x)$ respecto de $\gamma x$ cuesta $\le5(1+\log x)$ para $x\ge1$. En la iteración hay a lo sumo $1+\log x$ pasos, pues $\log6>1$. Las potencias con exponente al menos dos vienen de bases $p\le\sqrt x$ y cada base cuesta $\le\log x$. En consecuencia
$$
 \gamma-\frac{5(1+\log x)}x-\frac{\log x}{\sqrt x}
 \le\frac{\vartheta(x)}x\le\frac{\psi(x)}x
 \le\frac65\gamma+\frac{5(1+\log x)^2}x .
$$
En $\log x=50$ sobran los márgenes de $A=0{,}921$ y $D=1{,}106$ de (7), y los errores decrecen desde allí. En (8), sumando por partes desde $\sqrt x$ se puede descartar el extremo izquierdo negativo y usar $\log t\ge\log(x)/2$ en la integral. Sale $\pi(x)\log(x)/x\le(\log x)/\sqrt x+D(1+4/\log x)$, menor que $1{,}12$ desde $\log x=440$ y que $1{,}111$ desde 998.

Para (9) considero
$$
 U(x)=\sum_{d\le x}\Lambda(d)/d,\qquad
 V(x)=\frac1x\sum_{d\le x}\Lambda(d)\{x/d\},\qquad C=\sum_p\frac{\log p}{p(p-1)} .
$$
Aquí $\{t\}$ indica la parte fraccionaria. Tengo $x(U-V)=\ell(x)$ por la expansión exacta de cada suelo. Para pasar de $U$ a $T_0$ se quita $C$ y se devuelven las potencias de orden $\ge2$ que exceden $x$. Por cada $p\le\sqrt x$ la cola empieza con $p^{-k}<1/x$ y su suma ponderada es $\le2\log p/x$. Para $p>\sqrt x$ basta $2\sum_{j>\sqrt x}j^{-3/2}\le4/\sqrt{\lfloor\sqrt x\rfloor}\le6x^{-1/4}$. Por tanto $U(x)-(\log x-1+V(x))$ y $T_0(x)-(\log x-1-C+V(x))$ están acotados en valor absoluto por
$$
 (1+\log x)/x+(\log x)/\sqrt x+6x^{-1/4}<\epsilon=10^{-6}
 \qquad(\log x\ge100).
$$
En (6) la constante $-1-C$ desaparece y $0\le V\le D$. El error de la masa es a lo sumo $(D+2\epsilon)/\log X<1{,}107/\log X$ para $\log X\ge100$, que prueba (10) con extremos móviles.

### La sección de cada potencia prima en (11)

Para $j=1,2,3$ en $x/(j+1)<d\le x/(j+u)$, $0<u<1$, se cumple $j+u\le x/d<j+1$. Al integrar en todo $0<u<1$ la longitud para ese $d$ es $\{x/d\}$ cuando $\lfloor x/d\rfloor=j$, y cero en los demás casos. Si $x/d$ es entero la longitud es cero. Los tres valores de $j$ tienen soportes disjuntos. Al cortar en $u_j=A(j+1)/D-j$ se conserva la longitud menor entre $\{x/d\}$ y $u_j$ en el soporte. Esta distinción explica el sentido de la desigualdad. Como $x/4\ge e^{50}$, (7) acota por abajo la masa de cada sección mediante $(A/(j+u)-D/(j+1))_+$. Sumando y usando solo rectángulos inferiores para estas funciones decrecientes,
$$
 V(x)\ge\sum_{j=1}^3\int_0^1\left(\frac A{j+u}-\frac D{j+1}\right)_+du
 \ge\frac1{512}\sum_{j=1}^3\sum_{k=1}^{512}
 \left(\frac A{j+k/512}-\frac D{j+1}\right)_+
 >0{,}12737 .
$$
La primitiva del autor da más de $0{,}1278567$ para la suma de integrales. Los dos métodos dan (11).

### Integral media en (12)

Para $K=\int_1^\infty \{v\}\,dv/v^2$ la suma hasta el entero $M$ vale $1+\log M-\sum_{j=1}^M1/j$. Con $M=500$ y cola $\le1/M$ se obtiene $K<0{,}423785$. Como control alternativo, en cada $[j,j+1]$ la integral es $\le 1/(2j^2)$, luego con $M=64$ basta una cola $1/(2\cdot63)$ para obtener $K<0{,}42293$.

Es importante conservar el factor $1/d$ al cambiar de variable. Para $X\le y\le Z$ y $\log X\ge100$,
$$
 \int_X^y V(t)\frac{dt}t
 =\sum_{d\le y}\frac{\Lambda(d)}d
 \int_{\max(1,X/d)}^{y/d}\!\frac{\{v\}}{v^2}\,dv
 \le\frac{\psi(X)}X+K\,(U(y)-U(X)).
$$
Para $d\le X$ usé la cola $\le d/X$ y para $d>X$ la integral completa. Por (9), $U(y)-U(X)\le \log(y/X)+D+2\epsilon$. La primitiva $J(y)=\int_X^y(V(t)-0{,}424)\,dt/t$ queda acotada superiormente por $D+0{,}424(D+2\epsilon)<2$. Para $b(t)=1/\log^2t$, al integrar por partes $b(Z)J(Z)-\int_X^Z b'(t)J(t)\,dt\le2b(X)$ porque $-b'\ge0$. Se obtiene (12) sin necesidad de una minoración de $J$,
$$
 \int_X^Z \frac{V(t)}{t\log^2t}\,dt
 \le0{,}424\left(\frac1{\log X}-\frac1{\log Z}\right)+\frac2{\log^2 X}.
$$

### Cancelación de la capacidad

En $a_0=\alpha-1{,}12/L$, el peor valor para comprobar $1{,}12/\alpha>1{,}107/a_0$ se da en $L=1000$. Como $a_0>0{,}36$ y $\log(\alpha/a_0)\ge1-a_0/\alpha$, la masa en $P(a_0)$ supera uno. Se deduce $F>a_0$.

Pongo $a=\alpha+\log(7/4)/L$, $X=n^a$, con $0{,}367<a<0{,}3685$. Denoto $P'=P(a)$ y $V_{\rm fuera}=n^{-1}\sum_{d\le n,\,d\notin P'}\Lambda(d)\{n/d\}$. Encontré útil la identidad exacta
$$
 \frac L n\sum_{p\in P'}(A_p-n/p)+V(n)
 =\frac L n\#\{p\in P'\mid p\nmid n\}+V_{\rm fuera}
    -\frac1n\sum_{p\in P'}\log(n/p)\{n/p\}.
$$
Se expande $A_p-n/p=\mathbf1_{p\nmid n}-\{n/p\}$. El último término es no positivo, incluso para $p=n$, y $V_{\rm fuera}\le(X+\sqrt n)L/n<\epsilon$. Esto justifica el descuento de $V(n)/L$ al sumar los techos. Es el término que aparece con signo positivo en el extremo superior de (6) al introducir (9). Para el extremo inferior queda $-V(X)/\log X$ y la integral se acota con (12). El error de $e_2$ en (9) cuesta $\le2\epsilon/\log X$ por los coeficientes de (6).

Multiplicando el exceso de la capacidad normalizada sobre uno por $aL$ y usando $aL\log(a/\alpha)\ge L(a-\alpha)$ queda
$$
 aL\left(\frac1n\sum_{p\in P'} A_p-1\right)
 \le -\log(7/4)+(1{,}111+\epsilon)\,0{,}369-0{,}127
       +0{,}424\cdot0{,}633+2/367+2\epsilon
 <-0{,}0028 .
$$
La insuficiencia da $F\le a$. Así se prueba (13) y, conservando el otro extremo,
$$
 (4/7)^3 n^{-\delta}\le R<e^{3{,}36}n^{-\delta},
 \qquad n^{0{,}36}<r<n^{0{,}3685},\qquad R<n^{-0{,}08}.
$$

## 4. Peso máximo y dos franjas, (14)–(18)

**Tope para cualquier certificado.** Al devolver $r$ se tiene $A_r+\sum_P A_p\ge n$. Por (3),
$\sum_P(A_p-nM_p)>-A_r$. Si algún $nw_i\ge B_0=3{,}05$, cada sumando es a lo sumo uno hasta $n/3$ por el precio medio, $3-B_0$ en $(n/3,n/2]$ y $2-B_0$ en $(n/2,n]$. Como $r<n/3$, la suma es a lo sumo
$$
 \pi(n/3)-\pi(r)+(3-B_0)(\pi(n/2)-\pi(n/3))+
 (2-B_0)(\pi(n)-\pi(n/2)).
$$
Descartando $-\pi(r)$ y reuniendo coeficientes, el de $\pi(n)$ es negativo. En unidades de $n/L$ uso $\pi(n)\ge0{,}921n/L$, y (8) con $\log(n/d)\ge L-2\ge998$ para $d=2,3$. Se obtiene la cota superior
$$
 (2-B_0)\,0{,}921+0{,}557+(B_0-2)\,0{,}372=-0{,}01945 .
$$
Es incompatible con $A_r\le2n/r<0{,}019\,n/L$. Resulta $nw_i<B_0$ para todo $i$ sin exigir $B_0|P|/n\ge1$.

**Tamaños y pares.** Tomo $S=(r,1{,}21r]\cap\mathbb P$ y $T=(n^{0{,}37},n^{0{,}44}]\cap\mathbb P$, con tamaños $s,t$ y masas recíprocas $m,\beta$. Se cumple $1{,}21r<n^{0{,}37}$ desde $L=1000$. Los márgenes de (14) admiten
$$
 \frac{sL}r\ge\frac{1{,}21A-D}{0{,}37}>0{,}02272,\qquad
 m\ge\frac{s}{1{,}21r},\qquad
 \beta\ge\log(44/37)-1{,}107/370>0{,}1702798,\qquad
 t<\frac{3n^{0{,}44}}{L}.
$$
Para la primera cota resto las dos estimaciones de $\vartheta$ en sus extremos respectivos. Para la última aplico (8) con $0{,}44 L\ge440$.

Con $h=\lceil n^{0{,}88}\rceil$, $\mathbb E$ usa los pesos $w_i/h$ en $I\times\{1,\ldots,h\}$. Cada $j$ se suma a **todas** las clases. Sean $x,y$ los grados de $S,T$ trasladados y $Y=\mathbb E (x+y-1)_+$. Por el mismo recuento en $j$ del §1 de este dictamen,
$$
 |\mathbb E[xy]-m\beta|\le st/h\le m\beta n^{-0{,}07},\quad
 \mathbb E[x(x-1)]\le m^2+s^2/h,\quad
 \mathbb E[y(y-1)]\le\beta^2+t^2/h .
$$
En el primer producto las familias son disjuntas. En los otros dos se cuentan pares ordenados distintos. Eliminar la diagonal recíproca disminuye el término principal, así que los cuadrados completos sirven para estas dos cotas superiores. Se tiene $s^2/h\le n^{-0{,}14}$ y $t^2/h\le9/L^2$. Los valores $m,\beta,\mathbb E x,\mathbb E y$ son menores que uno por (3).

Para cada $j$, cada terna ordenada de primos distintos de $S$ toca a lo sumo un sitio porque $r^3>n$. Desarrollando el cubo como suma de momentos factoriales se obtiene
$$
 \mathbb E x^3\le B_0 s^3/n+3(1+n^{-0{,}14})+1
 <3{,}051s^3/n .
$$
En efecto $s^3/n\ge0{,}02^3/(L^3 R)>5000$. La última cota se sigue incluso de $L^3e^{-0{,}08L}<10^{-9}$. La diferencia entre los factores 3 y 2 de (16) y del criterio finito viene de usar respectivamente $x^3$ y $(x-1)_+x^2$.

**La diagonal en (17).** Escribo $C=\{xy>0\}$. Allí $y\le(x+y-1)_+$ por integridad. Por tanto
$$
 \mathbb E[y\mathbf1_C]\le Y,\qquad
 \mathbb E[y^2\mathbf1_C]
 \le\mathbb E[y(y-1)]+Y .
$$
Hölder en $C$ para $x,y^{2/3},y^{1/3}$ da
$$
 (\mathbb E[xy])^3\le
 \mathbb E[x^3\mathbf1_C]\,\mathbb E[y^2\mathbf1_C]\,\mathbb E[y\mathbf1_C]
 \le\mathbb E[x^3]\,(\beta^2+9/L^2+Y)\,Y .
$$
Con $Y\le0{,}0313R$ el paréntesis sería $\le1{,}001\beta^2$. Insertando (14)–(16), los factores $s^3$ se cancelan y queda
$$
 \frac{Y}{R}\ge
 \frac{0{,}999^3\cdot0{,}17}{3{,}051\cdot1{,}001\cdot1{,}21^3}
 >0{,}0313265 .
$$
La contradicción demuestra (18). Tanto la diagonal como el cruce se estimaron en la misma medida sobre los pares de sitio y traslado.

**Comprobación algebraica de (17).** Es posible verificar el paso sin extraer raíces fraccionarias. Pongo $z=y\mathbf1_C$ y tomo tres elementos $i,j,k$ del espacio de pares, permitiendo repeticiones. Sean
$$
 u=x_i^3 z_j^2 z_k,\quad v=x_j^3 z_k^2 z_i,\quad w=x_k^3 z_i^2 z_j .
$$
El producto $uvw$ es el cubo de $x_i z_i x_j z_j x_k z_k$. La identidad
$$
 4(u+v+w)^3-108uvw=(u+v-2w)^2(4u+4v+w)+27w(u-v)^2
$$
y la monotonía del cubo dan $u+v+w\ge3x_i z_i x_j z_j x_k z_k$. Sumando con el producto de las tres medidas, incluso si hay pesos nulos, resulta $(\mathbb E[xz])^3\le\mathbb E[x^3]\mathbb E[z^2]\mathbb E[z]$. También vale sobre cualquier subconjunto, poniendo a cero los pesos de su complemento.

## 5. Criba, cambio de corte y escalas, (19), (20), (1), (2)

### Cota uniforme para todos los intervalos

Sea $J$ un intervalo de $H$ enteros positivos consecutivos, $\ell=\log H\ge250$, $z=\lfloor\sqrt H/\ell\rfloor$. Retomo $G=\sum_{d\le z}\mu^2(d)/\varphi(d)$ y $v_i=\mu(i)/(\varphi(i)G)$. Agrupar la serie armónica por radical da $G\ge\sum_{j\le z}1/j\ge\log(z+1)$, pues para radical libre de cuadrados $d$ la suma completa es $\prod_{p\mid d}1/(p-1)=1/\varphi(d)$, incluido $d=1$.

Para $b_d=d\sum_{d\mid j,\,j\le z}\mu(j/d)v_j$ vale $b_1=1$. Si $d$ tiene un factor cuadrado, $b_d=0$. En otro caso
$$
 b_d=\frac{\mu(d)d}{G\varphi(d)}
   \sum_{\substack{k\le z/d\\(k,d)=1}}\frac{\mu^2(k)}{\varphi(k)} .
$$
Cada $k$ libre de cuadrados de la suma da, para todo $e\mid d$, un índice $ek\le z$ de $G$, con $e=\gcd(d,ek)$. No hay colisiones. Como $\sum_{e\mid d}1/\varphi(e)=d/\varphi(d)$ para este $d$, se sigue $|b_d|\le1$. Esta precisión mejora la cota de coeficientes de [B-209 §5.1](../../packets/cola_exacta/informe.md).

La inversión da $\sum_{j\le z,\,i\mid j}b_j/j=v_i$ al sumar $\mu$ sobre los divisores del cociente. Como comprobación independiente de la forma cuadrática, para cada $d\le z$ obtengo
$$
 \sum_{j\le z}\frac{b_j}{[d,j]}
 =\frac1d\sum_{i\mid d}\varphi(i)v_i
 =\frac1{dG}\sum_{i\mid d}\mu(i)=\frac{\mathbf1_{d=1}}G .
$$
Usé $\gcd(d,j)=\sum_{i\mid d,\,i\mid j}\varphi(i)$. Multiplico ahora por $b_d$ y sumo. La forma vale $1/G$. Para cada primo $p>z$ de $J$, el cuadrado de $\sum_{d\mid p,\,d\le z}b_d$ es uno. Los otros enteros contribuyen cantidades no negativas. En el desarrollo de los cuadrados, el número de múltiplos de $[d,j]=\operatorname{mcm}(d,j)$ es una diferencia de suelos, con error absoluto $\le1$ incluso si un extremo es múltiplo. El error total no supera $z^2$. Así, para cualquier posición de $J$,
$$
 \#\{p\in J\mid p\text{ primo},\ p>z\}
 \le H/G+z^2
 \le\frac{H}{\ell}
 \left(\frac1{1/2-6/250}+\frac1{250}\right)<2{,}105\,H/\ell .
$$
En efecto $\log(z+1)\ge\ell/2-\log\ell$ y $(\log\ell)/\ell$ decrece aquí. Esto prueba (19) con margen.

### El primo de frontera y los signos

En $c_0=F-\kappa R>0$ con $0\le\kappa\le\kappa_*$ se añaden los primos de $(r e^{-\kappa LR},r]$. El conjunto es vacío si $\kappa=0$, y contiene $r$ para cualquier $\kappa>0$. Tomo $\epsilon=10^{-6}$ y $H=\lceil(\kappa+\epsilon)LrR\rceil$. Por $1-e^{-x}\le x$ el tramo cabe en $(r-H,r]$, que contiene exactamente $H$ enteros porque $r$ es primo. Se tiene $rR=n^{1-2F}>n^{0{,}263}$. Luego
$$
 \log H\ge0{,}263 L+\log(\epsilon L)>0{,}263L-7\ge0{,}256L,
 \qquad
 H/r\le(\kappa+2\epsilon)LR<10^{-5} .
$$
Para el techo se usó $\epsilon LrR>1$. La cota es uniforme hasta $\kappa=0$ y en particular $\log H\ge250$, $r-H>H>z$. El escalón $\epsilon$ impide aplicar la criba a una longitud demasiado pequeña cuando $\kappa$ es minúsculo.

Trasladando también las clases nuevas, el peso medio de cada una es $\le1/p+1/h$, contando en $j$ para cada sitio. Esto es $<1{,}001/r$ porque $r/h\le n^{-1/2}$. La carga media total añadida cumple
$$
 C_{\rm nueva}\le\frac{1{,}001\cdot2{,}11}{0{,}256}(\kappa+2\epsilon)R
 <8{,}3(\kappa+2\epsilon)R .
$$
Para cada $j$ las antiguas juntas cuestan menos de uno. Aplicando la identidad de grado entero y la inyección de huecos a la asignación completa, con $g=g(c_0,a)$, resulta
$$
 1-B_0(g+h)/n+Y\le\mathbb E D_{\rm total}<1+C_{\rm nueva}.
$$
Como $B_0h/(nR)\le6{,}1e^{-0{,}0145L}<10^{-5}$, por (18) y (20) se tiene
$$
 \frac{B_0g}{nR}>0{,}0313-10^{-5}-8{,}3(\kappa+2\epsilon)
 =0{,}0312734-8{,}3\kappa>0{,}0312-8{,}3\kappa .
$$
La elección en $c_0$ fue arbitraria. Al extender hasta $c_0$ una elección de cualquier corte mayor solo pueden desaparecer huecos. En $\kappa=\kappa_*$ sigue habiendo huecos en el propio extremo incluido, lo cual implica $E\le F-\kappa_*R$. El signo aquí puede ser débil por tratarse de un supremo. Todo corte en $[F-\kappa_*R,F)$ es positivo y admite cobertura fraccionaria. Esto justifica los cuantificadores de (1) y (2).

### Conversiones

Pongo $q=(4/7)^3$. Se tiene $\kappa_*q>0{,}00070139$. Para $c\ge F-k n^{-\delta}$ basta tomar $\kappa=k n^{-\delta}/R\le k/q$. En las tres filas $k/q<\kappa_*$ y en cada una el coeficiente $(0{,}0312q-8{,}3 k)/3{,}05$ de $n^{1-\delta}$ supera el indicado a continuación.

| $k$ | Cota inferior estricta del coeficiente |
|---|---:|
| $0$ | $0{,}0019087$ |
| $0{,}0005$ | $0{,}000548$ |
| $0{,}0006$ | $0{,}0002759$ |

Para $\rho>\delta$ con $(\rho-\delta)L\ge\log2000$ se cumple $n^{-\rho}\le0{,}0005n^{-\delta}$. La segunda fila y (1) dan las dos conclusiones estrictas aun en igualdad y para $\rho$ variable. Para $\rho=0{,}10364$, con $e_{15}=\sum_{j=0}^{15}1/j!$,
$$
 4\,600\,000\,(1{,}10364-3/e)>4\,600\,000\,(1{,}10364-3/e_{15})
 >7{,}7118>\log2000 .
$$
Así queda verificada la reducción del umbral del ensayo previo.

## 6. Implicación condicional, recorte y ejemplo de §7

Tomo $\lambda\ge1$ y ahora escribo $U=\lambda R\le10^{-9}/L^3$. Mantengo $S,T,h$ y la medida anterior. Sea
$$
 K_0=(10^5LU)^{-1},\qquad \Omega=\{(i,j)\mid y>0,\ K_0<x\le2\sqrt s\}.
$$
La hipótesis (21) pide que **exista** un certificado (3) tal que para **toda** elección de las clases de $S,T$,
$$
 \mathbb E[x(x-1)(x-2)\mathbf1_\Omega]\le B_0s^3/(n\lambda).
$$
Una cota sin peso de $s^3/\lambda$ para las ternas ordenadas en ese rango en $I$, válida para todas las elecciones, basta. Se aplica a las clases ya trasladadas para cada $j$, se multiplica por $B_0/n$ y se promedia. Contar también los sitios con $y=0$ en esa cota sin peso solo la hace más exigente.

**Masa retirada.** Supongo $Y\le0{,}0313U$. Para $0<x\le K_0$ el cruce cuesta $\le K_0Y\le0{,}0313/(10^5L)$. Para $x>2\sqrt s$ compruebo la prueba de [B-218 (1)](../../packets/incidencias_altas/informe.md) directamente para cada $j$. El cálculo usa solo $r^3>n$, también cuando $F<1/e$. Si $J$ sitios altos suman grado $V$ y cada primo $p$ de $S$ incide en $b_p$ de ellos, entonces
$$
 V^2/s\le\sum_S b_p^2\le V+2J(J-1)\le V+V^2/(2s).
$$
Cada par de sitios distintos comparte como máximo dos primos y $2J\sqrt s\le V$. Sigue $V\le2s$ aun si $V=0$, y $\sum_{\rm altos}x^2\le sV\le2s^2$. Así $\mathbb E[x^2\mathbf1_{\rm altos}]\le2B_0s^2/n$. Por (15) y (3), $\mathbb E y^2\le\beta^2+t^2/h+\mathbb E y<3$. Cauchy acota el cruce retirado en la cola alta por $\sqrt{6B_0}s/\sqrt n<5s/\sqrt n$.

Para descontar ambas colas hay que volver al error $st/h$ de (15), antes de redondear a $0{,}999$. Dividiendo por $m\beta\ge0{,}17s/(1{,}21r)$, la suma de las tres pérdidas relativas queda acotada por
$$
 n^{-0{,}07}+
 \frac{0{,}0313\cdot1{,}21}{10^5\cdot0{,}02\cdot0{,}17}
 +36n^{-0{,}13}<0{,}001 .
$$
Por ello $\mathbb E[xy\mathbf1_\Omega]\ge0{,}999m\beta$. Al expandir el cubo restringido a $\Omega$, el término de ternas usa (21) y los términos inferiores cuestan $<5$ por (15). Ahora
$$
 s^3/(n\lambda)\ge 0{,}02^3/(L^3U)\ge8000,\qquad
 \mathbb E[x^3\mathbf1_\Omega]<3{,}051s^3/(n\lambda).
$$
También $9/L^2+0{,}0313U<0{,}001\beta^2$. Hölder sobre $\Omega$ da $Y>0{,}0313265U$, contradicción. Para $H=\lceil(\kappa+\epsilon)LrU\rceil$ se conserva el mínimo para $\log H$ porque $U\ge R$, y $H/r\le(\kappa+2\epsilon)LU<10^{-5}$ por la cota superior de $U$. El borde cuesta como máximo el mismo porcentaje de $U$ que de $R$. Sigue (2) con $U$ y $F-E\ge\kappa_*U$. No se altera la definición de $R$ en la localización de $F$.

**Ejemplo de centro común.** Para $\lambda=1$ la hipótesis se sigue de la unicidad de la terna. Para el ensayo sin el límite superior de grado, $h<n$, $s>4$ y $s\,10^5LU>2000\,rR>1$. Fijado el certificado, la suma sobre $1\le u\le n-h$ de los promedios $h^{-1}\sum_{j=1}^h w_{u+j}$ es $\ge1-B_0h/n$, por omisión de exactamente $h$ sitios para cada $j$. Elijo un centro con promedio al menos $(1-B_0h/n)/(n-h)$ y hago pasar por él todas las clases de $S,T$. En $u+j$ se tiene $x=s$, $y=t>0$. El cociente entre el momento sin techo de grado y el lado derecho de (21) es al menos
$$
 \frac{\lambda}{B_0}\left(1-\frac1s\right)\left(1-\frac2s\right)
 \frac{1-B_0h/n}{1-h/n}.
$$
Los factores posteriores a $\lambda/B_0$ tienden a uno. Esto excluye una ganancia divergente en la versión sin recorte. El centro de grado $s$ queda fuera de $\Omega$ en (21).

**Escala sugerida.** La elección $\lambda=1/\sqrt{RL}$ satisface $\lambda\ge1$ y $U=\sqrt{R/L}\le10^{-9}/L^3$ porque $L^5e^{-0{,}08L}<10^{-18}$. A partir de (13) y la cota inferior de $F$,
$$
 (4/7)^{3/2}\frac{n^{-\delta/2}}{\sqrt L}\le U
 < e^{1{,}68}\frac{n^{-\delta/2}}{\sqrt L}.
$$
Si se prueba (21) con esta elección, la constante de separación supera $0{,}00162375$ en esa escala al multiplicar el extremo inferior por $\kappa_*$. [B-228](../../packets/brecha_entera/alcance.md) ya ofrece $0{,}09520$ para todo $n$ suficientemente grande en la misma escala, con su propio conjunto de dependencias y sin umbral explícito. La cota incondicional nueva es de escala menor. Ninguna de estas minoraciones decide si $F-E$ tiende a cero. La cota general de primer orden $1/e$ y las dos preguntas del #688 quedan como antes.

**Primer paso siguiente.** Al contrastar un recuento para B-241 con (21), fijar el mismo $r=n^F$ de cada tamaño y reconstruir, por cada $j$, la suma de ternas ordenadas en $K_0<x\le2\sqrt s$. Si se cuentan subconjuntos de tres, multiplicar por seis. Si se marca un tercer primo por cada pareja sin ordenar, multiplicar por dos. Comparar el total con $s^3/\lambda$ antes de cargar los pesos y comprobar que el $\lambda$ utilizado para definir $K_0$ es ese mismo factor. Este dictamen no examina la prueba posterior de B-241.

## 7. Alcance de la lectura y reproducción

**Fuentes.** Leí por completo el informe y el programa de B-240, el [dictamen sobre B-236](../../statement_checks/lectura27b/revision.md) y [su anexo](../../statement_checks/lectura27b/anexo.py), las diez entradas de la ficha y los informes de B-233 a B-236. Contrasté los enunciados y las demostraciones de los once módulos de `Fractional` y `Dual`, los diecinueve `Gap` y las definiciones en [RealBridge](../../../RealBridge.lean). Para el paso finito revisé además los argumentos originales sobre precios, momentos, filas ponderadas, traslados y clases simultáneas. Incluí los dictámenes de [momento](../lectura_momento/informe.md) y [traslado](../lectura_giro/informe.md). Para el antecedente sin pesos de (17) cotejé la [ronda 6](../../../concentracion/ronda6/redundancia.md).

La lectura de antecedentes auxiliares fue parcial. En B-228 consulté el [alcance](../../packets/brecha_entera/alcance.md), los pasajes pertinentes de §§1–2, 4, 7 y 8.1 y el inicio de [su revisión](../lectura_exponentes/informe.md). En B-218 examiné el recorte de (1) y §7. En B-209 y [B-227](../../packets/energia_espectral/informe.md) examiné las cribas de §5.1 y §3.4 respectivamente. En los módulos auxiliares de recuento por congruencias y de cotas asintóticas seguí los pasos pertinentes. No audité de nuevo toda la cadena asintótica de B-236, los determinantes de B-218 y B-228 ni Mathlib. La prueba escrita aquí reconstruye las implicaciones necesarias sin usar esos resultados asintóticos. La comparación con Lean es textual. No ejecuté Lean.

**Control del autor.** Las primeras veinte potencias impares en `log_corto` dejan un resto entre cero y $2z^{41}/(41(1-z^2))$ para $z=(x-1)/(x+1)$ después de reducir $1\le x\le2$. Los demás factores proceden de extraer potencias de dos. Para $e$ después de grado 15, el resto es menor que $17/(16\cdot16!)$ al mayorar las razones sucesivas por $1/17$. Revisé el sentido de los extremos de estos intervalos, la tabla de racionales del ensayo previo y la monotonía de los errores con $L$. El programa comprueba los márgenes de los argumentos, con la justificación de la uniformidad a cargo de la prueba escrita.

En los 96 intervalos de `cuadrados` el primer entero siempre es mayor que $z$, de modo que allí se pueden contar todos los primos. En `frontera`, $n=5$ y $n^c=1{,}9$, se pierden dos impactos al quitar el primo 2, frente al coste $10/19$ sin redondeo. En `cruces`, los pesos se dividen por su suma y por $h$ al convertir el acumulado en media. Con $n=6$ y pesos uniformes la diagonal en (17) aporta $1/6$ y $y(y-1)$ siempre es cero. El mutante falla justamente allí. En `recorte` los dos centros difieren en $13\cdot17$, por lo que comparten dos primos y mantienen grado 9, mayor que $2\sqrt{16}$. Estos son ensayos de las identidades finitas.

**Control independiente.** [control.py](control.py) usa enteros y fracciones de la biblioteca estándar. Para invertir la exponencial en $0\le t\le8$ empleo el polinomio de Taylor $S_{48}$ y
$$
 S_{48}(t)\le e^t\le S_{48}(t)+\frac{t^{49}}{49!\,(1-t/50)} .
$$
La bisección da encierros de anchura $10^{-11}$ para los logaritmos utilizados y exige una comparación concluyente en cada paso. Para $\alpha$ uso la serie alternada hasta los grados 17 y 18. Para $t^a e^{-bt}$ controlo $bt\ge a$ desde el umbral pertinente y uso $e>2{,}7$. Así se comprueban los márgenes de §§2–6, incluidos los rectángulos de (11), las dos colas para $K$ y las tres conversiones de escala.

* Para (11) tomo $d=2^{149}$ y 25 valores de $x\ge e^{100}$ a ambos lados de los saltos. El mutante incluye $d=x/(j+1)$. En $x=2^{150}$ atribuye longitud uno a la potencia $d$ para $j=1$, cuya parte fraccionaria es cero. Esto detecta el error antes de aplicar ninguna cota de primos.
* Para el cambio $v=t/d$ en (12) comparo exactamente 153 intervalos con extremos enteros y racionales. En $m\le t<m+1$, $V(t)/t=U(m)/t-\log(m!)/t^2$. Integro por tramos y confronto el resultado con la suma por potencias primas usando $\int_1^v\{u\}\,du/u^2=\log v+\lfloor v\rfloor/v-\sum_{j\le v}1/j$. Para cada base $p$, multiplico el coeficiente de $\log p$ por la mayor potencia $D$ de $p$ que no excede el extremo superior. Los factores $D/d$ son enteros, así que puedo representar ese coeficiente multiplicado como $\log q+r$ con $q,r$ racionales y comprobar ambos por separado.
* En (9) y en la cancelación de los techos comparo coeficientes racionales de cada $\log q$, con la valoración de $n!$ calculada por divisiones sucesivas y las potencias de cada primo separadas. Cubro 300 pares $(n,X)$ en 16 tamaños de 6 a 169, usando $X=1$ y cada primo hasta $n$. Para (19) reconstruyo los coeficientes por la suma sobre $k$ coprimos, compruebo la identidad fila por fila del §5 y el resto de los cuadrados en cuatro intervalos por cada uno de 25 valores de $z$ hasta 64, incluidos intervalos con primos $\le z$.
* Para (5) rehago el salto de B-228 §8.1 en $n=23$. Los primos $>3$ dan capacidad 19. Al devolver 3 sirven las masas $(3/10,7/20,7/20)$ módulo 3 y $36/460$ o $13/460$ módulo 23 según que el sitio sea o no múltiplo de 3, con los demás primos uniformes. Así $r=3$. Eligiendo clase 1 en todos ellos se pasa de 10 a 5 huecos. Con $n^c=2999/1000$ la fórmula sin redondeo solo daría $46/2999$.
* Para (17) verifico la identidad polinómica en $\{0,1,2,3\}^3$, suficiente por interpolación de grado a lo sumo tres en cada variable. Compruebo los productos cíclicos en 343 ternas. Para los cruces tomo $n=97$, $h=57$, los primeros 16 primos mayores que 5 en $S$ y los seis siguientes hasta 97 en $T$. Uso pesos uniformes y pesos alternos 19 y 20 con cuatro ceros, normalizados y con (3) verificada. Pruebo las cinco clases del primo añadido 5, un centro común elegido por máxima masa en una ventana y dos centros a distancia 7 de grados 9 y 8. Así se ejercitan ambos lados de $2\sqrt s=8$, incluido el extremo que se retiene. El ejemplo usa umbral inferior 2 y factor de prueba 8. Con el centro común la cota de ternas con recorte se cumple y la versión sin el tope de grado falla. El ensayo comprueba las operaciones finitas en esa familia de prueba. No presupone $5=97^F$ ni da evidencia de (21) para toda asignación.

**Pruebas adicionales de fallo.** Probé por separado seis cambios en memoria del control independiente, pasando cada variante a `python3 -B -O -c`. Todos produjeron `VIOLATION:` y código 10. Indico qué operación distingue cada caso.

| Cambio en el control | Primer fallo |
|---|---|
| Omitir $1/d$ al cambiar de variable en (12) | $X=1$, $Z=21/10$, $p=2$ |
| Sustituir en la identidad de techos $\#\{p\in P'\mid p\nmid n\}$ por $\#P'$ | $n=6$, $X=1$, $q=2$. La sustitución sí sirve como cota superior. |
| Contar todos los primos en el mayorante cuadrático de (19) | $z=2$, $J=\{2,3,4\}$. El cuadrado solo cubre el primo 3. |
| Omitir $1/x$ con $x=n^c$ en el coste de (5) | $n=23$, $x=2999/1000$ |
| Quitar $Y$ en la primera cota de (17) | Cruce de las dos franjas en $n=97$ |
| Retirar también $x=2\sqrt s$ del momento de (21) | El centro de grado 8 de la prueba con dos centros deja de contribuir. |

**Reproducción.** Con Python 3.12.14 desde la raíz de la copia ejecuté estas cuatro modalidades por programa. Repetí las cuatro del control independiente desde `docs/` con la ruta absoluta.

~~~sh
for programa in research/statement_checks/lectura27b/anexo.py research/packets/efectivo/verificar.py research/reviews/lectura_efectivo/control.py
do
  python3 -B "$programa"
  python3 -B "$programa" --self-test
  python3 -B -O "$programa"
  python3 -B -O "$programa" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/efectivo/verificar.py research/reviews/lectura_efectivo/control.py
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Cada pareja de salidas dio respectivamente códigos 0 y 10, idéntica con y sin optimización y con el canal de errores vacío.

~~~text
CONTROL_OK asignaciones 494 cambios 14622 traslados 32770 balances 52088 log_n_min 1000000000
VIOLATION: n=3, extremo superior de la franja, 2 > 0
CONTROL_OK intervalos 96 casos 264 traslados 65840 dos_centros 257 log_n_min 1000 ejemplo 4600000
VIOLATION: diagonal en el apoyo, n = 6 1/6 > 0
CONTROL_OK capas 25 integrales 153 techos 300 intervalos 100 casos 20 traslados 1140
VIOLATION: (11) d=2^149 x/d=2 longitud 1 != 0
~~~

Los 98 bytes de la salida normal de B-240 coinciden con el recibo del autor, SHA-256 `82ea4aed096d3038f30efdf36ef6208dc93b55cbcd1b76f294dfaaa5ceb6bd83`. La inspección estricta de los dos controles de B-240 dio cero errores y cero avisos. Pasaron `git diff --check` y el control público de la copia con 2 305 archivos, 436 módulos, 236 lemas y objetivos, 99 investigaciones y cinco reservas. Para ambos archivos nuevos comprobé además `git diff --no-index --check /dev/null RUTA`, sin diagnósticos y con código 1 por diferencia.

### Huellas y vigencia

Coinciden los SHA-256 de las 10 fuentes de la ficha B-240, las tres evidencias del productor, las 27 filas de su §8 y las 30 entradas de fuentes y 59 de evidencia de los ocho relevos de B-233 a B-236. Además cotejé los dos manifiestos de fuentes y el de premisas indicados abajo, que reúnen 48 módulos y tres extractos. En conjunto son 90 archivos distintos verificados. Al contrastar con `main` en `e3185e7e8f7abae14e83b37783eaa5243cb3858a`, versiones 73/11/124, seguían iguales esos archivos, las fichas y relevos examinados y mi reserva. La tabla identifica los documentos de entrada, los manifiestos y el control independiente. La huella del catálogo corresponde a la copia de revisión.

| Ruta desde la raíz | SHA-256 |
|---|---|
| `research/packets/efectivo/informe.md` | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |
| `research/packets/efectivo/verificar.py` | `5b2ddc24a45bf606cb8c9902a5a0d546e07fd0fe04407e602abcbc4eed64a379` |
| `research/packets/efectivo/gate0_receipt.json` | `fd592ee32edd65295108b3d685e2afc4f0b47f6bea1cca4fe69b4a3d2eb9c474` |
| `research/statement_checks/lectura27b/revision.md` | `3ba5a3ae88d93af02d584413c17a81a4a416b7a1f038f1857d2997474772f2cc` |
| `research/statement_checks/lectura27b/anexo.py` | `83389af984a7c2a90b13330104aace4eb6dda9154d66bb18bd12ca4ad3a85d4a` |
| `research/statement_checks/lectura27/fuentes.sha256` | `a6bb3575d2261faa4ddb920439b987344d9c6827095ad5455362921a06c25c19` |
| `research/statement_checks/lectura27b/fuentes.sha256` | `a2e1f9474a402a18b53d22c59614639fad125d942154abf17f756af959730673` |
| `research/statement_checks/lectura27b/premisas.sha256` | `83112f5d16859a153e740dbac605ecc56c692b69ca201109a71e03ebbfa9fb3f` |
| `WeightedCover.lean` | `c91ac2786aecfded17066ecf70c2775dbbcfe07b3b06fcdf49b810a8d487d280` |
| `research/reviews/lectura_exponentes/informe.md` | `512d8cf652111c7f44a5ca8cdaed1d562e96cfdcc994581559d2a2469116724e` |
| `docs/research/priority-state.json` | `f229d731427bc49951a42261de694572c4f9557ed96b1abd7c18a13917aa28a4` |
| `research/reviews/lectura_efectivo/control.py` | `e92c9317e978fe986a369b0e7262381f2fec095ba918f21788c1acfeee8486bc` |
