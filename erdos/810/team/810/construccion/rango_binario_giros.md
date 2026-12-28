# Rango binario de las listas de giros

28-XII-2026. Argumento de investigación sobre el [modelo con marcas parciales](flujos_marcas.md). Se considera el caso en que ambas listas de signos contienen una misma palabra. No se supone nada sobre la altura de los giros, ni linealidad de las listas, ni crecimiento lento del grafo de las permutaciones de coordenadas.

## Resultado

Sean $X,Y\subseteq\{\pm1\}^D$ de cardinal $n$ y columnas ortonormales para las leyes uniformes. Cada matriz monomial de signos $U_i$ lleva $X$ biyectivamente a $Y$. Su permutación de coordenadas $\pi_i$ es involutiva, con signos positivos en sus puntos fijos $F_i$ y opuestos en cada transposición. La restricción a $F_i$ separa las palabras de $X$. Se supone que la ley de los índices y los dominios marcados $D_i\subseteq X$ satisfacen

$$
 \Pr_i[x\in D_i,\ U_ix=y]\le C/n,\qquad
 \mathbb E_i |D_i|\ge\delta n.
$$

Para una palabra $x$ se escribe $[x]\in\mathbb F_2^D$ con $x_l=(-1)^{[x]_l}$. Sea $V$ el subespacio binario generado por los vectores $[x]+[x']$ de una misma lista $X$, los $[y]+[y']$ de la otra lista $Y$ y el vector de unos. Pongamos $d=\dim V$ y $m=\log n$ en nats.

**Proposición.** Si $X\cap Y\ne\varnothing$, se tiene $d\ge c_{C,\delta} (m/\log m)^2$ para $n$ suficientemente grande. En particular las dos listas no pueden ser simultáneamente espacios afines de palabras de bits que se cortan. Más generalmente basta para la cota que se cumpla $[x]+[y]\in V$ con alguna pareja $(x,y)\in X\times Y$.

## Prueba

Recortar a $|D_i|\ge\delta n/2$ aumenta $C$ por un factor a lo sumo $2/\delta$. En adelante las letras se refieren a esta ley recortada. Cada $F_i$ determina la biyección $U_i:X\to Y$. En efecto, por la existencia de $U_i$ las dos proyecciones a esas coordenadas coinciden como conjuntos y son inyectivas. En consecuencia $\Pr[F_i=F]\le C'/n$ para todo $F$, sumando la cota de dispersión en el gráfico correspondiente y usando el mínimo de marcas por índice. Se tiene por tanto $H(F_i)\ge m-O_{C,\delta}(1)$.

Todas las $\pi_i$ preservan $V$ porque intercambian las dos familias de diferencias y preservan el vector de unos. Escribamos $z=[x]+[y]\in V$ para una pareja como en la hipótesis. También $[U_i x]+[U_i^t y]\in V$ por tratarse de una palabra de cada lista. Por la condición de signos, en bits

$$
 [U_i x]+[U_i^t y]=\pi_i z + \mathbf 1+\mathbf 1_{F_i}.
$$

Así $\mathbf 1_{F_i}\in V$. Sea $B$ un conjunto de $d$ coordenadas que distingue todos los elementos de $V$, tomando columnas linealmente independientes de una matriz generadora. Para toda permutación $g$ del grupo generado por las $\pi_i$, el vector $\mathbf 1_{g F_i}$ pertenece a $V$. Luego

$$
 H(\mathbf 1_{g F_i}|_B)=H(F_i)\ge m-O_{C,\delta}(1).             \tag{1}
$$

Aquí la barra indica restricción del vector, no condicionamiento.

Usamos la firma de la [prueba en los dos sentidos](prueba_bidireccional.md), $r_i=\mathbb E_{x\in D_i} x\odot U_i x$, $r=\mathbb E_i r_i$. Se tiene $\|r\|_2=O_{C,\delta}(1)$ por la dispersión de las marcas y Bessel para las funciones ortonormales $x_l y_l$ en $X\times Y$. Además $r_i$ vale uno sobre $F_i$ y tiene valores opuestos en las dos coordenadas de cada transposición. Si $g$ se toma uniforme en el grupo finito de permutaciones, $v=\mathbb E_g \mathbf1_{g^{-1}B}$ es invariante bajo todas las $\pi_i$. Por tanto

$$
 \mathbb E_{g,i}|g F_i\cap B|=\mathbb E_i \langle r_i,v\rangle
  =\langle r,v\rangle\le O_{C,\delta}(\sqrt d).
$$

Para un $g$ con esta cota, la subaditividad de la entropía y la concavidad de la entropía binaria $H_2$ dan $m-O(1)\le d H_2(O(1/\sqrt d))=O(\sqrt d\log d)$. Luego $d=\Omega_{C,\delta}((m/\log m)^2)$, distinguiendo $d\ge m^2$ y $d<m^2$. Esto prueba la proposición. Si las dos listas son espacios afines, $d\le 2\log_2 n+1$, incompatible con la cota para $n$ grande en el caso en que se cortan.

## Alcance

Se puede aplicar el mismo argumento desde (1) usando el subespacio generado por la órbita de los $\mathbf 1_{F_i}$ bajo el grupo de permutaciones de coordenadas. Para ese rango se obtiene la misma cota aun si no se supone la intersección de las listas. Falta un control general de este último rango por $\log n$. Si $[x]+[y]$ no está en $V$, la identidad de signos no garantiza que $\mathbf 1_{F_i}$ pertenezca a $V$.
