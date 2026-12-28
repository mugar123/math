# Costo de información de cuatro lecturas en potencias de tablas

28 de diciembre de 2026. Argumento candidato para Erdős 810. Se fortalece [la estimación para lecturas triangulares](lecturas_triangulares.md) cuando se intenta usar una potencia cuyo exponente puede depender del orden de la tabla. Sólo se necesita una construcción finita con copias condicionalmente independientes. Usamos logaritmos naturales y divergencia de Kullback–Leibler.

## Una desigualdad para tres lecturas

Sea $H$ una tabla parcial propia con al menos una celda. Sean $P,Q$ leyes finitas sobre seis entradas $a,b,c,u,v,w$, donde $Q$ es producto y $D=D(P\Vert Q)<\infty$. Las tres lecturas son
$$
          X=f(b,c,u),\qquad Y=g(a,c,v),\qquad Z=h(a,b,w).
$$
Sólo necesitamos que estén definidas y $(X,Y,Z)\in H$ con probabilidad uno bajo $P$. No se pide que las monedas $u,v,w$ sean independientes bajo $P$. Todas las entropías de las entradas y salidas originales se calculan bajo $P$. Escribimos $O(H)$ para el número de asignaciones a doce etiquetas con
$$
     (X_{jk},Y_{ik},Z_{ij})\in H
                        \qquad(i,j,k\in\{0,1\}).
$$

**Teorema.** Se cumple
$$
            2H(X\mid c)+2H(Y\mid c)+H(X\mid b)
                           \le \log O(H)+8D.                       \tag{1}
$$
También se puede usar $H(Y\mid a)$ en el último término del primer miembro. La letra $H$ denota entropía cuando se aplica a una variable.

**Duplicación.** Si una ley $R$ de $(U,V)$ se extiende a $(U,V_0,V_1)$ tomando dos copias independientes de $V$ condicionadas en $U$, entonces con la referencia $Q_U\otimes Q_V\otimes Q_V$ su divergencia es
$$
       2D(R\Vert Q_U\otimes Q_V)-D(R_U\Vert Q_U).
$$
Es la regla de la cadena. Empezando en $P$ duplicamos sucesivamente los siguientes bloques, cada vez condicionando en todas las entradas restantes.

1. $(a,v,w)$, para obtener $a_i,v_i,w_i$.
2. $(b,u,w_0,w_1)$, para obtener $b_j,u_j,w_{ij}$.
3. $(c,u_0,u_1,v_0,v_1)$, para obtener $c_k,u_{jk},v_{ik}$.

La divergencia final respecto de la ley producto con las nuevas copias de las referencias originales es a lo sumo $8D$. Para cada elección de $i,j,k$, las seis entradas $a_i,b_j,c_k,u_{jk},v_{ik},w_{ij}$ tienen ley $P$, pues cada duplicación conserva la ley de cada copia junto con lo que no se duplica. Por tanto las doce salidas dan siempre un octaedro en $H$.

**Lectura de cinco etiquetas.** Revelamos primero $c_0$ y después los bloques de esta tabla, en el orden indicado.

| Bloque nuevo $V_l$ | Entrada anterior $U_l$ | Etiqueta $B_l$ |
|---|---|---|
| $(b_0,u_{00})$ | $c_0$ | $X_{00}$ |
| $(b_1,u_{10})$ | $c_0$ | $X_{10}$ |
| $(a_0,v_{00})$ | $c_0$ | $Y_{00}$ |
| $(a_1,v_{10})$ | $c_0$ | $Y_{10}$ |
| $(c_1,u_{01})$ | $b_0$ | $X_{01}$ |

Denotemos por $L_l$ toda la información revelada antes del bloque $l$, que contiene $U_l$ y determina las etiquetas anteriores. Tenemos
$$
 H(B_l\mid B_1,\ldots,B_{l-1})
 \ge H(B_l\mid L_l)
 \ge H(B_l\mid U_l)-I(V_l;L_l\mid U_l)
 \ge H(B_l\mid U_l)-I(V_l;L_l).
$$
La segunda desigualdad usa que $B_l$ es función de $U_l,V_l$, y la tercera que $U_l$ es función de $L_l$. La suma de los últimos términos de información mutua no excede $8D$. En efecto la ley de referencia tiene los bloques independientes y la regla de la cadena para la divergencia añade en cada paso $I(V_l;L_l)$ más la divergencia marginal del bloque. En total no se supera la divergencia de la ley completa.

La entropía conjunta de las cinco etiquetas no excede $\log O(H)$ porque proceden de un octaedro. Sus entropías condicionadas a las entradas de la segunda columna suman exactamente el primer miembro de (1) por la propiedad de las leyes marginales. Se obtiene (1). Para la variante se usa en la última fila $(c_1,v_{01})$ con $a_0$ y $Y_{01}$. $\square$

Al promediar las seis versiones permutando las tres direcciones se obtiene
$$
 \frac56\big(H(X\mid b)+H(X\mid c)+H(Y\mid a)+H(Y\mid c)
                   +H(Z\mid a)+H(Z\mid b)\big)\le \log O(H)+8D.
$$
Para la tabla de suma en un grupo abeliano de orden $n$, $X=b+c$, $Y=a-c$, $Z=a+b$ con $P=Q$, $a,b,c$ uniformes independientes y las tres monedas constantes, hay igualdad en (1). Todas las entropías condicionales valen $\log n$ y $O(H)=n^5$.

## Potencias y cuatro caras

Tomamos $k\ge1$ tablas propias $H_j$ con a lo sumo $n$ filas, $n$ columnas y $n$ símbolos cada una, todas con al menos una celda. Las tres partes del producto $\mathcal H=\prod_{j=1}^k H_j$ se forman tomando tuplas, y las ternas se comprueban coordenada a coordenada. Las partes pueden haberse permutado de modo distinto antes de formar cada factor. Siempre se tiene
$$
                         O(\mathcal H)=\prod_{j=1}^k O(H_j).        \tag{2}
$$

Sean $F_1,F_2,F_3,F_4$ cuatro subconjuntos de una colección finita de variables con alfabetos finitos, $W$ la tupla en su intersección común, $P$ una ley conjunta y $Q$ una referencia producto. Escribamos $D_i=D(P_{F_i}\Vert Q_{F_i})<\infty$. Las cinco lecturas $X,X',Y,Y',Z$ son funciones de las intersecciones de las caras $13,24,14,23,12$, respectivamente. Cada salida es una tupla de longitud $k$. Bajo $P$ pedimos con probabilidad uno
$$
                 X=X',\qquad Y=Y',\qquad (X,Y,Z)\in\mathcal H .
$$
No se pide ninguna independencia entre las $k$ coordenadas de las salidas.

**Corolario.** Se cumple
$$
 \begin{split}
   \sum_{j=1}^k\log\frac{n^5}{O(H_j)}
     \le {}& \frac52\left(2k\log n-H(X\mid W)-H(Y\mid W)\right)\\
        &+\frac92(D_1+D_2)+2(D_3+D_4).                             \tag{3}
 \end{split}
$$

**Prueba.** Condicionar en $W$ y quitar esas coordenadas de las cuatro caras. Al promediar en $W$, la divergencia condicional en cada cara respecto de la referencia producto de sus restantes coordenadas no supera $D_i$, por la regla de la cadena. Bastará por tanto trabajar sin coordenadas comunes.

Como en [la reducción de cuatro caras](lecturas_triangulares.md), sean $a,b,c$ las tuplas de coordenadas que pertenecen exactamente a todas las caras salvo la 3, 4 y 2, respectivamente. Las monedas $u,v,w$ son las tuplas que aparecen sólo en las dos caras $13,14,12$, respectivamente. De este modo las lecturas de la primera cara tienen la forma del teorema y las seis tuplas son disjuntas. La divergencia de su proyección está acotada por $D_1$.

En la cara 4 se encuentran $c$ y todos los argumentos de $X'$, sin solaparse. Por tanto $I(X;c)=I(X';c)\le D_4$, por procesamiento de datos frente a la referencia producto. Asimismo $I(Y;c)\le D_3$ por la cara 3, e $I(X;b),I(Y;a)\le D_2$ por la cara 2. Usando (1) y su variante y tomando el promedio resulta
$$
      \frac52(H(X)+H(Y))\le
                    \log O(\mathcal H)+8D_1+D_2+2(D_3+D_4).
$$
Intercambiar las dos ternas y las dos caras de cruces da la misma cota con $D_1,D_2$ intercambiadas. Promediamos, usamos (2) y volvemos a introducir la condición en $W$. Esto prueba (3). $\square$

## Qué excluye la estimación

Si cada factor es una tabla con rectángulos completos arcoíris en alguna orientación de sus partes, completamos las tres partes con índices sin uso hasta el tamaño $n$. El recuento no cambia al permutar las partes, y la [cota ordinaria de octaedros](../../../notes/octahedra.md) da $O(H_j)/n^5=o(1)$ uniformemente al crecer $n$. Así el primer miembro de (3), dividido por $k$, tiende a infinito. En particular no basta pagar $O(k)$ nats en las cuatro proyecciones y otros $O(k)$ en el déficit de entropía de las lecturas de fila y columna. La conclusión vale para $k$ arbitrario en función de $n$ y permite que las lecturas entremezclen todas las coordenadas.

Esta restricción sólo contempla certificados con dos ternas y dos cruces y lecturas bien definidas en las intersecciones indicadas. No excluye esquemas con otras condiciones auxiliares o esquemas en que se fuerce una infracción entre varias posiciones sin cuatro caras prefijadas. Tampoco establece que toda tabla densa admita tales certificados.

## Comprobaciones finitas

El [verificador](verifica_entropia_triangular.py) usa aritmética racional para las tres duplicaciones, comprueba las ocho marginales y la identidad de las divergencias, y evalúa (1) y (3) con leyes uniformes y ponderadas, incluyendo restricciones y productos de dos tablas. Las igualdades de logaritmos se comprueban agrupando los factores primos, y las desigualdades estrictas se certifican con la serie de $2\operatorname{arctanh}$ en argumentos entre cero y un tercio, con la cola acotada por una serie geométrica. Para reproducir la [salida](verifica_entropia_triangular.out) úsese `python3 -B verifica_entropia_triangular.py` aquí con el archivo auxiliar [verifica_lecturas.py](verifica_lecturas.py). Ninguno de los dos argumentos asintóticos depende de esos ejemplos.
