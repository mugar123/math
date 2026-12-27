# Dos usos de Roth para el exponente 4/7 en las filas

El patrón buscado consta de los índices

$$0, h,2h,k,2k,\ell,\qquad 0<h<k,\quad h+\ell=2k.$$

Se permite que algunos coincidan. Las siguientes tres afirmaciones se verifican respectivamente en SixPattern, RothTwice y RothPattern.

## 1. Pasos para una forma fija

Para cada $d\in S$ elegimos un origen $x_d$ tal que $P_j(d)=x_d+jd\in A$ en los seis índices. Escribimos $N=|A|$. Por Cauchy, el conjunto $V$ de pares $(d,e)$ con $x_d=x_e$ satisface $|S|^2\le N|V|$. Definimos sobre $V$

$$F=(P_{2h}(d),P_\ell(e)),\qquad G=(P_{2k}(d),P_k(e)),\qquad H=P_h(d).$$

Se verifica la identidad

$$k(F_1+F_2)=hG_1+\ell G_2=k(2H+\ell e).$$

Cauchy da al menos $|V|^2/N^2$ coincidencias $F(v)=F(w)$. Cada una queda determinada por $(G(v),H(w))$. En efecto, conocemos la suma de coordenadas de $F(w)$ y por tanto el segundo paso de $w$. Su origen determina el del primer paso, que se recupera mediante $H(w)$. Así se conoce $F(v)$ y los índices distintos $2h$ y $2k$ permiten reconstruir $v$ usando $G(v)$. En total hay a lo sumo $N^3$ coincidencias. Se sigue $|S|^4\le N^7$ (si $N=0$, $S$ es vacío). Esta es una elección de proyecciones del §3 de [Katz y Tao](https://arxiv.org/abs/math/0102135).

## 2. Un origen con muchos pasos

Fijado $D\ge1$, elegimos por Roth una longitud $N$ tal que todo conjunto libre de triples en $[0,N)$ tiene cardinal a lo sumo $N/(4D)$. Elegimos $R$ de modo que para $M=NR$ Roth garantice la cota $M/(2DN^2)$ para conjuntos libres de triples en $[0,M)$.

Sea $B\subset[0,M)$ con $D|B|>M$. Para cada $x\in B$ sean $T_x$ los pasos positivos $h$ con $x+h,x+2h\in B$. Si ningún $T_x$ contiene un triple no constante, cada uno tiene a lo sumo $M/(2DN^2)$ elementos. Para cada $x$ hay a lo sumo $N|T_x|\le R/(2D)$ valores malos de $r\in[1,R]$, aquellos con $ir\in T_x$ para algún $1\le i\le N$. Por promedio existe un $r$ para el que basta eliminar a lo sumo $M/(2D)$ orígenes para evitar todos esos triples. Sea $B'$ el resto.

En cada ventana trasladada de $N$ términos de paso $r$, los índices de $B'$ están libres de triples. Al contar sobre todas las traslaciones, cada punto aparece $N$ veces y hay a lo sumo $M+Nr\le2M$ ventanas relevantes. Por tanto $|B'|\le M/(2D)$, contradicción. El triple $h<k<\ell$ de algún $T_x$ proporciona el patrón requerido.

## 3. Una familia común de diferencias

Para $A$ arbitrario reunimos en $E$ los pasos efectivos $hd$ de todos los patrones de paso $d>0$ con $\ell<M$. Cada $hd$ es paso de un triple de $A$. Hay a lo sumo $M^3$ formas, así que $|E|^4\le M^{12}|A|^7$. La familia es independiente del módulo que se vaya a estudiar.

Para $A\subset[b,b+L)$ y $t>0$, cada diferencia de $E$ divisible por $t$ impide a lo sumo $M$ candidatos a $r$ por las ecuaciones $irt\in E$ con $1\le i\le M$. Elegimos el primer $r>0$ que evita esos casos. En cada ventana de longitud $M$ y paso $rt$ el apartado anterior limita a $M/D$ los puntos de $A$. Se invierte el orden de los índices al utilizar ventanas escritas en forma descendente. Sumando las ventanas de la clase $a\bmod t$ se obtiene

$$D|A\cap(a+t\mathbb Z)|\le L/t+(M^2+M+1)(1+|E\cap t\mathbb Z|).$$

La interpolación por bloques con la cota trivial de longitud pierde ahora $R^{3/7}$, donde $R$ denota la escala de la fila. Con $R=\lfloor n^{87/200}\rfloor$ la condición de exponente es $b<1-2(87/200)(3/7)=439/700$.
