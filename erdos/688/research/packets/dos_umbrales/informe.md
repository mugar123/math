# B-302 · Dos llegadas simultáneas con el mismo salto y los dos grados recortados

Orquestador, producción `dos_umbrales`, lote 175 del 27 de diciembre de 2026 UTC. Base de reserva `5e3ed67cf8af65c54b60a397041a1626c407bbf9`, copia `0df48ba3420f389b6a23cece653aead23628aca6`, versiones 111/13/226.

**Pregunta.** En [(24) de B-294](../paso_primo/informe.md), ¿queda una proporción positiva del peso si se exigen dos llegadas de grado creciente y a la vez de grado a lo sumo el de partida? El paso delicado es que invertir un salto cambia la raíz de la otra rama. Pruebo la minoración eligiendo un solo sentido común entre los dos posibles. Vale para enteros y también para enteros sin divisores primos pequeños. La prueba de las marcas de §2 deja mirar a la vez la raíz y una de las llegadas.

**Límite.** La masa del producto se puede mantener aunque la probabilidad de dos éxitos tienda a cero. Construyo en §6 un modelo explícito en que todas las ramas se activan a la vez con probabilidad $1/Q^2$. Conserva la comparación con marcas, incluida la dependencia lineal respecto al paso. Es distinto de la imitación de B-294 que perdía la minoración incluso sin marcas. No tiene las progresiones de enteros. Esta distinción entre producto y probabilidad es también la prueba de falsación del encargo.

El criterio de parada es forzar una pérdida fija en una banda por encima de $1/e$ o demostrar el alcance del ensayo y aislar su primer fallo. No se ha reducido la constante del problema.

## 1. Enunciado

Fijo
$$
 u=0{,}368,\quad v=0{,}369,\quad R=n^u,\quad P=n^v,\quad
 M=\lfloor n^{1-v}/16\rfloor,\quad \ell=\log n,\quad
 \mathcal P=(R,P]\cap\mathbb P .
$$
Se elige una clase $a_p$ por primo de $\mathcal P$. Uso las notaciones
$$
 \begin{split}
 I&=[1,n]\cap\mathbb Z,\qquad
 I_p=\{x\in I:x\equiv a_p\bmod p\},\qquad S_x=\{p:x\in I_p\},\\
 D(x)&=|S_x|,\qquad d(x)=(D(x)-1)_+,\qquad
 s=\sum_{p\in\mathcal P}1/p,\quad s_p=s-1/p,\\
 w&=\frac1n\sum_I d,\qquad Z=\frac1n\sum_I Dd,\qquad
 \mu(x)=\frac{D(x)d(x)}{nZ}.
 \end{split}
$$
En particular los grados son cero fuera de $I$. Se elige $r$ uniforme en $\mathcal R=(M,2M]\cap\mathbb Z$ o bien en
$$
 \mathcal R_\rho=\{r\in\mathcal R:\ t\mid r,\ t\ \text{primo}\ \Rightarrow\
                                      t>n^\rho\}
$$
para una constante $\rho>0$ fijada en §3. La segunda ley no exige que $r$ sea primo. El número de factores primos, con multiplicidad, está acotado por $1/\rho$ para $n$ grande.

Para $\sigma\in\{-1,1\}$ pongo
$$
             y_p=x+\sigma p r .
$$
En una pareja ordenada $p\ne q$ de $S_x$ defino el éxito $E_{p,q}$ por **todas** las condiciones
$$
 \begin{split}
 &T\le d(y_p),d(y_q)\le d(x)\le n^{0{,}11},\\
 &S_x\cap S_{y_p}=\{p\},\qquad S_x\cap S_{y_q}=\{q\},\qquad
                   S_{y_p}\cap S_{y_q}=\varnothing .
 \end{split}                                                           \tag{1}
$$
La primera línea limita los dos valores a $[T,d(x)]$. La letra es uno en ambas ramas. El signo, una vez escogido, es común a todo el ensayo.

**Teorema.** Sean $0<a<\log(v/u)$ fijo y $\mathcal A\subseteq\mathcal P$ de masa $\sum_{\mathcal A}1/p\ge a$. Existen constantes $\gamma,c>0$ tales que, en cualquier sucesión con $w\to0$, para todo $n$ suficientemente grande, con $T=\gamma/w$ hay un signo común a ambas leyes para el que
$$
 \boxed{\quad
 \mathbf E_r\frac1{nZ}\sum_{x\in I}
       \sum_{\substack{p,q\in\mathcal A\cap S_x\\p\ne q}}
             d(y_p)d(y_q)1_{E_{p,q}}\ge c.
 \quad}                                                               \tag{2}
$$
Las constantes pueden depender de $a$. Las clases y $\mathcal A$ se eligen antes de fijar el signo y de sortear $r$. El signo puede depender de esas elecciones. Cuando $D(x)\ge2$, la expresión en (2) es la media en $\mu,r$ de la suma de productos dividida por $D(x)d(x)$. En particular es una cuenta de pares ponderados. No se sortea una pareja uniforme **además** de aplicar ese divisor.

**Qué impediría la pérdida pequeña.** Si se pudiese asegurar una probabilidad positiva de éxito eligiendo $x$ según $\mu$ y un solo $p$ uniforme en $S_x$ antes de conocer $r$, se obtendría una contradicción. En el sorteo entero, aun pidiendo solo $d(y_p)>0$, la probabilidad es
$$
 \frac1{nZ}\sum_p\sum_{x\in I_p}d(x)\mathbf E_r1_{d(y_p)>0}\ll w.       \tag{3}
$$
Para cada $y\in I_p$ múltiple se suma hacia atrás el grado $d$ en un tramo de $M$ índices, a lo sumo $Ms_p+|\mathcal P|$ por las progresiones módulo los compañeros. Se usa $\sum_p|\{y\in I_p:d(y)>0\}|\le2nw$ y $Z\asymp1$. La misma comparación para $\mathcal R_\rho$ se deduce de (9) más abajo con la orientación inversa y la mayorante de criba, extendiendo las progresiones si es necesario.

Por tanto, una prueba de esa probabilidad uniforme en una sucesión hipotética con $w\to0$ la excluiría. Existiría $\epsilon>0$ con $w\ge\epsilon$ uniformemente para $n$ grande en la banda. En el corte $\exp(-1-\epsilon/2)$ la suma de las longitudes de todas las clases, dividida por $n$, está acotada por $1+\epsilon/2+o(1)$. Como la pérdida solo crece al añadir clases, quedarían al menos $(\epsilon/2-o(1))n$ huecos. Por monotonía eso daría $\limsup\varepsilon_n<1/e$. La dificultad para aplicar este razonamiento a (2) se precisa en §6.

## 2. Un promedio en tres variables relacionadas

### 2.1. Estimaciones uniformes

Recordemos las cuentas necesarias para
$$
 s\to s_0=\log(v/u),\quad |\mathcal P|\ll P/\ell,\quad
 K_p:=\sum_{x\in I_p}d(x)=(n/p)s_p+O(P),\quad Z=s^2+o(1).               \tag{4}
$$
La estimación $\pi(x)\ll x/\log x$ se sigue de sumar logaritmos de primos por escalas con $\prod_{m<p\le2m}p\le\binom{2m}m\le4^m$ y separar los menores que $\sqrt x$. En la expansión de $\log(\lfloor x\rfloor!)$ por potencias primas, quitar las partes fraccionarias del primer orden cuesta $O(x)$ y lo de orden superior cuesta $O(x\sum_{j\ge2}\log j/(j(j-1)))$. Comparando con la integral de $\log t$ se obtiene $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La suma parcial da $\sum_{n^\alpha<p\le n^\beta}1/p=\log(\beta/\alpha)+O(1/\ell)$ para $0<\alpha<\beta\le1$ fijos. También da $\sum_{p\le x}1/p=\log\log x+O(1)$, y en el recuento de capacidad el error por redondeo es $\le\pi(n)/n$. Las otras dos estimaciones de (4) usan el recuento $n/(pq)+O(1)$ en cada pareja, por el resto chino.

Para cualquier representante $c$ de $p$, la función $f_p(i)=d(c+pi)$ vale en su intervalo de índices la suma de las indicadoras de una clase por cada $t\ne p$ y fuera vale cero. Si $J_p$ es la indicadora del intervalo, se tiene
$$
  \|f_p\|_2\ll P,\qquad
  \|\widehat {f_p-s_p J_p}\|_\infty\ll P\ell .                          \tag{5}
$$
Las normas de secuencias son de conteo y $\widehat f(\xi)=\sum_j f(j)e(-j\xi)$ con $e(t)=\exp(2\pi i t)$. En la suma de cuadrados, los términos diagonales dan $K_p=O(n/R)$ y hay $O(P^2)$ términos cruzados de coste a lo sumo uno porque $R^3>n$.

Para la segunda cota de (5), rehago el argumento de [B-298 (7)](../fases_por_pareja/informe.md). Para $H<t\le2H$ las frecuencias $h/t$, $1\le h<t$, son distintas y se separan por $1/(4H^2)$ al menos. Los coeficientes tienen módulo $\le1/H$. La media se ha quitado. Al sumar sobre el intervalo de índices, se permiten las dos frecuencias más próximas a $\xi$ con coste de longitud y se acotan las demás por sumas geométricas ordenadas por distancia. Se paga
$$
       \ll H^{-1}\left(n/p+\sum_{1\le i\le4\lceil H\rceil^2}H^2/i\right)
       \ll n/(pH)+H\ell .
$$
Se suma por escalas y $n/R^2<P$.

### 2.2. Dos marcas arbitrarias

Para $p\ne q$, pongo $K=n/(pq)$, $1\le c\le pq$ representante simultáneo y
$$
 x=c+pqj,\qquad i=qj+\sigma r,\qquad y=y_p=c+pi,\qquad
 z'=y_q=c+q(i+(p-q)j).
$$
Sean $A$ una función de $x$ en $I_p\cap I_q$, $B$ una función de $y$ en $I_p$, ambas de módulo a lo sumo uno, y $\nu$ una función de $r$ soportada en $\mathcal R$. Las funciones se pueden escoger por pareja, conociendo todas las clases. Escribo $\Lambda=\int_0^1|\widehat\nu|$. Para $i$ fuera de la fila usamos $B=0$. Con sumas en los índices admisibles de $x$ y todos los $r$,
$$
 \left|\sum_{j,r} A(x) B(y)\nu(r)d(y)
                (d(z')-s_q1_I(z'))\right|
   \ll \Lambda\,P^2\ell \sqrt K
   \ll \Lambda\ell\,n^{-0{,}024} KM.                                    \tag{6}
$$
La prueba conserva los índices de los enteros. Expando $\nu(\sigma(i-qj))$ por inversión de Fourier y separo su carácter en $i$ y $j$. Para cada frecuencia de esa expansión, la otra inversión de Fourier, ahora en $f_q-s_qJ_q$, deja dos factores. Uno es la transformada de $A(c+pqj)$ evaluada, salvo signo y traslación, en $(p-q)\xi$. El otro es la de $B(c+pi)f_p(i)$ evaluada en $\xi$ salvo signo y traslación. El cambio $\xi\mapsto(p-q)\xi$ conserva la medida uniforme del círculo pues $p\ne q$. Por Cauchy, Parseval y (5), el coste es $\ll P\ell \sqrt K\,P$. Se integra con $|\widehat\nu|$. Se ha usado $P^2/(M\sqrt K)\ll n^{2v-(1-v)-(1-2v)/2}=n^{-0{,}024}$.

Por ejemplo, vale $\Lambda\ll \ell\sum_{d\le D_0}|\lambda_d|$ si $\nu=1_{\mathcal R}\sum_{d\le D_0,\ d\mid r}\lambda_d$, con $D_0=n^{0{,}004}$. La transformada de la suma sobre múltiplos de $d$ es una progresión geométrica evaluada en $d\xi$ y tiene norma integral $O(\ell)$. Por tanto (6) permite $|\lambda_d|\le1$ con un ahorro de potencia.

La prueba no permite fijar a la vez un tercer testigo arbitrario sobre $z'$. Tampoco se ha impuesto la primalidad de $r$. La mayorante que sigue permite trabajar con dos cotas de signos opuestos para un conjunto de pasos más grande.

## 3. Pesos para los pasos sin divisores primos pequeños

Presento un argumento elemental para precisar el nivel y los segundos momentos de los pesos. Para la ley de todos los enteros se omite la criba entera de este apartado, usando $U=L=1$ y $\delta=1$. En la otra ley sea $Z_0=n^\rho$ con $\rho$ pequeño fijo y
$$
     \delta=\prod_{l\le Z_0,\ l\text{ primo}}(1-1/l)\asymp_\rho 1/\ell .
$$
La comparación se sigue de (4) y la convergencia de la suma de $1/l^2$. Sean $G(r)$ la indicadora de que $r$ no tiene divisores primos hasta $Z_0$ y $r$ entero, sin imponer de momento el intervalo. Construyo pesos pares con las propiedades
$$
 \begin{split}
 &L(r)\le G(r)\le U(r),\qquad
   L(r)=\sum_{d\le D_0,\ d\mid r}\lambda_d^-,\quad
   U(r)=\sum_{d\le D_0,\ d\mid r}\lambda_d^+,\quad |\lambda_d^\pm|\le1,\\
 &0{,}99\delta\le\mathbf E_*L\le\delta\le\mathbf E_*U\le1{,}01\delta,\\
 &\mathbf E_* U(i-h) U(i-h')\ll
                   \delta^2 S(h-h')\quad(h\ne h'),\qquad
   S(t)=\prod_{\substack{l\le Z_0\ \mathrm{primo}\\ l\mid t}}(1-1/l)^{-1}.
 \end{split}                                                           \tag{7}
$$
La ley de $\mathbf E_*$ es uniforme en todos los residuos de la variable libre, independientes al variar $l$ primo hasta $Z_0$. Solo se usan divisores libres de cuadrados formados con esos primos.

**Construcción.** Agrupo en bloques disjuntos $Z_0^{2^{-j-1}}<l\le Z_0^{2^{-j}}$, $j\ge0$. En cada bloque $\sum 1/l\le C$ y $\prod(1-1/l)\ge c_0>0$ con constantes absolutas por las estimaciones de §2.1, también para los últimos bloques pequeños. Solo se usan los no vacíos.

Sea $b_j$ el número de primos del bloque que dividen a la variable, $G_j=1_{b_j=0}$, $m_j=m_*+j$ con $m_*$ entero positivo fijo grande. Pongo
$$
 U_j=\sum_{h=0}^{2m_j}(-1)^h\binom{b_j}h,\qquad
 E_j=\binom{b_j}{2m_j+1},\quad
 U=\prod_j U_j,\qquad L=U-\sum_j E_j\prod_{k\ne j} U_k .
$$
Por las sumas parciales del binomio, $0\le U_j-G_j\le E_j$. Telescopando las diferencias de productos no negativos se obtiene $L\le G\le U$. Al desarrollar, cada selección de primos aparece a lo sumo una vez, pues los términos sustraídos distinguen un único bloque con $2m_j+1$ primos. Sus productos son $\le Z_0^{C_*}$, con $C_*=\sum_{j\ge0}(2m_j+1)2^{-j}$. Tomo $\rho=0{,}004/C_*$.

La probabilidad de $b_j=h$ es $\le C^h/h!$ por suma sobre selecciones de $h$ primos. De aquí
$$
        \|E_j\|_{2,*}^2\le\sum_{h\ge 2m_j+1}(4C)^h/h! .
$$
Se puede hacer $\sum_j\|E_j\|_{2,*}$ tan pequeña como se desee fijando $m_*$ suficientemente grande, por convergencia de las colas factoriales. Usando independencia entre bloques y $\mathbf E_*G_j\ge c_0$, se obtiene la segunda línea de (7). En detalle, $\mathbf E_*U/\delta\le\exp(\sum_j\|E_j\|_{2,*}/c_0)$ y $\mathbf E_*(U-L)\le(\mathbf E_*U)\sum_j\|E_j\|_{2,*}/c_0$.

En un bloque, la esperanza de $G_j(i-h)G_j(i-h')$ es producto de $1-1/l$ si $l\mid h-h'$ y de $1-2/l$ si no. Está acotada por $(\mathbf E_*G_j)^2$ multiplicado por los factores de $S(h-h')$ del bloque, incluso si el producto real es cero. Al sustituir $G_j$ por $U_j$ el error es a lo sumo $2\|E_j\|_{2,*}+\|E_j\|_{2,*}^2$ por Cauchy. La mayorante local usada es $\ge c_0^2$, por lo que al multiplicar se pierde a lo sumo un factor absoluto. Esta es la última línea de (7).

También, uniformemente en $H\ge1$,
$$
                     \sum_{1\le t\le H} S(t)^{16}\ll H .                \tag{8}
$$
En efecto, cada factor elevado a 16 es $1+O(1/l)$ con constante absoluta. Se expande por subconjuntos, se cuenta $\lfloor H/d\rfloor\le H/d$ por producto $d$ y se usa $\prod_l(1+C'/l^2)<\infty$.

**Cuentas con multiplicadores.** Cada media de $U,L$ en $\mathcal R$ es su media independiente más un error $O(D_0/M)$. En particular $|\mathcal R_\rho|\asymp\delta M$. Para $p$ fijo y $x\in I_p$ puedo contar en $x+\sigma pr$ las etiquetas de $\mathcal P$ distintas de $p$, aunque se salga de $I$. Denoto ese número por $\widetilde d_p(x+\sigma pr)$. Para $F=U,L$ se tiene
$$
 \sum_{r\in\mathcal R} F(r)\widetilde d_p(x+\sigma pr)
                = M s_p\,\mathbf E_* F+O(P D_0).                       \tag{9}
$$
En una etiqueta $t\ne p$ y un divisor $d_0$ del desarrollo, hay $M/(t d_0)+O(1)$ soluciones por el resto chino, porque $t>Z_0$ y $p$ es invertible módulo $t$. El coste es $o(M\delta)$ uniformemente. Esta es también la justificación pendiente de (3).

Si $p,q$ se fijan y $A$ indica cualquier subconjunto de las raíces $x\in I_p\cap I_q$ desde el que ambas llegadas están en $I$ para todo $r\in\mathcal R$, entonces para ambas leyes
$$
 \mathbf E_r\sum_x A(x)d(y_p)d(y_q)
                    \ \ge\ \tfrac12 s^2\sum_x A(x)-o(K).                \tag{10}
$$
En efecto, para la ley con criba se minora el numerador mediante $L$ usando positividad del resto del sumando. Se aplica (6) con $B=1$ y $\nu=1_{\mathcal R}L$ para cambiar $d(y_q)$ por $s_q$. Esto cuesta $O(n^{-0{,}020}\ell^2 KM)=o(KM\delta)$. Por (9), (7) y la cota superior para $|\mathcal R_\rho|$ se obtiene (10). Para la ley sin criba se usa la misma cuenta con los pesos uno. Con $U$ en vez de $L$ se obtiene también la cota superior $2s^2\sum A+o(K)$. Para $A$ que cuenta todas las raíces, esta cota superior sigue valiendo pues se puede omitir el corte del segundo destino después de (6) y usar (9) con el primero extendido.

## 4. El precio de una marca excepcional en una llegada

Parto $I_p$ en bloques de $8M$ índices consecutivos en la fila de $p$, dejando sin usar el último segmento si es incompleto. El siguiente cálculo es para un bloque completo $\mathcal B$ y una pareja $p\ne q$. Uso los índices $j,i$ del §2.2. La letra $J$ designa aquí cualquier conjunto de índices $j$ con $x\in\mathcal B\cap I_q$. Escribo
$$
     H=M/q,\qquad a_{\mathcal B}=|J|/H\le9 .
$$
En esa notación $H\gg n^{0{,}262}$ y las diferencias de $j$ están acotadas por $9H$. Sea $B(y)$ una marca en el bloque, con $0\le B\le1$ y
$$
                   \sum_{y\in\mathcal B} d(y) B(y)\le C_0 \alpha s M
$$
para $0<\alpha<1$ fijo y $C_0$ absoluto. La extiendo por cero. Se cumple
$$
 \sum_{j\in J}\sum_{r\in\mathcal R} U(r)\,d(y_p) B(y_p)
 \ \ll\ s M H\delta \left(\sqrt\alpha\, a_{\mathcal B}^{15/16}+o(1)\right).
                                                                          \tag{11}
$$
La constante implícita es independiente de $\alpha$. La fracción elevada a $15/16$ es importante cuando hay pocas raíces elegidas.

En los índices $i$ del bloque, pongo $\Omega(i)=\sum_{j\in J}U(i-qj)$. Como $U$ es par y no negativa, el lado izquierdo está mayorado por la suma de $d(y)B(y)\Omega(i)$, omitiendo el intervalo de $r$. Para $j\ne j'$,
$$
 \sum_{i\text{ del bloque}} f_p(i) U(i-qj)U(i-qj')
           \ll M s\,\delta^2 S(j-j')+O(P D_0^2).                        \tag{12}
$$
En efecto, fijada una etiqueta $t\ne p$ y dos divisores del desarrollo, el recuento en $i$ vale la longitud por la probabilidad de las dos condiciones bajo la ley independiente, dividida por $t$, más $O(1)$. Si las dos condiciones no son compatibles ambos términos principales valen cero. El módulo $t$ es coprimo con los divisores de la criba. Al sumar se usa (7) y $S(q(j-j'))=S(j-j')$ por $q>Z_0$. La diagonal $j=j'$ cuesta $O(s M D_0^2)$ por índice $j$, por la cota trivial de $U$ y el recuento por progresiones en el bloque.

Por (8) la suma de las potencias de orden 16 de $S(j-j')$ para índices distintos del bloque es $O(H^2)$, contando a lo sumo $9H$ parejas por diferencia. Por Hölder sobre los $\le |J|^2$ pares elegidos, su suma de primeros poderes es $O(H^2 a_{\mathcal B}^{15/8})$. Los errores de (12) y la diagonal cuestan $o(M s H^2\delta^2)$ porque $P D_0^2/(M\delta^2)$ y $D_0^2/(H\delta^2)$ tienden a cero con ahorro de potencia. Se obtiene
$$
          \sum_{i\text{ del bloque}} f_p(i)\Omega(i)^2
                  \ll M s H^2\delta^2(a_{\mathcal B}^{15/8}+o(1)).
$$
Cauchy con el coste de la marca prueba (11).

Supongo ahora que $A_{pq}(x)$ indica una selección cualquiera de raíces para cada pareja ordenada distinta de $\mathcal A$. En toda raíz elegida exijo que $x,y_p$ estén en el mismo bloque completo de $p$ y $x,y_q$ en el mismo bloque completo de $q$, para todos los $r\in\mathcal R$ y el signo en estudio. Defino
$$
 m=\frac1{nZ}\sum_{p\ne q\in\mathcal A}\sum_x A_{pq}(x) .
$$
Para cada $p$ doy una marca $B_p$ que cumple el presupuesto de (11) por bloque. Para ambas leyes vale
$$
 \frac1{nZ}\sum_{p\ne q\in\mathcal A}\mathbf E_r\sum_x
         A_{pq}(x) B_p(y_p)d(y_p)d(y_q)
                    \ \le C s^2\sqrt\alpha\,m^{15/16}+o(1).             \tag{13}
$$
La misma cota sirve al marcar $y_q$. Para probarla, se mayora con $U$, se aplica (6) **una sola vez por pareja** con $B_p$ en todos los bloques y se sustituye $d(y_q)$ por $s_q$. Los errores sumados y normalizados son $o(1)$ por $\sum_{p\ne q}n/(pq)\le ns^2$. Luego se usa (11) en cada bloque. Si en las sumas siguientes se recorre cada pareja y cada bloque completo de su primera fila,
$$
            \sum H\le ns^2/8+o(n),\qquad \sum H a_{\mathcal B}=nZ m.
$$
La primera desigualdad cuenta a lo sumo $(n/p+1)/(8M)$ bloques para $p$. Por concavidad o Hölder,
$\sum H a_{\mathcal B}^{15/16}\le(\sum H)^{1/16}(nZm)^{15/16}$. Al dividir por un número de pasos comparable a $M\delta$ y usar $Z\sim s^2$, se obtiene (13).

## 5. Elegir el sentido y conservar las dos llegadas

En cada bloque completo $\mathcal B$ de cada $p\in\mathcal A$ se tiene
$$
     D_{\mathcal B}:=\sum_{y\in\mathcal B} d(y)
                 =8M s_p+O(P)=(8s+o(1))M
$$
por (1) de B-298 o contando las clases de los compañeros. Fijo $\alpha>0$ pequeño, que ajustaré al final de este apartado. Escojo $T=\gamma/w$ con $\gamma>0$ suficientemente pequeño en función de $\alpha,a$. Descarto un bloque si
$$
           \sum_{y\in\mathcal B,\ d(y)<T}d(y)>\alpha D_{\mathcal B}.
$$
El coste total en sumas de $D_{\mathcal B}$ de los descartes es a lo sumo
$$
       \alpha^{-1}\sum_{d(x)<T}D(x)d(x)
                       \le 2T nw/\alpha=2\gamma n/\alpha .             \tag{14}
$$
Los extremos incompletos cuestan $O((M+P)|\mathcal P|)=o(n)$. Por (4) la masa inicial en las filas de $\mathcal A$ es al menos $(a s+o(1))n$. Exijo que tras estas pérdidas queden $\ge asn/2$ unidades.

En cada bloque conservado elijo un entero $h_{\mathcal B}$ tal que
$$
 \sum_{y\in\mathcal B,\ d(y)\ge h_{\mathcal B}}d(y)
          \ge\alpha D_{\mathcal B},\qquad
 \sum_{y\in\mathcal B,\ d(y)> h_{\mathcal B}}d(y)
          <\alpha D_{\mathcal B}.
$$
Para ello basta el mayor nivel que cumpla la primera desigualdad. Si $\alpha<1/2$ se tiene $h_{\mathcal B}\ge T$. Marco en la raíz $x$ el primo $p$ si su bloque es de los conservados y
$$
              h_{\mathcal B}\le d(x)\le n^{0{,}11}.
$$
La masa perdida en este último extremo es $o(n)$. En efecto (5) da $\sum_I D d^2\ll P^3$, de modo que $\sum_{d>n^{0{,}11}} D d\ll n^{1{,}107-0{,}11}=o(n)$. Asigno a cada primo marcado en $x$ el signo positivo si $x$ está en la primera mitad de su bloque y el negativo en la segunda. Así $y_p$ queda en el mismo bloque para todo $r\in\mathcal R$. No se invierte una rama trasladando el origen.

Sea $g_\sigma(x)$ el número de primos marcados con sentido $\sigma$. La suma de $d(x)(g_+(x)+g_-(x))$ es $\ge \alpha asn/2-o(n)$. Elijo el signo $\sigma$ que maximiza esa suma para una sola dirección. Se tiene
$$
          \mathbf E_\mu\frac{g_\sigma(x)}{D(x)}\ge c_a\alpha
$$
con $c_a>0$ independiente de $\alpha$. Elijo como $A_{pq}(x)$ la indicadora de que $p$ y $q$ están marcados en $x$ con ese signo. Por Jensen,
$$
 m=\mathbf E_\mu\frac{g_\sigma(g_\sigma-1)}{D d}
      \ge \left(\mathbf E_\mu\frac{g_\sigma}{D}\right)^2
                  -\mathbf E_\mu\frac1D
      \ge c_a^2\alpha^2-w/Z\ge c_a^2\alpha^2/2                        \tag{15}
$$
eventualmente, porque $w\to0$. La primera desigualdad usa $g_\sigma(g_\sigma-1)\ge0$ y $g_\sigma\le D$. Se interpreta solo en el soporte de $\mu$.

La estimación (10) da para esos pares, antes de recortar por los destinos, una masa en (2) de al menos $s^2m/2-o(1)$. En la llegada a $\mathcal B$ marco como malos los grados $d(y)<T$ o $d(y)>h_{\mathcal B}$. En los bloques no conservados dejo la marca vacía. La carga es $\le2\alpha D_{\mathcal B}\le 20\alpha s M$ por bloque. Por (13) el coste de los dos tipos de destino, en las dos ramas, es como máximo
$$
              2Cs^2\sqrt\alpha\,m^{15/16}+o(1).
$$
Por (15), $\sqrt\alpha\,m^{-1/16}\ll_a\alpha^{3/8}$. Fijo $\alpha$ tan pequeño que la parte principal anterior sea $\le s^2m/4$, y tomo $\gamma$ como en (14). Las dos llegadas que quedan tienen simultáneamente $T\le d(y_p),d(y_q)\le d(x)$. El mismo signo y las mismas marcas sirven para las dos leyes.

**Etiquetas compartidas.** Para conservar en $y_p$ un primo antiguo distinto de $p$ hace falta que divida a $r$. Lo mismo vale en la otra rama. Entre los $D(x)\le 1+n^{0{,}11}$ primos posibles el coste en probabilidad para cada raíz es $O(n^{0{,}11}\ell/R)$ por recuento en $\mathcal R$ y la cota de su parte cribada. Si un primo nuevo $t$ acierta en ambas llegadas, divide a $(p-q)r$. No puede dividir a $r$, pues entonces ya acertaba en $x$.
Hay a lo sumo un $t\in\mathcal P$ divisor de $p-q$ y exige una clase concreta de $r$ módulo $t$. El peso tras el recorte es $\le n^{0{,}22}$ y el coste conjunto, normalizado, es $O(n^{0{,}33}\ell/R)=o(1)$. Así se prueba (2).

En particular, en una proporción positiva de las $nZ$ ternas ordenadas $(x,p,q)$ la esperanza en $r$ del producto recortado de (2) es mayor que una constante positiva. En efecto (10) y su cota superior para cualquier conjunto de raíces de cada pareja, incluso elegido mirando los promedios en $r$, acotan la contribución de una fracción $b$ de ternas por $2s^2b+o(1)$. Aplíquese esto a las ternas cuya esperanza supera $c/2$. Es un promedio condicional del producto. En (1) pueden aparecer valores hasta $n^{0{,}22}$.

## 6. ¿Cuánto obliga a ganar el producto?

Para cada $x,r$ sea $N$ el número de etiquetas de salida que dan una llegada en los límites de grado de (1). En la ley de raíz $\mu$, (2) implica $\mathbf E_{\mu,r}N(N-1)\gg1$ por $d(y_p)d(y_q)/(D d)\le1$ en el recorte. Sería importante excluir que toda esa masa recaiga en valores de $N$ que tienden a infinito con probabilidad cada vez menor. Construyo una prueba discriminante que conserva más datos que la separación anterior. En ella los dos saltos a la vez tienen una probabilidad que tiende a cero **incluso permitiendo elegir las etiquetas al final**. La geometría inicial es la de [B-294 §6](../paso_primo/informe.md). Cambia la familia de desplazamientos. En este apartado $Q$ denota un primo impar que crece, sin relación con las letras anteriores.

### 6.1. Tabla y consultas comunes

Tomo $F=\mathbb F_Q$, $E=F^6$ y la matriz $A_0$ diagonal por bloques con tres copias de $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Los $Q^{19}$ sitios son $(U,V,W,Y,Z')$ con $U,V,W\in E$, $U_6=0$, $Y,Z'\in F$. Para $t$ en un conjunto fijo $\mathcal S\subset F^*$ de cardinal $m$ con $m/Q\to s_0$ y $b\in E$ la fila de etiqueta $(t,b)$ se define por
$$
                 U+tV+t^2W=b,\qquad Y+tZ'=b\cdot A_0 W .
$$

Se eligen libremente $V_1,\ldots,V_5,W,Z'$ en la fila, que tiene tamaño $Q^{12}$. Al sustituir $b$ queda la ecuación
$$
       (Y-U\cdot A_0 W)+t(Z'-V\cdot A_0 W)=0 .
$$
En $\mathcal H=\{Y=U\cdot A_0 W,\ Z'=V\cdot A_0 W\}$ el grado es $m$, y fuera es a lo sumo uno. Dos etiquetas distintas con el mismo parámetro $t$ no se cruzan. Si $t\ne u'$ y los códigos son $b,b'$, en la intersección se tiene
$$
        V=C-(t+u')W,\qquad C=(b'-b)/(u'-t).
$$
La ecuación de $U_6$ fija $W_6$ por ser $tu'\ne0$. Quedan libres $W_1,\ldots,W_5$, con todo lo demás determinado. La intersección tiene $Q^5$ sitios y una terna concurrente determina un único sitio por interpolación cuadrática. Las ternas y parejas aquí son de etiquetas distintas. Se tiene $|\mathcal H|=Q^{17}$, $w=(m-1)/Q^2$, $Z=m(m-1)/Q^2$ y $\mu$ uniforme sobre $\mathcal H$. El grado $d=m-1$ en los sitios múltiples satisface $d\le (Q^{19})^{0{,}11}$ y $dw\to s_0^2$, por lo que satisface también el recorte inferior si se reduce $\gamma$.

Tomo un solo parámetro de consulta
$$
            \mathfrak r=(b_0,v_0,f),\qquad
 b_0\in E,\quad v_0\in E,\ (v_0)_6=0,\quad f\in F
$$
uniforme entre $Q^{12}$ posibilidades. Sea $L_0=\operatorname{diag}(1,1,1,1,1,-1)$. En la fila $(t,b)$ el desplazamiento asociado está dado por
$$
 \begin{split}
 \Delta W&=b_0,\qquad \Delta V=v_0+tL_0 b_0,\qquad \Delta Z'=f+t(v_0)_1,\\
 \Delta U&=-t\Delta V-t^2 b_0,\qquad
 \Delta Y=b\cdot A_0 b_0-t\Delta Z'.
 \end{split}                                                           \tag{16}
$$
Preserva la fila y $U_6=0$. Depende linealmente del parámetro común. Con la raíz fijada en esa fila, variar la consulta recorre **una vez cada sitio de la fila**. En efecto el desplazamiento de $W$ recupera $b_0$, después el de $V$ recupera $v_0$ y el de $Z'$ recupera $f$. Cambiar de signo equivale a negar la consulta.

### 6.2. Una sola ganadora habitual y muchas parejas muy raras

Para $x\in\mathcal H$, usando sus coordenadas iniciales, la llegada por $t$ pertenece a $\mathcal H$ si y solo si
$$
 \begin{split}
 C_1+t C_2&=0,\\
 C_1&=f-V\cdot A_0 b_0-v_0\cdot A_0(W+b_0),\\
 C_2&=(v_0)_1-(L_0 b_0)\cdot A_0(W+b_0).
 \end{split}                                                           \tag{17}
$$
Basta imponer $Z'_{\rm nuevo}=V_{\rm nuevo}\cdot A_0 W_{\rm nuevo}$ porque la llegada sigue en la fila. Para **cada** $x$ y $b_0$ y aun fijando $(v_0)_2,\ldots,(v_0)_5$, $C_1,C_2$ son uniformes independientes al variar $f,(v_0)_1$. Por tanto si $N$ cuenta las ramas de llegada múltiple,
$$
 \mathbf E N=m/Q,\qquad
 \mathbf E N(N-1)=m(m-1)/Q^2,\qquad
 \Pr(N\ge2)=1/Q^2.                                                     \tag{18}
$$
Hay tantas parejas en media porque el evento de dos éxitos distintos es exactamente $C_1=C_2=0$, donde funcionan todas las ramas. Las mismas fórmulas se cumplen en la otra dirección de muestreo, fijando cualquier consulta con $b_0\ne0$ y eligiendo $x$ uniforme en $\mathcal H$. En efecto $V,W$ son libres, $C_2$ es una forma afín no constante de $W$ y $C_1$ varía uniformemente con $V$. La única excepción que se necesita apartar en esa afirmación, $b_0=0$, tiene probabilidad $Q^{-6}$.

Para cada pareja de etiquetas que se encuentran y cada una de sus raíces, la esperanza del producto de los dos $d$ de llegada es $(m-1)^2/Q^2$. Esta masa sobrevive a las prohibiciones de etiquetas en (1), salvo una fracción $o(1)$. Fijada la raíz, dado $C_1=C_2=0$ y dado $b_0$, todavía son libres las cuatro coordenadas $(v_0)_2,\ldots,(v_0)_5$. Para un parámetro $a'\ne t$ el cambio de código a través de la rama $t$ es
$$
              (a'-t)\big(v_0+tL_0 b_0+(a'+t)b_0\big).
$$
Retener accidentalmente el código exige que se anule ese vector. Para dos parámetros de rama $t\ne u'$, compartir un nuevo código de parámetro $a'$ exige, al restar y dividir por $u'-t$,
$$
               v_0+(t+u'-a')L_0 b_0+(t+u')b_0=0.
$$

Cada condición cuesta a lo sumo $Q^{-4}$ y para dos ramas fijas hay $O(Q)$ condiciones. Incluso al unir sobre todas las ramas quedan $O(Q^3)$ condiciones y el coste total sigue siendo $o(1)$. Así (18) da la distinción incluso con las prohibiciones.

### 6.3. Comprobar la comparación con dos marcas

Compruebo además el análogo de (6) con medida uniforme en las consultas de la tabla. Fijo dos etiquetas con parámetros distintos $t,u'$. Para $x$ uniforme en su cruce y $\mathfrak r$ uniforme independiente, sea $y$ la llegada por $t$ y $z'$ por $u'$. Se tiene para funciones $A,B$ cualesquiera de módulo $\le1$ y $\bar d=(m-1)/Q$
$$
   \left|\mathbf E A(x)B(y)d(y)(d(z')-\bar d)\right|
                    \le \bar d^2 Q^{-2}.                               \tag{19}
$$
También se puede insertar cualquier carácter aditivo de $\mathfrak r$ en la media. En efecto (16) permite escribir la consulta como una función lineal de las diferencias entre $y$ y $x$, al ser fija la etiqueta $t,b$. El carácter se reparte en un factor de cada una de las dos marcas.

Para probar (19), $y$ es uniforme en la fila $t,b$ e independiente de $x$. El evento $y\in\mathcal H$ tiene probabilidad $1/Q$ y en él $d(y)=m-1$. Manteniendo esa condición, $z'\in\mathcal H$ equivale a $C_2=0$ porque el éxito de la primera rama ya da (17). Pongo $X=(W_{x,1},\ldots,W_{x,5})$, uniforme en $F^5$. En la notación de §6.1 uso $C^{(1)}$ para la primera coordenada del vector $C$. De (16) se obtiene
$$
      (v_0)_1=V_{y,1}-C^{(1)}+(2t+u')W_{x,1}-t W_{y,1}.
$$
Sustituyendo en $C_2$, la ecuación es $\lambda\cdot X=b_*$, donde
$$
 \begin{split}
 \lambda&=(2t+u')e_1+(A_0 W_y)_{1:5},\\
 b_*&=-V_{y,1}+C^{(1)}+t W_{y,1}
                +(L_0W_y)\cdot A_0 W_y+W_{x,6}(A_0 W_y)_6 .
 \end{split}
$$
Aquí $W_{x,6}$ es fijo en el cruce. Al elegir $y$ uniforme en $\mathcal H$ dentro de su fila, son libres $W_y$ y $V_{y,1},\ldots,V_{y,5}$. Luego $\lambda,b_*$ son uniformes independientes.

Tras sacar el factor $\bar d^2$ en (19) queda la media contra
$$
          F(X,y)=Q1_{\lambda\cdot X=b_*}-1 .
$$
Dos filas cumplen $\mathbf E_y F(X,y)F(X',y)=(Q-1)1_{X=X'}$, pues para $X\ne X'$ se exige primero $\lambda\cdot(X-X')=0$ y luego un valor de $b_*$. Al aplicar Cauchy respecto de $y$, el coste de las marcas es $\le\sqrt{(Q-1)/Q^5}\le Q^{-2}$. Esto demuestra (19). Es una comparación en un modelo con consultas uniformes en un espacio de dimensión doce. No se afirma una versión cribada ni una pareja de clases enteras de igual paso. Tampoco se corrigen las parejas con el mismo parámetro $t$ que no se encuentran.

## 7. Consecuencia y ensayo siguiente

El §5 supera la objeción de que el producto de (24) de B-294 se perdiera al exigir los dos recortes de grados y las etiquetas distintas. En (2) las probabilidades se toman **después** de multiplicar por los dos grados. El modelo del §6 cumple las comparaciones de dos marcas con error pequeño, tiene el producto de orden constante incluso con las prohibiciones de etiquetas y a la vez casi nunca produce dos éxitos. En un vector de consulta los desplazamientos de las distintas filas son aplicaciones lineales diferentes. No equivalen a multiplicar un mismo entero $r$ por los primos incidentes.

**Siguiente ensayo.** Para los enteros, con el signo elegido en §5, examinar si la contribución a (2) de los eventos con más de $C$ llegadas simultáneas puede hacerse menor que $c/2$ eligiendo una constante $C$. Una cota uniforme de un momento estrictamente superior al segundo del recuento recortado sería suficiente para este ensayo. Otra posibilidad es cribar directamente las terceras llegadas en una pareja de salidas, conservando el hecho de que $p,q,p'$ fijan a lo sumo un origen y de que los tres cocientes $(y_p-x)/p$ son iguales en los enteros. Una probabilidad positiva de dos éxitos seguiría dejando la diferencia con el sorteo de (3), que elige la etiqueta antes del paso. Aquí no se ha probado ni esa probabilidad ni la mejora de $1/e$.

## 8. Créditos, controles y relevo

Trabajé en la copia del encabezado sin remoto. Se cotejaron las instrucciones, la ficha, los relevos, el estado, el obstáculo y los ensayos pertinentes. La lectura del historial y de los antecedentes fuera de los pasos necesarios fue parcial. El ensayo procede de [B-294, §§5–6](../paso_primo/informe.md), de su [revisión independiente](../../reviews/lectura_paso/informe.md), en particular el contraste del anexo A.4 con el peso sin recorte, y de la [cota de Fourier de B-298](../fases_por_pareja/informe.md), admitida como prueba escrita en la revisión 112. La comparación con marcas, la selección por bloques y la modificación del ensayo afín se desarrollan en el presente informe. No uso el anexo como premisa ni supongo las hipótesis pendientes de los otros paquetes. La referencia local en el cotejo final era `e0290df8cca7e191180e477a40bb9fc78389173a`, versiones 112/13/228. Las fuentes y controles de la ficha no cambiaron.

Huellas SHA-256 de los antecedentes, controles y verificador propio.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
da386f25389da7c3f7fc3ddfe90a75771486a1389d9d516f5d667b468f8874af  research/packets/paso_primo/alcance.md
dce6ba3ecfa2053d9bfcb6e5aa5ed108ea55bf3af6211fcf1ba95e1a73b154ef  research/packets/paso_primo/informe.md
ffef3821a9dcc3b87649a2e9f25a7d2f42c0fad588ef736ee465d8ea30b8c117  research/reviews/lectura_paso/informe.md
6a5be6fcaa439cab6d60beafb69125f3cd8126e746e91d9e2b64c62cb523c4f8  research/packets/fases_por_pareja/informe.md
c8715ad9bc84e0d36d9acdab26a1c45351654ecddee5afe92f5172f63292ea1f  research/packets/entropia_p/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
9595169ca337487d43da247c0ab060282e09b2737c6d9c58d27e2c6fd95589d4  research/packets/cuatro_colores/alcance.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
70d48b57ba1c40c8ad03b30bd70a93b0de467d7f02507870614f5e47cca81e34  research/packets/paso_primo/verificar.py
6854225806ee3d66e5b5a611016301d6eb229087a2687e18cf1feb2783136269  research/packets/fases_por_pareja/verificar.py
c56bd96953314556d0cefb8b714ebcbb29d8b6f0ab35b14de4ee885c51c621d0  research/packets/entropia_p/verificar.py
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
8e1039036c17b46d0304052fca4bcd037f8ecc2ed59913ec2dd6091ddf87b3bc  research/packets/cuatro_colores/verificar.py
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
94ebd73e09644116017daea9215c8501c690c849ecac5c4c22f6fd1564730d58  research/packets/dos_umbrales/verificar.py
~~~

Se repitieron los seis programas antecedentes en modo normal y optimizado, incluidas las falsaciones. Los códigos de salida fueron 0 y 10 respectivamente para los casos positivos y negativos, en ambos modos. Las órdenes de control propias fueron

~~~sh
f=research/packets/dos_umbrales
python3 "$f/verificar.py"
python3 -O "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --cached --check
python3 tools/check_public.py
~~~

El [programa](verificar.py) contrasta 45.720 cálculos de llegadas, con 11.820 casos de borde exterior y 118 repeticiones de etiqueta nueva, y la igualdad de las sumas con dos marcas y pesos de signos distintos. En la prueba de los pesos de criba el primer reparto en bloques de tres y dos primos no activaba el caso $L<0,U>1$. Se escogieron bloques de cuatro y uno. Hubo 21 casos así en 6.930 comprobaciones y se verificó la correlación también por compatibilidad de residuos. En los cuerpos finitos se hicieron 2.472 pruebas de la condición de llegada, 90 de la ecuación de hiperplano y los 243 tipos de diferencia en el Gram de (19) con $Q=3$. En los dos modos la salida fue `CONTROL_OK` y código 0. Al invertir el signo del término de sexta coordenada en $b_*$, falló la identidad del hiperplano para $Q=3$ y se obtuvo código 10. Los controles finitos no demuestran las estimaciones asintóticas. No se ha añadido una formalización en Lean. Queda pendiente la revisión independiente de este paquete.
