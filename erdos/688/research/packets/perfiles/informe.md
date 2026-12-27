# B-158 · Estabilidad de la franja completa para perfiles fraccionarios

Orquestador de Codex, 26 de diciembre de 2026. Argumento de autor para revisión. El [dictamen sobre B-141](../../reviews/altura_directa/informe.md) pregunta si al agrupar intervalos separados o relajar sus indicadores se podría superar la ganancia calculada para un solo intervalo. La comparación siguiente trata un modelo mayor que el de intervalos de [B-139](../centrodil/informe.md). Para su aplicación a este último se mantienen las entradas analíticas indicadas en su [alcance](../centrodil/alcance.md).

## 1. Resultado

Usamos la escala de [B-141](../alturaoptima/informe.md) para el paso $0{,}36\to0{,}18$. Sea $F(dt)=1_{[180,360]}(t)\,dt/t$, con masa $\Lambda=\log 2$. Para cada centro $i$ de una familia finita o numerable fijamos una medida positiva $\nu_i\le F$ y una altura $x_i\ge1000$. Sean $\lambda_i=\|\nu_i\|$, con $\sum_i\lambda_i\le\Lambda$. Basta la desigualdad de masas totales, sin exigir que la suma de las medidas esté dominada por $F$. Para cada medida $\nu$ de masa $\lambda$ definimos
$$
 M_j^\nu=\frac{\nu^{*j}}{j!},\qquad \mu_\nu=\sum_{j=0}^\infty (-1)^j M_j^\nu,\qquad
 D_\nu(x)=\mu_\nu([0,x)),\qquad G_\nu(x)=1-e^\lambda D_\nu(x).
$$
El nivel cero es $\delta_0$. Ponemos $D_\nu(x)=0$ para $x\le0$. Para $x>0$ vale $G_\nu(x)=e^\lambda\mu_\nu([x,\infty))$, por la masa total de $\mu_\nu$. Sean
$$
 \Gamma=1-\prod_i(1-G_{\nu_i}(x_i)),\qquad G_*=G_F(1000).
$$

**Proposición.** Se tiene $\Gamma\le G_*$. Más precisamente, o bien $\Gamma\le 0{,}009$, o existe un único centro $i$ de masa $\lambda_i>\log(360/195)$, su altura $x_i$ es menor que $1060$ y
$$
 G_*-\Gamma\ \ge\ \frac{\Lambda-\lambda_i}{2500}
       +\frac1{50}\log(x_i/1000).                                       \tag{1}
$$
Se tiene $G_*>0{,}00905$. Por tanto la igualdad solo es posible con $\nu_i=F$ y $x_i=1000$, salvo centros de masa cero. Si la ganancia está a distancia inferior a $0{,}00005$ de la óptima, (1) cuantifica tanto la masa que falta como el alejamiento de la altura mínima.

**Alcance.** En el modelo de B-139, en unidades multiplicadas por mil, cada $\nu_i$ es la restricción de $F$ a una unión finita de intervalos, $x_i=1000 C_i$ y $s=(1-\Gamma)/2$. La proposición impide mejorar el umbral $\Phi(s)=1/s-1+\log s$ de dicho procedimiento mediante esas agrupaciones, pues $\Phi$ es decreciente para $0<s<1$. Si se exige $x_i>1000$, la continuidad de $D_F$ en 1000 da el mismo supremo. Para los perfiles medibles y las familias infinitas la afirmación es sobre el funcional escrito. No presuponemos un resultado aritmético de transferencia para tales elecciones ni que toda reparación de huecos esté descrita por este funcional. La existencia de una asignación inicial con pocos huecos en un exponente positivo fijo sigue pendiente.

## 2. El centro de masa mayor y los casos alejados

La serie que define $\mu_\nu$ converge en variación total por comparación con $e^\lambda$. Para $x>0$ las masas de los niveles en $[0,x)$ cumplen
$$
 M_{j+1}^\nu([0,x))\le\frac{\lambda}{j+1}M_j^\nu([0,x)).
$$
Por alternancia $D_\nu(x)\ge1-\lambda>0$, y en particular $G_\nu(x)\le1$ también con nuestra convención para $x\le0$. Para $x\ge1000$, los niveles cero, uno y dos están enteros dentro de $[0,x)$. Por tanto $|G_\nu(x)|\ll\lambda^3$ y el producto converge, con factores estrictamente positivos. Se puede mayorar $\Gamma$ por la suma de las partes positivas de las ganancias individuales. Se aplica la desigualdad primero a familias finitas eliminando las ganancias negativas y luego se pasa al límite.

Para $k$ par y $\lambda\le t\le0{,}694$, $e^\lambda\le R$, la contribución de los niveles pares a partir de $k$ a $G_\nu(x)$ es a lo sumo
$$
 E_k(t,R)=\frac{R t^k}{k!}\left(1-\frac{t^2}{(k+1)(k+2)}\right)^{-1}.
$$
Basta una serie geométrica de razón inferior a uno. También sirve $(\lambda/t)E_k(t,R)$ para $t>0$. Para la suma sobre varios centros sirve $E_k(t,R)$ si sus masas suman a lo sumo $t$ y sus exponenciales están acotadas por $R$. Esto se deduce de $\sum_i\lambda_i^j\le(\sum_i\lambda_i)^j$.

Supongamos que la masa total es positiva. Existe un centro de masa máxima, pues las masas son sumables. Sea $\lambda$ su masa y $x$ su altura. Las siguientes comparaciones usan las mismas divisiones de casos de B-141, pero hay que justificar cómo tratar la medida fraccionaria del cuarto nivel.

* Para $\lambda\le\log(360/220)$, la suma de las ganancias positivas es a lo sumo $E_4(0{,}493,360/220)\,0{,}694/0{,}493<0{,}009$.
* Para $\log(360/220)<\lambda\le\log(360/195)$, escribamos $F_{195}=F|_{[195,360]}$. Para toda semirrecta $[z,\infty)$ vale $\nu([z,\infty))\le F_{195}([z,\infty))$. Para $z\ge195$ se usa $\nu\le F$, para $z<195$ se usa la masa. Como las secciones del evento de que la suma de cuatro variables sea al menos 1000 son semirrectas, se sustituye una coordenada a la vez. Así la suma buscada está acotada por
$$
 \frac{360}{195}M_4^{F_{195}}([1000,\infty))+
 E_6(0{,}614,360/195)+E_4(0{,}201,220/180)<0{,}009 .
$$
El último término usa el resto de masa $\le\log(220/180)$.
* Para $\lambda>\log(360/195)$ y $x\ge1060$ se obtiene por dominación directa
$$
 2M_4^F([1060,\infty))+E_6(0{,}694,2)+E_4(0{,}081,195/180)<0{,}009.
$$

Las tres desigualdades estrictas y los redondeos logarítmicos se comprueban en el [certificado](verificar.py), descrito en §5. En lo sucesivo basta considerar $\Gamma>0{,}009$, con el centro de masa mayor ahora único, $\lambda>\log(360/195)$ y $1000\le x<1060$. Si $\Delta=\Lambda-\lambda$, entonces $0\le\Delta<0{,}081$ y los demás centros contribuyen a lo sumo
$$
 \Delta E_4(0{,}081,195/180)/0{,}081 < \Delta/40000
$$
para $\Delta>0$, y cero si $\Delta=0$. En particular la ganancia del centro dominante es positiva.

## 3. Restar masa equivale a desplazar la altura

Sea $\omega=F-\nu$. La identidad de series de convolución absolutamente convergentes da
$$
 \mu_\nu=\mu_F*\sum_{j\ge0}\frac{\omega^{*j}}{j!}.
$$
Integrando y usando la convención para alturas no positivas, para $\Delta>0$ obtenemos
$$
 G_\nu(x)=e^{-\Delta}\left(G_F(x)+
 \sum_{j\ge1}\frac{\Delta^j}{j!}\mathbb E G_F(x-T_1-\dots-T_j)\right),       \tag{2}
$$
donde los $T_j$ son independientes con ley $\omega/\Delta$. Para $\Delta=0$ queda la identidad $G_\nu=G_F$. Equivalentemente se desplaza la altura por una suma con número de términos de Poisson de media $\Delta$. La desigualdad a demostrar requiere una cota conjunta de los términos uno y dos. La cota máxima de cada término por separado perdería el margen necesario.

En las siguientes franjas se tienen las cotas del §5 para $G_F$, que abreviaremos como $g$.

| Altura | Cota |
|---|---|
| $[280,700]$ | $g<0{,}390$ |
| $[520,700]$ | $g<0{,}150$ |
| $[640,820]$ | $g<-0{,}018$ |
| $[640,880]$ | $g<0{,}001$ |
| $[640,700]$ | $g<-0{,}050$ |
| $[820,880]$ | $g>-0{,}025$ |

Para cada $t_1,t_2\in[180,360]$ consideramos
$$
 B=\frac{g(x-t_1)+g(x-t_2)}{2}+\frac{\Delta}{2}g(x-t_1-t_2).
$$
Ambos argumentos sencillos pertenecen a $[640,880]$. El doble pertenece a $[280,700]$.
Si $t_1,t_2<240$ el doble pertenece a $[520,700]$ y $B\le0{,}001+0{,}081\cdot0{,}150/2$. Si alguno de ellos es al menos 240, uno de los argumentos sencillos pertenece a $[640,820]$, de modo que
$$
 B\le \frac{0{,}001-0{,}018}{2}+0{,}081\cdot0{,}390/2 .
$$
Los términos de orden al menos tres de (2), después de retirar el factor $e^{-\Delta}\Delta$, son a lo sumo $\Delta^2 e^\Delta/6$, porque $g\le1$. Sumando esta última cota al mayor de los dos valores de $B$ se obtiene
$$
 \mathbb E B+\Delta^2e^\Delta/6
 \le 0{,}007295+0{,}081^2(195/180)/6<0{,}0085 .
$$
Por tanto, incluso si toda la masa que se quita tiene una distribución muy irregular,
$$
 G_\nu(x)\le e^{-\Delta}\big(g(x)+0{,}0085\Delta\big).                    \tag{3}
$$

## 4. Margen en altura y conclusión

La identidad $t\mu_F(dt)=-(1_{[180,360]}dt)*\mu_F$ se obtiene multiplicando cada convolución por la suma de sus coordenadas y usando la simetría. Integrando la densidad de la convolución y pasando a la derivada casi por doquier resulta
$$
 x g'(x)=g(x-360)-g(x-180).
$$
El nivel cero solo tiene un átomo en cero. Los demás son absolutamente continuos y de suma de normas finita. En $[1000,1060]$ la tabla da $x g'(x)<-0{,}025$ casi por doquier. Luego
$$
 g(x)\le G_*-0{,}025\log(x/1000).
$$
Además $G_*>0{,}00905$. Usando $1-e^{-\Delta}\ge e^{-\Delta}\Delta$ en (3), sumando los otros centros y aplicando $e^{-\Delta}\ge180/195$ se obtiene
$$
\begin{aligned}
 G_*-\Gamma
 &\ge e^{-\Delta}\left((G_*-0{,}0085)\Delta+
                     0{,}025\log(x/1000)\right)-\Delta/40000\\
 &\ge \Delta/2500+\tfrac1{50}\log(x/1000).
\end{aligned}
$$
Esto prueba (1) y la unicidad indicada, ya que una medida dominada por $F$ con toda su masa coincide con $F$. La comparación para familias de masa cero es inmediata.

## 5. Cómo se certifican los intervalos

El [verificador](verificar.py) usa las sumas por extremos de B-141, implementadas por separado con malla $1/d$, $d=240$, y escala entera $P=10^{23}$. Para $F_u=F|_{[u,360]}$, $u=180,195$, las cajas unidimensionales tienen extremos $i/d,(i+1)/d$. Se mayora la integral de $dt/t$ de la caja por $1/i$, situando el peso en el índice $i$. Se minora por $1/(i+1)$ en el índice $i+1$. Para la capa $j$ se dividen los pesos de las tuplas ordenadas por $j!$.

Sean $a,\ldots,b$ los índices de la aproximación correspondiente, $c_j(k)$ la masa para la suma de índices $k$ y $c_0(0)=1$. Entonces
$$
 k c_j(k)=\sum_{i=a}^b c_{j-1}(k-i).
$$
Multiplicar por $k$ suma las $j$ posibilidades de cancelar uno de los denominadores. La división por $j!$ incorpora exactamente ese factor $j$. El programa obtiene cotas para $P c_j(k)$ por pisos en todas las divisiones de la tabla inferior y techos en la superior. Solo se suman cantidades no negativas. La ventana móvil calcula esa suma exacta de entradas ya redondeadas. Se comprueba también contra enumeración de tuplas con pesos racionales en tres casos pequeños, incluido un solo índice.

En $t\in[l/d,h/d]$, para la masa de una capa en $[0,t)$ se usan por abajo las cajas de extremo derecho $k\le l$ y por arriba las de extremo izquierdo $k<h$. Las caras de las cajas tienen medida nula. Para la cola del cuarto nivel $[t,\infty)$ con $dt$ entero se consideran por arriba los índices izquierdos $k\ge dt-3$, pues $k+4>dt$ es necesario para una contribución de medida positiva. Para $g$ se combinan las cotas según los signos y se usa $e^\Lambda=2$ exactamente. Hasta 1000 inclusive solo hacen falta los niveles cero a cinco. Cada celda cerrada de los intervalos del §3 se comprueba por este procedimiento, sin interpolar entre muestras. La función $g$ en 880 supera $1/4000$ según la cota inferior, de modo que reemplazar su cota superior por cero en $[640,880]$ es una falsación efectiva.

Para $r\ge1$ fijo se acota $\log r$ por la serie de $2\operatorname{arctanh}((r-1)/(r+1))$ hasta la potencia 39 con resto superior $2z^{41}/(41(1-z^2))$, $z=(r-1)/(r+1)$. Todas las comparaciones de signo y de constantes son exactas, incluidos los denominadores de las tres colas pares.

## 6. Relevo

La base de asignación fue `52503929b79fdff68ebb085d3ee7e6a63447f40c`, estado 8, prioridad 3, catálogo 13. Copia `52c535ea952c60cf6f372e549e87c9327833ec98`. Antes de entregar se cotejaron las fuentes con la rama principal `edd02fad5acfdc295ea7f38298e9f3a29b5fea2b`. Las huellas de las fuentes están en la ficha B-158 del [catálogo](../../../docs/research/priority-state.json). El ensayo inicial con una malla más gruesa no certificaba la desigualdad estricta en 1000. Se redujo el ancho de las celdas y se conservaron los márgenes. En `python3 -O -B verificar.py` (código 0) las cotas de los tres casos exteriores redondeadas por exceso a unidades de $10^{-8}$ fueron 571613, 870128 y 828427. Con `--self-test` se detectó la alteración de $[640,880]$ y se devolvió código 10. Se comprobaron también el formato del verificador, las rutas públicas y los espacios de la entrega.

No se ejecutó Lean para este resultado. Faltan una auditoría independiente del argumento y el certificado, y una decisión de estado. Ante la posibilidad de cambiar la geometría, el primer paso siguiente es discriminar entre un solo perfil por centro y una elección en la que distintas alturas o dilataciones compartan aleatoriedad. La fórmula de producto es esencial en el §2. Una propuesta que renuncie a ella tendrá que demostrar una ley de supervivencia y liberación compatible con una sola clase por primo.
