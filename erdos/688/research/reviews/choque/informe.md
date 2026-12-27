# B-196 · Dictamen independiente sobre los cruces de dos bandas

Codex, revisión de `lectura_choque`, 26 de diciembre de 2026. Autor del [informe examinado](../../packets/choque_entre_bandas/informe.md) y de su [programa](../../packets/choque_entre_bandas/verificar.py), Codex `choque_entre_bandas`. Todas las referencias numéricas entre paréntesis sin otra indicación son a ese informe.

**Dictamen favorable con el alcance siguiente.** Reconstruí las pruebas de (1)–(15), incluido (10a), y el modelo del §6.1. No encontré un paso inválido en esos enunciados. Distingo tres resultados que se pueden utilizar por separado.

* **Coste y pérdida.** Para las bandas fijas, la tendencia a cero de $M=\mathbb E U_A D_T$ equivale a la de $W=w_{A\cup T}$. La identidad finita conserva el error con signo. La cuarta clase más barata, promediada con los pesos $1/q$ **sin dividir por su suma**, cuesta eventualmente más de $0{,}000318$ en las bandas indicadas. Esto no acota por abajo la primera clase.
* **Cancelación aritmética.** Para $a<2/5$, el §4 demuestra (6) con las restricciones de orden, grado y coeficientes del §3. La prueba es independiente del presupuesto de listas y de la pérdida pequeña. Tampoco precisa un teorema externo de caracteres o de nilsecuencias.
* **Consecuencias.** En (10a) se permiten a la vez todas las alternativas del umbral para una misma asignación inferior. Se exige $b_B\ge b/2$ para el enunciado completo. El equilibrio es agregado, en masa de cruces y con marcas comunes. En (14) la minimización en cada residuo alto se hace dentro de cada vector. La misma familia de vectores sirve para cada asignación baja. El vector que da el máximo puede depender de ella.

El §7 de **este dictamen** contiene dos variantes propias para contraste. Han de quedar separadas de la decisión sobre la prueba de autor. Siguen abiertos el mínimo positivo para la primera clase, la mejora del límite superior $1/e$ y las dos preguntas del #688. Este es un dictamen matemático escrito con controles finitos, sin ejecución de Lean.

## 1. Fuente, alcance y criterio de refutación

Trabajo en la copia `65a7d17e532e442ff634621591dece535f100041`, rama `r20/lectura_choque`, base `adc326287ea385d866318a1147044e8710695b9f`, versiones de estado, prioridades y catálogo **37/6/65**. El cambio entre ambas referencias es solo la reserva en el catálogo. La clave B-196 es `ab9dace5c58deb7a30d773ac89c55eff1b7a8f337fcfb84e33a56929ae93f408`. El productor declara base `3dd29c49cc958f54777b681517776e6750b3143b`, copia `9914ae3a7ffc5683e65d27f5f3e7286ca56a0815` y versiones 37/6/59. He revisado la versión de su entrega cuyos SHA-256 constan en §8. La referencia local `main` coincidía al comienzo con mi copia. Sin remoto configurado.

Fijé como prueba adversaria una familia con dos residuos **del mismo primo** suficientemente baratos. La diagonal de la lista completa y la de una clase por primo darían respuestas distintas. Para (6) busqué colisiones en los órdenes de anulación, sumas con la única raíz simple en la mitad conjugada e intervalos donde la congruencia de dos traslaciones dé un múltiplo distinto de cero. Para (14) contrasté la media del mínimo con el mínimo de la media. El criterio de cierre era reconstruir los pasos uniformes y sus márgenes o identificar la primera inferencia falsa y conservar las anteriores. Ninguno de los cálculos finitos sustituye a la prueba asintótica.

Trabajo siempre en $I=[1,n]\cap\mathbb Z$, con media $\mathbb E=\frac1n\sum_I$. Las bandas de primos son
$$
 A=(n^u,n^a],\qquad T=(n^a,n^v],\qquad 1/e<u<a<v<1/2.
$$
Los extremos son fijos. En la pregunta inicial $\log(v/a)>2\log(a/u)$. Cuando no se usa esta condición lo indico. Hay una clase elegida por primo, con representante $1\le b_p\le p$ para los índices $j_p=(x-b_p)/p$. Escribo $X_{p,z}$ para la indicadora de la clase $z$ y $X_p$ para la elegida. Una lista auxiliar cuenta cada clase distinta una vez. Uso $D$ para un grado de incidencias cuando el contexto lo distingue del grado de las fases, $U=1_{D>0}$, $g=D-U$, $w=\mathbb E g$ y $C=\mathbb E D(D-1)$. Todas las pérdidas de este dictamen se dividen por $n$.

## 2. La identidad y el mínimo de la primera clase

Sean $s=\sum_A1/p$, $b=\sum_T1/q$, $r=b/s$ y $\rho=n^{2v-1}+n^{-u}$. La estimación elemental de [B-72 §1](../../packets/adversaria/informe.md) basta. Para recordarla, las potencias primas en $(m,2m]$ aportan cada una su $\log p$ a la valoración logarítmica de $\binom{2m}m$. Las aportaciones de las demás potencias son no negativas. La cota $2m\log2$ y la suma diádica dan $\sum_{d\le x}\Lambda(d)=O(x)$. En
$$
 \log(\lfloor x\rfloor!)=\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor
$$
los pisos cuestan $O(x)$. La integral de $\log t$ y la convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$ para la contribución de potencias superiores dan $\sum_{p\le x}\log(p)/p=\log x+O(1)$. La sumación parcial contra $1/\log x$ en cada banda da $s=\log(a/u)+O(1/\log n)$ y $b=\log(v/a)+O(1/\log n)$. Separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. En los errores de potencia se mantienen las masas **finitas**.

Cada par de primos distintos fija una única clase módulo su producto. El error por pareja en la media es a lo sumo $1/n$. Las diagonales omitidas suman como máximo $(s+b)n^{-u}$. Así $C(A)=s^2+O(\rho)$, $C(T)=b^2+O(\rho)$ y $\mathbb E D_A D_T=sb+O(\rho)$, uniformemente. Defino
$$
 R=C(T)+r^2C(A)-2r\mathbb E D_A D_T,\qquad h=\mathbb E U_AU_T.
$$
Se tiene $R=O(\rho)$, pues $r$ está acotada. La norma de $g$ al cuadrado es $C-w$, por la identidad puntual $g^2+g=D(D-1)$. En la ficha se desarrolla $\|g_T-rg_A\|_2^2$ y se usa
$\mathbb E g_Ag_T=\mathbb E D_AD_T-M-\mathbb E g_AU_T$, con el último promedio a lo sumo $w_A$. Sale $w_T+(r^2-2r)w_A\le 2rM+R$. El coeficiente de $w_A$ se anula en $r=2$.

Para cotejar (1) escribí $F=g_{A\cup T}-g_A=D_T-(1-U_A)U_T$. Su producto con $g_A$ es $D_Tg_A$. Al pasar de $g_T^2$ a $F^2$ se añade $U_A(2D_T-U_T)$. En consecuencia
$$
 \|F-rg_A\|_2^2+w_T+r^2w_A+h=2(r+1)M+R .
$$
Es exacta en cualquier tamaño con $s>0$. Además $W=w_A+w_T+h$ y $M=h+\mathbb E U_Ag_T\le W$. Para $r>0$ vale
$$
 M\le W\le\max(1,r^{-2})\,[2(r+1)M+R].
$$
Basta que $r$ permanezca acotada y separada de cero para la equivalencia asintótica. Las mismas implicaciones valen al minimizar los perfiles, aplicando la cota superior en uno que minimice $M$. El indicador de soporte $h$ por sí solo perdería la multiplicidad. El argumento de [B-72 (1)](../../packets/adversaria/informe.md) paga una raíz cuadrada en ese caso.

Dada la elección inferior $\mathcal A$, defino
$$
 u_{q,z}=q\mathbb E X_{q,z}U_A,\qquad
 M_0=M(\mathcal A)=\sum_{q\in T}\frac{\min_z u_{q,z}}q,\qquad M_*=\min_{\mathcal A}M_0 .
$$
La función a minimizar en $T$ es aditiva entre primos para $\mathcal A$ fija. Por ello $M_0$ es realizable con una clase por primo. Si $\liminf M_*\ge c>0$, cada cobertura en un corte fijo $\xi<u$ necesitaría capacidad al menos $1+M_*$, y dispone de $\log(1/\xi)+o(1)$ por el recuento anterior y un redondeo por primo. Excluir cada corte $\exp(-1-c)<\xi<u$ basta por monotonía para el supremo, aun si este no se alcanza. Para una sucesión de cortes tendiendo a $1/e$ con $o(n)$ huecos, ambas bandas están finalmente disponibles y el exceso normalizado total queda acotado por $\log(1/\xi)-1+o(1)$ para cada $\xi<1/e$. Al hacer $\xi\uparrow1/e$ se fuerza $M=o(1)$.

## 3. Listas y cifras de la cuarta clase

Sea $0<\theta<1$ fijo con $1-\theta>2\log(a/u)$. Marco $u_{q,z}\le\theta s$ y doy peso $c_{q,z}=1-u_{q,z}/s$ en la lista, cero fuera. Las clases de $A$ tienen peso uno. Sean
$$
 L=D_A+\sum c_{q,z}X_{q,z},\quad
 \ell=s+\sum c_{q,z}/q,\quad t=s+\sum c_{q,z}^2/q,\quad
 d_0=\sum_q\left(\sum_z c_{q,z}/q\right)^2,\quad \gamma=t/\ell .
$$
Es esencial no suponer de entrada que $\ell$ esté acotada. La suma $J$ de todos los pesos sin denominadores cumple $J\le n^v\ell$ y $\ell\ge s\gg1$ con constante dependiente de la banda. En $\mathbb E L^2$ las clases distintas de un mismo primo son disjuntas. Las diagonales literales aportan $t+O(J/n)$ y los primos distintos aportan
$\ell^2-d_0-\sum_A p^{-2}+O(J^2/n)$. Al centrar se resta $\ell^2+O(\ell J/n+J^2/n^2)$. De aquí
$$
 \operatorname{Var} L\le t-d_0+O(\rho\ell^2).
$$
También $0\le d_0\le t-s$ por Cauchy en cada primo. Escribo $w=w_A$ y $V=s^2-w-w^2$. Entonces $\operatorname{Var}g_A=V+O(\rho)$. Al promediar la cota puntual $2g_A\le D_A(D_A-1)$ resulta $w\le C(A)/2$, por lo que $V\ge s^2/2-s^4/4-O(\rho)\gg1$. Aquí $\lim s\le1-\log2<1/2$.

En una opción marcada,
$$
 q\mathbb E X_{q,z}g_A=s-u_{q,z}+O(q|A|/n)=s c_{q,z}+O(\rho).
$$
La contribución de $D_A$ a $\mathbb E Lg_A$ es $C(A)$, de modo que $\operatorname{Cov}(g_A,L)=st-w\ell+O(\rho\ell)$. Como $t\le\ell$, Cauchy da $(st-w\ell)^2\le V(t-d_0)+O(\rho\ell^2)$. Al restar $Vt^2$ de ese cuadrado queda
$$
 \ell^2\big[\gamma(\gamma-2s)w+(1+\gamma^2)w^2\big].
$$
Es no negativo eventualmente, pues $1-\theta\le\gamma\le1$. Primero se deduce $t^2\le t+O(\rho t^2)$ usando $\ell\le t/(1-\theta)$ y $V\gg1$. Se absorbe el último término para obtener $t=O(1)$. Solo entonces dividir por $V$ y debilitar $1/V\ge 1/s^2$ en el sumando no negativo da (2), con error $O(\rho)$. Se obtiene $t\le1+O(\rho)$ y por tanto $\sum_q k_q/q\le(1-s)/(1-\theta)^2+O(\rho)$. El descuento de $s$ proviene de incluir las propias clases de $A$ y conserva validez sin hipótesis de pérdida, a diferencia del descuento de [B-161 §6.3](../../packets/marcas_exactas/informe.md).

Sea $U_j=\sum_q u_{q,(j)}/q$ donde $(j)$ ordena por coste en cada primo, con residuos distintos aun en los empates. Así $U_1=M_0$. Con $\lim s<1/4$ se admite $\theta=1/2$. En la lista $c^2\ge1-2u_{q,z}/s$ por el cuadrado completo, y fuera el lado derecho es negativo. Para cualquier selección de $k$ residuos distintos por primo, con $k$ fijo, la suma de sus costes ponderados es al menos $s(s+kb-1)/2-O(\rho)$. Aplicado a los cuatro primeros,
$$
 4U_4\ge\sum_{j=1}^4 U_j\ge s(s+4b-1)/2-O(\rho).
$$

Para $(u,a,v)=(0{,}368,0{,}390,0{,}499)$ encerré $e^{-1}$ por las sumas alternadas de grados nueve y ocho. En particular $4/11<1/e<0{,}368$. Usé para $\log(1+x)$ los truncamientos alternados de grados 24 y 25, con $x=11/184$ y $109/390$. En los valores límite $s_\infty,b_\infty$ se verifica $2s_\infty<b_\infty$, $4b_\infty<0{,}986$ y
$$
\begin{aligned}
0{,}00031863401665
 &< s_\infty(s_\infty+4b_\infty-1)/8 < 0{,}00031863401666,\\
0{,}00619402680300
 &< b_\infty-\frac{1-s_\infty}{4(99/100)^2} < 0{,}00619402680301.
\end{aligned}
$$
La segunda línea usa que la masa de los primos con al menos cuatro opciones de coste $\le s/100$ paga cuatro veces su valor en $\sum k_q/q$. Los márgenes estrictos dan las dos cifras del informe eventualmente, de modo uniforme. Si $M_0=o(1)$ la masa sin ninguna opción de ese coste es $\le100M_0/s=o(1)$. En masa mayor que $0{,}00619$ quedan entonces entre una y tres. Se admite que en cada primo exista al menos una clase muy barata. Para $k=1$ el lado inferior de (4) es negativo.

## 4. Auditoría independiente de la estimación aritmética (6)

Añado $a<2/5$ y fijo $D\ge0$ entero, sin variar con $n$. Adopto los parámetros del autor
$$
 \zeta=2-5a,\quad L_0=1+D(D+1)/2,\quad
 k=\lceil2aL_0/\zeta\rceil,\quad \eta=\zeta/(64k).
$$
Los términos permitidos son $\chi(j-z)e(P(j))$ con $e(t)=\exp(2\pi i t)$, $z\in\mathbb Z$, $P$ real de grado $\le D$ y $\chi$ carácter multiplicativo no principal módulo el primo de la fila, extendido por cero, de orden $\le n^\eta$. Se admiten combinaciones finitas de norma de coeficientes $\ell^1$ a lo sumo $n^\eta$ por fila. La acotación puntual $|\phi_p|\le1$ se exige para las aplicaciones de §5. Para un carácter de orden $m$ y una parte de sus valores no nulos, restar la proporción dentro del grupo anula el término constante. Parseval y Cauchy dan suma de módulos $\le\sqrt m$ en los demás modos. Se prolonga la función por cero en el argumento cero.

### 4.1. Raíz simple, dimensión y multiplicidad

En $\mathbb F_p$ con $p\in A$, sea $2\le m\le n^\eta$ el orden local, $h=(p-1)/m$ y $f$ de grado $d\le km$ con una raíz simple $\alpha$. El grupo de unidades es cíclico. El mínimo común múltiplo de los órdenes se realiza mediante un producto de elementos de órdenes potencias primas coprimas máximas. Todos los elementos son raíces de la unidad con ese exponente, que por el grado debe ser al menos $p-1$ y por Lagrange divide $p-1$. El núcleo de $y\mapsto y^h$ es el mismo que el de $\chi$, ambos de tamaño $h$. Así basta repartir $f(x)^h$ entre las $m$ raíces de la unidad $\xi$.

Tomo $A_0=\lfloor p/(2m)\rfloor$, $B_0=\lfloor\sqrt p/(16km^2)\rfloor$, $R_0=mB_0-1$. Uniformemente $B_0\to\infty$ por $2\eta<u/2$, $A_0<h$ y $1\le R_0<p$ eventualmente. Para verificar la independencia de los monomios de Stepanov hice el cambio de base
$$
 X^{i+jp}\longmapsto (X-\alpha)^{i+jp},\qquad 0\le i<A_0,\quad 0\le j<B_0 .
$$
Es triangular con diagonal uno, por $(X-\alpha)^p=X^p-\alpha^p$. Al multiplicar por $f^{hc}$, $0\le c<m$, cada orden de anulación es exactamente $i+jp+hc$. Sus restos módulo $p$ están en intervalos $[hc,hc+A_0)$ disjuntos y sin vuelta, y el cociente fija $j$. Por tanto el menor orden en una combinación con coeficientes no todos nulos es único. Si se suprime la simplicidad puede fallar. En $p=41,m=4,h=10$ y $f=(X-\alpha)^2$, las columnas $(i,j,c)=(1,0,2)$ y $(0,1,0)$ coinciden.

En la base original la identidad
$$
 f^l (X^i f^{hc})^{(l)}= f^{hc}Q_{i,c,l}
$$
da, derivando y multiplicando por $f$, $Q_{l+1}=fQ_l'+(hc-l)f'Q_l$ con $Q_0=X^i$. Es polinómica incluso cuando $l>hc$. Se cumple $\deg Q_l\le i+l(d-1)$. Fijada $\xi$, anular idénticamente $\sum a_{ijc}X^j\xi^c Q_{i,c,l}$ para cada $l<R_0$ impone a lo sumo
$$
 R_0(A_0+B_0-1)+(d-1)R_0(R_0-1)/2
$$
condiciones. Frente a $mA_0B_0$ incógnitas sobran al menos $A_0-R_0 B_0-dR_0^2/2$. Los dos sustraendos son $\le p/(256k^2m^3)$ y $\le p/(512km)$ respectivamente. Con $A_0\ge p/(2m)-1$ y $p/m\to\infty$ queda dimensión positiva. La independencia anterior da un polinomio auxiliar $\Phi$ no nulo.

En cada punto contado por $N_\xi=\#\{x:f(x)^h=\xi\}$, $f(x)\ne0$, $x^{jp}=x^j$ y todas las derivadas positivas de $X^{jp}$ son nulas. Las condiciones anulan las derivadas de $\Phi$ de órdenes $0$ a $R_0-1$. Los factoriales de esos órdenes son invertibles porque $R_0<p$. Así $R_0N_\xi\le\deg\Phi\le B_0p+A_0+dp$. Al restar $p/m$ del cociente resulta un resto superior
$$
 (p/m+A_0+dp)/R_0\ll_k m^2\sqrt p
$$
por $R_0\asymp_k\sqrt p/m$. El déficit total $\sum_\xi(p/m-N_\xi)$ está entre cero y $d$. La suma de los valores absolutos de las desviaciones es como máximo dos veces la suma de las positivas más $d$. La contribución constante $p/m$ se anula al ponderar por el carácter no trivial en las raíces. Sale (11), con $O_k(m^3\sqrt p)$ también si el orden crece.

### 4.2. Momento completo en dos primos

Ahora $p,h$ son primos distintos de $A$, $m_0=ph$ y $B=\lfloor m_0^{1/(2k)}\rfloor$. Los caracteres locales pueden tener órdenes distintos. De $a>4/11$ se tiene $0<\zeta<1/5$, $2a/\zeta>4$, por tanto $k\ge4L_0$. En particular $B\le n^{a/k}<n^u$. Los enteros distintos del intervalo de traslaciones siguen siendo distintos en ambos cuerpos.

Al expandir el momento $2k$ con pesos complejos de módulo $\le1$, las tuplas sin ningún valor de multiplicidad uno tienen a lo sumo $k$ valores distintos. Cuestan $O_k(B^k m_0)\ll_k B^{2k}\sqrt{m_0}$ por $B^k\asymp_k\sqrt{m_0}$. Si hay un valor único solo en la mitad conjugada, se intercambian ambas mitades conjugando el producto, lo que conserva el módulo de la suma completa. Para cada factor local de orden $m$ se obtiene el polinomio
$$
 \prod_{i\le k}(X+j_i)\prod_{k<i\le 2k}(X+j_i)^{m-1}.
$$
También en un cero da el producto correcto. Tiene grado $km$ y una raíz simple en la primera mitad. La suma completa se factoriza por el resto chino y (11) da $O_k(n^{6\eta}\sqrt{m_0})$ por tupla. Esto demuestra (12). No se requiere que ambas componentes locales sean cuadráticas.

### 4.3. Amplificación, fase y colisiones en intervalos arbitrarios

Un intervalo $J$ tiene $N$ enteros, $|N-n/m_0|\le1$. Pongo $H=\lfloor N n^{-8\eta}/B\rfloor$. Los extremos de $N$ están entre $\frac12 n^{1-2a}$ y $2n^{1-2u}$. Hay margen en
$$
 1-2a-8\eta-a/k \ \ge\ 1-2a-\zeta/(8k)-\zeta/(2L_0)>0.
$$
Luego $H\asymp N n^{-8\eta}/B$. Además $H<N<\min(p,h)$ y $2NH<m_0$ para $n$ grande, por $1-2u<u$ y $2-4u<2u$. Los multiplicadores $1\le t\le H$ son unidades.

Trasladar por $tj$ y promediar en $t\le H,j\le B$ altera la suma a lo sumo en $2HB$, incluidas las dos puntas del intervalo. Para cada $(x,t)$ uso $\chi(x+tj)=\chi(t)\chi(xt^{-1}+j)$. En $P(x+tj)$ retiro la constante al tomar módulo y aproximo el coeficiente de $j^l$ módulo uno por una malla uniforme de $\lceil n^{8\eta} B^l\rceil$ puntos. El error por exponencial es $O_D(n^{-8\eta})$ porque $j^l\le B^l$. Hay $\ll_D n^{8D\eta} B^{L_0-1}$ combinaciones, una si $D=0$. Se puede maximizar la suma interna en la malla de forma distinta para cada residuo $y=xt^{-1}$. Para acotar el momento de ese máximo $Z(y)$ basta sumar los momentos de todas las opciones.

Sea $\nu(y)$ el número de representaciones por $(x,t)$. Para $t_1,t_2$ fijos una colisión exige que $x_1t_2-x_2t_1$ sea múltiplo de $m_0$. El recorrido tiene diámetro $\le2NH<m_0$. Hay a lo sumo un múltiplo, que **puede ser distinto de cero**. Si hay una solución, las restantes avanzan por pasos $(t_1,t_2)/\gcd(t_1,t_2)$, dando a lo sumo $1+N\gcd(t_1,t_2)/\max(t_1,t_2)$ soluciones. Para $t_2\le t_1$ la suma de los cocientes es $\le \sum_{d\mid t_1} (d/t_1)(t_1/d)$. Sumar los divisores hasta $H$ cuesta $\le H(1+\log H)$. Como $H<N$,
$$
 \sum\nu=NH,\qquad \sum\nu^2\ll NH\log(2H).
$$

Salvo $O_D(n^{-8\eta})$ en la media, queda $\sum\nu Z/(NHB)$. Hölder sobre $\nu^{1-1/k}\nu^{1/k}Z$ con exponentes $k/(k-1),2k,2k$ da
$$
 \left(\frac{\sum\nu Z}{NHB}\right)^{2k}
 \le\frac{(NH)^{2k-2}\sum\nu^2\sum Z^{2k}}{(NHB)^{2k}}
 \ll \frac{\log(2n)\,n^{(8D+14)\eta}B^{L_0}\sqrt{m_0}}{N^2}.
$$
El $14$ reúne el $6$ de los dos órdenes locales y el $8$ de $1/H$. Se tiene $\sqrt{m_0}/N^2\ll n^{5a-2}=n^{-\zeta}$ y $B^{L_0}\le n^{\zeta/2}$. La desigualdad $8D+14<16k$ se sigue de $k\ge4L_0$ para todo $D\ge0$. Así el exponente es estrictamente menor que $-\zeta/4$ antes del logaritmo, que se absorbe en el margen fijo. La raíz $2k$ da el ahorro $n^{-\zeta/(8k)}=n^{-8\eta}$ de (13). No se afirma uniformidad en un grado $D$ creciente ni en el extremo $a=2/5$.

### 4.4. De la suma corta a las filas

Escribo $x=x_0+ph\,l$ en la intersección, $j_p=i+hl$ y $j_h=j+pl$. Un solo entero $c$ puede satisfacer $hc\equiv i-z_p\bmod p$ y $pc\equiv j-z_h\bmod h$. El producto de caracteres es
$$
 \chi_p(h)\overline{\chi_h(p)}\,
 \chi_p(l+c)\overline{\chi_h(l+c)} .
$$
El producto local de la derecha define el carácter módulo $ph$ de §4.2, con extensión nula en los no invertibles. El intervalo se traslada por $c$ y la diferencia de fases, compuesta con dos aplicaciones afines, sigue siendo real de grado $\le D$. El cambio de intervalo está cubierto por §4.3. En una pareja de términos el coste en la media inicial es $O(n^{-8\eta}/(ph))$. Abrir las combinaciones cuesta a lo sumo $n^{2\eta}$ y $\sum_{p\ne h}(ph)^{-1}\le s^2=O(1)$. Esto prueba incluso la suma de módulos de las medias por pareja en (6). Introducir una marca arbitraria **dentro de cada promedio de pareja** carecería de esta justificación.

## 5. Qué se deduce de (6)

### 5.1. Diagonal, coste y marca común

Sea $S=\sum_A X_p\phi_p(j_p)$, con $|\phi_p|\le1$, y $\mathcal H=\{D_A\ge2\}$. Se toma $|S|^2/D_A=0$ cuando $D_A=0$. En $Q=\mathbb E 1_{\mathcal H}|S|^2$ se puede quitar la indicadora en los términos de dos primos distintos. En la diagonal se conserva y $1_{\mathcal H}D_A\le2g_A$. Por (6), $Q\le2w_A+O(n^{-6\eta})$. Fuera de $\mathcal H$ tanto $|S|$ como $|S|^2/D_A$ son $\le U_A$. Dentro, Cauchy da $\|D_T\|_2\sqrt Q$ para el término lineal. Para el cuadrático uso $D_T=F=rg_A+(F-rg_A)$, $g_A/D_A\le1$ y $|S|^2/D_A\le|S|$. Así, con $Y=\|F-rg_A\|_2^2$,
$$
 \mathbb E D_T |S|\le M+\|D_T\|_2\sqrt Q,\qquad
 \mathbb E D_T |S|^2/D_A\le M+rQ+\sqrt{YQ}.
$$
Son (8). Para comprobar la constante de (9) tomo $X=r^2(2w_A+C n^{-6\eta})/2$ con la cota superior de $Q$. Por (1), $X+Y\le2(r+1)M+O(\rho+n^{-6\eta})$. Además
$$
 r(rQ+\sqrt{YQ})\le2X+\sqrt{2XY}
 \le(1+\sqrt{3/2})(X+Y).
$$
La última cota es Cauchy para $(X-Y,2\sqrt{XY})$ contra $(1,1/\sqrt2)$ después de restar $X+Y$. Se obtiene exactamente $1+2(1+\sqrt{3/2})(1+1/r)$ como coeficiente de $M$. El primer término lineal de (8) usa $\|D_T\|_2^2=b+b^2+O(\rho)$, así su error adicional es $O(\sqrt{M+\rho}+n^{-3\eta})$.

Al normalizar por $\mathbb E D_A D_T=sb+O(\rho)\gg1$, (9) mide el segundo momento de la media de las señales bajas en una posición tomada con peso $D_A D_T$. Con $M\to0$, esta media tiende a cero en ese sentido. Para (10) se fija una función común $|Y_0(x)|\le1$ y en cada fila un término cercano a su supremo. Un coeficiente de módulo uno por fila alinea sus medias complejas. La suma resultante se acota por $\mathbb E D_T|S|$ y se deja tender a cero la tolerancia para cada $n$. Esto permite recortar cualquier conjunto común al final. Para deducir una afirmación relativa dentro del recorte hace falta dividir por su masa efectiva. El control absoluto por sí solo no proporciona un error relativo pequeño si esa masa también tiende a cero.

Una marca por incidencia destruiría la deducción. Con la misma señal de Legendre como prueba y como marca propia de cada fila, los productos valen uno salvo en los ceros. Cada cero en un cruce exige una clase módulo $p^2q>n$ y cuesta como máximo un sitio por pareja, en total $O(n^{a+v-1})$. Así se alcanzaría $sb+o(1)$. Esta distinción precisa la comparación con [B-152](../../packets/estructura_filas/alcance.md). La prueba de [B-146 §§5–6](../../packets/medidafilas/informe.md) también separa la complejidad de las pruebas por fila y la medida que se distribuye. B-196 no necesita invocar sus estimaciones externas.

### 5.2. Listas completas

Para $0<\theta\le1/2$ tomo todas las clases $\mathcal B_q$ con $u_{q,z}\le\theta s$, $k_q=|\mathcal B_q|$, $B$ su familia, $d=\sum_q(k_q/q)^2$, $b_B=\sum k_q/q$ y $r_B=b_B/s$. Como $a<2/5$, $\log(a/u)<1/4$. Aplicar (2) solo con el umbral **fijo** $1/2$ da $b_B=O(1)$ simultáneamente para todo $\theta$, incluso elegido después. Hay $\le n^v b_B$ clases, sus indicadoras se suman con multiplicidad entre primos y las del mismo primo son disjuntas. Entonces
$$
 C(B)=b_B^2-d+O(\rho),\qquad \mathbb E D_A D_B=s b_B+O(\rho).
$$
El término $d$ incluye todas las parejas ordenadas de residuos del mismo primo, también las de un residuo consigo mismo. La identidad (1) es puntual en los grados con el resto exacto y no requiere que haya una sola opción por primo. Sustituyendo $T$ por $B$, con $F_B=g_{A\cup B}-g_A$ y $h_B=\mathbb E U_AU_B$, da
$$
 \|F_B-r_Bg_A\|_2^2+w_B+r_B^2w_A+h_B+d
     =2(1+r_B)M_B+O(\rho),\qquad M_B=\mathbb E U_AD_B\le\theta s b_B.
$$
Con $b_B\ge b/2$ se controla $w_{A\cup B}=w_A+w_B+h_B$ y $d$ por $O(\theta+\rho)$, **sin usar (6)**. Para la energía se aplica (8) con $D_B$ y $Q\ll\theta+\rho+n^{-6\eta}$. El producto de raíces cuesta $O(\theta+\rho+n^{-6\eta})$. Precisamente $\mathbb E D_B|S|^2/D_A$ es la suma de (10a). El mismo $S$ se usa en todas las clases altas. El resultado trata el menú entero de la elección inferior y no altera la regla de una clase por primo del #688.

Si $M_0\to0$, con $\theta=\sqrt{M_0+\rho}$ el peso de los primos con lista vacía es a lo sumo $M_0/(\theta s)=o(1)$. Luego $b_B\ge b-o(1)$ y se cumple el requisito. El converso que sugeriría solo $b_B\ge b/2$ sería injustificado. Muchas opciones en ciertos primos pueden compensar listas vacías en otros.

### 5.3. Familia de signos y orden de las elecciones en (14)

Sea $R_1=\min T$. Eventualmente es un primo impar mayor que todos los de $A$. Al recorrer los $R_1^8\le n^{8v}<n^4$ polinomios de grado $\le7$ con sus multiplicidades, cualquier conjunto de hasta ocho evaluaciones distintas es uniforme e independiente, por rango de Vandermonde. El signo tiene probabilidades $1/R_1$ en cero y $(R_1-1)/(2R_1)$ en cada extremo $\pm1$. Las coordenadas se indexan por los primos de $A$, incluso si sus representantes elegidos coinciden entre sí. Para
$$
 S_\sigma=\sum_A \sigma_p X_p\left(\frac{j_p}{p}\right),\quad
 V_\sigma=|S_\sigma|^2/D_A,\quad Z_\sigma=|S_\sigma|
$$
se cumple $0\le V_\sigma\le Z_\sigma$. Cada sumando de $S_\sigma$ es periódico módulo $p^2$ con media cero en ese período. La familia está fijada sin observar las clases.

La cota superior de (14) usa **una** realización alta minimizante para $U_A$, que existe para cada $\mathcal A$. Evaluar $V_\sigma,Z_\sigma$ en ella y usar (8)–(9) basta, ya que el mínimo propio de cada señal no puede ser mayor. Los signos son coeficientes admitidos en (5) con $D=0$, carácter de orden dos eventualmente admisible y origen cero.

Para la cota inferior pongo $Y_z=q\mathbb E X_{q,z}V_\sigma$ con $q$ fijo. La esperanza del cuadrado de la señal en cada posición conserva solo la diagonal y cada término no nulo pesa $1-1/R_1$. Al dividir por el grado, el déficit frente a $U_A$ está acotado por $U_A/R_1$ más el número de aciertos con índice nulo módulo $p$. Por $p^2q>n$,
$$
 0\le u_{q,z}-\mathbb E_\sigma Y_z
 \le (1+q/n)/R_1 + q|A|/n
 \ll n^{-a}+n^{a+v-1}.
$$
Para comprobar la fluctuación, empiezo con signos totalmente independientes de las mismas marginales. Cambiar uno solo altera el cuadrado en a lo sumo $4D_A X_p$, por $|S_\sigma|\le D_A$ y cambio de señal $\le2X_p$. El coste en $Y_z$ es $\le4(1/p+q/n)\le8/p$ eventualmente. La suma $J$ de sus cuadrados es $\le64s n^{-u}$.

En la martingala de revelación, cada incremento tiene esperanza condicional cero y recorre un intervalo de longitud a lo sumo su coste $c_p$, por independencia del futuro. El logaritmo del momento exponencial condicionado tiene segunda derivada igual a la varianza bajo inclinación exponencial. Comparar con el punto medio del intervalo da $\le c_p^2/4$. Al integrar dos veces e iterar, el momento centrado queda acotado por $\exp(t^2J/8)$ para todo parámetro real $t$. Si $J>0$, la cola bilateral a distancia $x$ es $\le2\exp(-2x^2/J)$, y su integral contra $4x^3$ da cuarto momento a lo sumo $J^2$. Con $J=0$ es inmediato. El centrado depende solo de segundos momentos. La cuarta potencia centrada es un polinomio de grado a lo sumo ocho en los signos. Por ello la estimación del cuarto momento se transfiere exactamente a la familia de polinomios. No hace falta transferir una cola exponencial.

Resulta
$$
 \mathbb E_\sigma\max_{z\bmod q}|Y_z-\mathbb E_\sigma Y_z|
 \le(qJ^2)^{1/4}\ll n^{-(2u-v)/4}.
$$
Se usa $\min Y_z\ge\min \mathbb E_\sigma Y_z-\max|Y_z-\mathbb E_\sigma Y_z|$ y se suma en $q$ con peso $1/q$. Los tres errores de $\epsilon_n$ tienden a cero. Esto da el lado inferior para $V_\sigma$ y por dominación para $Z_\sigma$. Para cada uno de los cuatro criterios, su mínimo en $\mathcal A$ queda por debajo de la cota superior evaluada en una elección que realiza $M_*$ y por encima de $M_*-O(\epsilon_n)$. Equivale por tanto la positividad de los límites inferiores. Esta comparación mantiene todas las entradas $\mathcal A$ y no promete comprimirlas como las palabras de [B-190](../../packets/recuperacion/alcance.md). Tampoco selecciona un solo vector que funcione para todos los perfiles.

## 6. Pruebas adversarias del informe

El complemento de cualquier unión alta tiene tamaño al menos $(1-b-o(1))n$. Cabe un conjunto de $\lfloor sn\rfloor$ puntos de coste cero, porque $s+b\to\log(v/u)<1$. En cambio si las clases de $A$ pasan por $y\in I$, el entero $x-y\ne0$ tiene a lo sumo dos divisores primos de $A$ por $3u>1$. El punto $y$ cuesta a lo sumo $|A||T|/n=o(1)$ en el producto de grados. Así $sb\le2M+o(1)$ para cualquier $T$. En el plano finito las rectas de direcciones distintas por cero dan las masas prescritas pero $M=\lfloor c_Tq\rfloor/q^2$. El producto de los tamaños de las particiones alcanza el tamaño del plano. El margen aritmético bajo la raíz ha desaparecido.

### 6.1. Verificación del modelo con ternas únicas

Reconstruí el modelo del [campo finito](../../../concentracion/ronda8/campoTernas.md) y el cambio sobre [B-152 §6](../../packets/estructura_filas/informe.md). Hay $N=q^{19}$ sitios y $P=q^7$. La ecuación $U+tV+t^2W'=z_t$ fija $V_6$ por $U_6=0$ y el resto de $U$ al elegir cinco coordenadas de $V$, las seis de $W'$ y $Z$. La ecuación de $Y$ cierra la fila de $L=q^{12}$ sitios. Para $r\ne t$,
$$
 V=(z_r-z_t)/(r-t)-(r+t)W',\qquad
 U=z_t-t(z_r-z_t)/(r-t)+trW'.
$$
El coeficiente $tr\ne0$ fija $W'_6$. Con $Y,Z$ determinados quedan $q^5$ encuentros. Tres parámetros distintos fijan el polinomio cuadrático y dejan a lo sumo uno. Las etiquetas distintas con igual parámetro son inicialmente disjuntas.

Por alternancia de $J$, las dos diferencias $Y-U^\mathsf t JW'$ y $Z-V^\mathsf t JW'$ dan una ecuación lineal en $t$. Ambas cero definen $\mathcal C$ de tamaño $q^{17}$ y grado $q-1$. Exactamente una cero da $2(q-1)q^{17}$ huecos. En los demás sitios el grado es uno. Cada fila toca $\mathcal C$ en $q^{11}$ sitios al fijar $Z$. Las reparaciones requieren $(q-1)\binom{q^6}{2}q^5<N/(2q)$ huecos distintos y quitar $(q^6-1)q^5<L-q^{11}$ sitios exclusivos por fila. Conservan tamaños, recuento exacto por pareja y unicidad de ternas. La pérdida es $O(1/q)$ en proporción. Al elegir grupos enteros disjuntos de parámetros para $A,T$, todos los cruces mixtos están en $\mathcal C$, con grados $k_A,k_T$ y $M=k_T/q^2$ para $q$ grande. En masa de cruces $\mathcal C$ pesa $sb=k_Ak_T/q^2$.

Los signos comunes $Y_x$ pueden fijarse con media de módulo $\le1/q$ en cada par mixto. La probabilidad de fracaso para signos independientes es $\le2\exp(-q^3/2)$ por pareja de $q^5$ sitios y hay $O(q^{14})$ parejas. La estimación de masas de §2 da un primo auxiliar $P<\ell\le P^{1.01}$ eventualmente. Cada signo de Legendre tiene $L/2+O(L/\ell+\ell)>q^{11}$ índices disponibles. Numerar los sitios centrales de cada fila baja por inyecciones compatibles con sus signos da $|S|=D_A$ en $\mathcal C$. La energía de (9) es allí $sb$, y la prueba con la marca $Y_x$ en (10) alcanza esa masa. La pequeña media de cada pareja sin recortar no evita este fenómeno.

### 6.2. Arcos frente a signos en el modelo

La transformada aditiva normalizada de Legendre en $\mathbb F_\ell$ se anula en cero. Sus otros módulos son iguales al multiplicar la variable por unidades y Parseval los fija en $\ell^{-1/2}$. La suma de módulos es $(\ell-1)/\sqrt\ell$, que no se puede tratar como constante. Para cualquier frecuencia real $\alpha$, ordenar las frecuencias trasladadas por distancia a cero da
$$
 \left|\sum_{j=0}^{L-1}\left(\frac j\ell\right)e(\alpha j)\right|
 \ll L/\sqrt\ell +\sqrt\ell\log(2\ell)
$$
por una suma geométrica de coste $\le L$ en la más próxima y suma armónica en las restantes. Un arco discreto de período $m=P$ o $\ell$ tiene norma $\ell^1$ de Fourier $O(\log(2m))$ por la misma suma geométrica. Multiplicar el índice por un entero puede agrupar coeficientes, sin aumentar la suma de sus módulos. Dividir por $L$, retirar los $O(1+L/\ell)$ ceros y usar los tamaños de cada signo da error $o(1)$ uniforme entre la media por signo y la media de fila $\beta_i$.

Condicionados los signos, se revelan las inyecciones de cada grupo y fila. Para una familia de arcos y signos auxiliares $\delta_x=\pm1$ fijos, permutar dos índices acopla dos continuaciones y cambia a lo sumo dos sumandos de módulo de variación uno. La longitud del rango de la diferencia condicional es a lo sumo dos. Con $K=k_A|\mathcal C|$ revelaciones la cola a distancia $q^{-1/4}K$ es $\le2\exp(-q^{-1/2}K/2)$. El exponente tiene orden $q^{17.5}$, suficiente frente a $2^{q^{17}}$ signos y a $\exp(O(q^7\log q))$ familias de arcos, pues cada fila permite un número polinómico de opciones discretas. El sesgo de la media es $o(K)$ uniforme. Maximizar en los signos auxiliares e introducir $k_T/N$ da la estimación absoluta con las $\beta_i$.

Para cambiar a la media común $\bar\psi$, las longitudes iguales dan $\sum_i(\beta_i-\bar\psi)=0$. Los términos cruzados del cuadrado sobre $\{D_A\ge2\}$ suman $-P^{-2}\sum_i(\beta_i-\bar\psi)^2$ por los recuentos reparados. La diagonal se paga con $2w_A$ y $\|D_T\|_2=O(1)$. Como los cruces están en $\mathcal C\subset\{D_A\ge2\}$ eventualmente, el cambio cuesta $O(\sqrt{w_A})$. Esto verifica la separación de arcos y signos para las numeraciones del modelo. No hay un entero común con la parametrización $x=b_p+p j_p$ entre filas, ni se afirma uniformidad para todas las pruebas de B-146.

## 7. Variantes del revisor, pendientes de una revisión distinta

### 7.1. Presupuesto de todos los residuos y segunda prueba de la cifra

La criba grande aditiva también da una prueba de control para **todos** los residuos. Es el principio de separación de frecuencias usado en [B-171 §2](../../packets/ofertas_fijas/informe.md) y en [B-75 (4)](../../packets/universales/informe.md). Doy el argumento con el término principal explícito porque su constante afecta a la cuarta clase.

Sean $Q_0=\max(A\cup T)$, $H=Q_0^2$, $\mu=\mathbb E U_A$ y $\Lambda$ la frecuencia cero junto con todas las $j/p$ para $p\in A\cup T$, $1\le j<p$. Están separadas en el círculo por $1/H$. Pongo
$$
 K(x)=\frac1H\sum_{d=0}^{H-1}1_{[1,n+H-1]}(x+d)\qquad(x\in\mathbb Z).
$$
Vale uno en $I$, es no negativo y su suma es $n+H-1$. Para $t$ no entero la suma exponencial ponderada por $K$ tiene módulo $\le 1/(4H\|t\|^2)$ por las dos sumas geométricas, con $\|t\|$ la distancia al entero. Fijada una frecuencia de $\Lambda$, en cada dirección la $j$-ésima siguiente a distancia $\le1/2$ dista al menos $j/H$. La suma de los módulos fuera de la diagonal es por tanto $\le (H/2)\sum_{j\ge1}j^{-2}\le H$. Expandir el cuadrado de $\sum_{\alpha\in\Lambda} z_\alpha e(\alpha x)$ con peso $K$ y usar $2|z_\alpha z_\beta|\le |z_\alpha|^2+|z_\beta|^2$ da una cota $(n+2H)\sum |z_\alpha|^2$ sobre $I$ sin normalizar.

Por dualidad en la norma euclídea,
$$
 \sum_{\alpha\in\Lambda}\left|\mathbb E U_A e(-\alpha x)\right|^2
       \le (1+2H/n)\mu.
$$
La frecuencia cero vale $\mu^2$ en esta suma. Para cada primo $p$, extiendo la definición $u_{p,z}=p\mathbb E X_{p,z}U_A$ también a $A$. La suma de las energías de las frecuencias no nulas de denominador $p$ es exactamente $p^{-1}\sum_z(u_{p,z}-\mu)^2$ por Parseval. En $p\in A$ el residuo elegido tiene $u_{p,b_p}=p\mathbb E X_p$ y la suma de las desviaciones de los demás es la opuesta. Cauchy en esos $p-1$ residuos da la desigualdad finita
$$
 \boxed{\quad
 \sum_{q\in T}\frac1q\sum_{z\bmod q}(u_{q,z}-\mu)^2
 +\sum_{p\in A}\frac{(p\mathbb E X_p-\mu)^2}{p-1}
 \le \mu(1-\mu)+2H\mu/n .\quad}                                      \tag{R1}
$$
La corrección de borde es real. Con $n=506$, $A=\{11\}$, $T=\{13,17,19\}$ y la fila de $11$ por uno, el segundo sumando agota $\mu(1-\mu)$ y el primero vale $95/128018>0$.

Como $\mu=s-w+O(n^{a-1})$ y $p\mathbb E X_p=1+O(p/n)$, el primer sumando de (R1) está acotado por
$$
 \mu(1-\mu)-s(1-\mu)^2+O(\rho)
 = V-s(s-w)^2+O(\rho),\qquad V=s^2-w-w^2,\quad w=w_A .
$$
No se sustituye $\mu$ por $s-w$ dentro de una suma de residuos sin pagar las repeticiones.

Para un contraste cuantitativo elijo pesos $d_{q,z}\in[0,1]$ sobre las cuatro primeras clases de cada $q$, cero fuera. Sean
$$
 \ell'=s+\sum d_{q,z}/q,\quad
 t'=s+\sum d_{q,z}^2/q,\quad C'=\sum d_{q,z}u_{q,z}/q .
$$
Por Cauchy, agrupando la coordenada adicional $\sqrt s(s-w)$ con las $(\mu-u_{q,z})/\sqrt q$ de (R1), y los coeficientes $\sqrt{s}$ con $d_{q,z}/\sqrt q$, resulta
$$
 (s-w)\ell'-C' \le \sqrt{t'}\sqrt{V+O(\rho)}+O(\rho).
$$
Ahora la sustitución en el término lineal cuesta $O(n^{a-1})$ porque $\ell'\le s+4b$. Si $t'=1$, se usa $\sqrt V\le s-(w+w^2)/(2s)$ por concavidad de la raíz, y $V\gg1$ permite absorber el resto. Si $2s\ell'\le1$, queda $C'\ge s(\ell'-1)-O(\rho)$.

En las bandas de §3 y para $j=0$ o $1$, doy peso uno a las primeras $j$ clases de cada primo y peso
$$
 \lambda=\sqrt{\frac{1-s-jb}{(4-j)b}}
$$
a las restantes hasta cuatro. Eventualmente $0<\lambda<1$, $t'=1$ y $2s\ell'\le 2s(s+4b)<1$. Puesto que $C'\le j M_0+(4-j)\lambda U_4$, se obtiene
$$
 U_4\ge s\left[b-\sqrt{\frac{b(1-s-jb)}{4-j}}\right]
             -\frac{j M_0}{(4-j)\lambda}-O(\rho).                      \tag{R2}
$$
La verificación por cuadrados racionales del [control](control.py) da $U_4>0{,}00032226$ eventualmente para toda $\mathcal A$ tomando $j=0$. Si $M_0\to0$, tomar $j=1$ da $U_4>0{,}00043134$ eventualmente. Son cifras adicionales del revisor. La prueba de autor con $0{,}000318$ ya quedó verificada por separado.

### 7.2. Una versión parcial de (10a) incluso para listas escasas

Retengo $a<2/5$, los umbrales de §5.2 y escribo $b'=b_B$, $r'=b'/s$, $Y'=\|F_B-r'g_A\|_2^2$. El número de clases altas es $\le n^v b'$. Esto da errores $O(n^{2v-1}(b')^2)$ en $C(B)$ después de la diagonal, y $O(n^{a+v-1}b')$ en el producto mixto. En (1), el error del producto lleva otro factor $r'$ y el de $C(A)$ lleva $(r')^2$. Por tanto
$$
 Y'+(r')^2 w_A+w_B+h_B+d\ll\theta b'+\rho (b')^2.
$$
Si $b'>0$, dividir por $r'$ y usar (7) da $Y'/r'+r'Q\ll\theta+b'(\rho+n^{-6\eta})$. En (8), $\sqrt{Y'Q}\le Y'/(2r')+r'Q/2$. Se deduce
$$
 \mathbb E D_B |S|^2/D_A\ll\theta+b'(\rho+n^{-6\eta})
$$
también para $b'=0$ por anulación. Aquí se conservan la energía y las pérdidas que contienen $B$. Queda $(r')^2w_A$ en el lado izquierdo de la estimación previa. Para recuperar $w_A$ sin ese factor sigue siendo esencial el límite inferior sobre la masa utilizado por el autor.

## 8. Fuentes, comprobaciones y relevo

Leí íntegros `AGENTS.md`, `autoresearch.md`, `docs/research/agent-procedure.md`, `docs/research/bottleneck-brief.md`, `docs/STATE.md`, la ficha, reserva y entrega B-196, el informe y programa de autor, las seis fuentes de la ficha y los demás archivos de las líneas 385–398 del informe. Incluyen las pruebas de la ronda 5 sobre afinidad, B-72, B-77, B-87, B-146, B-152, B-161, B-190 y la construcción de la ronda 8. Me sirvieron para delimitar los antecedentes, además de reconstruir los pasos empleados. Las restricciones sobre traslaciones comunes no controlan un desplazamiento libre por primo. La construcción de signos tampoco usa la recuperación de perfiles por muestreo.

La lectura del resto del catálogo, el diario, los intentos y las referencias colindantes fue selectiva. Para cotejar el método adicional de §7.1 consulté las líneas 29–83 de `celda/informe.md`, 56–85 de `ofertas_fijas/informe.md` y 1–91 de `universales/informe.md` bajo `research/packets`. No leí los artículos externos de B-146, los trabajos originales de Stepanov y Burgess ni todos los antecedentes indirectos que no se utilizan como premisas. Las cotas necesarias de distribución de primos, caracteres, concentración y criba se reconstruyen en este texto. Los nombres Stepanov y Burgess acreditan los métodos clásicos. No doy una verificación de los resultados externos mencionados por otras ramas.

En `main` local `be2f27f440424ccbf8e29bd76ff0a0dc78a699f8`, versiones **40/6/68**, se mantienen idénticos la ficha, la reserva, el relevo, las seis fuentes y la evidencia del productor. No cambié la base de trabajo. Verifiqué los SHA-256 de las entradas con los de la ficha, el relevo y el bloque de huellas del informe.

~~~text
eca890ce6a5a6b0e4583d0b276198e178ea0fb3b7e1812635ad707ca248eb180  docs/research/priority-state.json
090bb1ff0cdec7b38c34f1103d6aa16597bd9a19bd4d7e1e3ea8b604a854b5ed  docs/STATE.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
25152754e7a7128370dc3824890bf58c7b48f07282d67b994e0f503d10892f77  research/packets/choque_entre_bandas/verificar.py
d33a2738429a722bf08f1ad4665bbe397fcae491785ee63214d7ba5efce2b41b  research/packets/choque_entre_bandas/gate0_receipt.json
1a88f46f2fe5c97eca7925aaaaa3d65d51a578b88f9fa541a1b952d0ed502cab  research/packets/recuperacion/informe.md
a86884f1e38f9d647e1be0f54d5d358edfe097a5241827f178a3f9c0b837bdd0  research/packets/recuperacion/alcance.md
fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d  research/packets/medidafilas/informe.md
b1bf0147edc96deb7e53475992ea0c7ca1431d6bddadbb74727c9cd1ceb45f2c  research/packets/adversario/informe.md
e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d  research/packets/marcas_exactas/informe.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
be4882b62782c27791f047c6ab62c43908ed136bead1304bc7111da21dd91d21  research/packets/estructura_filas/alcance.md
5a008a5af449b404ea3ed229c9f3262a14369f47a0adbe55f2ddf61371adbd1b  concentracion/ronda5/afinidad.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
5fd13290165fa439ae6a74f434d5e0b3fffd5875302cf3f0b8528dbc4d61e7c8  research/packets/ritmo/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
eccf626dfb4c42961a0d86298c485ba411281a36caee80f9b8f58c70bcca0e7e  research/packets/recuperacion/verificar.py
3e81589ae685badca4e0e2bb90b257feb3e5159c94a6ec2dd353327e318a5109  research/packets/estructura_filas/verificar.py
fd64ac59745224ce4933bf19c892d485482f90b14ab300244dc242b8d03acda8  research/packets/celda/informe.md
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9  research/packets/universales/informe.md
c26bd3356351aa2c416bda662f619ae87ea91cb7c5e6e30a34f8342d94ae8d31  research/reviews/choque/control.py
~~~

### 8.1. Ejecuciones

Usé Python 3.12.14 desde la raíz de la copia. Para cada uno de los tres `verificar.py` anteriores y el [control independiente](control.py) ejecuté los siguientes modos, con `f` igual a su ruta.

~~~sh
python3 -B "$f"
python3 -O -B "$f"
python3 -B "$f" --self-test
python3 -O -B "$f" --self-test
~~~

Los cuatro programas terminaron con códigos 0 y 0 en los modos normales y 10 y 10 en los modos de fallo. B-190 dio 1001 perfiles y detectó el cambio del denominador de la derivada. B-152 dio 3465 perfiles y detectó el levantamiento de paridad incorrecto. En B-196 se reprodujeron los 173 bytes de salida del recibo, SHA-256 `04006afd691268eedcde0d5064e01fc8d9b466f99e99a73f661028936e769b52`. Los resultados del programa del productor fueron

~~~text
CONTROL_OK perfiles=1156 centro=234/4001 marcadas=3419 listas_múltiples=424 cambios=7356 auxiliares=5 intervalos=728 signos=81 brecha=224696/3699489 plano=289 márgenes=10
VIOLATION: factores del cambio de variable 7 11 x 77 original -1 producto 1
~~~

El control independiente dio

~~~text
CONTROL_OK listas {0: 1235, 1: 1140, 2: 56} márgenes 404 grados 660 perfiles 24 exceso 95/128018 derivadas 8736 momentos [(81, 21, 18), (1024, 1004, 10)] índices (68, 68, 72) signos 243 brechas 272661623/124640259200 655356525603/196931609536000 modelo (3125, 4950, 12500)
VIOLATION: diagonal de (10a) 372 19 [3, 17] 0 2/361
~~~

* En $n=372$ y exponentes $(0{,}380,0{,}480,0{,}499)$ se agotan las $11\cdot13\cdot17=2431$ asignaciones de $A$. Hay 56 con dos opciones para $q=19$ al umbral $1/2$. La primera tiene representantes $(9,12,4)$ y los residuos $3,17$ tocan la unión en $\{155,174\}$ y $\{55,207\}$ respectivamente. Dos clases disjuntas dan $C(B)=0$. La mutación resta $k_q/q^2$ en vez de $(k_q/q)^2$, prediciendo erróneamente $2/361$. El caso sirve para la diagonal y las covarianzas, con $a>2/5$ y razón pequeña. Las bandas principales se calculan con potencias enteras en $n=16000,64000$, también con centros en ambos extremos.
* Para Stepanov se verifican dimensiones con $p=998244353$, $k=16$, órdenes $2,4,7$ y grados máximos. Por separado se comparan 8736 evaluaciones de derivadas en $\mathbb F_{41}$, mediante Leibniz en la base trasladada y mediante la expansión monomial completa. La raíz doble da la colisión del §4.1.
* Los dos momentos usan caracteres locales de órdenes dos y cuatro, con pesos complejos representados exactamente por pares enteros. Las ternas de salida cuentan tuplas totales, sin valor único y que exigen conjugar, respectivamente. Las traslaciones de $113,137$ en $n=350000$ usan dos caracteres de orden cuatro. Quitar la conjugación de la constante altera los 68 productos. Aparecen 72 comprobaciones de parejas de multiplicadores con múltiplo no nulo al trasladar los intervalos.
* Con cinco coordenadas en $n=64000$ se recorren los $3^5$ vectores ponderados por sus multiplicidades. Las brechas son $\min_z\mathbb E_\sigma Y_z-\mathbb E_\sigma\min_z Y_z>0$ en el primer y último primo alto. Además se verifica el rango en cada ocho de nueve nodos. Que se anulen ocho evaluaciones obliga a que se anule la novena, de modo que no se debe transferir independencia de orden nueve.
* El ensayo de incidencia usa dimensión dos sobre $\mathbb F_5$, con $N=5^7$, $P=5^3$, auxiliar $\ell=127$, dos parámetros en cada grupo y 3125 puntos centrales. El signo se fija por la primera coordenada libre de $W'$, con suma de módulo uno en cada par mixto de cinco sitios. Se comprueban 4950 parejas tras la reparación y 12500 ternas. No se simula la concentración simultánea de los arcos en la dimensión seis de la prueba.

También ejecuté

~~~sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/choque_entre_bandas --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/choque/control.py
git diff --check
git diff --no-index --check /dev/null research/reviews/choque/control.py
git diff --no-index --check /dev/null research/reviews/choque/informe.md
python3 -B tools/check_public.py
~~~

Las dos inspecciones estáticas pasaron sin errores ni avisos. `git diff --check` terminó sin incidencias. Para cubrir también los archivos nuevos, las dos comparaciones directas terminaron con el código 1 propio de archivos distintos y sin diagnósticos de espacios. El control local dio «1876 archivos, 356 módulos, 181 lemas y objetivos, 56 investigaciones y 5 reservas. Control local OK.». No ejecuté Lean, la auditoría global ni operaciones de integración.

### 8.2. Primer obstáculo y siguiente ensayo

La primera opción de cada primo cuesta como máximo el promedio, y puede consumir solo una masa $b$ del presupuesto cuando $s+b<1$. Ninguna de las cotas obtenidas la obliga a tocar la unión en proporción positiva. Para la vía final del autor, fijadas las listas y $D_B$, conviene formar la matriz de entradas
$$
 K_{p,h}=\mathbb E\frac{D_B}{D_A}\,X_p X_h
 \left(\frac{j_p}{p}\right)\left(\frac{j_h}{h}\right)
$$
con valor cero en grado bajo nulo. Su traza está acotada por $M_B\le\theta s b_B$. La media con signos independientes solo recupera esa traza. La prueba que decidiría el ensayo de §7 del autor sería forzar un término fuera de la diagonal positivo de orden constante en alguna forma $\sigma^\mathsf t K\sigma$, con **un mismo** vector para todos los puntos y primos altos, cuando $\theta\downarrow0$ y el peso de los primos sin opción tiende a cero. Esto contradice (10a) si se logra uniformemente en tal régimen. Los cálculos y la revisión no establecen esa cota.
