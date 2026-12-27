# Rectángulos en tablas de lazos de Moufang finitos

27 de diciembre de 2026. Candidato a resultado parcial para Erdős 810. El criterio abarca tablas no asociativas. No se presupone que una coloración general admita semejante modelo.

## 1. Enunciado y fuentes

Un lazo es un conjunto con elemento neutro $1$ y una multiplicación para la cual las traslaciones $L_a(x)=ax$ y $R_a(x)=xa$ son biyecciones. Es de Moufang si satisface

$$
 (ax)(ya)=(a(xy))a .
$$

**Teorema propuesto.** Fijado $\delta>0$, para todo lazo de Moufang finito $M$ de orden $n$ suficientemente grande en función de $\delta$, si $A\subseteq M\times M$ tiene al menos $\delta n^2$ celdas, existen $x\ne x'$ e $y\ne y'$ con las cuatro celdas de $\{x,x'\}\times\{y,y'\}$ en $A$ y $xy=x'y'$. En particular, una selección de celdas que evite esos rectángulos tiene tamaño $o(n^2)$, uniformemente en el lazo. La misma conclusión vale para toda tabla obtenida permutando filas, columnas y símbolos.

Se usan los resultados siguientes.

* El teorema 5 de [Solymosi, The (7,4)-conjecture in finite groups](https://arxiv.org/abs/1309.0133) contiene la conclusión cuando $M$ es un grupo. Sólo se necesita su caso abeliano.
* De [Grishkov y Zavarnitsine, Sylow's theorem for Moufang loops](https://arxiv.org/abs/0709.2696), abreviado GZ, se usan la descripción por grupos de trialidad de la sección 3, los lemas 7 y 8, la clasificación citada al principio de la sección 2 y los teoremas 3(i) y 4. Se detallan los usos en cada paso.
* Las identidades equivalentes de Moufang y la asociatividad de cada sublazo generado por dos elementos se recuerdan, por ejemplo, en la sección 1 de [Levin](https://arxiv.org/abs/2501.02294). En particular, hay inversos en las dos traslaciones, las potencias son inequívocas y $L_a R_a=R_a L_a$.

## 2. Operaciones que conservan la configuración

Un **isotopismo** entre tablas es un triple de biyecciones de filas, columnas y símbolos que lleva una tabla a la otra. Si la tabla se lleva a sí misma lo llamamos autotopismo. En adelante componemos biyecciones de derecha a izquierda.

**Paso a un cociente de núcleo acotado.** Para un homomorfismo sobreyectivo $M\to N$ de lazos, todas las fibras tienen el mismo tamaño $b$, pues las traslaciones las permutan transitivamente. Numeramos los símbolos de cada fibra del 1 al $b$. Algún índice retiene al menos $\delta n^2/b$ celdas de $A$. Escogemos independientemente un representante por cada fibra de filas y por cada fibra de columnas. La densidad esperada de celdas retenidas en la tabla de representantes es al menos $\delta/b$. Una elección concreta la alcanza. Si en $N$ se halla un rectángulo de la configuración en esas celdas, en $M$ los dos símbolos diagonales coinciden porque tienen la misma imagen y el mismo índice. Este paso cuesta a lo sumo un factor $b$ en densidad.

**Isótopos principales.** Para $a,b\in M$ se puede recentrar la tabla en $(a,b)$ cambiando la operación a

$$
 x*y=R_b^{-1}(x)\, L_a^{-1}(y).
 \tag{1}
$$

El neutro es $ab$ y las biyecciones de filas y columnas $R_b,L_a$ mandan $(a,b)$ a $(ab,ab)$. Esta nueva operación es de Moufang. Incluimos una verificación. Si $P_z=L_zR_z$, las identidades de Moufang dan los autotopismos

$$
 (L_z,R_z,P_z),\qquad (P_z,L_z^{-1},L_z),
 \qquad (R_z,P_z^{-1},R_z^{-1}).
 \tag{2}
$$

Para el tercero se puede componer el inverso del primero con el segundo. La existencia de un autotopismo que empiece por $(L_z,R_z)$ para cada $z$ caracteriza la identidad de Moufang, ya que el tercer componente está determinado fijando la segunda entrada igual al neutro.

Consideremos primero $x\circ y=R_b^{-1}(x)y$. Si $u=R_b^{-1}(x)$, el par $(L_x^\circ,R_x^\circ)$, transportado a la operación original, es

$$
 (R_b^{-1} L_u R_b,\ R_x R_b^{-1})
 =(R_b^{-1} L_u R_b,\ P_b R_u P_b^{-1}).
$$

Se ha usado $R_{ub}L_b=P_b R_u$, que es la identidad de Moufang. Es un par de autotopismo porque es el conjugado del primer par de (2) para $z=u$ por el tercer par para $z=b$. El caso de cambiar sólo la segunda entrada se obtiene en el lazo opuesto, que también es de Moufang. Aplicando este segundo cambio a $\circ$ con parámetro $ab$, y observando que $L_{ab}^{\circ}=L_a$, se obtiene (1).

**Bloques de un cociente.** Sean $M\to Q$ un homomorfismo y $U,V$ dos fibras. El producto en $U\times V$ toma valores en una única fibra $W$ y da una tabla latina sobre esas tres partes. Escójase $(a,b)\in U\times V$. Entonces $R_b:U\to W$ y $L_a:V\to W$ son biyecciones y (1) restringida a $W$ hace de $W$ un lazo de Moufang de orden igual al del núcleo. Así el bloque es isotópico a una tabla de lazos de ese orden. Entre todos los bloques hay uno de densidad al menos la densidad global.

## 3. Un bloque abeliano por trialidad

Un grupo con trialidad $G$ viene provisto de una acción de $S=\langle \sigma,\rho\rangle$, imagen de $S_3$, donde $\sigma^2=\rho^3=(\rho\sigma)^2=1$. Para todo $g\in G$ se tiene $m m^\rho m^{\rho^2}=1$ si $m=g^{-1}g^\sigma$. Por GZ, sección 3, el conjunto

$$
 M(G)=\{g^{-1}g^\sigma:g\in G\}
$$

es un lazo de Moufang mediante la operación

$$
 x\cdot y=(x^\rho)^{-1} y (x^{\rho^2})^{-1}.
 \tag{3}
$$

Cada grupo de trialidad cociente por un subgrupo normal $S$-invariante da una aplicación sobreyectiva de los lazos asociados. La sobreyectividad se ve levantando $g$ en la fórmula anterior.

**Lema de bloques.** Sea $B\triangleleft G$ abeliano e invariante por $S$. Los bloques de la aplicación $M(G)\to M(G/B)$ son isotópicos a tablas de grupos abelianos del orden $|M(G)\cap B|$.

**Prueba.** Fijemos dos fibras con representantes $x_0,y_0$. Escribimos $x=b x_0,\ y=c y_0$, donde $b,c$ recorren sendos subconjuntos de $B$ que contienen al neutro. Con $z_0=x_0\cdot y_0$, la expresión

$$
 (x\cdot y) z_0^{-1}
$$

es un producto en $B$ de la forma $U(b)V(c)$. En efecto, por (3) se insertan tres factores $(b^\rho)^{-1},c,(b^{\rho^2})^{-1}$ entre las constantes de $z_0$. Al pasarlos a la izquierda quedan conjugados por productos de constantes y conmutan por normalidad y conmutatividad de $B$. Las dos funciones envían el neutro al neutro.

Sea $H\subseteq B$ el conjunto de todos los símbolos del bloque multiplicados a la derecha por $z_0^{-1}$. Fijando $c=1$ o $b=1$ se ve que las dos funciones son biyecciones sobre $H$, por la propiedad latina. Por tanto $HH\subseteq H$. Al ser finito y contener el neutro, $H$ es un subgrupo abeliano de $B$. Esto prueba el lema, incluido el tamaño porque todas las fibras tienen la cardinalidad de la fibra del neutro. $\square$

## 4. El caso de los lazos de orden potencia de primo

Sea $M$ un lazo de Moufang de orden potencia de un primo $p$. Por GZ, sección 3 y lemas 7 y 8, existe un $p$-grupo finito $G$ con trialidad tal que $M=M(G)$ y $G=[G,S]$. Sea

$$
 \gamma_1=G,\qquad \gamma_{j+1}=[\gamma_j,G],
 \qquad K_j=M(G)\cap\gamma_j .
$$

Si la clase de nilpotencia es $c$ entonces $\gamma_c\ne1$, $\gamma_{c+1}=1$. Los $K_j$ son los núcleos de $M(G)\to M(G/\gamma_j)$.

**Observación.** $S$ no actúa trivialmente en dos factores consecutivos $\gamma_j/\gamma_{j+1},\gamma_{j+1}/\gamma_{j+2}$ no triviales. En efecto, los conmutadores dan una aplicación bilineal $S$-equivariante

$$
 (\gamma_j/\gamma_{j+1})\times(G/\gamma_2)
 \ \longrightarrow\ \gamma_{j+1}/\gamma_{j+2}
$$

cuyos valores generan la llegada. Es la aplicación usual de la serie central inferior, bien definida por $[\gamma_i,\gamma_j]\subseteq\gamma_{i+j}$. Si las dos capas indicadas fueran triviales como módulos de $S$, la aplicación se anularía en la segunda variable sobre todas las diferencias $v^s-v$. Estas generan $G/\gamma_2$ porque $G=[G,S]$. Es una contradicción.

Cada capa donde $S$ actúa no trivialmente tiene también una acción no trivial de $\sigma$, pues en $S_3$ los conjugados de una transposición generan el grupo. Existe entonces $g\in\gamma_j$ tal que $g^{-1}g^\sigma\in K_j\setminus K_{j+1}$.

Supongamos que una sucesión de $p$-lazos de orden tendiendo a infinito tiene selecciones de densidad al menos $\delta$ sin rectángulo. Se permite que $p$ varíe. Pasemos a subsucesiones.

* Si $c\to\infty$, tomamos $j=\lfloor c/2\rfloor+1$. El subgrupo $\gamma_j$ es abeliano por $[\gamma_j,\gamma_j]\subseteq\gamma_{2j}=1$. Entre las capas de índices $j,\ldots,c$ al menos $\lfloor(c-j+1)/2\rfloor$ tienen acción no trivial. Así $|K_j|\to\infty$ por los descensos estrictos. El lema de bloques con $B=\gamma_j$ y el teorema abeliano de Solymosi se aplican al bloque más denso.
* Si $c$ está acotada, podemos fijarla y extraer una subsucesión en la que cada $|K_j|$ es acotado o tiende a infinito. Tomemos el último $j$ con $|K_j|\to\infty$. Pasamos a $M(G/\gamma_{j+1})$ perdiendo a lo sumo un factor acotado $|K_{j+1}|$ en densidad. Ahora $B=\gamma_j/\gamma_{j+1}$ es central y la intersección del lazo con $B$ tiene tamaño $|K_j|/|K_{j+1}|\to\infty$. Se aplican otra vez el lema de bloques y Solymosi.

Ambos casos contradicen la hipótesis, lo que prueba el teorema para lazos de orden potencia de primo.

## 5. El paso a todos los órdenes

Escribimos $|M|_{3'}$ para la parte del orden coprima con 3.

### 5.1. Si la parte coprima con 3 tiende a infinito

Primero comprobamos que todo lazo de Moufang de tal orden tiene un $p$-sublazo $P$ de tamaño tendiendo a infinito para algún primo $p\ne3$, posiblemente variable. Por el teorema 4 de GZ tiene, para cada $p$, un cuasi-Sylow cuyo orden es el producto de las partes $p$ de todos los factores de composición salvo las excepciones siguientes. Un factor de Paige $M(q)$ de orden $q^3(q^4-1)/(2,q-1)$ se omite si $p$ divide $(q^2+1)/(2,q-1)$. No hay otras excepciones.

En efecto, si para todo $p\ne3$ los tamaños de estos cuasi-Sylow fueran $\le B$ en una subsucesión, las partes coprimas con 3 de todos los factores de grupo juntos quedarían acotadas por $B^{B}$. Sólo pueden aparecer primos $\le B$ en esas partes. El 2 no se omite nunca y cada factor de Paige es par, luego hay a lo sumo $\log_2 B$ factores de Paige. Cada $q$ queda acotado. Si la característica es distinta de 3, el cuasi-Sylow de dicha característica cuenta $q^3$. Si $q$ es potencia de 3, todo primo que divide $q^2-1$ es distinto de 3 y se cuenta, pues $(q^2+1)/(2,q-1)$ es coprimo con $q^2-1$. Así $q^2-1\le B^{B}$. Esto acotaría $|M|_{3'}$, una contradicción.

Se escoge una órbita de celdas bajo el grupo completo de autotopismos cuya densidad de $A$ sea al menos $\delta$. Recentremos en una celda de esa órbita mediante (1). El isótopo $M'$ es de Moufang del mismo orden y las órbitas se transportan por conjugación de los tres componentes de las biyecciones. Así la órbita $\mathcal O$ de $(1,1)$, denotando por 1 al nuevo neutro, tiene densidad al menos $\delta$.

Se elige en $M'$ un $p$-sublazo $P$ como arriba. Entonces $P\times P\subseteq \mathcal O$. En efecto, los dos primeros autotopismos de (2) permiten las transformaciones

$$
 (1,1)\ \longmapsto\ (a^2,a^{-1})\
 \longmapsto\ (1,a^{-3}).
$$

Se ha aplicado el segundo para $a$ y después el primero para $a^{-2}$. Todo elemento de $P$ tiene orden potencia de $p\ne3$ y por ello es un cubo inverso de una de sus propias potencias. Para $x,y\in P$ se alcanza así $(1,yx^{-1})$, y el primer autotopismo para $x$ lo lleva a $(x,y)$.

Finalmente, un autotopismo uniforme de $M'$ manda cada celda de $P\times P$ a una celda uniforme de $\mathcal O$. Existe una imagen de la subtabla con densidad de selección al menos $\delta$. Al deshacer ese isotopismo, el caso ya probado de $p$-lazos da un rectángulo.

### 5.2. Si la parte coprima con 3 está acotada

Supongamos $|M|_{3'}\le B$. Tomemos una serie normal

$$
 1=N_0\triangleleft N_1\triangleleft \cdots \triangleleft N_\ell=M
$$

en la que todos los $N_i$ son normales en $M$ y cada $N_i/N_{i-1}$ es normal mínimo en $M/N_{i-1}$. Se construye ascendiendo desde 1. El teorema 3(i) de GZ afirma que cada factor es producto directo de grupos simples isomorfos o es un único lazo de Paige simple.

Hay a lo sumo $\log_2 B$ factores de orden que no sea potencia de 3. Cada uno tiene orden acotado en función de $B$.

* Para un grupo simple $D$ cuyo orden no sea potencia de 3, la acción sobre las clases de un 3-Sylow es fiel por simplicidad y no trivialidad. Por tanto $|D|\le B!$, y hay a lo sumo $\log_2 B$ copias del mismo dentro del factor.
* Para $M(q)$, si la característica es distinta de 3 se tiene $q^3\le B$, y si es 3 se tiene $q^2-1\le B$ por la fórmula de su orden.

Los demás factores forman un número acotado de intervalos de factores consecutivos de orden potencia de 3. En una sucesión de órdenes crecientes se puede pasar a una subsucesión con número fijo de intervalos, permitiendo intervalos vacíos, en la que el producto de los órdenes de cada intervalo o está acotado o tiende a infinito. En el primer intervalo desde abajo con producto tendiendo a infinito, escribamos $N_a$ para el extremo inferior y $N_b$ para el superior. Entonces $|N_a|$ está acotado y $N_b/N_a$ es un 3-lazo de orden tendiendo a infinito.

Pásese primero a $M/N_a$, perdiendo un factor acotado de densidad. En la tabla resultante tómese un bloque de densidad máxima del homomorfismo $M/N_a\to M/N_b$. Por la sección 2, ese bloque es isotópico a un lazo de Moufang del orden de $N_b/N_a$. Se aplica el caso de las potencias de primo y se levanta la configuración.

Los dos casos 5.1 y 5.2 cubren cualquier supuesta sucesión de contraejemplos, tras extraer subsucesiones. Queda probado el teorema propuesto. $\square$

## 6. Consecuencia de recuento y alcance

La conclusión cualitativa implica $\omega_\delta(n^2)$ rectángulos en toda selección de densidad al menos $\delta$. En efecto, si hubiera a lo sumo $C n^2$ rectángulos en una subsucesión, retener cada celda independientemente con probabilidad $\tau$ y eliminar una celda por cada rectángulo superviviente dejaría en esperanza al menos $(\tau\delta-C\tau^4)n^2$ celdas. Para $\tau>0$ suficientemente pequeño esto contradice el teorema.

La prueba permite $O(1)$ etiquetas auxiliares por símbolo por el mismo argumento de elegir un índice común de la sección 2. También permite tablas que sólo concuerdan con la de Moufang en una fracción positiva de las celdas seleccionadas. No se obtiene aquí una cota cúbica uniforme para todos los lazos de Moufang ni se prueba que toda tabla latina parcial suficientemente densa tenga una parte grande con este tipo de estructura.

La afirmación para grupos finitos y su uso en 810 son anteriores. El paso a todas las tablas de Moufang se presenta como candidato, sin pretensión de prioridad bibliográfica.

## 7. Comprobaciones finitas de las fórmulas

Desde este directorio queda reproducible la orden siguiente.

    python3 verifica_moufang.py | tee verificacion_moufang.txt

[El programa](verifica_moufang.py) usa la semilla 810271227 y sólo la biblioteca estándar. [La salida](verificacion_moufang.txt) corresponde a Python 3.12.14. Comprueba los tres autotopismos, el cálculo de conjugación y todas las celdas de recentrado para dos lazos no asociativos de órdenes 12 y 16. Para el lazo conmutativo de orden 81 comprueba las identidades y seis recentrados aleatorios. Finalmente comprueba las fórmulas del lema de bloques en $S_3^3$ con el subgrupo $A_3^3$. Estas verificaciones dan ejemplos y ayudan a detectar errores de signos o de composición. La prueba general es la de las secciones anteriores.
