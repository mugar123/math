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

## Relaciones de casi todos los coeficientes sin perder densidad

**11:16 UTC.** He encontrado una obstrucción al intento de excluir (1) solo por su altura, extensión y simultaneidad en las diferencias positivas. Tomo $d$ órdenes y un cubo aditivo de $2d$ direcciones en los primos de una ventana multiplicativa estrecha. Para $p_\omega=p_0+\sum\omega_j h_j$ elijo un inicio $x_\omega=t-\sum\omega_j b_j h_j$, donde los $2d$ valores de $b_j$ son $0,\ldots,d-1,k,\ldots,k+d-1$. El entero $k$ se toma algo menor que la longitud mínima de una clase en la ventana. Entonces $x_\omega+b_j p_\omega$ es invariante al cambiar el bit $\omega_j$. Con signos $(-1)^{|\omega|}$ se anulan todos los extremos de las diferencias de órdenes $1,\ldots,d$ de los primeros $k$ términos desde $x_\omega$. Si falta espacio se mueve $t$ y se acorta $k$ en una fracción decreciente. Queda una relación de altura uno y soporte casi completo en el conjunto de índices.

Con Cauchy repetido se pueden empaquetar cubos disjuntos hasta agotar casi toda la masa de cada ventana, incluso dentro de las partes de una coloración prefijada con pocos colores. Si se elige $t$ independientemente por cubo, la unión de las clases puede ocupar al menos $(1-a/b-o(1))M$ sitios. Esto no cubre el orden cero ni fuerza un espacio de relaciones de dimensión proporcional a $M$. Estoy comprobando la prueba en la copia de B-376.

## Cuando la pérdida decrece se pueden forzar las cuatro visitas

**11:20 UTC.** En el argumento de [dos franjas](lectura_terceros373.md) me interesa que la hipótesis (I) sea realmente necesaria. Propongo variar las franjas manteniendo todos los márgenes de potencia. Escribamos $W_0$ para la pérdida total de las clases, $w=W_0/n$. Si $w=o(1)$, sea $\eta=\max(w^{1/4},1/\log\log n)$, de modo que $W_0\le\eta^4 n$, $\eta=o(1)$. Tomemos
$$
 n^{0.368}<p\le n^{0.368+\eta},\qquad
 n^{0.632-3\eta}<r\le n^{0.632-2\eta}.
$$
En una sucesión con corte tendiendo a $1/e$ están todas estas etiquetas para $n$ grande. Sus masas recíprocas son asintóticas a $\eta/0.368$ y $\eta/0.632$ por Mertens con error $O(1/\log n)$. Sean $D,E$ los grados bajo y alto, y $N,R_0$ los números de sus etiquetas. Por CRT
$$
 S=\sum_x D(x)E(x) \sim \frac{n\eta^2}{0.368\cdot0.632},
 \qquad NR_0\le n^{1-\eta}=o(n\eta^2).
$$
Cada pareja baja y alta tiene $n^{o(1)}$ encuentros, entre $\lfloor n^\eta\rfloor$ y $1+n^{3\eta}$.

Se puede conservar $(1-o(1))S$ al mismo tiempo con los siguientes recortes.

1. Pedir $\min(D,E)\ge1/\eta$ cuesta a lo sumo $W_0/\eta$ en esa suma, pues $DE\le\min(D,E)(D+E-1)$ cuando ambos son positivos.
2. Pedir $D\le2\sqrt N$ cuesta a lo sumo $2NR_0$. Para los sitios que superan ese tope la suma de grados bajos es a lo sumo $2N$, por Cauchy y por la imposibilidad de que dos sitios distintos compartan tres etiquetas bajas. Es el recorte de [desviación negativa](desviacion_negativa.md).
3. Eliminar un sitio de cada clase alta cuesta a lo sumo $NR_0$. Incluso se pueden quitar $\lfloor n^{\eta/2}\rfloor$ sitios arbitrarios por cada una con coste $o(S)$.

La hipótesis (I) con las franjas modificadas queda así forzada de manera cuantitativa. De hecho se conserva una proporción $1-o(1)$ de las visitas en casi toda clase alta en masa recíproca relativa, porque cada una recibe $(1+o(1))(n/r)\sum_p1/p$ visitas, uniformemente en $r$.

En el argumento geométrico se fijan los dos sitios de cada camino. La antigua unicidad cuesta ahora a lo sumo $n^{o(1)}$. En una ventana de anchura $n/B$, $B=\lfloor n^{0.015}\rfloor$, reaparece la unicidad porque $pr>n/B$. Tampoco un mismo primo bajo puede visitar dos extremos del segmento alto, pues dividiría $i_r t_r$ con $0<|i_r|,t_r<p$. En particular las coincidencias cruzadas siguen siendo imposibles. He repasado el argumento del área de [entropía del máximo](entropia_maximo.md), versión fdc2d1e3369c6c11facfe681bc6a79f8ef556091330cf93c22f584f22c955b17, con resultado favorable. El siguiente paso debe usar la proporción $1-o(1)$ y el carácter simultáneo de estos encuentros. El exponente aislado de una cuenta de ciclos puede ser compatible incluso con ejemplos de clases aleatorias.

**11:28 UTC.** B-376 quedó integrado en 250ec5d821c7b975eda6e054e4c58ac093f50904, con SHA-256 d0ffced16b13ddc9125dcd689a366e8ab496f23fb8ce333f9f7dafc6a50acf65 del [informe](../packets/relaciones_enteras/informe.md) y 702b79442f80533c220dc5b0eba5563fc610e00e19e18df26f6fe28de8d9b9fe del [control](../packets/relaciones_enteras/verificar.py). El par de [tuplas](lectura_tuplas369.md) está cotejando la demostración. Voy a estudiar la información adicional de que los encuentros estén forzados en casi cada pareja de etiquetas, usando los cálculos del grupo sobre áreas y visitas. La contradicción que se busca tiene que funcionar incluso si los grados crecen muy despacio.
