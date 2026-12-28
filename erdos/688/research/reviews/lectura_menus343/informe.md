# B-343 · Revisión de clases compartidas, menús y borrados

Dictamen de `lectura_menus343`, Codex, agente distinto de `patrones_cubos` y de `cierre_cubos343`. Lote 241, rama `r20/lectura_menus343`, 28 de diciembre de 2026 UTC. Base de la reserva `597afb4a427e08c9074152b6bedba84b69ef7c1b`, copia `9f85575f8720bd3a06f3f1f853bbe0f8c945d0af` y versiones 143/15/302. Clave `cadcdb6fb68893267f0dcab3adbb1673ef033c054b81c9d89dc9c2e3efe9ccdc`.

## Pregunta inicial y plan de falsación

Para $M=N^3$, $N=2^j$ y los primos $N^2<p\le M$ se quiere excluir una unión de densidad menor que $1/7$ con margen fijo al tomar una clase entera por primo. Reviso si los §§1–8 del [informe](../../packets/patrones_cubos/informe.md) excluyen ese fenómeno en los dominios anunciados y qué se sigue para el #688. Empiezo por intentar romper la comparación de perfiles en ambos sentidos, la criba después de escogerlos y la validez simultánea tras retirar sitios arbitrarios con límite de incidencias. También examino si la elección posterior, los extremos reales o una hipótesis de independencia implícita invalidan alguna otra conclusión. El criterio de parada para cada afirmación es reconstruir la prueba con las constantes y cuantificadores dados, o identificar la primera implicación falsa y conservar el alcance válido.

## Dictamen y fuentes

**Favorable como prueba escrita a los §§1–8, incluidas (35) y (36), en sus dominios.** Reconstruí las pruebas completas y no encontré un fallo que impida las conclusiones. Distingo tres precisiones de alcance.

* En (7), (14), (17) y §7.1 se elige una opción por **cada** primo del dominio correspondiente. La libertad para omitir de §4.1 sí se conserva en (8), usando la masa realmente elegida. En (21) y (27) también se admiten omisiones. Con selección vacía (14) sería falsa.
* En §6 se reproducen tamaños de clases individuales. Si se piden tamaños que sean realizables **simultáneamente** por opciones distintas de un mismo primo, hay que ajustar algunos en una unidad, como detallo abajo. El modelo sigue siendo un modelo de conjuntos.
* En §8.4 se elige un centro por primo dentro de las ofertas. En §§5 y 7.1 se elige un solo centro de cada lista para todo su grupo. Los menús son aleatorios, el suceso favorable es simultáneo para las decisiones posteriores y la ley de los grados es la de un sitio uniforme una vez tomada la decisión. No se restringen las clases libres del enunciado por el hecho de que los sistemas típicos den una unión grande.

Cotejé los dos ficheros revisados con la incorporación `7bb60e8fb1090bee8faca02d37e520d9f879e902` y con el relevo de producción. El único fichero añadido al paquete desde ese punto fue el recibo de comprobación. Leí íntegramente el informe y el verificador de autor de B-343. Estas son sus huellas SHA-256 en `research/packets/patrones_cubos/`

~~~text
4d60bfb75e7b79745148c75e7cd3a23f0258cb7c2ccea9715c677e0667608165  informe.md
1bcfb2692108e235ede19bb6c2410b056d0647e3c1978cf7bf05123b6275003e  verificar.py
~~~

Verifiqué también las once huellas de las líneas 710–720 del informe. Leí el estado, el obstáculo, las instrucciones, la ficha, las reservas y los relevos pertinentes. En los antecedentes la lectura fue dirigida, con las demostraciones utilizadas de [B-336 §§1 y 5](../../packets/umbral_filas/informe.md), la criba, las listas, las palabras y la ley de [B-163 §§1–5](../../packets/poisson_altos/informe.md) y el recuento de patrones de [B-330 §6.3](../../packets/vecinos_fijos/informe.md). Para [B-324](../../packets/descuento_general/informe.md) se usan sus definiciones y presupuestos de §§2, 7 y 8, incluido §8.4, sin invocar sus teoremas de descuento. Para [B-333 §8.3](../../packets/rectas_digitos/informe.md), [B-338](../../packets/filas_periodicas/alcance.md) y [B-339](../../packets/union_escalas/alcance.md) basta contrastar los dominios. No he revisado de nuevo resultados de otras investigaciones que no intervienen en esta prueba.

En lo que sigue la numeración entre paréntesis corresponde al informe de B-343. Escribo $s=\log(3/2)$, $H=\log M$, $E$ para media sobre los enteros de $I=[1,M]$ y $\mathbb E$ para esperanza del sorteo correspondiente.

## 1. Traslado a las filas del #688

El producto de primos de $(m,2m]$ divide el binomial central. Sumando la cota logarítmica sobre bloques diádicos sale $\theta(x)\ll x$, y separando en $\sqrt x$ sale $\pi(x)\ll x/\log x$. En el logaritmo del factorial, el error de sustituir cada primer suelo por $x/p$ es $O(\theta(x))$ y las potencias siguientes cuestan a lo sumo $x\sum_{d\ge2}\log d/(d(d-1))$. Así $\sum_{p\le x}\log p/p=\log x+O(1)$. Por Abel, los dos extremos y la integral del error contra $1/(x\log^2 x)$ cuestan $O_a(1/H)$ para $M^a\le x\le M$, $a>0$ fijo. Esto da la medida $dt/t$ aun para extremos móviles. Para el producto de los complementos se añade $O(\sum_{q>M^a}q^{-2})=o(1/H)$ en el logaritmo.

El último cubo diádico $M$ hasta $m/\log m$ satisface $m/(8\log m)<M\le m/\log m$. En cada bloque completo faltan, respecto al problema en $M$, a lo sumo los primos de $(M^{2/3},m^{2/3}]$, que cuestan en fracción $\log(\log m/\log M)+O(1/\log M)+\pi(M)/M=o(1)$. Se completa, se aplica el mínimo y se resta ese coste. El bloque sobrante cuesta $M/m=o(1)$. La desigualdad inversa del límite inferior se tiene por subsucesión.

En el orden decreciente para $n^{9/25}<p\le n$, cada sitio se cobra desde la segunda incidencia, una vez en cada fila posterior. Para $t=\log_n p\le7/16$, con primer sitio $r\in[1,p]$, la longitud exacta es $m=1+\lfloor(n-r)/p\rfloor$. Si $q>p$, el resto $b_q$ induce el índice $1+(b_q-r)p^{-1}\pmod q$. Solo se necesitan los $q$ de $(m^{2/3},m]$. Como $m\gg n^{9/16}$ y $p<m$, el producto de complementos para los primos que faltan, los de esa franja hasta $p$ **inclusive**, es
$$
   \min\{1,\,2(1-t)/(3t)\}+o(1)
$$
uniformemente. Se usa $\log_n m=1-t+o(1)$, también en la frontera $t=2/5$. En la fila de $p$ la eventual clase auxiliar del propio $p$ se sortea sobre índices. En el control, para $n=130$, $p=7$ y $r=5,6,7$, se tiene $p^5<n^2$ pero $m^2=18^2<7^3$. Incluso en el primer tramo puede hacer falta completar.

Si se dispone de la hipótesis **universal** de B-336, la fracción libre previa multiplicada por aquel producto es a lo sumo $6/7+o(1)$, por la media de todas las completaciones. La fracción cobrada es por tanto al menos $1/7-o(1)$ hasta $2/5$ y $1-9t/(7(1-t))-o(1)$ después. La función que da esta cota inferior, antes del error uniforme, es continua en la unión de los dos tramos. Los pesos $m/n$ difieren de $1/p$ en $O(1/n)$ por fila. Sumando e integrando se obtiene la minoración
$$
    W/n \ge w-o(1),\qquad
    w=\tfrac17\log(10/9)+\log(35/32)+\tfrac97\log(15/16).
$$
Añadir primos conserva la minoración y la capacidad total en $c=0.35999$ es $(-\log c+o(1))n$. Compruebo $1+\log c+w>0.0000065366$. Por monotonía, quedarían huecos en todo corte superior y el supremo sería a lo sumo $c$ para $n$ grande, sin exigir que se alcance. Los menús típicos de §§4–8 no dan la hipótesis para los índices inducidos en cada fila ni para las completaciones auxiliares. La implicación de B-336 y B-341 conserva su antecedente abierto.

## 2. Pruebas deterministas de §§2 y 3

**Tres centros.** Fuera de su centro un grupo tiene a lo sumo una incidencia por sitio, por $pq>M$. Para intervalos y paridades, cada fila cuesta $O(1)$ de error, también quitando su centro, pues el paso es impar. La estimación con el grupo de masa máxima $m$ y con el complemento da ambos lados de (2), incluidos los conjuntos que dependen de los centros. Para dos centros consecutivos $A_i,A_j$ a distancia $\le M/2$, el dominio común de $x\mapsto 2x-A_i,2x-A_j$ tiene tamaño $\lambda M$ con $\lambda\ge1/4-O(1/M)$. Sus imágenes son intervalos recortados por una paridad. Si $x$ pertenece a los dos $V$, las imágenes respectivas vuelven a los suyos. Las dos pertenencias cruzadas exigirían que $2x-A_i-A_j$ fuese no nulo, tuviese módulo menor que $M$ y dos divisores primos distintos de la franja. Aquí importa que los grupos sean disjuntos en etiquetas. En $M=512$ con centros 80 y 293 el cruce 147 se debe a 67 y 73. Las imágenes son 214 y 1, y las dos diferencias cruzadas valen $-79$. Dar el 79 a **ambos** grupos permitiría los dos destinos.

Las dos inyecciones se cuentan por separado, aunque las imágenes se solapen. Si $d=|U|/M$, el lado izquierdo de (3) dividido por $M$ es al menos $\lambda(s_i+s_j-m)-(d-m)-o(1)$ y el derecho a lo sumo $\lambda(2m-s_i-s_j)+2(d-m)+o(1)$. Luego $3(d-m)\ge\lambda(2s-5m)-o(1)$. Para $m\ge2s/5$ basta (2). En el resto $3d\ge s/2+7m/4-o(1)$, que con $m\ge s/3-o(1)$ da $d\ge13s/36-o(1)$.

**Una o dos formas.** Se exige $\max_{x\in I}|A+Bx|\le M^{h+o(1)}$, con $A,B$ enteros, $B\ne0$ y $h\ge1$ fijo. El posible cero cuesta $\pi(M)$ incidencias a lo sumo. Para $\ell\le K_p=M/p<p$, $\ell\nmid B$, la condición adicional da un único resto módulo $p\ell$ y por ello $K_p/\ell$ aciertos con error absoluto a lo sumo dos incluso tras eliminar el cero. Si $p\mid B$ la hipótesis de que la clase anule la forma obliga a $p\mid A$ y el argumento aún sirve. El control incluye $A+Bx=402(x-22)$ y una clase de 67 que no pasa por 22. Incluir los divisores pequeños de $B$ como si fuesen invertibles rompe el redondeo.

La suma de los errores ponderados es $O(K_p/H)$. Al excluir divisores de $B$ se pierde a lo sumo
$$
   \frac{K_p}{H}\left(O(\log H)+\frac{\log|B|}{H}\right)=o(K_p)
$$
separando en $H$ y usando $(M-1)|B|\le2M^{h+o(1)}$. La suma principal de (5) es $K_p\log K_p/H$ con error uniforme incluso para $1\le K_p<2$. En un sitio no nulo de grado $r$, los primos que componen cada $R_i$ son distintos de **todos** los $r$ grandes. El producto de esos primos pequeños y los $r$ grandes divide la forma, de donde $\sum_i(h_M-R_i)/t_i\ge(\sum t_i)(\sum1/t_i)\ge r^2$. No hay que multiplicar entre sí las partes pequeñas de filas diferentes. El máximo entero de $(2T+1)r-r^2$ es $T(T+1)$ y la expresión vale cero en $r=0$. Al sumar (6), los términos $R_i/t_i$ dan $1/2-s+o(1)$ por (5) y $\int_{2/3}^1 dt/t^2=1/2$. Se obtiene $d\ge(2Ts-(h-1)/2)/(T(T+1))-o(1)$ para cada entero $T\ge1$. Para $T=2$ el umbral $1+8s-12/7$ supera $2.52943$.

Con dos formas de altura a lo sumo $M^{19/12}$ se trabaja dentro de cada grupo. Ningún $t_p>11/12$ comparte sitio no nulo en su grupo, ya que el otro exponente es estrictamente mayor que $2/3$. Para los demás se toma $T=1$ en el mismo cálculo. La suma de los descuentos es $(7/24)(3/2-12/11)+o(1)=21/176+o(1)$. La mitad de la suma restante es mayor que $0.14307-o(1)$, suficiente sin equilibrio entre los grupos.

## 3. Potencial, condicionamiento y retirada en §4

Uso $W$ en el sentido local de §4, suma de los excesos **internos a las ofertas**. Los grupos finitos pueden solaparse en primos. Las omisiones tienen coste elegido cero. Se pueden saltar las bandas vacías.

**(8)–(9).** Para cubrir también (8a), sea $E_f G=E(fG)$ con $0\le f\le1$. Con los productos y masas del informe y $m_i=E_f(H_i F_{-i})$, la diferencia $R_i=a_iP_i^*-m_i$ es la suma de las discrepancias con signo más $E_f((D_i-H_i)F_{-i})$. Por ello $-\Delta_{f,i}\le R_i\le W_i+\Delta_{f,i}$. Las identidades
$$
     v_i'=1-a_i v_i,\qquad v_i'm_i=a_iP-R_i,\qquad
     v_i'P_i^*=P-v_i R_i
$$
salen de $P=P_i^*-v_i m_i$, sin dividir por $a_i$. La ecuación $P'+BP=\sum_i R_i$ da $P(u)\ge(Ef)e^{-Bu}-\Delta_f$ por el núcleo exponencial de módulo a lo sumo uno.

Sea $H_i'$ el recorte de las ofertas elegidas. El integrando $\sum_i v_i'H_i'F_{-i}$ se anula fuera de su unión y está dominado por $-\partial_u F$. Su integral por sitio está entre cero y uno. Al reemplazar $H_i'$ por la suma elegida se pierde como máximo $W_i$, pues $x\mapsto(x-1)_+$ crece. Al aproximar la media ponderada de la suma por $c_i P_i^*$ se pierde a lo sumo $\Delta_{f,i}$ antes de integrar. Resulta
$$
 E_f1_U \ge C\int_0^1P\,du-\int_0^1\sum_i c_i v_i R_i\,du-W-\Delta_f.
$$
Basta $\int_0^1 v_i\le1/2$ y $v_i\le1$ para recuperar exactamente los coeficientes $1+c_*/2$ y $1+C+c_*$ de (8). Con pesos uno, en un sitio de la unión elegida se dejaron de cobrar $r-r'$ grupos activos. Cada uno contribuye al menos $\int_0^1 e^{-a_*}(1-u)^{r-1}du=e^{-a_*}/r$. Esto justifica el sumando de (8b).

**(10)–(14).** Para $S(t)=\sum_{x\le M} f(x)e^{2\pi ixt}$, por ortogonalidad se tiene
$$
 \frac{M}{p^3}\sum_z |T_{p,z}f-E f|^2
       =\frac{1}{Mp^2}\sum_{\ell=1}^{p-1}|S(\ell/p)|^2.
$$
La media de $|S|^2$ en un arco más la integral allí de $2|S'||S|$ mayora el valor en el centro. Los arcos de longitud $1/(4P^2)$ para $P<p\le2P$ tienen interiores disjuntos. Parseval y $\|S'\|_2\le2\pi M\|S\|_2$ dan un coste $(4P^2+4\pi M)\sum f^2$. Esto prueba (12) por suma sobre $O(H)$ bloques.

Los grupos se fijan antes del sorteo y cada primo pertenece a lo sumo a $L$ de ellos. El dato de un grupo determina sus clases y pesos. Dado todo salvo ese dato, la probabilidad de cada resto de $p$ debe ser a lo sumo $\beta M/p^2$. Tras aplicar Cauchy con $1/p$ y usar $\alpha_{ip}\le1$, cada cuadrado se condiciona en los demás **grupos completos**, de modo que $F_{-i}$ está fijada. Es aquí donde la cota condicional (10) permite sumar en todos los residuos. En (13), ya sin la clase sorteada como índice, se puede escribir $F_{-i}=F+(F_{-i}-F)$ para cada realización. La primera parte cuesta $O(LH)$ por multiplicidad de cada primo y la segunda $O(H)\sum_i E|F_{-i}-F|^2=O(LH)$ por $0\le F_{-i}-F\le H_i\le1$ y $\sum_i ED_i\le L\sum_p(1/p+1/M)$. Cauchy al integrar da (11). Sustituir a priori la prueba por una función dependiente del grupo consultado dejaría sin justificar la condición.

Con $L$ ofertas de peso $1/k$ por etiqueta y una elegida siempre, se restringe primero a $p\le M^b$, $2/3<b<1$. Quedan $C=\log(3b/2)/k+o(1)$ y $B=LC$. El $W$ recortado no aumenta. Si $W=o_{\mathbb P}(1)$ y $\beta\log M\to0$ en cada tal recorte, (8) da (14) al pasar primero al límite y después $b\uparrow1$. Para $(L,k)=(6,1)$ la cota es $665/4374$ y para $(3,2)$ se usa $(2/3)^3<(4/7)^2$. Con $b=14/15$, $(1-(5/7)^6)/6>1/7$. Hay margen constante para Markov sobre (11) con $\beta\le2M^{-1/15}$ si $W$ se domina por un error determinista que tiende a cero.

La condición de tamaño $o(M/p)$ de los grupos de §4.3 paga $W$ sumando las parejas posibles, por $pq>M$ y multiplicidad fija. Para formas de altura estrictamente menor que $M^2$ fuera del cero no caben tres primos en el mismo sitio. La condición probabilística (10) se exige aparte, por ejemplo desplazando el centro de cada grupo por un entero uniforme independiente y asegurando la altura final. En el contraensayo de §4.4 con grupos unitarios por el mismo centro uniforme, $F_{-p}=1$ sobre la fila de $p$ salvo el centro, mientras que $EF_{-p}=1-u\log(3b/2)+o(1)$ en el recorte. Al sumar e integrar queda $\Delta\to\log^2(3b/2)/2$. Tener buenas marginales no garantiza (11).

**(15)–(16).** Con las ofertas fijadas se retiene cada índice en $S$ con probabilidad $\tau$ independientemente. Condicionado a $i\in S$, el aumento medio de la prueba al retirar $S$ en vez de solo $i$ es
$$
 \prod_{j\ne i}(1-b_j+\tau b_j)-\prod_{j\ne i}(1-b_j),\qquad b_j=v_jH_j.
$$
Es $\mathbb E(\tau^Z1_{Z>0})\le\tau$ con $Z$ suma de indicadores auxiliares independientes de medias $b_j$. Se puede multiplicar por una máscara fija acotada entre cero y uno. El error integrado total es así a lo sumo $\tau^2\sum_i(ED_i+a_i)\le A\tau^2$, $A=3L$, lo cual prueba (16). Si $\Delta\ge\delta$ y $0<\delta\le A$, tomando $\tau=\delta/(2A)$ resulta $\mathbb E_S\Lambda_S\ge2h$, $h=\delta^2/(8A)$. Como $0\le\Lambda_S\le A$, se tiene $\Pr_S(\Lambda_S\ge h)\ge h/A$.

Para un $S$ fijo se condiciona en su complemento. Cada $Y_i$ usa solo ese complemento y el dato de $i$. Dado todo salvo $i$, Cauchy y (10) dan el mayorante $b_i^*$ del informe para su esperanza. **Cada mayorante depende solo del complemento de $S$.** Por ello, al integrar sucesivamente los factores $e^{\lambda Y_i/w}$, todos los demás y los mayorantes anteriores son medibles en los datos permitidos. La cuerda da el coste exponencial $(e^\lambda-1)\sum b_i^*/w$. Con $A$ cualquier cota superior para $\sum_i\sum_{p\in P_i}(2/p+1/M)$, por (12) y Cauchy
$$
     \sum_{i\in S} b_i^*\ll\sqrt{A L\beta H}.
$$
Para $L$ fijo, $\beta\le M^{-\kappa}$ y $\lambda=\kappa H/4$ el error del numerador es $o(1)$ frente a $\lambda h$. Al promediar en $S$ basta pagar $A/h$, absorbible por $w\le A$. Se obtiene $\Pr(\Delta\ge\delta)\le M^{-c/w}$ con $c=c(L,\delta,\kappa)>0$, también con máscara fija o en $u=0$. El procedimiento conserva el coste de todas las máscaras si se eligen después, que se paga en §7.

## 4. Periodos y listas, §§5 y 7

**Progresiones.** Reconstruí las estimaciones de [B-163 §2](../../packets/poisson_altos/informe.md) con las constantes de B-343. Si en $h\ge2$ índices consecutivos $m$ valores de $r+d\ell$ son primos mayores que $\sqrt h$ y $(r,d)=1$, para todo $q\le\sqrt h$ libre de cuadrados coprimo con $d$ se resta un índice raíz módulo $q$. Las diferencias son coprimas con $q$. La suma exponencial en las fracciones reducidas de denominador $q$ da entonces $m\mu(q)$ por factorización china, incluido $q=1$. Por Cauchy la suma de cuadrados aporta $m^2/\varphi(q)$ como mínimo. La separación $1/h$ limita el total a $(1+4\pi)hm$ como en (12), con índices trasladados a $[1,h]$. Agrupar los recíprocos de $l\le\sqrt h$ coprimos con $d$ por su radical, y después separar la parte soportada en los primos de $d$ de un entero cualquiera, da
$$
 \sum_{q\ \mathrm{admisibles}}\frac1{\varphi(q)}
 \ge\sum_{l\le\sqrt h,\ (l,d)=1}\frac1l
 \ge \frac{\varphi(d)}d \log\sqrt h .
$$
Queda $m\le2(1+4\pi)d h/(\varphi(d)\log h)$. Esta prueba admite índices añadidos en los extremos y solo cuenta los primos mayores que $\sqrt h$.

**Seis repartos.** Las seis potencias de bases coprimas de §5 son de orden $R=M^{1/4}$, de producto de orden $M^{3/2}$. Para ellas $d/\varphi(d)\le2$. En un bloque diádico desde $P\ge M^{2/3}$ se toman $h\asymp P/R$, $\log h\gg H$. Las clases no invertibles no aportan primos de la franja. Esto da $O(P/(RH))$ etiquetas por grupo en ese bloque y $w\ll1/R$ al sumar. En cada grupo la colisión interna solo puede estar en su centro, con $W\le6\pi(M)/M$. El sorteo uniforme en conjuntos previamente fijados de tamaño $\ge M^{29/30}$ da probabilidad $\le2M^{1/30}/p$ por resto, es decir $\beta\le2M^{-1/30}\le M^{-1/31}$ eventualmente en $p\le M^{14/15}$. Por el margen de §4.3 y (15) la fracción excepcional es $\le M^{-c_0R}$. Para las listas por grupo hay a lo sumo $M^{C_0\eta R}$ vectores de índices. Cada vector de índices da centros con ley producto y basta $\eta<c_0/(2C_0)$. Aun las coincidencias entre centros de grupos distintos cuestan $O(R^2 M^{2\eta-29/30})=o(1)$ si $\eta<1/100$.

**$L$ fijo.** Para $L\ge2$ fijo, se hacen $L$ repartos en cada una de $L$ bandas. Los periodos son las primeras potencias de las $L$ bases primas desde $P_j$ y se sortean independientemente $\lfloor M^\eta\rfloor$ centros uniformes por grupo con reposición. En (18) cada franja central tiene masa $s/(2L)+o(1)$. Hay margen fijo en exponentes tanto respecto al extremo inferior $P_j$ como respecto a $M$, de modo que se pueden tomar $\beta\le 2M^{-\gamma}$ y $w\ll_L1/P_j$ por la misma criba. Los grupos con menos de $M^{\gamma/2}$ etiquetas cuestan $O_L(P_j M^{\gamma/2}/(P_j M^\gamma))$. Con los datos anteriores fijos hay $\le(LM^\eta)^{\pi(P_j)}=\exp(O_L(P_j))$ decisiones previas y $M^{O_L(\eta P_j)}$ vectores actuales. Las decisiones previas fijan la máscara de los sitios libres y para cada vector actual se usa (15), de coste $\le M^{-cP_j}$. La independencia entre bandas permite esta fijación. Tomando $\delta$ pequeña según el margen en (19) y luego $\eta$ suficientemente pequeña, el coste conjunto sigue siendo $\le M^{-c_L M^{2/3}}$. No se enumera el reparto por primo de la banda actual. Por (8a) cada paso multiplica la fracción libre a lo sumo por $1-(1-\sqrt{2/3})/L$ más un error $O_L(\delta)+o(1)$. La fracción ganada al final supera $1/7$, ya que $1-\sqrt{2/3}>1/6$ y $e^x>1+x$ para $x>0$.

**$L$ creciente.** Para $2\le L=o(H/\log H)$ se usa un solo centro uniforme independiente por grupo. Fijado $2/3<b<1$, con $L=o(k)$ y $k=o(H/\log H)$, los periodos de (20) tienen mínimo común múltiplo por parejas al menos $P_j^2/L>M$. Ahora basta contar todos los enteros posibles de la progresión. La masa por grupo se acota por $(1+\log(M^{t_j}/P_j))/P_j\ll H/(kP_j)$. La masa de banda es $O(1/k)$ por Abel, $B=O(L/k)$, $W\le L\pi(M^b)/M$, y se puede tomar $A$ absoluto. Con $\delta=\epsilon/k$, $h\asymp_\epsilon k^{-2}$ y $\lambda=(1-b)H/4$, el error $(e^\lambda-1)\sqrt{A L\beta H}$ es $o(k^{-2})$ por $\beta\le2M^{b-1}$. La parte negativa del exponente es de tamaño al menos una constante por $P_j/k$. Absorbe $A/h$ y da (23), sin usar uniformidad implícita de (15). El logaritmo del número de elecciones previas y sucesos de su grado es $O(P_j\log(2L)/H)=o(P_j/k)$. También se puede pagar el número de bandas. La elección final puede mirar el futuro porque el control incluye todas las elecciones previas.

Para el incremento $V$ y masa elegida $C$ en una banda se tiene $|E(fV)-C Ef|\le\epsilon/k$ simultáneamente para todas las indicadoras del grado previo. De la discrepancia integrada, (8), $g(B)\ge1-B/2$ y $EV=C+O(\pi(M^b)/M)$ sale (24). Para un suceso de grado con indicadora $h_0$, sustituir $h_0(d+v)$ por $(1-v)h_0(d)+v h_0(d+1)$ cuesta cero si $v\le1$ y a lo sumo $v\le2(v-1)$ en otro caso. Dos máscaras permiten sustituir $V$ por $C$. Para $C\le1$ la variación total entre Bernoulli y Poisson vale $C(1-e^{-C})\le C^2$. Convolucionar por una probabilidad contrae esta distancia. Sumando con $\sum C=O(1)$, el error total es $O(L/k+\epsilon+1/k+k(L+1)\pi(M^b)/M)$. La cola repuesta cuesta $\le-\log b+o(1)$ tanto en la fracción de sitios tocados como en el cambio de la media. Tomar $\epsilon\downarrow0$, $b\uparrow1$ y multiplicar la variación total por dos da (21). En la franja completa $1-e^{-s}=1/3$. La ley en norma uno no controla por sí sola el segundo momento en la cola.

## 5. La barrera de §6

El umbral común $T$ del ejemplo correlaciona las elecciones. Los indicadores de activación $H_i$ son independientes entre sí y de $T$, y la etiqueta de un grupo activo se reparte en proporción a $1/p$. Por tanto cada $1_{X_{ip}}$ tiene media $1/p$ y es independiente de los $H_j$ de todos los grupos ajenos juntos. La diferencia respecto a designar siempre con $T<1/L$ cuesta a lo sumo $L$ veces la suma de las diferencias entre el primer y último recíproco de cada bloque, $\le L/N^2$. Como $\sum a_i=Ls+o(1)$ y $\max a_i\le L/N^2$, la probabilidad límite de la unión elegida es $(1-e^{-Ls})/L$ y la de vacío entre todas las propuestas es $e^{-Ls}$. La independencia entre sitios concentra ambas fracciones. Para $L=7$ queda un déficit fijo $(2/3)^7/7$.

Para cada $u$ la varianza de la media de $(1_{X_{ip}}-1/p)F_{-i}$ es $\le1/(Mp)$. Por Cauchy, $\mathbb E\Delta\le L\sqrt{\pi(M)\sum_p(1/p)/M}=o(1)$. La misma cuenta con los tamaños y un error de una unidad por fila cuesta $o(M)$. Los conflictos dobles entre dos grupos en dos sitios tienen esperanza $O(M^2(\sum a_i^2)^2)=O_L(M^{2/3})$, y los de un mismo bloque en un sitio $O_L(M\sum a_i^2)=O_L(M^{1/3})$. Se puede exigir a la vez un segundo momento de la activación total acotado y $o(M)$ diferencias con el umbral común. Por Cauchy los sitios conflictivos soportan $o(M)$ incidencias. Tras borrarlos, recortar y rellenar con sitios privados inicialmente vacíos, la pérdida en la unión es $o(M)$ y se conserva $W=0$. En $\Delta$ solo cambian los sitios editados y las nuevas etiquetas reservadas de masa $o(1)$. Las incidencias antiguas en los sitios editados también son $o(M)$ por el segundo momento. El término de las medias se acota por $O_L(1)$ por la fracción editada. Se mantiene la mezcla de (8b) en $o(1)$.

**Precisión para las longitudes.** Un primo $p$ dispone de $p-(M\bmod p)$ restos de longitud $\lfloor M/p\rfloor$. Para $M=512$ y $p=257$ hay solo dos de longitud uno y 255 de longitud dos. Por eso la afirmación literal del texto sobre las longitudes individuales posibles no debe convertirse sin explicación en una afirmación de realizabilidad simultánea de $L$ suelos por primo. Si se desea esa condición adicional, para cada $p>L$ se fijan $L$ residuos distintos y se prescriben sus longitudes reales antes del relleno, una por opción. Se pueden priorizar los residuos cortos. Si faltan, se tiene $j=p-(M\bmod p)<L$, luego $p\mid M+j$. Para cada $1\le j<L$ hay a lo sumo un primo de la franja que divide $M+j$ cuando $M$ es grande, ya que el producto de dos superaría $M^{4/3}$. El ajuste cuesta así a lo sumo $\sum_{j=1}^{L-1}(L-j)=L(L-1)/2$ incidencias privadas adicionales y conserva todas las estimaciones anteriores. Sigue sin obtenerse una familia de progresiones. El contraejemplo solo impide deducir la séptima parte usando esos datos de conjuntos.

## 6. La criba de §8.2 y las listas simultáneas de §8.3

Desde aquí $k=\lfloor H^{1/4}\rfloor$, $t_j=2/3+j/(3k)$, $P_j=M^{t_{j-1}}$, $Q=M^{t_{k-1}}$. Se retienen los primos de $(P_jH^{20},M^{t_j}]$, $1\le j<k$. El coste recíproco perdido es $O(k\log H/H+1/k)=o(1)$ por los extremos uniformes de §1. El coste en incidencias es $o(M)$ aun con clases arbitrarias, por $\pi(M)/M=o(1)$. Los grupos fijos cubren las bandas y cada uno vive dentro de una de ellas. Pueden solaparse. Se requiere $w_j=\max_{G_i\subseteq\mathcal B_j}\sum_{p\in G_i}1/p\ll1/(P_j H^9)$ con constante uniforme. Cada dato de grupo determina sus menús. Para cada $p\in G_i$ y resto $z$, la probabilidad de que el menú de ese grupo incluya $z$, condicionada en todos los datos ajenos, debe ser casi seguramente $\le\beta_{ip} M/p^2$, con $\beta_{ip}$ deterministas de suma a lo sumo $\beta$ por primo.

**Constante de (28).** En el círculo se fija una sola aproximación para todos los bloques. El palomar aplicado a las partes fraccionarias de los primeros $\lfloor\sqrt M\rfloor+1$ múltiplos de $\alpha$ da $a,d$ coprimos, $1\le d\le\sqrt M$, $|e|=|d\alpha-a|\le2/\sqrt M$, tras reducir si procede. Pongo $\lambda=\max(d,M|e|)$. En $P<p\le2P$, $P=2^h M^{2/3}$, elijo el levantamiento de la frecuencia $\ell/p$ con $|\ell-p\alpha|\le p/M$. Entonces
$$
 v=d\ell-ap,\quad 0<|v|\le4\lambda P/M,\quad (v,d)=1,\quad
 |v-pe|\le2dP/M.
$$
El cero es imposible porque $\ell$ no es múltiplo de $p$ y $d<p$. Cada $v$ determina una clase invertible de $p$ módulo $d$ y un solo $\ell$ por $p$. Para $\lambda>d$ la última desigualdad deja longitud $\le4dP/\lambda$, y para $\lambda=d$ basta el bloque entero. Cabrán en $h_0=\lceil4P/\lambda\rceil+2\le5P/\lambda$ índices con $\log h_0\ge H/6$ y $p>\sqrt{h_0}$ eventualmente, pues $P/\lambda\ge M^{1/6}/2$. Por la cuenta de progresiones anterior y el peso $M/p^2$ resulta, para $P,v$,
$$
  \frac{2\cdot14\cdot5\cdot6}{H}
              \frac d{\varphi(d)}\frac M{\lambda P}.
$$
Aquí $1+4\pi<14$. La suma geométrica de $M/(\lambda P)$ desde $P\ge |v|M/(4\lambda)$ es $\le8/|v|$. Se tiene $|v|\le8\sqrt M\le M$ eventualmente. Para $v>0$ coprimo con $d$, los productos $vl$ con $l\mid d$ no se repiten porque $(vl,d)=l$. De ahí
$$
 \left(\sum_{1\le v\le M,\ (v,d)=1}1/v\right)\left(\sum_{l\mid d}1/l\right)
 \le 1+\log(Md)\le2H.
$$
El segundo factor es al menos $\prod_{p\mid d}(1+1/p)\ge d/(2\varphi(d))$ por el producto telescópico de $1-1/j^2$ desde $j=2$. Con ambos signos el primer factor queda acotado por $8H\varphi(d)/d$. Se cancela la pérdida del módulo y la multiplicidad ponderada es $\le840\cdot8^2$. Se usa en la estimación por arcos de longitud $1/M$ en lugar de la disjunción. El resultado para $\sum (M/p^2)|S(\ell/p)|^2$ es a lo sumo $840\cdot8^2(1+4\pi)M\sum f^2$. Por la identidad de ortogonalidad se divide por $M^2$, lo que justifica $K=10^6$ en (28) sin logaritmo.

**(29).** Para listas deterministas, la masa de aciertos de cada grupo $Y_i\le w_j$ tiene esperanza condicional a lo sumo $b_i=\sum_{p\in G_i}\beta_{ip}M|L_p|/p^3$ dada toda la información ajena. La función de cada grupo solo necesita su dato y las listas fijas. Luego
$$
  \mathbb E\exp\left(\sum_iY_i/w_j\right)
  \le \exp\left((e-1)\sum_i b_i/w_j\right),
  \qquad
  \sum_i b_i\le\beta\sum_{p\in\mathcal B_j} M |L_p|/p^3 .
$$
Se aplica la cuerda en $[0,w_j]$ a un factor cada vez. Los aciertos de un primo en varios grupos se sobrecuentan y por tanto sirven para la cota superior. Markov y $e-1<2$ dan (29) sin acotar el número de grupos por etiqueta.

**Palabras y retorno al mismo perfil.** Para cualquier perfil $A$ de una clase libre por primo de un subconjunto de las etiquetas retenidas se consulta $y_{p,z}(A)=T_{p,z}D_{A\setminus\{p\}}$. Sea $n_0$ el número de etiquetas retenidas. El dato de un símbolo al consultar $p,z$ es cero en la omisión o cuando el símbolo es $p$. Para los demás vale cero o $n_0p/M$ porque $pq>M$. Esto tiene media $y_{p,z}(A)$ y está acotado por
$$
    n_0 p/M\le Q M^{t_j}/M=M^{t_{j-1}}=P_j .
$$
Incluir la propia fila alteraría la media y podría dar varios sitios por símbolo. Para $|u|\le1/2$ la cuerda da, con $y=\mathbb E V$,
$$
 \mathbb E e^{u(V-y)/P_j}
 \le \exp\big(y(e^u-1-u)/P_j\big)\le \exp(yu^2/P_j).
$$
Con $u=\pm\epsilon/2$, $\epsilon=1/128$, la probabilidad de error $>\epsilon(t+y)$ por consulta queda acotada por $2\exp(-n_1\epsilon^2 t/(4P_j))$. Para la longitud prescrita sobra margen para las $M^2$ consultas. Solo se usa existencia, también cuando el perfil se elija después.

Para una palabra que sirve al perfil y al representante prefijado, $y$ e $y'$ cumplen $(1+\epsilon)y'\ge(1-\epsilon)y-2\epsilon t$ y la desigualdad inversa al permutarlos. Por tanto
$$
 y>t\ \Longrightarrow\ y'>\rho t\ \Longrightarrow\ y>\rho_2 t,
 \qquad \rho=125/129,\qquad \rho_2=15617/16641.
$$
El segundo paso sigue pagando $2\epsilon t$ y no $2\epsilon\rho t$. El [control independiente](control.py) ofrece una palabra que refuta el retorno más fuerte $\rho^2$ con clases enteras.

El coste logarítmico de las palabras de una banda y nivel es $O((P_j/t)H^2)$ para $t\le P_j$. El exponente de (29) con $r=1/(tH^2)$ tiene módulo $\gg(P_j/t)H^7$. Esto cubre todas las palabras, incluso en los niveles más altos, y los $O_{\tau_0}(kH)$ pares de banda y nivel. El suceso así construido no depende del perfil real. Una vez elegido este, toda marca del representante, en cualquier banda, cumple
$$
  T_{p,z}D_A \ge y_{p,z}(A)>\rho_2 t>E D_A+t/2
$$
si $E D_A\le0.41\tau_0$ y $t\ge\tau_0$. Por ello a nivel fijo basta (28) **una sola vez** para $D_A$. Da $4K E D_A^2/t^2$ para la masa de las listas con peso $M/p^3$. Aplicar a esas listas los controles simultáneos de (29) y sumar solo las bandas pedidas da exactamente (30). No se condiciona en un perfil que dependa de las ofertas.

Para $A=C$, donde se elige una clase ofrecida por cada primo de un subconjunto arbitrario de las etiquetas retenidas, la identidad $\sum_{p\in C} y_{p,z_p}(C)/p=E[D_C(D_C-1)]$ cuenta las parejas ordenadas. Se paga $\tau_0s_C$ y para $t<y\le2t$ se permite $2t$. Sumando (30), $\sum 1/t\le2/\tau_0$ da $32\beta K/\tau_0$ y los errores suman $O_{\tau_0}(k/H)$. Esto es (32). Fijo $\beta_0=3\cdot10^{-9}$. Si $\beta\le\beta_0$, tomando $\tau_0=1$ se tiene $ED_C\le s+o(1)<0.41$ y $32\beta K\le0.096$. Así $0.9 E D_C^2\le2s_C+o(1)$. Para obtener la cota de unión uniformemente incluso con masas muy pequeñas puede usarse
$$
  1_{D_C>0}\ge 2aD_C-a^2D_C^2,\qquad a=9/20.
$$
Sale $|U_C|/M\ge(9/20)s_C-o(1)$. Para $\beta\le B$ fijo la misma cuenta con $\tau_0=1+2b$, $b=32 B K$, da $(1-b/\tau_0)/(1+\tau_0)=1/(2+4b)$, como en (32a). Si se usan clases ofrecidas en todas las etiquetas retenidas y $\beta\le\beta_0$, (27) supera $9/50$ eventualmente, con probabilidad tendente a uno sobre los menús y simultáneamente para toda la selección posterior. Si la unión total es $\le1/7$, las clases ajenas a las ofertas deben sumar al menos $s-20/63-o(1)>0.088-o(1)$ en masa recíproca.

**Poisson para $\beta=o(1)$.** Con $m\ge2$ fijo se agrupan las bandas en $m$ bloques consecutivos equilibrados en número de bandas. La masa por bloque es $\le1/(2m)+o_m(1)$ por $dt/t\le(3/2)\,dt$. En (32), $\tau_0=2/m$ da holgura en la condición de media. Para el incremento $V$ de masa $s'$ se absorbe primero el segundo momento y luego $E[V(V-1)]\le(2/m)s'+o_m(1)$. Se enumeran todas las máscaras del grado anterior, incluso de perfiles libres, a coste logarítmico $O(P_j)$ si la primera banda del bloque es $j$. Para cada máscara fija se prueba en cada banda con $|T_{p,z}f-E f|>\tau=\beta^{1/3}+1/H$. El exponente de (29) con $r=H^{-2}$ tiene módulo $\gg P_j H^7$. Una vez pagadas las máscaras, (28) con la misma función en todo el bloque da masa de aciertos $\le2\beta K/\tau^2+k/H^2=o(1)$. Así $|E(fV)-s'Ef|=o_m(1)$ por $|T_{p,z}f|\le2$. Aplicar la transición de §7.2 y $2(V-1)_+\le V(V-1)$ cuesta en total $O(1/m)+o_m(1)$. Restituir las etiquetas inicialmente omitidas altera la ley en $o(1)$ por el número de incidencias. Se toma primero el límite en $M$ y luego en $m$. No se requiere velocidad para $\beta\to0$, ni se extiende por ello (27) a los segundos momentos con etiquetas libres restituidas.

## 7. El modelo de §8.4 y la comparación con antecedentes

Las primeras potencias de dos y tres desde $P_jH^{10}$ son coprimas, de producto $>M$. Dos etiquetas del mismo grupo de un reparto tienen grupos distintos en el otro. La primera contribución recíproca de una progresión cuesta $\le1/(P_jH^{20})$ y las siguientes $\le H/(P_j H^{10})$, suficiente para (25). En cada banda hay $O(P_j H^{10})$ grupos, luego los de menos de $H^4$ etiquetas cuestan $O(k/H^6)$ en total.

Con $1/H\le c_M\le10^{-9}$, los prefijos de longitud $R_p=\lfloor c_M M/p\rfloor$ tienen mínimo tendente a infinito en los retenidos, por $M/Q=e^{H/(3k)}$. Cada grupo aporta a lo sumo $R_p(1/p+1/M)$ por resto aun condicionando en todos los demás. Ambos juntos permiten $\beta=3c_M$ eventualmente. Para un solo primo los $2R_p$ sorteos son independientes y cada repetición tiene probabilidad condicional $\le4R_p/p$. Fallar el mínimo de $R_p$ restos distintos requiere al menos $R_p$ repeticiones, de probabilidad $\le(16R_p/p)^{R_p}$. Por $R_p/p\le M^{-1/3}$ y el mínimo indicado se puede unir sobre los primos. En los omitidos están disponibles todos los restos. Con $c_M$ fijo positivo más grande la conclusión garantizada por esta cuenta es (32a) con $B=3c_M$.

**Condicionamiento por primo.** La [hipótesis de B-163](../../packets/poisson_altos/alcance.md) se refiere a los menús anteriores en un orden fijo. En §5, dos etiquetas anteriores de un mismo grupo del primer reparto dan como mucho $36M^{2\eta}$ centros candidatos por el resto chino y $pq>M$. Alguno ofrece un resto en el siguiente menú del grupo. La probabilidad condicional de algún resto es por tanto al menos $1/(36M^{2\eta})$. En §7 se usa $L^2M^{2\eta}$ para listas o $L^2$ en (20). En §5 las dos primeras etiquetas por grupo cuestan $O(R M^{-2/3})$. En §7.1 basta la separación de las franjas centrales. En (20) hasta $P_j H^2$ se pierde como máximo $O(\log H/H)$ por banda y por encima los $O(P_j)$ primeros cuestan $O(1/H^2)$. En total es $o(1)$.

Para las listas largas de §8.4 se necesitan otros testigos. Fijados ocho primos de un grupo del primer reparto y un sitio $x$ ajeno a la lista, un mismo índice de esa lista no puede testificar dos coincidencias con $x$. El segundo reparto aporta ocho listas diferentes. Se une sobre asignaciones de índices que usen centros independientes, descartando así la condición de que $x$ sea ajeno al estimar la probabilidad de cada asignación. El coste es $\le(4R_*/M^{2/3})^8$, $R_*\le M^{1/3}$. Hay a lo sumo $M$ grupos del primer reparto no vacíos y cada uno tiene $O(1+M^{1/(3k)})$ etiquetas. Aun pagando los $M$ sitios se obtiene $O(M^{2+o(1)-8/3})=o(1)$.

El tamaño de la lista de candidatos se **observa en el historial**. Si el tamaño observado es $\le R_*$, la unión de los sucesos de inclusión de sus restos en el menú siguiente tiene probabilidad condicional uno, pues el primer centro sirve siempre. Por suma de probabilidades existe un resto de probabilidad condicional al menos $1/R_*$. No se condiciona en el suceso favorable para todas las óctuplas. Ese suceso solo asegura que se encuentran tales historiales en todos los órdenes. La cota es mayor que $M/p^2\le M^{-1/3}H^{-40}$ por un factor creciente. Las ocho primeras etiquetas por grupo cuestan $O(k/H^{10})$, también al restringir la exposición a una franja interior fija de masa positiva.

**Presupuestos de B-324.** Para centros racionales de §2, (4) allí permite cubrir los numeradores de módulo $\le M^3$ y denominadores $\le M$ eventualmente. Para las fases reales de §§7–8 basta $|c|\le M^2$, $0\le\theta<1$ al reducir la pendiente módulo uno. Las rectas $c+\theta p=l$, $|l|\le2M^2+2$, dan un número polinómico de caras, incluidas las fronteras. En cada cara se ofrecen simultáneamente todos los errores enteros $\le M^{1/200}$ en módulo. Así no se enumeran las decisiones de error etiqueta por etiqueta.

Se marca un grupo si en algún primo alcanza el patrón fijado. Las marcas son independientes entre grupos. En §5 la media de su número es $O(M^{\eta+1/30+1/200})=o(M^{1/20})$ y en §8.4 es $O(M^{1+1/200}\sum_{p>M^{2/3}}p^{-2})=o(M^{2/5})$. Para el recuento $Z$ se tiene $\mathbb E e^Z\le\exp((e-1)\mathbb E Z)$, suficiente para los topes $M^{1/20}$ y $M^{2/5}$ simultáneos en todos los patrones.

En la escala $[P,2P]$ con longitud efectiva $\rho P$ y módulo $r$, si una entrada racional alcanza un primo del cubo entonces $b>2/3$ y la segunda condición de (4) de B-324 da
$$
 \eta_0+\lambda<(1-b)/2-(b-a),\qquad
 a-\eta_0-\lambda>b-(1-b)/2>1/2 .
$$
Luego $r\le M^{1/6}$ y $\rho P/r\gg M^{1/2}$. Las mismas cotas se cumplen con $r=\rho=1$ en §7 o por $P\ge M^{2/3}/2$, $r\le M^{\sigma/20}$ y $\rho\ge M^{-\sigma/10}$ en la extensión de §8.4 de B-324. En un grupo marcado de periodo $\ge D$ hay a lo sumo $1+\rho P/D$ etiquetas aplicables. Al dividir la masa cubierta por $\rho/\varphi(r)$ se obtiene como máximo
$$
        Z\left(\frac r{\rho P}+\frac rD\right).
$$
En §5 se usa $D=M^{1/4}$, en §8.4 de B-343 $D=M^{2/3}$. Los cocientes son $O(M^{-1/30})$ y $O(M^{-1/10})$, respectivamente. El presupuesto ponderado $O(\log M)$ deja $o(1)$ aun con la lista elegida después. Los omitidos se restituyen usando el tope de uno por etiqueta. Se separan las hipótesis de las listas. Los periodos de etiquetas tampoco aportan un patrón de sitios de B-338 ni se conserva la unión de todas las copias trasladadas de B-339. La reducción de B-333 §8.3 termina en $b\le2/3$, y el argumento de compañeros de B-330 no interviene.

## 8. Consecuencias para el intervalo original

Todo el §8 admite $M=n$ entero cualquiera. Mantengo (25)–(26) en las bandas altas y $\beta\le\beta_0$. Para $0<c<2/3$ fijo se consideran las clases en $n^c<p\le n$. Sean $f$ la máscara de sitios libres tras las clases hasta $n^{2/3}$, $u=Ef$, $g=f-u$ y $C$ el conjunto de primos **retenidos** en que la clase usada pertenece al menú. Se cuentan todas las máscaras posibles, incluso con omisiones, por $\prod_{p\le n^{2/3}}(1+p)=\exp(O(n^{2/3}))$. Se tiene $Eg=0$ y $Eg^2=u(1-u)$.

Para una máscara fija, la suma de $p^{-1}\max_{z\in\mathcal M_{ip}}|T_{p,z}g|^2$ en un grupo, tomando el máximo como cero en el vacío, está entre cero y $4w_j$. Su media condicional dados los demás se acota usando la suma en lugar del máximo por
$$
     b_i=\sum_{p\in G_i}\frac{\beta_{ip}n}{p^3}\sum_z |T_{p,z}g|^2 .
$$
La cuerda para $e^{Y_i/(4w_jH)}$ da por el mismo condicionamiento de (29) el umbral $H(e^{1/H}-1)\sum_i b_i+1/H^2$ en la banda, con probabilidad de exceso $\le\exp(-1/(4w_jH^3))$. El exponente en módulo es $\gg P_j H^6$ y domina todas las máscaras. Al sumar bandas, $k/H^2=o(1)$ y $\sum_i b_i\le\beta K u(1-u)$ por (28). Queda (33) para cualquier selección posterior. Esta vez importa conservar el factor $1+o(1)$ delante de la suma de las medias.

Por Cauchy, $E(gD_C)=\sum_{p\in C}T_{p,z_p}g/p\le\sqrt{0.003\,m\,u(1-u)}+o(1)$, con $m=s_C$. La parte constante es $u ED_C=um+o(1)$. Hay que centrar **antes** de aplicar $T$, pues $T_{p,z}1$ puede diferir de uno. El resto de los altos cuesta a lo sumo $s-m+o(1)$ y la capacidad inferior da $u\ge1-\log(2/(3c))-o(1)$. Se sigue
$$
    \frac hn \ge (1-m)u-\sqrt{0.003\,m\,u(1-u)}-s+m-o(1).
$$
Los extremos de (34) tienen margen verificable por fracciones.

* Para $c=1/4$ se tiene $u>0.019$ eventualmente. Si la masa de las excepciones retenidas es $o(1)$, entonces $m=s+o(1)$. La función $0.594u-\sqrt{0.003\cdot0.406u}$ es creciente desde $0.019$ y allí supera $0.006475$.
* Para $c=0.35999$ se tiene $u>0.38378$ eventualmente. Como $m<1$, $s<0.40547$ y $u(1-u)\le1/4$, basta la función $0.38378(1-m)-0.40547+m-\sqrt{0.003m/4}$. Es creciente desde $m=0.045$ y allí supera $0.0002304$.

Ambos controles valen simultáneamente para todas las asignaciones en el suceso favorable. El primero requiere casi toda la masa alta ofrecida y el segundo requiere al menos $0.045$ de masa recíproca ofrecida. Para una asignación fijada antes de sortear, $\mathbb E m\le\beta n\sum_{p>n^{2/3}}p^{-3}=O(n^{-1/3})$. Tras el sorteo también quedan restos ajenos en cada primo retenido de §8.4 porque $2R_p/p=o(1)$. No se ha forzado el antecedente en una cobertura libre.

## 9. Auditoría del borrado de §8.6

**(35).** Se conserva una sola elección de clases en todas las consultas. Para el conjunto completo $C$ de etiquetas retenidas se escribe $D=1_{I\setminus R}D_C$ y $y^R_{p,z}=T_{p,z}(1_{I\setminus R} D_{C\setminus\{p\}})$. Si se borran a lo sumo $M/1000$ **incidencias** se tiene $s-0.001-o(1)\le ED\le s+o(1)$. Al consultar solo fuera de $R$ sigue valiendo la cota por símbolo y las dos implicaciones (31) con el mismo $R$ en la palabra y su representante. Para $1\le j<k$ y $t=1,2,4,\ldots$ hasta $P_j$ se usa exactamente
$$
 \mathcal E=\sum_{j,t}2t\sum_{p\in\mathcal B_j}
    \left(\frac{1_{z_p\in L_p(t)}}p-\frac{2\beta_0 M}{p^3}|L_p(t)|\right).
$$
Para toda familia de palabras admisibles las listas satisfacen
$$
    \{z:y^R_{p,z}>t\}\subseteq L_p(t)
               \subseteq\{z:y^R_{p,z}>\rho_2 t\}.
$$
La primera inclusión da, para la parte positiva de $\mathcal E$, al menos $\sum_{p\in C}(y^R_{p,z_p}-1)/p=E[D(D-1)]-s_C$. Esta identidad usa las clases enteras al consultar y el mismo indicador de los sitios conservados para todas las filas. Por la segunda inclusión, toda marca exige $T_{p,z}D-ED>t/2$ para $M$ grande. De (28), a nivel fijo, $\sum M|L_p(t)|/p^3\le4K ED^2/t^2$. Multiplicar por $4\beta_0 t$ y sumar los recíprocos diádicos da coste $\le32\beta_0 K ED^2$. No hay factor por el número de bandas. Si $|U|/M\le1/7+o(1)$, Cauchy sobre el soporte de $D$ da $ED^2\ge7(s-0.001)^2-o(1)$. Así
$$
    \mathcal E\ge(1-32\beta_0 K)\,7(s-0.001)^2-2s-o(1)>0.22
$$
eventualmente, con término límite $>0.22428$. El argumento es determinista. No se aplica (29) a una lista obtenida de palabras y borrados escogidos al final.

**(36).** Para las clases elegidas de las ofertas, si $z_p$ figura en una marca borrada, entonces $y^\varnothing_{p,z_p}\ge y^R_{p,z_p}>\rho_2t$. Se vuelve a construir el suceso de palabras **sin borrar** para niveles $\rho_2t$, con una familia prefijada de representantes. La lista correspondiente contiene ese resto por la ida de (31). Todos los restos de esa segunda lista exigen $T_{p,z}D_C>\rho_2^2t$ por el retorno. Aquí no se puede invocar literalmente (30) con $\tau_0=\rho_2$, pues $s>0.41\rho_2$. Es válida la adaptación explícita del informe porque $\rho_2^2>0.88$ y $ED_C<0.41$ dan separación $>0.47t$. La cota de (29) para las nuevas palabras paga $1/(\rho_2 t H^2)$ por banda y nivel. Después de multiplicar por $2t$ y sumar se pierde $O(k/H)=o(1)$. Por la criba para el mismo perfil completo y descartando el término sustraído en $\mathcal E$,
$$
    \mathcal E\le \frac{8\beta_0 K}{0.47^2}ED_C^2+o(1)
      \le \frac{8\beta_0 K}{0.47^2}\frac{20s}9+o(1)<0.10 .
$$
El término límite es $<0.0979$. El suceso construido no usa $R$, de modo que ampara incluso los borrados y palabras elegidos con pleno conocimiento del sistema.

**Contraensayos.** Un centro común se elimina pagando a lo sumo $Q=o(M)$ incidencias. Fuera de él las filas son disjuntas y la consulta de cada clase elegida vale cero. Por el retorno no hay marcas elegidas. Con $g=\lceil H^5\rceil$ centros de grupos formados cíclicamente, cada vuelta después de la primera aporta a un grupo como máximo el promedio de la vuelta previa. Así $\max s_i\le s_C/g+M^{-2/3}$. Para $x$ fijo los conjuntos de centros que lo alcanzan en el grupo solo se cortan en $x$, y la probabilidad de que lo alcance algún primo del grupo es $s_i+O(|G_i|/M)$. La suma de los errores es $o(1)$ y las probabilidades máximas tienden a cero. La independencia entre grupos da fracción cubierta esperada $1-e^{-s}+o(1)$. La probabilidad de algún centro repetido es $O(g^2/M)=o(1)$, luego existe una elección con centros distintos y unión de densidad al menos $1/3-o(1)$. Hay $\gg M^{2/3}/g$ etiquetas por grupo por la masa total y el reparto cíclico. Si se quitan a lo sumo $H^4$ sitios sobreviven al menos $g-H^4$ centros y queda $ED^2\gg M^{1/3}/g$. Ya antes de aplicar Cauchy, (35) obliga entonces a $\mathcal E\to\infty$. Quitar los $g$ centros cuesta a lo sumo $gQ=o(M)$ incidencias. Esto elimina esa obstrucción particular y deja sin controlar otros cruces.

### Cotejo alternativo del lector, separado del dictamen sobre la fuente

Al intentar refutar (35) en sus fronteras diádicas obtuve otro control para la misma definición de $\mathcal E$. Lo dejo como cálculo escrito adicional, sin atribuir sus constantes al autor.

Para un resto dado escribo $A=\sum_{t:\,z\in L_p(t)}2t$. Si hay marcas y $T$ es su último nivel, $A\le4T-2\le2T^2$. Si todas las marcas exigen desviación $>\delta t$, entonces $A\le2|T_{p,z}D-ED|^2/\delta^2$, también si no hay marcas. Para las listas borradas basta $\delta=0.53$, pues $\rho_2-s>0.53$. La suma sustraída en $\mathcal E$ queda acotada por $4\beta_0 K ED^2/0.53^2$. Por otro lado en la clase elegida se cobran **todos** los niveles $t<y^R_{p,z_p}$ desde uno. Si $y>1$ el último de ellos cumple $T\ge y/2$, también en la igualdad diádica usando la mitad. Como $y\le P_j$ no falta ese nivel. Por tanto $A\ge2(y-1)$ siempre. Con $b=2-4\beta_0K/0.53^2$ se obtiene
$$
    \mathcal E\ge b\,ED^2-2ED-2s_C.
$$
Para $d$ entero no negativo, $d^2\ge5d-6\,1_{d>0}$ por $(d-2)(d-3)\ge0$. En el supuesto de unión pequeña de (35) esto da
$$
    \mathcal E\ge (5b-2)(s-0.001)-6b/7-2s-o(1)>0.6607
$$
eventualmente. Para (36) se aplica el mismo tope por último nivel a las **segundas** listas, indexadas por $t$ y construidas a altura $\rho_2t$. La separación es $0.47t$ y el error de (29) sigue siendo $O(k/H)$. Se obtiene $\mathcal E\le4\beta_0K(20s/9)/0.47^2+o(1)<0.049$ eventualmente. Estas mejoras internas no eliminan la necesidad de controlar las listas para clases libres.

## 10. Evidencia reproducible y relevo

El programa nuevo es [control.py](control.py), SHA-256 `66b8afdbb68eca2d392a67e8ba859a6ddd8bb1ab9118a471665a375b1cc0b1c6`. Utiliza enteros y fracciones de la biblioteca estándar. Seleccioné controles que discriminaran errores específicos de cuantificador o de redondeo.

* Para $q\ge1$ verifico $\log q$ mediante $z=1-1/q$ y los primeros 100 términos de $\sum z^j/j$, con resto entre cero y $z^{101}/(101(1-z))$. Para $q<1$ uso el recíproco. Verifico los márgenes de los dos cortes elevando al cuadrado solo cantidades positivas. Las filas de 130 y 360 se completan enumerando 1884 posibilidades en total.
* El ensayo de (29) tiene 14 grupos en ciclo. El grupo $i$ ofrece cero en las etiquetas consecutivas $i,i+1$ o no ofrece nada. Con probabilidad $1/2$ se fuerzan todos los grupos a quedar vacíos y en el otro caso cada bit se activa independientemente con probabilidad $1/8$. Se comprobaron los 16384 vectores con pesos exactos, todas las probabilidades condicionadas en los demás grupos y el suceso de (29) con $r=3w$. Su probabilidad es menor que $1/27$. Cambiar los bits por uno común de probabilidad $1/16$ conserva **todas las marginales de grupo** y sube la probabilidad a $1/16>e^{-3}$, con los mismos valores pretendidos $\beta_{ip}=p^2/(8M)$. En la segunda ley falla la condición de (26).
* Para los doce primos de $(16,64]$ calculo la matriz simétrica de (28) respecto de la media. Su entrada $x,y$ es $\sum_p(1_{p\mid x-y}/p-1/p^2)$. El máximo de las sumas absolutas por fila del cuadrado es menor que $(19/20)^2$, así que se certifica una cota para **todas** las señales de 64 sitios. Un testigo de signos da cociente mayor que $3/5$. La señal constante distingue los dos centrados.
* En (8) tomo tres grupos de iguales masas $a$, con y sin pesos fraccionarios y con y sin máscara de paridad. Cambio de variable a $v$ común, integro exactamente el producto cuadrático de los otros factores hasta $1-a/2\le v(1)$ y tomo después el valor absoluto de la integral de cada discrepancia. Esto minora $\Delta_f$ por $dv\le du$. Mayoro $g(B)$ y $e^{-a}$ por sus polinomios de Taylor de segundo orden. Comparo la unión real con esta cota superior del lado derecho, incluido (8b) donde corresponde, para 4096 elecciones. En 3929 el lado comparado es positivo.
* En (33)–(34) pruebo 26880 asignaciones completas en 64 sitios. La sustitución indebida de $T_{p,z}(f-u)$ por $T_{p,z}f-u$ en la energía deja de mayorar el cuadrado requerido en 10890 de ellas. Para (35) uso 56 filas en $M=32768$ con cuatro centros de grado 14 y 28 sitios dobles. Examino los 82 borrados admisibles entre los subconjuntos de siete sitios fijados, con listas encerradas entre las dos inclusiones de (31). Aparecen 1590 casos de primo, nivel y borrado en que el resto elegido puede quedar entre los umbrales, y 1614 en que reponer la propia clase al consultar da una marca injustificada. Compruebo también la suma por último nivel y la comparación con el perfil sin borrar de (36).
* La mutación deliberada del control reemplaza $\rho_2$ por $\rho^2$ en (31). En $M=32768$, para la consulta de $p=1129$ a nivel 8, las otras 225 etiquetas son los primos de $[10949,13043]$. Las primeras 218 pasan por 1 y las siete últimas por $2,\ldots,8$. En el representante todas pasan por 1. La palabra repite un bloque de 452 símbolos con dos copias de las primeras 218, una más de las primeras siete y nueve símbolos del propio $p$. El resto hasta la longitud prescrita para $L=1024$ se llena con $p$. Se verifica la aproximación en los 1129 restos de la consulta para ambos perfiles. En el resto 1 se obtiene $y'/t=225\cdot1129/(8M)>\rho$ y $\rho_2<y/t=123061/131072<\rho^2$. Este es un contraejemplo local al retorno más fuerte. Los tamaños pequeños del control no se presentan como ejemplos de las hipótesis asintóticas de todas las bandas juntas.

Con Python 3.12.14 y Git 2.56.1 ejecuté desde la raíz de la copia estas cuatro variantes en serie para cada programa de la tabla. Para los procesos usé siete segundos de pared, siete de CPU y $2\,000\,000\,000$ bytes de espacio de direcciones por ejecución mediante `subprocess.run` y `resource.setrlimit`.

~~~sh
python3 -B "$R"
python3 -B -O "$R"
python3 -B "$R" --self-test
python3 -B -O "$R" --self-test
~~~

El prefijo de cada salida es el de su SHA-256. Para los revisores $R$ es `research/reviews/<carpeta>/control.py` y para los autores `research/packets/<carpeta>/verificar.py`.

| Carpeta | Ordinaria | Adversa |
|---|---|---|
| lectura_menus343 | fab74dd12d0d5304 | e1377b8e8b2e8aed |
| lectura_septima | 53158865d07588b3 | 7f4d12f62f7dde80 |
| lectura_periodos338 | 6eb84a1d494855d5 | f317cb0616e21061 |
| lectura_criba339 | ffe33766e0347eeb | 964400b6060a6a23 |
| lectura_descuento324 | 5641ca819a2ad34a | 83359035bcdfb683 |
| patrones_cubos | 886914f139485b1c | 79d6e8c2ab1259bc |
| umbral_filas | 5e9399b39b74ef81 | 179a8d123499e3ee |
| filas_periodicas | 1fce7713029aaa79 | ba36a9614ecb8531 |
| union_escalas | 6ac669925184ec61 | ac050ef74f4cd77a |
| poisson_altos | 4daff635718e683a | 8b0d0268b42e2221 |
| descuento_general | 029e2245a1d19cdf | 83cff0b2521c7fee |
| vecinos_fijos | 3441b72c94807a1e | 1ab22e14e88b034a |
| rectas_digitos | 657f0de310c56ee9 | 12f5eba420965eba |

Las 52 ejecuciones dieron código 0 y `CONTROL_OK` en ordinario, código 10 y `VIOLATION:` en la salida normal en adverso, salida de errores vacía y resultados idénticos en bytes con y sin `-O`. La serie alcanzó un máximo residente de 52 828 KiB. Las cuatro ejecuciones propias tardaron 1.215, 1.446, 1.171 y 1.040 segundos, con máximo residente de 15 104 KiB. El programa independiente produjo las siguientes salidas.

~~~text
filas=(1884, 3, 18)
historias=16384 cola=11487855/8796093022208 criba=(12, 64)
integrales=(4096, 3929, 1020) mascaras=(26880, 10890)
borrados=(82, 1590, 1614) palabra=(1129, 2325815994, 1)
CONTROL_OK
~~~

~~~text
VIOLATION: retorno de (31), p=1129, z=1, y/t=123061/131072 <= 15625/16641
~~~

`git diff --check` dio 0. En cada fichero nuevo `git diff --no-index --check /dev/null RUTA` dio 1 por la diferencia contra el vacío, sin diagnósticos. Con `python3 -B tools/check_public.py` y `python3 -B -O tools/check_public.py` el resultado en esta copia fue

~~~text
3052 archivos, 522 módulos, 315 lemas y objetivos, 203 investigaciones y 3 reservas. Control local OK.
~~~

Al inicio `main` y `HEAD` coincidían. Sin remoto configurado. En el cotejo local con `main` en `61b4d0abdf10fa42443f23d8ae4edd462df26415` (143/15/306) seguían iguales las fuentes, programas, ficha, reserva y relevo de B-343. Se conserva la base asignada para el dictamen. No ejecuté Lean ni modifiqué el estado o las fuentes. Los controles finitos contrastan pasos y falsaciones. Los límites y la uniformidad se justifican en la prueba escrita.

**Primer paso siguiente.** En el ejemplo de varios centros de §8.6, borrar todos los centros y medir la carga de las consultas debida exclusivamente a cruces entre grupos. El ensayo debe permitir elegir los centros después de ver las etiquetas, manteniendo las clases de cada grupo y el mismo borrado en todos los niveles. Un tope uniforme en esta prueba separaría los cruces restantes del fallo del criterio por número de sitios. Sigue pendiente un control para las clases libres de B-336. La cota general revisada en el proyecto sigue siendo $\limsup\varepsilon_n\le1/e$ y no se conoce aquí el límite.
