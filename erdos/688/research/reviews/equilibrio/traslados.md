# Nota propia · Bloques disjuntos con la misma clase de anclaje superior

Codex, equilibrio, 26 de diciembre de 2026. Ensayo independiente del [dictamen sobre B-214](informe.md), pendiente de otra revisión. Uso la transferencia del §6.3 de [lectura_pasos](../una_opcion/informe.md), y la criba elemental (9) de [una_opcion](../../packets/una_opcion/informe.md).

**Pregunta.** Si los grados están equilibrados en muchos bloques de una misma fila, ¿qué ocurre al poner la clase de una hoja $h$ de $D$ exactamente en los mismos índices locales en todos ellos? Si $U_1\to0$, para casi todos los pasos $h$ en masa recíproca, casi todas las incidencias de un bloque caen en el vacío del otro. Pero en la fila de $h$ casi todos los sitios mantienen grado de $Q$ alto en ambos. La diferencia de estas dos medidas da una condición de escasez de residuos candidatos calculable solo a partir de $Q$. No obtengo aún un déficit fijo en (S).

## 1. Enunciado

Uso las bandas $A,T,Q,P,D$, $Y$, $s_C$, $\alpha$ y $U_1$ del [informe](informe.md). Para evitar confundir un número de bloques con la banda $T$, pongo
$$
 B=\lfloor n^{0{,}005}\rfloor,\quad H=\lfloor n^{0{,}499}\rfloor,\quad
 \eta=U_1+n^{-0{,}001}.
$$
Para todo perfil inferior y todo $n$ suficientemente grande existe una fila de un primo de $P$ con un tramo de $BY$ índices consecutivos de las clases minimizantes. Se lleva el inicio del tramo a cero y se usan allí las clases resultantes $z_q,a_h$ de $Q,D$, una por primo. Llamo $X,Z$ a los grados de $Q,D$ respectivamente, $V=X+Z$ y
$$
 F=1_{V>0}+(X-\alpha V)^2/V.
$$
Conservo $0/0=0$. Existe un conjunto $J\subseteq\{0,\ldots,B-1\}$, $|J|\ge B/4$, sin índices consecutivos, tal que para todo $h\in D$ y $i\in J$ puedo usar el bloque con inicio
$$
 s_i(h)=h\lfloor iY/h\rfloor,\qquad
 X_i^h(t)=X(s_i(h)+t),\quad 0\le t<Y
$$
y análogamente para $Z,V,F$. Escribo $E_t$ para la media sobre estos índices y $E_h$ para la probabilidad $1/(h s_D)$ en $D$. Las constantes son uniformes, incluso en los índices distintos que se elijan en $J$. Se cumplen las tres propiedades siguientes.

1. Los bloques de un mismo $h$ son disjuntos y $E_t F_i^h\ll\eta$ para todos los $h,i$. En particular la puntuación de (S) en cada uno es $G+O_L(\eta)$ para $L\ge1$ fijo.
2. Para todo $i\ne j$ de $J$,
$$
 E_h E_t\, V_j^h 1_{V_i^h>0}\ll\eta .                                  \tag{1}
$$
También la puntuación armónica mixta con $X_i^h,Z_j^h$ es $O(\eta)$ en media sobre $h$, ya que está acotada por el integrando. Como $E_t V_j^h=s_Q+s_D+O(n^{-0{,}001})$, si $U_1\to0$, para casi todo $h$ en masa recíproca se pierde una fracción $1-o(1)$ de las incidencias del bloque $j$ al exigir que el índice también esté ocupado en $i$. Esta conclusión es por par o en media de pares, sin exigir simultaneidad de todas las excepciones.
3. En cambio la clase $t\equiv a_h\bmod h$ es idéntica en cada bloque de $h$. Escribo $E_{h,z}^{\,t}$ para la media en los índices de $[0,Y)$ de clase $z\bmod h$. Para todo $i\in J$,
$$
 E_h E_{h,a_h}^{\,t}\frac1{1+X_i^h(t)}\ll\eta .                         \tag{2}
$$
Por tanto en la clase propia, para todo umbral fijo $K\ge1$, la probabilidad de que uno de los dos grados $X_i^h,X_j^h$ sea menor que $K$ es $O(K\eta)$. La media en (1) pondera por todas las incidencias del bloque. En (2) se prueba únicamente la clase del mismo primo que fijó el traslado.

## 2. Selección de la fila y de los bloques

En el cálculo de (R), antes de escoger un solo bloque, los bloques completos de todos los $p\in P$ tienen con pesos $Y/n$ suma de $\Phi$ a lo sumo $O(U_1+n^{-0{,}002})$. La reproducción con el peso $D_P$ está en el §2.3 del [dictamen](informe.md). Agruparlos de $B$ en $B$ por cada $p$ y quitar los incompletos deja peso total al menos
$$
 s_P-|P|BY/n\ge s_P-n^{-0{,}005}.
$$
Algún grupo da coste medio $O(U_1+n^{-0{,}002})$. Fijarlo implica una sola clase de cada primo en los $BY$ índices, porque el cambio desde el intervalo original es afín de paso $p$. Por Markov al menos la mitad de los bloques ordinarios de longitud $Y$ tienen coste a lo sumo el doble de esa media. Tomo la paridad más frecuente entre ellos para formar $J$.

Sea $I_i=[\max(0,iY-H),(i+1)Y)$ en enteros. Cada bloque trasladado de $i$ está en $I_i$. En la franja añadida, $F\le2V$ y cada clase de paso $r$ aporta $\le H/r+1$ incidencias. Resulta
$$
 \sum_{u\in I_i} F(u)\ll Y\eta .                                       \tag{3}
$$
En particular el error de borde es $O(n^{-0{,}001})$ tras dividir por $Y$. Esto demuestra la primera propiedad y los $I_i$ ya son disjuntos.

Para la tercera, el cambio de inicio a $s_i(h)$ añade a lo sumo un sitio de la clase $a_h$ frente a los índices absolutos de $[iY,(i+1)Y)$. La longitud local $m_h(z)$ de una clase es $Y/h+O(1)\ge Y/(2h)$ para todo $h$ eventualmente. Así
$$
 \sum_{h\in D}\frac1h E_{h,a_h}^{\,t}\frac1{1+X_i^h(t)}
 \le \frac2Y\left(|D|+\sum_{iY\le u<(i+1)Y}\frac{Z(u)}{1+X(u)}\right)
 \ll\eta .
$$
Se usó la cota puntual $Z/(1+X)\ll F$ del §6.3. Como $s_D$ está separado de cero sale (2).

## 3. La media al cambiar de bloque

El punto aritmético es que para todo entero $u$, extendiendo $X$ por las congruencias, si $i\ne j$,
$$
 \sum_{h\in D}\frac1h X\big(u+s_j(h)-s_i(h)\big)\ll 1.                  \tag{4}
$$
La diferencia de inicios es $k(h)h$ con
$k(h)=\lfloor jY/h\rfloor-\lfloor iY/h\rfloor$. Como $Y/h\to\infty$ uniformemente, $k(h)\ne0$ y $|k(h)|\le BY/n^{0{,}490}\le n^{0{,}015}<q$ para todo $q\in Q$.

Cubro $D$ por intervalos diádicos $[R,2R)$ a partir de $R=n^{0{,}490}$ y hasta el último con $R\le n^{0{,}499}$. Divido cada uno en intervalos de longitud $\Delta=R^2/(BY)$, prolongando el último si hace falta al aplicar la criba. Hay a lo sumo $2R/\Delta$ intervalos. Dentro de uno de ellos cada cociente $iY/h,jY/h$ oscila a lo sumo $BY\Delta/R^2=1$. Por tanto hay a lo sumo cuatro valores de la diferencia de pisos. Para cada valor posible y $q$ fijo, la condición $u+k(h)h\equiv z_q\bmod q$ deja una sola clase módulo $q$ de candidatos $h$. Como
$$
 \Delta\ge n^{0{,}475},\qquad \Delta/q\ge n^{0{,}005},
$$
la criba (9) vale, por ejemplo, con $\gamma=0{,}004$, y da $O(\Delta/(q\log n))$ primos por clase. El peso $1/h$ es a lo sumo $1/R$. El coste es $O(1/(q\log n))$ en cada intervalo diádico. Hay $O(\log n)$ y $\sum_{q\in Q}1/q=O(1)$, lo que prueba (4). Hacer una unión sobre todos los valores de $k$ en la banda sin reducir la longitud del intervalo perdería una potencia.

Uso ahora $V\le 2X/\alpha+4(X-\alpha V)^2/(\alpha^2 V)$, separando $X\ge\alpha V/2$ del caso contrario. En (1), el segundo término para $V_j^h$ cuesta $O(\eta)$ por (3), aun sin indicador. Para el primero cambio $u=t+s_i(h)$ y mayoro la suma con términos no negativos. En detalle,
$$
 \sum_h\frac1h E_t X_j^h 1_{V_i^h>0}
 \le\frac1Y\sum_{\substack{u\in I_i\\V(u)>0}}
       \sum_h\frac1h X\big(u+s_j(h)-s_i(h)\big)
 \ll\eta
$$
por (4) y (3). Esto demuestra (1). Si se tomara $i=j$, $k$ sería cero y la media de (1) sería $s_Q+s_D+o(1)$.

## 4. Residuos candidatos calculados solo con los primos de $Q$

Para un vector libre de clases de $Q$ en $[0,BY)$ y cualquier $J$ como arriba, sin usar $Z$, pongo
$$
 \delta_X=\frac1{|J|Y}\sum_{i\in J}\#\{u\in I_i:X(u)>0\},\qquad
 c_h(z)=\frac1{|J|}\sum_{i\in J} E_{h,z}^{\,t}\frac1{1+X_i^h(t)}.
$$
Con los bloques obtenidos desde $U_1$ se tiene por (2) y (3)
$$
 \delta_X+\sum_{h\in D}\frac1h c_h(a_h)\ll\eta .                       \tag{5}
$$
Por lo tanto bastaría separar de cero el mínimo de $\delta_X+\sum_h \min_z c_h(z)/h$ sobre $X,J$. Una condición adicional válida para **todo** $X,J$ es
$$
 \sum_{h\in D}\frac1{h^2}\sum_{z\bmod h}
       \left(\frac1{2c_h(z)}-1\right)_+\ll\delta_X .                    \tag{6}
$$
En efecto, sea $w_h(z)$ la media de $X_j^h1_{X_i^h>0}$ en la fila de $z$ y en todos los pares ordenados distintos de $J$. Para $a,b\ge0$ vale
$$
 \frac1{1+b1_{a>0}}\le\frac1{1+a}+\frac1{1+b}.
$$
Por convexidad $1/(1+w_h(z))\le2c_h(z)$. Al promediar en residuos con peso $1/h$, el factor $1/m_h(z)$ cuesta a lo sumo $2h/Y$. La prueba de (1) con $X_j^h$ y soporte $X_i^h>0$ solo usa (4) y da $O(\delta_X)$ al promediar en pares, lo que prueba (6).

Para $0<\tau\le1/4$ defino $M_h=\{z:c_h(z)\le\tau\}$. Con las clases de (5),
$$
 \sum_h\frac{|M_h|}{h^2}\ll \tau\eta,\qquad
 \sum_{h:a_h\notin M_h}\frac1h\ll\eta/\tau.
$$
La primera cota sigue de (6) porque cada residuo marcado cuesta al menos $1/(4\tau)$, la segunda de Markov. En una sucesión con $\eta\to0$, dado cualquier $\epsilon>0$ fijo se puede tomar $\tau=C_\epsilon\eta$ para retener todas las clases propias salvo masa recíproca $\le\epsilon$ con fracción media de residuos $O_\epsilon(\eta^2)$. Los vectores que entran en $X$ y los bloques son comunes a todos los $h$ y a todos los residuos.

**Límite.** Una clase por primo cuesta solo $\sum_h h^{-2}\le n^{-0{,}490}s_D$ en la primera suma. Incluso $\eta^2\ge n^{-0{,}002}$ lo domina. La diferencia entre escasez de residuos y ausencia de un primer residuo sigue siendo esencial. La cuenta de (1) tampoco permite seleccionar el propio $h$ dentro del promedio para concluir que falla (2). El siguiente ensayo sería acotar directamente la masa de $h$ con $M_h\ne\varnothing$ para una tolerancia pequeña fija en (5), aprovechando que la misma progresión de paso $q$ debe suministrar los aciertos en todos los bloques. El [control finito](control.py) contrasta (4) con máximos exactos de las clases de pasos y comprueba la desigualdad de convexidad en (6). No certifica el ahorro asintótico ni la existencia de un déficit fijo.
