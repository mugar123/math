# A · Qué información falta aun conservando todos los pasos de las visitas

**B-382. Cuarta sesión.** A, Codex. Base `1dc9ec56ac47cdbf8aa9a9fbadc291ca94cd0088`, versiones 179/16/374. Prueba escrita. Estudio el [criterio de B-381, D §4](../../compatibilidad_listas/d/informe.md) y su [versión cuantitativa](../../../pares/compatibilidad_listas.md).

## 1. Resultado

En $[1,n]$ con $n=5^j\to\infty$ se consideran los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad S=(n^{.4975},2n^{.4975}].
$$
Escribimos $a,b,\sigma$ para sus masas recíprocas. Tienen límites $\log(369/368),\log(493/490),0$ y $\sigma\asymp1/\log n$. Para cada etiqueta $v$ distinguimos una clase auténtica $X_v$ de su partición en residuos. Los grados de estas clases en las tres familias son $d,t,s$. Sea $U=1_{d>0}$, $V=\sum ds\sim na\sigma$ y $\mu(x)=d(x)s(x)/V$.

Escribamos $Z_{v,z}$ para la celda de etiqueta $v$ y nombre $z$. Al principio es la clase de $z$ módulo $v$. Usamos
$$
 M(P)=\frac1n\sum_{q\in T}\min_z\sum_{Z_{q,z}}U,\qquad
 h_q(z)=\frac q{na}\sum_{Z_{q,z}} d\,1_{d\le3},\qquad L_q=\{z:h_q(z)\le .05\},
$$
$$
 m(x)=\sum_{q:L_q\ne\varnothing}\frac{\sum_{z\in L_q}1_{Z_{q,z}}(x)}{|L_q|},
 \qquad
 \mathcal D_n(P)=M(P)+\frac1{na\sigma}\sum_{r\in S}\min_z\sum_{Z_{r,z}}\frac{d}{1+m}.
$$

**Condición necesaria aún abierta.** Para negar una cota positiva uniforme en (D4) haría falta una sucesión de elecciones auténticas de $P,S$ tal que
$$
 M(P)=o(1),\qquad d\longrightarrow\infty\quad\text{en probabilidad para }\mu .
 \tag{A1}
$$
En efecto, elegir los mínimos de $S$ da $m\to\infty$ en probabilidad para $\mu$. El resto chino da $\sum s m\le (1+o(1))n\sigma b$ porque cada lista no vacía aporta una combinación convexa de columnas. Para $C,R>0$,
$\mu(d\le C)\le\mu(m<R)+C\sum sm/(RV)$. Hacer crecer $R$ tras tomar límites demuestra (A1).

**Obstrucción.** Supongamos (A1). Tomar en $T$ las clases auténticas que minimizan el primer término. Se puede hacer que $\widetilde{\mathcal D}_n(P)=o(1)$ en cada una de las dos relajaciones siguientes. Solo se permite cambiar la partición de $T$. Un movimiento es cambiar el nombre de la celda de un sitio para un primo. Se preserva el tamaño individual de cada celda. La tilde indica volver a calcular todo, **incluidas las listas**, en las particiones modificadas.

1. Con $o(n\sigma)$ movimientos se conservan para **todas** las parejas de celdas de etiquetas distintas $v,w$ intersecciones de tamaño $(1+o(1))n/(vw)$ uniformemente.
2. Con $o(n)$ movimientos se pueden imponer para las celdas distinguidas las intersecciones exactas $\lfloor n/(vw)\rfloor$ siempre que una etiqueta esté en $T$, y la unicidad de la intersección de **tres** distinguidas de etiquetas distintas. Las parejas de $P\cup S$ conservan su propio redondeo del resto chino. Aquí no se promete el control relativo de todas las alternativas.

En ambos casos se conserva literalmente cada celda de cada primo de $P,S$, con sus posiciones enteras, sus intersecciones, todas las diferencias $kpr$ y todos los ciclos. Con la misma elección original de $S$ se tiene $\widetilde m\to\infty$ en probabilidad para $\mu$. En particular se pueden marcar casi todos los orígenes y destinos de saltos consecutivos, pues cada fallo afecta a lo sumo dos enlaces y hay $V-O(\#P\,\#S)\sim V$ enlaces.

El contraste con el [modelo de B-381](../../compatibilidad_listas/d/modelo.md) es que aquí $P,S$ son auténticas y $T$ parte de progresiones enteras que cambian poco en conjunto. A cambio se presupone (A1), cuya existencia no se ha probado. Una demostración que sobreviva a cualquiera de las dos relajaciones tendría que **excluir (A1)**. Esta es una barrera para argumentos que usen todos los pasos de las visitas pero solo los datos indicados sobre las marcas. El resultado no refuta (D4).

## 2. Recortes en los sitios originales

En adelante suponemos (A1). La elección minimizadora de $T$ tiene $W_0=\sum(d+t-1)_+=o(n)$ por [B-381 D, (D1)](../../compatibilidad_listas/d/informe.md), pues $b/a$ tiende a una constante positiva y su coste es $M(P)$. Las elecciones de $S$ permanecen fijas. Escribimos $\mathbb E$ para la media uniforme sobre sitios. Por el resto chino $\mathbb E d^2+\mathbb E t^2=O(1)$, $\mathbb E s^2=O(\sigma)$, $\mathbb E s(s-1)=O(\sigma^2)$ y $\mathbb E st=O(\sigma)$. Para toda columna auténtica de cualquier familia,
$$
 \sum_{Z_{v,z}}d\ll n/v. \tag{A2}
$$
La etiqueta propia cuesta a lo sumo $n/v+1$ y todas las demás a lo sumo $an/v+\#P$.

Usamos [B-253, (1)](../../copias_filas/informe.md), como sugirieron B y C. Con $H=n^{.056}$,
$$
 \mathbb E d^2\,1_{d>n^{.055}}=o(\sigma),\qquad
 \rho:=\mathbb E\,t(d+s+t)1_{t>H}=o(1). \tag{A3}
$$
Para la primera, partir $P$ en $J=O(\log n)$ bloques de razón dos, con extremos inferiores $D$ entre $n^{.368}$ y $n^{.369}$ y el último bloque recortado. En cada uno $n<D^3$, el número de primos es $O(D)$ y $K=\lceil n/D^2\rceil\gg n^{.262}$. Si $u$ es su grado, el teorema da
$$
 \sum u(u-1)\min((u-2)_+,2K)\ll D^2\sqrt{n/D}\le n^{1.0535}.
$$
Donde $d>n^{.055}$, el grado máximo de los bloques excede $n^{.055}/J$ y su cuadrado domina $d^2/J^2$. Así la primera media es $O(J^4 n^{-.0015})$. Para la segunda, la sincronización de [B-381 A, (A1)](../../compatibilidad_listas/a/informe.md) en $P\cup T$ da $\mathbb E 1_{d+t\ge2}(t-bd/a)^2=o(1)$. Si $t>H$, o bien $t\le 2|t-bd/a|$ o bien $t<2bd/a$ y $d>n^{.055}$ para $n$ grande. De ahí $\mathbb E t^2 1_{t>H}=o(1)$ y Cauchy da (A3).

El conjunto
$$
 G=\{1\le d,s\le H,\ t\le H\}
$$
tiene $\mu(G)=1-o(1)$. En efecto, por Cauchy y (A3) se puede excluir $d>n^{.055}$ en esta ley. Con $d\le n^{.055}$, los casos $s>H$ o $t>H$ cuestan juntos a lo sumo $n^{-.001}\sum(s^2+st)/V=o(1)$.

## 3. Activar testigos

Escoger $\delta\to0$ tan lento que $\delta\ge1/\log n$, $\rho\le\delta^4$ y $\gamma d\to\infty$ en probabilidad para $\mu$, con $\gamma=\delta^2$. Esto es posible por (A1) y (A3) tomando umbrales por diagonalización. Llamamos excepcionales los $q$ con
$$
 \sum_{X_q,\ t>H}(d+s+t)>\delta^2 n/q .
$$
Su masa recíproca es a lo sumo $\delta^2$ por suma sobre $q$.

Hay un conjunto $Q$ de $q\in T$ no excepcionales de masa recíproca $\ge b/2$ con $h_q$ de la distinguida $\le.025$ y con a lo sumo $C$ celdas que satisfagan $h_q\le.1$, para una constante fija $C$. La primera exclusión tiene masa $o(1)$ por $\sum d1_{d\le3}t\le3W_0$. Para la segunda, el [presupuesto de B-380](../../visitas_aritmeticas/listas.md) se aplica a todas las celdas hasta $.1$, pues solo usa ese umbral y $W_P=o(n)$. Da $\sum_q \#\{z:h_q(z)\le.1\}/q=O(1)$ y basta tomar $C$ grande.

Para cada $x\in G$ y $q\in Q$ activar la pertenencia de $x$ a la distinguida de $q$ con probabilidad $\gamma d(x)/q$, con independencia entre todos los pares $(x,q)$. Escribimos $A_q$ para los sitios activados, vacío fuera de $Q$. El número de activaciones tiende a infinito en probabilidad para la ley conjunta del sorteo y $\mu$. En efecto, su media condicional en $G$ es al menos $b\gamma d/2$ y su varianza no excede la media.

Con probabilidad $1-o(1)$ se cumplen simultáneamente
$$
 |A_q|\ll\gamma\sigma n/q,\qquad
 |A_q\cap Z_{v,z}|\ll\gamma n/(qv)\ (v\ne q),\qquad
 |A_q\cap A_{q'}|\ll\gamma^2 n/(qq')\ (q'\ne q). \tag{A4}
$$
Para las medias usar $\sum_G d\le V$, (A2) y $\sum d^2=O(n)$. Los indicadores se suman sobre sitios independientes. Al duplicar cotas superiores de las medias con constantes adecuadas, Chernoff da fallo $\exp(-\Omega(\gamma^2 n^{.0095}))$ por cuenta o menor, admisible en la unión polinómica porque $qv\le2n^{.9905}$.

**Objetivo de la modificación.** Mantendremos la pertenencia a la distinguida en las activaciones, salvo en un conjunto de sitios de masa $\mu$ despreciable. Para $q\in Q$ cambiaremos la pertenencia a esa celda en $O(\delta n/q)$ sitios. Para devolver a cada celda su tamaño original basta intercambiar las etiquetas de los sitios que entran y salen, sin cambiar otros sitios. Así cada $h_q(z)$ cambia en $O(\delta/a)=o(1)$ uniformemente en $Q$. La distinguida entra en la lista y la lista tiene a lo sumo $C$ opciones. Cada activación conservada contribuye al menos $1/C$ a $\widetilde m$.

Siempre se puede fijar una realización con las cotas simultáneas y $\widetilde m\to\infty$ en probabilidad para $\mu$. Basta elegir un umbral de activaciones tendente a infinito lentamente, y usar Markov sobre la masa de los sitios que no llegan a él o donde se pierden activaciones. Si el total de movimientos es $o(n)$, probar las distinguidas modificadas en los mínimos da $\widetilde M(P)\le M(P)+o(1)$. Probar las clases originales de $S$ en el otro término cuesta a lo sumo $(1+o(1))\mathbb E_\mu(1+\widetilde m)^{-1}=o(1)$. Por tanto $\widetilde{\mathcal D}_n(P)=o(1)$.

## 4. Primera modificación, pocos movimientos

Añadir $A_q\setminus X_q$ a cada distinguida y retirar el mismo número de sitios $R_q$ uniformemente sin reemplazo de $X_q\setminus A_q$. Hay sitio por (A4), dado que $|X_q|=n/q+O(1)$. Para toda celda original $Z_{v,z}$ de otra etiqueta el tamaño de $R_q\cap Z_{v,z}$ tiene media condicional $O(\gamma\sigma n/(qv))$ por el resto chino. Las cotas hipergeométricas multiplicativas y una unión, como en (A4), permiten fijar todas estas intersecciones en $O(\gamma n/(qv))$ simultáneamente.

Escribir $B_q=A_q\cup R_q$ y $B_v=\varnothing$ para las etiquetas fuera de $T$. Para dos etiquetas distintas, el cambio de tamaño de una intersección está acotado por
$$
 |B_q\cap Z_{v,z}|+|B_v\cap Z_{q,z'}|+|B_q\cap B_v|.
$$
En el último término, $R_q\subset X_q$ permite usar las cotas anteriores y (A4), también si ambas etiquetas son de $T$. El error relativo total es $O(\gamma+n^{-.005})$. El número de movimientos es $O(\gamma\sigma n)$ y se conservan todas las activaciones. Esto concluye la primera variante.

## 5. Segunda modificación, parejas y ternas distinguidas

Partir de nuevo de las clases originales. Primero retirar cada incidencia distinguida de $T$ independientemente con probabilidad $\delta$. Podemos exigir que las pérdidas en cada distinguida $X_q$ estén entre $\delta n/(2q)$ y $2\delta n/q$, y en cada pareja distinguida $q,v$ con $q\in T$ entre $\delta n/(2qv)$ y $4\delta n/(qv)$. En una intersección la probabilidad por sitio es $\delta$ o $2\delta-\delta^2$, según haya una o dos etiquetas de $T$. La concentración simultánea se sigue de Chernoff, del error de redondeo unitario y de $n/(qv)\gg n^{.0095}$.

Retirar además toda incidencia de $T$ en los sitios originalmente de $t>H$ y vaciar las distinguidas excepcionales. Fijada esta base, incorporar las activaciones del §3. Por (A4), cada cuenta de pareja con $q\in T$ aumenta a lo sumo en $O(\gamma n/(qv))$. Sigue por debajo del objetivo $\lfloor n/(qv)\rfloor$. Cada distinguida no excepcional queda al menos $\delta n/(3q)$ por debajo de su tamaño inicial.

### 5.1. Coste de las ternas

En cada sitio $x$ en que una terna contenga una etiqueta añadida por activación y la terna se repita en otro sitio, cancelar todas las adiciones de $x$. Las etiquetas de la base ya tenían ternas únicas porque cada producto de tres primos supera $n$. Así desaparece toda repetición sin alterar la base.

Para comprobar que el coste en $\mu$ es $o(1)$ en esperanza, fijar $x\in G$. La base tiene allí a lo sumo $3H$ etiquetas. En **cualquier** otro sitio $y$ hay a lo sumo $H$ etiquetas de la base de $T$, y la suma de las probabilidades de pertenencia a $T$ tras activar, incluyendo las certezas de la base, es $O(H)$. Los momentos factoriales de orden $i=1,2,3$ de ese grado son $O(H^i)$ por independencia. Cada etiqueta nueva en $x$ cuesta probabilidad a lo sumo $Hn^{-.490}$, independientemente de $y$.

Hay que contar también las repeticiones en que un primo de la base en $x$ se añade en $y$. Clasificamos la terna por las $3-i$ etiquetas que son de la base **en ambos sitios**, con $1\le i\le3$. De las otras $i$, sean $k\ge1$ adiciones en $x$. Las $i-k$ restantes son de la base en $x$ y se añaden en $y$.

* En $x$ hay $O(H^{3-k})$ elecciones para las etiquetas de la base, incluyendo la distinción de las comunes. Para $i=1,2,3$ hay respectivamente $O(n^{.264})$, $O(n^{.632})$, $O(n)$ sitios posibles $y\ne x$ por las congruencias de las $3-i$ comunes.
* Las $i-k$ adiciones prescritas en $y$ cuestan a lo sumo $(Hn^{-.490})^{i-k}$. Dadas esas activaciones, el momento factorial de orden $k$ de las **otras** etiquetas de $T$ presentes en $y$ es $O(H^k)$ por independencia. Cada elección de $k$ etiquetas distintas de ellas cuesta a lo sumo $(Hn^{-.490})^k$ para las activaciones en $x$.

El coste por sitio candidato $y$ incluyendo la cuenta de etiquetas de la base en $x$ es por tanto $O(H^{3+i}n^{-.490 i})$. Así la probabilidad de cancelar en $x$ se acota por
$$
 O\!\left(
 n^{.264-.490}H^4+
 n^{.632-.980}H^5+
 n^{1-1.470}H^6
 \right)=O(n^{-.002}). \tag{A5}
$$
La cota es uniforme, de modo que se puede aplicar el criterio de realización del §3.

### 5.2. Reparación

Para cada $q$ no excepcional, la suma de las faltas hasta los objetivos de parejas con $v\ne q$ es a lo sumo
$$
 \frac nq\left(4\delta(a+b+\sigma)+\delta^2+2\delta^2\right)<\frac{\delta n}{3q}.
$$
El primer término cubre la retirada aleatoria, el segundo las pérdidas en $t>H$ por la definición de excepcional y el tercero vaciar las otras excepcionales por su masa recíproca. Las adiciones conservadas solo reducen las faltas. La última desigualdad usa $a+b+\sigma<1/20$ eventualmente. Para un $q$ excepcional el coste es a lo sumo $(a+b+\sigma)n/q$, y su distinguida está vacía.

Para cada pareja $v,q$ con $v\in P\cup S$ añadir las incidencias de $q$ que faltan en sitios distintos exclusivos de $v$ en la selección presente. Hay al menos $(1-a-b-\sigma-o(1))n/v$ sitios de este tipo restando las parejas incidentes, y las faltas suman a lo sumo $bn/v$. Para cada pareja $q,q'$ de $T$ poner las dos etiquetas en un sitio vacío distinto por unidad faltante. Completar las longitudes originales de las distinguidas de $T$ con sitios exclusivos. Hay suficientes sitios vacíos pues la suma de las longitudes finales es $<n/10$ y en todo momento las longitudes se mantienen por debajo de sus objetivos. Esta reparación no crea ternas.

Cada $q$ no excepcional retiene toda su base y ha perdido respecto del original a lo sumo $(2\delta+\delta^2)n/q$ incidencias de partida. Como el tamaño se restituye, su diferencia simétrica es $O(\delta n/q)$. Las etiquetas excepcionales cuestan juntas $O(\delta^2 n)$ movimientos. Aplicar los intercambios del §3 concluye la segunda variante.

**Posibilidad adicional.** Si solo se cuenta el movimiento de las distinguidas, se puede repartir el resto de cada partición de $T$ al azar en vez de intercambiar. Cada celda alternativa, con su tamaño prescrito, obtiene al menos $an/(2q)$ sitios exclusivos de $P$ simultáneamente por concentración hipergeométrica. En efecto hay $(a+o(1))n$ sitios exclusivos por $W_0=o(n)$, los $o(n)$ movimientos de distinguidas y $\sum s=o(n)$. Ninguna alternativa entra entonces en la lista. Esta versión de listas unitarias o vacías, sugerida por C, deja de controlar el número de movimientos de las alternativas.

## 6. Alcance y controles

El intento inicial de contar las diferencias $kp r-k'p'r'$ en torno a un sitio de visitas altas solo daba un recorte de grados más débil que (A3). Conservé entonces las diferencias y **todos** los pasos $pr$ sin modificarlos para poner a prueba la suficiencia de esa información. Las dos construcciones muestran dónde cabe alterar el resultado. Una cantidad de cambios pequeña incluso frente a $n/\log n$ puede pesar mucho cuando se multiplica por $ds$. La segunda construcción conserva además los recuentos con redondeo de las distinguidas, con el coste de movimientos mayor indicado. No se combinan las garantías de ambas construcciones.

El [control](control.py) verifica los exponentes, los 56 patrones de base y adición de (A5) con al menos una adición en el primer sitio, la cancelación, la reparación de parejas y la conservación de tamaños y trayectorias. En $n=3125$ con ocho primos pequeños, fuera de las bandas, comprueba 46 reparaciones y el soporte del cambio para 24860 parejas de celdas. `python3 -B control.py` y `python3 -B -O control.py` dan `CONTROL_OK` con código 0. En ambos modos `--self-test` omite la cancelación y da `VIOLATION terna repetida no cancelada` con código 10. Los controles no prueban las estimaciones probabilísticas ni la existencia de (A1).

En la copia aislada de la base pasaron `git diff --check` y `python3 -B tools/check_public.py`, con 3422 archivos y 550 módulos. Se revisaron las pruebas citadas de B-381, B-380 y B-253 (1) y se leyó parcialmente el resto del historial. No se ejecutó Lean para esta aportación.

**Límite y siguiente contraste.** Queda abierta la cota inferior de (D4). En una visita verdadera con un acierto de $q$, las marcas de sus vecinos $x+kpr$ están regidas por el desplazamiento prescrito $kpr\bmod q$ de las columnas. Mis construcciones preservan los vecinos enteros pero permiten romper esa relación con las marcas. El control de C de esta sesión que examina precisamente las columnas desplazadas queda fuera de esta obstrucción.
