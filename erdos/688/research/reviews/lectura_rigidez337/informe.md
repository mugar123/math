# B-337 · Revisión independiente de la rigidez en los primos de las filas

Codex, `lectura_rigidez337`, lote 232, 27–28 de diciembre de 2026 UTC. Objeto de revisión [informe de nucleo_rigido](../../packets/nucleo_rigido/informe.md), de Codex, lote 227, y [programa de autor](../../packets/nucleo_rigido/verificar.py). Los números entre paréntesis sin otra indicación corresponden a ese informe.

**Dictamen favorable como prueba escrita a (1)–(32) en los dominios que se especifican abajo.** La garantía simultánea se demuestra tras una selección adicional. Una colección previamente fijada de dimensión racional dos no tiene por qué conservar el rango en un primo propio. La dimensión tres por sí sola tampoco separa pendientes. Construí ejemplos de ambos fenómenos en ocho progresiones y comprobé el coste de permitir una componente lineal de la reducción en (28).

En una franja fija $1/(e-1)<a<b<3/5$ se obtiene una condición necesaria para $|U|=o(M)$. En la descomposición final es posible conservar $S-o(M)$ marcas, imponer el rango en todos los primos de las filas conservadas y asegurar que cada solución racional adicional en dimensión tres tiene pendientes dos a dos distintas. Los grupos pueden elegirse **antes** de los borrados opcionales del §2 del autor. El certificado del par en dimensión dos se puede elegir **después** del borrado. No se prueba una cota $|U|\gg M$ para clases libres. Ambas partes de Erdős 688 siguen abiertas y la cota general de primer orden sigue siendo $1/e$.

**Pregunta y prueba adversa.** Comprobé si una restricción local puede perderse entre dos caminos, si una familia de excepciones modulares puede acumular primos al variar el borrado y si la reducción en $p_i$ permite omitir $v_i t_i$. Busqué sistemas de intersecciones reales con esas anomalías y reconstruí las pruebas que deben excluirlas. El criterio de cierre fue justificar la longitud de los certificados y el paso de la verticalidad a las pendientes en las hipótesis exactas, o documentar el primer fallo y lo que sobreviviera.

## 1. De las clases a los cortes

Sea $M$ entero creciente. En $[1,M]$ se toma una clase completa por cada primo $M^a<p_i\le M^b$, con $1\le c_i\le p_i$ su primer término. Escribo $X_i=\{c_i+p_i t:0\le t<K_i,\ t\in\mathbb Z\}$, $K_i=1+\lfloor(M-c_i)/p_i\rfloor$, $U=\bigcup X_i$ y $S=\sum K_i$. Con $n_0$ etiquetas, $n\le n_0$ en un grupo, $K=\lfloor M^{1-b}/100\rfloor$, $K^+=\max K_i$ y $\ell=\log M$, se tiene
\[
  K_i\ge90K,\quad K^+<\min_i p_i,\quad
  n^2/K^3\ll M^{5b-3},\quad n_0^{3/2}=o(M).
\]
Las desigualdades son eventuales. La unicidad del encuentro por pareja y la del primo que contiene dos sitios dados se siguen de $p_i p_j>M$. Uso la matriz $D$ de (2), con todas las incógnitas de las etiquetas supervivientes, incluso cuando se han borrado sitios. Los índices son los de $X_i$ antes de seleccionar marcas. El plano afín (3) se restringe inyectivamente a dos etiquetas distintas en cualquier característica, porque al menos uno de los dos pasos es invertible.

Reconstruí la entrada de [B-324, §1](../../packets/descuento_general/informe.md) y [B-333, §1](../../packets/rectas_digitos/informe.md). Del binomial central $\binom{2m}m\le4^m$ en escalas diádicas sale $\sum_{p\le x}\log p\ll x$, y de ahí $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En $\log(\lfloor x\rfloor!)$ se pierde $O(x)$ tanto por el redondeo en las primeras potencias como por las superiores, ya que $\sum_{k\ge2}\log k/(k(k-1))<\infty$. La integral de $\log t$ y la suma por partes dan $\sum_{p\le x}(\log p)/p=\log x+O(1)$ y $\sum_{x^u<p\le x^v}1/p=\log(v/u)+O_u(1/\log x)$ para $0<u<v\le1$ fijos. Por tanto $S=(\log(b/a)+o(1))M$ uniformemente.

En el intervalo original $[1,N]$, con $0<\tau<1/e$ fijo, recorro en orden decreciente los primos $N^\tau<p\le N$. Para $1/e<c<d<a/(1+a)$, cada anclaje $N^c<r\le N^d$ tiene longitud entera $M_r=N/r+O(1)$ y origen $z_r$. Los primos de $(M_r^a,M_r^b]$ preceden a $r$ pues $(1-d)a>d$. Si la clase original es $z_p\bmod p$, se descuentan los índices $1+(z_p-z_r)r^{-1}\bmod p$ entre $1$ y $M_r$. Contar la unión de todos los descuentos anteriores en cada fila posterior cobra exactamente el exceso $W$ al sumar sobre todas. Una densidad uniforme $\delta-o(1)$ para la franja daría $W/N\ge\delta\log(d/c)-o(1)$ con error de redondeos $O(N^{d-1})$. La capacidad total es $(-\log\tau+o(1))N$ y se obtiene una proporción de huecos al menos $1+\log\tau+\delta\log(d/c)-o(1)$. Para $\tau>\exp(-1-\delta\log(d/c))$ es positiva eventualmente. Extender una cobertura de corte superior y tomar el ínfimo de estas cotas respeta el extremo estricto del supremo en (4).

La serie de $e$ hasta orden ocho da $1/e<0{,}368$ y $1/(e-1)<0{,}584$, y $0{,}3685<0{,}584/1{,}584$. Con $e<11/4$, $\delta\le\log(b/a)<1/20$ y $\log(d/c)<1/32$. Incluso con el máximo descuento disponible aquí, el miembro derecho de (4) excede $(4/11)(1-1/640)=639/1760>0{,}36$.

### De (5) a (7)

Bajo $|U|=o(M)$ uso $w=\max((|U|+40n_0^{3/2})/M,1/\ell)$, $\eta=w^{1/4}$, $L=1/\eta$ y $R=\max(2,S)$. En (5) la penalización de entropía está entre cero y $\eta T/2$ para $T=\sum K_i$ de las filas activas. La minimalidad por inclusión de las marcas con potencial positivo da más de $(1-\eta)K_i$ marcas por fila y más de $L$ por sitio. Suprimir cualquiera de las filas o sitios por debajo de esos umbrales, incluida la igualdad, no disminuiría el potencial. Al extraer las filas completas de cada grupo y reiniciar, queda al detenerse $T\le2\sqrt w M$ y las uniones marcadas suman menos de $\eta S/L=o(M)$.

En un corte de masas $t,T-t$ los dos potenciales de las partes son no positivos. Restar ambos al inicial da el término $+LJ$ por los sitios a ambos lados, menos el coste de convexidad de $n^{3/2}$ y menos $\eta/(2\log R)$ por la diferencia de entropías. El término del lado menor en esta última diferencia es al menos $\min(t,T-t)\log2$. Así $J>2\beta\min(t,T-t)$ con $\beta=\eta\log2/(4L\log R)\gg\ell^{-3/2}$.

Al borrar hasta $\rho K$ etiquetas se retiran todos los sitios que tocaban en el grupo. Cada superviviente pierde por esto a lo sumo $\rho K$ sitios. El segundo paso pierde a lo sumo otras $\rho K_i$ marcas de esa fila en un conjunto común de sitios. Para valorar un corte posterior asigno las retiradas al lado de mayor **masa**. En el menor se perdieron a lo sumo $2\rho$ veces su masa en sitios. Si $\rho\le\beta/2$ queda (7). Un sitio que permanece conserva todas sus etiquetas marcadas, cada fila aún tiene al menos $10K$ marcas y necesita vecinos distintos, luego $n\ge10K$. La unión de varios borrados cuesta a lo sumo la suma de las cuotas, comprobando la cuota de sitios solo en las filas comunes. Son estas cuentas las que autorizan el nuevo tipo de borrado. B-333 (27) y (31) limitaban el número total de sitios.

## 2. Reconstrucción del argumento local

### Semillas, crecimiento y rango

En cada sitio de (7) doy dos flechas a cada etiqueta hacia las dos siguientes en un ciclo, con dos entrantes también. Para $h=\lfloor K^2/n\rfloor$ y $d=\lceil10n/K\rceil$ se tiene $h/d\to\infty$ y $d=o(\sqrt K)$. Si se eligen $r\ge d$ emisores, la suma de los grados de entrada $m_k$ es al menos $20rK$. La media de destinos compartidos sobre pares ordenados es al menos
\[
  \frac{20rK(20rK/n-1)}{r(r-1)}.
\]
Cada par solo puede compartir destinos en el mismo sitio en su única intersección, y allí a lo sumo dos. Aun restándolos la media supera $h$. Queda la arista de $H$ de §3 en toda parte de tamaño $d$. La primera ronda desde una arista determina al menos $h$ etiquetas por dos contactos distintos. Se divide por diferencias de índices de módulo entre $1$ y $K^+-1$. Si el cierre de tamaño $r\ge h$ fuese propio, cada etiqueta exterior aportaría a lo sumo un sitio al corte. Pero $J\ge\beta K\min(r,n-r)>n-r$, por $\beta Kh/n\to\infty$ y $\beta K\to\infty$. Así conocer la restricción a una arista determina toda solución, también en $q>K^+$. En particular ninguna solución adicional puede volverse afín en $d$ o más etiquetas de este sistema.

Para (8) se necesita una conclusión anterior al uso de los cortes de todo el grupo. En las cuatro rondas $P_e$ la restricción a las semillas ya es inyectiva, por construcción. De tener dimensión cuatro se podrían realizar por dos funciones adicionales las semillas $(x,0,0)$ y $(x,1,x)$ sobre $\mathbb Q$. En los $h$ destinos iniciales elijo $m_0\ge h/3$ con contactos distintos en cada semilla. Cada elegido impide a lo sumo otros dos. Dos de sus rectas en un plano incluirían en él ambas semillas, imposible.

Desde una capa de $m$ etiquetas retengo destinos con al menos $mK/n$ flechas. Cada uno recibe de al menos $mK/(2n)$ sitios, cantidad creciente incluso para $m=m_0$, por $K^3/n^2\to\infty$. Las flechas no retenidas cuestan a lo sumo $mK$ incidencias de partida. Quedan al menos $9mK$ con ambos destinos. Una etiqueta de partida da al menos $9K$ sitios distintos, luego la capa siguiente tiene tamaño $m'\ge K$ sin usar la hipótesis de dimensión cuatro.

Si un plano contiene $B$ etiquetas de la capa de partida, cada destino suyo en el plano recibe en al menos $mK/(2n)-B$ sitios desde fuera. Las fuentes exteriores envían al plano a lo sumo dos flechas cada una. Se obtiene un máximo de $8n/K$ destinos en el plano, primero con $B\le1$, después porque $m\ge K$ y $8n/K=o(K^2/n)$. Aun contando repeticiones, en la unión de ambas capas cada plano tiene $o(\sqrt K)$ etiquetas.

Rehice (9) según [B-333, §8.1](../../packets/rectas_digitos/informe.md) y su [dictamen, §2](../lectura_rectas333/informe.md). Para a lo sumo $m_*$ rectas se busca un polinomio de grado mínimo $D$ idénticamente nulo en los parámetros. Contar coeficientes en $\lceil3\sqrt{m_*}\rceil$ da $D\le4\sqrt{m_*}$. La minimalidad da una recta con gradiente $G$ no idénticamente nulo, en característica cero o prima $q>4\sqrt{m_*}$. En un triple liso las tres direcciones proyectivas distintas anulan la forma cuadrática hessiana en el plano tangente. Es por tanto la forma cero en ese plano. Polarizar da $G'\in\langle G\rangle$ por no degeneración del emparejamiento ambiente, incluso para normal isótropa. Más de $3D$ triples anulan idénticamente $G\wedge G'$ por el grado y los a lo sumo $D-1$ singulares. Los cocientes de componentes no nulas son constantes, ya que numerador y denominador reducidos dividen a sus propias derivadas y sus grados son menores que la característica cuando es positiva. El plano tangente queda fijo, los otros contribuyentes lisos están en él y cada recta distinta corta a la elegida una sola vez a lo sumo. Con máximo $\sqrt{m_*}$ por plano, eliminar esa etiqueta cuesta a lo sumo $13\sqrt{m_*}$ triples contados por sitios de la etiqueta. Se repite con el mismo $m_*$.

En la unión de capas uso $m_*=m+m'$. De cada recta repetida $r$ veces elimino las duplicaciones por sitio, de coste total a lo sumo $\binom r2$ por la unicidad del cruce. Una marca perdida destruye a lo sumo una incidencia de partida y otras dos por flechas entrantes. Con las marcas restantes un sitio que aún contribuye tiene $\nu\ge3$ y cuesta a lo sumo $3(\nu-2)$. Resulta $mK\ll(m+m')^{3/2}$. Como $m\le n=o(K^2)$, sigue $m'\gg(mK)^{2/3}$. Las capas desde $m_1\ge K$ darían $m_2\gg K^{4/3}$ y $m_3\gg K^{14/9}>n$, contradicción. La última capa entra en la cuarta ronda. Este argumento local utiliza la unicidad por parejas y los dos mínimos de marcas de (7), sin invocar expansión dentro de $P_e$.

### Rango modular del grupo

Con las dos soluciones afines y otras dos independientes sobre $\mathbb F_q$, $q>K^+$, las imágenes en tres dimensiones tienen primera coordenada $c_i+p_i t$. Puede haber una etiqueta puntual con $p_i=q$. Cada otra etiqueta separa sus sitios, incluso si es vertical. Un plano con $r\ge\sqrt n$ etiquetas dejaría a lo sumo $n-r$ sitios en el corte, pues se toman todas las etiquetas contenidas y la independencia impide $r=n$. Lo contradice (7) con $\beta K/\sqrt n\to\infty$. Retirar el eventual punto cuesta a lo sumo $n$ marcas y retirar las repeticiones de recta en cada sitio entero cuesta a lo sumo $n^{3/2}/2$. La prueba anterior con $m_*=n$ se aplica contando triples sobre cada etiqueta, sin identificar sitios distintos con igual imagen. Cada triple usa tres rectas distintas tras la poda local. Se tiene $4\sqrt n<K^+<q$. La conclusión $|E|\le2|U_E|+15n^{3/2}+n$ contradice $|E|\ge10nK$ y $|U_E|\le |E|/3$. Así se recupera el rango $\ge 2n-3$ de B-333 (32) en el nuevo dominio. Las matrices reducidas pueden perder rango respecto de $\mathbb Q$. Hasta aquí, si la dimensión racional es dos, la modular aún puede ser tres.

## 3. El certificado corto en dimensión dos

El punto delicado de (11) es demostrar que una dependencia comprobable en la unión de muchos conjuntos se puede forzar con solo dos caminos. Distingo tres pasos.

**Proyección de una consulta.** Fijo para toda etiqueta nueva de $P_e$ dos contactos con etiquetas de rondas anteriores. Un árbol de altura cuatro tiene como máximo quince nodos internos y se imponen como máximo treinta ecuaciones originales para leer los datos de una etiqueta a partir del par semilla. Al sustituir en las ecuaciones locales quedan formas en cuatro variables que se anulan en el plano (3). Su rango es a lo sumo dos. Selecciono una base de esas formas y guardo sus ecuaciones de procedencia y los cuatro árboles de sus extremos como máximo. Para consultar $m$ etiquetas bastan así
\[
                        30m+122
\]
ecuaciones. La proyección de sus soluciones sobre las consultadas y las semillas coincide con la de $V(P_e)$. Toda solución de lo registrado determina datos de semilla que satisfacen todas las formas reducidas y la interpolación da los valores registrados. En la otra dirección basta restringir una solución local. Al juntar registros solo hace falta la primera implicación. No se presupone que extensiones locales escogidas por separado coincidan en todas sus variables auxiliares.

Si un espacio local es bidimensional o su proyección sobre otra arista contenida tiene dimensión dos, esta consulta ya da el certificado para aquella arista. En el caso pendiente, cada $V(P_e)$ tiene dimensión tres y la restricción a cualquier arista contenida es inyectiva.

**Recorrido.** Se parte de un $P_{e_0}$. Si la reunión de los conjuntos ya incorporados tiene $r$ etiquetas, se escoge una lista maximal de referencias que aportan cada una al menos la mitad de sus etiquetas nuevas al añadirse. Hay a lo sumo $2r/K$. Cualquier conjunto restante se solapa en más de $K/2$ etiquetas con la reunión de la lista, luego en al menos $K^2/(4r)>d$ con una referencia. Así el solapamiento contiene una arista. Se asigna a una sola referencia para esta etapa.

Se añaden todos los $P_g$ con ambos extremos de $g$ en la unión de una referencia y los conjuntos asignados a ella. Una etiqueta todavía exterior no podía tocar esa unión en $d$ sitios distintos, pues sus $d$ vecinos distintos incluirían una arista que la incorporaría en la primera ronda. En el corte de la antigua reunión solo explican a lo sumo $(2r/K)d(n-r)$ sitios las etiquetas todavía exteriores. Al dividir por la menor masa original de las dos partes se obtiene
\[
  \frac{(2r/K)d(n-r)}{K\min(r,n-r)}
      \ll n^2/K^3=o(\beta).
\]
Cada otro sitio se carga a alguna etiqueta nueva. Por (7) la ganancia en masa es al menos $\beta/2$ veces la menor masa, como en (12). Hasta superar la mitad se usa $\log(1+\beta/2)\ge\beta/4$, después $-\log(1-\beta/2)\ge\beta/2$ para la masa que falta. Como $S=O(M)$ y las masas son enteras, la profundidad es $O(\beta^{-1}\ell)$.

**Una transición y el test final.** Para el nuevo $P_g$ parto de una sola referencia $P_e$. Para cada extremo de $g$ se lee directamente su valor y pendiente si pertenece a $P_e$, o se elige un intermedio asignado a $P_e$ y se consulta un par arista del solapamiento. El estado intermedio compatible con los datos del par es único si existe, por la inyectividad anterior. Igualmente los dos extremos de $g$ fijan un único estado en $P_g$ si existe. El dominio en $V(P_e)$ donde todas esas operaciones son posibles es un subespacio que contiene el plano afín. Si es propio, es precisamente el plano, con certificado en $e$ de coste acotado. Si es todo, la aplicación lineal al nuevo estado queda definida para cualquier entrada. No hace falta que sea invertible. Se pueden registrar la transición y sus semillas con a lo sumo cuatro consultas de diez etiquetas cada una, incluyendo los solapamientos, los extremos de $g$ y hasta dos lecturas finales.

Guardo una transición de entrada desde una referencia anterior para cada conjunto agregado. Elijo un único conjunto para leer cada etiqueta, el inicial para sus semillas. Si todos los datos así producidos satisfacen todas las ecuaciones para toda entrada en $V(P_{e_0})$, obtengo una aplicación inyectiva de un espacio tridimensional al núcleo global, pues se recuperan las semillas. Con dimensión global dos falla una ecuación para alguna entrada. Basta esa ecuación y los dos caminos de lectura desde la raíz, registrando explícitamente la consulta inicial aun si un camino es vacío. Los registros de transición se enlazan por las coordenadas de las semillas, que fijan el estado entero de cada conjunto. El subespacio admisible en la raíz es propio y contiene el plano. Este razonamiento impide que una ecuación no comprobada en una variable compartida obligue a abrir un árbol de caminos para el certificado. Queda el coste de (11), $O(\beta^{-1}\ell)=O(\ell^{5/2})$.

### De un menor a una lista simultánea

En el par certificado, la pertenencia al plano equivale a anular todos los menores de tres filas de la matriz de cuatro filas y tres columnas formada por la constante, la identidad y los datos del par. Son ecuaciones enteras lineales y las dos primeras columnas son independientes incluso en un primo propio. Al añadirlas a la matriz corta $D_0$ el rango racional $r$ no cambia. Todos los menores aumentados de orden $r+1$ se anulan también módulo cualquier primo. Si un menor $\Delta\ne0$ de orden $r$ de $D_0$ sobrevive, esas ecuaciones siguen siendo consecuencias. Para $q>K^+$ la interpolación desde la arista da la conclusión global. La norma de cada fila es $\le2M$ y $\log K^+\gg\ell$, así que
\[
       \log|\Delta|\le r\log(2M)\ll\ell^{7/2},
       \qquad \#\{q>K^+:q\mid\Delta\}\le B=O_{a,b}(\ell^{5/2}).
\]
$B$ puede ser común. El par y el menor pueden variar con el borrado.

Fijo $\delta_0=\ell^{-5}$. Si algún borrado de cuota $\beta/4$ deja dimensión racional tres, se realiza. Su tercera solución sigue fuera del plano sobre las etiquetas comunes a cualquier borrado adicional dentro de cuota total $\beta/2$, porque quedan $\ge10K>d$ etiquetas del sistema testigo. El máximo de tres ya está probado y reducir no aumenta el rango. En el otro caso la dimensión racional vale dos para todo borrado hasta $\beta/4$. De haber $B+1$ primos distintos con sendos borrados testigos de cuota $3\delta_0$ que elevan la dimensión modular, la unión cuesta a lo sumo $3(B+1)\delta_0=o(\beta)$. **La dimensión racional de esa unión aún es dos.** Cada tercera solución modular sobrevive por el mismo argumento de $d$ etiquetas aplicado en su sistema testigo. La unión violaría (13).

Las listas de este segundo caso, sobre $O(n_0/K)$ grupos, involucran $O(n_0B/K)=o(\delta_0 K)$ etiquetas en total, por $n_0/K^2\ll M^{3b-2}$. Se quitan esas etiquetas dondequiera que aparezcan, con los sitios afectados. Para cada grupo inicial $K_i\le2n$ por necesitar vecinos distintos en más de $K_i/2$ marcas. Retirar $\rho K$ etiquetas cuesta a lo sumo $2\rho Kn\le2\rho T$, y cada superviviente pierde a lo sumo $2\rho K_i$ marcas. De ahí (14) y la holgura para todo borrado final de cuota $\delta_0$. La lista común para un grupo sin esta selección se entiende en el caso estable de dimensión racional dos de §6.2. Si se eligió estabilizar una tercera solución, el rango se controla en el sistema así obtenido.

### Contenido de los menores

Tras suprimir $u_1$ el contenido de orden $2n-2$ de $D$ sigue siendo $g$, ya que la suma de las columnas de intercepto es cero. El núcleo racional queda generado por $(p_1,c_2-c_1,p_2,\ldots,c_n-c_1,p_n)$, primitivo por los pasos distintos. El vector de cofactores de una base de filas es un múltiplo entero de este generador por desarrollo y Bézout. Se asigna el múltiplo cero a cada selección dependiente. El máximo común divisor de los multiplicadores es $g$ y al omitir también $v_i$ se obtiene $p_i g$, con $p_j\nmid g$ por el rango modular. Esta es (15). Los factores $p_i$ corresponden a **distintas columnas omitidas**.

En la matriz en abscisa $D_x$ sí hay dos sumas nulas de columnas, una por tipo. Suprimiendo $A_1,B_1$ se conserva el contenido y sobre las demás columnas el cambio desde $D$ tiene determinante $\prod_{j\ne1}p_j$. Se obtiene $g\prod_jp_j$ en dimensión dos. Para la forma $B_i-B_j$ en abscisa, una combinación de las ecuaciones registradas da los pesos opuestos por sitio, suma cero por fila y momentos $1_{k=i}-1_{k=j}$ de B-333 (21), aquí sobre $\mathbb Q$. En índices se puede escoger una base de columnas que omita $v_i$ por la identidad. Al darle por valor el determinante básico y poner a cero las otras libres, Cramer y la igualdad forzada dan $p_i\mid\Delta_0$. Tras centrar en el primer índice usado por fila y dividir las columnas de pendientes por sus diámetros con mínimo uno, las normas de fila son $\le2$. Con rango $\le2h'-2$ se obtiene (16), como en B-333 (24). El número de ecuaciones de (11) no hace pequeño ese producto.

## 4. El contraste con clases independientes

Verifiqué también el §8 de B-337. Para $m=2,3$ anclas fijas y tramos fijos de longitud positiva, $N_j=\lambda_j M/p_{i_j}+O(1)$. Un visitante de paso $p$ ve residuos distintos en cada tramo. En la expansión por caracteres de la intersección de las listas de residuos, tras multiplicar cada frecuencia por su paso, la condición es $p\mid\sum_j u_j\prod_{l\ne j}p_{i_l}$. La frecuencia cero da $p^{1-m}\prod N_j$. Para entero no nulo hay $O(1)$ divisores de la franja. En $Q<p\le2Q$ el coste queda acotado por $O(Q^{1-m}(Q\log(2M))^m)$ al sumar los factores de progresión geométrica. Para entero nulo y frecuencias no todas cero, $p_{i_j}\mid u_j$ para cada $j$. Sumando en una coordenada no nula se paga $O(M^{b-a}\log(2M))$, en cada otra $O(M^{1-a})$. Incluyendo $p^{1-m}$ resulta por primo el exponente $b-a+(m-1)(1-2a)<0$ con margen fijo. Se justifica (18) en esta franja a partir del argumento de [B-330, §4](../../packets/vecinos_fijos/informe.md), sin asumir sus exponentes numéricos.

Con $k_r=M/p_r$ fijo al sortear la clase, la esperanza condicional de la suma de (17) se obtiene multiplicando por $k_r^{1-m}/p_r$. El principal es $(\log(b/a)+o(1))\prod N_j/M^{m-1}$, el error $O(M^{-(m-1)(1-b)}\ell^{m+1})$. Al dividir por la cota $M^{-(m-1)(1-b)}$ de un peso, el principal crece al menos como $M^{m-(2m-1)b}$. La independencia condicional de los visitantes y las cuerdas de $e^x,e^{-x}$ en $[0,1]$ dan colas exponenciales en la media reescalada, suficientes para unir los fallos de todas las anclas. Es esencial $3-5b>0$ para las ternas.

Condicionada una fila, en cada sitio su número de vecinos tiene media $s+o(1)$, segundo momento acotado y probabilidad de cero $e^{-s}+o(1)$, con $s=\log(b/a)>0$. Truncar a $\lceil5\ell\rceil$ afecta con probabilidad $o(1)$ a la familia completa, por la esperanza acotada de $e^{D(x)}$ y la unión en $M$ sitios. Cambiar una clase ajena modifica a lo sumo dos sitios y cuesta $O(\ell)$ en las sumas de cuadrados truncados. El argumento de esperanzas condicionales sucesivas da exponente de concentración $\gg K_i^2/(n_0\ell^2)\gg M^{2-3b}/\ell^2$. Esto prueba (19) simultáneamente. Cauchy limita a $O(\sqrt\rho K_i)$ los contactos perdidos al borrar $2\rho K_i$ sitios, incluso con elección posterior del borrado.

En (20), para cada $j$ fijo, la diferencia de las dos abscisas $x$ y la de $z,y$ dan un determinante de módulo $3/100$. Variar $j$ añade las diferencias de $1/10$ en $y$ y en $z$. El módulo total es $9/10^6>24\cdot4\cdot3\cdot10^{-9}$, suficiente para las cajas. Cada visitante se determina con dos contactos y el tercero impone una ecuación en las dos anclas restantes tras restar la primera. Resulta rango doce en los catorce coeficientes. El menor que se reduce se toma en índices. No se exige invertir el paso del visitante.

Para cada terna, superponer las cuatro particiones hasta su longitud mínima da peso $\asymp k_i k_j k_k/M^2$ y consume por visitante a lo sumo $k_r^{-2}$, pues las cajas son incompatibles para un mismo visitante. La masa total es $\asymp M$ y el peso perdido sumado sobre todos los primos $q>K^+$ es $O(M)$ por la cota $(2M)^{12}$ de cada menor. Solo $O_{a,b,\epsilon}(1)$ primos superan individualmente $\epsilon M$. Para los demás se omite además la posible ancla con paso $q$, de coste $O(K^+)$. Una retirada de visitante cuesta $O(K_r)$ al contar sus $O(K_r^3)$ ternas. Un superviviente pierde $O(\sqrt\rho K_r^3)$ ternas y $O(\sqrt\rho K_r)$ de peso, incluidas las afectadas por retirar anclas. Así se obtiene (22) porque $\rho K K^+=o(M)$.

Los anclajes conectados por pruebas supervivientes comparten ambos parámetros afines, pues su paso es invertible. Al sortear tres etiquetas con pesos proporcionales a $k_i$, repetir alguna cuesta $o(1)$. Si las dos primeras están en componentes distintas y las tres son distintas, se perdió toda la terna. De (21)–(22) la suma de cuadrados de masas normalizadas de componentes es $\ge1-O(\epsilon+\sqrt\rho)-o(1)$, lo cual da (23). Toda fila exterior superviviente tiene $\gg K_i$ sitios con vecinos supervivientes distintos. Cada vecino sin dos sitios de contacto con la componente grande contribuye $\gg1$ al peso de (24), pues aún toca $\gg K_r$ etiquetas de fuera, descontados su sitio con $i$ y el posible contacto con la componente. Aplicar (17) a pares de anclas acota la suma por $O(\epsilon+\sqrt\rho+o(1))K_i$. Fijando $\epsilon$ y luego $\rho_0$ suficientemente pequeños quedan dos contactos buenos en la fila exterior. Dos interpolaciones extienden la afinidad a todas las filas. Así la resistencia de dimensión dos admite una cuota fija incluso si cada fila tiene también muchos sitios simples.

## 5. Verticalidad y separación racional

En un grupo de dimensión tres, una etiqueta $i$ es vertical si **existe** una solución de (2) módulo $p_i$ con $v_i\ne0$. En el plano afín siempre se anula esa coordenada. El supuesto contrario para una etiqueta da una restricción sobre todos los contactos en un mismo cuerpo.

### Extracción de puntos de altura controlada

Sea $H$ el cociente entre las marcas de etiquetas no verticales y $|U_E|$ antes de los borrados opcionales. Para refutar (26) tendría que poder tomar $H\to\infty$. Entre esas etiquetas retiro filas con menos de la mitad de sus marcas iniciales en sitios de grado actual $>\sqrt H$. Cuando un sitio cae por debajo del umbral o lo alcanza puede pagar a lo sumo $\sqrt H$ retiradas posteriores. Se pierden a lo sumo $2\sqrt H |U_E|$ incidencias de filas enteras. Queda una familia no vacía, con al menos $10K$ marcas por fila al retener solo los sitios de grado $>\sqrt H$, pues las filas iniciales tenían $(1-o(1))K_i$ marcas.

En esa familia de $n'\le n$ etiquetas, las flechas y las cuatro rondas dan el par y su sistema local de dimensión a lo sumo tres. Aquí no se conoce el corte para la familia reducida. Vuelvo al grupo original donde el par, aun si cambian las flechas, tiene ya al menos $\lfloor K^2/n'\rfloor\ge h$ destinos con dos contactos distintos. Se propaga al grupo entero por (7). La restricción del espacio original tridimensional al sistema local es inyectiva y por tanto sobreyectiva. La ecuación independiente en las cuatro coordenadas semilla se calcula por árboles de profundidad cuatro. Cada operación usa enteros o diferencias de índices de tamaño a lo sumo $M$ y hay un número acotado de operaciones. Limpiar denominadores da coeficientes enteros de altura $M^{O(1)}$. Tomando un pivote no nulo se obtienen tres vectores independientes de esa altura. Alguno queda fuera del plano. Elijo su prolongación racional $f$ al grupo completo.

En las cuatro rondas las coordenadas duales
\[
           (B_j,A_j)=(v_j/p_j,\ u_j-c_jv_j/p_j)
\]
tienen representantes proyectivos enteros primitivos de altura $\le M^A$ con $A$ fijo. Fuera de las cuatro rondas solo se necesita que los $u_j,v_j$ estén en $\mathbb Z_{(q)}$ para todo $q>K^+$, por propagación desde las semillas enteras dividiendo por diferencias de índices. La primera transición entre capas suministra al menos $9K$ sitios distintos en una fila con destinos dentro del conjunto local. Una recta $f_j$ repetida en $\ge\sqrt n$ etiquetas del grupo original violaría (7), pues cada recta exterior solo podría cortarla una vez y $f$ no es afín global. Quito las repeticiones de la recta de partida. Dos destinos restantes elegidos en sitios distintos no pueden dar la misma recta, pues esta cortaría dos veces a la inicial. Quedan al menos $K$ puntos duales distintos.

Cada uno, digamos el de $j$, conserva al menos $10K$ sitios ricos en la familia reducida. Para cada vecino $i$ no vertical la reducción de $f$ da
\[
       A_j+c_iB_j=u_i+v_i t_i(x)=u_i \pmod{p_i}.
\]
En efecto, $p_j$ es invertible en este cuerpo y $x\equiv c_i$. El denominador de cada coordenada dual reducida de $j$ es primo a $p_i$. Su representante proyectivo primitivo tiene $Z$ invertible en ese primo. La recta homogénea $T_i=Y+c_iX-\bar u_i Z$ de (27) es común a los contactos con $i$. Una etiqueta vertical puede dar distintos valores de $u_i+v_i t_i(x)$, incluso uno distinto por sitio.

### La entrada sobre curvas y las excepciones

Para $0<\sigma<(3-5b)/4$ y $R_1=\lfloor\sqrt K M^{-\sigma}\rfloor$,
\[
 R_1^2 M^\sigma=o(K),\qquad R_1 K/n\gg M^{(3-5b)/2-\sigma}\longrightarrow\infty.
\]
Pongo $j(v)=\binom{v+2}2$ en grados no negativos y cero en los demás. Si hay rango $j(R_1)$ tomo un menor no nulo de ese orden. En otro caso una forma no nula da una curva de grado a lo sumo $R_1$ en la carta $Z=1$. Verifiqué la cuenta de [B-218, §§2–3 y apéndice](../../packets/incidencias_altas/informe.md) y su [revisión, §§2, 3.1 y 3.3](../lectura_incidencias/informe.md). Se usa la siguiente cota de puntos racionales, sin importar la estimación de terceros primos de la franja de B-218.

* Para una componente irreducible compleja de grado $d_1$ no proporcional a su conjugada, Bézout deja a lo sumo $d_1^2$ puntos reales. En el caso proporcional se normaliza a coeficientes reales.
* Para $k\ge2$ fijo y grado $d_1>k$, tomo $T=M^A$ y $\mu=j(k)$. Fuera de los ceros de $G_Y$, las derivadas de los monomios de grado $\le k$ en una gráfica $Y=f(X)$ se obtienen iterando $\partial_X-(G_X/G_Y)\partial_Y$. Para órdenes hasta $\mu$ los denominadores son potencias de $G_Y$ y los numeradores tienen grado $O_k(d_1)$. Lo mismo vale en los wronskianos iniciales. Ninguno se anula idénticamente en un arco, pues Bézout impide una dependencia de esos monomios y la eliminación en las series analíticas da órdenes iniciales distintos, con primer coeficiente del wronskiano proporcional a su Vandermonde.
* Se corta en el borde de la caja $[-T,T]^2$, en $G_Y=0$, en los ceros de los wronskianos y de las derivadas de $f$ hasta orden $\mu$ que no se anulan idénticamente. Hay $O_k(d_1^2)$ cortes. En un corte de multiplicidad $m$ como raíz de $G(x_0,Y)$ llegan a cada lado a lo sumo $m$ ramas por continuidad de las raíces. En cada fibra, la matriz de Sylvester de $G,G_Y$ tiene defecto de rango al menos la suma de $m-1$ por el divisor común en los polinomios especializados, incluso al caer el grado en $Y$. Su determinante no nulo, de grado $O(d_1^2)$ en $X$, se anula al menos en ese orden por multilinealidad. Esto limita la suma de las multiplicidades y da $O_k(d_1^2)$ arcos gráficos. En ellos $G_Y\ne0$, la proyección en $X$ es monótona y los extremos están entre los cortes por compacidad y continuación implícita.
* En cada arco los wronskianos iniciales no nulos permiten a lo sumo $\mu-1$ ceros en una combinación no trivial. Se divide por la primera función y se aplica Rolle a las derivadas de los otros cocientes, cuyos wronskianos iniciales son los anteriores divididos por potencias de la primera. A distancia al menos $h$ de los extremos, una diferencia de orden $l<\mu$ y paso $h/(2l)$ en el sentido de módulo creciente de $f^{(l)}$ da $|f^{(l)}|\ll_k T h^{-l}$ para $l\ge1$. Se usa signo y monotonía, por los cortes. La regla del producto da $O_k(T^k h^{-l})$ para los monomios.
* Las puntas de longitud $T^{-2}$ cuestan $O(1)$ abscisas racionales de altura $\le T$ por separación. En cada uno de los $O(\log(2T))$ tramos diádicos restantes de longitud $\le h$ y distancia a extremos $\ge h$, las diferencias divididas en un subintervalo de longitud $l$ acotan el determinante de $\mu$ evaluaciones por $O_k(T^{k\mu}(l/h)^{\mu(\mu-1)/2})$. Limpiar los dos denominadores en cada fila cuesta a lo sumo $T^{2k}$ por fila. Si $l/h\le c_k T^{-6k/(\mu-1)}$ con $c_k$ suficientemente pequeño, el determinante entero tendría módulo menor que uno y se anularía, imposible por la cota de ceros. Resulta $O_k(d_1^2 T^{12/(k+3)}\log(2T))$. Elijo $12A/(k+3)<\sigma$.

Así las componentes de grado grande cuestan $O(R_1^2 M^\sigma)=o(K)$ puntos en total. Si las de grado acotado tuviesen cada una a lo sumo $d_1 R_1$ puntos aportarían a lo sumo $R_1^2=o(K)$. En una componente de grado acotado con más puntos, Bézout identifica las relaciones de grados $d_1$ y $R_1$ con los múltiplos de su ecuación. En el primer grado los cofactores de una base de filas dan la forma primitiva entera $G$ de altura polinómica. En el segundo se obtiene un menor no nulo de orden $J=j(R_1)-j(R_1-d_1)$.

Para $d_1\ge2$ hay solo $O(1)$ primos de la franja con $T_i\mid G\bmod p_i$. En la expansión $G(X,h+tX,1)=\sum F_j(h,t)X^j$, los extremos $G(0,h,1)$ y $G(1,t,0)$ son no nulos por irreducibilidad y grado afín. Si uno es constante bastan sus divisores grandes. En otro caso hay a lo sumo $d_1^2$ parejas de raíces, en ninguna se anulan todos los $F_j$ por irreducibilidad. Una combinación entera de los $F_j$ con coeficientes entre cero y $d_1^2$ evita todas esas parejas por el recuento de puntos de cada hiperplano. Su resultante en $t$ con el último extremo es no nulo en las raíces del primero por la fórmula de producto. Tomando resultante en $h$ con el primero queda un entero no nulo de altura polinómica por tamaño fijo. Se pueden excluir los divisores grandes de los principales. Si al especializar baja el grado de la combinación, una raíz común modular aún anula el determinante de Sylvester porque anula su imagen. Un resultante interior constante se eleva al grado del primer extremo.

En grado uno una vertical primitiva conserva coeficiente de $Y$ nulo. Para $Y+\alpha X=\gamma Z$ se quitan los divisores grandes de denominadores. La coincidencia modular exige $x\equiv c_i\equiv\alpha\bmod p_i$ en el sitio original de la marca. Se descarta el posible sitio $x=\alpha$ completo. En cada otro sitio hay solo $O(1)$ primos de la franja dividiendo al numerador de $x-\alpha$. Quedan por punto al menos $K$ vecinos con pasos distintos por la multiplicidad creciente y la unicidad del encuentro por pareja. En el caso de rango pleno en el plano no se precisa esta poda.

### Valoración, selección final y pendientes

Sea $m_i$ el número de puntos de evaluación que conservan como vecino a $i$, y $F=\sum m_i\ge JK$. En el plano tomo $D_1=R_1+1$ y en la curva $D_1=d_1$. La multiplicación por $T_i^l$ es inyectiva en el cociente por $G$ reducido, por factorización única y la exclusión del factor $T_i$, aun con multiplicidades en la reducción. En grado $R_1$ su imagen tiene dimensión $j(R_1-l)-j(R_1-l-d_1)$ en la curva y $j(R_1-l)$ en el plano. Cada nivel pierde a lo sumo $D_1$ dimensiones.

Para cada primo se levanta una base adaptada con múltiplos enteros de potencias de un levantamiento de $T_i$, completándola en el espacio de todas las formas con múltiplos del **mismo** $G$ entero. El cambio tiene inversa sobre $\mathbb Z_{(p_i)}$. Las columnas añadidas se anulan exactamente al evaluar. Por Cauchy–Binet cada menor original en las $m_i$ filas es combinación sobre ese anillo de menores de la base adaptada. Esto evita presuponer que los monomios elegidos sobre los racionales continúen siendo base módulo $p_i$. La columna de nivel $l$ gana al menos $l$ factores en esas filas. Con $m_i=D_1q+r$, $0\le r<D_1$, Laplace por esas filas da
\[
 \operatorname{ord}_{p_i}\Delta\ \ge\
 \sum_{j=0}^{m_i-1}\lfloor j/D_1\rfloor
 =\frac{m_i^2}{2D_1}-\frac{m_i}2+\frac{r(D_1-r)}{2D_1}
 \ge \frac{m_i^2}{2D_1}-m_i .
\]
Se suman las valoraciones de un mismo determinante. El extremo inferior $a$ pesa el término cuadrático y el superior $b$ el lineal negativo. Cauchy y $|\Delta|\le J! M^{A R_1J}$ dan (29). Como $J/D_1\gg R_1$, se tendría a la vez $F/(nD_1)\gg R_1K/n\to\infty$ y $aF/(2nD_1)\le b+O(R_1/K)$. Queda la contradicción que prueba (26).

Al sumar (26), las no verticales tienen masa $o(M)$ por las longitudes casi completas y la suma de uniones. No se supone que quitarlas conserve los cortes. Se rehace (5) en cada grupo de dimensión tres sobre las marcas preexistentes de las verticales. Si $F_0$ es la masa de incidencias ausentes respecto de sus filas completas y $U_0$ la suma de las uniones previas, ambas son $o(M)$. Con $w$ del §9.4, la suma de masas de restos detenidos es a lo sumo $2(F_0+LU_0+40Ln_0^{3/2})/\eta=o(M)$. Los cortes vuelven a valer y las propiedades de los grupos de dimensión dos permanecen intactas.

Toda etiqueta superviviente conserva su testigo vertical módulo su paso por restricción a menos ecuaciones. Después de cada borrado autorizado da dimensión al menos tres en ese primo. Si hubiera dimensión racional dos, (13) tendría al menos $10K$ excepciones, imposible. El rango modular del §2 de esta revisión da dimensión exactamente tres en todo $q>K^+$. Si una solución adicional racional tuviera $v_i/p_i=v_j/p_j$, la forma $p_jv_i-p_iv_j$ se anularía en todo el espacio racional, por tener este dimensión tres y anularse ya en el plano afín. Los menores de la matriz ampliada y la conservación del rango transportan la forma a $p_i$. Como $p_j$ es invertible se anularía $v_i$ en toda solución modular, contradicción. La afirmación cubre **cada** solución fuera del plano y **cada** pareja.

En $p_i$ el cambio de abscisa a índice tiene núcleo de dimensión uno e imagen $v_i=0$. En dimensión dos esta condición ya se cumple en todo el núcleo de índices. En dimensión tres resta una libertad por verticalidad. En ambos casos $\dim\ker D_x=1+2=3$, como en (30). Por tanto, en dimensión racional tres ningún primo propio divide el contenido de orden $2n-3$ de $D_x$.

## 6. El límite para las ternas

Fijadas tres anclas distintas de un grupo final de dimensión tres, resto la primera función afín y llamo $A+By,C+Dz$ a las otras dos en sus contactos con un visitante. Se obtiene (20) en abscisas enteras y $BD(B-D)\ne0$. El sistema de las visitas sobre esas cuatro incógnitas tiene rango a lo sumo tres y entradas de módulo $\le M^2$. Resolver una base de filas por menores da una base racional con vectores enteros de altura polinómica. Una combinación con coeficientes en $\{0,1,2,3\}$ evita los tres hiperplanos propios de pendientes prohibidas, cada uno de los cuales cubre a lo sumo un cuarto de la cuadrícula. Esta solución auxiliar no requiere prolongación global.

Para $s_1=B-D$, al multiplicar (20) por $s_1$ y completar el producto resulta
\[
       (s_1y+A+Dx)(s_1z-Bx-C)=-(A+Bx)(C+Dx).
\]
Con $x$ fijo y miembro derecho no nulo hay $M^{o(1)}$ pares por la cota elemental de divisores de un entero de altura polinómica. Para cualquier $\xi>0$ los primos $\ge2^{1/\xi}$ cumplen $j+1\le p^{j\xi}$, los restantes cuestan una constante adicional. Si el miembro derecho se anula, se fija $y$ o se fija $z$. En ambos casos los contactos distintos de $x$ identifican a lo sumo un primo visitante por diferencia entera. Se obtiene (31) permutando las anclas.

Para (32) cada visitante $r$ admite $\gg k_r^3$ ternas ordenadas de sitios distintos y después al menos $(L_0-1)^3$ elecciones de etiquetas vecinas, distintas entre sí por unicidad de la intersección. La terna de etiquetas y $r$ recuperan los sitios. El peso es $k_r^{-2}$ y la suma de $k_r$ retenida es $\asymp M$, de donde $\sum T_{ijk}\gg L_0^3 M$. En filas de longitud comparable con $K$, la cota por terna de (31) permite peso $M^{o(1)}/K$, muy por encima de $K^3/M^2$ en (17). Allí la comparación con el recuento de clases disponibles de (18) pasa por independencia. No se puede transferir a la elección libre de una misma clase por visitante en todas sus ternas. En dimensión dos ni siquiera están disponibles las tres pendientes de (31).

**Primer paso siguiente.** En dimensión tres, medir simultáneamente en las ternas de una misma fila el peso que sobrevive a los divisores de la identidad anterior. Hay un filtro exacto para ese ensayo. Escribiendo $y-x=p_r g u$, $z-x=p_r g v$ con $g>0$ y $\gcd(u,v)=1$, se obtiene
\[
    (A+Bx)v-(C+Dx)u+(B-D)p_rg\,uv=0 .
\]
En particular $u\mid A+Bx$ y $v\mid C+Dx$. La cuestión pendiente es si, al exigir que el paso $p_r$ y la clase de $x$ sean comunes a todas esas elecciones, se obtiene un tope agregado $O(M)$ después de una poda que deje masa $\gg M$ y grado mínimo creciente. Acotar por separado los divisores para un solo $x$ ya está cubierto por (31). En dimensión dos queda además la propuesta del §10.2 del autor de medir las cuaternas de rango cuatro con sitios disjuntos. Ninguno de esos topes está probado.

## 7. Control independiente y falsaciones

Mi [programa](control.py) usa aritmética entera, racional y modular. Tomé $M=1000$ y numeré desde cero las ocho filas completas
\[
 (p_i,c_i)=(59,43),(41,23),(73,63),(47,26),(71,2),(61,22),(83,83),(37,25).
\]
Tienen $K^+=27<37$, pasos primos distintos y a lo sumo un encuentro por pareja. Para el ensayo algebraico marco solo los dos extremos de cada encuentro especificado. Los ejemplos no cumplen las hipótesis asintóticas de (7) ni pretenden representar toda la franja. Comprueban las implicaciones de álgebra lineal y varias extensiones falsas.

* **Dos caminos.** Sea $T$ el conjunto de las trece parejas $i<j$ con $j-i\le2$. Añado alternativamente las parejas $A=(0,7)$ en $987$ y $B=(2,7)$ en $136$. Partiendo de la fila 4 nula y la fila 5 de pendiente uno en su índice y valor cero en el cruce con 4, interpolo $3,6,2,7,1,0$. Los residuos en $A,B$ son $119351/528$ y $-2627/11$. El sistema $T\cup\{A\}$ fuerza la afinidad en $4,5$. Quitar solo el enlace $(0,2)$ del camino izquierdo o solo $(5,7)$ del derecho deja libres las pendientes relativas del par.
* **Borrados.** En $T\cup\{A,B\}$ hay quince sitios distintos. Por producto exterior calculé todos los menores de orden catorce para cada elección de catorce ecuaciones, tanto en índices como en abscisas. Todas dan dimensión racional dos. El contenido en índices del sistema entero es uno. Al quitar $A$ da $1776$ y al quitar $B$ da $1681=41^2$. Para cada omisión el contenido en abscisas es el de índices por $\prod p_i$. Sobre los primos propios, en siete de las quince omisiones la dimensión aumenta de dos a tres. El 37 aparece al quitar cualquiera de $515,574,720,966,987$, el 41 al quitar $136$ y el 71 al quitar $73$. Es incorrecto deducir la lista de todos los borrados solo del contenido sin borrar. Al retirar a la vez $A,B$ queda $T$, de dimensión racional tres. Esto distingue la estabilidad de la unión exigida en §6.2.
* **Verticalidad.** En los tres sistemas siguientes la dimensión en índices es tres sobre $\mathbb Q$ y en los ocho primos propios. Verifiqué la imagen de $v_i$ en cada núcleo modular, el número de valores de $A_j+c_iB_j$ en sus contactos y la dimensión de $D_x$. La igualdad de dos pendientes racionales se decide comparándolas en una base entera o racional completa.

| Sistema | Etiquetas verticales | Parejas forzadas a igual pendiente |
|---|---|---|
| $T$ | Las ocho | 0 |
| Sustituir en $T$ la pareja $(4,6)$ por $(1,4)$ | 6 y 7 | 15 |
| Sustituir en $T$ las parejas $(0,1),(2,3)$ por $(0,7),(1,7)$ | Todas salvo 0 | 0 |

El segundo caso distingue la hipótesis de verticalidad de la mera conservación de rango. El tercero descarta también el recíproco de la implicación de separación de pendientes en estos sistemas finitos.

* **Valoración.** En el plano usé grado tres y la rejilla $(x,x+13y)$ para $x,y\ge0$ enteros, $x+y\le3$. El orden en 13 del determinante es diez. En grado cinco sobre cónicas se tienen once columnas y la suma de niveles $\sum_{j=0}^{10}\lfloor j/2\rfloor=25$. En $Y^2=XZ$ tomé $(t^2,t,1)$ con $t=13\lfloor j/2\rfloor+(j\bmod2)$ y $T_i=Y-X$. El orden es exactamente 25. En $Y^2=13XZ$ los puntos $(13t^2,13t,1)$ para $1\le t\le11$ satisfacen la misma congruencia y la reducción tiene un factor doble ajeno a $T_i$. Dos bases racionales de monomios dan órdenes 30 y 40. Para $XY=13Z^2$ los puntos $(t^2,13,t)$ en el mismo intervalo reducen a $Y=0$, ahora **factor** de la reducción. El orden es 15, menor incluso que $11^2/4-11$. Eliminar la condición sobre el factor invalida (28).
* **Visitas.** Para distinguir ternas en sitios separados de ternas con repetición cambié solo $c_2$ a $4$, dando una concurrencia en $515$. Con todas las clases completas, multiplicando los pesos por $M^2$, se obtiene $457380$ para tres sitios distintos y $508524$ al permitir repeticiones. La suma de medias al variar por turno la clase de cada visitante, fijadas las otras filas y permitidas repeticiones, da $185502$. La comprobé por intersección de listas de residuos y por enumeración de clases. Es una media condicional por visitante.

Las mutaciones suprimen un enlace, calculan la lista sin considerar borrados, omiten $v_i t_i$ en una etiqueta vertical, aceptan una componente modular prohibida o permiten repeticiones de sitio. Cada una debe fallar por la causa correspondiente. Los ensayos finitos discriminan esas operaciones. La prueba general se apoya en los argumentos anteriores.

## 8. Procedencia y reproducción

Reserva `2e7877925e12f7c1a750ef47609df58fd94b60ea` y copia de lectura `7c12a441e003e5af0c2786759815662de8c68717` en `r20/lectura_rigidez337`, versiones de estado, prioridad y catálogo 138/15/291. La diferencia entre ambas afecta solo al catálogo. La versión de autor `340457d62356d409e28fb97de06d19c997ade5e7`, versiones 135/15/285, da las mismas huellas para el informe y su verificador. En el cotejo con `main` en `268a1573338e292fb77de18b86e472a79a82e7fe`, versiones 138/15/294, no habían cambiado las fuentes matemáticas ni los programas cotejados. Sin remoto configurado.

Leí las instrucciones de entrada, estado, obstáculo, ficha, reserva y relevo, con consulta dirigida del diario e intentos. Lectura completa del informe de B-337 y su verificador. En los antecedentes la lectura fue parcial y cubrió las demostraciones utilizadas de B-333 §§1, 6–9, B-324 §1, B-330 §§1 y 4, B-218 §§2–3 y apéndice de puntos racionales, además de las secciones pertinentes de los dictámenes de B-333 y B-218. El plano tangente sigue las ideas de Guth y Katz y de Elekes, Kaplan y Sharir expuestas en B-333. La valoración sigue la adaptación de Xu en B-218 y la cuenta de curvas usa el argumento del apéndice allí atribuido a Binyamini, Cluckers y Novikov. No requiero los teoremas externos completos de esas publicaciones. No se ejecutó Lean. Esta revisión comprende prueba escrita y controles de cálculo.

| Fuente | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/nucleo_rigido/informe.md` | `4019ebbb555a11b634467cd282e20577d0d7ca0ddcf4ad82e02005f1e5364eaf` |
| `research/packets/nucleo_rigido/verificar.py` | `9a54d34e0760ff19b8ad2b7b5a4b1708fe5051aac7c7fd39e517cdbd9dd3696e` |
| `research/packets/rectas_digitos/informe.md` | `f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067` |
| `research/packets/rectas_digitos/alcance.md` | `054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d` |
| `research/reviews/lectura_rectas333/informe.md` | `2d796eb9ae13890f6d29d1d72e521a1a072e784b06264eb327929e579dd30a64` |
| `research/packets/descuento_general/alcance.md` | `c8a68a4cbb627fd143c4c30e4dd15018886f9bfbfd103057f8fab66cdc0fb3ed` |
| `research/packets/descuento_general/informe.md` | `f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349` |
| `research/packets/vecinos_fijos/informe.md` | `08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4` |
| `research/packets/incidencias_altas/alcance.md` | `696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4` |
| `research/packets/incidencias_altas/informe.md` | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| `research/reviews/lectura_incidencias/informe.md` | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| `research/reviews/lectura_rigidez337/control.py` | `3578010ba359468d2f29008d85fda0a2cb4ba1b853174e87b2d3c2942baf9a8f` |

Linux x86_64, Python 3.12.14 y Git 2.56.1. Comandos desde la raíz de la copia. Las cuatro variantes por programa se lanzaron con `subprocess.run`, tiempo máximo de pared de 7 segundos, límite de CPU de 7 segundos y de espacio de direcciones de 2 000 000 000 bytes. Se comprobaron códigos, errores y coincidencia de los bytes de salida al optimizar.

```sh
git status --short
git remote -v
git rev-parse HEAD
git rev-parse main
git show 340457d62356d409e28fb97de06d19c997ade5e7:research/packets/nucleo_rigido/informe.md | sha256sum
git show 340457d62356d409e28fb97de06d19c997ade5e7:research/packets/nucleo_rigido/verificar.py | sha256sum
for f in research/packets/{nucleo_rigido,rectas_digitos,descuento_general,vecinos_fijos,incidencias_altas}/verificar.py research/reviews/{lectura_rectas333,lectura_descuento324,lectura_incidencias,lectura_rigidez337}/control.py
do
  sha256sum "$f"
  python3 -B "$f"
  python3 -B -O "$f"
  python3 -B "$f" --self-test
  python3 -B -O "$f" --self-test
done
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_rigidez337/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_rigidez337/control.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
```

Las 36 ejecuciones dieron código 0 con `CONTROL_OK` o código 10 con `VIOLATION:` en `--self-test`. La salida de errores quedó vacía. Las huellas del programa y ambas salidas de cada uno de los ocho controles previos coinciden con la tabla del §11 de B-337. El mayor tiempo individual observado fue 2,218 s y el del control propio 0,558 s. Salidas de B-337 y de esta revisión, en ese orden.

```text
CONTROL_OK 9/1000000 (124, (31,)) ((3, 3, 2), 170) (2730, 1875) ('1/64', 2) (6, 1, 0, 0) (384, 75)
VIOLATION: cajas, índice, enlace, sitio, peso, verticalidad, factor
CONTROL_OK ('119351/528', '-2627/11') (1, 1776, 1681, (37, 41, 71)) ((8, 0), (2, 15), (7, 0)) (10, 25, 30, 40, 15) (457380, 508524, 185502)
VIOLATION: camino, borrado, vertical, factor, repetición
```

SHA-256 de las dos salidas propias con salto final, `68afe3704ddec7fe7314d17a15a09e1134425a37fd5291d72df7165b35b70f7e` y `73dc1215bb836964ea46fa4d9298cc0208fb4d9978a49f38d3307a6001096328`. El control de blancos de Git terminó sin diagnóstico. Cada comparación con el fichero vacío devuelve 1 por la existencia de diferencias, sin diagnóstico de blancos. El control público de la copia devolvió `3002 archivos, 515 módulos, 310 lemas y objetivos, 198 investigaciones y 4 reservas. Control local OK.`
