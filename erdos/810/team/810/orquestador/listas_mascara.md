# Coste de una reconstrucción común fuera del perfil opuesto

28 de diciembre de 2026. Acompaña a [la estimación para el vecino del cubo](entropia_vecino.md). Si se pide una única palabra de salida que no use la fila desconocida al reconstruir, la prohibición exacta da una cota logarítmica directa para la información de los mensajes.

Sea una tabla propia con todos los rectángulos completos arcoíris y con emparejamientos de colores $p_i$. Para una fila $x$ del dominio de $i$ definamos

$$
                  E_{ix}=\{u:A_{\rm tab}(x,p_i u)=1\}.
$$

Las posiciones no definidas se omiten. Tenemos $x\in E_{ix}$ y para dos filas distintas del dominio no son simultáneamente posibles $u\in E_{ix}$ y $x\in E_{iu}$.

Sea $(X,I)$ un par aleatorio con $X$ en el dominio de $I$. Dibujemos $W$ uniforme en el cubo de las filas, independiente del par, y pongamos $V=W\oplus e_X$. Sea $D$ un mensaje arbitrario con alfabeto finito y $R=R(I,D)$ una palabra binaria que discrepa de $W$ siempre en a lo sumo $s$ posiciones de fuera de $E_{IX}$. Entonces

$$
            H(D\mid I,W)+H(D\mid I,V)\ge
            H(X\mid I)-1-\log_2(2s+1).                              \tag{1}
$$

Si sólo se supone un promedio de a lo sumo $s$ errores, la cota sigue valiendo restando $\log_2 e$ al lado derecho.

**Prueba.** Sea $J$ el indicador de $R_X\ne W_X$. Como $W_X\ne V_X$, si $J=0$ se cumple $R_X\ne V_X$. Los errores de $R$ fuera de $E_{IX}$ son los mismos con las dos palabras. Para una de las situaciones $J=1$ con $U=W$ o $J=0$ con $U=V$ fijemos $I=i,U=u,D=d$. Sea $S$ el conjunto de discrepancias de $R(i,d)$ con $u$. Toda fila candidata $x$ está en $S$. Si además el número de errores es a lo sumo $b$, entonces $|S\setminus E_{ix}|\le b$.

Para un conjunto de $k$ candidatas de este tipo, cada pareja distinta aporta al menos un error a una de las candidatas. Luego $\binom k2\le kb$, es decir, $k\le2b+1$. Para usar una media de errores sin pagar por comunicar $b$, conviene la forma siguiente. Si $\lambda_x$ es la ley posterior de las filas candidatas y $b_x=|S\setminus E_{ix}|$, la esperanza $\bar b=\sum_x\lambda_x b_x$ cumple

$$
                    H(\lambda)\le \log_2(2\bar b+1)+\log_2 e .      \tag{2}
$$

En efecto al ordenar las candidatas por $b_x$ creciente, la de lugar $j$ tiene $b_x\ge(j-1)/2$. El número de orden menos uno es una variable entera no negativa de media a lo sumo $2\bar b$. Su entropía está acotada por la de una geométrica de esa media, que da (2), con interpretación directa si $\bar b=0$. Si se usa (2), en (1) se añade el sumando $-\log_2 e$ al lado derecho. Para un límite uniforme $s$ sobre el número de errores basta $k\le 2s+1$ y no hace falta el sumando.

Poner $T=W$ si $J=1$ y $T=V$ si $J=0$. Dado $X,I$, cada átomo de $T,J$ tiene probabilidad a lo sumo $2^{-n}$, donde $n$ es el número de filas. En efecto $T,J,X$ determinan $W$ y ésta es uniforme dado $X,I$. Así
$$
 I(X;T,J\mid I)\le (n+1)-n=1.
$$
Al condicionar cada entropía de la izquierda de (1) a $J$ y quedarse con el sumando que utiliza la palabra correspondiente se obtiene
$$
 H(D\mid I,W)+H(D\mid I,V)\ge H(D\mid I,T,J)
       \ge H(X\mid I)-1-H(X\mid I,T,J,D).
$$
La última entropía se acota por $\log_2(2s+1)$ en el caso uniforme. Con límite medio se aplica (2) y la concavidad del logaritmo. Esto prueba las dos versiones.

Si $(X,I)$ procede de elegir una celda uniforme entre al menos $\delta n^2$ celdas, con a lo sumo $Cn$ colores, se tiene $H(X\mid I)\ge \log_2(\delta n/C)$. La estimación crece en consecuencia si $s=o(n)$. El supuesto de que la reconstrucción $R$ se calcula con $I,D$ sin conocer la fila es importante. La [cota cualitativa por eliminación de triángulos](entropia_vecino.md) permite que la reconstrucción use las etiquetas de la celda, pero no da aquí el crecimiento logarítmico.
