# B-76 · Sesgo modular de progresiones

Codex, asiento sesgo, 26 de diciembre de 2026. Argumento escrito para revisión. El problema en \(9/25\) sigue abierto.

## Resultado y alcance

Sea \(R=\#\{p:P<p\le 2P\}\), con \(P=n^\theta\), \(0.36\le\theta\le0.41\). Por el teorema de los números primos \(R\asymp P/\log n\). Para \(w\ge0\) en \([1,n]\) escribimos \(S_w=\sum_x w(x)\),
\(m_{p,w}(b)=\sum_{x\equiv b\bmod p}w(x)\) y
\[
 V(w)=\sum_p\sum_b|m_{p,w}(b)-S_w/p|.
\]
Todas las máscaras se centran con su propia masa. Las sumas en \(p\) son sobre la franja indicada.

1. Si \(\alpha\) es la raíz de \(X^3-4X+2=0\) entre \(3/2\) y \(2\), pongo \(\gamma=1-1/\alpha<0.403032\). Se tiene \(V(D1_W)=o(nR)\) uniformemente si
\[
 \theta\ \ge\ (1-\varepsilon)\gamma .
\]
Para desigualdad estricta se obtiene también la cola de la pregunta. La ganancia frente a aplicar Katz y Tao en todo el intervalo es una potencia fija para cada \(\varepsilon\) fijo. Desaparece al hacer \(\varepsilon\to0\). Procede de la localización ya disponible en la segunda ronda. No mejora el exponente de proyecciones.
2. En \(9/25\) se pueden quitar todos los \(q\le n^{0.893229}\). Para el resto, incluso con máscara común arbitraria, no puede haber sesgo apreciable en pruebas acotadas cuya norma de Fourier \(\ell^1\) sea \(o(n^{\varepsilon/2}/\log n)\). Se pueden elegir las frecuencias tras ver todos los datos.
3. Hay una barrera para usar solo las cotas de módulo de los caracteres de cada fila, incluso de forma conjunta. Para cada fila real de paso primo \(n^{0.88}<q\le n^{1-\varepsilon}\) conservamos su longitud exacta, su peso y las cotas de **todos** sus caracteres en **cada** grupo de hasta \(n^{1/200}\) primos \(p\). Exigimos positividad y compatibilidad al tomar marginales. Esta relajación admite un sesgo unilateral constante simultáneamente en todos los primos y en todas las filas, con masa de cada residuo \(\le 2/p\) por fila normalizada. Sobrevive a un recorte de los excesos en \(S_D/p\) y a borrar \(o(n)\) incidencias. Se pierde la condición de un mismo origen entero por fila. No se construyen clases adversarias reales.

## 1. Localización y cola

Sea \(1/2<d<1\) fijo. Escribamos \(D_d\) para la suma restringida a \(q\le n^d\), con la restricción original \(q>\sqrt n\). Para cualquier \(\beta<1/\alpha\) positivo se cumple
\[
 \sum_{x\in H}D_d(x)\ge\eta n
 \quad\Longrightarrow\quad
 |H|\gg_{\eta,d,\beta} n^{1-d(1-\beta)}. \tag{1}
\]
Uso el resultado clásico de proyecciones racionales de Katz y Tao en la formulación y con las referencias de [segunda ronda, §2](../../../concentracion/ronda2/RESULTADOS.md) y su [contraste](../../../concentracion/ronda2/REVISION.md). Para tal \(\beta\) hay un \(k\) fijo de modo que un conjunto finito de enteros con progresiones de longitud \(k\) de \(J\) pasos positivos distintos tiene al menos \(c_\beta J^\beta\) elementos. En efecto, en la formulación con diferencia inyectiva y proyecciones \(x+ry\) para una lista finita de racionales \(r\ne-1\), quizá también \(y\), se toma un par \((a+uh,a+vh)\) por paso \(h\). Escogiendo \(u-v\ne0\) múltiplo de los denominadores de \(1/(1+r)\) y trasladando ambos índices, \(v\) y todos los \(v+(u-v)/(1+r)\) quedan en \([0,k-1]\) para algún \(k\) fijo. Las proyecciones son múltiplos fijos de términos de las progresiones.

Dividamos en bloques de \(X=\lfloor n^d\rfloor\) posiciones. Cada bloque, incluso el resto, tiene masa \(O(X)\) por \(\sum_q(X/q+1)=O(X)\) usando Mertens y la cota de Chebyshev. El resto cuesta \(o(n)\). Por promedios hay \(\gg_\eta n/X\) bloques completos con masa en \(H\) al menos \(\eta X/2\). Dentro de cada uno, las filas de longitud menor que cualquier constante fija aportan \(O(\pi(X))=o(X)\) con constante dependiente del umbral. Las filas con densidad de \(H\) menor que una constante \(\rho>0\) suficientemente pequeña cuestan a lo sumo \(\eta X/8\) en \(H\).

En una fila restante de longitud \(L\) grande hay \(\gg_{\rho,k} L\) pasos de progresiones de longitud \(k\) en los índices marcados. En efecto, por Szemerédi elíjase \(M\) fijo que baste con densidad \(\rho/2\). Para cada entero \(1\le s\le\rho L/(4M)\) se dividen las clases módulo \(s\) en bloques de \(M\) índices, descartando menos de \(sM\) posiciones. Algún bloque alcanza densidad \(\rho/2\) y da un paso \(ts\), \(1\le t\le M\), con a lo sumo \(M\) posibles preimágenes \(s\). En posiciones originales los pasos son múltiplos de \(q\) menores que \(X\). Dos primos distintos de las filas no pueden dividir el mismo paso porque su producto excede \(n\). Hay por tanto \(\gg X\) pasos distintos por bloque. Aplicar proyecciones y sumar prueba (1).

Como \(S_{D_d}=O(n)\), para \(a>d\gamma\) podemos escoger \(\beta\) con \(d(1-\beta)<a\). El conjunto \(H=\{D_d>n^a\}\) tiene tamaño \(O(n^{1-a})\), así que (1) implica \(\sum_H D_d=o(n)\). Si \(\theta>d\gamma\), tomamos \(a\) estrictamente intermedio. Para \(w=D_d1_{W\setminus H}\) se cumple \(\sum w^2=O(n^{1+a})\). La gran criba aditiva clásica para fracciones distintas \(j/p\), \(1\le j<p\), separadas en el círculo al menos \(1/(4P^2)\), junto con Parseval y Cauchy, da
\[
 V(w)^2\le R\sum_p\sum_{j=1}^{p-1}
 \left|\sum_x w(x)e(jx/p)\right|^2
 \le R(n+4P^2)\sum_x w(x)^2=o(n^2R^2),
\]
donde \(e(t)=\exp(2\pi i t)\). La cola cuesta a lo sumo \(2R\sum_H D_d\). Para \(\theta=d\gamma\), primero se sustituye \(d\) por \(d-\delta>1/2\). Por Mertens y el error de una posición por fila, se pierde a lo sumo \((\log(d/(d-\delta))+o(1))n\) en masa. Luego se hace \(\delta\downarrow0\). Este paso solo da discrepancia en la igualdad.

En concreto, con \(d_0=\min(1-\varepsilon,\theta/\gamma)\),
\[
 \limsup_n\sup_{\text{clases, subconjuntos, } W}
 \frac{V(D1_W)}{2nR}\ \le\ \log\frac{1-\varepsilon}{d_0}.
\]
En \(9/25\), usar \(\beta=0.596968\) da el corte seguro \(0.36/0.403032>0.893229\). Incluso con \(\varepsilon\) cerca de \(0.1\) queda una banda.

## 2. Qué exige un sesgo real

Para cada \(p\) la suma de las desviaciones es cero, de modo que su norma \(\ell^1\) es dos veces el exceso positivo. Por tanto \(V(w)/(2R)\) es el máximo de \(\sum_x w(x)F(x)\) para
\[
 F(x)=R^{-1}\sum_p f_p(x\bmod p),\qquad f_p=1_{A_p}-|A_p|/p .
\]
Como \(S_D=O(n)\) y \(|F|\le1\), una contribución \(\gg n\) obliga a \(F\ge c>0\) en masa \(\gg n\) de incidencias. Recortar el signo por una máscara común queda controlado si se controla \(\sum D|F|\).

Sea \(D_*=D-D_{0.88}\). Sean ahora \(f_p\) complejas de media cero, \(\|f_p\|_\infty\le1\), con \(\widehat f_p(j)=p^{-1}\sum_b f_p(b)e(-jb/p)\) y \(B=R^{-1}\sum_p\sum_j|\widehat f_p(j)|\). Entonces
\[
 \frac1n\sum_x D_*(x)|F(x)|^2
 \ll R^{-1}+ B^2 n^{-\varepsilon}\log^2 n . \tag{2}
\]
En la diagonal \(p=p'\) se usa la acotación puntual. Para \(p\ne p'\) las frecuencias \(j/p-j'/p'\) con coeficientes no nulos se reducen a \(u/m\), \(m=pp'\), \((u,m)=1\). Una fila de origen arbitrario y paso \(q\) contribuye en módulo a lo sumo \(\min(L_q,1/(2\|uq/m\|))\), por la serie geométrica. En una banda \(Q<q\le2Q\), \(Q\ge n^{0.88}\), se puede mayorar sumando sobre todos los enteros, con \(L_q\le 2n/Q\). Cada período completo en \(q\) aporta \(O(n/Q+m\log m)\) por la permutación de residuos. Como \(n/Q\le n^{0.12}\ll m\) y \(m\le4n^{0.82}\ll Q\), la banda cuesta \(O(Q\log n)\). Sumando a lo sumo \(O(\log n)\) bandas hasta \(n^{1-\varepsilon}\) y usando Fourier se obtiene (2).

Por Cauchy y (1), si \(B=o(n^{\varepsilon/2}/\log n)\), entonces \(\sum D|F|=o(n)\). Para la parte baja se aplica la discrepancia ya probada a las máscaras de signo de las partes real e imaginaria, usando media cero y acotación. Para la alta se usa (2). En la prueba sin máscara, si solo interesa \(\sum D_* F\), la misma cuenta con \(m=p\) da directamente \(O(n^{1-\varepsilon}\log^2 n\, B)\). Así el caso que queda requiere pruebas modulares con espectro extenso.

## 3. Barrera para las cotas de módulo de Fourier

Sea \(k=\lfloor n^{1/200}\rfloor\). Para cada conjunto \(I\) de hasta \(k\) primos de la franja, escribimos \(G_I=\prod_{p\in I}\mathbb Z/p\mathbb Z\), con medida uniforme. Para \(a=(a_p)_{p\in I}\) escribimos \(\xi(a)=\sum_p a_p/p\bmod1\). Una fila de origen \(x_0\), paso \(q\) y longitud \(L\) tiene, al elegir un índice uniforme, coeficiente de Fourier
\[
 e(-x_0\xi(a))\,L^{-1}\sum_{t=0}^{L-1} e(-tq\xi(a)).
\]
Denotemos su módulo por \(K_{q,L}(a)\). En particular, el paso es el mismo en todas las coordenadas.

**Proposición.** Para \(n\) grande hay conjuntos \(A_p\) independientes de \(q,L,I\) y, para cada primo \(n^{0.88}<q\le n^{1-\varepsilon}\) y cada \(1\le L\le 2n^{0.12}\) entero, leyes \(\mu_{q,L,I}\) sobre \(G_I\) tales que

* son compatibles por marginalización para \(J\subset I\),
* \(|\widehat\mu_{q,L,I}(a)|\le K_{q,L}(a)\) para todo \(a\), con Fourier de probabilidad, es decir, la esperanza del carácter conjugado,
* para \(I=\{p\}\) cada átomo pesa a lo sumo \(2/p\) y \(\mu_{q,L,\{p\}}(A_p)-|A_p|/p\ge1/16\).

Se permite en particular tomar los \(L\) de las filas reales cualesquiera. El rango de pasos tiene masa \((\log((1-\varepsilon)/0.88)+o(1))n\) al tomar todos sus primos, por Mertens. Por ello, en la relajación, el exceso sumado en los \(A_p\) es al menos \(RS_D/16\). Ningún exceso individual supera \(S_D/p\). Incluso si se quita masa \(o(n)\) por módulo y se vuelve a centrar, el exceso total baja a lo sumo \(o(nR)\), pues se integra una función de módulo a lo sumo uno. El ejemplo usa toda la masa de las filas normalizadas.

### 3.1. Signos y frecuencias a eliminar

Para cada \(p,b\) elíjase un signo independiente equiprobable \(\sigma_p(b)\), sea \(\bar\sigma_p\) su media espacial y pongamos
\[
 A_p=\{b:\sigma_p(b)=1\},\qquad f_p=(\sigma_p-\bar\sigma_p)/2,\qquad h_p=f_p/2 .
\]
Así \(f_p=1_{A_p}-|A_p|/p\), \(1+h_p\in[1/2,3/2]\). Con probabilidad \(1-o(1)\) se tiene simultáneamente \(|\bar\sigma_p|\le1/2\) y \(|\widehat h_p(j)|\le U=10\sqrt{\log n/P}\) para \(j\ne0\). En efecto para coeficientes reales \(v_i\), \(\mathbb E\exp(t\sum v_i\sigma_i)\le\exp(t^2\sum v_i^2/2)\) por la serie de \(\cosh\). Optimizar en \(t\) da probabilidad bilateral \(\le2\exp(-z^2/(2\sum v_i^2))\) al nivel \(z\). Se aplica a las partes real e imaginaria y a la media, y se suma sobre menos de \(n^2\) frecuencias.

Fijemos \(q,L\) y pongamos \(T=2kU<1\). Para un soporte no vacío \(S\), \(s=|S|\le k\), llamamos malas a las frecuencias con todas las coordenadas de \(S\) no nulas y \(K_{q,L}(a)<T^s\). Hay a lo sumo
\[
 M_S L T^s,\qquad M_S=\prod_{p\in S}p. \tag{3}
\]
En efecto, \(q,L\) son coprimos con \(M_S\) para \(n\) grande. La fórmula geométrica da \(K\ge 2\|Lq\xi(a)\|/L\), usando \(|\sin \pi t|\ge2\|t\|\) y acotando el denominador trigonométrico por uno. El teorema chino del resto inyecta \(Lq\xi(a)\) en la malla de paso \(1/M_S\) sin el cero. Contar ambos extremos de esa malla prueba (3).

### 3.2. Corrección compatible de las densidades

Se define \(c_\varnothing=1\) y para coordenadas no nulas en \(S\)
\[
 c_S(a)=-1_{\rm mala}(a)\sum_{A\subsetneq S}c_A(a|_A).
\]
Los coeficientes son reales e invariantes al cambiar simultáneamente todos los signos de frecuencia. Tanto \(|c_S|\) como \(|\sum_{A\subseteq S}c_A|\) están acotados por \((2k)^s\). Por inducción la suma de las cotas de los subconjuntos propios es
\((2k)^s((1+1/(2k))^s-1)<(2k)^s\), y en la frecuencia mala la suma completa es cero.

Sea \(g_\varnothing=1\) y sea \(g_S\) el polinomio de Fourier en \(G_S\) con coeficientes \(c_S(a)\prod_{p\in S}\widehat h_p(a_p)\) en soporte completo y cero en los otros. Es real, con media cero en cada variable si \(S\ne\varnothing\). Definimos las densidades candidatas
\[
 w_I(b)=\sum_{S\subseteq I} g_S(b_S)\prod_{p\in I\setminus S}(1+h_p(b_p)). \tag{4}
\]
Integrar una coordenada elimina los términos que la incluyen en \(S\) y reemplaza su factor restante por uno. Así las densidades tienen integral uno y son compatibles. En una frecuencia de soporte \(S\) el coeficiente es exactamente
\[
 \left(\prod_{p\in S}\widehat h_p(a_p)\right)\sum_{A\subseteq S} c_A(a|_A).
\]
Es cero en las malas y en las demás tiene módulo a lo sumo \(T^s\le K\) bajo el evento de §3.1. Falta asegurar positividad simultánea.

### 3.3. Control uniforme de la corrección

Para \(b_S\) fijo, \(g_S(b_S)\) es multilineal en \(s\) bloques independientes de signos. Por ortogonalidad de los caracteres, para \(j,j'\ne0\),
\(\mathbb E[\widehat h_p(j)\overline{\widehat h_p(j')}]=1_{j=j'}/(16p)\).
Así (3) da, tomando la norma sobre los signos,
\[
 \|g_S(b_S)\|_2 \le (2k)^s\sqrt{L T^s}. \tag{5}
\]
Para todo entero \(r\ge1\) la norma \(2r\) es a lo sumo \((2r)^{s/2}\) veces la norma dos. Para justificarlo, en un bloque real la expansión del momento de una suma de signos solo conserva índices con multiplicidades pares. Contar todos los emparejamientos da a lo sumo \((2r-1)!!(\sum_i v_i^2)^r\). En varios bloques se condiciona en los demás, se aplica esa cota y luego la desigualdad triangular en \(L^r\) a \(\sum_i v_i^2\). La inducción se completa con \(\sum_i\|v_i\|_2^2=\|g_S(b_S)\|_2^2\) por independencia. Los coeficientes multilineales son reales por la simetría anterior.

Tomamos \(r=\lceil10k\log n\rceil\). Por Markov, salvo probabilidad \(2^{-2r}\) por elección, se cumple
\[
 |g_S(b_S)|\le 2(2r)^{s/2}(2k)^s\sqrt{L T^s}.
\]
Hay a lo sumo \(k n^{2k+2}\) elecciones de \(S,b_S,q,L\), por lo que existe una elección común de signos que cumple todas las cotas y las de §3.1. Al dividir (4) por \(\prod_{p\in I}(1+h_p(b_p))\) la diferencia respecto de uno tiene módulo a lo sumo
\[
 2\sqrt L\,\big((1+4k\sqrt{2rT})^k-1\big)
 \ll \sqrt L\, k^3(\log n)^{3/4} P^{-1/4}
 \ll n^{-0.015}(\log n)^{3/4}=o(1).
\]
Aquí \(k^2\sqrt{rT}=O(k^3(\log n)^{3/4}P^{-1/4})=o(1)\), y \(0.06+3/200-0.36/4=-0.015\). Esto demuestra positividad. En una variable \(w_{\{p\}}=1+h_p+o(1)\) uniformemente y
\[
 \mathbb E_{\mu} f_p=\tfrac12\mathbb E_{\rm unif} f_p^2+o(1)
 = (1-\bar\sigma_p^2)/8+o(1)\ge 3/32+o(1).
\]
Se obtienen los dos límites reclamados para los átomos y los conjuntos \(A_p\).

### 3.4. Qué no conserva esta barrera

Las leyes anteriores solo hacen compatibles las proyecciones para cada \(q,L\) fijo. No se exige que las leyes para diferentes longitudes sean segmentos anidados. Ni siquiera en una coordenada se mantiene el soporte exacto de una fila, que tiene \(L<p\) residuos frente a una densidad positiva en todos los residuos de (4). Tampoco se conserva la igualdad de los módulos de Fourier. Por ello el resultado excluye una deducción basada exclusivamente en esas **desigualdades** conjuntas, positividad, marginalización y recorte. Deja libre usar las fases del origen, las traslaciones sucesivas o las restricciones de soporte. La relajación no decide la pregunta sin máscara y por tanto tampoco la más fuerte con máscaras.

### 3.5. Con igualdad se recupera la fila modular

En cambio, si una ley de probabilidad en \(G_I\), para \(I\) no vacío, cumple \(|\widehat\mu|=K_{q,L}\) en todos los caracteres, es la ley uniforme de una traslación de los \(L\) pasos. En efecto, por inversión de Fourier la diferencia de dos muestras independientes tiene la misma ley que la diferencia de dos puntos uniformes e independientes de la fila. Identificando el grupo con \(\mathbb Z/M_I\mathbb Z\) y multiplicando por \(q^{-1}\), todas las diferencias del soporte están en \([-(L-1),L-1]\) módulo \(M_I\). Tras colocar un punto en cero, los demás se representan en ese intervalo. La diferencia de los extremos no excede \(L-1\), ya que es a lo sumo \(2(L-1)\) y \(M_I>3L\). El soporte tiene a lo sumo \(L\) puntos. La probabilidad de diferencia cero vale \(1/L\), de modo que Cauchy fuerza exactamente \(L\) puntos equiprobables. Ocupan todo el intervalo entre extremos.

En particular, las igualdades en parejas, con marginales compatibles, fijan la sincronización de los índices. En cada coordenada el primer residuo de la progresión orientada es único, pues solo él carece de predecesor de paso \(q\) en el soporte. Al proyectar una pareja se recuperan los dos primeros residuos, por lo que la pareja avanza con el mismo índice. También se recupera cada grupo mayor si se tienen todas sus marginales de parejas, porque la igualdad de los índices vale con probabilidad uno. Esto todavía no garantiza que el entero simultáneo dado por el teorema chino para todos los primeros residuos esté en \([1,q]\), que es la restricción de una clase completa en \([1,n]\).

## 4. Control finito

En esta carpeta, ejecutar `python3 verificar.py` y `python3 verificar.py --self-test`. El primer modo dio `CONTROL_OK` con código 0. El segundo omite las correcciones malas unidimensionales y produjo `VIOLATION: anulación de frecuencia ((5, 1),)` con código 10. Se enumeraron además los soportes con un punto en cero y diferencias permitidas para módulos 13, 17, 35, 77 y 143, longitudes de 1 a 6 con tres veces la longitud menor que el módulo y pasos normalizados a uno. Se comprobó el diámetro en los 688 casos resultantes y el inicio único en los de cardinal completo para pasos 1 y 487. Se comprobaron los márgenes racionales, 171 casos por módulo para la identidad del exceso y 385 caracteres de una maqueta de (4) con paso 487, longitud 2 y módulos 5, 7 y 11. En la maqueta se usa \(h_p=(1_{\{0\}}-1/p)/8\), \(T=1/3\) y se borra si la cota inferior racional \(|m-2a|/m\) de \(|\cos(\pi a/m)|\) es menor que \(T^s\), siendo \(a/m=q\xi\bmod 1\). Se certifica positividad por suma absoluta de coeficientes y sesgo en el cero. Es una prueba finita del mecanismo de corrección, independiente de los parámetros asintóticos. La comprobación de ejecución local figura en `gate0_receipt.json`. No hay formalización Lean ni revisión externa de esta nota.
