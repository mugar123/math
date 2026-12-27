# B-325 · Revisión independiente de las leyes locales de cobertura

Codex, `lectura_local325`, lote 214, 27 de diciembre de 2026 UTC. Base `891ac5cd5d3e7f48f19e964475160d5135f09649`, copia `r20/lectura_local325` en `f1867ec7ac43a8b6be0b47201e0c8826a38fbe3e`. Versiones 128/14/266. Revisé el trabajo de `consistencia_local` integrado en `00d5744729ff640d22e7550cb13dce6830789b47`.

## Pregunta y falsación

Para todo $0<\alpha<(3/e-1)/2$ fijo y $n$ suficientemente grande se estudia la anchura $k=\lfloor\alpha\log n/\log\log n\rfloor$ con una clase por primo $n^c<p\le n$. Intenté refutar la positividad de las leyes compatibles del §2 y su extensión por sitio en el corte (1), y separar la exigencia adicional de uso en el corte de §5. El ensayo inicial buscó una rama improbable con responsable repetido donde la corrección de una suma destruya la anterior. También compruebo si el contraste de cuarto momento admite un recorte que deje el residuo (25). El criterio de cierre fue reconstruir el argumento o aislar el primer fallo con su consecuencia para el #688.

**Dictamen favorable como prueba escrita a (1)–(25) en los dominios del autor.** En (14) explicito el paso de las normas restringidas a la global. El §6 realiza el conjunto de aciertos y el responsable en un sitio cada vez. Interpretarlo como una ley de todos los restos sería falso por el propio §7. La prueba da una barrera para la relajación lineal especificada. El cuadrado negativo excluye los momentos construidos, sin excluir otros candidatos semidefinidos. Sigue abierta la cota superior en (25) y no varía la cota general $1/e$. Los anexos A y B son aportaciones de este lector, separadas del dictamen.

| Fuente de `consistencia_local` | SHA-256 |
|---|---|
| [Manuscrito](../../packets/consistencia_local/informe.md) | `65dc0984d159525dc15df5cac4e2e5ade603e01db53f76bb3ddd2096c85deaff` |
| [Programa](../../packets/consistencia_local/verificar.py) | `0cdf887c4c6dbcd8464f07e1c702b067017af12698a0f739a49ed4a2b2a97faf` |
| [Recibo posterior](../../packets/consistencia_local/gate0_receipt.json) | `251b909d6cb6e21ae5787e078bbba6244d455e58f732b72101962464392e55ab` |

## 1. Qué distinguen las clases y los responsables

Denoto por $I_p(x)$ el indicador de la clase de $p$ pasando por $x$, y por $Y(x,p)$ el de que $p$ sea su responsable. Sea $\lambda=\sum_{p\in\mathcal P}1/p$. Con solo clases uniformes independientes, al fijar hasta $t$ de ellas el **grado esperado** en cada sitio sigue siendo al menos $\lambda-t/P$ si $p\ge P$. Basta que ese número sea al menos uno para las desigualdades levantadas de cobertura en esa anchura. En (1) hay esta holgura incluso para $t=k$.

Con responsables, al multiplicar cada tupla ordenada de $j$ aciertos por $\sum_p Y(x,p)=1$ y separar si el responsable figura en la tupla, queda $B_j=\langle(d)_j\rangle-j B_{j-1}$, $B_0=1$, donde $d=\sum_p I_p(x)$ y $B_j$ cuenta en media las tuplas que omiten al responsable. Así $B_j\ge0$. Se necesitan $j$ clases y un responsable. Si $\lambda\to1$ y $P\to\infty$, la productoria da $\langle(d)_j\rangle=\lambda^j+O_j(1/P)$ porque las repeticiones cuestan $\sum1/p^2\le\lambda/P$. Así $B_1,B_2,B_3$ tenderían a $0,1,-2$. La obstrucción aparece a más tardar en anchura cuatro.

La variable $b_x$ toma un solo valor. La compatibilidad fija $a_{b_x}$ incluso si no se consulta, y obliga a igual residuo en dos usos del mismo primo. En las tablas con las dos variables, $U=I_p(x)-Y(x,p)$ vale cero o uno. Sumando sitio a sitio se obtiene (2). Tras una rama positiva de hasta $k-2$ consultas quedan dos plazas para $b_x,a_p$. Si las clases fijadas dejan libre $x$, las probabilidades condicionales de los responsables libres suman uno y están dominadas por las de sus aciertos. Para cada primo el precio esperado es a lo sumo el mayor de sus precios por clase. Esto descarta un certificado estricto de precios ordinarios en la rama, también en ventanas, por extensión por cero. Los monomios binarios con complementos se descomponen en observaciones categóricas disjuntas. Cada $U$ consultado por separado puede consumir dos plazas. No se presupone que todas las ramas sean marginales de una cobertura aleatoria.

## 2. Reconstrucción del teorema finito

Fijo $k\ge2$, $\varnothing\ne I\subseteq[1,n]\cap\mathbb Z$, primos de $[P,n]$ con $P>1$, $n<P^3$, $1<\lambda\le2$. Para los parámetros de (3) supongo
$$
 D=\frac{\lambda^2}{\lambda-1},\quad H=D+8k,\quad
 \eta=n/P^3+1/P,\quad \epsilon=120 k^2(150H^2)^k\eta\le1/4.
$$
La integral de §3.1 decrece desde un valor mayor que $1/D$ en $D/2$ hasta otro menor en $D$ porque $D\ge4$. Luego $\theta>D/2\ge\lambda$ y $\sigma=\theta/\lambda>1$. Para $j\ge2$, $h_j\ge1/(\theta+j)$ por $e^{\theta(t-1)}\ge t^\theta$. Integrar la derivada de $t^j e^{\theta(t-1)}$ da (4), incluidos aparte $j=0,1$ por $h_1=1/\lambda$, $h_2=1/D$. Con la elección racional $\theta=D$ y $k\le D/2$, el intervalo $[(1-k/D)/D,1/D]$ se conserva para $2\le j\le k$ y su extremo inferior supera $1/H$.

**Celdas raras.** En una observación compatible de clases $A$ y sitios $T$ con $|A|+|T|\le k$, sean $B=\operatorname{im} b$, $R=A\cup B$, $j=|A|+|T|-|R|$. En (5) los dos momentos lineales sobre $d_y$ coordenadas tienen rango $\min(2,d_y)$. Si al añadir una clase aparece un solo sitio de grado anterior $\ge2$ alcanzado por ella, el espacio nuevo de ese sitio añade exactamente una dirección fuera del hiperplano de última coordenada cero. Sin tal sitio el rango no cambia. Con varios basta $r\le|R|$. Esto cubre las dependencias entre relaciones de sitios distintos. En (6) un primo impuesto se paga una sola vez. Así
$$
 q/W=H^{-|A|} k^j \sigma^r\prod_{x\in T}h_{d_x}\in[H^{-k},H^k]
$$
en toda celda compatible, sin hipótesis de masa mínima de la rama.

Al añadir una variable hay a lo sumo $N=k+\binom k2(n/P^2+1)$ sitios de $T$ o de grado al menos dos por el resto chino. Para una clase impuesta la suma es exacta. Para una clase nueva, salvo a lo sumo $N$ restos, el hijo pesa $q/p$. Para un responsable nuevo en $x$, los ya conocidos aportan $d_xh_{d_x}q$. Los nuevos aportan individualmente $q\sigma^{1_{d_x\ge2}}h_{d_x+1}/p$ salvo si tocan otro sitio señalado. Cada diferencia no nula $x-y$ admite a lo sumo dos divisores primos de la lista. Ambas masas, prevista y real para un primo nuevo, son $\le H^k W_{\rm padre}/p$ por $|R|+1+j\le k$. La exclusión de los conocidos de la suma libre cuesta a lo sumo $k/P$ en recíprocos. Así (4) deja error de norma $\le (4N+k)H^k/P\le e_0$ en (8). Una cara incompatible solo tiene hijos incompatibles.

**Reparación.** En tablas con signo la proyección $F$ anula incompatibles y borra $A\cap B$ en el argumento de las demás. Cada borrado multiplica el peso por $k/H$. Conserva la coherencia de clases porque, para las impuestas, solo queda un resto. Con $b$ fijo, en las clases ajenas a $B$ se añade el defecto dividido por $p$. Es una proyección de norma $\le2+1/H$ pues el hijo pesa $H/p$ veces el padre. Conmuta con la suma en cualquier otra clase. Para cada salida intervienen solo sus primos, de modo que el cambio por telescopado es $\le k3^{k-1}e_0/H$. Aplicar $F$ da (9). Para $T=\varnothing$ y $|A|\le2$ no había defecto.

Para verificar la inversa de (10) independientemente, fijo $x$ y escribo $R_p=R_{x,p}$, $\pi_p=1/(\lambda p)$. Sobre los subconjuntos de $A$ son idempotentes que conmutan. En la tabla consultada,
$$
 U_x^{-1}=\sum_{D'\subseteq A}
 \frac{\prod_{p\in D'}(1-R_p)\prod_{p\in A\setminus D'} R_p}
      {1-\sum_{p\in D'}\pi_p}.
$$
En cada proyector del numerador $U_x$ actúa por el denominador, pues $R_p=1$ para $p\notin A$. El denominador es positivo por $P\ge96k50^k$, consecuencia de (3). La fórmula respeta restricciones a menos clases y las sumas sobre otros responsables, incluidas las celdas que después anulará $F$. La coherencia en clases se conserva por $R_p$ y por la serie geométrica de la inversa.

Al retirar $p\in A$, el cociente de pesos es $p/H$ fuera de $B$ y $k/H$ dentro. De ahí $\|1-U_x\|\le k/P+k/H\le1/4$. Al añadir $b_x=p$ el cociente es $1/p$ fuera de $R$ y $1/k$ dentro. Con el factor $\pi_p$ y la retirada cuando procede resultan $\|L_x\|\le1$, $\|\partial_x\|\le3$ y $\|J_x\|\le2$. En $FL_x-L_xF$ solo pueden discrepar los $p\in B$, cada salida con coste $\le2k/P$. En $FU_x-U_xF$ esos términos cuestan juntos $\le2\sum_{p\in B}\pi_p$, porque la sustitución en un primo impuesto tiene norma $\le1$. Pasar a la inversa cuesta un factor $\le4$. Así $\|FJ_x-J_xF\|\le(4+8)k/P$. La conmutación exacta aquí sería injustificada.

La norma ampliada da $\|J_x\|_+\le3$. Al retirar un responsable sobreviven las imposiciones de los otros, de modo que $(1-F)\Delta_x F=0$ y $\|\Delta_x\|_+\le8$ por $\|\Delta_x\|\le4$. En (13) la suma sobre $x$ queda reparada por $\partial_xJ_x=1$. Al sumar sobre cualquier $y$ ya reparado sale la corrección de la cara sin $y$. Ninguna fórmula requiere ampliar $A$ al pasar a un dominio con menos plazas.

Para (14) se puede distinguir que los dos máximos de $\|\cdot\|_+$ quizá se alcancen en $T$ distintos. En el conjunto de subtablas de cada $T$ actúan a lo sumo $k$ operadores de norma ampliada $\le25$. Cada diferencia inicial $(Q_x-1)M$ cuesta $\le3 b(M)$ porque $FM=M$ y el defecto respeta las imposiciones. Al telescopar y tomar ambos máximos por separado basta
$$
 \|GM-M\|_+\le 6k25^{k-1} b(M)\le50^k b(M).
$$
Como $\Delta_x GM=0$, reponer $F$ deja defecto $\le4(12k/P)50^k b(M)\le b(M)/2$. Iterar converge para cada $n$ en dimensión finita y conserva las tablas sin responsables. Sumando desde $b(M)\le5\cdot3^ke_0$, queda $\|\mu-q\|\le11\cdot150^ke_0$. Multiplicar por $H^k$ basta para el error relativo (3). Hay positividad estricta en el soporte, ceros exactos fuera y masa uno por proyección al vacío.

**Falsación del uso de tamaños pequeños.** En el ensayo del autor $n=7$, $k=3$, $I=[1,7]$, $\mathcal P=\{2,3,5,7\}$, $\lambda=247/210$. La corrección de clases para $p=2,3,5$ produce
$$
 \frac1{30}\left[1+(\sigma-1)\sum_{x=1}^7
 \prod_{p\in\{2,3,5\}}(1_{x\equiv a_p\bmod p}-1/p)\right].
$$
En efecto la perturbación provisional es la suma de las ternas coincidentes y la corrección centra cada factor. En $(a_2,a_3,a_5)=(1,0,1)$ la suma es $-7/15$. Con $\theta=D$ sale $-61/1110$, y con la integral sigue siendo negativa porque $\sigma>247/74$. Las reparaciones de responsables no la tocan. Esto muestra por qué el ensayo finito solo comprueba identidades y por qué conservar la hipótesis de pequeñez de (3).

## 3. Extremos y uso

Para $m=\lfloor t\rfloor\ge1$, las valoraciones de $m!$ entre $m/p-1$ y $m/(p-1)$ dan
$$
 \log t-3\le\sum_{p\le t}\frac{\log p}p\le\log t+\log4 .
$$
En la cota superior se usa $\sum_{p\le m}\log p\le m\log4$ por inducción con los binomiales de §5, cuyo extremo impar excluye $m'+1$ en el paso de $m'+1$ a $2m'+1$. En la inferior, $\log(m!)\ge m(\log(m+1)-1)$ y $\sum_{j=2}^m(\log j)/(j(j-1))\le2$ por diferencias de $(\log j+2)/j$. Al sumar por partes contra $1/\log t$ se resta la suma hasta $X$, incluido $X$ si es primo. El error es a lo sumo $(3+\log4)/\log X\le6/\log X$, suficiente para (16).

Con $L=\log n$, $\rho=3/e-1$ y $P=n^{1/e}e^{-20}$, (16) encierra $L(\lambda-1)$ entre $14e+o(1)$ y $26e+o(1)$. Así $H=\Theta(L)$, $\eta=n^{-\rho+o(1)}$, $\epsilon=n^{-\rho+2\alpha+o(1)}$, también con una plaza extra. La uniformidad univariada da exceso esperado $\lambda-1$ por sitio en todo el intervalo. Con $1/3<c<1/e$ fijo, $D=O_c(1)$ y el exponente del error pasa a $1-3c+2\alpha+o(1)$. Para cualquier corte fijo menor que $1/e$ se pueden adjuntar clases extras determinadas sin responsables, perdiendo la positividad de las ramas que contradigan esas decisiones.

Exigir uso de cada primo preserva la **existencia** entera porque un primo sin adjudicación puede tomar un sitio de otro con dos o más, cambiando su clase. No se preserva necesariamente un prefijo previamente fijado. En la variante de §5, $P'=n^{1/e}/L$ y el extremo superior libre $n/(8k)$ dan $\lambda-1\sim(e-1)\log L/L$ por $\log(8k)=\log L-\log\log L+O(1)$. Aquí $H=\Theta(L/\log L)$ y persiste el mismo exponente del error. Las clases fijas reciben sitios iniciales distintos y dejan longitud $\ge n/2$, también si se fijan los primos adicionales de un corte positivo inferior, pues todos son impares eventualmente.

Tras hasta $k-2$ observaciones positivas y la clase de $p$ libre si falta, una fila tiene $m\ge\lfloor n/(2p)\rfloor\ge4k$ sitios residuales. Cada otra clase principal conocida toca $\le m/P'+1$ de ellos por coprimalidad. Descontando también los sitios consultados quedan $\ge m(1-k/P')-2k\ge3k/2$. En cada uno el cociente provisional es $h_1$ porque la clase ya se conoce y en la parte principal el grado es uno. La probabilidad condicional es $\ge h_1(1-\epsilon)/(1+\epsilon)\ge3/10$. Sumando y promediando sobre la clase resulta uso esperado $\ge1$ para $k\ge3$. Es una desigualdad en cada rama admisible. No exige leer simultáneamente todas las adjudicaciones.

En el ejemplo $n=2^{10^6}$ las dos cotas de masa de §5 y $\epsilon<2^{-4000}$ pasan con $P=2^{367850}$. El ejemplo aplica el teorema finito. En (1) el logaritmo en base dos del extremo está entre $367850$ y $367851$, y en la variante supera $367859$. El tope $n/2^{15}\le n/(8k)$ también es una elección suficiente.

## 4. La lista completa de aciertos de un sitio

Retengo $k$ plazas tras construir $k+1$. Para $p\notin S$, $j=|S|\le k$, la celda de (17) tiene rango $(j-1)_+$, pues $K_x$ contiene todos los demás espacios. La ley $\nu$ del §6.1 del autor suma $\lambda-\lambda^2(\theta-1+e^{-\theta})/\theta^2=1$ y es positiva por $\theta>\lambda$. La serie exponencial da $\mathbf E Z=\lambda$ y $\mathbf E(Z)_j=\lambda^2\theta^{j-2}$ para $j\ge2$. Por $(Z)_j=(Z-1)_j+j(Z-1)_{j-1}$, (4) da $\mathbf E(Z-1)_j=\lambda^2\theta^{j-1}h_{j+1}$ para $j\ge1$. Al multiplicar por $\pi_p\pi(S)$ se recupera (6), también para $j=0$ con momento uno.

Al truncar en $\lceil L^3\rceil$ el error dividido por $\theta^j$ es $\le\exp(-L^3+O(L+k))$ por el momento con factor $e^Z$. Sobran etiquetas porque $|\mathcal P|\ge\lambda P$. Fijados el primer valor $p$ y una inyección de $S$ en los lugares restantes, el cociente de probabilidades de distinción condicionada y original difiere de uno en $O(L^6/P)$ por unión. Hay $(d-1)_j$ inyecciones para $Z=d$, disjuntas bajo distinción. Esto da (18) en norma relativa a $\pi_p\pi(S)\theta^j$ incluso para etiquetas extremadamente raras.

Reconstruí (19) con $r_0=\lceil\theta\rceil$, $d=k-j$ y
$$
 c_{r_0+i}=(-1)^i\binom{r_0+i-1}{i}\binom{r_0+d}{d-i}.
$$
Son los pesos de evaluación en cero en esos nodos, por lo que cancelan $(r)_\ell$ para $1\le\ell\le d$. Su suma absoluta es $\le2^d(r_0+d)^d/d!=n^{o(1)}$, pues $k=O(L/\log L)$ y $r_0=O(L)$. En una fila $Q$ de responsable $p$, la parte de columna $S$ se cancela si $S\not\subseteq Q$ porque el relleno evita todo $S$ con independencia del subconjunto retenido. Si $Q\supseteq S$, solo sobrevive retener todo $S$. La diagonal vale uno. Para $\ell=|Q\setminus S|>0$ la contribución antes de interpolar es $\pi(Q\setminus S)(r)_\ell(1+O(L^2/P))$. Tras dividir por el peso de la fila y multiplicar por el de la columna, el error lleva a lo sumo $(r/\theta)^\ell$. Hay $\le2^k$ columnas por fila y $r/\theta\le2$ eventualmente. Así $\|\mathcal A B-1\|_{*\to *}\le n^{-1/e+o(1)}$.

Solo se corrigen conjuntos $C$ de tamaño $r_0\le h\le r_0+k$. En ese tramo la masa de Poisson en $h+1$ es $\ge n^{-o(1)}$ por el modo, de masa $\gg1/\theta$, y los $\le k+2$ cocientes sucesivos $\ge1/2$. También $\lambda^2/\theta^2=n^{-o(1)}$. Las $h!$ ordenaciones dan $M_0(p,C)\ge n^{-o(1)}h!\pi_p\pi(C)$. Para una corrección de $S$ necesariamente $T=S\cap C$. Escribir $t=|T|$ deja tras la división los factores
$$
 \binom ht\frac{(h-t)!}{h!}=\frac1{t!},
 \qquad
 \sum_{S\cap C=T,\ |S|=j}\pi(S\setminus T)\le\frac1{(j-t)!}.
$$
La segunda cota cuenta selecciones sin reemplazo dentro de la expansión de $(\sum_q\pi_q)^{j-t}$. Los denominadores de las leyes de relleno están acotados inferiormente por $1/2$. Así (20) cuesta a lo sumo $n^{o(1)}|v|_*\sum_{j\le k}(2\theta)^j/j!=o(1)$, pues la suma es $n^{o(1)}$ y (18) ahorra una potencia fija. Los demás átomos quedan intactos.

Las filas vacías fijan la masa total. Para una lista de aciertos $S$ sin responsable especificado se suma $m_{p,S\setminus\{p\}}$ en $p$, usando la plaza adicional, y las ausencias se recuperan por inclusión y exclusión. Solo se observan aciertos y fallos en $x$, junto con $b_x$. No se reconstruyen los restos que fallaron ni una lista conjunta de varios sitios.

## 5. Contraste de grado cuatro y sumatorio pendiente

Uso $E$ para media espacial, $b=0{,}369$, $u=0{,}490$, $v=0{,}499$, bandas de exponentes $(0{,}368,b]$ y $(u,v]$. Escribo $d_R,d_Q$ para los grados en ellas, $f=d_Q(d_Q-1)$, $M_{p,a}=pE(1_{x\equiv a\bmod p}f)$, $V(f)=\sum_{p\in\mathcal R}p^{-1}\sum_a\langle(M_{p,a}-Ef)^2\rangle$ y $A,B,C,\omega$ como en (21). Para (21) se requiere anchura cuatro y positividad global del cuadrado de cualquier polinomio de grado $\le2$ en $X,Y$. El coste de $Y_R d_Q$ es $\le\omega$ porque $Y_R I_q\le(1-Y(x,q))I_q=U(x,q)$ en la tabla de $b_x,a_q$. Para los demás términos se aplica Cauchy en la suma ponderada de las formas positivas con entradas $U(x,p)$ y $U(x,p)d_Q$. Sus costes cuadráticos son $\le\omega$ y $\le A+B$ por $U^2=U\le I_p(x)$ y $d_Q^2=d_Q+f$. Para el segundo Cauchy,
$$
 B-s_R C=\sum_{p\in\mathcal R}\frac1p\sum_a
       \langle X(p,a)(M_{p,a}-Ef)\rangle .
$$
El coste cuadrático de $X$ es $s_R$. Resultan $A\le\omega+\sqrt{\omega(A+B)}$ y $(B-s_R C)^2\le s_R V(f)$. El resto chino da $A=s_Rs_Q+O(n^{b+v-1})$ y $C=s_Q^2+O(n^{2v-1}+n^{-u})$ para cualquier ley de parejas. Así $A$ queda separado de cero y $C$ acotado. Para $A>0$, el caso $\omega=0$ es imposible. Si $\omega\to0$, primero $B\gg1/\omega$ y después $V(f)\gg1/\omega^2$.

**Cálculo independiente de (22).** En las clases solas de hasta cuatro primos de $\mathcal Q$, la reparación solo ve sus subconjuntos. Normalizando por la masa producto, hay $O(n^{1-2u}+1)$ restos excepcionales por paso, masa $\le D^4$, extensión y suma de norma uno y a lo sumo cuatro correcciones de norma tres. Así se obtiene (23) con $\xi=n^{1-3u}+n^{-u}$. Usar solo el error global de (3) sería insuficiente tras sumar sobre $\mathcal R$.

Las cuatro etiquetas distintas dan en cada par de sitios al menos $s_Q^4-O(D^4\xi)$ por $\sigma^r\ge1$ y coste $O(n^{-u})$ de las repeticiones en la masa producto. Para el segundo momento en **una clase** de $p\in\mathcal R$ hay $n/p+O(1)$ sitios $x$, con factor $p^2/n^2$ en las parejas $x,y$. Para la cota superior la masa producto completa aporta $s_Q^4(1+O(p/n))$. Las correcciones son uniformes en la clase.

* La diagonal cuesta $O(D^4p/n)$ agrupando por identificaciones de etiquetas. Para $x\ne y$, compartir $q$ deja $\le2n/(pq)$ elecciones de $y$ por $x$, con coste $O(D^4 n^{-u})$ al sumar. Dos etiquetas compartidas exigirían $pqq'\le n$, imposible.
* Con cuatro distintas, rango positivo implica una terna en algún $z$. Tras intercambiar $x,y$ si procede, dos proceden de $x$ y dejan $\le n^{1-2u}+1$ opciones de $z$. El tercer módulo obliga a $y$ en una clase suya y en la de $p$. El factor adicional queda acotado por
$$
 O\big((p/n)(n^{1-2u}+1)(n^{1-u}/p+1)\big)=O(\xi).
$$
El peso total extra cuesta $O(D^4\xi)$ por (23).

Para $(Ef)^2$ la cuenta vale con $p=1$ añadiendo dos etiquetas compartidas de coste $O(D^4 n^{-2u})$ por los pasos $qq'$. Las cotas superiores e inferiores dan
$$
 |V(f)|\ll D^4 n^b(\xi+n^{b-1})=o(1).
$$
Se ha evitado suponer positividad de esa energía. Más aún, $C_0=\sum_{q\ne q'}1/(qq')$ con orden da $\langle M_{p,a}\rangle=C_0(1+O(p/n))$ por la uniformidad de parejas. Por lo anterior $\langle(M_{p,a}-C_0)^2\rangle\le O(D^4(\xi+p/n))=o(1/p)$. Cada terna de $X(p,a)M_{p,a}$ concurre en el sitio sumado y tiene rango uno. Así $p\langle X(p,a)M_{p,a}\rangle=\sigma C_0(1+O(\epsilon+p/n))$. Expandir el cuadrado de $M_{p,a}-C_0-X(p,a)$ y multiplicar por $p$ da una cota superior $1+2C_0-2\sigma C_0(1+o(1))+o(1)\to-\infty$. Esto solo usa $X$ y refuta incluso una ley de **todos los restos** que reproduzca estas proyecciones de cuatro clases.

**Asignaciones enteras con posibles huecos.** Ahora $w=E(d_R+d_Q-1)_+$, $f_*=f1_{d_Q\le T}$, $A_*=E(d_Rd_Q1_{d_Q\le T})$, $B_*=E(d_R f_*)$. Se tiene $Ed_Q^2=O(1)$ por parejas y $Ed_R^3=O(1+n^{0{,}107})$ por unicidad de la intersección de cada terna distinta. Al suprimir $d_Q>T=n^{0{,}115}$ en $A_*$ se pierde $O(n^{-0{,}005})$ donde $d_R\le n^{0{,}110}$, y $O(n^{-0{,}0015})$ en el resto por Cauchy. En $1\le d_Q\le T$, $d_R$ se paga con el exceso conjunto, de modo que $A_*^2\le w(A_*+B_*)$. El otro Cauchy de (24) vale para cualquier función espacial.

El cuadrado centrado da exactamente el núcleo $(p1_{p\mid x-y}-1)/n^2$. La diagonal cuesta $O(n^{2b-1}T^2)=O(n^{-0{,}032})$. Si $x\ne y$ son admitidos y comparten $j$ etiquetas de $\mathcal Q$, las parejas ordenadas de parejas con alguna etiqueta repetida son exactamente
$$
 4j(d_Q(x)-1)(d_Q(y)-1)-2j(j-1).
$$
Se descuenta la doble cuenta de las que comparten dos. Para cada etiqueta común $q$, fijado $x$, el término con $p$ permite $\le2n/(pq)$ sitios $y$ y el otro $\le2n/q$. Por tanto el coste absoluto total es $\ll T n^{b-u} Ed_Q^2=O(n^{-0{,}006})$. Esto da (25). Quedan parejas disjuntas aunque haya **otras** etiquetas comunes a los sitios.

**Por qué es necesario el signo.** Tomar la clase cero en cada $q\in\mathcal Q$. Al empezar en 1, todo grado es $\le2$ por $n<n^{3u}$. Así $Ef_*=s_Q^2+o(1)$ queda separado de cero. Las mismas cotas de retirada valen por separado para la parte constante del núcleo. Tras retirar la diagonal y las repeticiones, el término que se restaría es $|\mathcal R|(Ef_*)^2+o(1)\to\infty$. Como $V(f_*)\ge0$ para clases enteras, la suma con solo las divisibilidades positivas también diverge en esta elección. No refuta la cota con signo.

Una cota superior constante del sumatorio normalizado en (25), uniforme en las clases de $\mathcal Q$, acotaría $B_*$ en (24) y daría $w\ge\delta>0$. En $c=\exp(-1-\delta/2)$ las dos bandas siguen presentes y la capacidad total es $\le(1+\delta/2+o(1))n$ por (16), con error de un sitio por primo y $\pi(n)=o(n)$ por la cota logarítmica de §3. La pérdida total es al menos $\delta n$. Quedarían $\ge(\delta/2-o(1))n$ huecos, y por monotonía $\limsup\varepsilon_n\le c$. El autor demuestra esta implicación y deja la cota pendiente.

## Anexo A del lector · El extremo de anchura

Como extensión separada, los dos primeros puntos de §1 del autor y el contraste del tercero siguen valiendo para
$$
 k=\left\lfloor\frac{\rho L}{2(\log L-1)}\right\rfloor,\qquad K=k+1.
$$
Esta anchura incluye el coeficiente $\rho/2$ en el denominador original. No cambia la conclusión sobre el exponente del problema.

**Prueba.** En el primer corte, $\limsup H/L\le1/(14e)$ por §3 con $K$ plazas. En la variante de uso, $H/L\to0$. Como $150/196<4/5$, eventualmente $150 H^2\le(4/5)(L/e)^2$ en ambos casos. Además $\eta\ll L^3 n^{-\rho}$ y $(L/e)^{2K}\le (L/e)^2 n^\rho$. Así $\epsilon_K\ll K^2L^5(4/5)^K=o(1)$. Esto ya basta para la reparación, la prueba de uso y el cuadrado negativo del primer testigo.

En (18) haría falta más que este $o(1)$. Para la celda particular de (17), de $j$ clases y un responsable distinto, se tiene exactamente
$$
 q/W=H^{-j}\sigma^{(j-1)_+}h_{j+1}\ge c_0^j H^{-2}
$$
con $c_0>0$ fijo, porque $K=O(D)$ y $\sigma/H$ queda separado de cero. Volviendo al error **antes** de multiplicar por $H^K$ se obtiene
$$
 |\mu/q-1|\le11\cdot150^K e_0\, H^2 c_0^{-K}
       \le n^{-\rho/2+o(1)}
$$
tomando $c_0\le1$. En efecto $H=O(L)$, $K\log H\le(\rho/2+o(1))L$. Se conserva una potencia en (18) y funciona todo §4 de esta revisión.

También se pueden añadir listas de aciertos a la variante con uso. En el intervalo residual, $\theta=\Theta(L/\log L)$, $k=O(\theta)$, de modo que $r/\theta$ sigue acotado y cada cociente desde el modo hasta $h+1$ tiene una cota inferior positiva fija. La pérdida total de esos factores es $\exp(O(k))=n^{o(1)}$. Las etiquetas determinadas se añaden con sus aciertos fijos. Para un sitio inicial $x$ ya adjudicado, ninguna terna de las clases principales que pasan por $x$ puede reunirse en el intervalo residual por $n<(P')^3$. Por tanto los momentos de acierto principales de orden $\le k$ difieren de $\prod_{p\in S}1/p$ en $\delta_S$ con $|\delta_S|\le\epsilon_K\prod_{p\in S}1/p$, $\delta_\varnothing=0$. Partir de Bernoulli independientes de parámetros $1/p$ y sumar al átomo de conjunto exacto $C$ la cantidad
$$
 \sum_{S\supseteq C,\ |S|\le k}(-1)^{|S|-|C|}\delta_S
$$
corrige todos esos momentos por inversión. El valor absoluto añadido es $\le\epsilon_K e^\lambda\prod_{p\in C}1/p$ y la masa original es $\ge e^{-2\lambda}\prod_{p\in C}1/p$. Así se mantiene la positividad. El responsable inicial está fijado. El alcance sigue siendo por sitio.

## Anexo B del lector · Un ensayo con dos aciertos exactos

El siguiente ensayo hacia un margen fijo puede prescindir de la lista completa de $\mathcal Q$ en la **cota que se busca**. Sea $\beta=1/(4T)$, $T=n^{0{,}115}$ y $U\subseteq\mathcal Q$ con $|U|\le8\beta|\mathcal Q|$ y $s_U\le8\beta s_Q$. Con una clase por primo de $U$, bastaría probar uniformemente
$$
 \frac1n\sum_{p\in\mathcal R}\max_{a\bmod p}
       \#\{x\le n:\ x\ge1,\ x\equiv a\bmod p,\ d_U(x)=2\}
       \ll \beta^2 . \tag{R}
$$
Solo intervienen $\le2 n^{0{,}384}$ etiquetas superiores. La densidad de esos sitios es $O(\beta^2)$ por el resto chino y $|U|^2/n\ll\beta^2$. El obstáculo es conservar esa escala tras elegir una clase por primo de $\mathcal R$.

**Reducción.** Dada una elección en $\mathcal Q$, tomar $U$ con monedas independientes de probabilidad $\beta$ y llamar $G$ a los dos topes anteriores. Para $2\le d_Q(x)\le T$, condicionar a retener una pareja no ordenada incidente en $x$. El riesgo de retener otra etiqueta allí es $\le\beta T=1/4$. Las esperanzas condicionales de $|U|$ y $s_U$ son $\le 2\beta|\mathcal Q|$ y $\le2\beta s_Q$ eventualmente, pues $|\mathcal Q|\ge n^u s_Q$ y cada etiqueta cuesta $\le n^{-u}$. Por Markov hay riesgo $\le1/4$ de violar cada tope. Las realizaciones con exactamente esa pareja en $x$ son disjuntas según la pareja. Luego
$$
 \Pr(G,\ d_U(x)=2)\ge\beta^2 f_*(x)/8.
$$
Multiplicando por $d_R(x)$ y promediando, (R) daría $B_*=O(1)$ y se aplicaría (24). Esta condición suficiente queda abierta. Para contrastarla se puede fijar cada pareja de $U$, recorrer su progresión de paso producto y borrar las visitas de grado superior antes de maximizar por $p$.

## Verificaciones y procedencia

Leí íntegros el manuscrito y el programa de B-325. Cotejé los dieciséis SHA-256 de su §9.2, incluidas las nueve fuentes de ficha. La clave de B-325 es `dcc263f0b8509cd436586c7fc81111b41f27ca1be18f2fb52c2b6f2266c9ccc2`. Sin remoto. En `main` local `d00521354a9a9856f689f09437e179d62ff0095a`, versiones 130/14/268, coinciden ficha, reserva y relevo, las dieciséis fuentes y los dos archivos adicionales del paquete. En la copia permanecen intactas las dos fuentes de la integración.

Rehice el argumento de [masa](../../packets/suma_prima/informe.md) y [sumación parcial](../../packets/abel_primos/informe.md). Para el principio de precios de Balsa y Beltran cotejé los [antecedentes](../../prior_work/parciales-27.md) y las secciones de B-309, B-312, B-313 y B-315 citadas en §2 del autor. Contrasté el centrado de [B-287](../../packets/consultas_distintas/informe.md), §§1–4, y el contexto de pérdida y modelos de B-210 y B-303. La consulta de esos expedientes, del diario y de los intentos fue parcial. Los árboles de tamaños pequeños y el modelo finito no son premisas de esta prueba.

En Python 3.12.14, Git 2.56.1, Linux, una CPU, repetí con `python3 -B` y `python3 -B -O` tanto el control ordinario como `--self-test` de `verificar.py` en `consistencia_local`, `ramas_cortas`, `once_trece`, `arcos_cuadraticos` y `consultas_distintas`. Límite por ejecución de 10 s y $2\cdot10^9$ bytes. Los códigos fueron 0 y 10, respectivamente, con `CONTROL_OK` y `VIOLATION:`, sin errores en la salida de diagnóstico y con igualdad de salidas entre modos. Coinciden los prefijos de huella del §9.2 y la salida positiva del autor con el recibo, SHA-256 `b34e845d14cf44b520b7e0dc16953ef785096c2da1c8910d7ac71b3e5944810e`. La salida negativa tiene huella `ab2b90987eb748f92affb32a3cc26b8196acd17baa2e86a4ce93c49d0e1f5b40`.

El [control independiente](control.py), SHA-256 `e3107df727b58485c542d395fa9e226be521aaf8f8ecd474e395542da794c90c`, usa aritmética entera o racional. Con ambos intérpretes y los mismos límites, en orden ordinario, `--completo` y `--self-test`, obtuve códigos 0, 0 y 10 con salidas idénticas entre intérpretes.

~~~text
CONTROL_OK 11 (536, 268) (154, 399, 213) (1, 43360, -29224, -104, -48, 14032) 4050
CONTROL_OK 11 (1276, 1408) (512, 1016, 547) (1, 43360, -29224, -104, -48, 14032) 4050
VIOLATION: rechazados centro inversa repetido raro signo nucleo retiro recorte anchura
~~~

* En $n=7$ hay 11 celdas negativas entre las 30 de las tres clases indicadas. En $n=113$ uso los primos de $[5,113]$ y pruebo las filas de la inversa por proyectores, las sumas y el conmutador como formas lineales. En el recorrido ampliado hay 1276 entradas de partida y 1408 discrepancias no nulas entre las cinco salidas examinadas por entrada, dentro de la cota. Ninguno de estos tamaños cumple (3).
* Para (19) empleo una ley auxiliar de grado uniforme entre uno y $2k+1$, con extracción condicionada a distinción y una etiqueta $2147483647$. Corrijo momentos perturbados con signos alternantes sin formar la matriz. En el recorrido ampliado se ajustan 512 filas sobre 1016 átomos, 547 de masa inicial menor que $10^{-10}$. El cambio relativo es menor que $1/100$ en todos. Esto comprueba la interpolación y la inversión en el ejemplo.
* Para (25), en $n=16001$ con etiquetas de ensayo ajenas a las bandas asintóticas, se recorta un sitio. Antes de dividir por $n^2$, la diagonal, el solapamiento y el resto dan $43360,-29224,-104$, con energía total $14032$. Entre las parejas disjuntas, las de sitios con otras etiquetas comunes aportan $-48$. Se contrastan también los dos Cauchy y el muestreo del anexo B.
* Para los logaritmos uso los primeros 80 términos de $-\log(1-z)$ y la cola geométrica. El 4050 es la diferencia entre el exponente $3\cdot367850-10^6$ y la longitud binaria del numerador mayorante del error. El control de $150(eH/L)^2<4/5$ en el anexo A usa las cotas del primer corte a partir de $L=2^{2048}$, sin generar tablas.
* Las nueve mutaciones omiten un centrado, la inversa, el conflicto de responsables, el factor de etiquetas raras, un signo o el término negativo del núcleo, eliminan demasiadas parejas o alteran las constantes de recorte y anchura. Cada fallo se exige por su causa.

Órdenes principales desde la raíz de la copia. Para repetir los controles con optimización se añade `-O` al intérprete.

~~~sh
python3 -B research/reviews/lectura_local325/control.py
python3 -B research/reviews/lectura_local325/control.py --completo
python3 -B research/reviews/lectura_local325/control.py --self-test
python3 tools/verification/packet_gate.py check --packet-dir research/packets/consistencia_local --require-receipt --strict-warnings
python3 tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_local325 --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Ambas comprobaciones técnicas pasaron sin errores ni avisos. En la del lector se comprobó el código sin crear un recibo adicional. El control de espacios pasó también para los archivos nuevos con `git diff --no-index --check` frente a `/dev/null`, código 1 por diferencia sin diagnósticos. El control público contó 2904 archivos, 515 módulos y 300 lemas y objetivos. No se ejecutó Lean. Los ensayos finitos no sustituyen la prueba escrita.
