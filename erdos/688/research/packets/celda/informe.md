# B-98 · Energía de pares en celdas intermedias

Codex-celda, 26 de diciembre de 2026. Argumento escrito para revisión. W sigue abierta.

## Resultado

Tomo las tres bandas de exponentes
\[
 A=(0.370,0.375],\qquad B=(0.460,0.470],\qquad C=(0.480,0.490].
\]
Cada letra designa también los primos de esa banda. Sus masas a,b,c son sumas de inversos y tienen límites positivos por Mertens. Se escoge una clase por primo. Para cada \(p\in B\) se puede dividir \([1,n]\) de distinta manera en intervalos I de longitud al menos H, incluso después de ver las clases. Escribo \(N_p(I)\) para el número de aciertos de p en I y \(E_{p,S}(I)\) para el número de parejas con primera etiqueta p y segunda en S en I, con multiplicidad. Pongo
\[
 V(S)=\frac1n\sum_{p\in B}\sum_I
 |E_{p,S}(I)-sN_p(I)|,\qquad s=\sum_{q\in S}1/q.
\]
Se permiten distintas particiones al tomar supremos. Las estimaciones son uniformes. Reemplazar \(N_p(I)\) por \(|I|/p\) cuesta \(O(s|B|/H)\).

* Para \(H=n^{0.930}\), **incondicionalmente** \(V(C)=o(1)\). Cada pareja individual admite a lo sumo un acierto por celda si las longitudes están entre H y 2H. La discretización desaparece en variación total incluso conservando el primo p.
* Para \(H=n^{0.760}\), con \(w=W/n\) sobre la unión de las bandas, **\(V(C)\ll\sqrt w+o(1)\)**. Aquí incluso los productos mixtos de A y B exceden la celda de longitud 2H. Ambas escalas exceden los productos de dos primos de A.
* Al registrar además un grupo de vecinos q, hay una barrera global. En cada bloque \([Q,2Q)\) de C y fila p, sea \(K=n/(pQ)\). A escala de celda \(pQ/100\), cualquier partición en \(o(K)\) grupos sigue dando variación total despreciable. Con \(O(K)\) grupos la variación puede superar el **90 %** de la masa esperada, incluso con una misma clase cero para todos los primos y grupos por intervalos de q. Para clases arbitrarias basta subdividir además por la posición del primer acierto. La cota inferior persiste con las dos longitudes fijas anteriores.

Los grupos se eligen por fila y bloque, una vez para todas sus celdas. La última afirmación compara la resolución en las etiquetas con el número de repeticiones de cada pareja. No se afirma un umbral óptimo para H fijo mucho menor que pQ.

## 1. Alisado de una fila

En la fila de p escribimos \(x=x_0+pj\), \(0\le j<N=N_p([1,n])=n/p+O(1)\). Cada q de S impone una clase \(r_q\) de j. Sea
\[
 f(j)=\sum_{q\in S}1_{j\equiv r_q\bmod q},\qquad
 F(j)=L^{-1}\sum_{t=0}^{L-1}f(j+t)-s,
\]
extendiendo las clases a todos los enteros. Para cualquier partición de la fila en intervalos de al menos J índices, \(1\le L\le J\),
\[
 \frac1N\sum_I\left|\sum_{j\in I}(f(j)-s)\right|
 \le 2\left(\frac1N\sum_{j<N,\ j\ge0}|F(j)|^2\right)^{1/2}
 +2sL/J+\frac{\#S}N. \tag{1}
\]
En efecto, para cada déficit se alisa solo en los primeros \(|I|-L+1\) índices. Por positividad se cuenta a lo sumo la masa original y la referencia pierde a lo sumo \(s(L-1)\). Se suman los déficits y se usa que el exceso total menos el déficit total tiene módulo a lo sumo \(\#S\). Esto evita cualquier supuesto en los bordes seleccionados.

Para las frecuencias \(h/q\) no nulas, con representantes de módulo a lo sumo \(q/2\), los coeficientes de F tienen módulo
\[
 |u_{q,h}|\le q^{-1}\min(1,q/(2L|h|)),\qquad
 \sum_{q,h}|u_{q,h}|^2\le s/L.
\]
La segunda cota es Parseval módulo q para \(L\le q\). En general, si \(L=kq+r\), al restar la media solo queda el resto de r términos dividido por L, con energía \(r(1-r/q)/(qL^2)\le1/(qL)\).

Usaremos la siguiente forma elemental de la criba grande. Si las frecuencias tienen distancia circular al menos \(1/R\), la media cuadrática sobre N índices es
\[
 \ll (1+R/N)\sum |u|^2. \tag{2}
\]
En efecto se mayoriza la suma por el doble de la suma ponderada por \((1-|j|/(2N))_+\) sobre los enteros. Tras dividir por N, el núcleo geométrico al cuadrado es \(\ll\min(1,(N\|t\|)^{-2})\), donde \(\|t\|\) es la distancia al entero. En cada fila de la matriz la suma de módulos es \(O(1+R/N)\) por separación. Basta \(2|uv|\le |u|^2+|v|^2\).

Para \(q\le n^v\) se toma \(R=n^{2v}\) por fracciones reducidas. Con \(J=\lfloor H/p\rfloor\), \(L=\lfloor n^{-0.003}J\rfloor\), la media cuadrática de (1) es
\[
 \ll s\, n^{0.003}\left(p/H+p^2 n^{2v}/(nH)\right).
\]
Para C y H grande el segundo exponente total es a lo sumo \(-0.007\), para A y H pequeña a lo sumo \(-0.067\). Multiplicando (1) por \(N/n\) y sumando resulta la afirmación incondicional para C y \(V(A)=o(1)\) a escala pequeña. Esta última estimación vale para la partición de C que se desee contrastar.

## 2. Transferencia a la escala pequeña

Escribo \(D_S=U_S+G_S\) con \(U_S=1_{D_S>0}\). Por recuento en pasos qr y \(G_S^2=D_S(D_S-1)-G_S\),
\[
 \mathbb E G_S^2\le s^2+O(n^{-0.02}),\qquad
 \mathbb E G_A G_C\ge ac-O(n^{-0.02})-3w.
\]
En la segunda desigualdad se quitan de \(D_A D_C\) los dos términos mixtos y \(U_AU_C\), cada uno a lo sumo G. Así \(\|G_A/a-G_C/c\|_2\ll\sqrt w+n^{-0.01}\). Además \(D_BU_A,D_BU_C\le G\) por disjunción de etiquetas y \(\|D_B\|_2=O(1)\) por el recuento de pares. Entonces
\[
 \frac{V(C)}c\le \frac{V(A)}a+
 \mathbb E D_B |D_C/c-D_A/a|\le \frac{V(A)}a+O(\sqrt w+n^{-0.01}).
\]
Aquí \(w=O(1)\). El valor absoluto se toma **antes** de sumar las filas e intervalos. También se puede restringir a subfamilias disjuntas de intervalos de longitud mínima H dentro de una fila, usando en (1) una partición completa o controlando los excesos por el complemento. Para evitar depender de la longitud de los huecos, se puede alisar cada exceso sobre el intervalo extendido L−1 índices hacia la izquierda. Cada índice tiene multiplicidad a lo sumo dos y (2) vale en el tramo extendido de longitud \(N+L\). El mismo argumento se aplica al resto de estimaciones para particiones completas.

## 3. Resolución de las etiquetas a escala proporcional al producto

Partimos C en bloques diádicos \(C_Q=C\cap[Q,2Q)\), \(Q=2^k\), con masa \(s_Q\). Para cada p,Q se divide \(C_Q\) en \(M_{pQ}\) grupos S y se suma en V sobre Q y S, cada vez con su masa s. Se usan intervalos de fila de longitud al menos \(J=\lfloor Q/100\rfloor\), incluso distintos para cada S. Esto equivale a celdas de orden pQ o mayores en la variable x. Si \(\max_{p,Q} M_{pQ}/K\to0\), afirmo que la suma normalizada tiende a cero para todas las clases.

Fijo primero \(0<\varepsilon<1/200\) y tomo \(L=\lfloor\varepsilon Q\rfloor\). Dado un corte T, los armónicos \(|h|>T\) se estiman con (2) y \(R=4Q^2\). Como \(Q^2/N\gg1\), su energía es
\[
 \ll_\varepsilon (Q^2/N)\#S/(Q^2 T)\ll_\varepsilon s/(KT).
\]
Para absorber el logaritmo al sumar grupos usamos **\(T=\lceil(\log n)^2\rceil\)**. Para los armónicos restantes se aplica el mismo núcleo de (2) por armónico, con una cota local más fina que se demuestra a continuación.

Para cada \(1\le |h|\le T\) **por separado**, las frecuencias \(h/q\) en un intervalo de longitud \(1/N\) proceden de un intervalo de q de longitud a lo sumo \(Y=4Q^2/(N|h|)\). Este Y excede \(n^{0.40}\) para n grande. Hay \(O(Y/\log n)\) primos en tal intervalo por la cuenta elemental de abajo. Agrupando en coronas de anchura \(1/N\), la suma de módulos del núcleo por fila es \(O(Y/\log n)\). Por tanto la energía de ese h es
\[
 \ll_\varepsilon \frac{Q^2}{N|h|\log n}\frac{\#S}{Q^2 h^2}
 \ll_\varepsilon \frac{s}{K\log n\,|h|^3}.
\]
Se suman las normas mediante \(\sum h^{-3/2}<\infty\) y se añade la cola. Resulta una norma de F de orden a lo sumo \(O_\varepsilon(\sqrt{s/(K\log n)})\). Por (1) y Cauchy, el error por fila dividido por N, sumado sobre los grupos del bloque, es
\[
 \ll_\varepsilon \sqrt{\frac{M_{pQ}s_Q}{K\log n}}
 +O(\varepsilon s_Q+\#C_Q/N).
\]
Al sumar en Q se usa que hay \(O(\log n)\) bloques y masa total acotada. El término de redondeo suma \(O(n^{-0.04})\). Se pondera por \(N/n\), se suma en p, se toma límite superior y después \(\varepsilon\downarrow0\). El coeficiente de \(\varepsilon s_Q\) es absoluto.

**Cuenta auxiliar.** Para el intervalo de longitud Y basta cribar hasta \(z=\lfloor Y^{1/10}\rfloor\), menor que Q. Tomamos índices libres de cuadrados \(d\le z\). Sean \(H_z=\sum_{r\le z}\mu^2(r)/\varphi(r)\), \(y_r=\mu(r)/(H_z\varphi(r))\) en esos índices y
\[
 \lambda_d=d\sum_{d\mid r,\ r\le z}^{*}\mu(r/d)y_r.
\]
El asterisco restringe a libres de cuadrados. Por inversión \(\lambda_1=1\) y \(\sum_{r\mid d}^{*}\lambda_d/d=y_r\), con d hasta z. La suma de \((\sum_{d\mid x}^{*}\lambda_d)^2\) sobre el intervalo mayoriza el número de primos mayores que z. Al expandir y contar múltiplos se obtiene
\[
 Y\sum_r^{*}\varphi(r)y_r^2+O(z^4)=Y/H_z+O(z^4),
\]
pues \(1/[d,e]=(d,e)/(de)\), \((d,e)=\sum_{r\mid(d,e)}\varphi(r)\) y \(|\lambda_d|\le z\). Finalmente \(H_z\gg\log z\) por la descomposición única de cada entero en un libre de cuadrados por un cuadrado y la suma convergente de inversos de cuadrados. Esto justifica el ahorro uniforme usado arriba.

## 4. Saturación con clases reales en todas las filas

Trabajamos en índices j de cada fila p. Primero elegimos **todas las clases cero** y ahora numeramos la fila desde 1, con \(x=pj\). Para cada Q se corta el intervalo de q en trozos de anchura \(Q/(100K)\). Hay a lo sumo \(100K+1\) trozos. En cada uno, para un mismo k, todos los aciertos \(j=kq\) están en un intervalo de longitud a lo sumo \(Q/100\), pues \(k\le K\). Se usan particiones con celdas de a lo sumo \(2Q/100\) índices, por ejemplo J índices con el último resto añadido a la celda anterior. Las celdas que ven algún acierto de ese grupo ocupan en conjunto a lo sumo
\[
 (K+1)(Q/100+4Q/100+2)<N/10
\]
para n grande. En el complemento la discrepancia absoluta es exactamente s por índice. La misma prueba sirve para celdas comunes en x de longitudes entre H y 2H para cualquiera de las dos H anteriores, pues \(H/(pQ)=o(1)\). Incluso pueden usarse trozos comunes para todos los p tomando la anchura correspondiente al mínimo p, a costa de reemplazar K por su máximo en la banda.

Para clases arbitrarias numeramos desde cero. Subdividimos cada trozo según \(\lfloor100r_q/Q\rfloor\), con \(0\le r_q<q\), a lo sumo 200 posibilidades. Ahora \(j=r_q+kq\) y \(k\le K+1\). El diámetro por k es a lo sumo \((2+1/K)Q/100\). Aun añadiendo las dos celdas de borde, el soporte ocupa menos de \(N/10\) uniformemente, dado que K tiende a infinito. Las subdivisiones son propias de p pero siguen siendo fijas a través de todas sus celdas. La masa de referencia total es \(\sum_p Nc/n=bc+o(1)\). Los déficits solos dan al menos \(0.9bc-o(1)\) y la variación absoluta al menos \(1.8bc-o(1)\), por el redondeo total \(O(|B||C|/n)\).

En particular, a escala \(n^{0.930}\) se tiene en las **mismas celdas** un error agregado despreciable si se olvida el grupo y uno de orden constante si se registra. Esta discrepancia tampoco puede atribuirse a pocas celdas excepcionales, pues los déficits se miden con la referencia uniforme. El ejemplo centrado tiene pérdida lineal, ya que cada entero positivo admite a lo sumo dos divisores primos de las bandas y hay masa positiva de parejas. La versión con subdivisión por fase se aplica también a cualquier hipotética asignación de pérdida sublineal. La transferencia del §2 controla una banda fija. Aplicarla a cada grupo diminuto con su normalización y sumar no conserva su error. Así queda localizado un obstáculo a deducir W de la mera retícula de pares.

## 5. Alcance y control

El argumento no requiere FA ni una hipótesis de cobertura. Es una propuesta escrita sin revisión independiente, sin auditoría global, sin Lean ni lean_gate. No resuelve las preguntas I o II.

En este directorio, `python3 -B verificar.py` dio `CONTROL_OK` con 43292 grupos contados con sus configuraciones y 945 pruebas de transporte y 132 controles auxiliares. Estos últimos comprueban la forma cuadrática de criba y su redondeo en cuatro intervalos por cada corte 2, 5, 10, 25 y 50, además de la energía de las clases para cada primo impar menor que 60 y siete longitudes. Para \(n=10^{12}\) se recorren los primos de [350000,350200) y [524288,554288), en dos asignaciones y con dos longitudes. Son pruebas de la geometría finita de §4 en primos interiores a la banda general, sin exigir los exponentes particulares de B y C. El máximo soporte relativo observado fue 73388/2856433, aproximadamente 0,02569. Se comprueba también la comparación triangular en filas de 5 con vecinos 3 y 7 para todos los residuos, tres n y tres tamaños de celda, con la cota de déficits de (1) antes de Cauchy. El control `--self-test` impone soporte vacío y dio código 10 con `VIOLATION: soporte 350003 (0, 0) 5242 13105/1428559`. El recibo local de `packet_gate.py run` pasó con límites de diez segundos y 2 GB. Estos controles no certifican los límites asintóticos ni la estimación de Fourier.
