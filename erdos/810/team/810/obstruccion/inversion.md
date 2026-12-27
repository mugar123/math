# La mezcla simultánea de una permutación y su inversa no acota el autovalor negativo del operador por filas

27 de diciembre de 2026. Barrera para una posible demostración general de 810 por conmutadores. Las permutaciones de esta nota **no** dan una construcción densa para 810. El vector propio negativo tiene soporte disperso.

## 1. Dos operadores

Para $r$ permutaciones $h_i$ de un conjunto $W$ de tamaño $N$, escribamos $U_i e_x=e_{h_i x}$ y
$$
 K_{ij}=\frac1r U_j^* U_i,\qquad
 P=\frac1r\sum_i U_i\otimes U_i^* .
$$
Aquí $K$ actúa por bloques sobre $r$ copias del espacio de funciones sobre $W$. Es autoadjunto y $\lambda_{\min}(K)\ge -1+2/r$, pues los bloques diagonales son $\operatorname{Id}/r$ y los demás son unitarios divididos por $r$. En el segundo operador $J$ denota la proyección a constantes sobre $W^2$.

En el problema original se tienen indicadores $b_i$ de conjuntos $D_i$ con
$$
 \langle U_i b_j,U_j b_i\rangle=0\qquad (i\ne j).
$$
Si $d=\sum_i |D_i|/(rN)$, el cociente de Rayleigh del vector de bloques $b_i-d\mathbf 1$ es $(1/r-d)/(1-d)$. En el régimen positivo este vector, normalizado en la medida uniforme, tiene norma supremo acotada. Véanse [conmutadores](../../../notes/commutators.md) y [seis estados](../construccion/seis_estados.md).

**Proposición.** Existen familias con $r/N\to1/2$ tales que
$$
 \lambda_{\min}(K)=-1+\frac2r,\qquad \|P-J\|_{2\to2}=o(1).
 \tag{1}
$$
Esto excluye una desigualdad general que fuerce el autovalor negativo a tender a cero a partir de esa norma de mezcla. La demostración usa una operación afín simétrica en dos coordenadas, un cálculo en frecuencias y un desdoblamiento aleatorio de los puntos.

## 2. Operación simétrica y autovalor

Sea $p$ primo impar, $V=\mathbb F_p^2$ y
$$
 f(i,x)=(i_1+x_1+i_2 x_2,\ \ i_2+x_2+i_1 x_1)=i+L_i x,\qquad
 L_i=\begin{pmatrix}1&i_2\\i_1&1\end{pmatrix}.
$$
Se tiene $f(i,x)=f(x,i)$. Las filas de índices $i\in I=\{i:i_1i_2\ne1\}$ son permutaciones $\pi_i$ de $V$, con $r=|I|=p^2-p+1$. Elegimos signos $s_{ix}$ para $i,x\in V$. Tomamos signos justos e independientes por encima de la diagonal y en ella, y $s_{xi}=-s_{ix}$ para $i\ne x$.

Sobre $W=V\times\{+1,-1\}$, $N=2p^2$, se usan las permutaciones
$$
  h_i(x,t)=(f(i,x),s_{ix}t),\quad i\in I.
$$
Para $v_i=(e_{(i,+1)}-e_{(i,-1)})/\sqrt2$ se tiene $U_i v_j=-U_j v_i$ cuando $i\ne j$. Por tanto $(Kv)_i=(-1+2/r)v_i$ para **cualquier** elección de signos. Sólo dos puntos por bloque intervienen en el test.

## 3. Mezcla de las permutaciones sin signos

Sea $R_i e_x=e_{\pi_i x}$ en $\ell^2(V)$. Mostraremos
$$
 \left\|\frac1r\sum_i R_i\otimes R_i^*-J_{V^2}\right\|_{2\to2}
 = O(p^{-1/4}).
 \tag{2}
$$

Primero $\|\mathbb E_i R_i-J_V\|=O(p^{-1/2})$. Para una columna $x\in I$, el promedio de $e_{f(i,x)}$ es uniforme salvo por la exclusión de $p-1$ valores, por simetría. La diferencia respecto a $J_V$ en esas columnas tiene sumas absolutas por columna $O(1/p)$ y sumas absolutas por fila a lo sumo dos. En las columnas restantes la suma absoluta por columna es a lo sumo dos. Para un punto de llegada $u$ y $x=(t,1/t)$ singular, la igualdad $u=x+L_x i$ exige
$$
 u_2-1/t=t(u_1-t),
$$
que para $u$ fijo es una cúbica en $t$ con a lo sumo tres raíces. Cada una aporta a lo sumo $p$ opciones de $i$. Así la suma absoluta por fila en las columnas singulares es $O(1/p)$, incluyendo la contribución uniforme. La cota de Schur por sumas absolutas da el resultado. Esto trata los bloques de (2) donde al menos una coordenada es constante, excepto la constante total que queda cancelada.

En el complemento trabajamos en la base de Fourier $p^{-1}\psi(a\cdot x)$, donde $\psi(t)=\exp(2\pi\mathrm i t/p)$. Los índices de fila $(a,c)$ y columna $(b,d)$ tienen sus cuatro vectores no nulos. El sumando correspondiente a $i$ tiene entrada
$$
 \psi((d-a)\cdot i)\,1_{\{b=L_i^{\mathsf T}a,\ c=L_i^{\mathsf T}d\}}.
 \tag{3}
$$
Sea $G=(\mathbb F_p^\times)^2$. Eliminar las filas con $a\notin G$ cuesta $O(p^{-1/2})$ en norma. En efecto, dado $b\ne0$, sólo $O(p)$ índices buenos cumplen $(L_i^{\mathsf T})^{-1}b\notin G$, por la fórmula
$$
 (L_i^{\mathsf T})^{-1}b=(b_1-i_1 b_2,\ b_2-i_2b_1)/(1-i_1 i_2).
$$
Las sumas absolutas por columna en la parte eliminada son $O(1/p)$ y las de fila a lo sumo uno. Eliminar las columnas con $d\notin G$ se justifica igual usando $c$.

Agregamos a (3) los índices singulares con el mismo peso $1/r$ y las mismas ecuaciones formales. El coste en norma es $O(1/p)$. Para una fila con $c\ne0$ hay a lo sumo un $i$ singular con $c$ en la imagen de $L_i^{\mathsf T}$ porque esas imágenes son rectas distintas. Hay a lo sumo $p$ preimágenes $d$ y $b$ queda fijado. El argumento para las columnas usa $b\ne0$. Ya con todos los índices, podemos acotar la norma permitiendo también los vectores $b,c$ nulos, puesto que la matriz anterior es una restricción de ésta.

### Bloques de Weyl

Para $a,d\in G$, las ecuaciones de (3) determinan un único $i$ si son compatibles. Equivalen a
$$
 z=b_1d_2+b_2d_1=a_2c_1+a_1c_2,\qquad
 v-u=\omega(a,d):=a_1d_2-a_2d_1,
$$
donde $u=a_2 c_1$, $v=b_1 d_2$. Es un cambio de índices biyectivo al usar $(z,a,u)$ para filas y $(z,d,v)$ para columnas. El bloque de $z$ fijo es la matriz por bloques $r^{-1}(W_{a,d})_{a,d\in G}$ donde
$$
 (W_{a,d} g)(u)=\psi(\ell(a,d)u+m_z(a,d))\,g(u+\omega(a,d)),\qquad
 \ell(a,d)=\frac{d_1-a_1}{a_2d_2}-\frac{d_2-a_2}{a_1d_1}.
$$
En efecto $i_1=(b_1-a_1)/a_2$, $i_2=(b_2-a_2)/a_1$, $b_1=(u+\omega)/d_2$, $b_2=(z-u-\omega)/d_1$. La fase $(d-a)\cdot i$ es afín en $u$ con la pendiente indicada. El valor independiente de $u$ no se necesitará.

Las modulaciones y traslaciones de etiquetas $(\ell,\omega)$ distintas son ortogonales para Frobenius y tienen norma de Frobenius $\sqrt p$. Esto resulta directamente de las entradas de la matriz cuando las traslaciones difieren y de la ortogonalidad de caracteres si sólo difieren las modulaciones. Al multiplicar $W_{a,d}W_{e,d}^*$ las dos etiquetas se restan, salvo una fase escalar.

**Cuenta de coincidencias.** Para $a\ne e$ en $G$, el mapa
$$
 d\longmapsto(\omega(a,d)-\omega(e,d),\,\ell(a,d)-\ell(e,d))
 \tag{4}
$$
tiene a lo sumo $4p^2$ pares ordenados de argumentos con la misma imagen. Escribamos $A=a_1-e_1$, $B=a_2-e_2$. Fijada la primera componente $w=A d_2-B d_1$, la segunda es el cociente de
$$
 (1/a_2-1/e_2)d_1^2-(1/a_1-1/e_1)d_2^2
 +(e_1/e_2-a_1/a_2)d_1+(a_2/a_1-e_2/e_1)d_2
$$
por $d_1 d_2$. Si $A\ne0$, al evaluar el numerador sobre esa recta en $d_1=0$, $d_2=w/A$, da una cuadrática no nula en $w$. Luego para todos salvo a lo sumo dos valores de $w$ el cociente no es formalmente constante en la recta. Si $A=0$, entonces $B\ne0$ y se evalúa en $d_2=0$, $d_1=-w/B$ con el mismo resultado. En las rectas no excepcionales cada segunda componente tiene a lo sumo dos preimágenes, resolviendo una ecuación de grado a lo sumo dos. Esto da a lo sumo $2p^2$ coincidencias. Las dos rectas restantes aportan a lo sumo $2p^2$ más.

Por ortogonalidad y (4),
$$
 \left\|\sum_{d\in G} W_{a,d} W_{e,d}^*\right\|
 \le\left\|\sum_{d\in G} W_{a,d} W_{e,d}^*\right\|_F
 \le 2p^{3/2}\quad(a\ne e).
$$
Para $a=e$ la norma de operador es $|G|$. El producto de cada bloque de $z$ por su adjunto tiene por tanto sumas de normas de bloques en cada fila y columna a lo sumo $(|G|+2|G|p^{3/2})/r^2=O(p^{-1/2})$. La versión por bloques de la cota de Schur da norma $O(p^{-1/4})$ al bloque original. Esto prueba (2).

## 4. Efecto de los signos

En las fibras de dos puntos, las partes constante y alternante descomponen $U_i$ en $R_i$ y $R_i D_i$, donde $D_i$ es diagonal de entradas $s_{ix}$. El bloque constante en ambas fibras ya se trató en (2). Cada uno de los otros tres bloques de $P$ tiene norma esperada $o(1)$.

Para comprobarlo, los términos que involucran un solo signo tienen media cero. En los que involucran dos, su media es la matriz
$$
 \frac1r\sum_{i,x}
 |\,\pi_i x,x\,\rangle\langle\,x,\pi_i x\,|.
$$
Su norma es a lo sumo $p/r$ porque la multiplicidad de cada $(x,\pi_i x)$ es a lo sumo $p$, por el rango de $L_x$.

Separamos los términos restantes por el número $q$ de etiquetas de signos diferentes de $i$ que intervienen. Con un signo $s_{ix}$ se tiene $q=0,1$ según $x=i$ o no. Con dos signos $s_{ix}s_{iy}$ ya se ha quitado $x=y$ y tenemos $q=1,2$ según si uno de $x,y$ coincide con $i$ o ninguno. En el caso $q=1$ con dos signos se trata por separado qué etiqueta coincide con $i$.

Sea $J_0$ un subconjunto aleatorio independiente de $V$ que contiene cada punto con probabilidad $1/2$. En cada grupo de términos retenemos sólo los que tengan $i\in J_0$ y las $q$ etiquetas distintas de $i$ fuera de $J_0$. Multiplicar el promedio en $J_0$ de lo retenido por $2^{q+1}$ reconstruye exactamente la matriz de ese grupo. Para $J_0$ fijo, las contribuciones de índices $i\in I\cap J_0$ son matrices independientes y centradas, pues usan signos diagonales o correspondientes a pares de un extremo en $J_0$ y otro fuera, sin repetir ninguna variable entre índices diferentes. Antes del factor $1/r$ la norma de cada contribución es a lo sumo uno porque es una restricción en entradas de una matriz de permutación con signos.

Para una suma de tales matrices $Z_i$ de dimensión $p^4$, por dilatación autoadjunta y traza del momento de orden $2t$,
$$
 \mathbb E\left\|\frac1r\sum_i Z_i\right\|^{2t}
 \le 2p^4 \left(\frac{et}{r}\right)^t\quad (1\le t\le r).
$$
En efecto, las palabras con índices aislados tienen esperanza cero y las demás son a lo sumo $\binom rt t^{2t}\le (ert)^t$. Tomando $t=\lceil 5\log p\rceil$ se obtiene esperanza de la norma $O(\sqrt{\log p/r})$ uniformemente en $J_0$. La convexidad de la norma permite promediar en $J_0$ y sumar los grupos de términos. Así hay elecciones de los signos para las que los tres bloques adicionales tienen norma $o(1)$. Esta prueba completa (1).

## 5. Versión simultánea sobre tuplas largas

El mismo extremo negativo de $K$ también se puede obtener bajo la condición (1) de [brecha.md](brecha.md) con $r=\Theta(N)$ y una norma $\epsilon>0$ fijada de antemano, incluso exigiendo que cada par genere el simétrico. Aquí cambia la construcción.

Se toman $2r$ puntos de origen $(j,\pm1)$, $1\le j\le r$, y un conjunto disjunto de $Lr$ puntos de llegada, con $L$ constante suficientemente grande. Para cada pareja no ordenada de índices, permitiendo la diagonal, elegimos dos puntos distintos de llegada. No repetimos llegada en parejas incidentes en un mismo índice. Tampoco dejamos que un punto de llegada se elija en más de $\lfloor\alpha\theta r/2\rfloor$ parejas, donde $\theta=\epsilon^2/16$. Se puede hacer por elección voraz, pues las parejas ya tratadas que tocan los dos índices actuales prohíben a lo sumo $4r$ puntos y los saturados son a lo sumo $r(r+1)/\lfloor\alpha\theta r/2\rfloor$. Con $L>10/(\alpha\theta)$ quedan dos puntos para $r$ grande.

En una pareja $i<j$ enviamos $(j,+1),(j,-1)$ por $h_i$ a los dos puntos elegidos en ese orden y enviamos $(i,+1),(i,-1)$ por $h_j$ a ellos en el orden opuesto. En la diagonal se usa un orden arbitrario. Ya se tiene $U_i v_j=-U_j v_i$ para $i\ne j$. La parte prescrita tiene dominio común de $2r$ puntos y cada punto llega a ser una imagen prescrita en a lo sumo $\alpha\theta r$ índices, como en (2) de [brecha.md](brecha.md). Se añaden las parejas reservadas y suficientes puntos para que el total menos dos sea primo, se completan las cadenas en un ciclo aleatorio y se añade la transposición reservada. Se aplican literalmente las secciones 3 y 4 de esa nota con $n=r$. Esta variante conserva el vector negativo disperso. No se afirma que satisfaga la condición de un conjunto $S$ común y denso.

## 6. Control finito

En este directorio, ejecutar *python3 -B verifica_inversion.py*. Con semilla 810271229 se comprueban exactamente para $p=3,5,7$ las relaciones de signo, la cota sobre llegadas desde argumentos singulares, las identidades de cambio de coordenadas en los bloques de Fourier y la cuenta de coincidencias de (4). Véase [la salida](verificacion_inversion.txt). La prueba de normas y existencia asintótica es independiente de los ensayos.
