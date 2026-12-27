# B-224 · Compresión de perfiles y desplazamiento de la primera pareja

**Propuesta de `lectura_defecto` para otra revisión.** Codex,
26 de diciembre de 2026. Esta nota es posterior al
[dictamen sobre B-224](informe.md) y queda fuera de él.
Las referencias numeradas remiten al
[informe del orquestador](../../packets/defecto_mitad/informe.md),
SHA-256 `87e6e801e15e22590cb7848578abb53c1ef44e5af2d31151da1ffa57e1cb8290`.
Se usan su prueba y sus tablas sin una nueva búsqueda.

## Proposición

Bajo las mismas hipótesis de (10), para el corte inferior $n^{1/e}$ y
$L=\log n$, sean $a_n$ el mayor valor posible del primer $p/n>1/2$
que usa una pareja con probabilidad positiva en un reparto fraccionario
completo y $a_*$ el cero de $\Gamma$ en $(1/2,1)$. Entonces
$$
 \boxed{0{,}738706<a_*<0{,}740701}
$$
y, escribiendo $x_n=L(a_n-a_*)$,
$$
 0{,}02769 <
 \frac{68674139167}{2479500000000}
 \le\liminf x_n\le \limsup x_n
 \le\frac{145429981}{800000000}<0{,}1818.                       \tag{A}
$$
El argumento controla los dos extremos por separado. Quedan abiertas la
convergencia de $x_n$ y la existencia de una asignación entera.

## 1. Un intervalo con contribución positiva

Para $0\le f\le1$ medible en $[0,1]$ y extendida por cero, sean
$A_f=\int f$, $M_f(t)$ el supremo esencial del peso de una red de paso
$t$, $D_f(t)=M_f(t)-A_f/t$ y $\ell(t)=\log(1/t)$. Usaré
$$
 Z_\alpha(f)=-\int_0^1 D_f+\int_{1/2}^\alpha(M_f-1),\qquad
 T_\alpha(f)=-\int_0^1 \ell D_f+\int_{1/2}^\alpha\ell(M_f-1),\qquad
 \Gamma(\alpha)=\max_{0\le f\le1} Z_\alpha(f).
$$
Los cuatro techos a $10^{-9}$ del verificador en los planes
`libre`, `masa`, `mas` y `menos` dan en (14), (15) y (18)
$$
 \Gamma(a_0)\le-\eta,\qquad
 Z_{a_2}(f)\le\lambda A_f-\mu,\qquad B_4\le-u,\qquad B_{-22}\le v
$$
con $a_0=709/960$, $a_2=1423/1920$,
$$
 \lambda=3/50,\qquad
 (\eta,\mu,u,v)=10^{-9}(153951,48556397,6336910,2321455).
$$
La segunda desigualdad se aplica a perfiles de norma uno. En la primera
basta tomar un maximizador, de norma uno por (13) y la identidad de
escala. En la última $B_{-22}$ conserva la definición de (18), antes
de añadir la cola.

Pongo $b=740701/10^6$, $d=a_2-b=2669/6000000$. Para el perfil B
de [B-222](../../packets/paresfinales/informe.md), aplicando la misma
recta de (13) hasta $b$ resulta
$$
 \Gamma(b)\ge Z_b(f_B)>
 \frac{806006192263}{2700000000000000000}>0.
$$
En efecto, para $q=3/4-b$, $s=(8712542-3046605)/13500$ y
$h=3046606-3500s$ se resta de $0{,}0035738426$ el valor
$q((2h+25000s)/10^7-1)+sq^2/200$. Por unicidad, $a_0<a_*<b$.

Sea $a_0\le\alpha\le b$ y $\|f\|_\infty=1$. Por (16) y $M_f\ge1$,
$$
 \int_\alpha^{a_2}(M_f(t)-1)\,dt\ \ge
 d\,s_f,\qquad s_f=\frac{A_f-a_2}{1-a_2}.
$$
Basta integrar sobre $[b,a_2]$ usando que $(A_f-t)/(1-t)$ decrece en
sentido amplio. Por tanto
$$
 [\lambda(1-a_2)-d]s_f
 \ \ge\ \mu-\lambda a_2 + Z_\alpha(f).                         \tag{B}
$$
El coeficiente izquierdo es $181037/12000000>0$. Para
$Z_\alpha(f)\ge0$ se obtiene
$$
 A_f\ge a_2+(1-a_2)\frac{\mu-\lambda a_2}{\lambda(1-a_2)-d}
 =\frac{70498594427}{86897760000}
 > A_0:=0{,}81125 .
$$
Por el margen estricto también $A_f>A_0$ eventualmente para cualquier
sucesión de esos perfiles y cortes con $Z_\alpha(f)\to0$. Vuelvo a (16)
para tales perfiles. Las dos cotas útiles son
$$
\begin{array}{ll}
 M_f(t)-1>s_0=0{,}2708 & (1/2<t\le a_2),\\
 M_f(t)-1>s_1=0{,}272  & (1/2<t\le b).
\end{array}
$$
En los extremos de la derecha las cotas con $A_0$ son
$673/2485$ y $70549/259299$, respectivamente.

## 2. Comparar un corte con otro menor

Para $1/2<\gamma<\alpha\le1$, $r=\gamma/\alpha$ y $f$ de norma uno
con $J_0(f)<\infty$, pongo $g(x)=f(x/r)$. La compresión conserva la
norma uno, da soporte en $[0,r]$ y masa $rA_f$. Para $t\le r$ se
cumple $M_g(t)=M_f(t/r)$ por cambio de fase. Para $t>r$ se tiene
$M_g(t)=1$ pues la red ve a lo sumo un punto del soporte y el supremo
esencial coincide con la norma. Por consiguiente
$$
 J_0(g)=rJ_0(f)+\int_r^1(1-rA_f/t)\,dt
       =rJ_0(f)+(1-r)-rA_f\log(1/r).
$$
En $Z_\gamma(g)$ la integral de banda cambia a
$r\int_{1/(2r)}^\alpha(M_f-1)$. Como $1/(2r)<\alpha$ y
$0\le M_f(t)-1\le1$ para $t>1/2$, se obtiene
$$
\begin{aligned}
 \Gamma(\gamma)&\ge Z_\gamma(g)\\
 &= r Z_\alpha(f)-(1-r)+rA_f\log(1/r)
      -r\int_{1/2}^{1/(2r)}(M_f-1)\\
 &\ge r Z_\alpha(f)-\tfrac32(1-r)+rA_f\log(1/r).
\end{aligned}                                                       \tag{C}
$$
Como prueba del factor $3/2$, con $f=1$ en el intervalo se tiene
$M_f=2$ para $1/2<t<1$. La última desigualdad de (C) es entonces
igualdad.

**Extremo izquierdo de $a_*$.** Tomo $\alpha=a_*$, un maximizador
$f_*$ en ese punto y $\gamma=a_0$. Así $r=a_0/a_*$, $Z_\alpha(f_*)=0$
y $A_{f_*}>A_0$ por (B). Con $\log(1/r)\ge1-r$, (C) da
$$
 \eta\le-\Gamma(a_0)\le(1-r)(3/2-r A_{f_*}).
$$
Como $r>a_0/b$ y $1-r=(a_*-a_0)/a_*$,
$$
 a_*>a_0+\frac{\eta a_0}{3/2-A_0a_0/b}
 =\frac{1089074206933827677}{1474299570000000000}>0{,}738706.
$$

**Crecimiento a la derecha del cero.** Ahora $a_*<\alpha\le b$ y
$\gamma=a_*$. Se comprime el maximizador de $\Gamma(\alpha)$ con
$r=a_*/\alpha$. Dicho perfil tiene norma uno y $A_f>A_0$ por la
positividad de su valor y (B). Dividiendo (C) por $r$,
$$
 \Gamma(\alpha)\le\tfrac32(\alpha/a_*-1)-A_0\log(\alpha/a_*),
 \quad
 \limsup_{\alpha\downarrow a_*}
 \frac{\Gamma(\alpha)}{\alpha-a_*}
 \le\frac{3/2-A_0}{a_*}\le K:=\frac{3306}{3545}.                \tag{D}
$$
En la última cota se usó $a_*>a_0$. Ninguna comparación expande
el perfil fuera del intervalo.

## 3. Perturbación en los dos sentidos

Aquí $J_0$ es el coste de paso completo hasta uno, y el término de
banda es el que figura en $Z_\alpha$. Fijo $c>0$ y tomo $\alpha=a_*+c/L\le b$ eventualmente. Según (11) y
(12),
$$
 a_n>\alpha\iff \Gamma_n(\alpha)\le0,\qquad
 \Gamma_n(\alpha)=U_L+o(1/L),\quad
 U_L=\max_f (Z_\alpha(f)+T_\alpha(f)/L).
$$

**Minoración de $\liminf x_n$.** Sea $f_L$ un maximizador de $U_L$.
Como el perfil $f_*$ tiene momento finito, su valor en este objetivo
tiende a cero. Por otra parte $\Gamma(\alpha)\to0$ y $T_\alpha(f)$
está acotado superiormente por una constante común. Se sigue
$U_L\to0$ y $Z_\alpha(f_L)\to0$. Para $L$ grande, $U_L$ supera el
valor del perfil nulo, que tiende a $-(a_*-1/2)$. Por la identidad
de escala de §6.1 del autor, todo maximizador tiene entonces norma
uno. La estimación (B) da $A_{f_L}>A_0$ eventualmente.

Entre $\alpha$ y $a_2$, el incremento de $Z+T/4$ es la integral de
$(1+\ell/4)(M_{f_L}-1)$, al menos $d s_0$. Por (18),
$Z_\alpha(f_L)+T_\alpha(f_L)/4\le-u-d s_0$. Luego por (D),
$$
 L\Gamma_n(\alpha)
 \le (L-4)\Gamma(\alpha)-P+o(1)
 \le cK-P+o(1),\qquad
 P=4(u+d s_0)=96860563/3750000000.
$$
Todo $0<c<P/K$ da $x_n>c$ eventualmente.

**Mayoración de $\limsup x_n$.** Uso el perfil fijo $f_*$. Al pasar
de $a_*$ a $a_2$ el incremento de $Z-T/22$ es al menos
$(1-0{,}7/22)d s_0$, ya que $\ell\le\log2<0{,}7$ en el tramo. En
(18) se añade la misma cola de (20), menor que $0{,}00094$ después
de multiplicar por 22. Así
$$
 -T_{a_*}(f_*)\le N:=22v+0{,}00094-(22-0{,}7)d s_0
 =2472309677/50000000000 .
$$
Entre $a_*$ y $\alpha$ la ganancia en $Z$ es al menos $s_1c/L$ y el
momento no decrece. Por (12),
$L\Gamma_n(\alpha)\ge c s_1-N+o(1)$. Todo $c>N/s_1$ da
$x_n\le c$ eventualmente.

Se obtiene (A) con $P/K$ y $N/s_1$. Los márgenes al comparar con
las dos cifras decimales son
$$
 P-0{,}02769 K=\frac{16784167}{2658750000000}>0,\qquad
 0{,}1818 s_1-N=\frac{170323}{50000000000}>0 .
$$

## 4. Barrido adicional del perfil B

Este contraste independiente de (A) conserva todos los nudos de B y
la prueba del [§3 del dictamen](informe.md). Cambia solo el corte de
la integral, de $1/365$ a $1/1400$. Se obtienen 123 673 intervalos
entre eventos. Se integra por cuerdas con hasta 16 bisecciones y
redondeo superior a $10^{-20}$. La cola que se resta es ahora
$f_B(0)/(2\cdot1399)+V'/(32\cdot1400^2)$, con $V'$ la variación de
las pendientes en coordenadas unitarias. Tras restar también las
cuerdas y la longitud de banda al minorante de $A_{f_B}\log1400$, el
resultado redondeado hacia abajo a $10^{-13}$ es $0{,}0035877544935$.
En particular $Z_{3/4}(f_B)>0{,}0035877544$.

Repetir la cuenta de §1 con este último decimal en lugar de
$0{,}0035738426$ da las cotas estrictas siguientes.

| $\alpha$ | Minorante de $Z_\alpha(f_B)$ |
|---|---:|
| $0{,}740666$ | $50284362007/675000000000000000$ |
| $0{,}74068$ | $9668434207/1687500000000000$ |
| $0{,}74071$ | $481799241583/27000000000000000$ |

La primera línea afina a $a_*<0{,}740666$ el extremo derecho de la
proposición. Se ha conservado la prueba de (A) con el corte original
del barrido. Las dos últimas líneas, por la restricción del reparto de
B-224 §6.4, exigirían respectivamente más de $0{,}00000572\,Q$ y
$0{,}00001784\,Q$ parejas en $(n/2,\alpha n]$ cuando hay $o(Q)$
huecos finales al corte crítico, con $Q=n/\log n$. Se cuentan las
parejas del mismo reparto. Las cuotas se solapan y no se suman.

## Comprobación y siguiente paso

`python3 research/reviews/lectura_defecto/control.py --compresion`,
también con `-O`. El [control](control.py) contrasta los cuatro techos
con los valores racionales de las tablas, el minorante de B, el área,
las pendientes y las fracciones anteriores. El argumento de compresión
y el paso al límite son prueba escrita. Por separado habría que
controlar el promedio de $M_f-1$ inmediatamente a la derecha del cero
para perfiles próximos al óptimo. La estimación (D) solo da una cota
superior del crecimiento de $\Gamma$.
