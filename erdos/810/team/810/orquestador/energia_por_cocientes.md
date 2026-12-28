# Energía aditiva de las máscaras por cocientes sucesivos

28 de diciembre de 2026. Argumento candidato para una condición necesaria en el problema 810. El resultado auxiliar es válido sobre cualquier cuerpo. Para las máscaras binarias mejora la [estimación por direcciones frecuentes](energia_mascaras.md). Una fuente de la idea de cancelar dos vértices en una relación de cuatro es la prueba para códigos lineales binarios de [Alrabiah y Guruswami, §1.1](https://arxiv.org/abs/2404.05864). Aquí pasamos al cociente por las letras muestreadas y las direcciones que se cuentan son linealmente independientes. La prueba es autocontenida salvo desigualdades básicas de entropía y concentración.

## Resultado

Sea $S$ un conjunto de $m\ge1$ vectores distintos de un espacio vectorial sobre un cuerpo cualquiera. Supóngase que, para todo espacio afín $U$ de dimensión finita,
$$
                    |S\cap U|\le D(\dim U+1)^2,\qquad D\ge1.         \tag{1}
$$
Escribamos
$$
 E(S)=\#\{(i,a,b,c)\in S^4:i-a=b-c\}.
$$
Se usan logaritmos naturales salvo indicación contraria.

**Teorema.** Hay una constante $K_D$ tal que
$$
                   E(S)\le K_D m^2\log^2(2m).              \tag{2}
$$
En particular la energía es $m^{2+o(1)}$ para $D$ fijo, y el número de valores de la suma $i+c$ es al menos $K_D^{-1}m^2/\log^2(2m)$ por Cauchy.

**Aplicación al 810.** Sea $A$ la matriz de ocupación de una tabla propia que tiene $n\ge1$ filas, $M\le Cn$ colores y cuatro colores en cada rectángulo completo. Tómese una familia de $m\ge1$ columnas con al menos $\delta n$ unos en cada una, donde $\delta>0$. Sus máscaras cumplen (1), con multiplicidad, para $D=\max(1,C/\delta)$. En efecto, para cada color las posiciones en las columnas elegidas con máscara en $U$ definen una submatriz cuadrada $B$ con diagonal de unos tras reordenar, de rango a lo sumo $\dim U+1$. La identidad de producto entrada a entrada $B\circ B^\top=I$ da que su orden es a lo sumo $(\dim U+1)^2$, ya que el rango de ese producto es a lo sumo el producto de los rangos. Se suma sobre los colores y se divide por $\delta n$. Cada multiplicidad es a lo sumo $D$, de manera que basta aplicar (2) al soporte y multiplicar la constante por $D^4$. Para la versión por filas se toma $n$ igual al número de columnas en ambas hipótesis, es decir, $M\le Cn$ y al menos $\delta n$ unos en cada fila elegida. En las dos versiones se puede tomar $D=\max(1,M/b)$ si $b>0$ es el mínimo número de marcas de los vectores elegidos.

Esto cubre tanto la suma binaria como la suma usual de matrices de ceros y unos. Para $m$ máscaras binarias y $\alpha$ uniforme en el espacio dual binario, otra formulación es
$$
       \mathbb E_\alpha\left|\sum_{v}(-1)^{\alpha(v)}\right|^4
                          \le K'_D m^2\log^2(2m),
$$
por ortogonalidad. La cota es una restricción sobre las máscaras. No se ha deducido la inexistencia de la coloración.

## Cuenta de aristas en direcciones independientes

En una lista de $s$ vértices con etiquetas vectoriales $z_b$, que admiten repeticiones, se da un grafo de arcos con direcciones $w_1,\ldots,w_k$ linealmente independientes. Un arco $b\to c$ de dirección $j$ exige $z_b-z_c=w_j$. Por vértice y dirección se admiten a lo sumo $L$ arcos entrantes y $L$ salientes, contando multiplicidades. Entonces el número de arcos es a lo sumo
$$
                         2Ls\log_2 s.                               \tag{3}
$$
En efecto, completamos las direcciones a una base del espacio generado por ellas y las etiquetas. Para una etiqueta aleatoria $Z$ de un vértice uniforme, y en cada fibra de $Z_{\ne j}$, elijamos un valor más frecuente de la coordenada $j$. Cada arco de dirección $j$ toca al menos un vértice con valor distinto del elegido. La proporción de tales vértices es a lo sumo la entropía condicional $H_2(Z_j\mid Z_{\ne j})$ en bits, pues cada valor distinto del elegido tiene probabilidad condicional a lo sumo $1/2$. Se cobra a cada vértice distinto del elegido a lo sumo $2L$ arcos de esa dirección. La regla de la cadena y la reducción de la entropía por condicionamiento dan
$$
            \sum_{j=1}^k H_2(Z_j\mid Z_{\ne j})
                           \le H_2(Z)\le\log_2 s.
$$

Más precisamente, si $Z'$ es una proyección lineal de $Z$ que anula todas las direcciones utilizadas, el número de arcos es a lo sumo
$$
                         2Ls H_2(Z\mid Z').                        \tag{3a}
$$
En efecto, cada arco está dentro de una fibra de $Z'$. En cada fibra usamos el argumento anterior con la distribución condicional de la etiqueta, conservando su entropía en vez de acotarla por el logaritmo del tamaño de la fibra, y después sumamos.

## Relaciones con pocas opciones fijados dos vértices

Consideremos un conjunto $\mathcal Q$ de cuádruplas ordenadas, sin multiplicidades, de cuatro elementos distintos de $S$ con $i-a=b-c$. Supongamos que en cada una de las seis elecciones de dos lugares, fijar los valores de esos lugares deja a lo sumo $L$ cuádruplas. Para $m$ suficientemente grande en función de $D$, si
$$
              L\ge10^6\sqrt{Dm}\log m,
$$
se cumple
$$
                 |\mathcal Q|=O_D\big(m^{3/2}L\log m\big).        \tag{4}
$$
Supondremos también que las cuádruplas se incluyen con todas las permutaciones de los lugares que preservan formalmente la ecuación. Para un conjunto arbitrario basta tomar la unión de sus imágenes por esas permutaciones, sin repetir cuádruplas y con un factor constante en $L$. Esta acción es transitiva en los cuatro lugares.

**Poda.** Si $\mathcal Q$ está vacía la cota es inmediata. Pongamos $d=|\mathcal Q|/(8m)$. Mientras haya un vértice que aparezca en el primer lugar de menos de $d$ cuádruplas, lo borramos junto con todas las cuádruplas incidentes. La pérdida total es a lo sumo $4md$ por la simetría. Queda un conjunto $T$ de $s\le m$ vértices con al menos $d$ cuádruplas restantes en el primer lugar por vértice. Fijados $i,a,b$, el valor de $c$ queda determinado y la cuádrupla aparece a lo sumo una vez. Así $d\le s^2$ y podemos suponer $s\ge4D$ al demostrar (4) por contradicción. La hipótesis (1) implica
$$
             \dim\langle T\rangle\ \ge\ \sqrt{s/D}-1
                                      \ \ge\ \tfrac12\sqrt{s/D}.   \tag{5}
$$
Aquí y en lo que sigue los ángulos denotan generación lineal.

**Muestreo.** Supongamos que $d>10^6 L\sqrt{Dm}\log m$. Escojamos $p_j=2^{-j}$ hasta el primer índice $J$ para el que $p_J\le1/(64\sqrt{Dm})$. Usando una variable uniforme independiente por vértice de $T$ y reteniendo las que sean a lo sumo $p_j$ obtenemos conjuntos encajados $T=T_0\supseteq T_1\supseteq\cdots\supseteq T_J$. Existe una elección con las tres propiedades siguientes.

* $|T_J|\le4p_Js$.
* Para todo $1\le j\le J$ y todo $i\in T$, quedan al menos $p_jd/2$ cuádruplas de la poda con primer lugar $i$ y $a\in T_j$.
* Para todo $1\le j\le J$ y todo $i\in T$, si fijamos además $b$ o $c$, a lo sumo $2p_jL$ cuádruplas de la poda tienen segundo lugar $a\in T_j$.

La primera condición cuesta a lo sumo $1/4$ de probabilidad por Markov. Para la segunda, cada letra $a$ aporta un número fijo entre cero y $L$ de cuádruplas. Tras dividir por $L$ se aplica la cota inferior de Chernoff para una suma independiente con sumandos en $[0,1]$. El fallo tiene probabilidad a lo sumo $\exp(-p_jd/(8L))$. En la tercera, al fijar $i,b$ o $i,c$ las distintas cuádruplas tienen distintas letras $a$, porque queda sólo una incógnita tras fijar $a$ y las cuádruplas no se repiten. Por Chernoff el fallo cuesta a lo sumo $\exp(-p_jL/3)$. Como $p_J>1/(128\sqrt{Dm})$, ambos exponentes en magnitud son al menos $100\log m$. Basta la unión sobre $O_D(m^2\log m)$ pruebas.

**Cocientes.** En el cociente por $\langle T_j\rangle$ elijamos $k_j$ elementos $i$ de $T_{j-1}$ cuyas imágenes formen una base de la imagen de $\langle T_{j-1}\rangle$. Para cada uno de ellos dibujamos los arcos $b\to c$ de todas sus cuádruplas con $a\in T_j$. Los vértices usados para los arcos son los de $T$ entero. La diferencia de sus etiquetas en el cociente es precisamente la imagen de $i$, pues desaparece $a$. Sea $Z_j$ la imagen de un mismo vértice uniforme de $T$ en el cociente por $\langle T_j\rangle$. La proyección de $Z_j$ a $Z_{j-1}$ anula todas las direcciones elegidas en este paso. Las propiedades del muestreo y (3a) dan
$$
              k_j p_jd/2\ \le\ 4p_j Ls H_2(Z_j\mid Z_{j-1}).
$$
Como $Z_{j-1}$ es función de $Z_j$, cada entropía condicional es una diferencia de dos entropías. Al sumar en $j$ se obtiene
$$
           \dim\langle T\rangle
               \le 4p_Js+8Ls(\log_2 s)/d
               \le \tfrac1{16}\sqrt{s/D}+\tfrac1{16}\sqrt{s/D},
$$
en contradicción con (5). Esto prueba (4).

## Separación de sumas y diferencias frecuentes

Para $m$ grande fijemos
$$
                    L=10^6\sqrt{Dm}\log m.
$$
En $S^*=S\cup(-S)$ llamemos frecuente a una dirección $v$ que se escribe $v=x-y$ de más de $L$ maneras ordenadas con $x,y\in S^*$. Sea $V$ el espacio generado por todas las frecuentes y $h=\dim V$. Tomamos una base de direcciones frecuentes y dibujamos los arcos en $S^*$ con esas diferencias. Los grados entrantes y salientes por dirección son a lo sumo uno. Por (3),
$$
              hL\le4m\log_2(2m).
$$
En particular $h+1\le10^{-4}\sqrt{m/D}$ para $m$ suficientemente grande en función de $D$.

Escribamos $S_\gamma$ para las clases de $S$ en el cociente por $V$. La unión de a lo sumo $h+1$ clases cabe en un espacio afín de dimensión a lo sumo $2h$, añadiendo a $V$ las diferencias de sus representantes con uno fijo. Por (1) dicha unión tiene tamaño a lo sumo $D(2h+1)^2$. Llamemos grandes a las clases de tamaño mayor que $5D(h+1)$. Hay menos de $h+1$ clases grandes, pues $h+1$ de ellas excederían esa cota. Se concluye que
$$
     \sum_{\gamma\ \mathrm{grande}}|S_\gamma|\le D(2h+1)^2\le m/100,
   \qquad \max_{\gamma\ \mathrm{pequeña}}|S_\gamma|
                   \le 5D(h+1)\le m^{0.51}.                        \tag{6}
$$
La segunda desigualdad requiere de nuevo $m$ suficientemente grande en función de $D$.

Contemos las soluciones de $i-a=b-c$.

* Las que tienen dos letras iguales son a lo sumo $6m^2$, fijando el par coincidente y una letra exterior al par.
* Las de cuatro letras distintas que tienen $i-a$, $i-b$ e $i+c$ fuera de $V$ satisfacen el supuesto de (4). En efecto al fijar dos letras se prescribe en las otras dos una suma o una diferencia hasta signo. Ninguno de esos valores es frecuente en $S^*$, que admite los dos signos. La familia es invariante al permutar los lugares conservando la ecuación, pues $i-a=b-c$, $i-b=a-c$ e $i+c=a+b$. El número de estas soluciones es
$$
                   O_D\big(m^2\log^2(2m)\big).  \tag{7}
$$
* Las que tienen alguna de esas tres expresiones en $V$ son a lo sumo
$$
                  3\left(\sum_\gamma\sqrt{E(S_\gamma)}\right)^2.   \tag{8}
$$

Para verificar (8), denotemos por $r_{A\pm B}$ la función que cuenta las representaciones con un sumando en cada conjunto. Siempre
$$
  \|r_{A\pm B}\|_2^2
    =\sum_v r_{A-A}(v)r_{B-B}(v)\le\sqrt{E(A)E(B)}.
$$
Para $i-a\in V$ la cuenta es $\sum_{v\in V}r_{S-S}(v)^2$ y sobre $V$ se tiene $r_{S-S}=\sum_\gamma r_{S_\gamma-S_\gamma}$. Se aplica la desigualdad triangular. Lo mismo vale para $i-b\in V$. Para $i+c\in V$ se usa $r_{S+S}=\sum_\gamma r_{S_\gamma+S_{-\gamma}}$ sobre $V$, con las clases ausentes vacías. La desigualdad triangular y Cauchy dan la misma cota, ya que
$$
       \sum_\gamma E(S_\gamma)^{1/4} E(S_{-\gamma})^{1/4}
                      \le \sum_\gamma E(S_\gamma)^{1/2}.
$$

## Inducción

La propiedad (1) se hereda en cada clase. Para las clases pequeñas no vacías, (6) da $\log(2|S_\gamma|)\le0.53\log(2m)$ para $m$ grande. Para las grandes usamos la cota trivial $\log(2m)$. Por inducción en $m$ y (6), el término (8) es a lo sumo
$$
         3K_D\left(\sum_{\gamma:S_\gamma\ne\varnothing}
                               |S_\gamma|\log(2|S_\gamma|)\right)^2
            \le 3(0.53+0.01)^2 K_D m^2\log^2(2m).
$$
Como $3(0.53+0.01)^2<1$, se puede elegir $K_D$ suficientemente grande para absorber (7), las coincidencias de letras y los tamaños iniciales, usando para éstos $E(S)\le m^3$. Esto termina la prueba.

## Comprobaciones finitas

Con Python 3, `python3 -B verifica_energia_cocientes.py` desde el directorio de esta nota reproduce la [salida](verifica_energia_cocientes.out) del [verificador](verifica_energia_cocientes.py). Se enumeran los 255 conjuntos no vacíos del espacio binario de dimensión tres y los 511 del espacio ternario de dimensión dos. Se ensayan todos los umbrales enteros entre uno y el tamaño de $S^*$ para la separación de relaciones, los límites al fijar dos letras y el paso por clases opuestas. Para una cadena de muestras por conjunto, con semillas en la salida, se comprueba (3a) sin redondear logaritmos. Si $n_v$ son las multiplicidades de una etiqueta, se usa $sH_2(Z)=\log_2(s^s/\prod_v n_v^{n_v})$. La parte asintótica no depende de la enumeración.
