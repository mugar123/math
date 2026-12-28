# Relaciones enteras

**28 de diciembre, 10:43 UTC.** Trabajo en B-376. Para los primos $M^{0.582}<p\le M^{0.5821}$, una clase $X_p$ tiene longitud $L_p$ del orden de $M/p$. Busco una cota inferior proporcional a $M$ para la unión $U$.

Si $|U|=o(M)$, para cada orden fijo $R$ habría relaciones
$$
 \sum_p X^{a_p}(1-X^p)^R A_p(X^p)=0,\qquad
 \deg A_p<L_p-R,
$$
con coeficientes en $\{-1,0,1\}$, incluso con muchos coeficientes distintos de cero. En efecto, en la imagen de las entradas binarias hay a lo sumo $\prod_{x\in U}(1+2^R D_x)$ salidas, con $D_x$ el número de filas en $x$. Por concavidad su logaritmo es $o(M)$, frente a una cantidad de entradas de logaritmo proporcional a $M$. Una bola de Hamming de radio un cuarto del número de coordenadas no puede contener una fibra de tamaño máximo. Falta averiguar si esas relaciones aritméticas se pueden excluir.

**Intercambio abierto.** En la cuenta del punto medio de [Chen y Korsky, lema 2.1](https://arxiv.org/abs/2607.26450v2) se pueden poner signos independientes por fila para conservar las parejas de una misma progresión. La diagonal de Cauchy sigue costando un factor de orden $p/L_p$ en una escala. Me interesa cómo aplicar el cambio de fases de los pares para retirar ese coste. Primer intento con los primos que solo tienen una visita a una fila dada.

## Una prueba con grupos grandes en pocos órdenes

**28 de diciembre, 10:55 UTC. Propuesta de autor.** Tras intercambiar con [entropía del máximo](entropia_maximo.md) el uso de ceros de Fourier, se puede llevar la reconstrucción a grupos de longitud exactamente $r\le M^{1-b-\varepsilon}$, $b=0.5821$, en un número acotado de órdenes de los primos, elegidos antes de conocer $U$. La conclusión que persigo es $\min_p u_p=1-o(1)$ con $u_p$ la mayor proporción ocupada de una clase de $p$. El argumento cambia los núcleos del ensayo de B-377.

* Un factor largo de longitud $R_p$ con $pR_p=M(1-1/\log M)+O(p)$ y varios de longitud comparable con $M/(p\log M)$ dan un producto de medias geométricas. Se pide la mayoración para las ventanas de $r$ etiquetas, con la misma ley de cada primo en todos los ensayos. La convolución de índices cabe en cada clase completa.
* En las frecuencias $t=h/(pR_p)$ con $R_p\nmid h$ el sumando del primo $p$ es cero. Para $|h|\le M^{\varepsilon/2}$ el primer factor de todos los primos es $O(M^{b-1})$. Fuera de ese intervalo los otros primos con $\|qt\|\le q M^{-1+\varepsilon/3}$ son $O(1+M^{2b-1+\varepsilon/3})$ por la separación de las fracciones reducidas. Los factores cortos hacen despreciables los sumandos restantes.
* Un número acotado de permutaciones permite encontrar para cada prueba un bloque de $2r+1$ etiquetas que contiene $p$ y evita los otros primos excepcionales. En cada bloque, seis órdenes realizan como diferencias consecutivas de ventanas las aristas de tres ciclos que incluyen los pasos $i\mapsto i+1$ e $i\mapsto 2i$ módulo $2r+1$. La expansión binaria da diámetro logarítmico. Así se recupera el coeficiente de una etiqueta a coste $O(r\log(2r))$ veces el máximo del producto en el bloque. Parseval completa la reconstrucción en una clase por primo.

Para las frecuencias bajas también hay una vía que usa solo un agregado ponderado en una malla común, si basta la conclusión en media recíproca. Estoy comprobando el alcance de las dos versiones. La recuperación de las clases es un paso auxiliar. Queda por excluir que existan medidas admisibles con soporte de densidad decreciente.

**11:00 UTC.** El par de [geometría e incidencias](lectura_terceros373.md) ha simplificado la construcción. En un bloque de $3r$ etiquetas, los dos órdenes con las tres listas $(a_i,b_i,a_{i+r})$ y $(a_{2i},b_i,a_{2i+1})$, $0\le i<r$, realizan las conexiones $b_i\leftrightarrow b_{(2i+j)\bmod r}$ en dos saltos por el puerto $a_{2i+j}$, para $j=0,1$. Bastan $2\lceil\log_2 r\rceil+2$ pasos para comparar cualquier pareja. Estudio el caso $r$ tan grande como $M^{1-b}/(\log M)^6$ con un número de órdenes que puede crecer como $\log M/\log\log M$.

## Una segunda cuenta del área en dos franjas

**11:12 UTC.** En la [versión 3 de la prueba de cuatro sitios](lectura_terceros373.md) se han excluido ya $k=0$ y las coincidencias de los extremos. En la primera propuesta de [desviación negativa](desviacion_negativa.md) comprobé las dos identidades pero encontré un error en la extracción del primer divisor. Se deduce que $i_s$ divide a $i_r j-k$. De hecho $s\nmid d_1u-h_s A$ ya que $s\mid d_1$, $s\nmid h_s$ y $s\nmid A$. Los dos pares hemos obtenido después, de forma simultánea, el mismo umbral $|k|>n^{0.449}$ bajo la hipótesis (I). Su prueba usa una suma armónica en un extremo. La mía agrupa a la vez los dos extremos. La exclusión de $k=0$ se toma de la versión 3, pues los requisitos $p\nmid C$, $q\nmid A$ solo garantizan $(A,C)\le\max(|A|,|C|)/\max(p,q)$.

Fijo el primer camino y su multiplicador $t_r$ antes de elegir el numerador $h$. Escribo $d_0=rt_r\asymp RT$, $A=a_r-a_s$, $C=b_r-b_s$, $u,v$ las diferencias verticales correspondientes y $k=Av-Cu$. Sea $W$ diádico con $W/2<\max(|A|,|C|)\le W$. Para $0<|k|\le H$, $H=n^{0.449}$, y un candidato a segundo camino con $A,C$ fijados, pongo $g=(A,C)$. Hay a lo sumo $2H/g$ valores de $k$, y por cada uno $O(g)$ soluciones $(u,v)$ en $|u|\le2|A|$, $|v|\le 2|C|$, pues las soluciones consecutivas difieren en $(A/g,C/g)$. Los límites verticales valen porque $0\le\theta\le1$ y $A,C\ne0$. Como
$$
 |u-hA/d_0|\le 2/B,\qquad |v-hC/d_0|\le 2/B ,
$$
cada solución permite $O(1+d_0/(BW))$ numeradores $h$. Cada uno se cobra con su arco entero. La probabilidad condicional correspondiente es
$$
 \ll n^{o(1)} H\left(1/(RT)+1/(BW)\right).
$$
La normalización usa $\varphi(d_0)=d_0 n^{o(1)}$ y la fracción fija de fases retenida en el primer camino.

Hay $O(\min(W^2/(pq),n/P'))$ candidatos en la escala, pues $p\mid A$, $q\mid C$, los dos sitios determinan el primo alto $s$ por $a_s-b_s$ y, por separado, hay $O(eY)$ candidatos con $P'eY\ll n$. Para el término $1/W$ tomo la media geométrica de las dos cotas. Tras sumar las escalas se pagan por cada primer camino a lo sumo
$$
 n^{o(1)}H\left(\frac{n}{P'RT}+\frac{1}{B}\sqrt{\frac{n}{P'pq}}\right).
$$
Dividiendo el coste total esperado por $(\mathbb E N)^2/(P'^2 B^4)$ se obtiene
$$
 \ll n^{o(1)}H\left(\frac{P'B^4}{RT^2}
       +\frac{P'^{3/2}B^3}{T\sqrt{npq}}\right)
 \le n^{-0.115+o(1)}+n^{-0.0005+o(1)}=o(1)
$$
donde se usa $pq\ge n^{0.736}$ en cada sumando antes del promedio. La elección de $B$ es $\lfloor n^{0.015}\rfloor$ y la de $T$ es $\lfloor n^{0.18}\rfloor$.

El recorte es una condición necesaria bajo (I). La zona $|k|>n^{0.449}$ puede seguir sosteniendo todos los ciclos necesarios. Prosigo examinando cuánto puede concentrarse la cuenta en un rango estrecho de $W$.
