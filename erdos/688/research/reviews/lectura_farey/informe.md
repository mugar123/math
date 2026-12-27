# B-259 · Revisión de las ventanas y las etiquetas de los cruces

Codex, revisión independiente `lectura_farey`, 27 de diciembre de 2026 UTC. Base de reserva `03e256c715aa6c933da9d0137fe8d6a491c4e968`, copia `95beec41a166dab31e5bbf399a4e071b6899b922`, versiones 85/13/151. La diferencia inicial solo registra reservas. Sin remoto. Clave de alcance `4a0459382f067cfd1d328b865d93167e3a6efd56de8c791ff1f2775575b7f0c0`.

**Planteamiento.** La afirmación que intento refutar es la indistinguibilidad de las dos leyes de (4) con una marca común, incluso si las clases y los cortes se escogen en el orden más desfavorable. El primer ensayo busca una traslación real con muchos armónicos próximos y dos aproximaciones reducidas distintas en escalas excepcionales. El segundo comprueba la cancelación de las frecuencias centrales, los bordes de las ventanas y los pesos de las etiquetas. Cierro la revisión al reconstruir la cadena completa y el control o al localizar la primera implicación falsa y delimitar qué se conserva.

**Dictamen favorable con una corrección en el §5.** Revisé íntegramente el [informe de `espectro_farey`](../../packets/espectro_farey/informe.md) y su [programa](../../packets/espectro_farey/verificar.py). Los números (1)–(4) son los del autor. La corrección afecta a la masa antes de tomar el límite. La indistinguibilidad en variación total y la implicación condicional para Erdős 688 se conservan. Falta demostrar la ventaja fija que excluiría la pérdida sublineal.

| Afirmación | Veredicto |
|---|---|
| (1) y las dos cribas | Válidas. El supremo recorre todas las traslaciones reales. En el primo ajeno se excluye su frecuencia central. |
| (2), diagonal y dual | Válidas con la banda indicada, una clase por primo y el término central conjunto. |
| (3) | Válida en el intervalo original, con las tres bandas ordenadas y la marca común. El control es uniforme en todos los cortes. |
| (4) | Válida con tasa para la banda superior y con error $o(1)$ para todos los primos si $w,\lambda\to0$. |
| Masa del §5, línea 258 | Corregir $2w-E1_H$ a $w+E1_H$. El error de la expresión anterior puede ser de orden constante. |
| Ley marcada y §6 | Válidos con esa corrección. El ejemplo de armónicos libres cambia los módulos de las réplicas. El detector con el sitio completo usa más información de la permitida. |

## 1. Dominio y corrección de la normalización

Fijo $1/3<u<v<1/2$. Escribo $\mathcal R$ para los primos de $(n^u,n^v]$, $I=[1,n]\cap\mathbb Z$, $E$ para la media uniforme en $I$ e $I_p(x)=1_{x\equiv b_p\bmod p}$ para una clase elegida en cada primo, en todo $\mathbb Z$. Para $C\subseteq\mathcal R$ pongo $D_C=\sum_{p\in C}I_p$, $s_C=\sum_{p\in C}1/p$, y omito el subíndice para la banda entera. Sean $H=\{x\in I:D(x)\ge2\}$, $g=(D-1)_+$, $w=Eg$ y $\rho=n^{2v-1}+n^{-u}$. Todos los exponentes se fijan antes del límite y las clases son arbitrarias.

El recuento en un intervalo de $h$ enteros da $h/p$ para una clase y $h/(pq)$ para dos de primos distintos, con error absoluto a lo sumo uno en ambos casos. En el segundo basta parametrizar la primera clase e invertir su paso en la segunda. Así, uniformemente en las subfamilias,
$$
 ED_C=s_C+O(\rho),\qquad ED_C D_{C'}=s_Cs_{C'}+s_{C\cap C'}+O(\rho).
$$
Los redondeos cuestan $O(n^{2v-1})$ y retirar $\sum_{p\in C\cap C'}p^{-2}$ cuesta $O(n^{-u})$ por comparación con la serie de inversos cuadrados. Las masas están acotadas y $s\to s_\infty=\log(v/u)>0$ por el argumento del §2. Por tanto $ED^2=O(1)$ y $ED(D-1)=s^2+O(\rho)$.

**La primera igualdad que falla en la prueba del autor** aparece al interpretar (4) como distancia de leyes. Para cada grado entero $d\ge0$,
$$
 1_{d\ge2}d=(d-1)_++1_{d\ge2},\qquad
 1_{d\ge2}d^2=d(d-1)+(d-1)_++1_{d\ge2}.
$$
Se deduce
$$
 \boxed{Z=E1_H D^2=s^2+w+E1_H+O(\rho).} \tag{R}
$$
Se conserva $E1_HD\le 2w$. En particular $Z$ está separado de cero aun sin hipótesis de pérdida y $Z\to s_\infty^2$ si $w\to0$.

**Contraejemplo a la identidad con resto uniforme.** Elijo $b_p=0$ para todos los primos. Ningún $x\in I$ es divisible por tres de ellos pues $3u>1$. Luego $D\le2$, $w=E1_H=(s^2+O(\rho))/2$ y $Z=4E1_H\to2s_\infty^2$. La expresión $s^2+2w-E1_H$ tiende a $3s_\infty^2/2$. Con $n=4096$ y los primos desde 17 hasta 41 inclusive el control cuenta 117 sitios múltiples. Sustituyendo $s^2$ por la cuenta exacta de parejas ordenadas, las dos fórmulas sin dividir por $n$ dan 468 y 351 respectivamente.

El ejemplo tiene $w$ separado de cero. Para delimitar también la lectura condicional, supóngase que existe alguna sucesión con $w\to0$. Pongo $t=\sqrt{w+\rho}$ y selecciono una subfamilia $C$ hasta que su masa $a$ llegue a $t$. Así $t\le a\le t+n^{-u}$. Conservo las clases exteriores a $C$, de grado $d$ y pérdida a lo sumo $w$. Elijo de nuevo las de $C$ con independencia y uniformidad. En cada sitio el nuevo grado $Y$ de $C$ cumple $\mathbb E_Y Y=a$ y $\mathbb E_Y[Y(Y-1)]\le a^2$ por independencia. Para $f(k)=(k-1)_+-2\,1_{k\ge2}$ se obtiene

* si $d=0$, $|\mathbb E_Y f(Y)|\le a^2/2$ porque $|f(k)|\le(k-1)_+\le k(k-1)/2$,
* si $d=1$, $\mathbb E_Y f(1+Y)=a-2\Pr(Y\ge1)=-a+O(a^2)$ porque $a-\Pr(Y\ge1)=\mathbb E_Y(Y-1)_+\le a^2/2$,
* en $d\ge2$, el promedio en $I$ de $1_{d\ge2}\mathbb E_Y|f(d+Y)|$ es a lo sumo $(1+a)w$.

Como $E1_{d=1}=s-a+O(w+\rho)$, existe una elección con $E f(d+Y)\le -s_\infty t/2$ para $n$ grande. Toda elección nueva cuesta a lo sumo $w+a+O(\rho)=o(1)$. Así, incluso si se limitase la fórmula a sucesiones con pérdida sublineal, la existencia de una de ellas produciría otra donde la diferencia $w_{\rm nueva}-2E1_{H_{\rm nuevo}}$ supera en módulo el orden $\rho$. No se presupone que tales sucesiones existan. La identidad (R) evita la cuestión.

## 2. Reconstrucción de la criba del §2

Uso tres estimaciones elementales. Para primos $\ell$ entre $m$ y $2m$ con $\ell>m$ se tiene $\prod\ell\le\binom{2m}m\le4^m$. Por suma diádica, $\sum_{\ell\le x}\log\ell\ll x$. Separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. Las potencias con exponente al menos dos contribuyen $O(\sqrt x\log x)$ a la suma de $\log\ell$ por potencias. En la factorización de $\lfloor x\rfloor!$, quitar los pisos cuesta pues $O(x)$ y la comparación con la integral de $\log t$ da
$$
 \sum_{\ell\le x}\frac{\log\ell}{\ell}=\log x+O(1).
$$
Se retiraron las potencias mayores en la suma ponderada usando $\sum_{m\ge2}\log(m)/(m(m-1))<\infty$. La sumación parcial contra $1/\log x$ da $\sum_{\ell\le x}1/\ell=\log\log x+c+O(1/\log x)$, pues la cola de la integral del error se acota por un múltiplo de $\int_x^\infty dt/(t\log^2t)$. En particular una banda fija de exponentes $(a,b]$ con $0<a<b\le1$ tiene masa $\log(b/a)+O_a(1/\log n)$.

Para una familia $\mathcal D$ no vacía, cerrada bajo divisores, de libres de cuadrados $\le K$, pongo
$$
 G=\sum_{m\in\mathcal D}1/\varphi(m),\quad y_m=\mu(m)/(\varphi(m)G),\quad
 \lambda_a=a\sum_{m\in\mathcal D,\ a\mid m}\mu(m/a)y_m.
$$
Aquí $\varphi,\mu$ son las funciones de Euler y de Möbius. Se tiene $\lambda_1=1$ y $|\lambda_a|\le a$ porque $\sum|y_m|=1$. Al invertir, $\sum_{a\in\mathcal D,\ r\mid a}\lambda_a/a=y_r$, pues para cada $m$ se suman todos los divisores de $m/r$. Con $[a,b]$ el mínimo común múltiplo, la identidad $\gcd(a,b)=\sum_{r\mid a,\ r\mid b}\varphi(r)$ da
$$
 \sum_{a,b\in\mathcal D}\lambda_a\lambda_b/[a,b]
 =\sum_{r\in\mathcal D}\varphi(r)y_r^2=1/G.
$$
En una progresión de $N$ términos consecutivos de paso coprimo con cada $[a,b]$ hay $N/[a,b]+O(1)$ múltiplos de ese entero, cualquiera que sea el inicio. La suma de $(\sum_{a\mid x,\ a\in\mathcal D}\lambda_a)^2$ es $N/G+O(K^4)$ por expansión y mayora la cantidad de términos sin divisor de la familia salvo 1.

**Primos en la progresión.** Si el paso es $d\ge1$, la clase es coprima con $d$ y $N\ll L$ con $L$ grande, tomo $K=\lfloor L^{1/8}\rfloor$ y los libres de cuadrados $\le K$ coprimos con $d$. La suma de $1/m$ sobre todos los libres de cuadrados hasta $K$ domina $(1-\sum_{j\ge2}j^{-2})\sum_{m\le K}1/m$ al restar los múltiplos de cuadrados. Por la factorización de cada libre de cuadrados en la parte que divide a $d$ y la coprima con $d$, esa misma suma es $\le G\prod_{\ell\mid d}(1+1/\ell)\le Gd/\varphi(d)$. Resulta la cota $O((d/\varphi(d))L/\log L)$ para los primos mayores que $K$ al absorber $O(\sqrt L)$. Aquí $L$ controla el número de términos. El intervalo de la progresión puede tener longitud de orden $dL$.

**Enteros auxiliares.** Si $d\le n$, $T=(\log n)^{64}$ y $R\ge T$, uso paso uno y la familia de divisores libres de cuadrados de $d$ hasta $K=\lfloor R^{1/8}\rfloor$. La masa completa sin truncar es $d/\varphi(d)$ por el producto de $1+1/(\ell-1)$ sobre los primos de $d$. Con los pesos normalizados cada $\ell\mid d$ entra en el divisor con probabilidad $1/\ell$. La media del logaritmo de ese divisor es
$$
 \sum_{\ell\mid d}\frac{\log\ell}{\ell}
 \le 2\log\log n+O(1)+\frac{\log d}{(\log n)^2}
$$
al separar en $(\log n)^2$. Como $\log K\ge8\log\log n-o(1)$, Markov deja al menos media masa. El mismo corte en $\log(d/\varphi(d))=\sum_{\ell\mid d}1/\ell+O(1)$ da $d/\varphi(d)\ll\log\log n$. Esto absorbe $O(\sqrt R)$ en $O(R\varphi(d)/d)$. Queda esa última cota para los $z$ coprimos con $d$ en $0<|z|\le3R$, tomando ambos signos. No se usa un teorema sobre primos en clases de módulo creciente.

## 3. Traslación real y escalas excepcionales

En $\mathbb T=\mathbb R/\mathbb Z$ escribo $\|t\|$ para la distancia a cero. Sea $0<\eta\le1/8$ y
$$
 m_q^\eta(t)=\sum_{b=1}^{q-1}1_{\|t-b/q\|\le\eta/q^2}.
$$
Para cada $p\in\mathcal R$ y cada $\xi$ real verifico
$$
 \frac1p\sum_{a=0}^{p-1}\sum_{q\ne p} m_q^\eta(\xi+a/p)
 \ll_{u,v}\eta+1/\log n. \tag{1}
$$
Todos los sumatorios de primos de este apartado se restringen a $\mathcal R$. Por monotonía basta el caso $\eta\ge1/\log n$ para $n$ grande. Pongo $\alpha=p\xi$ y $M=\eta p$. Para $q\ne p$ hay una biyección entre los aciertos y los enteros
$$
 |\alpha q-k|\le M/q,\qquad q\nmid k.
$$
En efecto $k=bp-aq+jpq$ con $j\in\mathbb Z$ único porque el arco tiene radio menor de $1/2$. En sentido inverso $k$ fija $a\bmod p$ y $b\bmod q$, con $a=0$ permitido y $b=0$ excluido, y entonces determina $j$. El cálculo incluye los extremos cerrados. No se ha supuesto racionalidad de $\xi$ ni una malla de paso $1/n$.

Para $q<p$ hay a lo sumo $1+2M/q$ candidatos por primo y su suma es $O(p/\log n+M)$ por §2. Para $q>p$ agrupo en $Q<q\le 2Q$ con $Q=2^i p\le n^v$, $i\ge0$. En cada bloque elijo enteros coprimos $c,d$ tales que
$$
 1\le d\le Q/\sqrt M,\qquad \epsilon=d\alpha-c,\qquad |\epsilon|\le 2\sqrt M/Q.
$$
En efecto, para $B=\lfloor Q/\sqrt M\rfloor$ hay dos de las $B+1$ partes fraccionarias de $j\alpha$ con $0\le j\le B$ en la misma celda de longitud $1/B$. La diferencia y la reducción por el divisor común dan las cotas, también si $\epsilon=0$.

Sea $z=dk-cq$ y $R=\max(Md/Q,|\epsilon|Q)\le2\sqrt M$. Como $q>d$ es primo, $z\ne0$ por $q\nmid k$, y $\gcd(z,d)=\gcd(cq,d)=1$. Además
$$
 |z-\epsilon q|\le Md/q\le Md/Q,\qquad |z|\le3R .
$$
Por eso se descarta todo bloque con $R<1/3$. Para $z$ fijo, la condición $cq\equiv-z\bmod d$ da una clase coprima única, sin restricción si $d=1$, y $q$ fija $k$. Si $R=Md/Q$ basta la longitud $Q=Md/R$ del bloque. En la otra rama $|\epsilon|>0$ y el intervalo impuesto por $|z-\epsilon q|\le Md/Q$ tiene longitud $2Md/R$, independientemente del signo de $\epsilon$.

En ambos casos hay a lo sumo $1+2L$ términos consecutivos de esa clase en el intervalo ampliado, con $L=M/R$. Como $\sqrt M/2\le L\le 3M$, $\log L\gg_u\log n$ y $q>p>L^{1/8}$ eventualmente. La primera criba da $O(Md/(R\varphi(d)\log n))$ primos por $z$. Si $R\ge T$, la segunda cancela el cociente $d/\varphi(d)$ al sumar y se pagan $O(M/\log n)$ por bloque. Son $O(\log n)$ bloques.

**El caso $1/3\le R<T$.** Dos bloques con esta propiedad satisfacen $d<TQ/M$, $|\epsilon|<T/Q$ y las mismas desigualdades con primas. En consecuencia
$$
 |dc'-d'c|\le d|\epsilon'|+d'|\epsilon|
 <\frac{T^2}{M}\left(\frac{Q}{Q'}+\frac{Q'}{Q}\right)
 \le 2(\log n)^{129}n^{v-2u}=o(1).
$$
El determinante entero es cero. Los denominadores son positivos y las fracciones reducidas, así que coinciden $c,d$ y también $\epsilon$. El argumento vincula todos los bloques excepcionales, aunque entre ellos haya muchos bloques sin aciertos. Con esos datos fijos, al menos uno de $Md/Q,|\epsilon|Q$ está en $[1/3,T)$. Cada expresión admite a lo sumo $1+\log_2(3T)$ escalas diádicas, y la segunda ninguna si $\epsilon=0$. El recuento trivial $O(R)$ de los $z$ cuesta en total $O(M(\log\log n)^2/\log n)=o(M)$. Esto prueba (1) tras sumar y dividir por $p$. La constante es independiente de $p,\xi,\eta$ en los rangos indicados.

**Por qué se compara el determinante.** Las cotas locales de $R$ y de Dirichlet por sí solas permiten fracciones distintas. Fuera del rango de exponentes del teorema, tomo $p=521$, $\eta=64/521$, $\alpha=1/1024$ y el umbral de ensayo $T=8$. En los bloques $Q=p$ y $Q'=64p$ hay respectivamente aciertos $(q,k)=(1021,1)$ y $(40961,40)$, ya que $q|\alpha q-k|\le64$ y $q\nmid k$. Las aproximaciones $0/1$ y $1/1024$ cumplen las dos condiciones locales y dan $R=521/1024$ y $R'=1024/521$, ambos en $[1/3,8)$. Su determinante tiene módulo uno. En este ensayo la cota superior para su módulo supera uno y la razón $40961/521$ rebasa incluso $521^{1/2}$, imposible con $v/u<3/2$ en la banda original.

## 4. Frecuencia central y norma de la suma

Uso $\widehat V(t)=\sum_{x\in\mathbb Z}V(x)e(-xt)$, $e(t)=\exp(2\pi it)$, con norma de conteo en $\mathbb Z$ y medida de probabilidad en $\mathbb T$. El cálculo de Parseval vale primero por ortogonalidad para soporte finito y después por densidad en $\ell^2$. Si $V$ está soportada en la clase $b_p$, cada traslado $t\mapsto t+a/p$ multiplica $\widehat V$ por $e(-ab_p/p)$. Por invariancia de su módulo, integrar el promedio de (1) contra $|\widehat V|^2$ da
$$
 \int |\widehat V|^2\sum_{q\ne p}m_q^\eta
 \ll(\eta+1/\log n)\|V\|_2^2.
$$

Sean $\widehat U_p$ soportadas en $\|t\|\le\eta/p^2$. La transformada de $I_pU_p$ consta de las $p$ réplicas $e(-ab_p/p)\widehat U_p(t-a/p)/p$. Son disjuntas para $p$ fijo. La réplica $a=0$ aporta $\widehat U_p/p$ y todas las demás forman $\widehat f_p$ para $f_p=(I_p-1/p)U_p$. Las centrales de **todos** los primos se separan de todas las no centrales por $2\eta n^{-2u}<n^{-v}$. Entre sí pueden coincidir. Así
$$
 \sum_x I_p(x)|U_p(x)|^2=\|U_p\|_2^2/p,\qquad
 \|f_p\|_2^2=(1/p-1/p^2)\|U_p\|_2^2 .
$$
En frecuencia $|\widehat f_p|^2\le|\widehat{I_p U_p}|^2$ punto a punto casi por doquier por la disjunción. Al expandir la norma de $\sum f_p$, usar $2|zw|\le |z|^2+|w|^2$ solo en intersecciones de soportes y aplicar la cota anterior a $I_pU_p$, se obtiene
$$
 \left|\left\|\sum_p I_p U_p\right\|_2^2
 -\left\|\sum_p U_p/p\right\|_2^2
 -\sum_p(1/p-1/p^2)\|U_p\|_2^2\right|
 \ll(\eta+1/\log n)\sum_p\|U_p\|_2^2/p. \tag{2}
$$
En la suma hilbertiana de las bandas con pesos $1/p$, el adjunto de $U\mapsto\sum_p f_p$ tiene componente $p$ igual a la proyección de $(pI_p-1)F$ en la banda central de $p$. Por (2) aplicada a la suma no central, para cada $F\in\ell^2(\mathbb Z)$ se tiene
$$
 \sum_p\frac1p\int_{\|t\|\le\eta/p^2}\big|\widehat{(pI_p-1)F}(t)\big|^2\,dt
 \le (1+O(\eta+1/\log n))\|F\|_2^2.
$$
Todo el cálculo de cuadrados se suma por coordenadas en dimensión finita.

**Controles negativos.** Incluir $b=0$ en $m_q^\eta$ daría en $\xi=0,a=0$ una contribución al promedio de al menos $(|\mathcal R|-1)/p$. Tomando $u<a<b<v$ y $p\le n^a$, la subbanda superior aporta $\gg n^b$ primos por su masa recíproca. La inferior contiene algún $p$ por la misma razón. Este cociente puede divergir.

Para esos $p$ y $q>n^b$, elijo el inverso $1\le j<p$ de $q\bmod p$ y $h=(jq-1)/p$, con $1\le h<q$. La distancia entre $j/p$ y $h/q$ es $1/(pq)<\eta/p^2$ eventualmente para $\eta=1/\log n$. Hay intersección de longitud positiva. Reteniendo solo esos dos modos y eligiendo el mismo perfil de norma uno en la intersección se obtiene norma cuadrada cuatro y diagonal dos. Esto refuta la extensión a perfiles armónicos independientes. En la parte espectral de la prueba basta que cada copia no central conserve el módulo de la réplica en la frecuencia correspondiente. Cambiar únicamente sus fases mantiene esa estimación, pues los cruces se mayoran en módulo. La identificación posterior con $I_p U_p$ en el espacio de posiciones sí usa una clase concreta.

## 5. El intervalo original y sus bordes

Sean $A,B,P$ tres subbandas fijas de exponentes de longitud positiva dentro de $(u,v]$, ordenadas de menor a mayor y disjuntas, siempre con extremo izquierdo abierto y derecho cerrado. En $p\in P$ considero una partición $\mathcal J_p$ de $I$ en $k_p\ge1$ intervalos consecutivos no vacíos y $\lambda=\max_{p\in P} k_p p^2/n\le1$. Una marca $\phi$ se fija en los sitios de $I$, con $|\phi|\le1$. La desigualdad a reconstruir es
$$
 \sum_{p\in P}\sum_{J\in\mathcal J_p}
 \left|E\,\phi 1_J D_B\left(I_p-\frac{D_A}{p s_A}\right)\right|
 \ll_{A,B,P}\sqrt w+\lambda^{1/3}+(\log n)^{-1/2}. \tag{3}
$$
He introducido $1/p$ dentro del módulo. Tomo funciones $\psi_p$ constantes de módulo a lo sumo uno en cada $J$, prolongadas por cero fuera de $I$.

**Suavizado.** Para $1/(8\log n)\le\eta\le1/8$ pongo $T_p=p^2/\eta$, $a=1/(2T_p)$ y $K_{p,\eta}(h)$ proporcional a $(\sin(\pi a h)/(\pi a h))^4$, con valor previo uno en cero y suma normalizada uno. La suma previa es comparable con $T_p$ por los términos de $|h|\le T_p/2$ y la envolvente $O((1+|h|/T_p)^{-4})$. En consecuencia
$$
 \sum_h |h|K_{p,\eta}(h)\ll T_p,\qquad
 \sum_{|h|\ge d}K_{p,\eta}(h)\ll\min(1,(T_p/d)^3)\quad(d>0).
$$
El cociente seno es el coeficiente de Fourier en $h$ de $1_{[-a/2,a/2]}/a$. Su cuarta potencia corresponde a la convolución de cuatro copias en el círculo, de soporte en $\|t\|\le2a$. Esto fija exactamente el radio $\eta/p^2$.

Para $p\in P$ pongo $U_p=K_{p,\eta}*\psi_p$ y para $\ell\in A$ pongo $U_\ell=-s_A^{-1}\sum_{p\in P}U_p/p$, con cero en las demás filas. Como $\ell<p$, la réplica central de $\ell$ admite las frecuencias de todos esos $U_p$. Las señales tienen módulo acotado y norma dos $O_{A,P}(\sqrt n)$ por la positividad de los núcleos y las masas. La suma $\sum U_p/p$ sobre la banda entera se anula exactamente. Por (2), para $Y=\sum I_pU_p$,
$$
 \sum_{\mathbb Z}|Y|^2
 \le\sum_{\mathbb Z}\sum_p I_p|U_p|^2+O(n(\eta+1/\log n)).
$$

**Coste exterior.** En $I\setminus H$ los cuadrados de los dos miembros coinciden sitio a sitio. La diagonal en $H$ cuesta $O(nw)$ porque $E1_HD\le2w$. Para $x\notin I$ los $U_p$ y los compensadores tienen módulo $O(\min(1,(T_*/{\rm dist}(x,I))^3))$ con $T_*=n^{2v}/\eta$. Hasta distancia $T_*$ hay $O(1+T_*/p)$ puntos de una clase. Entre distancias $2^j T_*$ y $2^{j+1}T_*$ el coste es $O(2^{-6j}(1+2^jT_*/p))$. Al sumar sobre $j,p$ y dividir por $n$ resulta $O(n^{v-1}+n^{2v-1}/\eta)$. El cuadrado exterior de $Y$ es no negativo y puede descartarse. Así
$$
 E1_H |Y|^2\ll w+\eta+1/\log n+n^{2v-1}/\eta .
$$
El último término es $o(1/\log n)$ con los extremos fijos. Como $B$ es disjunta de $A\cup P$, $D_BY=0$ en $I\setminus H$. Cauchy con $ED_B^2=O(1)$ da $|E\phi D_B Y|\ll \sqrt w+\sqrt\eta+(\log n)^{-1/2}$.

**Coste de las fronteras.** Para cada traslado entero $h$ el soporte de $\psi_p(x-h)-\psi_p(x)$ está entre las $k_p+1$ fronteras y sus trasladadas. En la convención semiabierta, para cada frontera $b$, se toma $[\min(b,b+h),\max(b,b+h))$. Entran $1$ y $n+1$ como fronteras. El recuento en estos intervalos, restringidos si hace falta a $I$, da para $\Delta=|\psi_p(\cdot-h)-\psi_p|$
$$
 E I_p D_B\Delta\ll\frac{k_p|h|}{np}+\frac{k_p|B|}{n},\qquad
 \frac1p E D_A D_B\Delta\ll\frac{k_p|h|}{np}+\frac{k_p|A||B|}{np}.
$$
Se permiten solapamientos, $|h|>n$ y celdas de un solo entero. Como $|A|,|B|\le p$, al promediar con $K_{p,\eta}$ ambos costes son $O(\lambda/(p\eta))$. Su suma es $O(\lambda/\eta)$ incluso pagando $1/s_A$. Tomo $\eta=\max(1/\log n,\lambda^{2/3})/8$, con $\sqrt\eta\ll\lambda^{1/3}+(\log n)^{-1/2}$ y $\lambda/\eta\le8\lambda^{1/3}$. Escoger en cada tramo la fase conjugada del sumando de (3), o cero cuando se anula, prueba (3). La marca puede cambiar en cada entero y se utiliza la misma para todas las filas.

## 6. Comparación de grados y ley de las etiquetas

Para coeficientes complejos acotados $a_p$ de media ponderada cero, $\sum a_p/p=0$, vale
$$
 E1_H\left|\sum_p a_p I_p\right|^2
 \le E1_H\sum_p|a_p|^2 I_p+O(\rho)\ll w+\rho.
$$
Los términos cruzados se anulan fuera de $H$ y, al promediar en todo $I$, dan $-\sum_p|a_p|^2/p^2+O(n^{2v-1})$. El mismo argumento funciona para vectores de norma acotada usando el producto interno. Al tomar $a_p=1_{p\in C}/s_C-1/s$ resulta $E1_H|D_C/s_C-D/s|^2\ll_C w+\rho$ cuando $s_C$ está separado de cero.

En (3) uso $1_H\phi$ y multiplico por $s/s_B$. Escribo $R_C=D_C/s_C$ y $R=D/s$. El coste de sustituir $R_B$ por $R$ junto a $I_p$ se acota por
$$
 s\sum_{p\in P}\sum_J E1_H1_J I_p |R_B-R|
 \le s E1_H D|R_B-R|\ll\sqrt{w+\rho}.
$$
El otro término cuesta a lo sumo $s s_P E1_H (R_A|R_B-R|+R|R_A-R|)\ll\sqrt{w+\rho}$. Se suman primero las celdas de cada fila y se aplica Cauchy después. El resultado es
$$
 L_P(\phi):=
 \sum_{p\in P}\sum_{J\in\mathcal J_p}
 \left|E1_H\phi 1_J D\left(I_p-\frac{D}{ps}\right)\right|
 \ll_{A,B,P}\sqrt w+\lambda^{1/3}+(\log n)^{-1/2}. \tag{4}
$$
Para $P=\mathcal R$ y $w,\lambda\to0$, retiro primero $C=(n^u,n^{u+\tau}]$ con $0<\tau<v-u$ fijo. Su coste es a lo sumo $EDD_C+(s_C/s)ED^2=O_{u,v}(\tau)+o(1)$ por §1. Dividir $C$ en dos bandas fijas aporta $A,B$ para aplicar (4) al resto. Tomo primero el límite superior en $n$, luego $\tau\downarrow0$. Esto da $L_{\mathcal R}(\phi)=o(1)$ para cualquier sucesión con $w,\lambda\to0$, sin imponer una velocidad ni uniformidad de las constantes al estrechar $A,B$.

Sea ahora $\Pr(X=x)=1_H(x)D(x)^2/(nZ)$ con $Z$ de (R). Dado $X$, la etiqueta auténtica tiene ley $I_p(X)/D(X)$ y la de referencia $1/(p s)$, independiente de $X$. Para una marca binaria $1_F$ y el intervalo $J_p(X)$ de la partición de $p$, la diferencia de probabilidades en el átomo $(1,p,J)$ es
$$
 \frac1Z E1_H 1_F1_J D\left(I_p-\frac{D}{ps}\right).
$$
Para el átomo $(0,p,J)$ se sustituye $F$ por su complemento en $I$. En particular la distancia de variación total es **exactamente**
$$
 \frac{L_{\mathcal R}(1_F)+L_{\mathcal R}(1_{I\setminus F})}{2Z}=o(1).
$$
El conjunto $F$ puede elegirse a partir de todas las clases, y la partición de cada primo puede depender de $F$. Se observa el intervalo del primo sorteado. Si la marca dependiese de ese sorteo o se revelase el sitio completo, la prueba ya no sería la misma.

## 7. Detectores, alcance y paso al problema

En el experimento que revela $X$ entero, la prueba $I_p(X)=1$ tiene probabilidad uno con la etiqueta auténtica. Para la etiqueta independiente la probabilidad es $o(1)$ uniformemente, sin hipótesis de pérdida. En efecto, pongo $m=|\mathcal R|$, $T=n^{u/2+v/4}$. En los $h$ sitios de grado al menos $T$ sea $L$ el total de incidencias y $l_p$ la cuenta por primo. Dos sitios distintos comparten a lo sumo dos primos, pues de lo contrario su diferencia sería divisible por un producto mayor que $n$. De aquí
$$
 L^2/m-L\le\sum_p l_p(l_p-1)\le2h(h-1)\le2L^2/T^2.
$$
Como $m/T^2\le n^{v/2-u}=o(1)$, se obtiene $L\le2m$ eventualmente, incluido el caso $L=0$. El peso cuadrático en esos sitios es a lo sumo $2m^2/n=o(1)$ antes de dividir por $Z$. En el resto, $\sum I_p/(ps)\le Tn^{-u}/s=o(1)$. Evaluar exactamente $I_p$ mediante una función constante en cada intervalo de una partición de todo $I$ necesita $\asymp n/p$ intervalos por primo al aislar una progresión de puntos separados. Queda abierta la posibilidad de reconocer suficiente masa en $H$ con muchos menos intervalos.

Sin marca, o marcando solo $H$, la izquierda de (3) se acota directamente por $O(\lambda)$ usando el recuento de parejas en cada $J$. Se cancelan las medias y se pagan $O(k_p(|B|+|A||B|/p)/n)$ por primo. El resultado sigue siendo válido con pérdida grande. La marca $1_H$ deja intactos ambos productos por la disjunción de las bandas.

**Qué bastaría para mejorar $1/e$.** Basta fijar una banda con $1/e<u<v<1/2$ y demostrar que en toda hipotética sucesión con $w\to0$ se podrían hallar marcas y particiones admisibles con $\lambda\to0$ cuya distancia de leyes se mantuviese positiva en una subsucesión. Por ejemplo, serviría un suceso de masa de referencia separada de cero y masa auténtica cero, con el mismo $F$ en todas las etiquetas. Esto contradice §6. También basta una ventaja fija en (3) para tres subbandas fijas. Excluir toda sucesión con $w\to0$ implica $w\ge c>0$ en cada asignación y cada $n$ suficientemente grande en la banda, pues en otro caso se elegiría una sucesión con $w<1/j$.

Para cualquier corte fijo $\exp(-1-c)<t<1/e$ están disponibles todos los primos de la banda. Las incidencias totales de $(n^t,n]$ son $(\log(1/t)+o(1))n$ por §2 y un redondeo por primo. La pérdida total domina la de la banda porque $(d-1)_+$ crece con $d$. Una cobertura exigiría al menos $(1+c)n$ incidencias, que exceden la capacidad. Toda cobertura a un corte superior podría prolongarse al corte $t$. Dejando $t\downarrow\exp(-1-c)$ se concluye condicionalmente $\limsup\varepsilon_n\le \exp(-1-c)<1/e$. Si los cortes se aproximasen a $1/e$, aun permitiendo $o(n)$ huecos, comparar primero con cada corte fijo inferior y después hacerlo tender a $1/e$ exigiría $w\to0$.

**Primer paso pendiente.** Para un $F$ común, en la fila $p$ ordenar las posiciones de $F\cap H$ que toca $p$. Tomo como huecos los intervalos máximos del complemento de esas posiciones en $I$, incluidos los extremos si quedan libres. Para un presupuesto entero $r_p$ calculo la suma de las $r_p$ mayores masas $\sum_{x\in J\cap F\cap H}D(x)^2/(nZ)$ de esos huecos, completando con ceros si faltan. Si su media con pesos $1/(ps)$ quedase separada de cero para algún $F$, con $\max_p (2r_p+1)p^2/n\to0$, los huecos elegidos y su complemento se expresarían con a lo sumo $2r_p+1$ intervalos. La masa auténtica del suceso marcado en esos huecos sería cero. La dificultad es imponer esa cota inferior simultánea en toda asignación hipotética de pérdida pequeña. Las estimaciones anteriores no la dan. Tampoco resuelven la saturación conjunta de las frecuencias de todos los productos $pq$ para una medida positiva abstracta.

## 8. Evidencia y procedencia

Las versiones y la reserva se cotejaron con la [ficha B-259](../../../docs/research/priority-state.json), su relevo de producción y las ocho huellas de antecedentes. El cotejo posterior con `main` en `e1dc265233f70e9317c6cfc86a017c51131261f8`, versiones 86/13/152, confirmó que la ficha, la reserva, el relevo, las ocho fuentes y los dos archivos revisados seguían idénticos. Las fuentes matemáticas de esta revisión son los dos archivos completos de `espectro_farey`. Reconstruí las premisas necesarias en §§1–7. De los antecedentes leí selectivamente la criba de [B-208 §3.3](../../packets/una_opcion/informe.md), el equilibrio de [B-196 §1](../../packets/choque_entre_bandas/informe.md), las máscaras de [B-227](../../packets/energia_espectral/informe.md) y el argumento de [B-237](../../packets/flujo_real/alcance.md), entre otros. Los armónicos de [B-70](../../packets/armonicosp/informe.md) y la unicidad de ternas del [modelo finito](../../../concentracion/ronda8/campoTernas.md) ilustran por qué el problema de los productos no se reduce a la separación de frecuencias. Ninguna conclusión sobre el modelo finito se usa como premisa aquí. En B-227 se particiona el índice de fila módulo $p$, en B-237 se permiten pruebas tras observar la llegada y en B-259 se particiona el intervalo original según el primo.

| Fuente o control | SHA-256 |
|---|---|
| `espectro_farey/informe.md` | `488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2` |
| `espectro_farey/verificar.py` | `9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db` |
| `espectro_farey/gate0_receipt.json` | `08b22528a0b30da3be24062e585c1a61068dd974659d5de263a73a23bcf49603` |
| [Control de esta revisión](control.py) | `f8e6770a768aea269156bdc1d593430b34445c2ca3e527777d0ca3a6f8c328e4` |

El programa del autor reproduce la salida del recibo en la ejecución ordinaria. Por separado, la prueba negativa detecta los intervalos indebidos al añadir el numerador cero. En los ensayos de marcas los tres umbrales 0, 1 y 2 dejan intactos los productos de dos colores. Ese control comprueba la dualidad de (3) en esos casos y algunas particiones fuera de presupuesto. La masa de (R) y la ley binaria exigían otro ensayo.

El control propio compara las probabilidades átomo a átomo con las discrepancias enteras para 48 experimentos. Su mutante conserva dos leyes de masa uno y sustituye $1/(ps)$ por el reparto uniforme entre primos. Detecta la diferencia en la etiqueta $(1,17,2)$, con $17/273$ frente a $-1108248461/107906687889$. También obtiene los pesos de criba resolviendo por eliminación la matriz $(1/[a,b])$, verifica 144 progresiones con 1.152 cuentas de redondeo, 1.197 traslaciones con 93 aciertos irracionales en $\mathbb Q(\sqrt2)$, 12 ensayos de agrupamiento y 584 reconstrucciones por $z$. En el agrupamiento se emplean parámetros finitos que satisfacen la desigualdad estricta del determinante. El umbral $T=8$ de ese ensayo se fija para probar el argumento del determinante. En los perfiles rectangulares de $p=3,q=29$ la intersección no central mide $1/1682$ si ambos parámetros son $1/8$, y $1/26912$ si se reduce solo el de 29 a $1/128$. Usar indebidamente el parámetro $1/128$ para ambos daría cero. Se distinguen también los dos signos del término cruzado. Se comprueban además 352 cotas de borde para desplazamientos de ambos signos. El promedio de la perturbación se contrasta en las 323 elecciones para dos primos, con seis grados iniciales. Para el anexo se ensayan 6.000 casos de la ordenación de productos y 168 cotas de borde con un núcleo finito que solo reproduce las condiciones de momento y positividad. Son pruebas finitas de identidades y convenciones. Las estimaciones asintóticas requieren los argumentos escritos.

Comandos desde la raíz de la copia con Python 3.12.14 y biblioteca estándar.

```sh
a=research/packets/espectro_farey
r=research/reviews/lectura_farey
for f in "$a/verificar.py" "$r/control.py"; do
  python3 "$f"
  python3 "$f" --self-test
  python3 -O "$f"
  python3 -O "$f" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir "$a" --strict-warnings
python3 tools/verification/packet_gate.py check --packet-dir "$r" --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
```

Ambos programas dieron 0, 10, 0 y 10. Las salidas normales empiezan por `CONTROL_OK` y las negativas por `VIOLATION:`. Las dos ejecuciones optimizadas reprodujeron byte por byte sus salidas y las ocho dejaron vacía la salida de errores. Las huellas de la salida estándar de `control.py` fueron `44ff5a06689621a1b1211f4241bfcd8647c56361e3980276b16a00c90606278b` en modo ordinario y `c0f06b781455552a2b69ae553f65d00612ab8341474cdf8f1b0f6f50e337acab` con la mutación. También se reprodujo el caso propio con la función `run` de `scripts/test_reviews.py` en ambos modos de prueba.

Los dos controles de estructura pasaron sin advertencias. El del autor cotejó el recibo y el propio se ejecutó sin generar uno. `git diff --check` pasó y se contrastó también cada fichero nuevo con `git diff --check --no-index /dev/null RUTA`, sin diagnósticos. El control público de la copia dio 2.457 archivos, 482 módulos, 257 lemas y objetivos, 120 investigaciones y 8 reservas. Sin cambios ni ejecución de Lean, sin modificar las fuentes en revisión ni el catálogo.

---

## Anexo del revisor · Una cota para la banda completa con presupuesto medio

**Desarrollo nuevo del revisor, separado del dictamen y pendiente de una segunda lectura independiente.** Mantengo $1/3<u<v<1/2$. Escribo
$$
 \gamma=n^{2v-1},\qquad \delta_p=\min(1,k_p p^2/n),\qquad
 \Lambda=\sum_{p\in\mathcal R}\frac{\delta_p}{p},\qquad
 \mathcal E=\gamma+\Lambda\log^2(2/\Lambda).
$$
Una fila sin prueba puede llevar $k_p=0$ y máscara cero. Las expresiones con $\Lambda=0$ se toman por continuidad. Se permite incluso $k_p p^2>n$ en algunas filas. Para $n$ grande, $\Lambda\le s<1$, $n^{-u}=o(\gamma)$ y $w\le ED(D-1)/2<1/2$. Probaré los siguientes refinamientos.

1. En (1) y (2) se puede reemplazar $1/\log n$ por $\gamma$.
2. En (3), calculando $\Lambda$ sobre $P$, el error es $O_{A,B,P}(\sqrt{w+\mathcal E})$.
3. En (4) para **toda** $\mathcal R$, con $z=w+\gamma$, se obtiene
$$
 L_{\mathcal R}(\phi)\ll_{u,v}
 \sqrt{z\log(2/z)}+\sqrt{\Lambda}\log(2/\Lambda). \tag{A}
$$
La ventaja es una tasa para todas las etiquetas sin elegir una franja fija que se retira al final. Para obtenerla se controla primero el cuadrado de la desviación de las máscaras sobre $H$.

### A.1. Criba también para los primos menores

En la prueba de (1) aumento $\eta$ si hace falta hasta $\gamma$. Ahora tomo $Q=2^i n^u\le n^v$, $i\ge0$, y aplico la criba del §3 a todos los bloques, con $q=p$ siempre omitido. En efecto
$$
 n^{u+2v-1}\le M=\eta p\le n^v/8,\qquad
 Q/\sqrt M\gg n^{u-v/2},\qquad
 q>n^u>(3M)^{1/8}
$$
eventualmente. Los dos exponentes $u+2v-1$ y $u-v/2$ son positivos. Así $d<q$, $L\ge\sqrt M/2$ es al menos una potencia fija de $n$ salvo una constante y todos los primos que se cuentan superan el límite de criba $L^{1/8}$ en las escalas no vacías. Si se omite $p$ basta cribar la progresión entera para la cota superior. La comparación de aproximaciones usa ahora
$$
 |dc'-d'c|\le 2(\log n)^{128}n^{1-v-2u}=o(1).
$$
Por tanto el total antes de dividir por $p$ es $O(M)$, también en las escalas por debajo de $p$. El resto de §4 demuestra el refuerzo de (2).

### A.2. Una combinación de máscaras con media cero

Sea $(a_{\ell p})_{\ell,p\in\mathcal R}$ una matriz compleja, con $a_{\ell p}=0$ si $\ell>p$, y supongamos, para una constante $C$ fija,
$$
 \sum_p|a_{\ell p}|\le C,\qquad
 \sum_\ell\frac{|a_{\ell p}|}{\ell}\le\frac Cp,\qquad
 \sum_\ell\frac{a_{\ell p}}{\ell}=0. \tag{B}
$$
Para máscaras $\psi_p$ de módulo a lo sumo uno, constantes en $k_p$ intervalos de $I$ y nulas fuera, afirmo que
$$
 E1_H\left|\sum_\ell I_\ell\sum_p a_{\ell p}\psi_p\right|^2
 \ll_{u,v,C} w+\mathcal E. \tag{C}
$$
El límite sobre las sumas de filas da una cota puntual $CD$ para la expresión dentro del módulo. Si $\max(\Lambda,\gamma)>1/8$ basta por tanto $ED^2=O(1)$. Supongo en lo que sigue que ese máximo es $\le1/8$.

**Separación de escalas.** Aliso cada $\psi_p$ a radio fijo con $V_p=K_{p,1/8}*\psi_p$ y pongo $U_\ell=\sum_p a_{\ell p}V_p$. Por (B), $\sum U_\ell/\ell=0$ y $U_\ell$ tiene la banda de $\ell$. Para $0<\beta\le1/8$, la cola de $V_p$ verifica
$$
 \int_{\|t\|>\beta/p^2}|\widehat V_p(t)|^2\,dt
 \le\|\psi_p-K_{p,\beta}*\psi_p\|_2^2
 \ll n\min(1,\delta_p/\beta).
$$
La primera desigualdad usa $|\widehat K_{p,1/8}|\le1$ y el soporte de $\widehat K_{p,\beta}$. La segunda se obtiene por convexidad, pues el coste cuadrático en $\mathbb Z$ de trasladar la máscara por $h$ es $O(\min(n,k_p|h|))$ por §5, y el primer momento del núcleo es $O(p^2/\beta)$. Las propiedades del núcleo de §5 valen para todo $0<\beta\le1/8$.

Tomo $\beta_j=2^{-j}/8$ hasta el último $J$ con $\beta_J\ge\max(\Lambda,\gamma)$. Parto $\widehat V_p$ según $\beta_{j+1}<p^2\|t\|\le\beta_j$ para $j<J$ y $p^2\|t\|\le\beta_J$ en el último tramo. Llamo $V_{p,j}$ a las componentes, $U_{\ell,j}=\sum_p a_{\ell p}V_{p,j}$ y $A_j=\sum_\ell\|U_{\ell,j}\|_2^2/\ell$. Como $\ell\le p$ en cada contribución, $\widehat U_{\ell,j}$ está en $\|t\|\le\beta_j/\ell^2$. Cauchy ponderada con las dos primeras condiciones de (B) da
$$
 A_j\le C^2\sum_p\|V_{p,j}\|_2^2/p
 \ll_C
 \begin{cases}
 n\Lambda/\beta_j & (j<J),\\
 n & (j=J).
 \end{cases}
$$
En el último caso se usa $\|V_p\|_2^2\le n$.

Para $f_{\ell,j}=(I_\ell-1/\ell)U_{\ell,j}$ aplico Cauchy al producto de las transformadas, sumando sobre $\ell\ne r$ e integrando en sus intersecciones. La primera suma de cuadrados cumple
$$
 \sum_\ell\int|\widehat f_{\ell,j}|^2\sum_{r\ne\ell}m_r^{\beta_k}
 \ll (\beta_k+\gamma)A_j
$$
por A.1 aplicado a $I_\ell U_{\ell,j}$ y por la disjunción de sus réplicas. Aquí el radio de los arcos ajenos es el de la otra componente. Intercambiando los índices en la segunda suma de cuadrados resulta
$$
 \sum_{\ell\ne r}|\langle f_{\ell,j},f_{r,k}\rangle|
 \ll\sqrt{(\beta_k+\gamma)A_j\,(\beta_j+\gamma)A_k}.
$$
Por tanto todo el coste de los productos entre primos distintos es
$$
 \ll\left(\sum_{j=0}^J\sqrt{(\beta_j+\gamma)A_j}\right)^2
 \ll n\mathcal E.
$$
Cada tramo salvo el último aporta $O(\sqrt{n\Lambda})$ antes de elevar al cuadrado y hay $O(\log(2/\Lambda))$ tramos si $\Lambda>0$. El último aporta $O(\sqrt{n(\Lambda+\gamma)})$. Para $\Lambda=0$ todas las máscaras son cero.

En la diagonal se reúne $U_\ell$ completo antes de usar §4, sin exigir ortogonalidad entre sus componentes. La media central es cero y la diagonal está acotada por $\sum_{\mathbb Z}\sum_\ell I_\ell|U_\ell|^2$. La retirada de $I\setminus H$ y de los bordes de §5 vale con $T_*=8n^{2v}$ y el factor $C$ de las filas en (B). Queda $E1_H|\sum_\ell I_\ell U_\ell|^2\ll w+\mathcal E$.

**Regreso a las máscaras.** Sean $e_p=|\psi_p-V_p|\le2$, $M_p=\sum_{\ell\le p}|a_{\ell p}|I_\ell$ y $D_{\le p}=\sum_{\ell\in\mathcal R,\ \ell\le p}I_\ell$. El error puntual en el valor antes de elevar al cuadrado es a lo sumo $\sum_p M_p e_p$. En cada pareja de índices ordeno por el mayor $p$ y acoto por dos el error correspondiente al índice menor. Así
$$
 \left(\sum_p M_p e_p\right)^2
 \le 4\sum_p e_p M_p\sum_{q\le p} M_q
 \le 4C\sum_p e_p M_p D_{\le p}.
$$
Para $\ell\le p$ se cumple
$$
 E e_p I_\ell D_{\le p}\ll \delta_p/\ell .
$$
En efecto, en un intervalo de $h$ enteros la suma de $I_\ell D_{\le p}$ es $O(h(1+s)/\ell+p)$ al contar la diagonal y las intersecciones. Con $\delta_p<1$ se toman los $k_p+1$ intervalos de cambio del §5 y se promedia con el núcleo de primer momento $O(p^2)$. El coste es $O(k_p(p^2/\ell+p)/n)\ll\delta_p/\ell$. Si $\delta_p=1$ se usa directamente el intervalo entero y $p\ell\le n$. Una fila con $k_p=0$ no cuesta nada. Por la segunda condición de (B) el error total al cuadrado tiene media $O_C(\Lambda)$. Esto prueba (C).

Para (3) uso las columnas $p\in P$ con $a_{\ell p}=1_{\ell=p}-1_{\ell\in A}/(ps_A)$ y cero en las columnas restantes. Se cumplen (B) con $C=\max(2,1+s_P/s_A)$ y la restricción $\ell\le p$. Al multiplicar por $\phi D_B$ se anula la parte fuera de $H$. Cauchy y la elección de las fases de §5 dan el segundo refuerzo anunciado.

### A.3. Compensación en la banda entera

Pruebo la versión cuadrática de (A),
$$
 E1_H\left|\sum_p I_p\psi_p-\frac Ds\sum_p\frac{\psi_p}p\right|^2
 \ll_{u,v} z\log(2/z)+\Lambda\log^2(2/\Lambda),\qquad z=w+\gamma. \tag{D}
$$
La dualidad por celdas y Cauchy con $ED^2=O(1)$ dan luego (A).

Sea $t=\sqrt z$. Si $t\ge s/4$ basta acotar el módulo por $2D$ y usar $s\to s_\infty>0$. En otro caso reparto $\mathcal R$ en grupos consecutivos $G_0,\ldots,G_m$ en orden creciente de primos. Tomo los primeros prefijos cuya masa llegue a $t,2t,4t,\ldots,2^jt$ hasta el último umbral $\le s/2$, y dejo el resto como grupo final. Cada exceso en un umbral es $\le n^{-u}=o(t)$, de modo que para $\sigma_i=s_{G_i}$ se cumple
$$
 \sigma_0\asymp t,\qquad
 \max_{i\ge1}\sigma_i/\sigma_{i-1}=O(1),\qquad
 m=O(\log(2/z)).
$$
Para el cociente último se usa que el último umbral supera $s/4$ y el penúltimo grupo tiene masa al menos $s/8-o(t)$.

Escribo $D_i=D_{G_i}$, $F_i=\sum_{p\in G_i}I_p\psi_p$, $C_i=\sum_{p\in G_i}\psi_p/p$ y $h_i=D_i-\sigma_i D/s$. Para $p\in G_i$, $i\ge1$, tomo $a_{\ell p}=1_{\ell=p}-1_{\ell\in G_{i-1}}/(p\sigma_{i-1})$. Las columnas de $G_0$ son cero. El cociente acotado de masas da la primera condición de (B), y las otras dos sumas por columna valen $2/p$ y cero en las columnas activas. Todo grupo compensador precede al grupo de la máscara. El término
$$
 Y=\sum_{i=1}^{m}\left(F_i-D_{i-1} C_i/\sigma_{i-1}\right)
$$
satisface pues $E1_H|Y|^2\ll w+\mathcal E$ por (C). La descomposición que falta es exacta,
$$
 \sum_i(F_i-D C_i/s)
 =Y+(F_0-D C_0/s)+\sum_{i=1}^m h_{i-1}C_i/\sigma_{i-1}.
$$
Para el segundo sumando se tiene $E1_H|F_0-D C_0/s|^2\ll z$ porque $|F_0|\le D_0$, $|C_0|\le\sigma_0$ y
$$
 E1_H D_0^2\le ED_0(D_0-1)+E1_H D_0
 \le \sigma_0^2+O(\rho)+2w.
$$
Para el último sumando uso el argumento vectorial del §6 con coeficiente $\mathbf e_i-(\sigma_j/s)_{j=0}^m$ en cada primo de $G_i$. Su norma es a lo sumo dos, su suma ponderada es cero y la suma de los errores de redondeo se acota por $4|\mathcal R|^2/n$, independientemente de $m$. Por tanto $\sum_i E1_H|h_i|^2\ll w+\rho$. Cauchy en los $m$ sumandos, con $|C_i|\le\sigma_i\ll\sigma_{i-1}$, da $O(mz)$ para la media del cuadrado. Se obtiene (D).

La estimación permite prescindir del máximo sobre los presupuestos. Por ejemplo, admite una partición en sitios individuales para primos de masa recíproca $o(1)$ si el resto satisface el presupuesto original. Además se puede revelar, junto a la marca binaria, la celda de $X$ en una partición común en $b_n=n^{1-2v+o(1)}$ intervalos. Basta refinar la partición de cada $p$ con esa partición común. El incremento de $\Lambda$ es a lo sumo $\sum_p\min(1,b_n p^2/n)/p=o(1)$. En efecto, para cada $0<\epsilon<v-u$ fijo la parte $p\le n^{v-\epsilon}$ cuesta $O(n^{-2\epsilon+o(1)})$ y la restante tiene masa $\log(v/(v-\epsilon))+o(1)$, que se hace pequeña después del límite en $n$. Así, para $w,\Lambda\to0$ la ley sigue siendo indistinguible con ambas celdas y la marca. La tasa cuantitativa y el control del segundo momento de (D) son las aportaciones del anexo. Continúa faltando una cota positiva uniforme para el sesgo que produciría una contradicción en el problema 688.
