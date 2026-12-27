# Diez términos dan el exponente 7/12

La primera desigualdad procede del §4 de [Katz y Tao](https://arxiv.org/abs/math/9906097) con un cambio de índices. La segunda aplica la iteración del §3 de [Katz y Tao](https://arxiv.org/abs/math/0102135). Las medias ponderadas eliminan la pérdida de constantes.

Para cada paso $d$ de un conjunto finito $D$ fijamos un origen $x_d$. Escribimos $P_j(d)=x_d+jd$. Si $A_j$ contiene los valores de $P_j$ y $N_j=|A_j|$, entonces

$$|D|^4\le N_0^2 N_2^2 N_3^2 N_4.$$

En efecto, sea $V=\{(d,e)\in D^2:x_d=x_e\}$. Cauchy da $|D|^2\le N_0 |V|$. Contando las coincidencias en $(P_4(d),P_2(e))$ sobre $V$, se obtienen al menos $|V|^2/(N_4N_2)$ cuádruplas $(d,e,p,q)$. Las tres coordenadas $(P_3(d),P_3(e),P_2(p))$ las determinan. Para dos cuádruplas con las mismas coordenadas, al restar las igualdades se obtiene $\Delta d=\Delta e=2\Delta p$ y $\Delta q=0$. Luego $x_q$ es conocido y $x_p=x_q$ determina $p$ a partir de $P_2(p)$. Así se recuperan también $d,e$. El caso vacío es inmediato.

Supongamos ahora que todos los valores para $0\le j<10$ están en un mismo conjunto $A$ de tamaño $N$. Partimos $V$ en fibras $V_y$ por $y=P_8(d)-3e$. Dentro de cada fibra, $P_8(d)$ determina $e$, luego $x_d=x_e$ y por fin $d$. Por tanto $m_y=|V_y|\le N$ y los primeros pasos $d$ son distintos.

Sea $w_j(y)$ el número de valores de $P_j(d)$ en la fibra. Para $j=2,4,5,6$ se tiene $\sum_y w_j(y)\le N^2$. Basta observar que $(y,P_j(d))$ se obtiene de un par de elementos de $A$ mediante las identidades

$$y=4P_2(d)-3P_1(e)=2P_4(d)-P_3(e)
=\frac{8P_5(d)-3P_5(e)}5=\frac{4P_6(d)-P_9(e)}3.$$

Aplicando la primera desigualdad con origen $P_2(d)$ y multiplicando por $m_y^3\le N^3$ resulta

$$(7m_y)^7\le 7^7N^3 w_2(y)^2w_4(y)^2w_5(y)^2w_6(y)\le N^3 W_y^7,$$

donde $W_y=2w_2(y)+2w_4(y)+2w_5(y)+w_6(y)$ y la última desigualdad es la de las medias aritmética y geométrica. Como $\sum_y W_y\le 7N^2$, se deduce $|V|^7\le N^{17}$. En Lean se evita extraer raíces eligiendo una fibra no vacía con $|V| W_y\le 7N^2m_y$. Por último, $|D|^{14}\le N^7 |V|^7\le N^{24}$, es decir, **$|D|^7\le |A|^{12}$**.

Cada bloque de $20Q$ enteros contiene diez términos consecutivos por clase de paso $q\in(Q,2Q]$. Para $Q=\lfloor L^{3/4}\rfloor$ la suma por bloques da el exponente $1/4+(3/4)(7/12)=11/16$, con divisor $(\log L)^{7/12}$.
