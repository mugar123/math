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
