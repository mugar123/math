# Intercambios con permutaciones de columnas distintas según el índice interior

28-XII-2026. Argumento de investigación sobre la hipótesis de densidad límite 1/2 en 810. El modelo es una variante de la [transferencia de bloques](../../../notes/block-transfer.md) sin bloques de macrocolor constante. Primero se obtiene una condición necesaria en el régimen límite y después se deducen consecuencias en [columnas de las componentes](columnas_componentes.md). No se obtiene una construcción ni se ha excluido la densidad positiva en tablas generales.

## Un sistema de dos escalas

Usamos filas $(a,x)$, columnas $(b,s)$ y colores $(v,i)$ con $a,s,v\in[m]$ y $x,b,i\in[K]$. Para cada $a$ sea $L_a$ un cuadrado latino en $x,b,i$ y para cada $b$ sea $T_b$ un cuadrado latino en $a,v,s$. La regla para obtener el color es

$$
            T_b(a,v)=s,\qquad i=L_a(x,b).
$$

Es latina en las partes de tamaño $mK$. Se elige una submáscara arbitraria de densidad tendente a $1/2$ y se exige la condición arcoíris de 810. Consideramos de momento $K$ fijo y $m\to\infty$. Al elegir $a,v$ se ve una tabla interior $D_{av}$, de filas $x$ y columnas $b$, con bit de ocupación

$$
          D_{av}(x,b)=A((a,x),(b,T_b(a,v))).
$$

Su coloración por $L_a$ es admisible pues en esa copia $v$ es constante. A diferencia del caso anidado, al cambiar $a$ por $a'$ y conservar la columna $(b,s)$ se obtiene un nuevo $v'$ que puede depender de $b$.

Por ejemplo, en cadenas de $h$ bits, la regla

$$
             z_j=x_j+y_j+F_j(x_{<j},y_{>j})\quad (\bmod 2)
$$

con funciones arbitrarias tiene esta propiedad en cada corte $j\le h-\ell$ frente a $j>h-\ell$, con $K=2^\ell$ y $m=2^{h-\ell}$. Se resuelve la fila desde el primer bit y la columna desde el último. Las partes $a,v$ son los prefijos de la fila y del color, la parte $b$ es el sufijo de la columna. Los bits sufijo del color dependen sólo de $a,x,b$ y los del prefijo sólo de $a,b,s$. La operación sobre los sufijos también es del mismo tipo. La geometría de actualización es la de una red de mariposa (*butterfly*).

## Componentes vistas desde una columna

En una tabla interior $D$ con coloración $L$ consideremos el siguiente grafo $\Gamma_D$ de sus $K^2$ posiciones. Para dos marcas distintas de un mismo color unir sus dos cruces si uno está activo. El otro necesariamente es un hueco. Por tanto es un grafo bipartito, sin lazos. Afirmamos que, para $K$ fijo, la proporción de las tablas $D_{av}$ con la propiedad siguiente tiende a uno.

**Condición C.** Cada componente conexa de $\Gamma_D$ tiene el bit de $D$ constante sobre su intersección con cada columna.

La afirmación no se deduce sólo de que cada tabla interior sea admisible. En la prueba se emplea la desigualdad asintótica de densidad para la tabla grande.

## Preparación de la ley conjunta

Para $K$ fijo, $x,b$ fijos, la matriz binaria en $a,s$ correspondiente a esos dos índices converge a la constante $1/2$ en norma de corte normalizada. En efecto la [cota local de densidad](../../../paper/rainbow.tex) se aplica a la matriz de orden $m$ con la paleta de $Km$ colores y da cota superior $1/2+o(1)$ en cada caja de lados lineales. Su densidad total tiende a $1/2$ pues lo mismo ocurre en media en las $K^2$ matrices. La cota inferior de corte se sigue restando las otras tres cajas, estimando por el área las de un lado $o(m)$.

Llamaremos tipo $D$ de $a,v$ a la pareja de la máscara y el cuadrado completo $L_a$. Hay sólo una cantidad finita $d=d(K)$ de tipos. Para $b$ fijo denotaremos por $D^b(a,s)$ el tipo de la única pareja $a,v$ tal que $T_b(a,v)=s$. Para un tipo $D$ definimos

$$
             F^b_D(a,s)=1_{D^b(a,s)=D}.
$$

Consideraremos una partición $\mathcal P$ de las filas $a$ en $k$ clases, acotadas independientemente de $m$. El subíndice $\mathcal P$ denota el promedio dentro de cada clase, en cada columna por separado. Escribamos $I_a$ para la clase de $a$ y

$$
     \mu^b_{a,v}(D)=(F^b_D)_{\mathcal P}(a,T_b(a,v)).
$$

Por el control de corte de las matrices en $a,s$, para $k$ acotado se cumple al elegir $a,v$ uniformes

$$
  \mathbb E\left|\sum_D \mu^b_{a,v}(D)D(x,b)-1/2\right|=o(1).   \tag{1}
$$

En efecto en cada clase de filas se suma el valor absoluto de la desviación por columnas y se usa un corte para cada signo, con $k$ acotado. Además, para cada $b$,

$$
     \Pr[\mu^b_{a,v}(D_{av})<\rho]\le d\rho.                    \tag{2}
$$

Basta pasar de $a,v$ a $a,s$ por $T_b$ y condicionar a la clase y a $s$.

## Acoplamiento que hace falta

Fijemos un tipo $D_0$ presente en al menos $\gamma m^2$ posiciones $a,v$ a lo largo de una subsucesión, con $\gamma>0$ fija. Marquemos esas posiciones si además $\mu^b_{a,v}(D_0)\ge\rho=\gamma/(4Kd)$ para todo $b$. Por (2) quedan al menos $3\gamma m^2/4$ posiciones. Agruparlas por $I=I_a$ y $v$, y retener sólo los grupos de tamaño $s_{I,v}\ge(\gamma/4)|I|$. Quedan al menos $\gamma m^2/2$ posiciones. Elegir una posición $a,v$ uniforme de las retenidas y luego $a',v$ uniforme independiente en su grupo, permitiendo repetir la primera. La probabilidad de $a=a'$ es $O_\gamma(k/m)$.

Consideremos los tipos cruzados para cada $b$,

$$
      U_b=D^b(a',T_b(a,v)),\qquad V_b=D^b(a,T_b(a',v)).
$$

Las dos listas se intercambian por simetría. Se necesita para todo $b$ que $\Pr[U_b=D_0]$ esté separada de cero y que cada bit $U_b(x,b)$ tenga media tendente a $1/2$.

Controlaremos las medias sobre los rectángulos que forman los grupos elegidos. En concreto, para cada $b$ y color macro $v$ formen $W^b_v$ sumando, sobre los grupos retenidos $S=S_{I,v}$, las matrices

$$
          \frac1{|S|} 1_{S\times T_b(S,v)}.
$$

Poner $W^b=\sum_v W^b_v$. Se cumplen $\|W^b_v\|_F^2\le k$, $\|W^b\|_F^2\le4m^2/\gamma$, por disjunción dentro de cada $v$, y porque cada celda de una clase $I$ recibe a lo sumo $|I|$ términos de peso a lo sumo $4/(\gamma|I|)$. Al emparejar $F^b_D$ con $W^b$ se obtiene, salvo el factor igual al número total de posiciones retenidas, $\Pr[U_b=D]$. Al emparejar $(F^b_D)_{\mathcal P}$ se obtiene la media de $\mu^b_{a,v}(D)$ bajo la elección de las posiciones retenidas.

Para cualquier $\epsilon>0$ se puede escoger $\mathcal P$, con un número acotado de clases en función de $\epsilon,K,\gamma$, para que

$$
     |\langle F^b_D-(F^b_D)_{\mathcal P},W^b\rangle|\le\epsilon m^2   \tag{3}
$$

para todos $b,D$, donde las posiciones retenidas y los pesos se forman a partir de la partición final. Es el incremento de energía del [acoplamiento de bloques](../../../notes/block-coupling.md). Para evitar dependencia circular se empieza con cualquier partición acotada, por ejemplo una sola clase. Si falla (3), mantener los pesos del testigo fijos durante la siguiente ronda de refinamientos. Para toda partición más fina $\mathcal Q$ mientras el incremento de energía de $F^b_D$ respecto de $\mathcal P$ sea menor que $\gamma\epsilon^2/16$, Cauchy da

$$
 |\langle F^b_D-(F^b_D)_{\mathcal Q}, W^b\rangle|\ge\epsilon m^2/2.
$$

Algún $v$ contribuye en valor absoluto al menos $\epsilon m/2$. Refínese $\mathcal Q$ por el conjunto de filas de los rectángulos de $W^b_v$. Como refina a $\mathcal P$, esa matriz pasa a ser constante por clase en cada columna. Puesto que $\|W^b_v\|_F^2\le k$ con el número inicial de clases de esta ronda, el incremento de energía de este refinamiento es al menos $\epsilon^2/(4k)$. Así se alcanza el incremento objetivo en un número acotado de refinamientos. Se vuelven a determinar las posiciones retenidas con la nueva partición y se repite si hace falta. La suma de las energías está acotada por $dK$, lo que demuestra (3).

Las conclusiones sobre $U_b$ se deducen de (3), (1) y la selección por $\rho$. Primero se hace tender $m$ a infinito con $\epsilon$ fija y después $\epsilon$ a cero, tomando un límite de las leyes de las dos listas, que viven en un conjunto finito. Resulta

$$
     \Pr[U_b=D_0]\ge\rho,\qquad
     \mathbb E U_b(x,b)=\mathbb E V_b(x,b)=1/2.                    \tag{4}
$$

No se afirma que la ley del tablero compuesto por las columnas de los $U_b$ sea la de $D_{av}$, ni que $U_b$ sea igual a $U_{b'}$.

## Constancia en columnas

Escribamos $U(x,b)=U_b(x,b)$ y $V(x,b)=V_b(x,b)$. Para dos marcas $(x,b),(u,d)$ del mismo color interior en $D_0$ las dos copias en $a,v$ y $a',v$ dan, salvo $a=a'$, la restricción

$$
                   U(u,b)+V(x,d)\le1.
$$

También se permite que sea la misma marca interior pues las dos filas y las dos columnas de la tabla grande son distintas si $a\ne a'$. En el límite la desigualdad vale siempre, y (4) obliga a la igualdad en cada realización de probabilidad positiva. En particular $U(e)+V(e)=1$ para cada marca $e$ de $D_0$. Para una arista de $\Gamma_{D_0}$ con posición activa $e$ y hueco $e'$ se tiene $U(e')+V(e)=1$, luego $U(e')=U(e)$. El tablero $U$ es constante en cada componente. Para una columna $b$ dada se puede escoger por (4) una realización con $U_b=D_0$. En esa columna las posiciones de $D_0$ de una misma componente tienen el mismo bit. Esto prueba la condición C de $D_0$, y como los tipos son finitos prueba la afirmación para la proporción de tablas interiores.

## Situación de la reducción

Si $K$ varía se puede tomar una subsucesión diagonal con $m$ suficientemente grande en función de cada $K$. Así cualquier sucesión de cadenas binarias de órdenes crecientes con esta regla y densidad tendente a $1/2$ daría tablas de orden $K\to\infty$ con condición C y densidad tendente a $1/2$. Para obtenerlas se usa la media de las densidades interiores, la cota superior $1/2+o(1)$ para cada tabla interior por la desigualdad local, y el resultado para cada $K$ fijo. No se dispone por ahora de esta reducción fuera de la hipótesis de las dos escalas.
