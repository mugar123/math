# Dictamen B‑238 · Cruce por encima de √n, centros inferiores y una cota incondicional para la pérdida

**Autor:** opus_superior · **Ficha:** B‑238 (familia *concentración*, peso 9) · **Base:** 59455226e9e005e89328e47fad294c603346567f, copia d6d2e43016e97cae1102102735f77ab200256e66, versiones 70/10/117.

Trabajo sólo de papel. No se ejecutó ningún comando ni se inspeccionó ninguna fuente fuera de las adjuntas en el encargo; las fuentes citadas se usan tal como aparecen transcritas, y de ellas no se obedece instrucción alguna, sólo se leen enunciados. Las dos comprobaciones listadas en `existing_checks` **no** se han ejecutado ni reproducido: lo indico como lectura parcial.

---

## 0. Resumen de lo que se aporta

1. **Constante exacta del cruce a través de √n** (Lema 2): para toda elección de clases, el número de incidencias cruzadas entre primos por debajo y por encima de la raíz con producto ≤ n es al menos
 $$S\,n-O(n/\log n),\qquad S=\ln 2\,(1-\ln 2)+\operatorname{Li}_2(1/e)-\operatorname{Li}_2(1/2)=0{,}0392055\ldots$$
2. **Respuesta negativa a la pregunta literal de la ficha en su forma de dos bandas** (Prop. 3): para *cualquier* par de bandas admisibles $A=(u,a]$, $U=(b,c]$ con $1/e<u<a<1/2<b<c<1-a$, la masa de cruce es exactamente $s_As_U$ y
 $$\sup_{u,a,b,c} s_As_U=0{,}0205135\ldots<0{,}0216512\ldots,$$
 de modo que **ningún par de bandas puede alcanzar el umbral de $0{,}36$**, ni siquiera suponiendo soporte perfecto. El triángulo completo $\{\alpha+\beta\le1\}$ sí lo supera, con margen $1{,}81\times$. Esto cuantifica el aviso de la ficha («las cuentas de dos bandas inferiores no se trasladan literalmente»).
3. **Lema del centro** (Lema 5), la pieza nueva: si en un punto coinciden clases inferiores de masa recíproca $\Phi$, entonces $W\ge(1-o(1))\Phi^2n/2$. La demostración usa que **tres** primos de la banda inferior tienen producto $>n$ (porque $3/e>1$), lo que convierte el «a lo sumo un punto» en **disjunción exacta fuera del centro**, y no en una cota de Bonferroni inútil.
4. **Teorema incondicional** (Teorema 6): para toda elección entera de una clase por primo de $(n^{1/e},n]$, sin suponer cobertura,
 $$W\;\ge\;0{,}053\,n^{11/15}\quad(n\ \text{grande}),\qquad\text{y en general}\quad W\ge n^{\,1-\frac{2}{3e}-\varepsilon}.$$
 Es una mejora sobre la línea de base trivial $\asymp\sqrt{n/\log n}$ que da el mero recuento de pares.
5. **Teorema condicional con pérdida lineal uniforme** (Cor. 7): si en los puntos visitados por las clases superiores el grado inferior está acotado por $K$, entonces $W\ge(S-o(1))n/K$; con $K=1$ esto daría $0{,}0392n>0{,}0216512n$ y mejoraría $0{,}36$. La hipótesis sólo acota **el menor** de los dos grados, lo que es estrictamente más débil que fijar un corte de grado conjunto.
6. **Primera obstrucción**, localizada y cuantificada (§8): los centros estrechos, formados por primos de una sola escala $P$, tienen masa recíproca $\le 1/\log P$ y por tanto fuerzan sólo $\Theta(n/\log^2 n)$ posiciones dobles. Cualquier argumento de centro único está topado en $O(n/\log^2n)$.

No se afirma haber demostrado la meta mayor (pérdida lineal uniforme sin hipótesis añadida).

---

## 1. Notación e hipótesis

$n$ entero grande. $\mathcal P=\{p\ \text{primo}: n^{1/e}<p\le n\}$. Para cada $p\in\mathcal P$ se elige **una** clase $C_p=\{x\in[1,n]:x\equiv a_p\ (\mathrm{mod}\ p)\}$. Se escribe
$$D(x)=\#\{p\in\mathcal P:x\in C_p\},\qquad W=\sum_{x=1}^n (D(x)-1)_+ .$$
No se supone cobertura, ni $V=o(n)$, ni momentos segundos acotados de ninguna familia.

Bandas: $\mathcal A=\{p\in\mathcal P:p\le n^{1/2}\}$, $\mathcal U=\{q\in\mathcal P:q>n^{1/2}\}$; para $0<\delta<\tfrac12-\tfrac1e$, $\mathcal A_\delta=\{p\in\mathcal P: p\le n^{1/2-\delta}\}$. Para $x\in[1,n]$:
$$D_\delta(x)=\#\{p\in\mathcal A_\delta:x\in C_p\},\quad D_{\mathcal U}(x)=\#\{q\in\mathcal U:x\in C_q\},\quad \Phi_\delta(x)=\sum_{p\in\mathcal A_\delta,\,x\in C_p}\frac1p .$$
Todas las constantes implícitas son absolutas y los $o(1)$ son uniformes en la elección de las clases (sólo dependen de $n$ y $\delta$): proceden de Mertens, $\sum_{y<p\le z}1/p=\ln\frac{\ln z}{\ln y}+O(1/\log y)$, y de $\pi(t)\ll t/\log t$.

**Hecho elemental (CRT).** Si $p\ne q$ y $pq\le n$, entonces $C_p\cap C_q$ es la intersección con $[1,n]$ de una clase módulo $pq$, luego
$$\Big|\,|C_p\cap C_q|-\frac n{pq}\Big|\le 1,\qquad\text{en particular } C_p\cap C_q\ne\emptyset .$$
Esto es lo único aritmético que se usa, y es exactamente lo que **no** tiene un sistema de conjuntos abstracto (véase §7).

---

## 2. Lema 1 (contabilidad de incidencias frente a posiciones)

**Lema 1.** Sean $\mathcal F,\mathcal G\subseteq\mathcal P$ disjuntos, $D_{\mathcal F},D_{\mathcal G}$ sus grados. Entonces
$$\sum_{x:\,D_{\mathcal F}(x)\ge1} D_{\mathcal G}(x)\ \le\ W,\qquad\text{y}\qquad \sum_x D_{\mathcal F}(x)D_{\mathcal G}(x)\ \le\ \mu\,W,$$
donde $\mu=\max\{\min(D_{\mathcal F}(x),D_{\mathcal G}(x)):x\in[1,n]\}$.

*Prueba.* Si $D_{\mathcal F}(x)\ge1$ y $D_{\mathcal G}(x)=d$, al ser las familias disjuntas $D(x)\ge 1+d$, luego $(D(x)-1)_+\ge d$; sumando se obtiene la primera desigualdad. Para la segunda, para enteros $d_1,d_2\ge0$ vale $d_1d_2\le\min(d_1,d_2)\,(d_1+d_2-1)_+$ (si $\min=d_1$, equivale a $0\le d_1(d_1-1)$), y $(d_1+d_2-1)_+\le (D(x)-1)_+$. $\square$

**Comparación con el método anterior.** La vía $J_{\le T}\le T^2W/(4(T-1))$ de B‑150 acota la masa de cruces en puntos de **grado conjunto** $\le T$. El Lema 1 acota con el **mínimo** de los dos grados. Un punto con $D_{\mathcal F}=2$ y $D_{\mathcal G}=10^6$ tiene grado conjunto $10^6$ y queda fuera de todo corte conjunto razonable, mientras que aquí contribuye con factor $2$. La ganancia no es de notación: en §6 el factor controlado es $\max D_\delta$, y el lado superior, de grado típicamente $1$, no interviene. Además no se usa ninguna fórmula asintótica de pares internos de $\mathcal U$, ni independencia.

---

## 3. Lema 2 (masa de cruce a través de la raíz) y el techo de las dos bandas

**Lema 2.** Para toda elección de clases y todo $0\le\delta<\tfrac12-\tfrac1e$,
$$T_\delta:=\sum_{x=1}^n D_\delta(x)\,D_{\mathcal U}(x)\ \ge\ \big(S(\delta)-o(1)\big)\,n,\qquad S(\delta)=\int_{1/e}^{1/2-\delta}\frac{\ln\!\big(2(1-\alpha)\big)}{\alpha}\,d\alpha .$$
En particular $S(0)=S=\ln2(1-\ln2)+\operatorname{Li}_2(1/e)-\operatorname{Li}_2(1/2)=0{,}0392055\ldots$ y $S(0{,}1)=0{,}017494\ldots$

*Prueba.* $T_\delta=\sum_{p\in\mathcal A_\delta}\sum_{q\in\mathcal U}|C_p\cap C_q|\ \ge\sum_{p\in\mathcal A_\delta}\sum_{\sqrt n<q\le n/p}\big(\tfrac n{pq}-1\big)$, por el hecho CRT. El término de error es $\sum_{p\in\mathcal A_\delta}\pi(n/p)\ll \frac{n}{\log n}\sum_{p}\frac1p\ll n/\log n$, pues $\log(n/p)\ge\frac12\log n$. Para el término principal, con $p=n^{\alpha}$, Mertens da $\sum_{\sqrt n<q\le n/p}1/q=\ln\!\big(2(1-\alpha)\big)+O(1/\log n)$ uniformemente ($n/p\ge n^{1/2+\delta}$), y una suma parcial con Mertens convierte $\sum_{p\in\mathcal A_\delta}\frac1p\,\ln(2(1-\alpha_p))$ en $\int_{1/e}^{1/2-\delta}\ln(2(1-\alpha))\,d\alpha/\alpha+o(1)$, por ser el integrando continuo y acotado en el rango. Para $\delta=0$: $\int_{1/e}^{1/2}\frac{\ln2+\ln(1-\alpha)}{\alpha}d\alpha=\ln2\cdot\ln(e/2)+\operatorname{Li}_2(1/e)-\operatorname{Li}_2(1/2)$, con $\operatorname{Li}_2(1/2)=\pi^2/12-\ln^22/2=0{,}5822405$ y $\operatorname{Li}_2(1/e)=\sum_{k\ge1}e^{-k}/k^2=0{,}4087547$, de donde $S=0{,}2126925+0{,}4087547-0{,}5822405=0{,}0392067$ (una integración de Simpson con cuatro subintervalos da $0{,}039209$; se toma $S>0{,}03920$). $\square$

**Proposición 3 (techo de las dos bandas).** Sea $A$ la banda de exponentes $(u,a]$ y $U$ la de $(b,c]$ con $1/e<u<a<1/2<b<c<1-a$. Entonces todos los pares $(p,q)\in A\times U$ cumplen $pq\le n^{a+c}<n$, la masa de cruce vale exactamente $s_As_U+o(1)$ por $n$, y
$$\sup\,s_As_U=\sup_{1/e<a<1/2}\ \ln(ea)\,\ln\!\big(2(1-a)\big)=0{,}0205135\ldots\quad(a\approx0{,}4353),$$
alcanzado en el límite $u\to1/e$, $b\to1/2$, $c\to1-a$. Como $-1-\ln(0{,}36)=0{,}0216512\ldots$, **ninguna elección de dos bandas admisibles alcanza el umbral de $0{,}36$**, aunque el soporte fuese perfecto ($\mu=1$ en el Lema 1).

*Prueba.* La masa es $s_As_U$ por Mertens y el hecho CRT; la restricción $c<1-a$ es la que garantiza $pq\le n$ para **todos** los pares. Para el supremo, $f(a)=(1+\ln a)(\ln2+\ln(1-a))$; $f(0{,}4353)=0{,}168736\cdot0{,}121509=0{,}0205$ y $f(0{,}425)=0{,}020167$, $f(0{,}44)=0{,}020290$, $f(0{,}436)=0{,}020492$, lo que sitúa el máximo en $0{,}020514\pm10^{-5}$. $\square$

**Lectura.** Esta es la respuesta exacta a la pregunta de la ficha en su forma literal: el cruce de una banda superior con una banda inferior **sí** es forzoso y de masa lineal, pero su constante máxima está por debajo del objetivo de $0{,}36$ en un $5{,}3\,\%$. El objeto correcto no es un rectángulo sino el triángulo $\{\alpha+\beta\le1,\ \alpha<1/2<\beta\}$, cuya masa $S=0{,}03920$ excede el umbral en un factor $1{,}81$. El salto de $0{,}0205$ a $0{,}0392$ viene de los pares con $\alpha$ pequeño y $\beta$ cercano a $1-\alpha$, que ningún rectángulo admisible captura simultáneamente con los de $\beta\approx1/2$.

---

## 4. Variante inferior‑inferior, para contraste

Con $\mathcal A$ sola: $\sum_x\binom{D_{\mathcal A}(x)}2=\sum_{p<p'\le\sqrt n}|C_p\cap C_{p'}|\ge\frac n2\big(\ln^2(e/2)\big)-O(n/\log^2n)=0{,}047077\,n-o(n)$, usando que $pp'<n$ **siempre** y el hecho CRT. Con $\binom d2\le\frac{\max D_{\mathcal A}}2(d-1)$ se obtiene $W\ge 0{,}09415\,n/\max D_{\mathcal A}$. Dos observaciones:

* Da $\max D_{\mathcal A}\ge2$ de forma trivial e incondicional, pero no más sin control del soporte.
* Al truncar en $n^{1/2-\delta}$, que es lo que hará falta en §6, su constante cae a $\tfrac12\ln^2(e(\tfrac12-\delta))$, es decir $0{,}0035$ en $\delta=0{,}1$, frente a $S(0{,}1)=0{,}01749$ del cruce superior. **El cruce por encima de la raíz es estrictamente mejor para todo $\delta$ admisible**, porque un primo de exponente $\alpha$ tiene socios superiores de masa recíproca $\ln(2(1-\alpha))\ge0{,}18$ frente a $\ln(e(\tfrac12-\delta))\le0{,}084$ de socios inferiores truncados. Esta es la comprobación pedida de que la conexión no es un cambio de notación.

---

## 5. Lema del centro (pieza nueva)

**Lema 5.** Sea $0<\delta<\tfrac12-\tfrac1e$ y sea $x_0\in[1,n]$. Entonces
$$W\ \ge\ \#\{y: D(y)\ge2\}\ \ge\ \big(1-o(1)\big)\,\frac n2\,\Phi_\delta(x_0)^2 ,$$
con $o(1)$ uniforme en $x_0$ y en las clases.

*Prueba.* Sean $p_1<\dots<p_m$ los primos de $\mathcal A_\delta$ con $x_0\in C_{p_i}$, de modo que $a_{p_i}\equiv x_0\ (p_i)$. Para $i<j$ pongo $A_{ij}=\{y\in[1,n]:y\equiv x_0\ (\mathrm{mod}\ p_ip_j)\}$. Como $y\equiv x_0 \pmod{p_i}$ implica $y\in C_{p_i}$, todo $y\in A_{ij}$ tiene $D(y)\ge2$.

*(a) Tamaño.* $p_ip_j\le n^{1-2\delta}$, luego $|A_{ij}|\ge\lfloor n/(p_ip_j)\rfloor\ge n/(p_ip_j)-1$ y $n/(p_ip_j)\ge n^{2\delta}$.

*(b) Disjunción exacta fuera del centro.* Si $\{i,j\}\ne\{k,l\}$, el conjunto $\{p_i,p_j,p_k,p_l\}$ tiene al menos **tres** elementos distintos, todos $>n^{1/e}$, luego $\operatorname{lcm}(p_ip_j,p_kp_l)\ge n^{3/e}=n^{1{,}1036\ldots}>n$. Dos elementos de $[1,n]$ congruentes módulo ese lcm coinciden; como $x_0$ pertenece a ambos conjuntos, $A_{ij}\cap A_{kl}=\{x_0\}$. Por tanto los $A_{ij}\setminus\{x_0\}$ son **dos a dos disjuntos**.

*(c) Suma.* $\#\{y:D(y)\ge2\}\ \ge\ \sum_{i<j}\big(|A_{ij}|-1\big)\ \ge\ \big(1-2n^{-2\delta}\big)\sum_{i<j}\frac n{p_ip_j} =\big(1-o(1)\big)\frac n2\Big(\Phi_\delta(x_0)^2-\sum_i p_i^{-2}\Big),$ y $\sum_i p_i^{-2}\le\sum_{p>n^{1/e}}p^{-2}=o(1)$. Finalmente $W\ge\#\{y:D(y)\ge2\}$. $\square$

**Por qué esto supera a los métodos previos.** La propiedad «dos progresiones superiores se cortan en a lo sumo un punto» es, por sí sola, inservible en una desigualdad de Bonferroni global: hay $\asymp(n/\log n)^2$ pares de pares y el término de corrección aplasta al principal. Anclando en un **centro** $x_0$ se obtiene algo más fuerte que «a lo sumo un punto»: la intersección es *exactamente* $\{x_0\}$, lo que da disjunción y no corrección. El ingrediente aritmético es $3/e>1$, propio del corte $1/e$: la banda inferior se comporta, **al nivel de pares de primos**, igual que la banda superior al nivel de primos. Esto es el traslado correcto del «a lo sumo un punto» por debajo de la raíz.

---

## 6. Teorema: cota incondicional para $W$

**Teorema 6.** Fijado $0<\delta<\tfrac12-\tfrac1e$, para toda elección de una clase por primo de $(n^{1/e},n]$ y todo $n$ suficientemente grande,
$$W\ \ge\ \Big(\frac{S(\delta)}{\sqrt2}-o(1)\Big)^{2/3} n^{\frac{2+2\delta}{3}} .$$
En particular, con $\delta=0{,}1$: $W\ge 0{,}053\,n^{11/15}$. Haciendo $\delta\to\frac12-\frac1e$: para todo $\varepsilon>0$, $W\ge n^{1-\frac2{3e}-\varepsilon}$ con $1-\frac2{3e}=0{,}754747\ldots$

*Prueba.* Por el Lema 5 aplicado en todo punto, $\Phi_\delta(x)\le\sqrt{2W/n}\,(1+o(1))$ para todo $x$. Como cada primo de $\mathcal A_\delta$ cumple $1/p\ge n^{-(1/2-\delta)}$,
$$\Delta:=\max_x D_\delta(x)\ \le\ n^{1/2-\delta}\max_x\Phi_\delta(x)\ \le\ (1+o(1))\,\sqrt{2W}\;n^{-\delta}.$$
Por el Lema 1 con $\mathcal F=\mathcal A_\delta$, $\mathcal G=\mathcal U$ (disjuntos) y $\min\le D_\delta\le\Delta$,
$$T_\delta=\sum_x D_\delta D_{\mathcal U}\ \le\ \Delta\sum_{x:D_\delta\ge1}D_{\mathcal U}(x)\ \le\ \Delta\,W\ \le\ (1+o(1))\sqrt2\,W^{3/2}n^{-\delta}.$$
Combinando con el Lema 2, $(S(\delta)-o(1))n\le(1+o(1))\sqrt2\,W^{3/2}n^{-\delta}$, y se despeja. Con $\delta=0{,}1$, $S(0{,}1)/\sqrt2=0{,}012370$ y $(0{,}012370)^{2/3}=0{,}05350$. $\square$

**Línea de base.** Sin el Lema 5 sólo se dispone de $\sum_x\binom{D(x)}2\ge\#\{(p,p'):pp'\le n\}\asymp n/\log n$, que un adversario que concentre todo en un punto satisface con $W\asymp\sqrt{n/\log n}$. El Teorema 6 da $n^{0{,}7547-}$, es decir una ganancia de exponente de $0{,}2547$ sobre esa línea de base, y es incondicional: no supone cobertura, ni $V=o(n)$, ni momentos segundos.

**Corolario 7 (pérdida lineal uniforme bajo hipótesis de soporte).** Si $K\ge1$ y la elección cumple $\min\big(D_{\mathcal A}(x),D_{\mathcal U}(x)\big)\le K$ para todo $x$, entonces $W\ge(S-o(1))n/K=(0{,}03920-o(1))n/K$. Para $K=1$ esto supera $0{,}0216512\,n$ y, por el presupuesto clásico del informe de obstáculo, mejoraría el corte $0{,}36$. La hipótesis es estrictamente más débil que acotar el grado conjunto, y por el Lema 1 basta acotar el mínimo de los dos grados, no ambos.

---

## 7. Falsaciones ensayadas

**(a) El centro total.** Todas las clases a través de un mismo $x_0$. Entonces $\sum_xD(x)=n+o(n)$ y el conjunto cubierto es $\{x:\exists p\in\mathcal P,\ p\mid x-x_0\}$, de densidad $1-\rho(e)$ con $\rho$ de Dickman, $\rho(e)\approx0{,}0598$; luego $V\approx0{,}06n$ y $W=V+o(n)\approx0{,}06n$. Comprobaciones: (i) la identidad $W=\sum_xD-(n-V)$ se verifica; (ii) el Lema 5 con $\Phi_0=\ln(e/2)=0{,}30685$ predice $W\ge0{,}0471n$, compatible con $0{,}06n$ y no contradictorio — el modelo del centro **no** refuta la meta, sino la hipótesis del Corolario 7; (iii) el Teorema 6 exige $W^{3/2}\ge0{,}0124\,n^{1{,}1}$, y $0{,}06^{1{,}5}n^{1{,}5}$ lo cumple holgadamente. El centro total es, pues, consistente y cuesta pérdida lineal: no es contraejemplo.

**(b) Incidencias abstractas.** Si se sustituyen las clases por conjuntos arbitrarios de los mismos tamaños, el cruce puede anularse: $|S_{\mathcal A}|\le(1-\ln2)n=0{,}30685n$ y la masa superior total es $\ln2\cdot n=0{,}69315n$, que cabe exactamente en el complemento. El relajado abstracto es **exactamente factible** en el corte crítico (partición perfecta, $W=V=0$). Por tanto toda prueba debe ser aritmética, y $S=0{,}03920$ es precisamente el defecto aritmético de ese óptimo abstracto. El Lema 2 no es, en consecuencia, una cuenta de incidencias abstractas.

**(c) Incidencias repetidas frente a posiciones.** En ningún punto se ha identificado masa con soporte: el Lema 1 lleva explícito el factor $\mu$ y el Lema 5 cuenta **posiciones** $y$ con $D(y)\ge2$, no pares. El Lema 5 subsume el paso $|A_{ij}|-1$ precisamente para no cobrar el centro dos veces.

**(d) Cuantificadores.** Todos los enunciados son de la forma «para todo $n\ge n_0$, para toda elección de clases»; la elección de $a_q$ puede depender de todo el perfil inferior y recíprocamente, puesto que los Lemas 1, 2 y 5 no usan ninguna estructura de la elección. El único cuantificador adicional es el $\delta$ fijado antes de $n$.

---

## 8. Primera obstrucción

El Teorema 6 pierde exactamente en el paso $\Delta\le n^{1/2-\delta}\Phi_\delta$, es decir, al convertir masa recíproca en **número** de clases. El caso adverso es un *centro estrecho*: $m$ primos aglomerados en una sola escala $P\le n^{1/2-\delta}$. Entonces $\Phi\approx m/P$ y el Lema 5 sólo fuerza $\approx m^2n/(2P^2)$ posiciones dobles. Como $m\le\pi(P)\approx P/\log P$, el máximo que un centro de una escala puede forzar es
$$\frac{n}{2\log^2 P}=\Theta\!\left(\frac n{\log^2 n}\right),$$
sublineal por un factor $\log^2n$ exacto. Esta es la primera obstrucción, y es nítida: **todo argumento de centro único está topado en $O(n/\log^2n)$**; la linealidad exige del orden de $\log^2 n$ centros esencialmente independientes, y el Lema 5 no se puede sumar sobre centros distintos porque los conjuntos $A_{ij}$ de centros distintos sí pueden solaparse (sus módulos $p_ip_j$ pueden compartir primos, y el argumento de disjunción de §5(b) sólo funciona dentro de un mismo centro, donde todos los $A_{ij}$ pasan por $x_0$).

Obsérvese el contraste que delimita el problema: un centro **ancho**, que use una fracción de masa recíproca constante de toda la banda $(n^{1/e},n^{1/2}]$, da $\Phi\le\ln(e/2)$ y hasta $0{,}0471n$ de pérdida, por encima del umbral $0{,}0216512n$. Toda la dificultad está entre ambos extremos.

---

## 9. Límites y lo que no se afirma

* **No** se demuestra pérdida lineal uniforme sin hipótesis. El Corolario 7 es condicional; el Teorema 6 es incondicional pero subpolinómicamente lejos de lineal.
* El Teorema 6 acota $W$, **no** $V$: la relación $W=V+(\sum_xD(x)-n)$ tiene un error de capacidad de tamaño $\asymp n/\log n$ (Mertens más los redondeos $\pm1$ sobre $\pi(n)$ primos), que es mucho mayor que $n^{3/4}$. Por tanto $n^{0{,}7547}$ **no** da cota de huecos ni toca el exponente $1/e$.
* La Prop. 3 es un resultado negativo sobre el método de dos bandas, no sobre el problema: no excluye que la pregunta de la ficha tenga respuesta afirmativa con otra constante, sólo que esa constante no puede superar $0{,}020514$ en un rectángulo admisible.
* No se han ejecutado los verificadores citados en la ficha ni se ha cotejado nada fuera del texto adjunto; la aritmética de §2, §3 y §6 es exacta o con error de truncamiento acotado por Simpson con cuatro subintervalos, y las series de $\operatorname{Li}_2(1/e)$ se han sumado a diez términos con cola $<10^{-6}$.
* La cadena no está formalizada en Lean. Los Lemas 1 y 5 son los candidatos naturales por ser finitarios y sin análisis; el Lema 2 requiere Mertens con término de error uniforme.

---

## 10. Primer paso siguiente, concreto

Versión multicentro del Lema 5. Sean $x_1,\dots,x_k$ centros y, para cada uno, los pares $\{p,p'\}$ alineados en él. Dos pares alineados en centros distintos producen conjuntos $A$ con módulos $pp'$ y $rr'$; si $\{p,p'\}\cap\{r,r'\}=\emptyset$ el lcm supera $n^{4/e}>n$ y la intersección tiene a lo sumo un punto, pero ese punto **ya no es un centro común**, de modo que la corrección de Bonferroni vuelve a ser $\binom{\#\text{pares}}2$ y aplasta el término principal. La pregunta discriminante, y el ensayo que propongo, es:

> ¿Se puede elegir, para cada centro $x_t$, un subconjunto $\mathcal B_t$ de sus pares alineados de modo que los sistemas de módulos $\{pp':\{p,p'\}\in\mathcal B_t\}$ sean dos a dos *coprimos entre centros distintos* y conserven una fracción constante de $\sum_t\Phi(x_t)^2$?

Si la respuesta es afirmativa con pérdida $O(1)$, el Lema 5 se suma sobre $\log^2n$ centros estrechos y el tope $O(n/\log^2n)$ de §8 desaparece, lo que llevaría el Teorema 6 hasta pérdida lineal. Un contraejemplo a esa pregunta sería, igualmente, una obstrucción registrable: diría que los centros estrechos pueden compartir primos de forma que sus conjuntos de posiciones dobles coincidan, que es la forma precisa en que «masa de cruce» y «densidad de soporte» se separan en este problema.
