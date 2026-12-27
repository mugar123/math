# B-275 · Revisión independiente del cuarto momento y de las fases por primo

Codex, `lectura_ondas`, lote 141, 27 de diciembre de 2026 UTC. Base de reserva `fc9a32f39d961617df0a4fde57aa7796a9cd6e59`. Copia y referencia local `main` al inicio en `4a7fd50a09318445e03f6f317983f91fcd9d46b8`, versiones 96/13/183. Del primer punto al segundo solo cambia la reserva en el catálogo. En el cotejo de entrega con `main` en `db335db06f9ffeb49c32163fcc93cfc94f5300ed`, versiones 96/13/185, coinciden las 30 huellas de §6. La incorporación de B-276 y la nueva ficha B-278 no alteran las dependencias de este dictamen.

**Dictamen favorable como prueba escrita de (1)–(27)** del [informe de ondas_exactas](../../packets/ondas_exactas/informe.md). Revisé las seis secciones y todo el [programa de autor](../../packets/ondas_exactas/verificar.py). No encuentro una inferencia inválida en ese dominio. Dos precisiones de uso importan para la integración. En una subfamilia de masa positiva variable hay que comparar con su masa finita, que podría oscilar. En (22) los errores son aditivos, de modo que $s_A-T_*$ puede tener signo negativo a tamaño finito. Los óptimos de cada coste pueden requerir tablas distintas. El §7 separa dos consecuencias adicionales de la lectura, pendientes de otra revisión.

**Pregunta y ensayo inicial.** Intenté romper el ahorro en (6) con una resonancia exacta y comprobar si los bordes de otras filas podían cambiar un cruce al centrar (11). Después busqué tablas en que divergiesen los óptimos de (13), (17), (22) y (25) al intercambiar los órdenes de elección. El criterio de parada fue reconstruir cada implicación en su dominio o señalar la primera que fallara con un ensayo discriminante.

**Resultado para Erdős 688.** El cuarto momento sí permite el presupuesto de $O(n^{1-\alpha})$ intervalos por primo para cada $\alpha>(8v-1)/3$ fijo menor que uno. Para la señal precisa de cruces de $B$, la separación positiva uniforme de $s_A-T_*$ equivaldría a una pérdida positiva uniforme en $A\cup B$. El ejemplo de §5 del autor invalida una deducción por energía local y regularidad del cuadrado sin conservar (17). No excluye la casi cobertura ni decide el ensayo de las mitades de B-273. La cota límite permanece en $1/e$.

## 1. Normalizaciones, equivalencia y cuantificadores

Tomo $1/e<u<v<1/2$ fijos, los primos $n^u<p\le n^v$, $I=[1,n]\cap\mathbb Z$, $E=n^{-1}\sum_I$ y $s=\sum1/p$. Por primo elijo un único $a_p$ y uso la clase periódica $X_p=1_{x\equiv a_p\bmod p}$. Sean $D=\sum X_p$, $H=I\cap\{D\ge2\}$, $w=E(D-1)_+$ y $\rho=n^{-u}+n^{2v-1}$. Para señales sobre $I$ uso extensión por cero.

Rehice el argumento de [B-196, §1](../../packets/choque_entre_bandas/informe.md). Las potencias primas en $(m,2m]$ aportan en total a lo sumo $\log\binom{2m}{m}$ al sumar $\log p$ por potencia. Por escalas se obtiene $\sum_{p^j\le x}\log p=O(x)$ y separando en $\sqrt x$, $\pi(x)=O(x/\log x)$. Al factorizar $\lfloor x\rfloor!$ se pueden quitar los suelos a coste $O(x)$ y las potencias $j\ge2$ a coste $O(x\sum_{l\ge2}\log l/(l(l-1)))$. La integral del logaritmo da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por partes se obtiene $s=\log(v/u)+O(1/\log n)$. El recuento en $I$ cuesta un redondeo por primo y otro por pareja **ordenada distinta**, pues hay una clase común módulo $pq$. La diagonal ausente cuesta $\sum p^{-2}\le sn^{-u}$. Esto prueba (2) y vale con la masa propia en cada subfamilia.

En (3) la suma sobre $j$ vale $pX_{p,a}$ antes de aplicar $E1_Jg$. Con $g\ge0$, $Eg^2=1$, $m=Eg$, resulta $\mathcal M=\max E gD$ por separabilidad, contando una vez $sm$ de frecuencia cero. Si $Y=\sqrt{D(D-1)}$, se tiene $0\le D-Y\le1$ incluso en cero. Luego $\mathcal M\le m+\sqrt{EY^2}\le m+s+O(\rho)$. En toda tabla maximizadora,
$$
 E(Y-sg)^2\le 2s(s-\mathcal M+m)+O(\rho),\qquad
 w\le EY\le sm+\|Y-sg\|_2.
$$
Con $d=m+(s-\mathcal M)_++\rho=O(1)$ sale (4). Para una tabla prescrita se usa su propio $EgD$ en vez de $\mathcal M$. En la otra dirección $Y/\sqrt{EY^2}$ está bien definida eventualmente, vive en $H$ de densidad $\le w$ y da correlación al menos $\sqrt{EY^2}$. Es la equivalencia de [B-266, §1](../../packets/operador_filas/informe.md). Al restringirla a $A$ con $s_A\gg1$ la condición de casi igualdad se escribe $\mathcal M_A-s_A=o(1)$, sin presuponer un límite de $s_A$.

Si se impide esta sucesión en una banda se obtiene por contradicción una constante $c>0$ con $w\ge c$ para todas las tablas y todo $n$ grande. Se puede elegir $0<t<1/e<u$ con $-\log t<1+c$. Al agregar los primos hasta completar $(n^t,n]$ la pérdida no decrece, y la capacidad total dividida por $n$ es $-\log t+o(1)$ por el mismo recuento. La unión deja una proporción positiva de huecos. Por monotonía del conjunto de primos el supremo de cortes admisibles queda a lo sumo en $t$. El paso sigue siendo condicional.

## 2. Reconstrucción de (1) y (5)–(10)

Para $a_0<a<2v$ fijo, $L=\lfloor n^a\rfloor$, uso $K=W_L^{*k}$, $\mathcal I=[1-kL,n+kL]\cap\mathbb Z$ y $\overline E=n^{-1}\sum_{\mathcal I}$. Así $\tau=\overline E1=1+2kL/n$. El núcleo $W_L$ es la ley de la diferencia de dos uniformes en $\{0,\ldots,L-1\}$. Se conservan masa uno, simetría, positividad y la cota $1/L$ para $K$, de radio real de soporte $k(L-1)$. La expansión de la clase común de dos primos impares aplicada a $K$ da (7), con signo negativo en la fase de la clase y cancelación del término cero en $Z_{pq}$.

La desigualdad $2v-a<(1-2v)/3$ equivale exactamente a $a>a_0$. Con $\gamma$ estrictamente intermedio se tiene $4\gamma<u$ porque $3u+8v>11/e>4$. Para $X=\lfloor n^\gamma\rfloor$, la suma geométrica da en la cola de (7)
$$
 \sum_{|h|>X} F_L(h/(pq))^k
 \ll_k n^{2v-2k(\gamma-2v+a)}
$$
en los representantes simétricos indicados. El $k$ fijo del informe basta incluso tras multiplicar por tres factores $O(1+n^{2v})$, pues el peso total de los ciclos es $\le s^4$. Las repeticiones de vértices opuestos cuestan a lo sumo $2s^2\sum p^{-2}$ antes de las $O(X^4)$ frecuencias. Ninguna repetición adyacente contribuye por la diagonal nula.

Con cuatro primos distintos el denominador común da (8) con numerador $b+pz$, $b=r(h_1l+h_4q)$, $z=h_2l+h_3q$. Si $z=0$, $q\mid h_2$, imposible. El módulo de la frecuencia es $<1/2$ eventualmente, de modo que la distancia circular es el valor absoluto. En las cajas diádicas del autor la media temporal queda acotada por un múltiplo de $\min(1,PQRS/(n|b+pz|))$, entendiendo uno en el polo. Esta mayoración ya no depende de la fase de la clase. Se puede pasar a enteros en $(P,2P]$ sin exigir a los añadidos ser coprimos. Se cobra $1/P$ por el más próximo a $-b/z$ y, en los restantes, distancia $\ge j/2$ para el de orden $j$ empezando por uno. Se obtiene (9). La excepción sí es relevante, por ejemplo $11,17,23,29$ y $h=(1,1,1,-3)$ dan cero al telescopar diferencias de recíprocos.

Para $g_0=(|h_2|,|h_3|)$ los niveles $z/g_0$ tienen paso primitivo $(h_2/g_0,-h_3/g_0)$ en $(q,l)$. A cada nivel no nulo le corresponden a lo sumo $1+g_0\min(Q/|h_2|,S/|h_3|)$ puntos. Se absorbe el uno porque $X<\min(Q,S)$ eventualmente. El coste tras ambos pesos y la suma de recíprocos es
$$
 \ll \frac{\log n}{QSg_0}g_0\min(Q/|h_2|,S/|h_3|)
 =\frac{\log n}{\max(S|h_2|,Q|h_3|)}.
$$
Es (10). Al ampliar a todos los enteros aquí sí hay que retirar el nivel cero. La suma en $r$ con peso $1/r$ es acotada en su caja. El numerador $QRS$ se reduce a lo sumo a $n^{2v}/\max(|h_2|,|h_3|)$ tras (10). Hay $8j-4$ pares de frecuencias no nulas con máximo $j$. Por tanto la suma de recíprocos del máximo es $8X-4\sum_{j\le X}1/j$. Junto a $h_1,h_4$ da $O(X^3)$.

Las cuatro sumas de cajas y los dos armónicos dan a lo sumo $\log^6 n$. Cualquier $0<c<\min(u-4\gamma,1-2v-3\gamma)$ sirve en (6). Para la matriz simétrica $B=Z_{pq}/\sqrt{pq}$ fuera de la diagonal se usa $\|B\|_{\rm op}^4\le\mathrm{tr}\,B^4$ y Hölder con masa $\tau$. Para tablas de filas y columnas diferentes se usa $\mathrm{tr}((BB^*)^2)$, con aristas $(p,q),(r,q),(r,l),(p,l)$. Las conjugaciones invierten signos ya recorridos y preservan el recuento. Esto valida la versión usada en (25). El resultado es uniforme en las tablas **fijas durante la media temporal**.

Con $u=0{,}368$, $v=0{,}370$ resulta $a_0=49/75<0{,}66<2u$. Para el presupuesto de piezas con $\alpha=0{,}66$ se puede tomar $a=0{,}657$, $\gamma=0{,}085$, $k=5001$. Para la media móvil de longitud $n^{0{,}66}$ se puede usar directamente $a=0{,}66$. No se alcanza el borde $a=a_0$ con esta prueba.

## 3. Particiones, marca y máximos en (11)–(16)

Cada familia de coeficientes tiene por primo $O(n^{1-\alpha})$ intervalos no vacíos, con $a<\alpha<1$. Se prolongan por cero y su módulo se acota por uno. Se admite su elección posterior a la señal y las clases. Denoto por $b_p(t)$ el indicador de la vecindad de radio $kL+1$ de todos los extremos de ambas particiones de $p$, incluidos $1,n$. Se tiene $\overline E b_p\ll L n^{-\alpha}$ aun con intervalos de longitud uno.

Al congelar en $t$, la diferencia de la forma convolucionada respecto de su suma principal es a lo sumo $s\|B(t)\|_{\rm op}$ por los dos vectores de componentes $c_p(t)/\sqrt p,d_p(t)/\sqrt p$ y conjugación. El cambio entre $x$ y $t$ cuesta por pareja a lo sumo $2(b_p+b_q)$ por la masa local de $X_p X_q$. A su vez,
$$
 \sum_{p\ne q} b_p K*(X_pX_q)
 \le s\sum_p b_p/p+s\|B(t)\|_{\rm op}.
$$
Así (11) vale con error $O(L n^{-\alpha}+n^{-c/4})$, sin sumar redondeos por borde y pareja. Para el centrado hay que añadir al cambio de $c_p$ el de $\bar c=s^{-1}\sum_j c_j/j$, de módulo $\le2b$ con $b=s^{-1}\sum_j b_j/j$. El coste agregado adicional se controla por $O(b(s^2+s\|B\|_{\rm op}))$ ya que los nuevos coeficientes tienen módulo $\le2$. Basta $0\le b\le1$ y la misma media de bordes. Esto cubre las particiones distintas en los dos lados. El control de §6 muestra un cruce en el que omitir $b$ falla.

Para toda señal $F$ soportada en $I$, $\overline E(K*F)=EF$. Aplicado a (11) da (12) en módulo, incluida su forma centrada. Poner $E$ en el lado convolucionado omitiría colas.

**Envolvente.** En (13) el máximo se toma para la suma completa de las partes positivas de una fila. Una vez elegido ese único residuo, $c_p$ indica los tramos positivos. Entonces $Y=\sum c_pX_p$ es entero, $\mu=\sum c_p/p\ge0$, y el objetivo es $EgY-E\Gamma\mu$, donde $\Gamma=\sqrt{K*g^2}$. La diferencia entre $\mu^2$ y la forma principal de $Y(Y-1)$ cuesta $\le\sum p^{-2}$. Por (11) y la desigualdad de las raíces,
$$
 \overline E\left(\sqrt{K*(Y(Y-1))}-\mu\right)^2\ll n^{-\eta}
$$
para algún $\eta>0$. Aquí y en lo que sigue la potencia puede disminuir. Primero se usa $Y\le1+\sqrt{Y(Y-1)}$, después Cauchy con cada ley $K(t-x)$ y por último Cauchy en $t$ con $\overline E\Gamma^2=1$. Queda la cota $m+O(n^{-\eta/2})$ para el objetivo. Para (14), la transformada sin normalizar de $g^2-1_I$ tiene módulo $\le n\Delta$ y $\sum K^2\le1/L$. Parseval, división por $n$ y Cauchy dan el término $\Delta\sqrt{n/L}$. En $I$ la pérdida de $K*1_I$ solo afecta a $O(kL)$ sitios y $|\Gamma-1|\le|\Gamma^2-1|$.

**Saturación.** En (15) se puede elegir cualquier tabla de máximos globales de (3), pues (13) domina su coste positivo. Sumando con signo se obtiene $\mathcal M\le sE\Gamma+m+O(n^{-\eta})$. Como $\overline E(\Gamma-1_I)^2=2-2E\Gamma$, sustituir $\Gamma$ por uno en la envolvente cuesta a lo sumo $sE|\Gamma-1|\ll\sqrt d+n^{-\eta'}$. Ahora la suma con signo es $\mathcal M-s$. Se recupera el módulo por $|y|=2y_+-y$. Para clases prescritas se sustituyen simultáneamente $\mathcal M$ por $EgD$ y $d$ por el defecto correspondiente.

En (16) una sola función $\phi$, de módulo $\le1$, marca todos los primos. Tras poner la fase conjugada de cada diferencia en su tramo, la suma a acotar es
$$
 E g\phi\sum_p(c_p-\bar c) X_p + E g\phi\bar c(D-sg).
$$
El cuadrado de la suma centrada sobre $H$ tiene diagonal $\le4E1_HD\le8w$. Fuera de la diagonal el producto ya se anula fuera de $H$, y (12) deja el principal $-E\sum_p|c_p-\bar c|^2/p^2\le0$. Cauchy y la cota dos fuera de $H$ dan para el primer sumando $O(\sqrt w+m+n^{-\eta})$. En el segundo basta $|D-sg|\le1+|\sqrt{D(D-1)}-sg|$ en todo $I$ y (4). De ahí (16). La comparación con [B-259, (3)](../../packets/espectro_farey/informe.md) atañe al presupuesto de piezas para obtener error evanescente. Su medida de referencia emplea dos grados, aquí se usa $g^2$. En el ejemplo $n^{0{,}34}$ supera por potencia $n/p^2\le n^{0{,}264}$. Las fases por pieza no autorizan cambiar $a_p$ ni dar una marca arbitraria propia a cada primo.

## 4. La señal de cruces y el coste en (17)–(23)

Tomo $A,B$ disjuntos dentro de la banda con $s_A,s_B\gg1$ uniformemente, sin requerir que sean intervalos. Las constantes pueden depender de estas cotas inferiores. Conservo las clases de $B$, $b^2=E D_B(D_B-1)$ y $G=\sqrt{D_B(D_B-1)}/b$ en $I$. Por (2), $b=s_B+O(\rho)\gg1$. Es la señal de [B-273, (5)](../../packets/energia_breve/informe.md) con su soporte en $I$. La definición solo consulta $B$. Para las hipótesis adicionales sobre el espectro en B-273 hay que respetar los exponentes de su banda inferior.

Para cada tabla $z_p$ en $A$, $V_p=p K*(X_{p,z_p}D_B)$ usa las clases periódicas completas. La componente $p$ del producto de la matriz (5) por $(1_{q\in B}/\sqrt q)_q$ es $(V_p-s_B)/\sqrt p$. Esto prueba (19). Si $R_p=pK*(X_{p,z_p}G)$, se cumple $0\le bR_p\le V_p$ incluso en los extremos. Por tanto
$$
 \sum_{p\in A}\frac1p\overline E(R_p-1)_+^2
 \ll \overline E\|B(t)\|_{\rm op}^2+\rho^2.
$$
Para (17) se aplica esto a la tabla que recoge por separado los máximos **después de promediar en $t$**. Por Cauchy también $\sum_{p\in A}p^{-1}\overline E R_p^2\le s_A+O(n^{-\eta})$, incorporando $\tau-1$. En la tabla que define la pérdida,
$$
 b EG D_A\ge E D_A D_B-E1_{D_B>0}D_A\ge s_A s_B-O(\rho+w).
$$
La última resta se sitúa en $H$ y usa $E1_HD\le2w$. La primera potencia ponderada de $R_p$ es $EGD_A$ exactamente. Desarrollar el cuadrado da (18), y se puede medir $w$ en $A\cup B$. Si $w\to0$, $EG\le\sqrt w$ y la versión prescrita de (15)–(16) se aplica a $A$. Esto funciona con una sola $G$ para todas las mitades equilibradas de una familia disjunta de $B$.

**Prueba interna y dos sitios.** Para (20), $s g_0 X_p=X_p\sum_{q\ne p}X_q$ en $I$, y $s^2 Eg_0^2=E D(D-1)-w$. El vector completo da principal $s-1/p$ en la versión periódica. Retirar el exterior solo modifica $O(kL)$ centros y la señal recortada queda entre cero y la periódica. Sobre esos centros el cuadrado periódico se acota por dos veces el del principal más dos veces el del error ya controlado. La pérdida total es $O(L/n+n^{-\eta})$, con independencia de $w$. Para (21), Cauchy sobre $(R_p-1)(R_p+1)$ da $O(\sqrt w+n^{-\eta})$. Al quitar la diagonal la suma de $K^2$ cuesta $\le1/L$. Las ternas son de primos distintos, de modo que $E G^2D_A\ll1+n^{3v-1}$ por un redondeo por terna. El coste $n^v(1+n^{3v-1})/L$ decae pues $a_0>4v-1>v$. Si además $a<2u$, una diferencia no nula de módulo $\le2kL$ no es divisible por dos primos distintos de la banda eventualmente. La condición adicional requiere que el intervalo de exponentes admisibles no esté vacío.

**Optimización en (22).** Para una tabla fija escribo $C,L',Q,T$ para las cuatro sumas sin optimizar, y $e_j=\sum_{p\in A}p^{-1}\overline E(R_p-1)_+^j$. Por (17), $e_1+e_2=O(n^{-\eta})$ uniformemente. La identidad
$$
 L'=s_A-\sum_{p\in A}p^{-1}\overline E R_p+s_A(\tau-1)+2e_1
$$
retiene la masa exterior correcta. En cada primo $p E X_{p,z_p}D_B=s_B+O(p|B|/n)$. Para entero $j\ge1$ se tiene $j-\sqrt{j(j-1)}=1/(1+\sqrt{1-1/j})\in[1/2,1]$. Junto con $b=s_B+O(\rho)$ esto encierra $L'$ entre $C/(2b)$ y $C/b$ salvo error aditivo uniforme. Además
$$
 L'-3e_1-e_2\le s_A\tau-T\le2L',\qquad
 (L')^2/(s_A\tau)\le Q\le L'+e_2.
$$
La primera pareja se verifica separando $R_p\le1$ de $R_p>1$. La segunda usa Cauchy y $|1-R_p|^2\le |1-R_p|+(R_p-1)_+^2$. Minimizar cada función por separado conserva las comparaciones al ser uniformes, y minimizar $s_A\tau-T$ equivale a maximizar $T$. Para la inferior exacta de $Q_*$ se evalúa en la tabla de $Q_*$ y se baja $L'$ a $L_*$. No se necesita un optimizador común. Así se obtiene (22), incluida la equivalencia de convergencia a cero.

**Comprobación independiente de (23).** En [B-210, §§1–3](../../packets/primera_lean/informe.md) y [First.compare_loss](../../../FirstRatio.lean), la primera familia es aquí $B$ y la segunda $A$. Se divide el coste por $n$ y se toma $r=s_A/s_B$ exacto. Reconstruí directamente la desigualdad finita en vez de depender de una compilación. Para $i=D_A,j=D_B$, $\beta=\min(1,r^2)$, quiero la no negatividad de
$$
 2 C(r)i1_{j>0} + i(i-1)+r^2j(j-1)-2rij-2\beta(i+j-1)_+.
$$
Si $j=0$ basta $i(i-1)\ge2(i-1)_+$. Si $j>0$, escribo $f=i$, $g=j-1$. Los valores en $r=0,1,2$ son $f(f+1)$, $(f-g)(f-g+1)$ y $(f-2g)(f-2g-1)$, no negativos por integralidad.

* En $[0,1]$ el polinomio es $g(g-1)r^2-2fgr+f(f+1)$. Un vértice interior exige $g>1$, $f<g-1$ y da $f(g-1-f)/(g-1)$.
* En $[1,2]$ resulta $g(g+1)r^2-2f(g+1)r+f^2+3f-2g$. El vértice interior exige $g>0$, $g<f<2g$ y da $(f-g)(2g-f)/g$.
* Desde dos se obtiene $g(g+1)r^2-2fgr+f^2-f-2g$. Para $g=0$ es constante. Un vértice interior exige $f>2(g+1)$ y da $f(f-g-1)/(g+1)-2g\ge f-2g$.

Al promediar, los términos factoriales y el cruzado dejan $(s_A-rs_B)^2+O(\rho)=O(\rho)$. Se elige en $A$ una tabla de coste $C_*$ y se divide por $2\beta$, con $\beta\gg1$. Para la otra dirección toda tabla tiene pérdida al menos igual a su coste. Esto demuestra (23). El modelo abstracto del §6 de autor tiene $k(k-1)+2k=k(k+1)$ como suma factorial de $i$, y la misma para $j$ y para $ij$. Sus medias son $1/10$ por las dos correcciones de sitios simples. El coste total $k$ y la pérdida $3k$ prueban la igualdad para $r=1$ en el modelo de momentos. No ofrece una tabla aritmética.

## 5. Qué refuta el ejemplo de (24)–(27)

En la construcción de autor $J_0=\lfloor\log n\rfloor$, las longitudes de los bloques valen $n/J_0+O(1)$. Al cruzar cada umbral de masa acumulada el exceso está entre cero y $n^{-u}$, menor que cada masa objetivo eventualmente. Las diferencias entre umbrales producen los grupos prescritos. El coeficiente $c_*=\sqrt{(1-s_A)/s_B}$ está entre constantes positivas porque $s_A\le s\to\log(v/u)<1$. Cada primo se usa en un solo bloque. El recuento por clases da densidad de soporte $O(1/J_0+n^{v-1})$. Esta activación parcial es admisible para fabricar una señal de ensayo, no como elección de clases completas de una cobertura.

En cada bloque, $h^2$ tiene una parte diagonal de coeficiente constante $J_0\sum b_q^2/q=1+O(J_0n^{-u})$ por la elección exacta de $c_*$. Los pares ordenados añaden $(s_A+c_*s_B)^2/J_0+O(J_0n^{-u})$. Para denominador reducido $d>1$, cada coeficiente agrupado es $O(J_0/d)$ por los dos órdenes si $d$ es producto de dos primos, y por $\sum_q1/q=O(1)$ si es primo. En $D\le d<2D$ la distancia entre fracciones distintas es al menos $1/(4D^2)$ aun al trasladar por cualquier frecuencia. Contra un bloque con divisor $n$ la fracción más próxima cuesta $O(J_0/D)$ y las restantes juntas $O(J_0 D\log n/n)$ por orden de distancia. Al sumar escalas y bloques cabe el error $O(J_0^2\log^2 n\,\rho)$ del autor. Si $c$ es el término constante común, tanto $\|h\|_2^2-c$ como $E(h^2-c)e(\theta x)$ quedan dentro de ese error. Restar $\|h\|_2^2$ y dividir por ella cancela el término de tamaño $1/J_0$. Como $u>1-2v$, resulta (24) para todo $\delta$ fijo del intervalo indicado.

En (25) puedo fijar por primo el residuo que maximiza el **error cuadrático medio** respecto del modelo. En los interiores la contribución ajena al primo propio tiene valor principal $O(J_0^{-1/2})$ tras multiplicar por $\sqrt{J_0}$. El cuadrado de la norma ponderada del error queda acotado en cada $t$ por
$$
 J_0\|B(t)\|_{\rm op}^2\sum_{q\in C_i}|b_q|^2/q\ll\|B(t)\|_{\rm op}^2
$$
con la matriz de dos tablas de §2. El vector cambia con el bloque, pero las dos tablas quedan fijas. El término propio exige $z=0$ y $p\in A_i$. Basta una de las cajas uniformes de longitud $L$ para obtener $pK*X_{p,0}=1+O(p/L)$. Las otras cajas preservan la cota. El coste cuadrático correspondiente es $O(J_0 n^{2v}/L^2)$.

En los $O(J_0kL)$ centros de borde uso la mayorante periódica completa para $h$, positiva. El principal ajeno y el propio valen $O(\sqrt{J_0})$, y el cuadrado del error agregado se acota por $O(J_0\|B(t)\|_{\rm op}^2)$. El modelo también vale a lo sumo $\sqrt{J_0}$. Por tanto el coste en esos centros es $O(J_0^2L/n+J_0 n^{-\eta})=o(1)$. El modelo tiene norma dos ponderada acotada para toda tabla, pues $J_0|I_i|/n=1+o(1)$ uniformemente. Así se puede normalizar $h$ sin perder (25).

Para (26) cada tabla tiene discrepancia $o(1)$ en norma dos ponderada. Por Cauchy, la suma ponderada de los módulos de las diferencias entre segundos momentos es $o(1)$. Esto vale también en la tabla de máximos de energía. Para el sentido inferior se evalúa en la tabla cero, que da el máximo del modelo en todas las filas. El mismo control de primeros momentos usa $\tau=O(1)$, y estos promedian $O(1/\sqrt{J_0})$ en el modelo. La identidad $\overline E R_{p,z}=R_{p,z}(g,I)$ recupera $\mathcal M_A$. La función $x\mapsto(x-1)_+$ es de Lipschitz uno. Aplicando la misma comparación de cuadrados, la suma de (17) para esta señal es $s_A+o(1)$ y contradice la hipótesis que se querría omitir.

Para (27), la varianza en $z$ con divisor $p$ de $R_{p,z}(h,I)$ es exactamente la energía de las frecuencias no nulas por Parseval. El término independiente de $z$ desaparece. El término propio cuesta $O(1/(pJ_0))$ porque está en un solo residuo y $p/n=o(1/J_0)$. La suma de los redondeos de los demás primos activos cuesta en amplitud $O(\sqrt{J_0}n^{2v-1})$ y por tanto admite la cota más holgada del autor. Al sumar a lo sumo $n^v$ varianzas y normalizar se obtiene (27) con $v<2/5$.

**Límite lógico.** El ejemplo alcanza $T_*=s_A+o(1)$ como funcional evaluado en una señal abstracta, con $\mathcal M_A=o(1)$. No satisface (17), ni la identidad $G=\sqrt{D_B(D_B-1)}/b$ con clases completas. Esta comparación por sí sola no determina el supremo sobre señales del mínimo sobre mitades de [B-273, (3)](../../packets/energia_breve/informe.md). Ese ensayo usa otro operador. La regularidad en (24) se afirma aquí para $\delta<1-2v$, que no alcanza automáticamente la precisión del ejemplo (4) de B-273.

## 6. Reproducción, controles adversarios y fuentes

El programa de autor da 194 tiempos, 84 ciclos sin vértices consecutivos iguales, 31 104 cuádruplas con ordenaciones, 3 104 frecuencias próximas incluidas 32 exactas, y 71 408 niveles no nulos en su ensayo de representaciones. Las cotas del barrido periódico de `cycle_test` cubren el soporte porque $pq\ge35$, $0\le z<pq$ y $-9\le t\le184$ con radio seis. El cálculo de `phases` usa la ortogonalidad ya evaluada. En $n=288$ aparecen $77,91,143,154,182,231,273,286$, todos dobles. El último alcanza centros exteriores por la derecha. La prueba finita de la holgura puntual emplea $r=1$ aun si las masas de esas listas finitas no son iguales. Es una desigualdad puntual con el resto retenido.

Mi [control independiente](control.py), SHA-256 `23fd7688e7508e2821335f0ed6e6ef25cc9149827c538ce7b9a046b681dd26e7`, usa solo la biblioteca estándar y no importa programas de autor.

* `traces` usa coeficientes de cajas por inclusión y exclusión y reduce (7) en $\mathbb Z[X]/\Phi_{pq}$. Los 1 140 restos dan los escalares correctos por la cuenta directa. En 93 de los 95 tiempos de dos tablas difieren $\mathrm{tr}(B^4)$ y $\mathrm{tr}((BB^*)^2)$. `sums` reproduce las 32 resonancias por agrupación de fracciones y verifica 1 296 cotas de (9), con 38 fallos al quitar $1/P$ en su mayorante. En (10) comprueba 30 312 niveles, omitiendo 254 pares enteros de nivel cero al ampliar los rectángulos.
* `borders` usa $n=181$, $L=5$, $k=2$, primos $3,5,7,11$ y clases uno. Hay 240 cambios de la suma local frente a la congelada, de los que 56 exceden la cota que omite el cambio de la media común. El mutante falla en $t=38$ para $3,5$ porque $x=46$ cae en el soporte y cambia el signo de la fila 11. Los dos indicadores de borde propios valen cero. El control también contrasta la forma congelada con la traza y recupera la suma sin recortar el exterior.
* `crossing` toma $n=75$, $B=\{5,7\}$ en clase uno, $A=\{2,3,11,13\}$. Se tiene $G=5$ en $1,36,71$. Para $L=5,21$, $k=2$, hay masa en ambas colas. En (13), con tres piezas iguales, cambiar el residuo por pieza aumenta el coste al menos $0{,}189$ y $0{,}171$ respectivamente, encerrando las raíces con paso $2^{-40}$. En (17) el máximo temporal interior aumenta estrictamente la suma para cuatro y dos primos. En ambos ensayos, para $p=2$ el coste de atravesar la unión se minimiza en cero y la energía se maximiza en uno. Con $L=5$ las tablas óptimas de $Q$ y $T$ no coinciden para $11,13$. Con $L=21$ intervienen dos sitios distintos en una fila. Se comprobaron los restos explícitos de §4 y la autocorrelación mediante el doble de cajas. `site_test` minimiza 7 803 polinomios completos en $r$, incluidos los intervalos no acotados, para $0\le i,j\le50$.
* `blocks` toma $n=128$, cuatro pares $(7,19),(11,23),(13,29),(17,31)$ por bloques, $L=6,k=2$. El cuadrado de la señal normalizada es racional porque no hay cruce en cada bloque. Se encierran las raíces a paso $2^{-34}$ y se certifica que mover el máximo de (25) al interior aumenta el error en las cuatro filas. El paso a cuadrados y Parseval por parejas se comprueban en la aproximación inferior. Estos tamaños discriminan identidades y órdenes de elección, sin probar ni refutar por sí solos una cota asintótica.
* `original` reproduce con máscaras de bits las 3 230 tablas de autor, mínimos de coste y pérdida $62,104$ sin normalizar y energías de la fila 5 de $2734192800$ frente a $7115278500$. `mesh` barre por restos los 19 231 índices del [control corregido de B-273](../../packets/energia_breve/alcance.md), confirma 1 438 índices próximos, 479 retiradas entre múltiplos de tres, e identifica el primo 19 en el índice 1 011. En B-275 no hay dependencia de una selección de los dos índices más próximos.

En Python 3.12.14 ejecuté estos comandos desde la raíz de la copia. Para cada archivo comparé las salidas byte a byte entre intérpretes. Los códigos fueron $0,10,0,10$, con `CONTROL_OK` y `VIOLATION:` en salida estándar y salida de error vacía. El mutante de autor de B-275 produce `VIOLATION: el residuo depende del tramo 5 7115278500 2734192800`. El de esta lectura produce `VIOLATION: borde indirecto 38 3 5 182700 0`. El de B-273 retiene el primo 19 prohibido en 1 011.

~~~sh
for f in research/packets/ondas_exactas/verificar.py research/packets/energia_breve/verificar.py research/reviews/lectura_ondas/control.py
do
  python3 "$f"
  python3 "$f" --self-test
  python3 -O "$f"
  python3 -O "$f" --self-test
done
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
git diff --check
~~~

El control público local y la comprobación de diferencias pasaron. La última ejecución comparada de los tres programas antes de este registro tardó menos de un segundo por modo. El máximo de memoria residente de los hijos del comparador fue 14 408 KiB. También comprobé los espacios de los dos archivos nuevos frente a `/dev/null`. No ejecuté Lean, ni pruebas de red ni una integración completa. El control computacional cubre los casos enumerados. El dictamen asintótico descansa en las demostraciones.

**Huellas.** Cotejé los siguientes SHA-256 con `git show main:RUTA` en la copia asignada. La prueba de autor corresponde al orquestador, lote 137, base `3a65bf05abb743224acc168ec533bdb18c73ccb7`, copia `174ae6abacddb877d7142f188890aa69c1f349da`, versiones 94/13/177. El informe y el programa coinciden con el relevo de la reserva. Para los antecedentes leí las pruebas necesarias de B-196 §1, B-210 §§1–3 y B-266 §1. De B-273 cotejé la señal, su regularidad, los cuantificadores, la condición de ventanas, el anexo A de su lector y la corrección activa de la malla. Para B-259 contrasté especialmente el dominio de (3) y la corrección de la masa en su alcance. B-152, B-227, B-270 y B-274 son antecedentes de contexto. No hago una auditoría nueva de todos esos paquetes.

~~~text
cca08c0fc65dd11fc288619f20ce4701558764f8eae26e974c5322ed51259553  research/packets/ondas_exactas/informe.md
0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79  research/packets/ondas_exactas/verificar.py
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  research/packets/energia_breve/informe.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  research/packets/multiplicador_primos/alcance.md
ce84edb4d1776f3ca590d52848c2c8b42ebaf87ef2fa2065c15166713ebafdb5  research/packets/ventanas_farey/informe.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6  research/packets/energia_espectral/alcance.md
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1  research/packets/multiplicador_primos/verificar.py
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  research/packets/espectro_farey/verificar.py
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b  research/packets/ventanas_farey/verificar.py
488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2  research/packets/espectro_farey/informe.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  research/packets/operador_filas/informe.md
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  research/packets/multiplicador_primos/informe.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03  research/packets/energia_espectral/informe.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
8bef954a4971aa9119aeff2bcd6cc90f2e9809be062ca84fe38fef567d03c29f  research/packets/primera_lean/informe.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  research/packets/energia_breve/alcance.md
74aaffe58ff2b93751488a6196bfe471dc80ca28bf63e40f2f59b8b741b9477c  research/reviews/lectura_energia_breve/informe.md
b67802f205ab481acf368489c5f13bbb65cc713e617f314b35637170f0175903  FirstSite.lean
00b391ec51755987dfcdacf038c91ca24f92a8469a9fdd845640a5060ac3cec1  FirstIdentity.lean
1780c41255883ed13239aae09c11e1f800e4d39d365b2a5159fa7a64d6b669a8  FirstRound.lean
077ae8cff3093a1bc665f65543338d27234924d5a91462bfdf4ae4f28a2a3437  FirstBound.lean
09d43d4f8fc3a808a35f1283f75d22e25bb303e998e64297fceac45ad4047a71  FirstInteger.lean
bc1c2969f7dac82a16e546f990bf487d3f5ba003b0a19d577c3c5c90380f2b53  FirstCost.lean
94b9785701fa97172dfd48abe55bd066ac78e4bc4fa6fae2016d41cc5b7f0756  FirstRatio.lean
~~~

## 7. Dos consecuencias separadas del dictamen

Estas deducciones de lectura requieren su propia revisión. Ninguna interviene en la validación de (1)–(27).

**A. Energía sin fases en centros exactos de cada tramo.** En el dominio de (15), escribo $\lambda_J=|J|/n$, $m_J=E1_Jg$ y
$$
 e_{p,J}^*=\sum_{j=1}^{p-1}|E1_Jg(x)e(jx/p)|^2 .
$$
Con todas las particiones admitidas simultáneamente,
$$
 \sum_p\sum_{J\in\mathcal J_p}
 \left(\frac{\lambda_J}{p}-\frac{e_{p,J}^*}{\lambda_J}\right)_+
 \ll \sqrt d+n^{-\eta}. \tag{R1}
$$
En efecto, para $R=R_{p,a_p}(g,J)$, Cauchy en (3) da $|R-m_J|^2\le(p-1)e_{p,J}^*$. Por $y^2/\lambda\ge2y-\lambda$ para $y$ real y $\lambda>0$, cada parte positiva de (R1) es a lo sumo $2(|\lambda_J-R|+m_J)/p$. Sumando basta (15) y $\sum_Jm_J=m$. En particular $J=I$ da la exigencia en los centros exactos del intervalo entero de la [lectura de B-273](../lectura_energia_breve/informe.md), sin ensanchar las fracciones en una malla.

Si se quiere una normalización local, pongo $v_J=E1_Jg^2$ y $g_J=g\sqrt{\lambda_J/v_J}$ en $J$ si $v_J>0$, cero en otro caso. Sea $e_{p,J}^{\rm loc}$ la energía análoga con $g_J$ y divisor $|J|$. Entonces
$$
 \sum_p\sum_{J\in\mathcal J_p}
 \lambda_J(1/p-e_{p,J}^{\rm loc})_+\ll d^{1/4}+n^{-\eta}.
$$
Para $v_J>0$ vale $\lambda_J e_{p,J}^{\rm loc}=e_{p,J}^*/v_J$. La misma desigualdad de cuadrados acota cada sumando por $(|\lambda_J-v_J|+2|R-v_J|+2m_J)/p$, válida también cuando $v_J=0$. Usar el triángulo, (15) y (16) con marca uno da la afirmación. Es una exigencia de déficit **agregado**. No fuerza la saturación en cada pieza minúscula.

**B. Pérdida de energía exacta del ejemplo en toda la banda $v<1/2$.** Aplico la separación de centros del anexo A.3 del [dictamen sobre B-273](../lectura_energia_breve/informe.md) al $h$ lineal del §5 de B-275. En el bloque $I_i$ escribo
$$
 h(x)=\sum_{\xi} v_{i,\xi}e(\xi x),\quad
 v_{i,0}=\sqrt{J_0}\sum_{q\in C_i} b_q/q,\quad
 v_{i,j/q}=\sqrt{J_0}\,b_q/q\quad(1\le j<q,\ q\in C_i).
$$
Los demás coeficientes son cero y $\sum_\xi|v_{i,\xi}|^2=O(1)$ por el reparto de masas. En la matriz de muestreo sobre las frecuencias $\eta=j/p$, $p\in A$, $1\le j<p$, la entrada es $E1_{I_i}e((\xi-\eta)x)$ usando el signo negativo en la muestra, que permuta las frecuencias del primo. La lista completa incluida la frecuencia cero tiene separación $n^{-2v}$. Fuera de la diagonal cada suma de módulos de fila o columna es $O(n^{2v-1}\log n)$, por la serie geométrica y el orden de distancias. Cauchy con estos módulos como pesos da la misma cota para la norma dos del operador. La suma de los errores de los $J_0$ bloques en norma dos es $O(J_0 n^{2v-1}\log n)$.

En la diagonal cada $\eta$ aparece en un solo bloque, con coeficiente $\lambda_{I_{i(p)}}\sqrt{J_0}/p$. La suma de cuadrados es $O(1/J_0)$ porque $\lambda_{I_i}\ll1/J_0$. Tras dividir por $\|h\|_2$ se obtiene
$$
 \sum_{p\in A} e_{p,I}^*(g)
 \ll 1/J_0+J_0^2 n^{4v-2}\log^2 n=o(1).
$$
Así, para todo $v<1/2$ fijo, la suma de déficits de la izquierda de (R1) para $A$ y $J=I$ es $s_A+o(1)$. Falla la condición de saturación, de acuerdo con que $d$ tampoco tiende a cero. No se ha construido una señal que mantenga (R1) junto con la respuesta de B-273 y la regularidad del cuadrado.

**Siguiente ensayo.** Para $a_0<a<2u$ fijar clases de $B$ y derivar una cota para las parejas distintas de (21) con una sola etiqueta prima por diferencia en cada ventana. Al comparar dos ventanas consecutivas hay que exigir que la misma etiqueta conserve el mismo residuo. Un déficit fijo para $T_*$ uniforme sobre esas clases sí tendría la consecuencia de §1. Los ensayos del §6 muestran cuánto puede crecer el objetivo si se permite que el residuo dependa de la ventana.
