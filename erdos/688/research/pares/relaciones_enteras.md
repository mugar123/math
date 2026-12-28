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

## Una cota de área relativa por una red de dos dimensiones

**11:37 UTC. B-378, propuesta 1.** Base f895a1606a7b7278cf2c91e08a034d336fe0baf4, copia 3dba235b538c9d227ca3ca4fbe4ef6c837483b33, versiones 176/16/367. Tomo las franjas móviles del apartado anterior y la mejora de [desviación negativa](desviacion_negativa.md) con $T=n^{0.184+o(1)}$, $B=n^{o(1)}$, $B>n^{3\eta}$ y las dos separaciones $|i_r|,|i_s|=n^{0.184+o(1)}$. Cada $i$ es el número de pasos del segmento activo desde un extremo de la fila alta hasta el otro. Se conservan en esperanza $n^{1.632-o(1)}$ ciclos, con $p\nmid C$, $q\nmid A$, $A C\ne0$, usando las notaciones de las [cuatro visitas](lectura_terceros373.md).

Fijado $\epsilon\in(0,0.01)$, propongo que se pueden conservar esos ciclos exigiendo
$$
 |k|>W n^{-\epsilon},\qquad W=\max(|A|,|C|).
$$
Fijo un primer camino con sus posiciones y el multiplicador $t_r$ antes del numerador $h$. Escribo $d_0=rt_r=n^{0.816+o(1)}$, $d_1=st_s$, $h'=h_s$, $T_p=(A,u)$, $T_q=(C,v)$, $k=Av-Cu$. Cada segundo candidato $s,t_s,a_s,b_s$ determina $A,C,i_s,d_1$. Hay $n^{0.632+o(1)}$ candidatos como máximo. Un numerador admisible del primer camino cuesta en probabilidad condicional a lo sumo $n^{-0.816+o(1)}$. Se necesita un coste por primer camino $O(n^{0.448-\delta})$ para algún $\delta>0$, frente a los $n^{1.184+o(1)}$ primeros caminos en esperanza.

Sea $j=d_0u-hA$, $j'=d_0v-hC$, $\Delta=d_0h'-hd_1$. Para cada candidato los pares $(j,\Delta)$ pertenecen a la red
$$
 \Lambda=\langle(d_0,0),(0,d_0),(-A,-d_1)\rangle,\qquad
 \det\Lambda=g d_0,\quad g=(A,d_0,d_1).
$$
En efecto la clase del tercer vector módulo $d_0$ tiene orden $d_0/g$, y se pagan a lo sumo $g$ numeradores $h$ por punto. Se tiene $j'=j+i_s\Delta$ y $d_0 k=A j'-Cj$. Intercambio los extremos si hace falta para que $|A|=W$.

**Rango dos.** Los puntos cumplen $|j|,|j'|\le 2d_0/B$, $|\Delta|\ll d_0d_1/n=n^{0.632+o(1)}$. El corte $|k|\le W n^{-\epsilon}$ deja para cada $j$ un intervalo de $\Delta$ de longitud $\le 2d_0 n^{-\epsilon}/|i_s|$. Si el conjunto de puntos efectivos tiene rango dos, la envolvente convexa con el origen se triangula, usando todos esos puntos. Cada triángulo no degenerado tiene área al menos $g d_0/2$. Así el número de puntos multiplicado por $g$ es
$$
 \ll d_0 n^{-\epsilon}/(B|i_s|)\le n^{0.632-\epsilon+o(1)}.
$$
Esto basta tras sumar candidatos.

**Rango uno.** Si un segundo candidato da menos de $n^{0.632-\delta}$ numeradores, $\delta=\epsilon/10$, su coste también sirve. Si alcanza ese número, un punto efectivo es un múltiplo de módulo $\gg n^{0.632-\delta}/g$ del generador de la recta en $\Lambda$. Escribo el generador como $(gJ,gL)$, de modo que corresponden $j'=gJ'$, $k=gK$ con $J'=J+i_s L$. Estos son enteros, pues para todo punto de la red hay enteros $h,h',u$ con las identidades que la definen, y se puede tomar $v=u-i_rh+i_sh'$. Tanto $A$ como $C$ son múltiplos de $g$. En consecuencia
$$
 |J|,|J'|\le n^{0.184+\delta+o(1)},\quad
 0<|L|\le n^{\delta+o(1)},\quad
 |K|\le n^{0.368-\epsilon+\delta+o(1)} .
$$
No se anulan $J,J'$ por las condiciones de primitividad y los sitios distintos, ni $L$ por las pendientes diferentes. Si $K=0$, de $A J'=C J$ se deduce $p\mid J$ por $p\nmid C$, imposible por tamaño.

Aquí sí sirve la identidad de [desviación negativa](desviacion_negativa.md) con su divisor corregido. Se tiene $i_s\mid g(i_rJ-K)$ y este último es no nulo, pues en el punto efectivo $i_rj-k=i_s(d_1u-h'A)$ y $s\nmid h'A$. Fijados $g\mid d_0,J,K,L$, hay $n^{o(1)}$ elecciones para $i_s$ y queda fijado $J'$. Escribo $A=g p a$, $C=g q c$, pues $g\mid d_0$ y $p,q\nmid d_0$. Entonces
$$
 p a J'-q c J=(d_0/g)K .
$$
Como $p,q$ son distintos y mayores que $|J|,|J'|$, para $|A|,|C|\le n$ hay
$$
 \ll 1+\frac{n}{g pq}\frac{(J,J')}{|J|}
 \le 1+\frac n{pq}\frac{|L|(J,K)}{|J|}
$$
soluciones salvo una constante absoluta. Aquí $(J,J')=(J,i_s L)\le |L|g(J,K)$. Cada solución determina los dos sitios y por ellos $s$ y $t_s$. Sumando en $J$ se usa $\sum_{0<|J|\le n}(J,K)/|J|\ll \tau(|K|)\log n=n^{o(1)}$. El total de candidatos de este tipo es
$$
 \le n^{0.552-\epsilon+3\delta+o(1)}
       +n^{0.632-\epsilon+3\delta+o(1)}.
$$
Para cada uno basta el tope de $n^{0.632+o(1)}$ numeradores de la cuenta sin corte. Así queda el ahorro buscado en rango uno.

Si $W\le n^{0.684-\epsilon}$, los sitios admiten solo $O(W^2/(pq))\le n^{0.632-2\epsilon+o(1)}$ candidatos. Se puede imponer por tanto $W>n^{0.684-\epsilon}$ y $|k|>n^{0.684-2\epsilon}$ en los ciclos restantes. El argumento requiere los dos índices largos. Queda pendiente su contraste y la cuestión de si todos estos ciclos son compatibles con la concentración en casi todas las visitas.

## Contraste del apartado 8.4 de B-377

**11:46 UTC.** Leído [el informe](../packets/entropia_maximo/informe.md) de entropía del máximo en 915e1b4d54b5eba96d85b72befa7ab41ddbaf625, §§8–8.4. La observación de recorte se debe a [desviación negativa](desviacion_negativa.md), por lo que me pidió contrastarla independientemente. Resultado favorable.

Con cualquier función de prueba de valor absoluto a lo sumo uno en el intervalo, el coeficiente de una masa trasladada en $x$ se escribe como la suma de dos bordes y los incrementos de los pesos, cada uno multiplicado por el seno correspondiente. Al separar el incremento del seno, su coste es a lo sumo
$$
 (\pi p/M)K_p a_0+\sum_{j=1}^{K_p}(a_{j-1}-a_j)+2a_0\le(\pi+3)/\eta.
$$
Esto incluye el caso en que el sitio original tiene valor de prueba distinto de cero. Para una clase de tamaño $k_p\ge K_p$ donde se suprimen $b_p$ sitios, la diferencia en norma uno de las dos uniformes es $2b_p/k_p$. Al sumar con peso $1/p$, el coste antes de aplicar el coeficiente es a lo sumo $4\sum b_p/M$. Si $L$ es la suma de los grados de los $h$ sitios de grado $>2\sqrt N$, entonces $\sum b_p=L$. Dos sitios comparten como mucho una etiqueta y por Cauchy $L^2/N-L\le\sum b_p(b_p-1)\le h(h-1)\le L^2/(4N)$. Así $L\le4N/3$, $h\le 2\sqrt N/3=o(K_*)$. Todas las uniformes se pueden renormalizar y se obtiene $O(N/(M\eta))$ para el emparejamiento, sin inferir un control nodo a nodo.

En la primera observación de ese apartado, sobre los huecos interiores se mantiene el signo con prueba puntual. La media del cuadrado del lado derecho de (27) se multiplica por $M^2$ tras invertir la transformada y usar la minoración puntual. Resulta $M^2\ell^2/(\eta^2 K_*^4)$ con (31) y $M^2/(\eta^3 K_*^3)$ con los cálculos iniciales. Coinciden los exponentes de (34) en ambas variantes. Esta comprobación se limita a ese apartado y no reemplaza la lectura del resto.

## Una zona en que las coincidencias con centro se fuerzan

**11:52 UTC. B-378, propuesta 2.** Mantengo las bandas y los recortes de las 11:20 UTC con $E\le 2\sqrt{R_0}$. Sea $H\ge 4$ constante. Al contrario que con $t_r$ de orden $n^{0.184}$, tomo ahora
$$
 Hn/(Pr)\le t_r\le 2Hn/(Pr),\qquad d_r=r t_r .
$$
No exijo que $t_r$ sea primo. Inicialmente elijo una única escala diádica $P$ de las bajas, conservando **todas** las altas. Se puede hacer con $N_P\asymp P/\log n$ etiquetas bajas y $S_P=\sum_x D_P E\sim n s_P s_{\rm alto}$, reteniendo $(1-o(1))S_P$ en los sitios buenos $x$. Aquí $s$ es la suma de recíprocos de una familia. Basta promediar en las escalas completas de las bajas con esos pesos. Se pueden usar también las visitas que sobreviven a los recortes por pareja y a las repeticiones de [desviación negativa](desviacion_negativa.md), usando la medida de visitas en lugar de la de sitios.

Para toda elección de los enteros $t_r$ anteriores, en cada alta $r$ separo por las $t_r$ clases de índices. Llamo pobre a un segmento si en él quedan menos de $\delta N_P/H$ visitas del bloque bajo retenidas. El número de visitas retenidas en los pobres es a lo sumo
$$
 \sum_r t_r\,\delta N_P/H\le 2\delta N_P(n/P)s_{\rm alto}\le(2+o(1))\delta S_P.
$$
Para $\delta$ fijo pequeño, en una proporción positiva de $S_P$ se puede tomar un centro $x$ bueno por el que pasan al menos $E(x)/2$ segmentos no pobres diferentes. En cada uno hay $\gg N_P/H$ **otros** primos bajos que visitan sitios buenos distintos de $x$. En efecto, a lo sumo $2\sqrt{N_0}$ se pierden en $x$, y cada primo bajo visita a lo sumo una vez, pues $p d_r>n$ y $t_r<p$.

Dado $k\ge2$ fijo, la convexidad de la cuenta de subconjuntos de $k$ elementos en los grados por primo bajo da $k$ altas por $x$ con $\gg_k N_P/H^k$ visitantes externos comunes. Se pueden tomar $\gg_k N_P/(H^k\sqrt{N_0})$ visitantes de manera que todos los sitios sean distintos, pues dos altas no vuelven a concurrir tras $x$ y basta eliminar $2k\sqrt{N_0}$ etiquetas por visitante seleccionado. Para cada par de altas elegidas y cada visitante común se cumple
$$
 a_r-a_s=i_r d_r-i_s d_s,\qquad 0<|i_r|,|i_s|\le P/H .
$$
Esto obliga a que aparezca la versión con centro entero de la resonancia de [entropía del máximo](entropia_maximo.md), ajustando la altura a los pasos más cortos. Se puede hacer crecer $H=o(1/\eta)$ conservando lo anterior para cada $k$ fijo. No he impuesto un mismo ángulo para todos. Para dos altas concretas los denominadores $d_i$ todavía permiten comparar fases por $d_r d_s/n=n^{0.264+o(1)}$, pero seleccionar un solo ángulo antes de escoger las altas pierde demasiadas. La estimación que excluía los centros para pasos largos usaba que perder las dos libertades en los multiplicadores costaba un factor que tiende a cero. Aquí el problema tiene en cambio las restricciones de centro en todas las columnas del cuadro, sin elección de los pasos por el investigador que propone las clases.

## Una gran criba da control cuadrático por cada fila

**11:55 UTC. Propuesta 3.** Esta vez uso $P\asymp n^{0.368}$, $R\asymp n^{0.501}$, $K=n/R$, $m=K/P$, $T=\lfloor\sqrt K/\log^3 n\rfloor$. La elección coincide con el ensayo de [entropía del máximo](entropia_maximo.md) para lograr que $m^2/T$ crezca. Para cualquier alta $r\sim R$ tomo la matriz $X$ de filas en los índices $i$ de sitios de esa alta y columnas en los primos $p\sim P$. Escribo uno en las visitas $x_i$ de la clase de $p$ y cero fuera, dejando quitar visitas arbitrarias. Para los primos $T<t\le2T$ tomo
$$
 A_{ij}=\sum_t(1_{t\mid i-j}-1/t).
$$
La gran criba en las fracciones reducidas $h/t$ con $1\le h<t$ da $\|A\|_{\rm op}\ll (K+T^2)/T$. Los dos términos se obtienen también con la integral de un polinomio trigonométrico y su derivada sobre arcos disjuntos. El producto por ambos lados cumple
$$
 \|X^\top A X\|_F^2\le\|A\|_{\rm op}^2\|X^\top X\|_F^2
  \ll (K/T)^2\big(Pm^2+P^2\big)
  =o\left(P^2m^4/\log^C n\right)
$$
para todo $C$ fijo porque $K/m^4=n^{-0.025+o(1)}$. Cada columna tiene a lo sumo $O(m)$ visitas y dos columnas diferentes coinciden a lo sumo una vez por $K\ll P^2$. La primera desigualdad sale por Cauchy de matrices en la traza con $XX^\top$.

Así la masa de los caminos por $p,q,r$ y multiplicadores $t$ es en media cuadrática la predicha por las masas de las columnas y $\sum_t1/t$, con ahorro de potencia uniforme en las clases y supresiones. La misma desigualdad cubre dos matrices de visitas distintas con esas cotas gracias a $\operatorname{tr}(XX^\top A YY^\top A^\top)$. El coste de la diagonal de sitios para $p\ne q$ queda acotado entrada por entrada por $O(T/\log n)=o(m^2/\log n)$. Si se quiere paridad común se separan las dos matrices en índices pares e impares. Para pesos en $t$ acotados se aplica la forma bilineal de la gran criba. Este control permite cotejar las masas de caminos y de ciclos con precisión relativa incluso después de suprimir una proporción $o(1)$ de las visitas sin exigencia sobre la velocidad. No distingue por sí solo las clases que concentran sus visitas.
