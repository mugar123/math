# R151 · Dictamen sobre la limpieza por parejas

**Favorable para cada constante fija $0<\kappa<1/2$, incluido $1/4$.** La [prueba de B-151](../../packets/dosintrusos/informe.md) conserva la lista exacta y los dos óptimos de [B-147](../../packets/listacritica/alcance.md) bajo las entradas indicadas. He reconstruido los pasos de la extensión y no encuentro una corrección necesaria. El margen desaparece en $1/2$. La conclusión se refiere a una elección inferior fija y deja abiertas ambas preguntas del #688.

Revisor de Codex `dictamen_parejas`, 26 de diciembre de 2026. El autor del argumento es el orquestador de Codex. Revisión independiente de otro agente de la misma familia, sin Lean, sin red y sin decisión de cambio de estado.

## Enunciado que he comprobado

Para $L=\log n$, $Q=n/L$, $\rho(u)=\kappa/L$ con $\rho$ de Dickman, $y=n^{1/u}$, $D=\lfloor n/2\rfloor$ y $g=\lfloor n\exp(-5\sqrt L)\rfloor$, el orden es

$$
 \forall\,\kappa\in(0,1/2)\quad\exists\, n_0(\kappa)\quad
 \forall\,n\in\mathbb Z,\ n\ge n_0(\kappa)\quad
 \exists\,(a_p)_{3\le p\le n/2},H\quad\forall\,z\in[2,y].
$$

Los índices de las clases y los productos que siguen son primos, $z$ es real y
$$
 H=\{i\in[1,n]\cap\mathbb Z:\ i\not\equiv a_p\bmod p
       \text{ para cada } z<p\le n/2\},\qquad
 \gcd(i-D,\prod_{3\le p\le y}p)=1\quad(i\in H).
$$
Con todos los primos $P=(n/2,n]\cap\mathbb P$, el máximo fraccional $F(H)$ es $|H|$ y el entero $I(H)$ es $|H|-g$. Uso las [definiciones de B-114, §§1–2](../../packets/aristascoste/informe.md), una unidad por primo y crédito máximo uno por punto. Se optimiza solo en $P$.

El primer contraste fue buscar una pérdida de uniformidad al fijar un extremo o un primo, y comprobar qué ocurre cuando la limpieza individual ya exigiría más primos completos de los disponibles. Busqué en particular una clase de pareja que elimine un signo protegido por un salto exterior. El criterio de cierre fue justificar la discrepancia total, el emparejamiento, la lista íntegra y los dos óptimos, o aislar la primera implicación inválida.

## Base y huellas

Base científica `48401ebcf06e8cab9f335d4b65344eefbe3edb60`, copia `r19/dictamen_parejas` en `102c0bd8ffc95567ca5a5ad6f5dc70b242829566`. La única diferencia al recibirla eran las reservas de B-151 y B-154 en el catálogo, con versiones de estado, prioridad y catálogo `3/2/7`. La copia empezó limpia. Comprobé la ficha y los relevos de B-147 y B-151, el estado, el obstáculo, las guías y los antecedentes del diario y de los intentos.

Cotejé los SHA-256 de las fuentes y evidencias fijadas por las fichas y los relevos, todos coincidentes. En particular, para el material leído íntegramente de B-151 y los antecedentes directos se obtienen las siguientes huellas.

| Fichero bajo `research/` | SHA-256 |
|---|---|
| `packets/dosintrusos/informe.md` | `dedbca273dd7cd474b4eed42ec112a8f9d12883a83ec4818964d628085fe92de` |
| `packets/dosintrusos/verificar.py` | `5a5521df3281bd4deb2c03e5fec4a31287bb74429a63310fcc456a71c2cfbcad` |
| `packets/dosintrusos/gate0_receipt.json` | `ad5a2003dbc75fee3d8139dee814c64ee88de9834bd1bbacab70cf59c2b64591` |
| `packets/listacritica/informe.md` | `3c680cbfdfdc4c798fcddee1235e3d8d1466f1c420e87ad678251acd66138195` |
| `packets/listacritica/alcance.md` | `194410c3c83ce8c8cdfd4afe6776f779048398f654b296da5cce4d4bace16bbf` |
| `reviews/reservacritica/informe.md` | `e84f5676926d10506190c5ca0a24ada72de77b96b3d69bcc8cf500402bf62301` |
| `packets/aristasmixtas/informe.md` | `7473d973851e587c9aa8a74990989d114f9b8643773db30a76a907b5e6e0aaf1` |
| `packets/aristasmixtas/alcance.md` | `41a8a9c7ac44ca1937b760b6fc733a54c147b20450f4112a736fd4cf0919fccb` |
| `packets/seleccion/informe.md` | `5678216812c565bce1aa8d9fbea3e48446074d5f089ad9613997e9cfb6b5be56` |

Leí la construcción de [B-136](../../packets/residuoexacto/informe.md) con [sus precisiones](../../packets/residuoexacto/alcance.md), los pasos combinatorios de [B-117](../../packets/subgrupos/informe.md) y [B-118](../../packets/todosaltos/informe.md) con [su alcance](../../packets/todosaltos/alcance.md), y las etiquetas de [B-138](../../packets/cortedos/informe.md). Para el análisis consulté [C-13, §2](../../packets/aristasmixtas/informe.md) y [las condiciones revisadas](../../packets/aristasmixtas/alcance.md), junto con los pasajes pertinentes de Harper. Para el emparejamiento leí también [parejas, §6](../../../concentracion/ronda3/parejas.md), SHA-256 `7ac2d1dcea43b53a27af1428c508ae7e735e150d5cea72c3a29137b312b6f802`. La revisión de B-151 no evalúa el resultado general de [C-15](../../packets/seleccion/informe.md).

## 1. Qué se traslada de B-147

Los [§§1–3 de B-147](../../packets/listacritica/informe.md) construyen los datos previos a la limpieza. Su argumento admite cualquier $\kappa>0$ fijo. La primera vez que se exige $\kappa<1/4$ es al descontar **un primo por cada elemento de la lista** en su §4. He comprobado las condiciones que podrían cambiar con el corte.

**Escala y criba.** La inversa de Dickman en $[1,\infty)$ satisface $u\log u\sim\log L$, por lo que $u\sim\log L/\log\log L$. Para $x\asymp n$, $x\le n$, se tiene $v=\log x/\log y=u+O(u/L)$. La ecuación diferencial de $\rho$ acota $|\rho'|$ en ese tramo por $\rho(u-2)=L^{-1+o(1)}$. Así $\rho(v)=\kappa/L+O(L^{-2+o(1)})$. Se cumple el rango de Hildebrand y resulta
$$
 \frac{L\Psi(x,y)}{\kappa x}=1+O(L^{-1+o(1)}).
$$
En $J=[1-D,n-D]\cap\mathbb Z$ hay $(\kappa+o(1))Q$ lisos con signo, sumando los prefijos $D-1$ y $n-D$. El cero se excluye.

La criba por bloques de B-147 permite hasta cuatro residuos por primo desde 5 en intervalos de $N$ enteros si $\log z=o(\log N)$. En el bloque $j$ con extremos $z^{2^{-j-1}},z^{2^{-j}}$, la suma de proporciones prohibidas es acotada y el producto de admisión está separado de cero por Mertens. Las truncaciones consecutivas de órdenes $2(K+j)$ y $2(K+j)+1$ tienen diferencia de esperanza a lo sumo $C^{2(K+j)+1}/(2(K+j)+1)!$ en el modelo independiente. El telescopado usa en cada pérdida una sola diferencia y los demás factores superiores no negativos. Al elegir $K$ fijo grande el error relativo es pequeño. Cada módulo identifica los primos usados y el único posible bloque excedido. Los módulos son $\le z^{4K+6}$ y el error total de recuento por residuos es $\le z^{3(4K+6)}=N^{o(1)}$, despreciable frente a $N/(\log z)^4$. Vale tanto para $z=y$ en las traslaciones como para $z=\exp(L^{3/4})$ en la limpieza individual.

**Geometría.** Para $w=n/L^3$ se usan $R=(n/4+w,n/2-30w)\cap\mathbb P$, $C_R=R\cup(-R)$, bajos impares en $X=-n/2+[5w,15w]$ y altos pares en $Y=[5w,15w]$. Las distancias de $Y$ a $C_R$ son $<n/2$ y las de $X$ a $C_R$ o dentro de $C_R$ son pares. Los únicos múltiplos de $q\in R$ en $J$ son $0,\pm q$, incluso para $n$ impar por $2q>n/2+2w$.

Los parámetros de las copias son independientes de $\kappa$. Con $b=\lceil4L^{2/5}\rceil$, $M$ igual a 6 por el producto de los primeros $b$ primos desde 5, $\log M=o(\sqrt L)$ y $M\ge5^b$. Hay suficientes etiquetas de igual tamaño para $T=\lceil\exp(L^{2/5})\rceil$ copias de cada uno de $O(\sqrt L)$ grupos. Los dos residuos de cada etiqueta son unidades en todos los divisores impares de $M$. En cada sentido de un cruce entre etiquetas distintas $U,V$ hay un divisor propio de la diferencia. Como tienen igual cardinal, tanto $U\setminus V$ como $V\setminus U$ contienen un primo.

En la ventana $n/2+[4w,6w]$, el TNP cuantitativo y promediar en las clases módulo $M$ dan densidad $\gg L^{-4}$ **en los índices** de una clase reducida. Para $N_0=\lceil n/M\rceil+1$ y $E=\exp((\log L)^{13})$, Kelley–Meka con $d=O(\log L)$ deja al menos $N_0^2/E$ progresiones positivas, descontando constantes y orientación. Cauchy da $\ge N_0^3/E^2$ pares con extremo común. Las diez proximidades prohibidas cuestan $O(N_0^2(1+N_0/E^4))$ fijando el extremo y un paso. Los dos pasos elegidos son múltiplos de $M$ y $\le w$. La separación $\Delta=n/E^4$ supera el ancho $W_{\rm cif}\sim\Delta/1000$ de las ventanas de cifras. La selección por esfera de B-136 §3.1 conserva $n\exp(-(\log 12+2+o(1))\sqrt L)>g$ bases por $\log M,\log E=o(\sqrt L)$.

En una copia de ciclos, la igualdad de una diferencia cruzada con un color protegido obliga a $2v_l-v_i=v_d$ sin acarreos. La igualdad de normas fuerza $i=l=d$. En una ventana auxiliar la primera cifra grande de $2v-v'$ tiene módulo entre $(1/8-1/30)B_{\rm cif}$ y $(1/2+1/30)B_{\rm cif}$ para la base $B_{\rm cif}$, imposible módulo esa base frente a una cifra de módulo $\le B_{\rm cif}/20$. Con cifras pequeñas se aplica la identidad $\|2v-v'\|^2=2\|v\|^2-\|v'\|^2+2\|v-v'\|^2$ en las capas diádicas superiores y en la esfera. En la esfera, dentro de una ventana auxiliar, el único caso de igualdad de normas da la pareja propia de color auxiliar. Por debajo de ella la media de dos vectores queda bajo la esfera. Para parejas exteriores, agrupar por paridad del índice da error de redondeo constante y los cruces son medias en la misma componente. El margen $n^{9/10}/2$ en los bordes supera $M+Z$ para $Z=\lfloor n^{4/5}\rfloor$. En las ventanas y ciclos, $W_{\rm cif}+Z=o(w)$ mantiene los puntos en $X,Y$ y los cruces por debajo del tope $n/2+10w-n^{9/10}$. Así las únicas diferencias primas altas son de los $5g$ colores de ciclos o de los $a_0\le n/M+1$ colores auxiliares, y las primeras ocurren solo donde se prescribieron.

**Supervivencia.** Cada objeto ocupa a lo sumo cuatro puntos. Al variar la traslación de paso $M$ entre $\ge Z/(2M)$ opciones, cada primo impar $\le y$ ajeno a $M$ prohíbe a lo sumo cuatro residuos. La probabilidad de pasar es $\gg(\log y)^{-4}=u^4L^{-4}$. Para cada versión el soporte ordinario usa a lo sumo $68u$ primos, por producto de divisores distintos mayores que $y$ de las $\le68$ expresiones $v-d$, $0\le d\le16$, todas no nulas y de módulo $\le n$. El coste condicional de chocar con los soportes ya guardados para ese objeto es $O(Tu(1/y+M/Z))=o(L^{-4})$ antes de condicionar por la criba. La probabilidad condicional de guardar es pues $\ge a=L^{-4}$.

La cota exponencial para retener menos de $aT/2$ copias se obtiene iterando $\mathbb E(e^{-X}\mid\text{pasado})\le1-a(1-e^{-1})$ para cada indicador de éxito $X$. Tras fijar las traslaciones, con $\eta=L^{-6}$ quedan al menos doce residuos admisibles entre los dieciséis no nulos en cada primo del soporte. Con $\beta=(3\eta/4)^{68u}$ la probabilidad de perder todas las guardadas de un objeto es $\le e^{-aT\beta/2}$ por soportes disjuntos dentro de ese objeto. Ambas uniones sobre $O(n)$ objetos cuestan $o(1)$ por $u\log L=o(L^{2/5})$. No se ha supuesto independencia entre objetos. Al elegir una versión superviviente por objeto se obtiene $H_*$ con $8g+2a_0=o(n/L^A)$ puntos para todo $A$ fijo.

El cero cae con probabilidad $\ge1-\eta$ por un solo primo ordinario. Salvo el posible primo $+(n+1)/2$ para $n$ impar, todo no liso no nulo fuera de $C_R$ tiene divisor ordinario. La esperanza de supervivientes de este tipo es $\le n\eta+1$. Cada signo de $C_R$ se pierde con probabilidad $O(u\eta)$ contando divisores de $t-d$ para $1\le d\le16$. Un liso con signo solo se pierde de esa manera, salvo a lo sumo los dieciséis $t=d$. En conjunto se espera $O(1+n\eta+Qu\eta)=o(n/L^3)$ para las tres cuentas. Markov permite imponer un coste total $\le n/L^3$ simultáneamente con las condiciones anteriores. Al quitar $H_*$, y dado que $C_R$ es ajeno a los lisos, resulta para la lista de intrusos $B$ y la de lisos $\mathcal S$
$$
 |B\mathbin{\triangle}\mathcal S|=o(Q),\qquad |B|=(\kappa+o(1))Q,
 \qquad |R\setminus R'|\le n/L^3,
$$
con $R'$ los primos de $R$ de ambos signos vivos. Esta elección se hace antes de toda clase de reserva, incluidas las provisionales.

## 2. Presupuesto y segmentos

El desarrollo $\pi(cn)=cn/L+c(1-\log c)n/L^2+O(n/L^3)$ para $c=1,1/2,1/4$ da, con $m=|P|$,
$$
 2|R'|-m=3\pi(n/2)-2\pi(n/4)-\pi(n)+O(w+1+n/L^3)
 =\tfrac12\log 2\, n/L^2+O(n/L^3).
$$
También $|R'|\sim Q/4$ y hay $(0{,}01+o(1))Q$ completos en cada intervalo de los dos primos que se apartan. Si se usan $M_2$ parejas disjuntas con primos distintos, el gasto total no excede $|B|-M_2$. Para asegurar un margen fijo basta una masa de parejas estrictamente mayor que $\kappa-1/4$ en unidades de $Q$.

Al recorrer $0<s<1/4$ con peso $\kappa\,ds$ los dos segmentos de B-151 (4), los extremos exteriores tienen pendientes de módulo 1 y recorren los dos cuartos exteriores disjuntos. Los interiores tienen pendientes de módulo 2, ambos sobre $(-1/4,1/4)$. Por tanto la suma de las dos densidades de posición es $\kappa$ casi en todas partes en $(-1/2,1/2)$. En ambos segmentos la diferencia es $1/4+s$, con densidad conjunta $2\kappa<1$. La masa $\kappa/2$ supera el gasto a ahorrar en $1/4-\kappa/2>0$.

Se puede perder menos que $\min(\kappa/2,1/4-\kappa/2)$ al recortar y aproximar, dejando masa $\tau>0$ con $\tau>\kappa-1/4$. Al retirar vecindades de $0,1/8,1/4$ se evitan extremos, diferencias frontera y ambas coordenadas nulas. Queda una distancia positiva a cada frontera. Un núcleo continuo de probabilidad simétrico al intercambiar coordenadas y de radio suficientemente pequeño conserva el soporte admisible. Las dos proyecciones en coordenadas se convolucionan con la misma probabilidad, lo que conserva la **cota sobre su suma**. Para la diferencia se usa la proyección del núcleo por $(x,z)\mapsto z-x$. Los ínfimos en celdas semiabiertas dan minorantes puntuales con pérdida de masa arbitrariamente pequeña. Sus marginales $A,C$ satisfacen $A\le\kappa$, $C\le1$ incluso en las fronteras de las celdas. La malla y los pesos de $W$ se fijan en función de $\kappa$ antes de $n$.

## 3. Transferencia con una sola forma prima

**Verificación independiente de (6).** Cotejé los convenios de Harper, arXiv:1408.1662v1, en `/workspace/scratch/round3/review/harper.txt`, SHA-256 `5ba6e80a4497a0ae9ce038096c140e19c873bcb0aa696bc956fbe356f0bdbd6d`, pp. 12, 15–16 y 31–33. Aquí basta el corte de arcos original $R_H=(\log x)^{20}$ y $B_0=5$. Esto evita depender de una ampliación de la proposición 5.

Para un prefijo positivo $x\asymp n$, $x\le n$, denoto por $E_x$ la suma exponencial de lisos, por $D_x$ la completa y por $G_x=LE_x/\kappa-D_x$ su discrepancia en frecuencia. Se cumple $(\log x)^K\le y\le x^{1/100}$ para todo $K$ fijo grande y $n$ suficientemente grande. Fuera de los arcos reducidos $a/r+\beta$ con $r,|x\beta|\le R_H$, la proposición 5 da $E_x\ll\Psi(x,y)(\log x)^{-5}$ y la suma geométrica da $D_x\ll x/R_H$. Luego $G_x\ll nL^{-5}$.

Dentro, el primer resultado de arcos mayores vale para $y$ y para $x$ en lugar de $y$, pues $r\le y^{c_2}$ y $y\ge(\log x)^{c_1}$ para las constantes de Harper. Con exponente de ahorro fijo 40, el error normalizado, incluido el factor $1+|x\beta|$, es $O(nL^{-5})$. El segundo resultado se aplica pues $r\le y^{1/4}$ y $|x\beta|\le\min(y^{c_2},\exp(c_2(\log x)^{1/4}))$. Tras comparar $E_x$ con $(\Psi(x,y)/x)D_x$, el error normalizado restante es
$$
 \ll n\frac{\log(v+1)}{\log y}
 \frac{2^{\omega(r)}r^{1-\alpha}\log^2(r+1)}{\varphi(r)}
 \frac{\log^3(2+|x\beta|)}{(1+|x\beta|)^\alpha}
 \ll \frac{nL^{-1+o(1)}}{r(1+|x\beta|)} .
$$
En efecto, (2.1) de Harper da $1-\alpha=L^{-1+o(1)}$, y $2^{\omega(r)},r/\varphi(r)$ y las potencias de logaritmos restantes son $L^{o(1)}$ en ese rango. La corrección por $L\Psi(x,y)/(\kappa x)-1$ satisface la misma cota, por el §1 y $|D_x|\ll x/(1+|x\beta|)$ si $r=1$, $|D_x|\ll r$ en otro caso.

La integral de la cuarta potencia del último mayorante, sumada sobre las fracciones, es $\ll n^3L^{-4+o(1)}\sum_r\varphi(r)/r^4$. Para cualquier resto acotado puntualmente por $CnL^{-5}$ en la desigualdad para $|G_x|$, se separa la región donde domina el mayorante anterior de aquella donde domina $CnL^{-5}$. En esta última se usan dos potencias de la cota puntual y $\int |G_x|^2=O(nL)$ por Parseval. El coste es $O(n^3L^{-9})$. Integrar cuatro potencias de la cota puntual sobre todo el círculo solo daría $O(n^4L^{-20})$, insuficiente. Restar prefijos y reflejar para coordenadas negativas prueba (6) con norma $\ll n^{3/4}L^{-1+o(1)}$ en cada intervalo fijo del soporte.

**Máscaras y grados.** Para $S=(L/\kappa)1_{\mathcal S}$, $1$ o $\Lambda'(q)=1_{q\text{ primo positivo}}\log q$, restringidos a sus intervalos, cualquier máscara de módulo $\le1$ conserva las cotas de Fourier $O(n)$ en supremo y $O(\sqrt{nL})$ en norma dos. Se sigue $O(n^{3/4}L^{1/4})$ en norma cuatro. Por ortogonalidad para $i+q=j$, Hölder $(4,2,4)$ da por sustitución de un liso completo
$$
 n^{3/4}L^{-1+o(1)}(nL)^{1/2}n^{3/4}L^{1/4}
 =n^2L^{-1/4+o(1)}=o(n^2)
$$
antes del divisor $L$. La máscara arbitraria permanece en otro factor. Una fase lineal en el factor sustituido solo traslada su transformada y también se admite.

* Con máscara en $q$ se cambian ambos lisos por uno. La sección de cada rectángulo en $j=i+q$ da $n$ veces su longitud en $i/n$, con error $O(1)$. El cambio $(x,z)\mapsto(x,z-x)$ tiene jacobiano uno. El término principal del grado es $nC(q/n)\log q/L$.
* Con máscara en un extremo se cambia el otro liso. El TNP para $\vartheta(t)=\sum_{p\le t}\log p$ da $\sup_{0\le t\le n}|\vartheta(t)-t|=o(n)$, suficiente para todo intervalo trasladado. El error se suma contra una masa $O(n)$. El factor restante $S(i)/L$ vale $1/\kappa$ en los lisos. Sumando ambos papeles, el principal del grado es $nA(i/n)/\kappa$.

Tras dividir por $L$, tomar la máscara igual al signo del error de cada grado da la discrepancia absoluta total $o(nQ)$ de (5). Los signos pueden elegirse al final por la uniformidad anterior. Al sumar sobre primos, $C$ es integrable de Riemann con integral $\tau$, de donde la masa $(\tau+o(1))nQ$. Solo se usó la parte de Fourier de C-13. No se requiere sustituir un primo ni imponer la geometría $q>n/2$ de otras familias.

## 4. Impactos laterales y elección de parejas

Los términos principales de los grados están acotados por $n$. Así, quitar cualquier conjunto de $o(Q)$ vértices cuesta a lo sumo $n\,o(Q)+o(nQ)$ en peso de aristas incidentes. Esto permite retirar $\mathcal S\setminus B$, $R\setminus R'$ y los dos primos apartados aunque se conozca toda la realización anterior. No se aplica (6) a los lisos tras una selección arbitraria.

Para $j=i+q$ y $c=i+hq\in J$, el diámetro $n-1<4q$ exige simultáneamente $|h|\le3$ y $|h-1|\le3$. Fuera de los dos extremos solo quedan $h=-2,-1,2,3$. Los extremos ya están en $B$. Fijados $c,h$, cada $q$ determina $i,j$, luego el peso que toca $H_*$ es $O(nL^2|H_*|)=o(nQ)$ por el §1 con $A=3$ y $w_{ij}=O(L^2)$.

El tamaño de $C_R$ exige otra cuenta. Para $M_0$ fijo se expande $1_{(i+hq,M_0)=1}$ como suma finita de términos proporcionales a $e(ai/M_0)e(ahq/M_0)$, donde $e(t)=\exp(2\pi it)$. En la suma **previa a todo descarte**, las dos sustituciones de lisos del §3 siguen siendo válidas por traslación en frecuencia. Con $q$ fijo, la condición sobre $i$ deja $\varphi(M_0)$ residuos por traslación, incluso si $h$ no es invertible. El error por sección es $O(M_0)$ y el acumulado tras dividir por $L$ es $O(M_0 Q)=o(nQ)$. Esto da exactamente (7).

Si $M_0$ es el producto de los primos hasta $K$ fijo, todo impacto en $C_R$ pasa esta prueba para $n$ grande, incluido el signo negativo. Por positividad, la masa relativa de malos impactos para un salto tiene límite superior $\le\varphi(M_0)/M_0$. Se toma primero el límite superior en $n$, luego $K\to\infty$ por Mertens. La unión de los cuatro saltos cuesta $o(nQ)$. El cálculo ni presupone independencia con la criba ordinaria ni necesita uniformidad en $M_0$ creciente.

**Emparejamiento del autor.** Cada posición es un solo vértice, comparta o no los dos papeles geométricos. Los primos son vértices aparte. Dos posiciones determinan su único paso positivo y una posición y un primo tienen a lo sumo los dos vecinos a distancia $q$. Dos primos no coexisten en una arista. El hipergrafo simple es 3-uniforme, de codegrado $\le2$ y tiene $O(Q)$ vértices.

Con $C_0$ fijo grande, las probabilidades independientes $w_{ij}/(C_0L^2)$ son legales. Para $D_0=n/(C_0L^2)$ y las medias de grado $\mu_v$ se tiene
$$
 \sum_v\mu_v=(3\tau+o(1))D_0Q,\quad
 \sum_v(\mu_v-D_0)_+=o(D_0Q),\quad
 \mathbb E\sum_v|d'_v-\mu_v|\le\sum_v\sqrt{\mu_v}=O(Q\sqrt{D_0}).
$$
La última desigualdad usa varianza por vértice y Cauchy, sin independencia entre grados. Fijada una realización con error $o(D_0Q)$, cada eliminación en un vértice con grado superior a $R_0=\lceil D_0\rceil$ reduce la suma de excesos enteros al menos en uno. Quedan $(\tau+o(1))D_0Q$ aristas y grado máximo $\le R_0$.

En las $3b$ copias, para cada vértice de déficit $e_v$, cada pendiente $0\le r<e_v$ da exactamente una arista nueva por copia de ese vértice al resolver $t=t_a-ar\bmod b$. Dos copias con índices $a\ne a'$ determinan $r$ por $(a'-a)r=t_{a'}-t_a\bmod b$. Las diferencias $\pm1,\pm2$ son unidades porque $b$ es impar y $e_v\le R_0<b$. Con índices iguales no hay tal arista nueva. Las aristas viejas nunca contienen dos copias del mismo vértice. No se crean repeticiones y el codegrado máximo sigue siendo $\le2$.

Aplico la forma regular del teorema del índice cromático de Pippenger–Spencer citada en parejas §6. La uniformidad es fija, el grado regular $R_0\to\infty$, el tamaño crece y el codegrado es $o(R_0)$. El promedio entre $\le(1+o(1))R_0$ colores de las aristas originales en **una copia fija** es $\ge(\tau-o(1))Q$, pues $D_0/R_0\to1$. Un color da las parejas requeridas sin usar aristas de regularización.

**Contraste por otra vía.** También se puede omitir el teorema de coloración. Basta el lema elemental de [B-122, §2](../../packets/doblereparacion/informe.md) con [su precisión sobre los límites](../../packets/doblereparacion/alcance.md), de huellas `ab6f14642f19e9dde112242fd29594ba2aa5adede8b4c38e0da7ff250b210fdb` y `7cad4e89dedf4ec35f1d174816c80cb0d2b588d7088c184273f3847c2998b425`. Tras los descartes divido los pesos por $n$ y recorto sucesivamente las cargas superiores a uno. Cuesta a lo sumo la suma de excesos, $o(Q)$. Queda masa $T_0=(\tau+o(1))Q$ y la suma de pesos sobre cualquier par de vértices es $\delta\le2\max w_{ij}/n=O(L^2/n)=o(1)$. Estas son todas las hipótesis del lema junto con $N=O(Q)$ vértices y uniformidad tres. No se usa la condición de energía de otro apartado de B-122.

Para comprobar el lema en este caso, marcar cada arista de peso actual $a_e$ con probabilidad $\lambda a_e$, $0<\lambda<1/3$ fijo, independientemente. Las marcadas aisladas producen al menos $\lambda(1-3\lambda)$ veces la masa actual en esperanza. Eliminar todo vértice tocado y reducir con monedas independientes la supervivencia marginal a $s_0=1-\lambda$, posible por la cota de carga uno. En un conjunto $U$ de hasta cinco vértices la supervivencia conjunta es
$$
 s_0^{|U|}\prod_{e:e\cap U\ne\varnothing}
 (1-\lambda a_e)^{1-|e\cap U|}
 =s_0^{|U|}(1+O_\lambda(\delta)).
$$
El producto es $\ge1$ y su logaritmo se acota sumando cargas de pares de $U$. Reescalar por $s_0^{-2}$ deja en esperanza al menos $s_0$ veces la masa. Condicionada la supervivencia de un vértice, su carga tiene media $\le1+O_\lambda(\delta)$ y varianza $O_\lambda(\delta)$. Para dos aristas que solo lo comparten a él se usa la fórmula de cinco vértices. Para las que comparten otro, diagonal incluida, fijada la primera, la suma de pesos de las segundas es $\le2\delta$. Recortar los excesos cuesta en esperanza $O_\lambda(N\sqrt\delta)$ y la carga por par crece a lo sumo por $s_0^{-2}$. En $J_0$ rondas fijas se obtienen aristas disjuntas de número esperado $\ge(1-3\lambda)(1-s_0^{J_0})T_0-o(Q)$. Para cada tolerancia se fija primero $\lambda$ pequeña, luego $J_0$ grande y al final se toma $n$ grande. Esto confirma independientemente (3).

## 5. Cierre de la lista y óptimos

Asignadas las parejas, hay $\le |B|-2M_2$ puntos por limpiar. Puede procesarse toda la lista sobrante incluso si otros impactos ya borraron algunos. Para cada $t$ de ella y cada $v\in H_*$ hay a lo sumo un divisor primo $q>n/4$ de $t-v$, pues $0<|t-v|<n<(n/4)^2$. Un impacto en $C_R$ exige que $|t+jq|>n/4$ sea primo para $1\le|j|\le3$. Para cada desplazamiento, la criba del §1 hasta $\exp(L^{3/4})$ prohíbe las dos raíces de $q(t+jq)$ módulo $p\ge5$, salvo si $p\mid t$, cuando coinciden. El coste uniforme es
$$
 \ll nL^{-3/2}\prod_{p\mid t,\ p\ge5}(1+1/(p-2))
 \ll nL^{-3/2}\log L=o(Q).
$$
Hasta $L$ basta Mertens, y por encima hay $\le L/\log L$ divisores primos distintos. Es indispensable $t\ne0$, garantizado antes de la limpieza. Se descuentan los vetos de **ese** punto, los dos apartados y los ya usados. En total el número $s$ de especiales cumple
$$
 s\le |B|-M_2\le(\kappa-\tau+o(1))Q.
$$
Quedan $\ge(1/4-\kappa+\tau-o(1))Q$ opciones en cada paso.

Como los especiales son completos y evitan $C_R\cup H_*$, dar cero a los demás deja exactamente $8g+2a_0+2s$ posiciones. Cada incompleto conserva esa clase cero. Para llegar a $h=m+a_0+4g$ faltan
$$
 f=m-a_0-4g-2s\ge(1/2-2(\kappa-\tau)-o(1))Q,\qquad
 2(|R'|-s)-f=2|R'|-m+a_0+4g\to+\infty .
$$
En particular, para $e=f\bmod 2$ se tiene $0\le(f-3e)/2\le|R'|-s-2$. El primer margen es de orden $Q$, el segundo procede del término positivo de orden $n/L^2$.

La clase de 1 libera un par completo, pues solo cabe $1,1\pm q$ y los dos últimos son pares de módulo $>15w$. Para $e=1$ se libera $r_2\in(0{,}40n,0{,}41n)$ y se da a $r_1\in(0{,}28n,0{,}29n)$ la clase de $r_2$. Los posibles impactos aparte de $r_2$ son $r_2-jr_1$ para $j=1,2,3$, en $(0{,}11,0{,}13)n$, $(-0{,}18,-0{,}15)n$ y $(-0{,}47,-0{,}43)n$. Los dos primeros quedan fuera de las zonas permitidas y el tercero es par negativo. Se ganan exactamente tres signos, $\pm r_1,-r_2$. El resto se completa con $(f-3e)/2$ pares. Los especiales mantienen cubierto todo $B$ sin ayuda de las clases provisionales, por lo que cambiar estas clases no reintroduce intrusos.

La lista es $H_*$ más $m-a_0-4g$ signos aislados. Todos evitan cero en los primos impares hasta $y$, por las versiones guardadas o por primalidad y tamaño. Al sumar $D$ a puntos y clases, fijar la clase de $D$ en cada primo impar $\le y$ conserva la lista para cualquier subfamilia. En $z=y$ se excluye el posible primo igual a $y$, y en $z=2$ sigue excluido el 2. Un primo igual a $n/2$ es ordinario. Un primo igual a $n$ es alto y solo puede cubrir un punto.

Cada primo alto cubre a lo sumo dos puntos. Si $\nu$ es el máximo número de parejas disjuntas de colores altos distintos, asignar cada acierto a un solo primo da $I\le m+\nu$. Usar esas parejas y dirigir los demás primos a puntos libres da $I=\min(h,m+\nu)$. En el ciclo $j$ del índice $i$ las diferencias son
$$
 \begin{pmatrix}p_i-h_j&p_i\\p_i-2h_j&p_i-h_j\end{pmatrix}.
$$
Usar dos aristas disjuntas con colores distintos requiere $p_i$, común a los dos ciclos. Se alcanzan tres por índice mediante $p_i,p_i-2h_1$ en el primero y $p_i-h_2$ en el segundo. Los colores auxiliares, incluidas todas sus aristas accidentales, solo pueden aportar $a_0$ parejas y se alcanzan con las propias. Así $\nu=3g+a_0$ e $I=m+3g+a_0=h-g$. Con semipesos en cada ciclo y peso uno en las parejas auxiliares se saturan todos los activos. Las dos medias unidades sobrantes por índice y los $m-5g-a_0$ colores libres pagan exactamente los $m-4g-a_0$ aislados. Por tanto $F=h$.

## 6. Reproducción y prueba adversaria

Desde la raíz de la copia, con Python 3.12.14, ejecuté los dos modos de cada programa. Contrasté las huellas de los ficheros y de las salidas con SHA-256. Los modos normales acabaron con código 0 y los negativos con código 10 y el fallo previsto.

```sh
git status --short --branch
git rev-parse HEAD main
sha256sum research/packets/dosintrusos/{informe.md,verificar.py,gate0_receipt.json}
python3 -O -B research/packets/dosintrusos/verificar.py
python3 -O -B research/packets/dosintrusos/verificar.py --self-test
python3 -O -B research/packets/listacritica/verificar.py
python3 -O -B research/packets/listacritica/verificar.py --self-test
python3 -O -B research/reviews/reservacritica/control_revisor.py
python3 -O -B research/reviews/reservacritica/control_revisor.py --self-test
python3 -O -B research/reviews/dosintrusos/control_revisor.py
python3 -O -B research/reviews/dosintrusos/control_revisor.py --self-test
git diff --check
python3 tools/check_public.py
```

El [control de B-151](../../packets/dosintrusos/verificar.py) reprodujo los 134 bytes del recibo, SHA-256 `da7fb799ba4d41691bfef686e993d7be26bdec0417bb105a21edabb15161a320`. Verifica cuatro márgenes, 984 fibras y seis grafos con 181, 195, 296, 385, 544 y 716 aristas permitidas. Su negativo devolvió `VIOLATION: tercer salto +61` al omitir $-98+3\cdot53=61$. Los dos programas previos de B-147 y R147 conservaron las salidas normales de [su dictamen](../reservacritica/informe.md), de huellas `73f1ad35cfa39c178fd80f6f6096f9bf60306ebeb39c4cf3538480582196ce87` y `b3dd8c5c09867369625120dde8b3fb760e3a652072bc866ecd5fee752a861765`. Sus negativos detectaron las diferencias previstas $[-396883,396883,500000]$ y $[176609]$.

El [control añadido](control_revisor.py), SHA-256 `ccc306a0bacb4ee897e56497968bde1e0620888a5a32d051981151a798267594`, reutiliza de [R147](../reservacritica/control_revisor.py), SHA-256 `d6c070747a2a51d9b59bd426fd3d0507cc14c9c1194f2a9dc7a2c4c1aae9cf91`, los diez activos, las funciones de primos, clases y comprobación, y la enumeración de los óptimos. Fijo $w=160$, $g=a_0=1$ y elevo el corte. En ambos tamaños hay **3 105 intrusos más que primos completos** incluso antes de apartar dos. Se buscan parejas de lisos de distinta paridad con diferencia prima disponible. La prueba de admisión recorre la clase entera en $J$. Se procesan los no emparejados, se resuelven los dos tipos de ajuste y se vuelve a cribar desde cero en $[1,n]$ al corte superior y sucesivamente al añadir cada primo impar inferior. El control de óptimos recorre también la arista accidental de color auxiliar y comprueba los créditos de las asignaciones altas.

| $n$ | $y$ | $\lvert R'\rvert$ | $\lvert B\rvert$ | $M_2$ | $s$ | $f$ | $F$ | $I$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 700 701 | 23 | 13 549 | 16 654 | 3 904 | 12 750 | 1 093 | 26 603 | 26 602 |
| 700 702 | 47/2 | 13 549 | 16 654 | 3 904 | 12 750 | 1 092 | 26 602 | 26 601 |

El testigo en el sentido opuesto al del autor usa los lisos $i=173745$, $j=350336$ y el primo $q=176591$. Su clase en $J$ para $n=700701$ contiene exactamente $-179437,-2846,173745,350336$. El único impacto prohibido es $i-2q=-179437$, el signo negativo de un primo completo. En el negativo se tolera solo esa pareja defectuosa y se garantiza que el signo se debía conservar. La discrepancia final fue exactamente `VIOLATION: diferencia en la lista 700701 [-179437]`. Las huellas de las salidas normal y negativa son `f0b409ec4de64f2cc646b9bde6b4e128437d735a9715239bddc002defcf3fa81` y `4c617e745d84fe7da4dba7dfcdd23ede2bc5a0a447f52e58fc7cfb5df56022b9`. Estos parámetros finitos y la selección voraz comprueban la lógica de la limpieza y el ajuste. La transferencia y la existencia asintótica de suficientes parejas dependen de la prueba escrita.

Durante la revisión `main` pasó a `2f2ca8c20ef3fb6506859c835e36eaed8112ab6a`, versiones `4/2/7`. Cotejé los cambios de B-149 y comprobé la igualdad de las fichas, reservas y relevos de B-147 y B-151, así como la ausencia de diferencias en las fuentes aquí utilizadas. En la copia asignada, `git diff --check` terminó sin incidencias y el control público dio «1521 archivos, 306 módulos, 143 lemas y objetivos, 12 investigaciones y 5 reservas. Control local OK.»

## Límites y primer ensayo siguiente

El dictamen asume el TNP con $\pi(x)=\operatorname{li}(x)+O(x/\log^5 x)$, Mertens, el equivalente de Dickman, Hildebrand y los resultados de Harper en las formas cotejadas. Para Kelley–Meka se usa el enunciado cuantitativo de B-147, contrastado con el artículo en R147. La vía de coloración usa Pippenger–Spencer en la forma citada. El contraste con B-122 permite obtener (3) sin esa última entrada. No he vuelto a comprobar los artículos originales de Kelley–Meka o Pippenger–Spencer ni las demostraciones de los teoremas externos. No hay umbral efectivo ni uniformidad si $\kappa$ varía con $n$. El exponente $1/u$ tiende a cero. La brecha solo se ha establecido conservando las clases inferiores.

Para $\kappa=1/2$ el supremo de la masa permitido por las capacidades continuas es $\kappa/2=1/4$ y coincide con el ahorro exigido a primer orden. El término positivo de $2|R'|-m$ controla el ajuste por arriba, sin pagar una pérdida fija en las parejas. Para $\kappa>1/2$, bajo (1) y (2) de B-151, $|B|-2|R|$ ya tiene orden $Q$ y una clase de reserva cubre como máximo cuatro posiciones. Se necesitarían entonces $\gg Q$ clases con al menos tres intrusos, o cambiar el esquema. Como primer ensayo estudiaría las ternas $i,i+q,i+2q$ con $q\in R'$, imponiendo desde el principio que cualquier cuarto impacto evite $C_R\cup H_*$. La sustitución de un liso probada para tres formas en el §3 de este dictamen no da automáticamente la estimación de cuatro formas que exigiría ese ensayo.
