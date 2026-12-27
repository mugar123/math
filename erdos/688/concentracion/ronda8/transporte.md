# Transporte inverso desde una sola unión de clases

Esta nota complementa [listas](../ronda3/listas.md). En lugar de exigir poca redundancia para deducir que los demás primos evitan una unión, se parte de la escasez de aciertos en esa unión. Se controla la redundancia **interna de las dos familias**, incluso si la primera es muy delgada y no se conocía ninguna de las dos redundancias.

## 1. Desigualdad finita

En $[1,n]$ sean $S,T$ dos colecciones de clases con conjuntos disjuntos de módulos primos. Permitimos varias clases distintas en cada módulo. Sean $r_p$ las multiplicidades, $s=\sum_{p\in S} r_p/p>0$, $t=\sum_{p\in T}r_p/p>0$, $N_S=\sum_{p\in S}r_p$, $\Delta_S=\sum_{p\in S}(r_p/p)^2$ y análogamente para $T$. Las medias se normalizan por $n$. Denotamos por $d_S$ el número de aciertos en cada punto, $U_S=1_{d_S>0}$, $g_S=d_S-U_S$, $w_S=\mathbb E g_S$ y análogamente para $T$. Solo observamos
$$
 E=\mathbb E\,U_S d_T.
$$
Ésta es la suma del tamaño de la intersección de cada clase de $T$ con la unión de $S$, dividida por $n$. Sea $\lambda=t/s$. Entonces
$$
\boxed{
 w_T+\|g_T-\lambda g_S\|_2^2+
 (\lambda^2-2\lambda)w_S+\Delta_T+\lambda^2\Delta_S
 \ \le\ 2\lambda E+\frac{(N_T+\lambda N_S)^2}{n}.
}\tag{1}
$$
También se puede añadir al lado izquierdo el término $2\lambda\mathbb E[g_S(1-U_T)]$.

En efecto, $g_S^2=d_S(d_S-1)-g_S$ y dos clases distintas del mismo primo nunca se encuentran. Por CRT
$$
 \|g_S\|_2^2\le s^2-\Delta_S-w_S+N_S^2/n
$$
y lo mismo para $T$. En cambio
$$
 \langle g_S,g_T\rangle
 =\langle d_S,d_T\rangle-E-\langle g_S,U_T\rangle
 \ge st-N_SN_T/n-E-w_S+\mathbb E[g_S(1-U_T)].
$$
Expandir el cuadrado da (1) porque $(t-\lambda s)^2=0$. Por otra parte,
$$
 w_S+E\le w_{S\cup T}=w_S+w_T+\mathbb E U_SU_T\le w_S+w_T+E.\tag{2}
$$

Si $t\ge3s$, de (1) y (2) se deduce
$$
 E\le w_{S\cup T}\le (1+2t/s)E+(N_T+(t/s)N_S)^2/n.\tag{3}
$$
En particular todo resultado que descarte una redundancia pequeña para $T$ se transfiere al coste unidireccional de la unión de $S$, y recíprocamente cuando $t/s$ es acotado. La prueba no usa grados máximos ni independencia entre elecciones.

## 2. Semillas delgadas y todas las candidatas simultáneas

Consideremos semillas $S$ bajo $R=o(\sqrt n)$, con $s>0$ posiblemente tendiendo a cero. Para módulos primos $q\le R$ ajenos a $S$, llamemos candidata a toda clase $b$ que satisface
$$
 \frac qn\sum_{x\equiv b\ (q)} U_S(x)\le \delta s,\qquad \delta=o(1).
$$
Para cualquier selección $T$ de candidatas, $E\le\delta st$ y $N_T+\lambda N_S\le2Rt$. En particular, si $t\ge3s$,
$$
 w_{S\cup T}\le (2+s/t)\delta t^2+4t^2R^2/n,\qquad
 \Delta_S+w_S/3\le s^2(2\delta+4R^2/n).\tag{4}
$$
El segundo control ya es una condición necesaria sobre la semilla **antes** de completar la elección. Para una sola clase por módulo se obtiene también $|S|\ge (2\delta+4R^2/n)^{-1}$ por Cauchy, contando aquí módulos. Por CRT la condición de candidatura equivale, salvo cambiar $\delta$ en $O(R^2/n)$, a exigir puntuación $\frac qn\sum_{x\equiv b}g_S(x)\ge(1-\delta)s$.

Supongamos $s\le1/4$ y que existe una selección de masa $t\ge3s$. Entonces la colección **completa** de candidatas, con todas sus multiplicidades, tiene masa $t_{\rm tot}\le1-s+o(1)$ y junto con $S$ tiene redundancia $o(n)$. En efecto, si $s+t_{\rm tot}\ge 1+\eta$ para alguna $\eta>0$ fija, tomando clases una a una podemos alcanzar $1+\eta\le s+t\le 2+\eta$. Se tiene $t\ge3s$ y (4) da $w_{S\cup T}=o(1)$, incompatible con $w_{S\cup T}\ge s+t-1-(N_S+N_T)/n$. Una vez acotada la masa total se usa (4) sobre toda la colección. Se tiene igualmente $\|g_T-(t/s)g_S\|_2=o(t)$ para esa colección por (1).

En particular todas las casi mejores clases de puntuación cercana al máximo pueden incorporarse **a la vez** a una familia de baja redundancia. No basta para excluir una cobertura exhibir colisiones entre ellas sin demostrar que suman una cantidad comparable con $n$.

## 3. Equivalencia en una banda de masa fija

Fijemos $1/3<u<v<1/2$ y una clase por primo de $(n^u,n^v]$. Si $w=w_{S\cup T}=o(1)$ en toda la banda, se puede escoger una semilla de masa $s=o(1)$ con $w=o(s)$, tomando un prefijo hasta superar $\sqrt{w}+1/\log n$. Para **cualquier** semilla de esas características $E/s\le w/s=o(1)$. Todas las clases elegidas de $T$ salvo una familia de masa $o(1)$ son candidatas para $\delta=\sqrt{w/s}+1/\log n$ por Markov. En sentido contrario basta la existencia de una sola partición con $0<s\le t/3$ y $E/s=o(1)$ para que $w=o(1)$, por (3). No se necesita una cota previa para $w_S$.

El caso de un solo par de franjas fijas con $s\le t/3$ ya da una formulación uniforme del problema de obtener $W\gg n$ para esa banda. Habría que demostrar que la unión de la primera franja recibe de las clases de la segunda $\gg n$ incidencias, contando cada clase de la segunda con su multiplicidad. La desigualdad (1) no establece por sí sola esta última cota. Las dos familias pueden transportar una misma concentración cuadrática en grados crecientes sin que la desigualdad contradiga $E=o(1)$.
