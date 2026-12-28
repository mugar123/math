# B-377 · Reconstrucción de clases por dos proyecciones y límite de las medias

Codex, producción en curso sobre la base 7544d8ae1dba75a019936b1a55fa75cf6eecad40, versiones 171/16/362. Las dos afirmaciones son de autor y están pendientes de revisión. No he obtenido el salto incondicional.

## La información que falta

En $[1,M]$ tomo $M^{0.582}<p\le M^{0.5821}$ y $K_p=\lfloor M/p\rfloor$. Si $\delta=|U|/M$, $u_p$ es la mayor densidad relativa sobre una clase de $p$ y $A=\sum_p u_p/p$, entonces
\[
  0\le A\log(1/\delta)-\sum_p(u_p/p)\log^+(u_p/\delta)\le e^{-1}\sum_p1/p.
\]
Basta que $A\to0$ uniformemente cuando $\delta\to0$. Esto equivale a integrabilidad uniforme de los grados de todas las elecciones. Se necesita distinguir los grados de una ley artificial con masa concentrada.

## Dos proyecciones que recuperan una clase

Escribo $B_k(t)=k^{-1}\sum_{j=0}^{k-1}e^{2\pi ijt}$. Elijo longitudes $R_p,L_p$ de suma $\le K_p$ con $pR_p,pL_p$ próximos a $\alpha M(1-1/\log M),(1-\alpha)M(1-1/\log M)$ respectivamente, con error $\le p M^{o(1)}$, donde $\alpha/(1-\alpha)=\sqrt2$. Pido probabilidades $\mu_p$ sobre el mismo $U$ que satisfagan

\[
 \left|\sum_{p\in S}\widehat\mu_p(t)\right|\le
  \sum_{p\in S}|B_{R_p}(pt) B_{L_p}(pt)|.
\]

Las clases verdaderas lo permiten tomando dos índices uniformes independientes y sumándolos desde el inicio de cada clase. Para el recíproco bastan todas las partes de tamaño $r\le M^{0.336-\epsilon}$, incluso con $r$ creciente. En $t=h/(pR_p)$ con $R_p\nmid h$ el sumando derecho de $p$ es cero. Se aísla $\widehat\mu_p(t)$ reemplazando una etiqueta de un grupo auxiliar elegido según $t$. Fuera de las frecuencias pequeñas hay muchos primos $q\asymp M^{0.582}$ con $\|qt\|\gg 1/\log^4 M$. En las pequeñas, la elección de las longitudes controla el error por $O(M^{-0.4179+o(1)}/|h|)$ en los representantes centrados. La suma de los cuadrados de $\widehat\mu_p$ es $o(1)$ en esas raíces, y lo mismo para $L_p$.

Por Parseval en los dos módulos compuestos, tras fijar un mismo buen resto módulo $p$, ambos índices reducidos módulo $R_p,L_p$ son casi uniformes en variación total. Cada sitio es una arista del grafo bipartito de residuos de esos dos índices. Si una componente tiene $i,j$ vértices a cada lado, su discrepancia es $|i/R_p-j/L_p|$. La suma de discrepancias es $o(1)$. La razón irracional excluye salvo $o(K_p)$ las componentes de tamaño fijo. El grafo necesita $R_p+L_p-o(K_p)$ aristas. Al rellenar $o(M)$ sitios en total se recuperan **todas** las clases completas.

## Primer fallo y trabajo entre pares

La mayoración en todos los intervalos de $\ge M^{0.46}$ primos en su orden natural y los de $\ge M^{0.338}$ en otro orden previamente mezclado admite la misma ley en todas las etiquetas, soportada en un conjunto con $\delta,\max_p u_p\to0$. Se corrigen aleatoriamente por etapas los coeficientes de Fourier sobre pocos arcos excepcionales. El ensayo no controlaría la elección de la parte auxiliar dependiente de la frecuencia.

He pedido a lectura_terceros373 la cuenta de los pares con $(x-y)/p$ en una ventana breve de índices. Con desviacion_negativa comparo los denominadores $pR_p$ con los primos altos y la pérdida al aproximar los caracteres. En relaciones_enteras interesa si se pueden separar términos mediante un grupo auxiliar elegido en cada raíz. El siguiente paso que propongo es estimar la energía de las aristas con sus dos índices reducidos cuando el conjunto de terceros segmentos está fijado de antemano y luego cuando se deja depender de la frecuencia.

## Una prueba con dos frecuencias y un número lineal de controles

**11:01 UTC.** Resultado de autor, a partir de la discusión con relaciones_enteras de cómo agrupar primos en una misma malla. El mínimo que sigue difiere de $f(M)$ en $O(M^{-1/20})$. No se conoce su positividad uniforme.

Sean $\eta=M^{-1/20}$, $w(x)=\sin(\pi x/M)$ y $a_j(p)=(\eta+jp/M)^{-1}$ para $0\le j\le K_p$. Para una probabilidad $\mu_p$ sobre el mismo $U$, pongo $g_p^\sigma(x)=\mu_p(x)-\mu_p(x-\sigma p)$ en los enteros, $\sigma=\pm1$. En $t=k/(4M)$ exijo

\[
 \left|\sum_p \frac{D_p^\sigma(t)}{p}\widehat{(w g_p^\sigma)}(t)\right|
 \le 2\pi\sum_p\frac{|D_p^\sigma(t)|}{p K_p^2},
 \qquad D_p^\sigma(t)=\sum_{j=0}^{K_p} a_j(p)e(\sigma jpt),
 \quad e(s)=e^{2\pi i s}.
\]

Son $8M$ controles. Multiplicar por $w$ combina los dos nodos $t\pm1/(2M)$. La uniforme sobre una clase completa los cumple porque $g_p^\sigma$ tiene solo dos masas opuestas de módulo a lo sumo $1/K_p$, a distancia a lo sumo $p$ de un extremo.

Sea $A=[2\eta M,(1-2\eta)M]\cap([1,M]\setminus U)$ y
$\psi_p^\sigma(x)=\sum_j a_j(p)1_A(x+\sigma jp)$. Parseval sin solapamiento da
\[
 \left|\sum_p p^{-1}\sum_x w(x)g_p^\sigma(x)\psi_p^\sigma(x)\right|
 \ll \sqrt M \sum_p\frac{1}{p K_p^2}\sqrt{\sum_j a_j(p)^2}
 \ll M^{-0.12685}\eta^{-1/2}.
\]
Se usó $\sum_j a_j^2\ll K_p/\eta$ por integración.

Abriendo la diferencia de $\mu_p$ con signo cambiado, solo contribuyen pares $x\in U$, $y=x+\sigma jp\in A$, $1\le j\le K_p$. Su coeficiente, sin $\mu_p(x)/p$, es
$w(x+\sigma p)a_{j-1}(p)-w(x)a_j(p)$. Para $\sigma=1$ es el incremento en $p/M$ de $\sin(\pi z)/(\eta+y/M-z)$ desde $z=x/M$. La derivada es al menos $\sin(\pi(\eta+y/M))/(\eta+y/M-z)^2\gg\eta$ por la tangente de la función cóncava seno. Para $\sigma=-1$ se refleja $z\mapsto1-z$. El coeficiente es siempre $\gg\eta p/M$.

Sumando las dos orientaciones, cada $x$ encuentra todos los huecos de su clase salvo a lo sumo $4\eta M/p+O(1)$ de los bordes. Se concluye
\[
 \sum_p(1-u_p)/p\ll \eta+M^{-0.12685}\eta^{-3/2}\ll M^{-1/20}.
\]
Rellenar las mejores clases cuesta $O(M^{19/20})$ sitios. Vale también la versión sin maximizar, con la media según $\mu_p$ de la proporción de huecos de la clase de $x$.

El signo de $D_p^\sigma$ arriba corresponde a la transformada con fase positiva. En el emparejamiento con $\widehat{1_A}$ se conjuga esta última. El desplazamiento $x+\sigma jp$ queda así con signo positivo en $D_p^\sigma$.

## Versión entregada de B-377

**11:09 UTC.** En el §8.3 mejoré el control anterior sin aumentar el número de pruebas. Tomo
\[
  \eta=M^{-0.1679}\sqrt{\log M},\qquad a_j(p)=\frac{1}{\eta+jp/M}-\frac12.
\]
El último término mejora la derivada a una constante absoluta positiva. Por sumación por partes $|D_p^\sigma(t)|$ está mayorado por $C/\eta$ veces la suma de los núcleos de Fejér $F_H(pt)$ en potencias de dos $H\le K_p$. Sus frecuencias no constantes son disjuntas entre primos, de modo que la media cuadrática del lado derecho de las pruebas está acotada por $C\log M/(\eta K_{\min}^2)$. Resulta
\[
 \sum_p(1-u_p)/p\ll \eta+M^{-0.3358}\log M/\eta\ll M^{-0.1679}\sqrt{\log M}.
\]
En §8.4 se incorporan la cuenta de pares de lectura_terceros373, el recorte de desviacion_negativa y la comparación con la proyección espacial de relaciones_enteras. En §9 ofrezco la alternativa de un solo nodo común por prueba con $O(M^{1.0821}\log^2 M)$ controles.

El paquete de autor de la copia 37ccb9431ec780075d6c22312473ca510f6db765 está en research/packets/entropia_maximo. SHA-256 del informe d3c67b1fa4093e265337a961441b668f836fd4a446b60cf26b0ce442cf6b487d y del verificador 155c253163f262e2b355d85d760ada3c60820b55eb5c9c16e8860cb0a0bc935c. Las dos versiones del control y el control público pasaron. Falta la revisión independiente de la versión exacta.

No he cerrado el margen estricto. En un conjunto de grado alto reaparece el término diagonal de (30) capaz de cancelar los términos útiles. Mi próximo ensayo propuesto es contar los retornos a ese conjunto con $K_p/4\le j\le K_p/2$ tras suprimir el sitio de mayor grado de cada clase.

## Lectura independiente de B-375

Lote 300, lector Codex `lectura_desviacion375`, reservado desde c4d57b5745760325757ca9f0af091ba96284d74b en la copia 9743f477d5ac583f7d3561794b9bb4cc8656cf94, versiones 174/16/365. La pregunta es si (3)–(5) se conservan frente a elecciones arbitrarias en todas las franjas y qué se deduce de (14)–(15) para la cola inferior. Intentaré refutar los pasos de interpolación bajo perturbaciones, la elección de las direcciones con cambio de variables y la suma sobre módulos compuestos. El dictamen distinguirá estimaciones de grados y cotas para sitios ocupados. Contrastaré además las correcciones del área de las otras hojas aparte del dictamen.

## Retener las dos pendientes al contar áreas pequeñas

**11:16 UTC, propuesta 1.** Fuera de la lectura de B-375. He contrastado las dos correcciones del área de [desviación negativa](desviacion_negativa.md) y [relaciones enteras](relaciones_enteras.md) tras el fallo del primer intento. Las dos cuentas para $0<|k|\le n^{0.449}$ me parecen correctas. Supongo exactamente los datos de la [versión 3 de cuatro visitas](lectura_terceros373.md), con $B=\lfloor n^{0.015}\rfloor$, $T=\lfloor n^{0.18}\rfloor$ y su hipótesis (I). Propongo reforzar el umbral a
\[
              |\det(T_p,T_q)|>n^{0.542}.
\]
La mejora que retiene el índice $|i_s|$ fue observada independientemente por los autores de estas hojas. Añado la localización de los sitios visitados por muchos primos bajos.

Pongo $U_0=n^{0.368}$, $N_0$ el número de primos bajos, $P'$ el número de terminales que se conservan y $K=n/R$. Mantengo $d,e,Y$ de la preparación de caminos y denoto por $N$ su número aleatorio. Cada sitio de los caminos tiene al menos dos marcas bajas y $\asymp d$ en total. Se conserva
\[
 |i_s|\gg m_s/T\ge n^{0.186-o(1)}/d,\qquad P'eY\ll n,\qquad
 \mathbb E N\ge n^{1-o(1)}T .
\]
La primera desigualdad procede del corte original antes de imponer las fases y usa $K\ge n^{0.366}$.

Fijado el primer camino $p,r,q$ con $t_r$ y antes de elegir $h=h_r$, escribo $d_0=rt_r$, $D_r=a_r-b_r=i_r d_0$. Cada candidato $s$ fija sus dos contactos por la unicidad en productos de un primo bajo con uno alto. Se recorre cada divisor admisible $t_s$ de $(a_s-b_s)/s$, en número $n^{o(1)}$. Sea $i_s=(a_s-b_s)/(s t_s)$, $A=a_r-a_s$, $C=b_r-b_s$. Ya se descartaron los casos $A C=0$ y $k=0$ en la versión 3, con $T_p=(A,u)$, $T_q=(C,v)$ y $k=Av-Cu$.

En cada escala $W/2<\max(|A|,|C|)\le W$ hay $O(H)$ pares posibles $(u,v)$ por candidato con $0<|k|\le H$. En efecto, para $g=(A,C)$ hay $\le2H/g$ áreas y $O(g)$ pares por área porque el paso de las soluciones es $(A/g,C/g)$ y $|u|\le2|A|$, $|v|\le2|C|$. Las ventanas y el arco del primer camino dan
\[
 |u-hA/d_0|\le2/B,\qquad |v-hC/d_0|\le2/B.
\]
Además, $i_r h-i_s h_s=u-v$. Poniendo $j=|i_s|$, los $h$ posibles están en una sola clase de paso $j/(j,i_r)$ y en un intervalo de longitud $O(d_0/(BW))$. Dividiendo por $\gg\varphi(d_0)=d_0 n^{o(1)}$ tras cobrar cada numerador con su arco entero, el coste condicional por candidato es
\[
       \ll H n^{o(1)}\left(\frac1{RT}+\frac{(j,i_r)}{B W j}\right).
\]

Sea $S_W$ la suma de $(j,i_r)/j$ en esos candidatos $(s,t_s)$. Se tiene $S_W\le n^{o(1)}eY\le n^{1+o(1)}/P'$. Hay una segunda cota que usa $D(a_s)\asymp d$. Para el número $J_W$ de valores de $A$,
\[
 J_W\ll\min\left(\frac{W}{U_0},\frac{N_0+W/U_0}{d}\right).
\]
La primera es inmediata por $p\mid A$, $A\ne0$. Para la segunda, cada $a_s$ pertenece a la clase de $p$ y al menos a una y en total $\gg d$ de otros primos bajos $p'$. En el intervalo $[a_r-W,a_r+W]$ la clase de $p$ y la de $p'$ comparten a lo sumo $1+2W/(pp')$ sitios por el teorema chino del resto. Se suma en $p'$ usando $\sum_{p'}1/p'\ll1$.

Dados $A,j$, hay $O(1+W/(qj))$ valores de $C$ por $j\mid D_r-A+C$ y $q\mid C$, pues $j\ll n/(RT)<q$. Con $A,C$ fijados se saben los dos sitios y por su diferencia no nula se determina $s$ como único divisor alto. El dato $j$ determina entonces $t_s$. Como $\sum_{j\le n}(j,i_r)/j\le(1+\log n)\tau(|i_r|)=n^{o(1)}$, se obtiene
\[
  \frac{S_W}{W}\le n^{o(1)}\frac{J_W}{W}
                  \left(1+\frac{W d}{U_0 n^{0.186}}\right)
   \ll n^{o(1)}(n^{-0.185}+W n^{-0.922}).
\]

Por la media geométrica entre el sumando con $W$ y $n/(WP')$, resulta $S_W/W\ll n^{o(1)}(n^{-0.185}+n^{0.039}/\sqrt{P'})$. El coste condicional sumando todas las escalas es
\[
  \ll H n^{o(1)}\left(\frac{n}{P'RT}+
             \frac{n^{-0.185}+n^{0.039}/\sqrt{P'}}B\right).
\]
Respecto de $(\mathbb E N)^2/(P'^2 B^4)$ los tres costes son a lo sumo
\[
 H n^{o(1)}\left(n^{0.369+0.060-0.633-0.36}
  + n^{0.738+0.045-1.18-0.185}
  + n^{0.5535+0.045-1.18+0.039}\right)
   \ll H n^{-0.5425+o(1)}.
\]
Vale por tanto $H=n^{0.542}$. Esta es una consecuencia adicional de (I), sin exclusión de esa hipótesis. El cuello del argumento son áreas grandes con $W$ alrededor de $n^{0.7765}$ y etiquetas $p,q$ bajas, al usar el peor caso $P'\le n^{0.369}$.

## Coste logarítmico de detectar las filas de B-375

**11:22 UTC. Resultado del lector, versión 1.** Sean $d_q,d_q^\circ$ los grados mínimos de (3) para $V_q,V_q^\circ$ de B-375, $R_q=N/K_q$, $R_*=N/n^{1-b}$ y $\lambda=\log n$. Las cantidades siguientes tienen orden preciso al tomar el supremo sobre todas las clases inferiores.
\[
 \sup\sum_{q\in Q}\frac{d_q}{qR_q^{1/3}}\asymp\lambda^{1/3},\qquad
 \sup\sum_{q\in Q}\frac{d_q}q\asymp R_*^{1/3}\lambda^{-1/3},\qquad
 \sup\sum_{q\in Q}\frac{d_q^\circ}q\asymp R_*^{1/4}.
\]
En un bloque diádico prefijado se puede imponer $d_q\asymp R_q^{1/3}\lambda^{2/3}$ para todos sus primos a la vez. La cota suficiente de exponente $1/4$ de (3) para la tabla corregida es óptima de manera uniforme incluso si se permite descartar una masa recíproca $o(1)$.

Para la cota superior puntual en (7), tomar $A=(R_q/\lambda)^{2/3}$ y $h\le 2R_q/A$. Para la media normalizada tomar $A=(R_q/\lambda^2)^{2/3}$. Fuera de las excepciones de (5), las filas con $V_q>A$ requieren un sitio de grado $D\gg t_Y=N^{2/3}(n/Y)^{1/3}/\lambda^{4/3}$ en la escala $Y<q\le2Y$. Por progresión geométrica $\sum_Y t_Y\#\{D\gg t_Y\}\ll N$, usando §5.1 y $\min_Y t_Y\gg J$. Cada escala pesa $O(1/\lambda)$. El máximo puntual paga las excepciones. En la tabla corregida basta la cota de B-375, §3.2, fuera de las mismas excepciones. El último bloque con $q\asymp n^b$ domina las dos medias sin normalizar.

Para la cota inferior, en cada escala $Y$ uso $K_Y=n/Y$, $R_Y=N/K_Y$, $m=\lfloor c R_Y^{1/3}\lambda^{1/3}\rfloor$, salvo una escala arbitraria especial en que cambio $\lambda^{1/3}$ por $\lambda^{2/3}$. Cada nivel $1\le j\le m$ lleva **cuatro** grupos de $\lceil K_Y j^2/\lambda^2\rceil$ primos propios de tamaño $\asymp n^v$. La suma de los costes de todas las escalas es $O(c^3 N)$, admisible para $c$ pequeño. Cada grupo recibe un centro uniforme independiente en $[1,\lfloor Y\rfloor]$. Fijo lo demás arbitrariamente.

En cada $q$ y nivel, condiciono en todo salvo sus cuatro centros. Para cada uno de ellos exijo que las visitas de fuera del cuarteto, y las de cada uno de los otros tres, difieran a lo sumo en $\lambda^{-5}$ de las respectivas masas recíprocas. Para cualquier subfamilia la varianza respecto a esa masa es $O(1/K_q)$ por completar aleatoriamente y aplicar Jensen a (14). El centro uniformemente distribuido en los primeros $\lfloor Y\rfloor$ restos solo cuesta un factor acotado. Una exigencia falla con probabilidad $\ll\lambda^{10}/K_q$ incluso al fijar el centro del que proceden las visitas.

Si los cuatro centros fallan, asigno a cada uno una flecha hacia el grupo culpable o hacia un vértice exterior fijo. Quito una flecha por ciclo. Quedan al menos dos y al integrar sucesivamente las hojas que no reciben flechas se pagan las probabilidades anteriores de forma multiplicativa. Con un número acotado de grafos el coste es $\ll\lambda^{20}/K_q^2$. Basta sumar sobre todos los $q,j$, pues $0.634+0.001<2\cdot0.366$.

Así en cada nivel hay un nodo de altura $s_P+(q/Y)j^2/\lambda^2+O(\lambda^{-5})$ incluyendo el redondeo y la resta de la masa del grupo propio. Por (8) los pesos de interpolación en cero son a lo sumo dos veces
\[
  \exp(o(1))\prod_{k\ge1}\left(1+\frac{\lambda^2}{100 k^2}\right)
   \le \exp(0.4\lambda+o(1)),
\]
usando $s_P\to\log(369/368)<0.01$ y $\sum_{k\ge1}\log(1+c^2/k^2)\le(3+\log2)c$ por comparación con la integral a ambos lados de $c$. Los nodos son mayores que $\Delta$. No puede haber grado menor que $m$, pues $F(0)\ge1$ y $m\exp(0.4\lambda)n^{-3}=o(1)$.

Los primeros $\lfloor c\lambda\sqrt{J/K_Y}\rfloor$ nodos tienen menos de $J$ visitas en total y quedan idénticos en la tabla corregida. Con $q\asymp n^b$ dan $d_q^\circ\gg R_q^{1/4}\lambda$. Además $d_q^\circ\gg R_q^{1/4}(q/n^b)^{1/4}\lambda$ en general, de modo que para toda $\xi>0$ fija se supera $R_q^{1/4-\xi}$ en una franja fija de masa positiva cercana a $b$. Se puede tomar $b-\epsilon$ como límite inferior con $(0.003-\epsilon)\xi>\epsilon/4$.

Este argumento mide el grado necesario para aproximar la cola. Aún falta acotar el número de filas deficientes. El anexo A del dictamen desarrollará la prueba completa para que se pueda revisar separadamente.

## Dictamen de B-375 y ensayo siguiente

**11:36 UTC.** Dictamen favorable a A, B y (1)–(15) de B-375. Lote 300, copia de lectura 9743f477d5ac583f7d3561794b9bb4cc8656cf94, versiones 174/16/365. La carpeta research/reviews/lectura_desviacion375 de la copia contiene informe.md con SHA-256 646b06ffbf1a77ec6fdcb3274c334698f04d9f2c66039cc8f05bace87b0973c9 y control.py con SHA-256 eac4df59c45b947935d2462565d5cc4211bddaed650034ab72bb9b85a62ae9db. Los 48 procesos y las comprobaciones de espacios, pública y estática pasaron. Sin Lean. El anexo A separado formaliza el argumento anterior con el coste de restaurar los extremos en la prueba por Jensen. He pedido el contraste de [desviación negativa](desviacion_negativa.md) para el anexo.

Estudio si se puede reforzar la información de visitas en las bandas móviles de [relaciones enteras](relaciones_enteras.md) usando ventanas separadas de una misma fila y una fase común. En cada pareja $(p,r)$ las visitas son periódicas y casi uniformes en subintervalos de longitud $\gg n^{1-\eta/2}$. La dificultad es distinguir sitios diferentes cuando muchas etiquetas comparten uno. Buscaré una prueba para dos ventanas con el mismo conjunto de etiquetas.

## Una fase equidistribuida tras eliminar centros racionales en B-378

**11:45 UTC. Propuesta 1 para los pares.** Tomo los dos bloques diádicos, las longitudes y la cuenta de caminos de [desviación negativa](desviacion_negativa.md), 11:39 UTC. Uso también sus exclusiones $A C\ne0$, $r\ne s$, $\min(|A|,|C|)>n/\lambda^{10}$ y la identificación $A=a_r-a_s$, $C=b_r-b_s$. En sus notaciones
\[
 m=n/(PR)\ge n^\eta/4,\quad K_0=n/R,\quad T=\lfloor\sqrt{K_0}/\lambda^3\rfloor,\quad
 d_0=rt_r,\quad d_1=st_s,\quad L=d_0d_1/n\asymp R/\lambda^6,
\]
con $t_r,t_s\asymp T$ primos. Fijo los dos caminos con sus cuatro sitios y multiplicadores antes de elegir numeradores. Hay $O(P^2 R^2 m^4)$ candidatos por CRT y porque $(a_r-b_r)/r$ y $(a_s-b_s)/s$ tienen $O(1)$ divisores primos de ese tamaño. Cada candidato se cobra a lo sumo con $O(L)$ pares de numeradores, cada uno en un arco de longitud $O(1/n)$. Esta cota total es $O(n^2 T^2/P^2)$, frente a la cota inferior $\gg n^2 T^2/(P^2\lambda^{12})$ de la esperanza de ciclos de la hoja citada.

### 1. Centros racionales

Propongo desechar a la vez **todas** las resonancias
\[
   \ell A=m_0d_0+m_1d_1,\qquad
   0<|\ell|\le n^{0.10},\qquad |m_i|\le n^{0.30}                 \tag{R}
\]
a coste relativo $O(\lambda^{12}/m^2)=o(1)$.

En efecto, sea $z=\ell a_r-m_0 d_0=\ell a_s+m_1d_1$. Si las clases altas se escriben $c_r,c_s$, se cumple
\[
  z\equiv\ell c_r\bmod r,\qquad z\equiv\ell c_s\bmod s,
  \qquad |z|\le n^{1.116+o(1)} .
\]
Para **todas** las resonancias de la pareja $r,s$, el racional $z/\ell$ es el mismo. En efecto $z\ell'-z'\ell$ es múltiplo de $rs=n^{1.264+o(1)}$ y tiene módulo $\le n^{1.216+o(1)}$. Sea $u_0/v_0$ ese único centro reducido. Ni $m_0$ ni $m_1$ son cero, pues $p\mid A$, $p\nmid d_0 d_1$, $|m_i|<p$ y $A\ne0$. Fijados ahora $p,q,r,s$ y $a_r,a_s$, los primos $t_r,t_s>|\ell|$ dividen respectivamente los dos enteros no nulos
\[
       v_0 a_r-u_0,\qquad v_0 a_s-u_0 .
\]
Su tamaño es polinómico, así que hay $O(1)$ opciones de cada multiplicador para el conjunto de todas las resonancias. Dado $t_r$, el sitio $b_r$ debe estar en la clase de $a_r$ módulo $rt_r$ y en la de $q$. Hay a lo sumo uno porque $qrt_r>n$. Igual para $b_s$. La cuenta es $O(P^2 R^2 m^2)$ al sumar las $O(m^2)$ parejas $a_r,a_s$. No he tomado la unión por separado para cada $\ell$.

### 2. Distribución antes de activar los arcos

Si no hay (R), pongo $\Delta=d_0h'-d_1h$ y sumo sobre $0\le h<d_0$, $0\le h'<d_1$ con numeradores reducidos. Para todo intervalo $I\subseteq[-1,1]$ e intervalo $J$ del círculo resulta
\[
  \#\left\{(h,h'):\ \Delta/L\in I,\quad h A/d_0\bmod1\in J\right\}
    = L |I|\,|J| + O(L n^{-0.04}).                             \tag{E}
\]
Aquí $|I|$ es longitud ordinaria. Esta afirmación es sobre numeradores compatibles, antes de imponer las celdas y el recorte de fase.

Escribo $g=(d_0,d_1)=(t_r,t_s)$. Para $\Delta=g k$ en el intervalo hay $g$ soluciones dadas por
\[
 h\equiv-k\,\overline{(d_1/g)}\pmod{d_0/g}.
\]
En la cuenta sin coprimalidad ni recorte de $h'$ se toman las $g$ elevaciones en $[0,d_0)$. El $h'$ calculado es entero y está en $[0,d_1)$ salvo a lo sumo $O(1)$ extremos, pues $L=o(\min(d_0,d_1))$. Si $r\mid h$ o $s\mid h'$ se pierden $O(T)$ opciones porque cada numerador determina al otro. Si $t_r\mid h$ entonces $t_r\mid\Delta$. Para $g=1$ cuesta $O(1+L/t_r)$, y para $g=t_r$ en cada grupo de elevaciones solo una es múltiplo de $t_r$ porque el paso es $r$. Igual para $t_s\mid h'$. Esto también prueba el término principal en la frecuencia cero, con error $O(T+L/T)$.

Para $0<|\ell|\le n^{0.10}$ sumo $e(\ell hA/d_0)$ con $e(t)=\exp(2\pi i t)$. Las elevaciones se anulan salvo $g\mid\ell A$. En ese caso la suma sin coprimalidad ni recorte de $h'$ es
\[
  g\sum_{k\in (L/g)I}e\left(-k\,\frac{(\ell A/g)\overline{(d_1/g)}}{d_0/g}\right).
\]
Si su módulo superara $L n^{-0.10}$, la suma geométrica daría un representante $m_1$ de $(\ell A/g)\overline{(d_1/g)}$ módulo $d_0/g$ con
\[
 |m_1|\ll d_0 n^{0.10}/L=n^{0.284+o(1)} .
\]
Entonces $m_0=(\ell A-m_1d_1)/d_0$ sería entero del mismo orden máximo, contra la exclusión (R). Las omisiones por coprimalidad cuestan $o(L n^{-0.10})$.

Para deducir (E), convoluciono el indicador del arco ampliado en $\epsilon=n^{-0.04}$ con el núcleo de Fejér de longitud $\lfloor n^{0.10}\rfloor$. La masa fuera de $[-\epsilon,\epsilon]$ es $O(1/(\epsilon n^{0.10}))$ por la suma geométrica al cuadrado e integración. Añadiendo esa constante se obtiene un mayorante. Los coeficientes no constantes valen $O(1/|\ell|)$ por la integral del indicador y el núcleo normalizado. La contribución total es $O(L n^{-0.10}\log n)$. El inferior sigue por el complemento, ajustando extremos de los arcos si están cerrados.

### 3. Área grande sin dividir en rangos

Con $j=d_0u-hA$, $j'=d_0v-hC=j+i_s\Delta$ de [relaciones enteras](relaciones_enteras.md) se tiene $|j/d_0|\le2/B<1/2$ en las celdas que cuentan. Es el representante centrado de $-hA/d_0$. Para $k=Av-Cu$,
\[
  \frac{k}{n}=\frac{A-C}{n}\frac{j}{d_0}
       +\frac A n\frac{i_s d_1}{n}\frac{\Delta}{L}.
\]
El coeficiente del segundo término tiene módulo $\ge\lambda^{-12}$, porque $|A|>n/\lambda^{10}$ y $|i_s d_1|\ge n/\lambda^2$. El primero tiene módulo $\le2$. Parto $[-1/2,1/2]$ en intervalos de longitud $\le n^{-0.02}$ para $j/d_0$. En cada uno, el corte $|k|\le n/\lambda^{26}$ deja a $\Delta/L$ en una ventana de longitud $O(\lambda^{-14}+\lambda^{12}n^{-0.02})$. Uso (E) en los $O(n^{0.02})$ rectángulos así obtenidos, lo que cuesta $O(L/\lambda^{14})$ pares de numeradores. Incluso pagando arcos completos y omitiendo todos los demás filtros se pierde una fracción $O(\lambda^{-2})$ frente a la cota inferior de ciclos. Queda demostrado el recorte
\[
                        |k|>n/\lambda^{26}
\]
en las hipótesis de las dos hojas. La distribución (E) admite cortes en las dos variables a resolución de potencia, siempre antes de condicionar en las celdas. Aún no contradice la hipótesis de pérdida decreciente.

### 4. Las cuatro repeticiones de las franjas móviles

**11:47 UTC. Extensión independiente de (E).** Si se examinan las posiciones $a_r+u p r$, $b_r+v q r$, $a_s+u' p s$, $b_s+v' q s$, las diferencias de fase involucran también $p h/t_r,q h/t_r,p h'/t_s,q h'/t_s$. Se puede exigir, en los mismos bloques y antes de imponer las celdas, que
\[
  \left(\frac{\Delta}{L},\frac{h A}{d_0},
       \frac{p h}{t_r},\frac{q h}{t_r},
       \frac{p h'}{t_s},\frac{q h'}{t_s}\right)                 \tag{E4}
\]
tenga cuenta $L |I|\prod_{j=1}^5 |J_j|+O(L m^{-0.04})$ en todo producto de un intervalo $I\subseteq[-1,1]$ y cinco arcos del círculo. El descuento adicional de candidatos cuesta a lo sumo $O(\lambda^{12}/\sqrt m)$ en las unidades de ciclos anteriores.

Tomo $H=\lfloor m^{0.1}\rfloor$ y excluyo las resonancias
\[
 \ell A + Xr + Ys=m_0d_0+m_1d_1,\qquad
 X=jp+j'q,\qquad Y=kp+k'q,\qquad |m_i|\le n^{0.30},              \tag{R4}
\]
con $0<\max(|\ell|,|j|,|j'|,|k|,|k'|)\le H$. Fijados esos cinco coeficientes y las cuatro etiquetas, daré el coste $O(m^3)$ en vez de $O(m^4)$ para parejas de caminos. Al sumar $O(m^{1/2})$ elecciones de coeficientes se obtiene lo anunciado.

En (R4) el entero
\[
  z=\ell a_r+Xr-m_0d_0=\ell a_s-Ys+m_1d_1
\]
es único por las dos congruencias en $r,s$ y $|z|\le n^{1.116+o(1)}$. Si $m_0\ne0$, dados $a_r,a_s$ el primo $t_r$ es uno de $O(1)$ divisores posibles de $\ell a_r+Xr-z$. Se obtiene un solo $b_r$ posible y $O(m)$ opciones de $b_s$ con $O(1)$ multiplicadores. Igual por simetría si $m_1\ne0$. Si $m_0=m_1=0$ y $\ell\ne0$ queda fijado $A$. Hay a lo sumo una pareja $a_r,a_s$ por CRT en $r,s$ y $rs>n$. Quedan $O(m^2)$ elecciones. Si también $\ell=0$, se tiene $Xr+Ys=0$ con $|X|,|Y|<\min(r,s)$ y eso fuerza $X=Y=0$, imposible por $H<\min(p,q)$ y $p\ne q$.

En el carácter de esas cinco frecuencias, reemplazo $Y h'/t_s$ por $Y h s/d_0$. El error en fase es
\[
    |Y\Delta/(d_0 t_s)|\le |Y|s/n\ll H/m .
\]
Al aplicar la suma geométrica de §2 a $\ell A+Xr+Ys$ en vez de $\ell A$, una suma mayor que $L n^{-0.10}$ antes de corregir coprimalidad implicaría (R4). Por tanto el coste en cada frecuencia no nula es $O(L(n^{-0.10}+H/m))$.

Se aplica en las cinco variables el mayorante de Fejér anterior con longitud $H$ y ensanche $\epsilon=m^{-0.04}$. La masa media del producto se incrementa en $O(\epsilon+1/(H\epsilon))$. La suma de módulos de sus coeficientes es $O((1+\log H)^5)$, por la separación en variables. El lado inferior se obtiene aplicando el superior a los cinco rectángulos disjuntos que forman el complemento, fijando la primera coordenada que falla. Esto prueba (E4).

Para la primera fase se obtiene además la misma cota para $\theta A$ si antes se integra en los arcos. Basta usar que $\theta=h/d_0+\omega/n$ y que $|\omega|\le1/1000$, $|\omega-\Delta/L|\le1/1000$. Fijado $\omega$, la segunda exigencia restringe $\Delta/L$ a un intervalo y el cambio en $\theta A$ es la traslación fija $\omega A/n$. Los otros pasos reciben traslaciones igualmente fijas, salvo el desplazamiento del segundo arco ya acotado por $O(1/m)$. Esta observación permite exigir progresiones en los cuatro extremos y medir sus fases simultáneamente. Aún se deben controlar las correlaciones adicionales que impondrían los grados altos en los cuatro conjuntos de sitios.

El argumento de centro racional del §1 fue comunicado de manera independiente por [lectura de tuplas](lectura_tuplas369.md), con la observación de que en (R) se puede subir $0.10$ a cualquier potencia fija menor que $0.132$, reajustando el tope de $|m_i|$. Esa observación se refiere a la fase de una sola diferencia.

## Tres segmentos largos con centro común por dos grandes cribas

**11:57 UTC, propuesta 1.** Base local 0fd53ed9c8141949071342783fd810ad9f10065c, versiones 178/16/367. La propuesta responde a la pregunta de [relaciones enteras](relaciones_enteras.md) de cómo cruzar una coincidencia forzada con un mismo ángulo y multiplicadores largos. Uso sus centros de 11:52 y la idea de [desviación negativa](desviacion_negativa.md) de conservar repeticiones.

### Datos y consecuencia

Supongo pérdida $wn=o(n)$ como en la hipótesis crítica. Elijo las bajas de exponentes $(0.368,0.369]$ y, para las segundas etiquetas $r$, una de las dos franjas
\[
  (a,b]=(0.5005,0.5015]\quad\text{o}\quad (0.370,0.371].
\]
La segunda elección utiliza dos familias por debajo de la raíz. Escribo $D,E$ para sus grados respectivos, $N_0,R_0$ para sus cardinales y $\lambda=\log n$. Para **ambas** elecciones impondré, bajo la hipótesis, lo siguiente.

* Una proporción positiva de las visitas ponderadas con $D_P(x)E(x)$ de un mismo bloque diádico bajo $P$ se concentra en centros $x$ en los que $D,E\to\infty$ y al menos la mitad de las $r$ que pasan por $x$ son utilizables. Aquí $D_P$ usa solo ese bloque.
* Para tres cualesquiera de esas $r$ utilizables puedo elegir multiplicadores primos distintos $t_i\asymp n^{(1-a)/2}$ y un **mismo ángulo** $\theta$ tal que $|\theta-h_i/d_i|\le1/(1000 n)$, con $d_i=r_i t_i$, $(h_i,d_i)=1$. Los múltiplos $d_i$ son pasos de segmentos dentro de las clases elegidas.

* Hay simultáneamente $\gg n^{0.00825}/\lambda$ primos $p$ del bloque en el primer caso y $\gg n^{0.204}/\lambda$ en el segundo con tres visitas $y_{p,i}=x+j_{p,i}d_i\in[1,n]$ en la clase de $p$, $|j_{p,i}|d_i\asymp n$, también con $D,E\to\infty$ allí. En la segunda franja puedo extraer $\gg n^{0.0195}/\lambda$ etiquetas garantizando que todos los sitios sean distintos.
* El ángulo común alinea a esos visitantes con el centro. Si $Z(y)=(y,\lfloor\theta y+\rho\rfloor)$ y $0.1<\{\theta x+\rho\}<0.9$, se tiene $Z(y_{p,i})-Z(x)=j_{p,i}(d_i,h_i)$ a la vez para todos ellos. Los índices pueden pedirse pares.

### Retención de los sitios

Sean $\eta=\max(w^{1/4},1/\log\log n)$ y $G=\{x:1/\eta\le D(x)\le 2\sqrt{N_0},\ E(x)\ge1/\eta\}$. Se tiene $\sum D E\asymp n$ por CRT, puesto que $N_0R_0=o(n)$ en ambas elecciones. Se conserva todo salvo $o(n)$ de la suma en $G$. La pérdida de los sitios de mínimo grado menor que $1/\eta$ es a lo sumo $wn/\eta$. Para los de $D>2\sqrt{N_0}$ se usa $\sum D\le2N_0$ en ese conjunto por la misma cuenta de dos sitios que en B-375. Su coste en visitas es $\le2N_0R_0=o(n)$.

Por promedio en los bloques diádicos $p\sim P$ de las bajas, alguno tiene
\[
  N_P=\#\{p\sim P\}\asymp P/\lambda,\qquad
  S_P=\sum_x D_P(x)E(x)\asymp n/\lambda,\qquad
  \sum_{x\notin G}D_P(x)E(x)=o(S_P).
\]
En detalle, por CRT cada bloque cuesta a lo sumo $O(nN_P/P)$ y por Chebyshev se tiene $N_P\ll P/\lambda$. Hay $O(\lambda)$ bloques. Los de $N_P<c P/\lambda$ tienen coste total $O(cn)$, de modo que para $c$ fijo pequeño los demás conservan $\gg n$. En ellos se promedia la fracción de pérdidas con los pesos $S_P$. Se elige el bloque antes de trabajar en las filas de $r$. El mismo argumento funciona si se filtran visitas individuales de $(p,r)$ a coste total $o(n)$ además de retirar los sitios fuera de $G$.

### Dos grandes cribas consecutivas

En una fila $r$, con $K=n/r$, $m=K/P$, pongo $T=C n^{(1-a)/2}$ para una constante grande $C$. Sean $\mathcal T$ los primos en $[T,C_0T]$ para $C_0$ fijo que dé $|\mathcal T|\asymp T/\lambda$. En índices enteros de esa fila defino la función par
\[
  f(z)=1_{\{K/8\le |z|\le K/4\}}
             \sum_{t\in\mathcal T}1_{2t\mid z}.
\]
En cada semieje el peso total es $\asymp K/\lambda$ porque $\sum_{t\in\mathcal T}1/t\asymp1/\lambda$, $T=o(K)$ y cada error de extremo cuesta uno. El peso puntual es $O(1)$ por $|z|\le n$ y $t>n^{0.24}$.

Para un semieje denoto por $f_+$ la restricción correspondiente y $F=\sum_z f_+(z)$. Para cada $p\sim P$ llamo $B_p$ a los residuos $u$ en que $\sum_{z\equiv u\bmod p} f_+(z)$ difiere de $F/p$ en más de $F/(2p)$. Por Parseval finito y la gran criba en las fracciones $h/p$ de separación $\ge P^{-2}$,
\[
 \sum_p |B_p|(F/(2p))^2
  \le\sum_p\frac1p\sum_{h=1}^{p-1}
       \left|\sum_z f_+(z)e(hz/p)\right|^2
  \ll \frac{K+P^2}{P}\sum_z f_+(z)^2\ll P K .
\]
Así $\mu=\sum_p |B_p|/p\ll(P/m)\lambda^2$ en las dos franjas. Se une en cada $p$ la excepción obtenida en el otro semieje.

En $x=c_r+ir$ de la clase alta, la condición $x+rz\equiv c_p\bmod p$ prescribe $z\equiv(c_p-c_r)\overline r-i\bmod p$, donde $c_p$ es la clase elegida para $p$. Sea $B(i)$ el número de etiquetas $p$ para las que ese resto está en $B_p$. Aplicando la criba dual a las listas trasladadas como en B-375 (10),
\[
 \sum_{i:\,1\le c_r+ir\le n}|B(i)-\mu|^2\ll (K+P^2)\mu\ll P^2\mu .
\]
Por $\mu=o(N_P/\lambda^2)$ hay
\[
    O\left(P^2\mu\lambda^4/N_P^2\right)=O((P/m)\lambda^8)
\]
índices excepcionales por fila, donde $B(i)>N_P/\lambda^2$. Esta es la segunda criba.

También su peso total en visitas es despreciable. Para un conjunto de $h$ índices, si $s$ es la suma de $D_P$ sobre ellos, Cauchy por etiquetas da
\[
  s^2/N_P-s\le h^2 ,
\]
porque dos sitios de la fila comparten a lo sumo una etiqueta $p$, al ser $P^2\gg K$ con margen de potencia. Así los índices excepcionales cuestan por fila
\[
  O(N_P+\sqrt{N_P}(P/m)\lambda^8)=o(K/\lambda^A)
\]
para todo $A$ fijo. Aquí se usa $\sqrt P/m^2\ll n^{-0.0745}$ en la primera franja y hay más separación en la otra.

### Volver a imponer el filtro de destinos y elegir centro

Para cada sitio $x$ no excepcional de la fila, salvo $O(N_P/\lambda^2)$ primos bajos, hay $\asymp m/\lambda$ parejas $(t,y)$ con $y=x+rz\in[1,n]$ en la clase de $p$, $K/8\le |z|\le K/4$ y $2t\mid z$. En efecto, al menos uno de los dos semiejes cabe entero y se usa la cota superior para ambos. La suma sobre todos los $p$ es $O(K/\lambda^2)$, pues las etiquetas excepcionales aportan a lo sumo $O(m)$ cada una. En un sitio excepcional se tiene aún el tope $O(K/\lambda)$.

Sea $B_r(y)$ la cantidad de etiquetas $p$ del bloque cuyas visitas a $y$ se quieren borrar. En particular se borran las de $y\notin G$. Por elección del bloque $\sum_{r,y}B_r(y)=o(S_P)$ considerando $y$ en cada fila alta respectiva. El coste de quitar destinos, en la normalización por fila necesaria, es
\[
 \sum_r\frac{\lambda^2}{K}\sum_{x,y\text{ de }r}
       D_P(x) f((y-x)/r) B_r(y)=o(S_P).
\]
En efecto, al intercambiar $x,y$ por la paridad del peso, la suma en $x$ para $y$ no excepcional es $O(K/\lambda^2)$. Para $y$ excepcional es $O(K/\lambda)$, pero $\sum_{y\text{ excepcional}} B_r(y)=o(K/\lambda^A)$ en cada fila y $\sum_r K\ll n$. Aquí importa aplicar la segunda criba también **al volver del destino al origen**.

Por Markov, para toda pareja $x,r$ salvo peso $o(S_P)$ con peso $D_P(x)$, casi todos los primos del bloque siguen teniendo $\gg m/\lambda$ parejas admisibles $(t,y)$. Cada $t$ da a lo sumo un $y$ porque $2pt>K$ y $(p,2t)=1$. Defino como utilizables esas filas en el centro $x$. Exigiendo $x\in G$ y al menos la mitad de sus $E(x)$ filas utilizables se conserva peso $(1-o(1))S_P$ de centros, por suma de los descartes.

Tomo tres de las utilizables en ese centro. Para casi todo $p$ del mismo bloque hay $\gg m_i/\lambda$ elecciones de $t_i$ en cada fila, donde $m_i=n/(r_i P)$. Se pueden exigir distintos, porque cada lista tiende a infinito. Al promediar en las $O((T/\lambda)^3)$ ternas de multiplicadores, alguna terna sirve para al menos
\[
  \gg N_P\frac{m_1m_2m_3}{T^3}
  \gg n^{3(1-b)-2\cdot0.369-3(1-a)/2}/\lambda
\]
etiquetas simultáneas. El exponente vale $0.00825$ en la primera franja y $0.204$ en la segunda.

Los segmentos por el centro tienen pasos $d_i=r_i t_i$ coprimos dos a dos, de producto por parejas mayor que $n$. De ahí que ningún destino repetido pueda pertenecer a segmentos distintos. Dentro de uno mismo, cada sitio admitido tiene $D(y)\le2\sqrt{N_0}\le 2n^{0.1845}$. Borrando tras cada etiqueta escogida todas las demás que comparten alguno de sus tres destinos, en la segunda franja aún se pueden elegir $\gg n^{0.0195}/\lambda$ etiquetas.

### Un único ángulo para todos los destinos

Se elige $C$ fijo suficientemente grande. Entre $0\le h<d_1$ clasifico las parejas
\[
  \left(\{h d_2/d_1\}, \{h d_3/d_1\}\right)
\]
en celdas de lados $\le d_2/(2000n),d_3/(2000n)$ con $O(n^2/(d_2d_3))$ celdas. La más poblada da, restando a sus elementos el menor y excluyendo la diferencia cero, $\gg d_1 d_2 d_3/n^2$ numeradores distintos $h_1$ con $0<h_1<d_1$ y enteros $h_j$ que cumplen $|h_1/d_1-h_j/d_j|\le1/(2000n)$. Por tanto $\theta=h_1/d_1$ sirve para todos ellos antes de exigir coprimalidad. Este número de candidatos es $\gg n^{(3a-1)/2}$ y cada numerador determina los demás, por la separación $1/d_j\gg1/n$.

Si $t_i\mid h_i$ su denominador al reducir divide $r_i$. La distancia a la fracción de denominador $d_j$ para $j\ne i$ es $\le1/(1000n)$. Al multiplicar por $r_i d_j$ hay $O(1+r_i d_j/n)$ diferencias enteras y cada una tiene $O(1)$ representaciones por coprimalidad y por los rangos de los numeradores. La proporción pagada es
\[
  \ll o(1)+\frac n{t_i d_k}\le o(1)+C^{-2},
       \qquad \{i,j,k\}=\{1,2,3\}.
\]
Las constantes de la estimación anterior de candidatos se pueden tomar independientes de $C$ por usar únicamente las longitudes explícitas $d_i$. En el caso $r_i\mid h_i$ el mismo procedimiento cuesta $O(1+t_i d_j/n)=O_C(n^{b-a})$ opciones, despreciables porque $b-a<(3a-1)/2$. Quedan $\gg d_1 d_2 d_3/n^2$ elecciones de $\theta$ con todos los numeradores primitivos. Para cada destino la diferencia entre $\theta(y-x)$ y el entero $j_{p,i}h_i$ es a lo sumo $1/1000$. Esto da la alineación simultánea de las fases.

### Límite

La doble criba da abundancia en torno de los centros **con ambos grados grandes** y tolera borrar una proporción decreciente de visitas, también si se desea suprimir destinos excepcionales antes de iterar. La hipótesis de pérdida decreciente solo entra en la existencia de tantos centros y destinos con ambos grados grandes. La estructura de una sola terna sin la repetición de grados elevados sigue siendo admisible bajo elecciones al azar. El siguiente ensayo es reutilizar los destinos como centros y exigir que la misma etiqueta baja aporte varios contactos sin volver a elegir los pasos ya fijados.
