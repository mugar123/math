# Dos familias de etiquetas adaptadas simultáneamente al salto

Prueba escrita, independiente del determinante. Refuerza en un aspecto la conclusión de [saltos](saltos.md). En casi toda separación de una fila, el grafo de incidencias entre primos en ambos extremos se aproxima en norma de operador a la matriz de frecuencias esperada. Se permiten elecciones adversas de **ambas** familias de primos después de examinar la separación y la fila. El número de separaciones excepcionales de este resultado es mayor que en la nota anterior.

## 1. Grafo local

Trabajamos primero con longitud entera $L$ y primos entre $R$ y $P$, con
$$
 L^{1/2}<R\le P\le L^{3/5-\kappa},\qquad P/R\le L^\delta,
$$
para $\kappa>0$ fijo y $\delta>0$ suficientemente pequeño en función de $\kappa$. Sean $S,T$ dos conjuntos disjuntos de esos primos. Damos una clase arbitraria a cada uno y escribimos $u_p(i)$ para su indicador. Para cada entero $|j|\le L$ definimos la matriz rectangular
$$
 B_j(p,q)=\frac{\sqrt{pq}}{L}
 \sum_{1\le i,i+j\le L}u_p(i)u_q(i+j),\qquad (p,q)\in S\times T.
$$
Para todo $\epsilon>0$, tomando $\delta$ suficientemente pequeño, fuera de
$$
 \boxed{\ll_\epsilon L^{1+\epsilon}\left(\frac{P^{10}}{L^6}+\frac{P^3}{L^2}\right)}\tag{1}
$$
valores de $j$ se tiene
$$
 \left\|B_j-(1-|j|/L)\left(1/\sqrt{pq}\right)_{p,q}\right\|_{\rm op}
 \ll L^{-\eta}\tag{2}
$$
para cierto $\eta>0$. Es admisible suponer $\epsilon$ pequeño en función de $\kappa$. En particular, tomando vectores $1_{S_j}(p)/\sqrt p,1_{T_j}(q)/\sqrt q$ con $S_j\subseteq S,T_j\subseteq T$ de masas $s_j,t_j$, el número de pares de impactos en esas familias a distancia $j$ es
$$
 (L-|j|)s_jt_j+O(L^{1-\eta}\sqrt{s_jt_j}).
$$
El resultado sigue siendo útil para familias de masa decreciente.

## 2. Cuarto momento matricial

Trabajamos en el ciclo de tamaño $N=8L$. Suavizamos los dos cortes de $[1,L]$ con una función $w(i/L)$ que vale entre cero y uno, apoyada en $[-1,2]$, con variación total $O(1)$ y derivadas de orden $m$ acotadas por $O_m(L^{m\delta})$. Tomamos representantes enteros centrados de los índices y escribimos
$$
 f_p(i)=\sqrt{p/L}\,w(i/L)(u_p(i)-1/p),\qquad
 C_j(p,q)=\sum_{i\bmod N} f_p(i)f_q(i+j).
$$
Sea $\widehat f_p(\alpha)=N^{-1/2}\sum_i f_p(i)e(-\alpha i)$ con $\alpha\in N^{-1}\mathbb Z/\mathbb Z$. Con $H=P^2/L$, afirmamos
$$
 \frac1N\sum_{j\bmod N}\operatorname{tr}\big((C_j C_j^*)^2\big)
 \ll L^{O(\delta)}\left(H^6/P^2+H^2/P\right).\tag{3}
$$
Las constantes implícitas pueden depender de $\delta$. La notación $L^{O(\delta)}$ tiene exponente acotado por una constante absoluta multiplicada por $\delta$.

Por Fourier en las clases, $\widehat f_p(\alpha)$ es despreciable, $O_\delta(L^{-100})$, salvo si
$$
 |\alpha-a/p|\le L^{-1+2\delta}
$$
para algún entero $a$ no divisible por $p$, admitiendo cambiar representantes. Siempre es $O_\delta(p^{-1/2})$. En efecto, por sumación por partes $m$ veces la suma de $w(i/L)e(\beta i)$ es $O_m(L(1+L^{1-\delta}\|\beta\|)^{-m})$, usando también la cota trivial. En la expansión de la clase centrada cada frecuencia tiene coeficiente de módulo $1/p$, las restantes están a distancia mayor que $L^{-1+2\delta}$ y $m$ se puede tomar arbitrariamente grande en función de $\delta$.

Desarrollamos la traza como suma de
$$C_j(p,q)\overline{C_j(r,q)}C_j(r,s)\overline{C_j(p,s)}$$
para $p,r\in S$, $q,s\in T$. Al abrir por Fourier y promediar en $j$ se exige que las frecuencias $\beta,\gamma,\zeta,\alpha$ de los cuatro factores sucesivos satisfagan
$$
 \alpha-\beta+\gamma-\zeta=0\pmod1.
$$
En cada término hay ocho coeficientes de Fourier, de producto $O(R^{-4})$. Todos los términos que incluyan una cola despreciable suman $O(L^{-80})$. En los restantes elegimos representantes de $\beta,\gamma,\zeta$ en $[0,1)$ y fijamos $\alpha=\beta-\gamma+\zeta$, con lo cual hay aproximaciones con error $\le L^{-1+2\delta}$
$$
 \alpha\simeq a/p\simeq d/s,\quad
 \beta\simeq b/p\simeq c/q,\quad
 \gamma\simeq c'/q\simeq e/r,\quad
 \zeta\simeq e'/r\simeq d'/s.
$$
En cada pareja se exige la proximidad de ambas fracciones a la frecuencia dada y todas las fracciones son reducidas.

## 3. Ecuación de los cuatro primos

Sea
$$
 A=as-dp,\quad B=bq-cp,\quad C=c'r-eq,\quad E=e's-d'r .
$$
Por disjunción de etiquetas adyacentes los cuatro son no nulos, de módulo $\le 2HL^{2\delta}$. Pongamos
$$
 t=(a-b)qr+c'pr-e'pq.
$$
La igualdad real de frecuencias da $|t|\le 4PHL^{2\delta}$. Las congruencias $t\equiv Cp\pmod q$ y $ts\equiv-Epq\pmod r$ dan enteros $h,g$ tales que
$$t=Cp+hq,\qquad ts+Epq=gr.$$
Por otra parte $ts\equiv Aqr-Brs\pmod p$, de modo que si $p\ne r$ se sigue $g=Aq-Bs+kp$.

**También si $p=r$** se tiene esta última identidad. Se obtiene directamente de las definiciones sin cancelar $r$ módulo $p$, pues
$$
 g=(a-b)qs+c'ps-d'pq,
 \qquad g-Aq+Bs=p(dq-cs+c's-d'q).
$$
Así, siempre $|h|,|k|\ll HL^{4\delta}$ por las cotas sucesivas de $t,g$ y $P/R\le L^\delta$. Concluimos
$$
 Aqr-Brs+kpr-Cps-hqs-Epq=0.\tag{4}
$$
Fijados $p,q,r,s$ y los seis enteros $A,B,C,E,h,k$, hay a lo sumo $L^{O(\delta)}$ elecciones de las cuatro frecuencias. Por ejemplo $a$ queda fijado módulo $p$ por $as\equiv A\pmod p$ y la frecuencia cíclica está en un arco con $O(L^{2\delta})$ elementos. Los otros tres casos son idénticos.

Para contar (4), fijemos $p,q$ y los seis coeficientes. Con $U=Aq+kp$, $V=Cp+hq$, la ecuación equivale a
$$
 (Br+V)(Bs-U)=-UV-BEpq.\tag{5}
$$
Si el lado derecho es no nulo, tiene altura polinómica en $L$ y a lo sumo $O_\delta(L^\delta)$ divisores enteros. Cada par de factores fija $r,s$ por $B\ne0$. El número de casos es $\ll P^2H^6L^{O(\delta)}$.

Si se anula el lado derecho, la reducción módulo $p$ da $Ahq^2\equiv0\pmod p$ y módulo $q$ da $kCp^2\equiv0\pmod q$. Todos los coeficientes son menores en módulo que $R$ para $\delta$ pequeño. Se sigue $h=k=0$ y $AC+BE=0$. En (5) una posibilidad es $Br=-Cp$, que fuerza $r=p$ y $B=-C$, luego $E=A$. La otra es $Bs=Aq$, que fuerza $s=q$ y $B=A$, luego $E=-C$. En cualquiera de los dos casos quedan a lo sumo tres primos y dos coeficientes libres. El coste es $\ll P^3H^2L^{O(\delta)}$. Multiplicando por el peso $O(R^{-4})$ y por las elecciones de las frecuencias queda (3).

## 4. Retirar el suavizado

Elijamos funciones $w_-,w_+$ que en los índices enteros encierren el indicador de $[1,L]$, con transición en bandas de ancho $O(L^{-\delta})$ en la variable real y con las condiciones de §2. Por ejemplo se pueden suavizar por convolución intervalos contraídos y ampliados en dos veces ese ancho con una función suave no negativa de integral uno y soporte de radio ese ancho. Para $|j|\le L$ no hay vuelta del ciclo en los productos sobre el soporte. Por (3) y $\|C_j\|_{\rm op}^4\le\operatorname{tr}((C_jC_j^*)^2)$ ambos cortes cumplen $\|C_j\|_{\rm op}\le L^{-\delta}$ salvo las excepciones de (1), disminuyendo $\delta$ en función de $\epsilon$.

Para cada suavizado se pasa de $C_j$ a la matriz de impactos sin centrar. El término constante es $(1-|j|/L+O(L^{-\delta}))/\sqrt{pq}$ por el ancho de las dos transiciones. Los términos lineales cuestan por entrada $O((\sqrt{p/q}+\sqrt{q/p})/L)$, por variación acotada del producto de las dos funciones y discrepancia $O(1)$ de cada clase centrada en intervalos. Su norma de operador es $O(P L^{\delta/2}/L)$ por la norma de Frobenius. El error constante tiene norma $O(L^{-\delta})$ por la masa acotada de ambas familias.

La matriz sin suavizar queda encerrada entrada a entrada entre ambas matrices sin centrar. Para vectores no negativos se obtiene directamente la aproximación bilineal. La descomposición en partes positivas y negativas para vectores reales cuesta un factor absoluto y basta para la norma de una matriz real. Esto prueba (2).

## 5. Centros concordantes

Volvamos a la última sección de [saltos](saltos.md). Con primos y filas en franjas suficientemente estrechas de exponentes cercanos a $1/e$, $L\asymp n^{1-1/e+o(1)}$ en el sentido de aproximar el exponente estrechando las franjas fijas. El límite de $\log_L P$ es $1/(e-1)<3/5$. Para todo exponente estrictamente mayor que
$$
 1-1/e+\max(16/e-6,5/e-2)=15/e-5=0.51819\ldots
$$
se puede conseguir que el número de excepciones por fila en (1) sea menor que esa potencia de $n$.

Si en cada fila buena se recortan los centros no concordantes con un número fijo de franjas, se conserva para casi todos los saltos el recuento en familias adaptadas $S_j,T_j$ de masas separadas de cero con error $o(L)$. En efecto la pérdida para cualquier elección se mayora por la pérdida de las familias completas, y por [saltos §2](saltos.md) esta es $o(L)$ fuera de $n^{0.15546+o(1)}$ saltos si las franjas y márgenes son suficientemente estrechos. Esta última afirmación usa el control simultáneo anterior y posterior al recorte para familias completas. El argumento de recorte no pretende conservar la norma de operador para familias de masa muy pequeña.

La estimación sirve en una fila con clases arbitrarias, y por tanto no impone por sí sola el coste lineal de unión. El fenómeno se refiere a casi todas las separaciones y deja libre la separación cero.
