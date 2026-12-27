# R156 · Una lista común a todos los cortes mediante cuatro impactos por primo

**Dictamen favorable para cada constante fija $0<\kappa<55/108$, incluido $1/2$.** La [prueba de B-156](../../packets/cuatroimpactos/informe.md) se sostiene bajo (3)–(4) de [B-155](../../packets/mascaras_mixtas/informe.md) y las entradas indicadas en el §8. La revisión es matemática escrita. El autor es el orquestador de Codex y el revisor es otro agente de Codex, `dictamen_cuatro`, 26 de diciembre de 2026. La decisión sobre el estado corresponde al orquestador.

## 1. Pregunta, cuantificadores y criterio de refutación

Con $L=\log n$, $Q=n/L$, $D=\lfloor n/2\rfloor$, $u>1$ dado por $\rho(u)=\kappa/L$ para la función de Dickman, $y=n^{1/u}$ y $g=\lfloor n e^{-5\sqrt L}\rfloor$, el orden que verifico es
$$
 \forall\,\kappa\in(0,55/108)\quad\exists\, n_0(\kappa)\quad
 \forall\, n\in\mathbb Z,\ n\ge n_0(\kappa)\quad
 \exists\,(a_p)_{3\le p\le n/2},H\quad \forall\,z\in[2,y].
$$
Los índices $p$ son primos, cada $a_p$ es una clase, $z$ es real y
$$
 H=\{i\in[1,n]\cap\mathbb Z:\ i\not\equiv a_p\bmod p
                       \text{ para cada primo }z<p\le n/2\},
 \qquad \gcd(i-D,\prod_{3\le p\le y}p)=1\quad (i\in H).
$$
Sobre esa lista se usan **todos** los primos $P=(n/2,n]\cap\mathbb P$. Con una unidad por primo y crédito máximo uno por punto en el problema fraccionario, y una clase por primo en el entero, los óptimos de [B-114, §§1–2](../../packets/aristascoste/informe.md) son $F(H)=|H|$ e $I(H)=|H|-g$.

Interpreto «una única elección» del §1 como **una misma elección para todos los cortes**. La unicidad literal sería falsa. El §7 da varias familias para la misma $H$. Basta revisar $1/2\le\kappa<55/108$. Aunque el caso inferior ya consta en [B-151](../../packets/dosintrusos/alcance.md), también se deduce del nuevo resultado en $1/2$ porque al disminuir $\kappa$ aumenta $u$, disminuye $y$ y se restringen los cortes y las coprimalidades exigidos. Así este dictamen puede prescindir de la coloración de Pippenger–Spencer.

Mi primer ensayo fue fijar $\ell$ y reconstruir qué masa se puede usar **a la vez** en los dos signos de $\ell$ y de $2\ell$. Busqué un factor dos perdido en el cambio de variables, un codegrado grande al agrupar o la pérdida de un signo protegido por un salto lateral. El criterio de cierre fue obtener una sola asignación con la lista entera y ambos óptimos, o aislar el primer paso inválido.

## 2. Qué queda al deshacer las clases

Trabajo en $J=[1-D,n-D]\cap\mathbb Z$. Conservo $w=n/L^3$, $R=(n/4+w,n/2-30w)\cap\mathbb P$, $C_R=\{\pm p:p\in R\}$, $m=|P|$ y las ventanas $X=-n/2+[5w,15w]$, $Y=[5w,15w]$. Las posiciones activas de $X$ son impares y las de $Y$ pares. El tramo de [B-147, §§1–3](../../packets/listacritica/informe.md) que prepara la lista funciona para cualquier $\kappa>0$ fijo. Reconstruí las condiciones que se reutilizan.

**Escala y criba.** La ley $-\log\rho(v)\sim v\log v$ da $u\sim\log L/\log\log L$. Para $x\asymp n$, $x\le n$, el argumento de Dickman difiere de $u$ en $O(u/L)$ y $|\rho'|\le\rho(u-2)=L^{-1+o(1)}$ en ese tramo. En Hildebrand se cumple $\exp((\log\log x)^{5/3+1/10})\le y\le x$ y se obtiene $L\Psi(x,y)/(\kappa x)=1+O(L^{-1+o(1)})$. Los prefijos $D-1,n-D$ dan $(\kappa+o(1))Q$ lisos con signo distintos de cero, conjunto $\mathcal S$.

Para un intervalo de $N$ enteros, $\log z_0=o(\log N)$, $z_0\to\infty$ y hasta cuatro residuos prohibidos por primo entre 5 y $z_0$, la criba de B-147 cuenta uniformemente $\asymp N\prod(1-b_p/p)$ supervivientes, con $b_p$ el número de residuos prohibidos. En los bloques $(z_0^{2^{-j-1}},z_0^{2^{-j}}]$ la suma de $b_p/p$ está acotada y el producto local está separado de cero por Mertens. Las truncaciones pares de orden $2(K+j)$ acotan por arriba los indicadores, y en la cota inferior basta restar por turno el término siguiente por las otras truncaciones pares. En el modelo independiente la suma de pérdidas relativas está acotada por una constante por $\sum_j C^{2(K+j)+1}/(2(K+j)+1)!$, pequeña para $K$ fijo grande. Los módulos de las expansiones no exceden $z_0^{4K+6}$. El único bloque de orden excedido se identifica por el módulo. El error por recuentos en residuos es a lo sumo $\sum_{d\le z_0^{4K+6}}4^{\omega(d)}\le z_0^{3(4K+6)}=N^{o(1)}$, frente a $\gg N/(\log z_0)^4$.

**Ciclos y auxiliares.** Para distinguir el módulo de las etiquetas del número $M$ de parejas llamo $M_0$ al primero. En [B-136, §§2–3](../../packets/residuoexacto/informe.md), con las [etiquetas modificadas](../../packets/cortedos/informe.md), es seis veces el producto de los primeros $b=\lceil4L^{2/5}\rceil$ primos desde 5. Se tiene $M_0\gg L^A$ para cada $A$ fijo y $\log M_0=o(\sqrt L)$. El teorema de los números primos (TNP) con error $O(n/L^5)$ respecto de la integral logarítmica y un promedio módulo $M_0$ dan una clase reducida $r$ con $\gg n/(M_0L^4)$ primos en $n/2+[4w,6w]$. Se usa densidad $\gg L^{-4}$ **en sus índices** de longitud $N_0=\lceil n/M_0\rceil+1$. Kelley y Meka, teorema 1.2 con $d=O(\log L)$, dejan $\ge N_0^2/E$ progresiones positivas tras descontar las constantes y la orientación, $E=\exp((\log L)^{13})$. Cauchy da $\ge N_0^3/E^2$ pares con extremo mayor común. Eliminar proximidades entre los cinco desplazamientos cuesta $O(N_0^2(1+N_0/E^4))$ fijando el extremo y uno de los pasos. Quedan dos pasos fijos $h_1,h_2\le w$, múltiplos de $M_0$, con $\gg N_0/E^2$ bases y separación $\Delta_0=n/E^4$ entre desplazamientos.

La [selección por esfera](../../packets/subgrupos/informe.md) toma $k=\lfloor\sqrt L\rfloor$ y la mayor base impar $B_0\le(\Delta_0/(1000M_0))^{1/k}$. El ancho $W_0=M_0 B_0^k\sim\Delta_0/1000$ cumple $W_0=o(w)$. Hay $\ge B_0^k12^{-k}$ vectores pequeños por base. Fijar primero el centro entre $O(N_0)$ posibilidades y luego la norma cuadrada entre $\le1+k B_0^2$ deja al menos
$$
 \gg \frac{B_0^k12^{-k}}{E^2(1+kB_0^2)}
 =n\exp(-(\log 12+2+o(1))\sqrt L)>g
$$
bases distintas. Denoto por $S_*$ los $5g$ colores que resultan de $g$ bases $p_i$ y sus desplazamientos $0,-h_1,-2h_1,-h_2,-2h_2$. Los demás colores altos de la clase $r$ hasta $n/2+10w-n^{9/10}$ forman $A_*$, con $a_0=|A_*|\le n/M_0+1$.

Comprobé la separación en [B-118, §§4–5](../../packets/todosaltos/informe.md) con [sus precisiones](../../packets/todosaltos/alcance.md) y los cambios de ventanas de B-147. Una diferencia de $S_*$ en un grupo de ciclos impone $2v_l-v_i=v_d$ sin acarreos en el mismo centro. La igualdad de normas fuerza $i=l=d$. En grupos auxiliares exteriores la paridad del índice da error de redondeo constante y los cruces son medias en la misma componente. Dentro de cada ventana la primera cifra grande de $2v-v'$ tiene módulo entre $(1/8-1/30)B_0$ y $(1/2+1/30)B_0$, incompatible incluso módulo $B_0$ con las cifras protegidas de módulo $\le B_0/20$. Para cifras pequeñas, en una capa diádica superior a la esfera la identidad $\|2v-v'\|^2=2\|v\|^2-\|v'\|^2+2\|v-v'\|^2$ excluye un cruce en la esfera. En la esfera solo queda la pareja propia de color auxiliar. Por debajo, la media sigue por debajo por convexidad. Estas reglas son inyectivas en cada lado del grupo. El margen $n^{9/10}/2$ supera $M_0+\lfloor n^{4/5}\rfloor$ en los grupos exteriores. En los demás, los bajos parten de $-n/2+7w+o(w)$ con posible incremento $\le w$, los altos quedan entre $11w-o(w)$ y $14w+o(w)$ y las diferencias cruzadas no rebasan el tope de auxiliares.

Las etiquetas de igual cardinal $\lfloor b/2\rfloor$ bastan para $T_0=\lceil e^{L^{2/5}}\rceil$ copias de cada uno de $O(\sqrt L)$ grupos. Los dos residuos de cada etiqueta son unidades en todos los divisores impares de $M_0$. Para dos etiquetas distintas, un primo en cada diferencia de conjuntos divide el cruce en el sentido correspondiente y es menor que ese cruce. Las versiones finalmente elegidas conservan por tanto los $2g$ ciclos y $a_0$ parejas disjuntos, sin más aristas de $S_*$ que las prescritas ni colores altos fuera de $S_*\cup A_*$.

**Supervivencia.** Para un objeto de hasta cuatro puntos, la traslación de paso $M_0$ tiene $\gg n^{4/5}/M_0$ opciones. Cada primo impar hasta $y$ ajeno al módulo prohíbe a lo sumo cuatro residuos. La criba anterior da probabilidad $\gg(\log y)^{-4}$ de coprimalidad. Para cada objeto hay como máximo 68 enteros $v-d$ con $0\le d\le16$, todos no nulos y de módulo $\le n$. Sus soportes de divisores ordinarios $y<p\le n/2$, $p\notin R$, tienen tamaño $\le68u$. Aun descontando conflictos con soportes ya guardados del mismo objeto, de coste $O(T_0 u(1/y+M_0/n^{4/5}))=o(L^{-4})$, queda probabilidad condicional $\ge L^{-4}$. Iterar la esperanza de la exponencial negativa del número guardado deja $\ge T_0L^{-4}/2$ versiones por objeto salvo probabilidad total $o(1)$.

Cada ordinario recibe cero con probabilidad $1-\eta$, $\eta=L^{-6}$, y cada residuo de 1 a 16 con probabilidad $\eta/16$. Al menos doce evitan los puntos de la versión. Su probabilidad de sobrevivir es $\ge(3\eta/4)^{68u}$. Hay independencia entre las versiones guardadas de cada objeto. Como $u\log L=o(L^{2/5})$, sigue siendo admisible la unión sobre $O(n)$ objetos. Se elige una versión superviviente por objeto, cuya unión $H_*$ satisface la cota importante
$$
 |H_*|=8g+2a_0=o(n/L^A)\quad\text{para todo }A\text{ fijo}.
$$

Antes de esa elección, fuera de $C_R$ y el cero, un no liso tiene divisor ordinario salvo el posible primo $(n+1)/2$ para $n$ impar. Se esperan $\le n\eta+1$ supervivientes de ese tipo. Las pérdidas de signos de reserva y las de lisos cuestan en esperanza $O(1+Qu\eta)$ contando divisores de $v-d$ y exceptuando los dieciséis $v=d$. Se pueden exigir $\le n/L^3$ pérdidas y no lisos adicionales en total. Para el conjunto $I$ del §3 escribo $U=\{\ell\in\mathbb P:\ell/n\in I\}$ y $C_U=\{\pm\ell,\pm 2\ell:\ell\in U\}$. Exigir además cero en un primo ordinario predeterminado de $(n/8,n/7)$ y $\le n/L^4$ clases no nulas en $U$ también cuesta $o(1)$ en probabilidad por unión y Markov.

Al retirar todas las clases de $U$, sus clases cero solo pueden destapar $\pm\ell,\pm2\ell$ porque $2\ell<n/2$ y $3\ell>n/2$ con márgenes fijos y el cero sigue cubierto. Cada otra clase destapa a lo sumo seis puntos. $C_U$ es disjunto de $H_*$ por las ventanas y de $C_R$ por magnitud o paridad. Tampoco contiene lisos. La nueva lista $B$ toma **todos** los supervivientes fuera de $H_*\cup C_R\cup C_U$. Así $0\notin B$, $|B\triangle\mathcal S|=o(Q)$ y $|B|=(\kappa+o(1))Q$. Los primos completos $R'$ de ambos signos vivos solo pueden aumentar. El TNP en $n,n/2,n/4$ da
$$
 2|R'|-m=3\pi(n/2)-2\pi(n/4)-\pi(n)+O(w+1+n/L^3)
 =\tfrac12\log 2\, n/L^2+O(n/L^3).
$$
También $|R'|\sim Q/4$. Se apartan $r_1\in(0{,}28n,0{,}29n)$ y $r_2\in(0{,}40n,0{,}41n)$ completos. Hay $\sim Q/100$ opciones en cada intervalo.

## 3. Soportes, recortes y margen explícito

Para $e=\kappa-1/2$ elijo $\gamma=e$, admisible incluso en $e=0$. Pongo
$$
 \sigma=(55/108-\kappa)/2,\qquad \delta=\sigma/10,\quad
 a=\delta/100,\quad r=\delta/400,\quad \epsilon=\sigma/4.
$$
Ahora $r$ es el semiancho de (5). Estos datos son fijos antes de $n$, $0<\delta<10^{-3}$, $6\gamma<1/18$ y $1/2+\gamma=\kappa$.

Para $S_a=[a,1/4-a]\setminus(1/8-a,1/8+a)$ y $s\in S_a$, $|h|\le r$, el diseño (5) es
$$
 d=1/4+s+h,\quad x=s-1/2-2h,\quad z=2s-1/4-h.
$$
Se tiene $x\in(-1/2,-1/4)$ a distancia al menos $a-2r$ de las fronteras, $z\in(-1/4,1/4)$ con $|z|\ge 2a-r$ y $d=z-x\in(1/4,1/2)$ con margen $\ge a-r$. El reflejo $(-z,-x)$ queda separado del original. El determinante de $(s,h)\mapsto(x,z)$ es tres. La medida $ds\,dh/(4r)$ en cada rama da densidad $W=1/(12r)$ y masa total $\tau_H=1/4-4a$. A $h$ fijo las pendientes en $s$ son 1, 2, 1 para $x,z,d$. Por ello el total de **ambos** papeles por posición es $A_W\le1/2$ y por paso $C_W\le1$.

Para $t\in I=[1/6+\delta,1/4-\delta]\setminus(3/16-\delta,3/16+\delta)$ se cumple $ct/3\in S_a$ para $c=1,2$. El segundo caso queda a distancia $\ge2\delta/3$ de $1/8$, y el primero a distancia $\ge1/24$. Las zonas son disjuntas por $I\cap 2I=\varnothing$ y la separación de ramas. En cada zona $t=(2z-x)/c$ se interpreta antes del reflejo. Los cuatro núcleos son fijos y cumplen incluso sobre la clausura el soporte de B-155 (1).

En (8), $t=(2+v)/12$, $x=(i+2v)/12-1/2$ y $z=(i+2+3v)/12-1/2$, con $0<v<1$. Las pendientes de los dos extremos en $t$ son 2 y 3. Con peso $2\gamma\,dt$ en $i=0$ y $\gamma\,dt$ en $i=5$, en unidades de $\gamma$ se obtiene en los doce intervalos sucesivos
$$
 (1,1,2/3,2/3,2/3,1/2,1/2,1/3,1/3,1/3,0,0).
$$
Sumar la lista en orden inverso deja uno en cada posición. Si $\gamma=0$, el núcleo es nulo. **La pérdida se puede calcular exactamente.** Para $i=0$ la condición $t\in I$ ya impone $x+1/2=v/6\ge2\delta$. Para $i=5$ solo queda quitar $|x|=|v-1/2|/6<2\delta$, equivalente a $|t-5/24|<\delta$, intervalo contenido en $I$. En ambas ramas $z$ está a distancia $\ge1/12$ de $0,\pm1/2$. Los reflejos pierden la misma masa. Tras la traslación común uniforme en $[-\delta,\delta]$ los dos extremos siguen alejados de esas tres fronteras. La proyección de posiciones se convoluciona con una probabilidad y la de pasos permanece igual. El mapa de paso y traslación a los extremos tiene jacobiano de módulo uno. Sumando densidades en posibles intersecciones de los polígonos y usando una sola copia de cada extremo de tramo,
$$
 \tau_L=6\gamma|I|-4\gamma\delta=\gamma/2-28\gamma\delta,\qquad
 A_V\le\gamma,\quad C_V\le6\gamma .
$$
En particular el principal de (10), por unidad de $Q$, es
$$
 2\tau_H+|I|/18+\tau_L
 =\kappa+\sigma-\left(\frac2{25}+\frac29+28\gamma\right)\delta
 >\kappa+3\epsilon .
$$
El coeficiente entre paréntesis es menor que $379/675$. El margen es estricto también en $\kappa=1/2$, donde la ganancia viene de las limpiezas individuales con el primo adicional.

## 4. Transferencia y protección de las clases

**Parejas ordinarias.** Uso $S(i)=(L/\kappa)1_{\mathcal S}(i)$ en $J$ y $\Lambda'(q)=\log q$ en primos positivos, cero en los demás. La pareja $i,j$ de $J$ tiene peso $K(i/n,j/n)S(i)S(j)\Lambda'(j-i)/(nL)$, donde $K=W,V$. Las dos proyecciones son
$$
 A_K(X)=\int\big(K(X,Z)+K(Z,X)\big)\,dZ,\qquad
 C_K(d)=\int K(X,X+d)\,dX.
$$

Verifiqué la aplicación de [B-151, §§3–4](../../packets/dosintrusos/informe.md) a las dos franjas. Para un intervalo de tamaño proporcional a $n$ y separado de cero, en cualquiera de los signos, la norma de Fourier de $(S-1)1_{\mathrm{intervalo}}$ en $L^4$ es $\ll n^{3/4}L^{-1+o(1)}$. En efecto, para prefijos $x_0\asymp n$ se puede usar el corte $(\log x_0)^{20}$ de Harper. Los resultados de arcos mayores, con potencia 40 en el primero y (2.1), dan para frecuencia reducida $b/q+\beta$
$$
 \left|\sum_{1\le j\le x_0}\left(\frac L\kappa 1_{j\ {\rm liso}}-1\right)
 e^{2\pi i j(b/q+\beta)}\right|
 \ll \frac{nL^{-1+o(1)}}{q(1+|x_0\beta|)}+nL^{-5}.
$$
Se aplica el primero también con límite de lisura $x_0$. El error al ajustar la densidad del §2 se multiplica por la suma geométrica, $\ll q$ para $q>1$ y $\ll x_0/(1+|x_0\beta|)$ para $q=1$. Fuera de esos arcos la proposición 5 da $O(nL^{-5})$ tras normalizar, pues $(\log x_0)^K\le y\le x_0^{1/100}$ para cada $K$ fijo grande. La cuarta potencia del primer mayorante suma $\ll n^3 L^{-4+o(1)}\sum_q\varphi(q)/q^4$. Donde domina el resto, dos potencias de su cota y Parseval $O(nL)$ dan $O(n^3L^{-9})$. Se restan prefijos y se reflejan los negativos.

Para $S,1,\Lambda'$ incluso con una máscara acotada por uno, las normas de Fourier dos y cuatro son $O((nL)^{1/2})$ y $O(n^{3/4}L^{1/4})$ por la masa y Parseval. Ortogonalidad para $i+q=j$ y Hölder con exponentes $4,2,4$ dan coste $O(n^2L^{-1/4+o(1)})$ por sustituir un liso sin máscara en un rectángulo, antes del divisor $nL$ de (6). Con máscara en $q$ se cambian **ambos** lisos, y la sección en $i$ tiene error de recuento $O(1)$. Con máscara en un extremo se cambia el otro y se aplica el TNP ponderado en el intervalo trasladado, con error uniforme $o(n)$ por diferencia de prefijos. Solo se requiere un paso positivo en un compacto a escala $n$. Así para un núcleo $K=W,V$ el peso total es $(\int K+o(1))Q$ y los grados tienen principales $A_K(i/n)/\kappa$ para posiciones lisas y $C_K(q/n)\log q/L$ para pasos primos. La discrepancia absoluta total es $o(Q)$ tomando en cada papel la máscara signo del error.

El encaje para los polígonos es válido **incluidas las fronteras**. Si $K^-\le K\le K^+$ son escalones rectangulares positivos dentro de los márgenes fijos, los grados y sus principales son monótonos en el núcleo. El error absoluto agregado queda acotado por la suma de los errores de los escalones y los principales para $K^+-K^-$. Estos últimos divididos por $Q$ tienden a una constante por la diferencia de integrales, por el §2 y el TNP. Se refina al final. Para las secciones de los escalones basta integrabilidad de Riemann. No se usa un control para mallas dependientes de $n$.

**Cuatro zonas.** En cada una se quita solo la parte $M_c$ de (2) de B-155, y se añade la misma parte con factor $\Lambda'(\ell)\mathcal C/3$. Se tiene $p=n(z-x)$, $c\ell=n(2z-x)$ antes de reflejar. Para $c=2$ es necesario $4\mid nx$ y para $c=1$ se exige $nx$ impar. En ambos se exige $3\nmid n(2z-x)$. Fijando las dos unidades de $p,\ell$ módulo seis, las secciones en $x,z,p,\ell$ tienen coeficientes $1/2,1/(2c),1/(6c),1/6$ respectivamente, además del factor individual correspondiente de B-155. Las tres primeras coinciden con la parte quitada. La subred para $c=2$ ya se toma en cuenta al poner $nx=-2(p-\ell)$ y usar $S(-2(p-\ell))=S(p-\ell)$. El jacobiano de $(t,d)\mapsto(ct-2d,ct-d)$ tiene módulo $c$. A $\ell$ fijo queda la variable $d$ sin un factor adicional.

En concreto, al dividir (3)–(4) de B-155 por $n$ se conservan las tres primeras marginales en suma absoluta $o(Q)$ y para el cuarto papel se obtiene, por cada signo y cada $c$,
$$
 \frac{\log\ell}{3L}\,H_c(\ell/n)
 =\frac{\log\ell}{3L}\int_{-r}^r\frac{dh}{12r}
 =\frac{\log\ell}{18L}.
$$
Los extremos de $I$ conservan la sección completa con el convenio cerrado. El ajuste a $1/18$ cuesta $O(Q/L)$ en total. Como comprobación, cada zona tiene masa continua $c|I|/6$ y se cambia la fracción $1/(3c)$, justo $|I|/18$ por zona. Los pesos unitarios son $O_\delta(L^3/n)$, pues las constantes del producto desde cinco son $1+O(q^{-2})$ y las penalizaciones no exceden uno. El reflejo intercambia los papeles de posición. No se piden dos máscaras arbitrarias simultáneas. Las selecciones de vértices posteriores se tratan mediante los excesos ya estimados.

**Contactos.** En el brazo positivo $x-d=-3/4-3h$ queda fuera de $J/n$ y $z+d=ct$ es el impacto deseado. El único otro posible es $ct+d$. Para $c=2$ queda fuera. Para $c=1$ el entero es par, y $ct+d=1/4+4t/3+h$ se separa de $1/2$ al menos en $4\delta/3-r$ por el hueco de $I$. También queda lejos de cero. Lo mismo vale en el reflejo. Los dos extremos lisos quedan fuera de $C_R\cup H_*$ por su lisura y los márgenes.

Las parejas ordinarias restantes están dominadas por los pesos ordinarios completos. Para cada contacto lateral $i+jq$ con $j\ne0,1$ basta $|j|\le3$ en $R$ y $|j|\le5$ en $U$, pues el diámetro es $n-1$. Fijados el contacto y $j$ hay a lo sumo $n$ pares. El coste en $H_*$ es $O_\delta(L^2|H_*|)=o(Q)$, usando aquí la cota del §2 con $A=3$. Para $C_R$ se mayoran los contactos por la condición $(i+jq,m_0)=1$ con $m_0$ producto de los primos hasta un límite fijo. Sus fases lineales solo trasladan frecuencias. Tras sustituir los dos lisos, cada sección a $q$ fijo tiene proporción $\varphi(m_0)/m_0$ con error de recuento $O(m_0)$ por rectángulo, pues $i$ tiene coeficiente uno. Se aplica el encaje anterior antes de recortar por vértices. Después de tomar el límite superior en $n$, se hace crecer el límite fijo y la proporción tiende a cero.

Se quitan además $\mathcal S\setminus B$ y los pasos principales fuera de $R'\setminus\{r_1,r_2\}$. Los pasos del soporte de $W$ están ya en $R$ para $n$ grande. El coste es $o(Q)$ por los principales acotados y la discrepancia agregada, aun si esos conjuntos se determinaron viendo toda la asignación. Cada peso perdido de un brazo afecta a un único grado de su tipo en $\ell$. Queda por ello (7) tras los descartes. Antes de agrupar, los principales de posición combinados son $\le(1/2+\gamma)/\kappa=1$, los de pasos principales son $\le1$ y los opcionales son $\le6\gamma$. La suma de los excesos sobre las cotas respectivas es $o(Q)$.

## 5. Una sola agrupación y control de todos los codegrados

Sea $b_{j,\ell}$ la carga de cada tipo $j=(\pm,c)$ después de los descartes. Por el §4 y el TNP,
$$
 \sum_{\ell\in U}|b_{j,\ell}-1/18|=o(Q),\qquad |U|=(|I|+o(1))Q.
$$
Tomo $b_\ell$ igual al mínimo de las cuatro cargas y $1/18$, llevado a cero si es menor que $1/36$. Punto por punto
$$
 0\le 1/18-b_\ell\le 2\sum_j|b_{j,\ell}-1/18|.
$$
Así $\sum b_\ell=(|I|/18+o(1))Q$ y bajar cada tipo a $b_\ell$ cuesta $o(Q)$ en total. Si $\lambda_\ell$ es la carga opcional,
$$
 (\lambda_\ell-b_\ell)_+\le(\lambda_\ell-6\gamma)_++1/18-b_\ell .
$$
También se puede bajar a ese umbral sin perder la masa principal. Se descartan directamente las fibras de mínimo cero. Los demás recortes son proporcionales.

Para cada $\ell$ activo, multiplico por $b_\ell$ la ley producto de cuatro brazos y una elección opcional. Sus probabilidades son los pesos recortados divididos por $b_\ell$, con la opción vacía de probabilidad $1-\lambda'_\ell/b_\ell$ para la quinta elección recortada. Por suma sobre las otras cuatro elecciones se recupera cada peso. El vértice $\ell$ aparece una sola vez. Las cuatro clases que han de servirlo se eligen en esta misma arista. Los puntos y los dos conjuntos de primos son tipos separados de vértices. Cada posición cuenta una sola vez cualquiera que sea su papel. En total hay a lo sumo $|\mathcal S|+|R|+|U|=O(Q)$ vértices.

Escribo $\beta=O_\delta(L^3/n)$ para una cota común de las probabilidades, dado $\ell$, de incluir cualquier vértice distinto de $\ell$ en una de las cinco elecciones. Existe porque en cada brazo, fijada una posición, las fórmulas $\pm(c\ell-2p),\pm(c\ell-p)$ dejan a lo sumo dos pasos. Fijado el paso solo queda una pareja. En la opcional una posición tiene a lo sumo dos vecinos. El denominador es $\ge1/36$ y se suman los pesos de un número acotado de piezas. Condicionando en una elección, el riesgo de repetición con otra es $\le3\beta$. La unión sobre diez pares cuesta $O(\beta Q)=o(Q)$ en masa. Se suprimen las opciones repetidas sin renormalizar, dejando tamaños 13 y 15 además de las ordinarias de tamaño 3.

Quitar los vértices de posición o primo principal cuya carga previa $d_v$ era mayor que dos cuesta a lo sumo $\sum_{d_v>2}d_v\le 2\sum_v(d_v-1)_+=o(Q)$. Para dos vértices distintos restantes se obtiene lo siguiente.

* Con un vértice $\ell$ el otro aparece a lo sumo con masa $5 b_\ell\beta$. Dos de $U$ no coexisten.
* En una misma elección dos posiciones determinan el paso y una posición y un paso dejan dos vecinos. En un brazo, el par y el tipo determinan también $\ell$. La suma sobre todas las otras elecciones ya está incluida en el peso marginal. En las aristas ordinarias y en la opcional se aplica el mismo recuento en sus dos posiciones. La contribución es $O_\delta(L^3/n)$.
* Para elecciones distintas $i,j$, con sucesos $E_i(v),E_j(v')$ de aparición, se mayora por la ley **antes** de eliminar colisiones. Por independencia condicional, la suma sobre $\ell$ de $b_\ell\Pr(E_i(v)\mid\ell)\Pr(E_j(v')\mid\ell)$ es $\le\beta d_v\le2\beta$. Se suman solo veinte pares ordenados de elecciones.

Esto da codegrado máximo $o(1)$. Todas las supresiones son monótonas en las cargas. La de cada $\ell$ es $\le b_\ell$ y los demás excesos suman $o(Q)$. Reducir pesos en cada vértice hasta carga uno, si hace falta, cuesta a lo sumo esa suma. Los valores son 2, 9 y 10. En particular las cuatro parejas de cada grupo ya aportan ocho unidades dentro de $2\tau_H$, el grupo aporta una más, y la pareja opcional sustituye un uso individual y aporta una unidad adicional. Así el valor ponderado es
$$
 P_0=(2\tau_H+|I|/18+\tau_L+o(1))Q>(\kappa+3\epsilon)Q
$$
para $n$ suficientemente grande. Los recortes cuestan a lo sumo diez veces la masa perdida.

## 6. Redondeo con valor

Rehice el argumento de [B-122, §2](../../packets/doblereparacion/informe.md) con [su orden de límites](../../packets/doblereparacion/alcance.md). Solo se usa el lema de redondeo. La condición de energía de aquel paquete queda fuera. Para $N=O(Q)$ vértices, aristas no vacías distinguidas por su etiqueta aun si coinciden, rango máximo $r_0$ fijo, valores en $[0,10]$, cargas $\le1$ y codegrado ponderado máximo $\Delta=o(1)$, sea $P_i$ el valor ponderado disponible al principio de la ronda $i$. Es $O(Q)$ porque $\sum_f w_f\le N$.

Fijados $0<\theta<1/r_0$ y $s=1-\theta$, cada arista se marca independientemente con probabilidad $\theta w_f$. Las marcas aisladas guardan en esperanza condicional al menos $\theta(1-r_0\theta)P_i$. En efecto, dada la marca de una arista, la suma de las probabilidades de marca de las demás que la tocan es a lo sumo $r_0\theta$. Eliminar todos los vértices tocados por marcas deja probabilidades $p_v\ge s$. Para los que quedan se lanza otra moneda independiente por vértice con probabilidad $s/p_v$ de conservarlo. Para $|A|\le2r_0$,
$$
 \Pr(A\text{ permanece})=s^{|A|}
 \prod_{f:f\cap A\ne\varnothing}(1-\theta w_f)^{1-|f\cap A|}.
$$
El logaritmo del producto está entre cero y $\frac{\theta}{1-\theta}\binom{|A|}2\Delta$ porque $(j-1)_+\le\binom j2$.

Cada arista restante se multiplica por **$s^{1-|f|}$** en peso. Antes de recortar queda en esperanza al menos $sP_i$. Condicionada la conservación de $v$, su nueva carga tiene media $\le1+O(\Delta)$ por la fórmula anterior dividida por $s$. Si dos aristas incidentes solo comparten $v$, la fórmula para la unión y para cada una da covarianza $O(\Delta)$ de los indicadores condicionados. Los términos con algún otro vértice común, incluida la diagonal de aristas no unitarias, cuestan a lo sumo una constante por
$$
 \sum_{f\ni v}w_f\sum_{u\in f\setminus\{v\}}\ \sum_{g\supseteq\{u,v\}}w_g
 \le (r_0-1)\Delta.
$$
Los indicadores de aristas unitarias son constantes tras condicionar. Los multiplicadores son acotados para $r_0,\theta$ fijos. Por tanto la varianza es $O(\Delta)$ y el recorte esperado en valor es $O(Q\sqrt\Delta)$ por Cauchy. El codegrado nuevo no supera $s^{1-r_0}\Delta$.

En $k$ rondas fijas se conserva $\mathbb E P_i\ge s^i P_0-o_{\theta,k,r_0}(Q)$ y las marcas aisladas de rondas distintas son disjuntas. La suma geométrica da valor esperado $\ge(1-r_0\theta)(1-s^k)P_0-o_{\theta,k,r_0}(Q)$. Primero se elige $\theta$ pequeño, luego $k$ grande para cada tolerancia y después $n$ grande. El emparejamiento máximo pierde a lo sumo $o(Q)$ frente a $P_0$. Con $r_0=15$ existe **una misma realización** con $M$ parejas principales, $Z$ grupos y $T$ opcionales tal que $2M+Z+T>(\kappa+2\epsilon)Q$.

## 7. Reconstrucción de la lista entera

Antes de imponer clases se quitan grupos o aristas ordinarias enteras hasta que $M\le\lfloor Q/4-n/L^{3/2}\rfloor$. Cada retirada libera al menos un paso principal y cuesta $\le10$. Bastan $o(Q)$ retiradas por $M\le|R'|\sim Q/4$. Queda $2M+Z+T>(\kappa+\epsilon)Q$.

Las clases de las parejas tocan $2M+2T$ extremos distintos de $B$ y no tocan $H_*\cup C_R$. Por cada grupo se cubren los cuatro múltiplos no nulos del mismo $\ell$ mediante cuatro pasos principales distintos. Los restantes $\ell$ sin grupo reciben cero. Así los $Z-T$ pasos de grupos sin pareja opcional están disponibles para los $\le |B|-2M-2T<Z-T-\epsilon Q/2$ intrusos pendientes.

Para $b\in B$, cada $h\in H_*$ impide a lo sumo un paso, porque $0<|b-h|<n<(n/6)^2$. Un contacto con $C_R$ requiere que $|b+j\ell|$ sea primo mayor que $n/4$, con $1\le |j|\le5$. En la criba del §2 se toma $z_0=\exp(L^{3/4})$, empezando en 7 para que $j$ sea invertible. Las raíces de $\ell(b+j\ell)$ son dos salvo en los divisores de $b$. Uniformemente para $0<|b|\le n$ se prohíben a lo sumo
$$
 \ll nL^{-3/2}\prod_{\substack{p\mid b\\p\ge7}}(1+1/(p-2))
 \ll nL^{-3/2}\log L=o(Q)
$$
pasos por desplazamiento, contando incluso sobre todo $(n/6,n/4)$. Hasta $L$ basta Mertens y por encima hay $\le L/\log L$ divisores primos distintos. En cada paso de la limpieza se descuentan los primos ya usados y solo los vetos de ese intruso. Aun si los libres se determinaron adversariamente quedan suficientes opciones. Todo primo adicional sobrante recibe cero.

Se impone provisionalmente cero a los principales no usados. En $J$ alcanza solo $0,\pm p$ para cada $p\in R$, y el cero ya estaba cubierto. Quedan exactamente $H_*$ y los $2M$ signos de los principales elegidos, que eran completos y se protegieron en cada etapa. La limpieza de $B$ y de $C_U$ es independiente de las clases provisionales. Para $h=m+a_0+4g$ faltan
$$
 f=m-a_0-4g-2M\ge 2n/L^{3/2}-O(n/L^2)\longrightarrow+\infty,\qquad
 2(|R'|-M)-f=2|R'|-m+a_0+4g\longrightarrow+\infty .
$$
Se han usado $m=Q/2+O(n/L^2)$ y el segundo término positivo del §2. Para $\xi=f\bmod2$, $k=(f-3\xi)/2$ es entero y $0\le k\le|R'|-M-2$.

* En un completo libre se liberan dos signos con la clase de 1. También sirve la de $-1$. Con $a\in\{1,-1\}$ solo caben $a,a-p,a+p$. Los dos últimos son pares y de módulo $>15w$. Las tres posiciones son ajenas a $C_R\cup H_*$. Las $k$ elecciones independientes dan al menos $2^k$ familias para la misma lista, con $k\to\infty$.
* Para $\xi=1$ se libera además $r_2$ y se da a $r_1$ la clase de $r_2$. Aparte de $r_2$ solo caben $r_2-jr_1$ con $j=1,2,3$, en $(0{,}11,0{,}13)n$, $(-0{,}18,-0{,}15)n$ y $(-0{,}47,-0{,}43)n$. Los dos primeros quedan fuera de las zonas permitidas y el último es par negativo. El saldo es $\pm r_1,-r_2$.

La lista es $H_*$ más $m-a_0-4g$ signos aislados. Todos son coprimos con los primos impares hasta $y$, por selección o primalidad y tamaño. Se suma $D$ a clases y puntos, y a cada primo impar $\le y$ se le da la clase de $D$. Cualquier subfamilia de esas clases conserva la lista. En $z=y$ se excluye el posible primo igual a $y$. En $z=2$ sigue excluido el 2. Un primo igual a $n/2$ es ordinario y un primo igual a $n$ solo puede aportar un acierto. Los extremos de $J$ para ambas paridades se incluyeron en la criba.

Las distancias entre $C_R$ y $Y$ son menores que $n/2$. Las diferencias con $X$ y entre signos son pares. Solo en $H_*$ hay pares a distancia de un primo de $P$. En cada par de ciclos del índice $i$, las matrices de diferencias son
$$
 \begin{pmatrix}p_i-h_j&p_i\\p_i-2h_j&p_i-h_j\end{pmatrix},\qquad j=1,2 .
$$
Dos parejas disjuntas de colores distintos en un ciclo exigen $p_i$, compartido con el otro. Se alcanzan tres en total usando $p_i,p_i-2h_1,p_i-h_2$. Las aristas de colores auxiliares, incluso las accidentales, aportan a lo sumo $a_0$, alcanzado por las propias. El emparejamiento máximo tiene $\nu=3g+a_0$ parejas. Asignar cada acierto a un único primo y, en sentido inverso, completar esas parejas con los primos libres da $I=\min(h,m+\nu)=h-g$. Con semipesos en los ciclos y peso uno en las parejas auxiliares se saturan todos los activos. Las dos medias unidades sobrantes por índice y los $m-5g-a_0$ colores libres pagan exactamente los $m-4g-a_0$ aislados. Por tanto $F=h$.

## 8. Premisas, autoría y versiones

La reserva de B-156 para este dictamen partió de `d84f56c5f66a2e9d28b9b68866fad678c9b58ae4`. La copia `r19/dictamen_cuatro` empezó limpia y sin remoto en `58d83f724b044208aa2c01887e7096c32bba7640`, estado, prioridad y catálogo `6/3/12`. Solo había cambiado la reserva en el catálogo. Cotejé las instrucciones, el estado, el obstáculo, las fichas, los relevos y los antecedentes del diario e intentos. Las 14 entradas de fuentes y 14 de evidencia de B-147, B-151, B-155 y B-156 en esa instantánea coinciden con sus SHA-256. Estas son las huellas principales.

| Fuente | SHA-256 |
|---|---|
| [B-156, informe](../../packets/cuatroimpactos/informe.md) | `77bf6c36cc4e942150c8a756822dc921b3a28bd1384093efe02fce0c93b6ae50` |
| [B-156, verificador](../../packets/cuatroimpactos/verificar.py) | `90b09d6f4b23ff55c166cb88687854948984f05478bda37861d42d920343b149` |
| [B-156, recibo](../../packets/cuatroimpactos/gate0_receipt.json) | `1584c0758ddc8b200d5b20978074bbd1867f8a96a672c1166b179fdf72b3b185` |
| [B-155, informe](../../packets/mascaras_mixtas/informe.md) | `57f414bf5d9a54aa012395052f948459020a8612db1997cdcd4b038253577c15` |
| [C-13](../../packets/aristasmixtas/informe.md) | `7473d973851e587c9aa8a74990989d114f9b8643773db30a76a907b5e6e0aaf1` |
| [B-151](../../packets/dosintrusos/informe.md) | `dedbca273dd7cd474b4eed42ec112a8f9d12883a83ec4818964d628085fe92de` |
| [B-147](../../packets/listacritica/informe.md) | `3c680cbfdfdc4c798fcddee1235e3d8d1466f1c420e87ad678251acd66138195` |
| [B-136](../../packets/residuoexacto/informe.md) | `c9bb0a3ddbf19cf2c07a779a29825e7d10f79f4e7af3bb6e054ac2d2329459be` |
| [B-122](../../packets/doblereparacion/informe.md) | `ab6f14642f19e9dde112242fd29594ba2aa5adede8b4c38e0da7ff250b210fdb` |
| [Control del revisor](control.py) | `e0cc534e3ed5a8176160b47012e37e849a6181f2750e10c0963d77ee4683f2e0` |

Leí completos el informe y el verificador de B-156, los informes de la tabla y los alcances y dictámenes pertinentes, incluidos [R147](../reservacritica/informe.md), [R151](../dosintrusos/informe.md), [RC13](../densidades/informe.md) y las [precisiones de C-13](../../packets/aristasmixtas/alcance.md). Cotejé también las demostraciones indicadas de B-114, B-117, B-118, B-138, el enunciado de Hildebrand recogido en [C-12](../../packets/cuarto/informe.md) y los pasos analíticos citados de las notas de [innovación](../../../concentracion/ronda3/innovacion.md), [margen](../../../concentracion/ronda3/margen.md), [parejas](../../../concentracion/ronda3/parejas.md), [ternas](../../../concentracion/ronda3/ternas.md) y [octavo](../../../concentracion/ronda3/octavo.md). Se mantiene el crédito de las etiquetas y la lista centrada de B-136, B-138 y B-147, del reparto de B-151, del redondeo de B-122 y de la transferencia de C-13 y B-155.

En `main` se incorporaron la revisión de `dictamen_mixtas` y el alcance de B-155. Leí ambas adiciones en `df7e94fded3c96ce6cb6eb707a297837ccd674b7` (`9/3/14`), SHA-256 respectivos `d06f10c274474de7914e0cbae59aad72d31052108a911499cfe5aa026ed1a045` y `b7f2e84c615a781bdeaa27a9d5844973b8faa8e7ffeb3ada9834c77a5fba624c`. Al cotejar `main` en `d6fc83a1f20e3699b856b2c970a83d7de7fe6dba` (`10/3/14`), la ficha, reserva y relevo de B-156 y las fuentes auditadas seguían idénticos. En B-155 cambiaron la reserva y el relevo por el cierre de su dictamen. Este alcance basta para el §4. En la comprobación de entrega frente a `b61c9805a63a81cd91e72b5522eafed9f4eb200c` (`10/4/16`) la ficha, reserva y relevo del productor de B-156 y todas esas fuentes se mantenían sin cambios.

**Lectura parcial de los artículos.** Contrasté los enunciados empleados de [Kelley y Meka v6](https://arxiv.org/abs/2302.05537v6), p. 2, [Harper v1](https://arxiv.org/abs/1408.1662v1), pp. 5, 7, 12, 15–16 y 31–33, y [Teräväinen v2](https://arxiv.org/abs/2610.03707v2), pp. 1–2. Los textos extraídos con `pdftotext -layout` tienen SHA-256 respectivos `96015c828c3a93490a3a196cda834230c2d167337bc20ad7da6653a4d3ea2588`, `5ba6e80a4497a0ae9ce038096c140e19c873bcb0aa696bc956fbe356f0bdbd6d` y `8b771a714e4273c1de08f1092af80eaca4f04bf2a93ff94134f8b481cf0428f7`. Los dos últimos coinciden byte a byte con las copias de `/workspace/scratch/round3/review/`, aun con el aviso de fuente del último PDF.

La validez analítica general de B-155 es objeto del dictamen separado. Para esta aplicación comprobé que las formas en $(b,h)$ son $b,b+h,h,b-h$ de módulos comparables a $n$ y determinantes por pares de módulo uno o dos. Con $c=2$ se admite signo negativo en $b-h$. Los dos primos están en compactos positivos. Teräväinen (1.3)–(1.5) admite piezas de longitud proporcional a $n$, $k=3$, $\epsilon=1/10$ y parámetro $L^{512}$, dando ahorro $L^{-16}$. La eliminación del posible cero excepcional usa Siegel con exponente $1/1024$. La corrección variable desde cinco recae en los lisos y la criba se expande después de sustituir los primos ajenos al papel fijado. El orden de C-13 fija la truncación por bloques antes de elegir la potencia de logaritmo en progresiones, luego toma el límite superior en $n$, después aumenta la truncación y al final refina las mallas. En particular no se invoca (9) de la nota de margen con módulo fuera de su rango original sin la ampliación de C-13.

Asumo los teoremas externos, el TNP cuantitativo y en clases fijas, Mertens, la ley de Dickman, Hildebrand y Fouvry–Tenenbaum tal como los recoge Harper, Brun–Titchmarsh y Siegel. No verifiqué sus demostraciones ni ejecuté Lean.

## 9. Controles reproducibles

Desde la raíz de la copia, con Python 3.12.14 y Git 2.56.1, los comandos relevantes son

~~~sh
git status --short
git remote -v
git rev-parse HEAD main
sha256sum research/packets/cuatroimpactos/* research/reviews/cuatroimpactos/control.py
for carpeta in listacritica dosintrusos aristasmixtas mascaras_mixtas cuatroimpactos
do
  python3 -O -B "research/packets/$carpeta/verificar.py"
  python3 -O -B "research/packets/$carpeta/verificar.py" --self-test
done
python3 -O -B research/reviews/cuatroimpactos/control.py
python3 -O -B research/reviews/cuatroimpactos/control.py --self-test
git diff --check
python3 tools/check_public.py
~~~

Los seis modos normales dieron código 0 y los seis negativos código 10 con `VIOLATION:`. Comparé las salidas normales de los cinco productores con los SHA-256 de sus recibos. Coinciden. En particular, el programa del autor dio

~~~text
CONTROL_OK esquinas=112 márgenes=1000 grupos=72 lisos=10 frontera=55/108
VIOLATION: múltiplos reaparecidos [-19666]
~~~

La salida normal tiene huella `198e2b26c5d6f003bc8b1e69140808a94d2f88b651ce9841c252dd203b446ab0`. El verificador comprueba sus piezas de geometría, los parámetros de muestra y las marginales de un producto finito. En $n=50021$ inspecciona las cinco clases completas. Sus diez lisos y los cuatro impactos corresponden al mecanismo local, sin pretender realizar la lista asintótica.

El [control independiente](control.py) integra por puntos de ruptura las pérdidas de (8) para seis parámetros, incluido uno a distancia $1/(108\cdot10^{20})$ del extremo. Enumera las marcas de seis aristas de rangos 1, 3, 13 y 15, con una repetida, e integra las monedas de los vértices. Comprueba 41 probabilidades de conservación y detecta que con el multiplicador común $s^{-2}$ la esperanza de las aristas largas sería insuficiente. En dos fibras reales de pasos $117427,117437$ prueba con pesos racionales de ejemplo las marginales del producto y el valor después de purgar las 48 colisiones de 64 posibilidades.

Para las pruebas en enteros tomé los diez activos, $w=160$ y los dos tamaños del [ensayo de R147](../reservacritica/control_revisor.py), con $g=a_0=1$, y los cortes de [R151](../dosintrusos/control_revisor.py). Rehice las clases sin importar sus programas. Retirar la clase de 3 del primo 117389 recupera el intruso 3 y el signo 234781. Se realizan dos grupos, uno de rango 15 y uno de rango 13. El primo 117437 se utiliza en el intruso recuperado. Se cubren 19 posiciones distintas designadas por los dos grupos. Para el resto el ejemplo finito **también usa individuales de la primera reserva**, permitidos en B-151. Ni las constantes de ventana ni las parejas se obtuvieron por la transferencia asintótica. Estos ensayos verifican la lógica de los cambios de clases, sin simular (2) o la escala de Dickman.

| $n$ | $y$ | $\lvert B\rvert$ | $\lvert R'\rvert$ | Parejas en $R$ | Individuales en $R$ | $f$ | $F$ | $I$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 700701 | 23 | 16654 | 13549 | 3902 | 8847 | 1095 | 26603 | 26602 |
| 700702 | 47/2 | 16654 | 13549 | 3902 | 8847 | 1094 | 26602 | 26601 |

Se vuelve a cribar desde cero en $[1,n]$ con ambas opciones de signo para el ajuste por parejas y al cruzar cada primo impar inferior. Se enumeran todas las parejas altas y sus subfamilias, incluida una arista auxiliar accidental. Se comprueban los créditos y el presupuesto sobrante para aislados. El negativo omite solo el quinto salto en el filtro de la pareja de lisos $-275184,-157757$ para $\ell=117427$. El salto $-275184+5\ell=311951$ elimina el signo positivo de un primo completo que debía conservarse. La diferencia de la lista reconstruida es exactamente esa.

~~~text
CONTROL_OK cortes=6 leyes=41 productos=64 colisiones=48 ensayos=[(700701, 16654, 13549, 3902, 8847, 1095, 26603, 26602), (700702, 16654, 13549, 3902, 8847, 1094, 26602, 26601)]
VIOLATION: lista al quinto salto 700701 [311951]
~~~

Las huellas de esas dos salidas son `905cdbbfd5695ad35f219520cf4150ede3ecd49f09890705cf84b133f0662004` y `1dca3f9d596c6074d4da7ae26778dc56784295b9ff0d1ea6cdd5947b1dd062b0`. El comando `git diff --check` terminó con código 0. La inspección de espacios en los dos archivos nuevos también pasó. El comando `python3 tools/check_public.py` dio «1542 archivos, 307 módulos, 145 lemas y objetivos, 15 investigaciones y 4 reservas. Control local OK.»

## 10. Alcance y primer paso siguiente

La conclusión concierne a la lista completa con una **elección inferior fija**. Al volver a elegir esas clases en el #688 no se conserva necesariamente la brecha. El exponente del corte máximo es $1/u\to0$, y $g=n^{1-o(1)}$ es a la vez $o(n/L^A)$ para todo $A$ fijo. No hay umbral efectivo en $n$, mejora de la cota general de $\varepsilon_n$ ni respuesta a I o II. El cálculo deja abierto el extremo $55/108$.

**Límite del siguiente ensayo propuesto por el autor.** Incluso quitando el tope artificial $1/18$ del mínimo, redistribuir un núcleo fijo solo dentro del soporte (5), conservando $C_W\le1$ y la sustitución de B-155, tiene la siguiente limitación. Ambas zonas de $c=2$ usan pasos en
$$
 E=1/4+(2/3)I+[-r,r],\qquad |E|\le 2|I|/3+4r .
$$
Son disjuntas en el plano y su masa ordinaria conjunta es $\le\int_E C_W\le |E|$. B-155 transfiere un sexto de esa masa al sumar los dos brazos de $c=2$. Cada grupo necesita ambos. Por tanto, si $B_{\rm gr}$ es la masa de los grupos en unidades de $Q$,
$$
 B_{\rm gr}\le |E|/12+o(1)\le |I|/18+r/3+o(1)
 =1/216-(2/9-1/1200)\delta+o(1).
$$
La masa de parejas principales es $\le1/4+o(1)$ por los pasos disponibles y la de opcionales tras el recorte es $\le B_{\rm gr}$. Así este certificado fraccionario no puede superar $55/108$ con una mera reponderación en (5). Esto no acota el óptimo entero ni descarta que un emparejamiento concreto dé más valor.

Como siguiente ensayo ampliaría el soporte de las dos zonas que sirven a $\pm2\ell$. Antes de cambiar los pesos buscaría pasos para ellas cuya unión tenga longitud estrictamente mayor que $1/18$, comprobando a la vez el límite de posición, la capacidad por paso compartida con las demás parejas y los contactos laterales. El cálculo anterior da una condición necesaria para mejorar este certificado.
