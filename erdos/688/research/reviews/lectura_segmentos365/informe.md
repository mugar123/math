# B-365 · Revisión de los segmentos a escala propia

Codex, revisión independiente `lectura_segmentos365`, lote 286, 28 de diciembre de 2026 UTC. He reconstruido los §§1–13 y (1)–(38) del [informe de `segmentos_propios`](../../packets/segmentos_propios/informe.md), incluido su [control](../../packets/segmentos_propios/verificar.py). Las referencias sin atribución son a esa versión.

**Dictamen favorable como prueba escrita en los dominios de la tabla de §1.1 y de §1.2.** También es favorable para (A) del [anexo A de la lectura de B-359](../lectura_arcos359/informe.md) y su sustitución en (15)–(16) de [B-359](../../packets/arcos_incidencias/informe.md). Doy una precisión en §8 de esta revisión sobre el cambio de $L$ a $L_*$ de §11.6. La pérdida de cruces entre grupos racionales que se deduce directamente en esa variante es $o(L_*M)$. La conclusión principal pide esa escala. Si se pretende conservar además la consecuencia auxiliar $o(M)$ de §10.2 para esos grupos, hay que justificar un paso más. Distingo abajo el ajuste de la prueba de autor.

La parte condicional de §11.3 **no exhibe una unión escasa**. Para una cuota fija de encuentros la multiplicidad mínima que fuerza ese ejemplo puede depender de la cuota. La retención de §11.4 puede depender de $\epsilon$ y el levantamiento se puede volver a elegir. El gasto de información de (7) incluye la lista de parejas, las tres direcciones y los testigos. La exclusión de la configuración original y el margen constante para el #688 siguen abiertos.

## 1. Hipótesis y ensayo de falsación

Fijo $a=0.582$, $b=0.5821$ exactos y una sucesión de enteros $M\to\infty$. Uso todas las clases $X_p=[1,M]\cap(c_p+p\mathbb Z)$, una sola por cada primo $M^a<p\le M^b$, con $1\le c_p\le p$. Pongo $U=\bigcup X_p$, $d(x)=\sum_p1_{X_p}(x)$ y $J=\sum_x\binom{d(x)}2$. La selección parte de $|U|=o(M)$. Se escribe
\[
 K_p=M/p,\quad T_p=H_p=\sqrt{K_p},\quad R_p=pT_p,\quad
 K_-=M^{1-b},\quad H_-=\sqrt{K_-},\quad H_+=M^{(1-a)/2},
 \qquad L=\left\lfloor\min(M^{0.0001},\sqrt{M/|U|})\right\rfloor.
\]
Así $L\to\infty$, $L|U|=o(M)$, sin tasa prescrita. Las cotas son eventuales y uniformes en las clases con las constantes fijas indicadas en cada variante. Como $pq>M$, una pareja de etiquetas comparte a lo sumo un sitio.

Intenté hacer fallar (8) con vecinos del mismo residuo, (18) con muchas rectas por un extremo, (23) y (26) con módulos solapados y representantes fuera de la base, y (36) con repeticiones a ambos lados de un corte diádico. En la variante final comprobé por separado qué pérdidas se pueden dividir por $M$. El criterio de cierre fue reconstruir cada implicación hasta (38) y el traslado de §12, o localizar el primer paso que necesitara una corrección y delimitar su efecto.

## 2. Del anexo A a la retirada inicial

**Sexto momento.** Sean $N\le 2LM/p$ vecinos primos distintos de $p$ y distintos entre sí, $u,v$ unidades módulo $p$, $B=\lfloor2M^{0.2085}\rfloor$ en B-359 o $B=\lfloor2H_+\rfloor$ aquí. En ambos casos $B<p<B^3$ eventualmente. Para $A_\chi=\sum_q\chi(q)$, $V_\chi=\sum_{1\le j\le B}\chi(j)$, la media sobre **todos** los caracteres de las unidades da por ortogonalidad la cuenta de $uqj\equiv vq'j'$ con la fase de $u/v$. Al quitar la fase y aplicar Hölder con exponentes $3/2,3$ a $|A|^{4/3}$ y $|A|^{2/3}|V|^2$ obtengo
\[
 \#^3\le(\mathbb E|A|^2)^2 N^2\mathbb E|V|^6,\qquad
 \mathbb E|A|^2\le N(1+M^{b-a}).
\]
La última cota cuenta los vecinos del mismo residuo. Para una terna ordenada de producto $w$ hay a lo sumo $1+B^3/p$ **valores** $w'\in[1,B^3]$ congruentes a $w$. Cada uno admite a lo sumo $\tau(w')^2$ descomposiciones. Uniformemente para alturas polinómicas $\tau(w')=M^{o(1)}$, pues para cualquier $\sigma>0$ el factor $k+1$ del primo $l$ se absorbe en $l^{\sigma k}$ salvo en finitos primos, con cociente acotado para cada uno. Así $\mathbb E|V|^6\ll B^6M^{o(1)}/p$. Si $N>0$, al dividir por $(NB^2)^3$ queda $N(1+M^{b-a})^2M^{o(1)}/p$. El exponente después de la raíz cúbica es
\[
 (1+0.0001-2a+2(b-a))/3=-1637/30000<-0.054 .
\]
Para $N=0$ la cuenta se anula. Esto prueba (8) y (A). [B-330 §2.2](../../packets/vecinos_fijos/informe.md) inspira la cuenta, pero su intervalo desplazado y la condición $p^2\le h^3$ de aquel sexto momento no son entradas aquí. No se requiere Burgess.

**Enlace exacto.** Coincidir dos factores en la etiqueta $p$ da determinantes firmados $u\ell,v\ell$. Su eliminación y la unidad $h_p\bmod s_p$ dan
\[
 vqt_q-uq't_{q'}=jpt_p.
\]
No puede ser cero porque $q\nmid u q't_{q'}$. Dados los vecinos, los dos multiplicadores y los tres coeficientes con signo, queda fijado $t_p$. En B-359 los tres coeficientes cuestan $O(E^3)$, la medida por una arista a pasos fijos es $O(D/M)$, y al cobrar los pesos cuesta además $T_+^2/T_-^2$. El exponente adicional $3(0.0001)+2(b-a)=0.0005$ deja margen en (16) de B-359. En (17) de B-365 los cofactores son $\le M^{0.0011}$ y $|j|\ll M^{0.0011+(b-a)/2}<M^{0.002}$. Para $N_p$ vecinos en (12) el coste esperado es
\[
 \ll N_p H_+^2 M^{-0.054+0.006} M^{b-1}
       =N_p M^{-0.0479}.
\]
Se pueden quitar ambas aristas de cada repetición en toda la etiqueta. No se pagó otro $T_p$. La separación por posiciones de B-359 §6.2 se abandona deliberadamente al pedir grado creciente en una incidencia.

## 3. Activación y dos masas en un único levantamiento

**Escalas.** El binomial central da $\sum_{l\le z}\log l\ll z$ sobre primos por suma diádica, y separando en $\sqrt z$ da $\pi(z)\ll z/\log z$. En $\log(\lfloor z\rfloor!)$ los pisos de las primeras potencias cuestan $O(z)$ y las superiores a lo sumo $z\sum_{j\ge2}\log(j)/(j(j-1))$. Así $\sum_{l\le z}(\log l)/l=\log z+O(1)$. Al sumar por partes, el error en los recíprocos de $(M^\alpha,M^\beta]$ es $O(1/(\alpha\log M))$ uniformemente para exponentes en un compacto positivo, aun móviles. Esto justifica (9) en los cortes de §11. En un intervalo de longitud $\tau M+O(1)$ hay $(\tau\log(b/a)+o(1))M$ incidencias por el error $O(1)$ por primo. Por Cauchy $2J+\sum d\ge(\sum d)^2/|U|$, de donde (10), $J\gg L^2M$ y $M=o(J)$.

**Pasos enteros.** Con $c=1/1000$, dos fracciones reducidas de pasos $pt,pt'$ en (2) distan al menos $1/(ptt')>1/(4M)>2c/M$ si difieren. Dos etiquetas no repiten denominador porque los pasos son menores que $M$. En (11) hay tres representantes de $hu\equiv-1\bmod t$ en $[100t,103t)$. Los $k$ se suceden en pasos de $h$ y a lo sumo dos quedan prohibidos módulo $p$. De $tk-hu=1$ salen la primitividad de $(u,k),(u+t,k+h)$ y la de los dos pasos del plano al excluir $p\mid k(k+h)$. Sus pendientes se apartan de $h/(pt)$ a lo sumo $1/(ptu)\le0.01/M$. Los extremos $0,1$ quedan fuera por la distancia $\ge1/(pt)$ de la primera pendiente.

En un sitio seguro de fase en $[0.02,0.98]$ el cambio acumulado de fase en toda la clase módulo el paso es $\le0.011$. Se levanta la clase completa por $y(x)=\lfloor\theta x+\rho\rfloor$, con (3) y longitud $\asymp H_p$. La unidad $h\bmod s$ separa términos de segmentos distintos. La malla de los primeros $t$ índices tiene paso $1/t$ antes del error $\le c$ en todo el segmento primario. Así queda una proporción fija de sitios seguros aun con $\rho$ fijo. Si $(s_p,s_q)=1$, el determinante es unidad en ambos pasos. Los menores de las dos ternas $(h,w,s)$ son, salvo signos, $d_{pq},x d_{pq},y(x)d_{pq}$, por $w=xh-y(x)s$. Salen el contenido y las congruencias de (4).

**Grafo previo de tamaño $LM$.** En el tramo central los sitios de grado $<2L$ cuestan $\le2L|U|=o(M)$ incidencias. El orden cíclico da grado $2\lfloor L/2\rfloor$ sin repeticiones de pareja, con (12). Para una arista orientada en (13), $D_{pq}=\sqrt{pq}$ y $d=j\ell$ con $M^{0.581}<\ell\le M^{0.5815}$. El intervalo del cofactor tiene longitud $\gg M^{0.0005}$. El primo es único, mayor que los multiplicadores y menor que las dos etiquetas. Se pide coprimalidad dos a dos de $t,t',j$. Para primos hasta un corte fijo la proporción tiende al producto de $1-3/l^2+2/l^3$, de límite positivo. La cola cuesta $O(\sum_{l>B}l^{-2})$ por la razón entre extremo superior y longitud de cada intervalo. Sumando con (9) hay $\gg T_pT_q D_{pq}$ ternas.

Cada terna fija $h\equiv d(s')^{-1}\bmod s$ y $h'=(hs'-d)/s$, ambos reducidos e interiores ya que $0<d<s'$. El solape es $\ge3c/(2M)$ y no toca los extremos del círculo. Los intervalos son disjuntos para la misma pareja por unicidad en cada etiqueta. Como $T_pT_qD_{pq}=M$, resulta una cota positiva uniforme. Con ambos multiplicadores fijados hay $O(D_{pq})$ posibles determinantes, lo que da la medida usada en §2 de esta lectura.

**Grafo de todas las parejas.** En (14) los signos opuestos dan $d_{pq}$ entre $(c/32)D_{pq}$ y $(c/4)D_{pq}$ por el rango de $s_ps_q$. Para cualquier lista previa de multiplicadores, la longitud $c/(64M)$ por fracción reducida da la media de (15). Al quitar la reducción por Möbius, para un divisor $g\mid s$ se obtiene un intervalo de longitud $(s/g)c/(64M)$ en $(s/g)\theta$ módulo uno. Es lícito contar en el círculo porque los restos cero se cancelan. Condicionando en esa coordenada, la segunda se reparte en una malla de $(s/g)/\gcd(s/g,s'/g')$ puntos. El error integrado es $O(\gcd(s/g,s'/g')/M)\ll\gcd(t,t')/M$. La suma de los últimos máximos comunes divisores es $O(T_pT_q\log M)$ por suma de divisores comunes. Los factores de divisores cuestan $M^{o(1)}$. Da la covarianza $O(M^{-a+o(1)})$ para etiquetas distintas, incluso cambiando los signos.

Con corte fijo $B_0$ se permiten solo $t$ sin primo $\le B_0$. La proporción es $\gg1/\log B_0$ por el producto de $1-1/l$ y (9). La pérdida media en $\varphi(t)/t$ por los demás primos es $O(1/B_0)$. Así la media por signo es $\gg1/\log B_0$ para $M$ suficientemente grande en función del corte. En cada sitio con $d\ge L$ la varianza dividida por $d^2$ es $O(1/L+M^{-a+o(1)})$. Chebyshev y Markov, con pesos $d^2$, dejan peso excepcional $o(J)$ en probabilidad. El coste de $d<L$ es $O(LM)=o(J)$.

Hay que preservar una cuota fija al llevar a cero el riesgo. Para $B_0<l\le B$ con $B$ fijo se aplica la misma concentración a las listas de múltiplos de $l$. Los productos de las dos cuentas por signo cuestan en total $O(J/B_0)+o_B(J)$ en probabilidad. Se elige $B_0$ para absorberlo frente a $J/\log^2 B_0$. En la cola $l>B$ las medias cuestan $O(1/l)$ por etiqueta y la suma de las covarianzas por pareja es $O(H_+M^{-a+o(1)})=o(1)$. Por Markov el límite superior del riesgo de perder la cuota restante es $O(\log^2 B_0/B)$ para cada $B$. Al hacer crecer $B$ se prueba la cuota $\gg J$ con probabilidad $1-o(1)$. Se usaron covarianzas por parejas y ninguna hipótesis de independencia en los sitios.

## 4. Caja, concurrencias y podas

**Caja común.** Para $\Phi_\theta(x,y)=(x/\sqrt M,\sqrt M(y-\theta x))$, un mínimo $<1/E$ exige $0<|x|<\sqrt M/E$ y $\|x\theta\|<1/(E\sqrt M)$. El riesgo es $O(E^{-2})$. Completando un vector mínimo a base y reduciendo la segunda columna, las dos componentes de esta tienen módulos $\le\lambda/2$ y $1/\lambda$, luego $3\lambda^4\le4$. La base y su inversa valen $O(E)$ entrada por entrada fuera de la excepción. Tomar coordenadas en ella después de $\Phi_\theta$ es un cambio entero unimodular. Las normas antes del cambio de coordenadas son $O(\sqrt M)$ y $O(\sqrt p)$ para puntos y pasos. En particular, si $r$ divide las dos coordenadas de una diferencia entre puntos de abscisas distintas, divide un vector entero no nulo de norma $O(E\sqrt M)=o(r)$, contradicción. Esto es (16).

**Listas fijas de §6.** Para $p,q$ fijos tomo los vecinos comunes $r$ en la referencia anterior al arco. Con $a_r=x_{pr}, b_r=x_{qr}, n_r=b_r-a_r\ne0$, $m_r=y(b_r)-y(a_r)$, cada $|n_r|$ identifica $r$ y $r\nmid m_r$ por (16). Las pendientes son distintas. En $m_r X-n_rY=m_ra_r-n_r y(a_r)$ el término independiente y el determinante de dos rectas son $O(M)$ por el error $\le1$ de las diferencias respecto a la pendiente $\theta$. En el determinante con otra recta sobrevive módulo $r$ el producto de $m_r$ por el otro salto. Luego la abscisa reducida $z=A_z/D_z$ de una intersección cumple $|A_z|\ll M^2$, $1\le D_z\ll M$ y (19) con cada $r$ concurrente. Seis índices comunes determinan una única abscisa, pues $6a>3$ y el producto divide la diferencia cruzada de los dos racionales. Para una lista de longitud $m\ge M^{0.2}$ y $\delta=M^{-0.003}$, las abscisas compatibles con $\delta m$ índices son $O(\delta^{-6})$ por la cuenta de subconjuntos de seis. Se pueden enumerar antes de conocer $\theta,\rho$.

Fijado $z$ excluyo $u_r=(z-a_r)/n_r=0,1$. Para (20) uso $B=M^{0.03}$ y separo tres casos.

1. Si $|u_r|>B$, condiciono en $\{\theta n_s\}$. Cada error $m_i-\theta n_i$ tiene a lo sumo dos valores dada la parte fraccionaria. La igualdad de ordenadas implica $|u_r(m_r-\theta n_r)-u_s(m_s-\theta n_s)|\le1$. Para $\{\theta n_r\}$ quedan a lo sumo cuatro intervalos de ancho $2/B$. Su malla condicionada tiene $|n_s|/\gcd(n_r,n_s)\ge s$ puntos. El coste es $O(1/B)$ con $\rho$ libre.
2. Con $|u_r|\le B$ y denominador $\le B$ hay $O(B^3)$ fracciones $A/D$. Para una de ellas $(D-A)a_r+A b_r=Dz$. Restando dos igualdades, $p\mid A(b_r-b_s)$. Se tiene $0<|A|\le B^2<p$ y $q\mid b_r-b_s$, por lo que $b_r=b_s$ y después $a_r=a_s$ porque $D-A\ne0$. Ello forzaría $r=s$. Este caso cuesta $O(m B^3)$ pares.
3. En los demás pares pongo $N=|n_r|\ge|n_s|$. Los $(i,j)$ con $u_r i-u_s j\in\mathbb Z$ tienen índice $\ge B$ por el denominador de una coordenada. Tras pasar a $(i/N,j-in_s/n_r)$ el covolumen es $\ge B/N$. El par de saltos verticales está en una caja fija y cuesta $\le2/N$ de medida por su primera coordenada. Si el mínimo $\lambda$ es $\ge B/N$, las paralelas al vector mínimo tienen separación igual al covolumen dividido por $\lambda$, y la cuenta es $O(1+1/\lambda+N/B)$, suficiente. Si $\lambda<B/N$ hay $0<|i|\le B, |j|\le 2B$ y $|n_rj-n_si|\le B$. Para cada $r$ la terna de estos dos enteros y el resto firmado determina $n_s$. Solo hay $O(B^3)$ opciones.

Esto da (20). La unión sobre centros y la división por $\gg\delta^2m^2$ pares dan $O(\delta^{-8}(1/B+B^3/m))=O(M^{-0.006})$. Al poner el máximo igual a cero dentro de la excepción de la caja resulta $\mathbb E C\ll M^{-0.003}m$. Las listas cortas cuestan $O(M^{2b+0.2-0.41})=O(M^{0.9542})$ por la serie geométrica de $1/D_i$. Las demás satisfacen $\sum m_{pqi}/D_i\le4|\mathcal R|$ al contar primero el vértice intermedio. Markov prueba (18) con riesgo $o(1)$ para cada referencia, también si se fijaron los órdenes cíclicos antes de levantar. Al borrar aristas se mantienen los grados de referencia como pesos y los máximos originales acotan los de las sublistas. La exclusión de los extremos es esencial.

**Simultaneidad.** La esperanza $\gg LM$ después de eliminar repeticiones y el máximo $O(LM)$ dan un conjunto de $\theta$ de medida positiva fija. La cuota $\gg J$ falla en medida $o(1)$. Se puede tomar $E_0$ fijo grande en la caja, eligiendo $O(E_0^{-2})$ menor que la mitad de la primera medida y usando la misma excepción en (18). Para cada $\theta$ admisible el corte a $[1/10,9/10]$ pierde en media un quinto en cada recuento. El riesgo conjunto de perder más de la mitad en alguno es $\le4/5$. Queda medida positiva para imponer (18) en ambas referencias. Esto da $A_0\subseteq G_0$ por unión sin duplicados y las cajas sin pérdida de potencia.

La base de (21) tiene determinante $p$ y genera la red de diferencias con abscisa múltiplo de $p$. Por los determinantes con los dos vectores y la cota de fase, las celdas válidas tienen diámetro $O(H_p)$ en índices. En los dominios seguros faltan $\le L|U|=o(M)$ marcas, contando por sitio las etiquetas activas. Con $N=\lfloor H_p/100000\rfloor$, una etiqueta eliminada cuesta $O(LK_p)$ por $\gg K_p$ ausencias y cada fila o columna mala cuesta $O(LH_p)$ por $\gg H_p$ ausencias. Cada ausencia se cobra en una sola fila y columna de esa etiqueta. Incluyendo las incidencias sin marca el coste es $o(LM)$ en $A_0$. Las marcas se fijan antes de las retiradas.

Los umbrales de (6) con coeficiente $\gamma$ cuestan $O(\gamma LM)$ por (9), pues en cada dirección hay $O(H_p)$ segmentos y en la etiqueta $O(K_p)$ sitios. El tope $L$ por incidencia en $A$ da $\gg K_p$ sitios por etiqueta, $\gg H_p$ por segmento usado, $\gg M$ incidencias en total y por tanto $\gg M^a$ etiquetas. La suma de los cuadrados de los grados de los sitios en etiquetas es $\le\sum d_A+n_A^2$ por unicidad de la pareja. Cauchy da $\gg M^{2-2b}\log^2 M$ sitios. En $G_0$ la retirada exterior al sitio mayor se paga una sola vez por etiqueta. No afecta a $A$, que aporta $\ge\gamma LK_p-L$ aristas fuera de cualquier sitio de una de sus etiquetas. La poda con $\gamma'<\gamma/4$ cuesta $O(\gamma' LM)=o(J)$. Así se cumplen los tres mínimos de (6) en ambos grafos. El número de sitios por etiqueta en $G$ solo está garantizado de ese modo para las etiquetas de $A$.

## 5. Qué cuesta el rango

### 5.1. Términos con el par de segmentos fijado

En §8 se fijan las direcciones, los pares y, en el grafo de segmentos, qué segmento recibe cada extremo. Se permite una unidad por arista **común a todas las columnas**. Para (4) es $s_i/s_j$ módulo $d(ij)$. Hay $\ll M^{b+(1-a)/2}<M$ vértices eventualmente. En cualquiera de los dos grafos los vecinos de un vértice usan etiquetas distintas y $g_i\gg LH_-$.

El determinante completo $d$ fija $s_q$ módulo $s_p$ salvo signo, pues $h_p$ es unidad. Cada valor admisible de $s_q$ identifica a $q$. Así $d$ cuesta $O(M^{(b-a)/2})$ vecinos. Para $D$ de altura polinómica, $d/(d,D)<M^{0.1}$ restringe a $\le M^{0.1}\tau(D)$ valores de $d$. Si se usan los primos distintos de (5), un incremento tan pequeño exige $\ell\mid D$ y hay $O_C(1)$ opciones con el exponente de altura del muestreo.

Con $k=\lceil40(C+2)\rceil,\ b_0=k+12$, la probabilidad de menos de $b_0$ anteriores es $\le b_0/(g_i+1)$. Condicionada al complemento, la lista de los primeros $b_0$ vecinos es uniforme sin reemplazo. Su mínimo común múltiplo parcial tiene altura polinómica. El riesgo condicional de un incremento pequeño es $\le M^{-0.108}$ eventualmente, ya que $0.20895-0.1-(b-a)/2=0.1089$. Para no alcanzar $M^{0.1k}$ se necesitan al menos doce fallos. La unión sobre sus índices, multiplicando las cotas condicionadas, cuesta $O_C(M^{-1.296})=O_C(1/g_i)$. Hay un orden con $s\ll_C\sum_i1/g_i$ deficientes.

Elijo una base de filas por crecimiento en ese orden y un menor no nulo $\Delta$ de orden $r$ en ella. Para cada primo por separado, en cada fila buena elegida resto un múltiplo entero del vecino anterior que maximiza la valuación entre esos $b_0$ vecinos. Lo hago en orden inverso. La fila restada pertenece al espacio racional anterior en las mismas columnas, aun si no era de la base. El determinante permanece igual y la nueva fila es divisible por la potencia correspondiente. Se usan las propias filas enteras, sin reducir coeficientes racionales. Al volver al mismo menor para cada primo se cobra el **mínimo común múltiplo por fila**, con multiplicidad entre filas. Por Hadamard
\[
 M^{0.1 k(r-s)}\le|\Delta|\le M^{(C+1)r}.
\]
Como $0.1k>C+1$ resulta (23), también trivial para rango cero. La suma cuesta $O_C(n_F/L)$ en segmentos y $O_C(\sum_{p\in F}1/(LK_p))$ en etiquetas. Para interpretar un único incremento por etiqueta entre realizaciones hay que conservar las diferencias internas, como en B-359 (23). La cuenta evita suponer que $H_+/H_-$ permanece acotado.

### 5.2. Tres direcciones y testigos

En un cuadrado de §9.2 las dos primeras particiones dan coordenadas $(U_i,V_j)$ en la base de las direcciones, y la tercera impone $U_i-V_j$ constante con $i-j$. En la realización original son exactamente las relaciones de coincidencia porque cada segmento seguro se levanta completo y la base de (21) es invertible. En un cuadrado con $\le10^{-4}N^2$ ausencias hay $\le N/100$ malos de cada tipo. Para $h\le N/3$ fijo un par bueno de columnas de diferencia $h$. Otro par bueno se compara con él eligiendo una fila de partida para las cuatro marcas. Hay $\ge N-h-4N/100$ opciones antes del redondeo. La comparación vertical se reduce a esta eligiendo dos columnas buenas con las dos marcas. Esto permite imponer una misma diferencia $\Delta_h$ con coste acotado en cada comparación.

Tres índices buenos $i,i+r,i+r+s$ existen para $r+s\le N/3$ y certifican la aditividad de las diferencias. Reutilizando las referencias de cada salto, la expansión binaria cuesta $O(\log N)$ celdas para $h\Delta_1$. Una distancia mayor se divide en cinco tramos acercando los cuatro índices interiores a buenos a distancia $\le N/100+1$. Para $N$ grande, los saltos siguen ordenados y son $\le N/3$. Así se impone (24) en $q_p$ terminales por $O((1+q_p)\log M)$ incidencias, incluso con terminales originales repetidos. Permutar dos columnas en un cuadrado completo de al menos tres columnas muestra la insuficiencia de las primeras dos particiones solas.

Para recorrer $4N$ pasos en ambos índices la variación de abscisa es $\le(4\cdot208/100000)M$ y la de fase $<0.001$. Las dos condiciones interiores son convexas en los índices reales. El redondeo de los centros añade $O(R_p)=o(M)$ y $o(1)$ respectivamente. Los cuadrados de los dos centros auxiliares en $M/5,4M/5$ a fase $1/2$ aportan dos abscisas separadas por más de $M/2$. En el primero se evita el borde y las tres traslaciones de las celdas malas o ausentes, de coste total menor que $N^2/10$ para $N$ grande. Queda el triple vecino. Los terminales de $A$ son buenos en sus cuadrados por la poda global de filas y columnas. En $G$ caben desde el propio extremo de $I$ los $4N$ pasos hacia dentro, y el centro tiene margen $2N(s_p+pu)$.

Los caminos entre centros cuestan $O(1)$ cuadrados por el diámetro $O(H_p)$. Al separar centros en norma máxima por $\le N/5$ antes del redondeo, el solape contiene $\ge N^2/2$ celdas. Se eligen dos distintas buenas en ambos cuadrados. Sus imágenes comunes identifican las dos homotecias con traslación, incluso si en la nueva solución se colapsan. Para clases verdaderas del mismo primo el triple exige $\lambda_p t,\lambda_p u\in\mathbb Z$. Como $(t,u)=1$ y la separación da $|\lambda_p|<2$, se obtiene $\lambda_p=\pm1$ al exigir que partes diferentes se realicen por segmentos diferentes. La traslación es entonces entera. El caso $\lambda_p=0$ sigue permitido en el sistema racional.

### 5.3. Abscisas con la lista corta

La regla adicional de §7.3 permite repartir los vecinos de una etiqueta con dos o más sitios en dos conjuntos de tamaños $\gg LK_p$ sin separar un sitio. Se aísla el mayor si llega al tercio, y en otro caso se acumulan sitios hasta el primer tercio sin llegar a dos tercios. Con un solo sitio basta un conjunto. En orden aleatorio el riesgo de no tener anterior en un conjunto de tamaño $m$ es $1/(m+1)$. Así se fija un orden con
\[
 1\le s\ll\sum_{p\in F}\frac1{LK_p}\le\frac{n_F}{L K_-}
\]
etiquetas iniciales, contando la primera. En cada etiqueta posterior se fijan uno o dos vecinos anteriores según el caso. Se piden esas aristas en ambos extremos y una representante por etiqueta, en total $O(n_F)$ incidencias terminales. Las dos coordenadas de los terminales tienen rango conjunto $\le3s$. En las iniciales bastan los tres parámetros de (24). En un sitio único el terminal ya conocido fija todos los demás. En dos sitios se recuperan los parámetros linealmente dividiendo por una diferencia de abscisas **originales** no nula.

Para (26) tomo todas las columnas enteras de abscisas terminales y de las demás parejas prescritas, de módulo $\le M^{1.08}$, coincidentes con la representante módulo cada etiqueta correspondiente, con solución racional auxiliar de las ecuaciones de testigos. La matriz de abscisas tiene finitas columnas distintas. Empiezo por una base de filas terminales de tamaño $r_0\le 3s$. En cualquier prefijo de tamaño $j\ge r_0$ de una ampliación a base se puede restar para cada primo, por separado, la misma fila representante a todas las posteriores que lo usen. Está en el espacio de las $r_0$ primeras. El argumento de §5.1 de esta lectura cobra dos primos por cada fila posterior, incluso si un primo interviene varias veces. Para un menor no nulo
\[
 M^{2a(j-r_0)}\le|\Delta|\le (M^{1.08}\sqrt j)^j .
\]
Si el rango alcanzase $j=3000s$, se tendría $j\le M^{0.1644}$ eventualmente porque $n_F\ll M^b/\log M$ y $2b-1=0.1642$. Pero $2a(999/1000)-1.08-0.1644/2=159/250000>0$. El prefijo evita el coste de la raíz del rango total desconocido. Queda (7).

En (7) se pagan la lista de parejas, las tres direcciones y $O(n_F\log M)$ incidencias con sus particiones auxiliares. La última magnitud cuenta incidencias, sin estimar bits. Los testigos de $A$ pueden ser contactos auténticos con etiquetas activas externas. Los de $G$ admiten puntos de la propia clase sin segundo primo. No hace falta comunicar la ubicación o la partición de las demás parejas. Una base de filas determina linealmente las abscisas de todas las columnas admitidas. La recuperación de residuos con hasta seis consultas de [B-362](../../packets/rango_sin_segmentos/informe.md) tiene sus propios grados de entrada. Su (4) paga $O(N\log M/(LK_-))$ de rango con todas las agrupaciones por sitio. Aquí cambia la información, aunque se aprovecha su prueba por prefijos. La afinidad en [B-333](../../packets/rectas_digitos/alcance.md) y [B-353](../../packets/anclas_rigidas/alcance.md) corresponde a los índices de filas completas.

## 6. Grupos y sitios señalados

En (27) se incluyen todas las parejas de etiquetas incidentes en $F$ en el mismo sitio, aunque falte la arista entre ellas. Una base de las ecuaciones escalares en los $3n_F$ parámetros requiere a lo sumo $3n_F$ parejas. Sus terminales compartidos imponen la base y por tanto todo el sistema. Para $A$ sus celdas ya pasaron el filtro de marcas. El presupuesto de testigos sigue siendo el anterior. Se agrupa por igualdad de las transformaciones en **todas** las soluciones racionales de (27).

Para los caminos $p,r,q$ en sitios distintos $P=Z(a_r), Q=Z(b_r)$, si $p,q$ tienen la misma transformación en todo el espacio entonces $r$ también, por dos puntos. Si difieren en alguna solución, en ella
\[
 H_p^*(P)-H_q^*(P)=(\lambda_r-\lambda_q)(P-Q).
\]
Con dos caminos, las rectas $PQ$ no son paralelas por (16). Un vector constante no nulo no puede tener las dos direcciones. Por tanto $\lambda_p\ne\lambda_q$ en toda solución que los distingue. El punto de igualdad de ambos mapas pertenece a todas las rectas, fijado por dos de ellas. Si coincide con $P$, el mapa de $r$ coincide con el de $q$ en dos puntos, también en las soluciones que no distinguen a $p,q$. Análogamente para $Q$. De ahí que los caminos con dos aristas entre grupos diferentes se cuenten en $C_{pqi}$ fuera de sus extremos. Para un camino aislado se puede elegir cualquier otro punto de su recta.

Escribiendo $h_r$ para el grado de cruces entre grupos y $b_r$ para su máximo en un sitio, hay $\ge h_r(h_r-b_r)$ caminos ordenados en sitios distintos. El grado original $g_r^0\gg LK_-\ge M^{0.41}$ eventualmente. Con pesos $1/g_r^0\le1/D_i$, (18) y Cauchy dan
\[
 \sum_r(h_r-b_r)\le
 \left(\sum_r g_r^0\right)^{1/2}
 \left(\sum_r \frac{h_r(h_r-b_r)}{g_r^0}\right)^{1/2}
 \ll M^{-0.001}|\mathcal R|\ll M^{-0.001}|F|.
\]
Es (28). En $A$, $b_r\le L\le M^{0.0001}$ da $o(M)$ cruces. En $G$ se quitan los cruces fuera del máximo señalado por ambos extremos. Para $d_*=LK_-$, los sitios señalados por menos de $d_*$ etiquetas cuestan a lo sumo $n_Gd_*$. Los grupos menores cuestan $\le n_Fd_*$. Las dos cotas son $O(LM/\log M)$. Así cubren todas salvo $o(|F|)$ aristas los grupos y sitios grandes, en número $O(n_F/d_*)$ por disjunción en cada familia. La pérdida se mide antes de la poda opcional posterior.

En una realización por segmentos distintos, las predicciones $\lambda_p x+B_{p,1}$ con signo coinciden por (27) en todos los encuentros de $F$. Por la representante coinciden con la nueva abscisa módulo ambos primos. La diferencia es $\le4M<pq$ en módulo eventualmente. Esto da igualdad entera, incluso en los encuentros sin testigos. No se determina así la ordenada de las parejas sin datos.

**Contraste de §10.3.** Si se agrupa por igualdad de las aplicaciones de abscisas en todas las realizaciones físicas, dos caminos de sitios distintos bastan. En una realización con signos extremos iguales la diferencia de traslaciones es divisible por ambos primos intermedios y vale cero. Con signos opuestos, cada intermedio comparte signo y una abscisa con un extremo, de modo que coincide con ese extremo. La abscisa de intersección de las dos aplicaciones pertenece a cada par $\{a_r,b_r\}$. Dos pares tienen a lo sumo un elemento común por la distinción de $|n_r|$. Por tanto la coincidencia del intermedio con el extremo opuesto a la abscisa de intersección es la misma en todas las realizaciones. En las que coinciden ambos extremos coincide con ambos. Para cada $p,q$ queda a lo sumo un camino con dos aristas de cruce en sitios distintos. Cauchy da $\sum(h_r-b_r)\le n_F^{3/2}$ para esta agrupación. Cambiar aquí el espacio de soluciones alteraría la conclusión.

## 7. Qué obliga a repetir factores y cuándo se pueden quitar

### 7.1. La cota uniforme de (29) y la implicación condicional

Con $X=M^b,\ Z=M^{0.005}$ y $(\log M)^2\le Y\le Z^{1/16}$ rehice la criba para las dos formas afines de §11.1. Las pendientes y el resultante son enteros no nulos de altura polinómica. Para $l\le Y$ se omite $l\mid A$ y se prohíbe una raíz en los demás. En $(Y,Z]$ se omiten los divisores de pendientes o resultante y se prohíben dos raíces en el resto. Con $\alpha(l)=\nu_l/l,\ h(l)=(l-\nu_l)/\nu_l$ extendidos multiplicativamente en los libres de cuadrados usados, la identidad
\[
 \alpha([d,e])=\alpha(d)\alpha(e)\sum_{j\mid(d,e)}h(j)
\]
diagonaliza la forma. Prescribir $\sum_{d\le Z,\,j\mid d}\alpha(d)\lambda_d=\mu(j)/(h(j)G_*)$ con $G_*=\sum_{j\le Z}1/h(j)$ da por inversión $\lambda_1=1$, $|\lambda_d|\le1/\alpha(d)\le d$ y forma $1/G_*$. El error del resto chino es $O(\sum_{d,e\le Z}d^2e^2)=O(Z^6)$.

En el producto de $1+\nu_l/l$ hasta $Z^{1/8}$ se conserva al menos la mitad del peso al exigir $d\le Z$, por la media de $\log d\le(\log Z)/4+O(1)$. Se tiene $1/h(d)\ge\alpha(d)$. Hasta $Y$ se conserva el factor $\gg(\log Y)\varphi(A)/A$. Por encima, las omisiones tienen suma de recíprocos $O((\log M)/Y)=o(1)$ y se gana $\gg(\log Z/\log Y)^2$. Esto da (30) con una constante uniforme en $Y$.

Para cualquier $\theta$, un vector mínimo primitivo $e=(u,v)$ de la red transformada, escrito en coordenadas originales, tiene $0<u\le2\sqrt M$ al elegir signo. Ningún paso activo primitivo es paralelo. El determinante de los pasos de dos etiquetas es no nulo y de módulo $\le8cX<X$. Un factor $>X/Y>Z$ deja cofactor $<Y$. En una franja $P/2<q\le P$ uso $T=\sqrt{M/P}$ y $T\le t\le3T$. En cada recta $z=\det(e,F)$ vale
\[
 0<|z|\le W_0\ll\lambda\sqrt P,\qquad
 (u,z)=(u,t)=g
\]
por $q>u$ primo. La progresión que conserva $t\mid s$ tiene paso $(t/g)e$, intervalo de parámetro de longitud $O(\sqrt P\,g/(\lambda t))$ y primera pendiente $A=u/g$. La segunda es $(t/g)\det(F_p,e)\ne0$ y el resultante es $s_p z/g\ne0$. Son de altura polinómica y las dos formas cumplen las condiciones de la cota superior para cada candidato.

Con $N_g$ para la cuenta de $z$, $\sum_g N_g\le2W_0$ y $gN_g\le2W_0$. Al contar $t/g$ coprimos con $u/g$ por Möbius, la suma de $g/t$ multiplicada por $A/\varphi(A)$ es $O(1+g M^{o(1)}/T)$. Se usó $A/\varphi(A)\le\tau(A)$. Así el coste total de longitudes corregidas es $O(\sqrt P\, W_0(1+M^{o(1)}/T)/\lambda)=O(P)$ aun para $\lambda$ pequeña. Reemplazar $(u,z)=g$ por $g\mid z$ perdería la partición de la suma principal. El error por franja es $O(T W_0 Z^6)=O(M^{0.53})$. La suma geométrica de $P$ y $0.53<b$ dan (29) sin condición sobre la caja.

Sea $R$ la máxima multiplicidad de un primo elegido por arista en una etiqueta, con independencia del segmento. Para $1\le R\le M^{0.0002}$ es admisible $Y=R(\log M)^2$. Hasta $X/Y$ cada entero aporta a lo sumo $R$ aristas en la etiqueta, y por encima se cuentan directamente los vecinos mediante (29). Sumando (32) sobre $O(X/\log M)$ etiquetas, el número de aristas dividido por $X^2/\log^2 M$ es
\[
 \ll\frac{\log R+2\log\log M}{\log M}.
\]
En particular para retener una cuota positiva fija de esa escala hace falta $R\ge M^\delta$ con $\delta>0$ dependiente de la cuota, incluyendo el caso $R>M^{0.0002}$.

**Orden de los cuantificadores.** Si existe alguna sucesión con unión $o(M)$, se modifica en ella solo la clase de los primos de $(X/C_0,X]$, haciéndolos pasar por $1$. El bloque está dentro de la franja para $M$ grande. Tomando $\log C_0$ mayor que dos veces la cota del resto de $\sum(\log p)/p$ más uno, el bloque tiene $\gg X/\log X$ primos. La unión aumenta a lo sumo $O(M/\log M)=o(M)$. Su nuevo $J\asymp X^2/\log^2 M$ se acota por abajo por ese sitio y por arriba por el total de pares. En **esta** sucesión modificada, para cada cuota fija $\alpha>0$ existe $\delta(\alpha)>0$ tal que eventualmente, para toda dirección y toda elección de factores en al menos $\alpha J$ encuentros de etiquetas activas, alguna multiplicidad es $\ge M^{\delta(\alpha)}$. Se admiten factores cualesquiera. La cota uniforme de criba es incondicional. La existencia de la sucesión usada en el contraste permanece supuesta.

### 7.2. La retención dependiente de $\epsilon$

Para todo $\epsilon>0$ fijo se puede usar un $\epsilon$ menor, $\le0.001$, y tomar $0<\beta<\min(0.0001,\epsilon/10)$. En (34) uso $B=B_Q=\lceil3 M^{\beta/2}\sqrt{M/Q}\rceil$. La sexta potencia se desarrolla con los coeficientes de sextuplas $a_n$, de suma $B^6$, máximo $\le\tau(n)^5$ y suma de cuadrados $\ll B^6 M^{o(1)}$. Para $f(t)=\sum a_n e^{2\pi i nt}$, el cambio por la suma de Gauss tiene módulo $\sqrt p$ para cada carácter no principal. Al cuadrar esa suma y agrupar por cocientes se obtiene $p-1$ en el cociente uno y $-1$ en los demás antes de sumar con el carácter. Completando la suma de cuadrados con el principal después del cambio, el factor de ortogonalidad es $(p-1)/p\le1$.

Las fracciones interiores de denominadores primos de la franja están separadas en el círculo por $\ge M^{-2b}$. Los intervalos de longitud $B^{-6}$ son disjuntos por $3(1-b)>2b$. La suma de $|f|^2$ en los centros se acota por $B^6\int|f|^2+2\int|ff'|\ll B^6\sum a_n^2$ usando $\|f'\|_2\le2\pi B^6\|f\|_2$. Cada fallo en (34) cuesta más de $B^{12}M^{-0.012}$ en la suma de duodécimas potencias. Tras $O(\log M)$ escalas fallan a lo sumo $M^{0.012+o(1)}\le M^{0.02}$ etiquetas. Aun cobrando todos sus vecinos cuestan $o(M)$ aristas.

En (35) el principal aporta $N^2B_Q^2/(p-1)$, con diferencia normalizada respecto de $N/p$ de tamaño $O(M^{b-2a})$. Los demás cuestan tras normalizar $O(M^{-0.002+b-a})=O(M^{-0.0019})$ por la multiplicidad de residuos. En (33) se excluyen $p,q$ mismos. El largo en exponentes $\beta/2$ y (9) dan una suma de recíprocos $\gg_\beta1$. El intervalo del cofactor tiene longitud $\gg M^{\beta/2}$ y el factor es único por $2(a-\beta)>b$. De nuevo hay medida positiva, ahora dependiente de $\beta$.

Si se repite ese factor y el mayor vecino está en $(Q/2,Q]$, el menor es $>Q/(2M^\beta)$. Se cobra la lista ampliada de $N$ vecinos, con ambos multiplicadores $\le B_Q$. Para el cociente firmado de (17) se tiene $0<|j|\ll M^\beta\sqrt{Q/p}$. La cuenta no necesita sumar uno aun si la cota es menor que uno. Los otros dos coeficientes cuestan $O(M^{2\beta})$. La igualdad fija $t_p$ y la medida por una arista a pasos fijados cuesta $O(\sqrt{pQ}/M)$. La cancelación
\[
 M^{3\beta}\sqrt{Q/p}\,B_Q^2\,\sqrt{pQ}/M\ll M^{4\beta}
\]
da (36). Las listas superpuestas suman $O(N_p\log M)$.

Para cualquier conjunto de $s$ etiquetas, $\sum d_S^2\ll M+s^2$ por unicidad de la pareja y $\sum d^2\ll J$. Así sus grados suman $O(\sqrt{(M+s^2)J})$. Si $N_p>pM^\beta$ en ellas, $s^2/2\le\sum p\le2JM^{-\beta}$ y el coste es $o(J)$. En el resto hay $O(J M^{5\beta}\log M)$ pares repetidos en esperanza. Para un factor de multiplicidad $m>M^\epsilon$ se tiene $m\ll M^{-\epsilon}\binom m2$. Se pierden $o(J)$ aristas al quitar todos esos factores en ambos extremos.

Si $J\le M^{2a-\eta}$, $\eta>0$ fijo, las etiquetas con $N_p>pM^{-\eta/4}$ son $\le 2\sqrt J M^{-\eta/4}$. Ahora se puede tomar $\beta<\min(0.0001,\eta/32)$ y (36) cuesta $o(J)$ incluso retirando todas las repeticiones. La retención $\gg_\epsilon J$ o $\gg_\eta J$ se obtiene en un conjunto de $\theta$ de medida positiva y se aplican el corte, (18) y la poda de $G$. Para (23), al usar solo los factores de (33), los vecinos con incremento pequeño son $O_C(M^\epsilon)$, todavía admisible.

La cuota puede decrecer al disminuir $\epsilon$. No se deduce un único grafo de cuota fija y multiplicidad $M^{o(1)}$. La selección adicional de muchos sitios de §11.6 usa el mismo levantamiento, pero se poda por separado y no se le exige (5). En efecto la prueba de §3 de esta lectura se aplica con peso $L/d(x)$ en el tramo central con $d(x)\ge2L$, pues $\sum (L/d)d^2\asymp LM$. El orden cíclico uniforme incluye cada pareja con probabilidad $2\lfloor L/2\rfloor/(d-1)$. Fijando $\theta$ primero se consigue la cuota auxiliar con probabilidad positiva fija en los órdenes. Para (18) se fija primero el orden, con riesgo uniforme. La intersección admite el corte vertical de ambos recuentos.

## 8. La variante de §11.6 y el cambio de escala

Supongo un grafo de parejas auténticas elegido antes del levantamiento, con $\gg J_*=L_* M$ aristas, $L_*\to\infty$ y grado por incidencia $\le C L_*$ para $C$ fijo. Por (9) tiene $O_C(J_*)$ aristas. Al quitar los extremos de longitud $\tau M$ se pierden $O(C(\tau+o(1))J_*)$. En (37) se puede usar $\min(d,C L_*)$ en el segundo factor, de energía $O_C(J_*)$. Las etiquetas $\le\sqrt{J_*}M^{-\nu}$ cuestan $o(J_*)$ por esa cota. Las de la franja intermedia hasta $\sqrt{J_*}M^\nu$ cuestan $O(C(\nu+o(1))J_*)$ por su masa recíproca. Tomando $\tau,\nu>0$ pequeños fijos quedan $\gg J_*$ aristas y $N_p\le2C J_*/p\le p M^{-\nu}$ eventualmente. Las excepciones de (34) cuestan $o(M)$. Con $\beta<\min(0.0001,\nu/8)$ la suma de (36) es $o(J_*)$. Se distinguen los factores en **toda** una etiqueta.

La referencia de (18) es el grafo previo de tamaño $\asymp J_*$. Las marcas auxiliares siguen usando $L$ de (1), con $\le L|U|=o(M)$ ausencias. Multiplicar su coste por $O_C(L_*)$ y ajustar los cuadrados a $\lfloor\tau H_p/100000\rfloor$ deja pérdida $o(J_*)$. La poda de (6) con $L_*$ conserva $\gg J_*$ aristas, $\gg M$ incidencias, $\gg K_p$ sitios por etiqueta y $\gg H_p$ por segmento usado, con $\gg L_*$ etiquetas en cada sitio. El máximo por incidencia es $C L_*$. Esto da las premisas del rango y la separación en dos conjuntos de vecinos en §10.1. En (28) queda $O(M^{-0.001}|F|)$ y, sumando los máximos, $O_C(n_F L_*+M^{-0.001}L_*M)=o(|F|)$. Es suficiente para la partición de §1.2 con $L_*$ en los grados.

* Con (38) se toma $L_*=J/M$ y todas las parejas del corte. Se obtiene la cuota fija de $J$ y los muchos sitios en el mismo grafo. El intervalo de factores es (33).
* Sin (38) se puede tomar $L_*=M/|U|$. Por debajo de $c_4 L_*$ se pierden $\le c_4 M$ incidencias. Con $c_4$ pequeño fijo y $\lfloor c_4 L_*/4\rfloor$ sucesores por etiqueta se obtiene la entrada requerida. La cuota es $\asymp M^2/|U|$, que basta para una fracción fija de $J$ si $J=O(M^2/|U|)$.
* Si la fracción de (38) tiende a cero para cada $C$ fijo, por una elección diagonal se puede hacer crecer $C$ lentamente. Por encima del corte hay $\le M\sum d^2/(C J)\ll M/C$ incidencias. En el ejemplo condicional del centro, (38) sería imposible, pues la retirada anterior exigiría etiquetas $>\sqrt J M^\nu>X$. La hipótesis de (38) no postula una potencia para $J$, aunque el argumento de retirada sí restringe $J$ como consecuencia.

**Precisión sobre el $o(M)$ auxiliar de §10.2.** Con el $L$ original, $L M^{-0.001}=o(1)$. Para un $L_*$ arbitrario de §11.6 esa inferencia ya no está en la prueba. Por ejemplo, el mero cálculo con $L_*=M^{0.01}$ deja un término $M^{1.009}$, sin que ello construya tal familia. Para la agrupación física de §10.3 basta $n_F^{3/2}=o(M)$ y $n_F L_*=o(M)$, lo último porque $L_*M\ll M^{2b}$ y $3b<2$. Para la agrupación racional lo que se sigue directamente es la pérdida relativa anterior.

Si «las conclusiones de §§8–10» se lee incluyendo el $o(M)$ racional, se puede justificar esa lectura **existencial** con la siguiente corrección de la poda, que separo del argumento original. Parto del grafo ya podado con mínimos $\gamma L_* K_p,\gamma L_*H_p,\gamma L_*$. Si hay aristas entre grupos de (27), las retiro todas. Restauro los tres mínimos con constante $\gamma/25$ y recalculo (27) en las etiquetas usadas. Repito hasta que no haya cruces. En cada etapa con cruces se pierde al menos una arista, así que termina. Compruebo que se pierde $o(J_*)$.

1. En cada etapa cargo cada cruce a un extremo cuyo grupo dentro de su componente conexa actual tenga tamaño menor o igual al del otro grupo en ella. La componente de ese extremo queda reducida al menos a la mitad al borrar todos los cruces. Una etiqueta recibe cargos en $O(\log M)$ etapas. Si $w_{ir}$ son los cargos en la etapa $i$ a $r$, los pares ordenados de esos cargos en sitios distintos son al menos $(w_{ir}-C L_*)_+^2$.
2. En un camino así, los dos extremos $p,q$ han de estar en grupos distintos por el argumento de dos puntos de §6 de esta revisión. Después del corte no queda camino entre ellos en el grafo, pues cada arista restante es interna a un grupo de esa etapa. Por tanto cada $p,q$ puede contribuir en una sola etapa. Todos sus intermedios de dos cruces en esa etapa se cuentan con los mismos máximos de (18). Con los grados originales $g_r^0$ se obtiene
\[
 \sum_{i,r}\frac{(w_{ir}-C L_*)_+^2}{g_r^0}\le M^{-0.002}|\mathcal R|.
\]
Como $\sum_{i,r:w_{ir}>0}g_r^0\ll|\mathcal R|\log M$, el total de cruces retirados es $O_C(n_F L_*\log M+M^{-0.001}|\mathcal R|\sqrt{\log M})=o(J_*)$, tomando $n_F$ antes de estos cortes.
3. Al restaurar mínimos, cada etiqueta, segmento o incidencia que se elimina había perdido ya al menos 24 veces lo que se retira de ella en ese momento, comparando con su mínimo inicial. Cada arista perdida se puede cobrar previamente en a lo sumo diez objetos, cinco por extremo. Si $P$ es el coste de restaurar mínimos y $R$ el de los cortes de cruces, $24P\le10(P+R)$. Así $P=o(J_*)$.

En el grafo restante se eligen los testigos de §§9–10 desde el principio. Se conserva la masa necesaria y el último sistema (27) cumple en particular el $o(M)$ solicitado. Este ajuste no es necesario para (28) ni para la tabla de §1.1. No atribuyo a la poda original de una sola etapa la estimación absoluta en la escala ampliada.

## 9. Traslado y primer ensayo siguiente

El [traslado de B-324 §1](../../packets/descuento_general/informe.md), [B-333 §1](../../packets/rectas_digitos/informe.md) y B-359 §2.1 se aplica **si se excluyen todas** las sucesiones con $|U|=o(M)$. Por el mínimo finito por tamaño, eso daría $\delta>0$ uniforme con $|U|\ge\delta M$ eventualmente. Para $u=0.367880$, $v=0.367882$ se tiene
\[
 u\sum_{j=0}^9 1/j!-1=1277/907200000,\qquad
 a(1-v)-v=2669/250000000 .
\]
En $[1,n]$ al corte fijo $0<z<1/e$ dejo los primos $n^u<l\le n^v$ para el final. Su longitud efectiva $M_l=1+\lfloor(n-s_l)/l\rfloor=n/l+O(1)$ desde el primer término $s_l$ satisface $M_l^a>n^v$ uniformemente. Cada primo $M_l^a<p\le M_l^b$ es anterior y descuenta exactamente la clase de índices $i\equiv1+(c_p-s_l)l^{-1}\bmod p$ entre $1$ y $M_l$. Hay una pérdida por incorporación posterior a la primera en cada posición. Así $W/n\ge\omega-o(1)$ para $\omega=\delta\log(v/u)$ y la capacidad total dividida por $n$ es $-\log z+o(1)$ incluyendo $O(\pi(n))$ de redondeos. Habría huecos de proporción positiva para $\exp(-1-\omega)<z<1/e$. Por extensión desde todo corte mayor con extremo inferior estricto, resultaría $\limsup\varepsilon_n\le\exp(-1-\omega)<1/e$. A la inversa, con $o(n)$ huecos y cortes tendiendo a $1/e$ la capacidad da $W=o(n)$, y alguna de esas filas tiene proporción marcada tendiendo a cero por la masa total $\sim n\log(v/u)$.

La identidad siempre realiza (27). La prueba no excluye la configuración de partida. Además $\delta\le\log(b/a)$ implica $\omega\le (b-a)(v-u)/(au)=1/1070530800$. Esta vía con esos parámetros no alcanzaría $0.36$ ni con la hipótesis del traslado.

Para §12.2, si un tercer segmento auténtico corta los dos de una arista en tres sitios distintos, dividir las diferencias por su máximo común divisor da $i v_p-j v_q=k v_r$ con $ijk\ne0$, $(i,j,k)=1$ y coeficientes $O(H_+)$. Al tomar determinantes, $k\mid i d_{pq}$ y $k\mid j d_{pq}$, de donde $|k|\mid d_{pq}$. Como $|k|<\ell_{pq}$, se tiene $|k|\le d_{pq}/\ell_{pq}$ y $\ell_{pq}\mid d_{pr},d_{qr}$. Esto también impide cerrar el triángulo de §5.2 con dos aristas que tengan sus factores grandes distintos. Las otras dos razones de §12.2 salen de $d_{qr}\ll\sqrt{qr}$ y (4). Hay $O(\sqrt{p M^b}/\ell_{pq})$ valores positivos de $d_{pr}$ y $O(\sqrt{M^b/p})$ primeras coordenadas por valor, como en §8. Cada $r$ determina a lo sumo un segmento por unicidad de las dos visitas. Sale $O(M^{0.0011})$ con (5) y $O(M^{\beta+b-a})$ con (33).

**Primer paso siguiente.** Contaría primero, dentro de los grupos grandes y para cada arista retenida, cuántos $r$ sobreviven a $s_p\mid x_{pr}-x$ y $s_q\mid x_{qr}-x$ con sitios distintos. Solo después exigiría $s_r\mid x_{pr}-x_{qr}$ y fase segura en uno de esos dos sitios. Las tres divisibilidades son condiciones para los segmentos buscados. La sola existencia de los dos contactos de clases no las impone. En el control, con $M=10^6$ y $(p,t,h)$ iguales a $(5581,17,43858),(4357,27,54380),(6451,20,59641)$, sirven $\theta=43858/(5581\cdot17)$ y la fase $1/2$ en $x=500000$. Las otras visitas son $36777,430288$. Los saltos en unidades de cada primo son $-83,-16,61$, ninguno divisible por su multiplicador. El ejemplo verifica la diferencia local sin pretender pertenecer a la franja asintótica de (1). Sigue faltando la minoración agregada que superaría el tope de §12.2.

## 10. Procedencia, comprobaciones y límites

**Versión.** Rama local `r20/lectura_segmentos365`, base `4501007e680d27c6d070815bc4676b4b7b1e6bb6` y cabeza `b78b30a17d4b98d54ef4ca39864e57ae8d31994b`. Estado, prioridad y catálogo 166/15/350 en ambas. Solo difieren en la reserva. Clave de B-365 `3aea636a3b3fee9693a50051bccc3b17d77521d770e5faf4811d3a1e264c0117`. Autor de Codex `segmentos_propios`, lote 278, base `07c31e1e9e18f8ec8234eac4941c10751983912b`, copia `9b0b744a6917eeb3b7d8f779de9d79258a493625`, versiones 163/15/340. Los dos archivos de autor coinciden con la integración `a15629eba0c0f9d15f82761330ed989d0b107b8f`. Sin remoto configurado. Leí la referencia local `main` inicialmente en `a4deb3436c1e0e629e3ce38a728753c912b8fa4d` (166/15/350) y en el cotejo en `921d96545a45f09ec4aef394aadf667a731dbea4` (169/15/352). Verifiqué que ninguno de los cambios en esa referencia altera las fuentes y controles consignados.

**Cobertura.** Leí la entrada, el procedimiento, el estado, el obstáculo, la ficha, las reservas y los relevos pertinentes. Cotejé los dos archivos de autor, su recibo y las siete fuentes fijadas. Leí el informe de B-359 y su dictamen, y el de B-362. La revisión matemática de este lote incluye B-365 completo y la alternativa (A) de la lectura de B-359. No reaudité las demás propuestas de los anexos B–D de esa lectura, las selecciones anteriores ni el insumo externo de Treviño. De B-362 comprobé especialmente los dominios y el argumento de prefijos, sin usar los anexos de su lector. La consulta del diario, los intentos y los textos suplementarios fue dirigida a las secciones citadas. La cuenta de caracteres y el traslado se han reconstruido aquí. No se usó como premisa ningún resultado pendiente de revisión.

**Ejecución.** Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz de esta copia ejecuté en serie los cuatro modos siguientes para los nueve programas de la lista de huellas, con `PYTHONDONTWRITEBYTECODE=1`. Para cada hijo usé `RLIMIT_AS=2000000000` bytes, `RLIMIT_CPU=7` segundos y `timeout=7` en `subprocess.run`.

~~~sh
python3 "$ruta"
python3 -O "$ruta"
python3 "$ruta" --self-test
python3 -O "$ruta" --self-test
~~~

En los 36 procesos comprobé los prefijos `CONTROL_OK` y `VIOLATION:`, códigos 0 y 10 respectivamente, canal de error vacío y coincidencia byte a byte del canal estándar entre los dos modos de optimización. En esa serie el mayor tiempo de pared fue inferior a 2.85 segundos y el del [control de revisión](control.py) inferior a 0.68 segundos. Las dos salidas del programa de autor coinciden con §13, con SHA-256 `c968906dce2c319e577f7b50ca71db1f6b906c9bcab38eccf17a232d5a40ab94` y `529d3699d7aed40034c8fc38b2c1dbd5e8675ebaf30cff68b4667e1d242c3784`.

El control de autor incluye una comprobación de los menores con dos módulos contra el mismo vector anterior y otra de intersecciones de rectas. En el control independiente usé vecinos distintos, bases con representantes de denominadores no invertibles y listas que distinguen concurrencia en extremo de concurrencia exterior. Los trece ensayos y sus mutaciones son cálculos finitos.

* Verifiqué 33 márgenes racionales, 378 rotaciones de la cuenta de productos y 1296 pares de divisores en las dos ventanas de (14). En seis de las 26 intersecciones positivas los pasos comparten divisor. Para $M=10^6$ la terna de primos $5581,22259,22279$ da factor $5$ repetido en las visitas al primero, incluso pasando de un punto común a un triángulo. Los vecinos están a lados opuestos del corte $22269$. El ejemplo de §9 de esta revisión contrasta los tres saltos.
* Con $p=10000000000037$ y $t=3000001$ se rechazan los dos primeros representantes auxiliares de (11). Se comprueban 29282 celdas desde ambos extremos. En 150 menores con todas las permutaciones de columnas de cada prefijo probé la divisibilidad por máximos de valuaciones repetidos y detecté el sobrecoste del producto. En (26) los tres prefijos exigen factores $85,15895,6946115$.
* El cuadrado de lado 200 con cuatro ausencias incluye una columna mala. Para seis terminales, 74 marcas y 21 saltos bastan en este cálculo para pasar de dimensión ocho con dos particiones a tres con la diagonal. En $M=840$, los conectores desde 29 y 31 tienen en un caso un extremo común y en otro un centro $(1061/3,344/3)$ fuera de los extremos. Cada caso por separado da dimensión cuatro y juntos dan tres. Al recalcular los grupos después de los cortes de cruces aparecen dos etapas de tres aristas, una de ocho y ninguna respectivamente.
* Comprobé 791 candidatos en las fibras por dos métodos, el coste del máximo común divisor exacto y el cuadrado de criba en un periodo de 33915 enteros, con omisiones por pendiente y por resultante. En dos configuraciones de once clases contrasté (37) para sus 2048 subconjuntos respectivos. Con $C=100$ hay diez de 35 aristas bajo el corte de (38) en una y cero de 55 en la otra.

Los parámetros de los ejemplos comprueban identidades e hipótesis locales. No certifican asintóticas ni construyen una sucesión de uniones escasas. No ejecuté Lean, ni cambié la coordinación o el estado matemático.

~~~text
CONTROL_OK (33, '1637/30000', '159/250000') (378, 366, 99388) (1296, 26, 6) (5, 589296, 299669) (-83, -16, 61) (30, 29282) (150, 627056640) (85, 15895, 6946115) (74, 21, 8, 3) ((4, (3, 3)), (4, (8,)), (3, ())) (20, 791) (33915, 8561, '2040/5153') ((35, 10, 6), (55, 0, 11))
VIOLATION: prefijo de Hadamard, productos módulo p, Möbius en las dos ventanas, repetición entre franjas, confundir clases y segmentos, tercer representante, producto de módulos solapados, segundo primo de la pareja, diagonales ausentes, inclusión de extremos, sustituir el mcd por divisibilidad, diagonal de la criba, masa bajo el umbral
~~~

Las huellas SHA-256 de estas dos salidas contando el salto final son `605b1a8e280eb9200ffa9a9a35f30a9fc9b272593f6733f6f6f336b053482b0f` y `46827932202dfac3f2a313d858d2e46e6375702163138ca109e30d045a4f6a79`.

El comando `python3 tools/check_public.py` devolvió código 0 y `3233 archivos, 540 módulos, 338 lemas y objetivos, 227 investigaciones y 5 reservas. Control local OK.` El comando `git diff --check` terminó con código 0. Como los dos ficheros son nuevos y siguen sin añadir al índice, comprobé también cada uno con `git diff --no-index --check /dev/null "$ruta"`. No hubo diagnósticos de espacios en blanco.

**Huellas SHA-256** de la evidencia de B-365, las fuentes fijadas, los textos suplementarios y los controles, en ese orden.

~~~text
10dc5bbe2cdc5edcdcee9f4313cc4a1dc9458b69d9fb8b94b9497a25b95ee658  research/packets/segmentos_propios/informe.md
7c05b7d0efa76fd843c999c1d5c75694967c359b98a1bec2d77987c853ce7270  research/packets/segmentos_propios/verificar.py
63c23e2375615186654c90ba6b1403c1a94ba7cc61d98514192069dfe58c9912  research/packets/segmentos_propios/gate0_receipt.json
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
185a8a83d6d7ec806df5d82aff7d6b6bd12777f7c5054e6f4067773e6abd8196  research/packets/arcos_incidencias/alcance.md
9f9d13f9b5b21eea4dd42da558d72de15afa34a5b217c54f0a641da728d82661  research/packets/arcos_incidencias/informe.md
d54cbd560f6cf041edd68bfa4aa7c2ec73024a0cc6815809f308dd664e768f22  research/reviews/lectura_arcos359/informe.md
533910a3a20dac2f15be1c577f38afd5025a629eb32008d99d65ebd6e0a876c3  research/packets/rango_sin_segmentos/informe.md
054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d  research/packets/rectas_digitos/alcance.md
57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c  research/packets/anclas_rigidas/alcance.md
76a8c49d69912f32fd5ddc974f94a6840ded26e56294f9216cae4aa8c84d9c4f  research/packets/rango_sin_segmentos/alcance.md
ad677b74ae3306937fc4194d35a747e6b92b08374664958d8d83d9fabc3d40d0  research/reviews/lectura_rango362/informe.md
08000ab5b47b083833d89cded556a793503269fbe7b3f4372b6cb237ea053bb4  research/packets/vecinos_fijos/informe.md
f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067  research/packets/rectas_digitos/informe.md
f1e22704163c104fb77989736a01ec5529f59079a3a8e11e2fa09a8c28762349  research/packets/descuento_general/informe.md
811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429  research/packets/anclas_rigidas/informe.md
5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7  research/packets/arcos_incidencias/verificar.py
8cb7580c0d49869e6f879335a0db9f62a1ee7790cdc1c0ca7b1763242e75af13  research/packets/rango_sin_segmentos/verificar.py
210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f  research/packets/rectas_digitos/verificar.py
08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6  research/packets/anclas_rigidas/verificar.py
f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213  research/packets/vecinos_fijos/verificar.py
2460373b67ab4644d525718fcd3d25a697095fec1731a4752b29951a432a4e56  research/reviews/lectura_arcos359/control.py
7bfd1660afddb8e703ce4508855d7a9a14d1d6ac1fa85deb230443e2462f0362  research/reviews/lectura_rango362/control.py
7867f714618db6dba76072b1ac8d68e7b400cd2e9828e7d2ea39fd6add8b6e74  research/reviews/lectura_segmentos365/control.py
~~~
