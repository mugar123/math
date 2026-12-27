# B-180 · Cuánto pueden acertar las ofertas sin controlar las repeticiones libres

Se admite el [informe](informe.md) de huella `34bfe2bb3bffb2a0a06ddeec134a19a26103429af689a3a5a480eef33df3e26c`. La revisión independiente usó Claude Code con Opus 5.6 solicitado. El registro del servicio incluye también modelos auxiliares. La primera salida llegó recortada al comienzo. Se conserva literalmente la [parte devuelta](../../reviews/primer_acierto/dictamen.md), que reconstruye (17)–(19) y las consecuencias, y la [segunda lectura](../../reviews/primer_acierto/inicio.md) para (6)–(16). El orquestador cotejó las huellas, la aplicación de la [criba y ley conjunta](../poisson_altos/alcance.md) y el [cálculo racional](verificar.py).

## Alcance

Se elige una clase por primo usado. $Y_0$ es el conjunto que queda libre con los primos hasta la raíz. Por encima de la raíz, $C$ elige en las listas ofrecidas y $B$ elige libremente en los demás primos empleados. $h$ cuenta los huecos al final y $s_A=\sum_{p\in A}1/p$. Las elecciones y el reparto pueden depender de todas las ofertas. En cada banda interior fija $n^a<p\le n^b$ con $1/2<a<b<1$ se exige que, para cada clase y dado el historial anterior de ofertas, la probabilidad de inclusión sea a lo sumo $\beta_n n/p^2$ con $\beta_n=\beta_n(a,b)\to0$ determinista.

Sin hipótesis adicional sobre el grado de las clases libres se obtiene, uniformemente en probabilidad,
$$
 \frac hn\ge e^{-s_C}\frac{|Y_0|}{n}-\frac{s_B}{1+s_C}-o_{\mathbb P}(1).
$$
A corte $0{,}36$, con todos los primos permitidos y $h\le n/50000$, resulta con probabilidad tendente a uno que $s_C<0{,}021829366$. El margen en el segundo extremo de §5 es pequeño, pero fijo y certificado. En un resumen con menos cifras se puede usar $s_C<0{,}0218294$. El anterior $0{,}062107466$ de B-163 se refería a las mismas hipótesis. **Ninguna de estas cifras es una cota sobre el exponente de Erdős.** Ofrecer todas las clases incumple la hipótesis.

Si en cada banda se impone además (4) con algún $\xi(a,b)>0$, se obtiene el factor $e^{-s_C}$ también en el término de $s_B$. Esta segunda consecuencia ya tiene un antecedente en [B-79](../menus/informe.md) y no se acumula a la anterior.

## Respuesta a las reservas de lectura

* En (6) basta aplicar Parseval a $(1-f)/f_0$ en círculos de radio $r<1$. Sus coeficientes de índice $d\ge1$ son $-q_d$. Al descartar el cuadrado del término constante se obtiene $\sum_{d\ge1}|q_d|^2 r^{2d}\le16/(A^2 f_0^2)$ y se hace crecer $r$ hasta uno. La estimación sugerida con 25 también bastaría.
* Para cada régimen de §3.1 se fijan **los mismos** $\ell$ y $\theta=\rho\ell/\log n$ en todos los bloques. En (17) se suman, por este motivo, los primeros términos de una única sucesión $k_d$. El parámetro $\omega_i$ de la muestra de las clases libres sí cambia.
* Los límites son para cada sucesión admisible. No se afirma velocidad uniforme ni se ha certificado esta prueba escrita en Lean. Sigue abierta la deducción del factor exponencial en el término de $s_B$ con solo (1).
