# B-379 · Qué parte de los dos extremos se puede controlar por el orden

Trabajo B, Codex, 28 de diciembre de 2026. Sesión autorizada de 13:09 a 13:39 UTC. Prueba escrita de autor. Referencia `3942057e286418fa33e8a103fe26bdd4561d9850`, versiones `179/16/368`. Dominio y pregunta (B) de `docs/estrategia-2026-12-28/ensayo.md`, SHA-256 `539a7ec9e39bc5caaa538c154c5d2ffc973bb65ab020f18d642cd8fc3f281715`. Las rutas parten de la raíz del proyecto.

**Resultado.** No he obtenido el ahorro fijo de (B). Hay un control uniforme del orden de los saltos y sus acarreos en una partición de cada tramo en \(\lfloor n^{0.02}\rfloor\) partes, incluso en pesos que dependen de los dos tramos enlazados. El coste real del centrado en la pregunta es \(o(n/\log n)\) sin tasa supuesta de desperdicio. La parte de las marcas que sigue pendiente es su fluctuación dentro de cada parte de longitud \(n^{0.843+o(1)}\). Una expansión exacta de esta fluctuación conserva los dos extremos y todos los residuos, pero si se acaba tomando valores absolutos de sus coeficientes el coste es prohibitivo incluso tras sumar en todos los pasos. El §4 localiza la obstrucción en los coeficientes con exactamente tres primos activos.

## 1. Régimen y cantidades

En \(I=\{1,\ldots,n\}\) sean \(P,Q_1\) los primos de exponentes \((0.368,0.369]\) y \((0.490,0.493]\), y \(S\) los primos en \((R,2R]\), con \(R=n^{0.4975}\). Una clase por primo, arbitraria. Se escribe \(a_p,a_q,b_r\) para los residuos con \(p\in P,q\in Q_1,r\in S\). Las letras \(D_A,s_A\) denotan grado y suma de recíprocos de una familia \(A\). Usaré Mertens y el teorema de los números primos como en el diseño. En particular \(s_P,s_1=s_{Q_1}\) tienden a constantes positivas, \(s_1\to\log(0.493/0.490)\), \(\#S\asymp R/\log n\), \(s_S\asymp1/\log n\). Denoto \(T_0=n s_Ps_S\).

Los tramos completos son \(J_j=jL+[1,L]\), \(L=\lfloor n^{0.863}\rfloor\), \(0\le j<M=\lfloor n/L\rfloor\). Las marcas son \(H=\{D_{Q_1}>K\}\) con \(K\ge2\) fijo. Sea \(h_{p,J}\) la fracción de marcas entre los sitios de la clase de \(p\) en \(J\). Por recuento en cada progresión de paso \(pq\),
\[
 h_{p,J}\le\frac{(L/p)s_1+\#Q_1}{(K+1)(L/p-1)}\le \frac{s_1+o(1)}{K+1}<1/2.
\]
El último paso usa \(p\#Q_1/L\ll n^{-0.001}\). Así \(g_{p,J}=(1_H-h_{p,J})/(1-h_{p,J})\) tiene módulo a lo sumo uno.

Una transición es \((p,r,x,y)\), donde \(x\) está en las clases de \(p,r\), \(y=x+pr\) y ambos están en tramos completos. El conjunto \(\mathcal E\) de las admitidas exige además que los dos tramos sean buenos en el sentido del ensayo, con el mismo \(r,b_r\). Para cada elección del vector \(b=(b_r)\), escribo \(U(b)\) para la suma de \(g_{p,J}(x)g_{p,J'}(y)\) en \(\mathcal E\) y \(C(b)\) para el número de estas transiciones con ambos extremos marcados. La suma de los máximos en (B) es \(\max_b U(b)\), pues cada puerta de tramo solo consulta su propia columna \(r,b_r\). Siempre hay a lo sumo \(T_0\) transiciones, contando por progresiones de paso \(pr\).

## 2. El acarreo y las dos posiciones internas

Pongo \(B=\lfloor n^{0.02}\rfloor\) y \(I_i=(i/B,(i+1)/B]\), \(0\le i<B\). Para \(x=jL+t\) con \(1\le t\le L\), la parte interna \(i\) se lee en \(t/L\in I_i\). Se permiten también \(B=1\) o cualquier entero intermedio.

**Lema.** Para \(p\) fijo, elegir pesos complejos \(|w_{j,d,e,i,i'}|\le1\) para todos los tramos, enteros \(d\), acarreos \(e\in\{0,1\}\) y partes internas \(i,i'\). Pueden depender de \(p\) y de las clases de \(P,Q_1\). Son los mismos para todos los \(r\), salvo los índices mostrados. Para cada \(r\) escribir
\[
 d+\tau=pr/L,\quad d=\lfloor pr/L\rfloor,\quad
 \lambda_r=L/(pr),\qquad \lambda=L/(pR).
\]
En la transición se tiene \(e=1_{\{t/L+\tau>1\}}\), \(j'=j+d+e\) y \(t'/L=t/L+\tau-e\). Defino
\[
 l_{e,i,i'}(\tau)=|I_i\cap (I_{i'}-\tau+e)|.
\]
Es longitud real. Sea \(A_{r,b}(w)\) la suma de esos pesos en **todas** las transiciones de \(p,r,b\) con tramos completos, antes de exigir tramos buenos. Entonces
\[
 \frac1{\#S}\sum_{r\in S}\max_b
 \left| A_{r,b}(w)-
  \lambda_r \sum_{\substack{j,e,i,i'\\
                     0\le j< M,\ j+d+e<M}}
                  w_{j,d,e,i,i'}\, l_{e,i,i'}(\tau) \right|
 \ll n^{-0.05} B^2 M\lambda .                                      \tag{1}
\]
En la suma interior \(d\) toma un solo valor. Una visita aislada en el tramo \(j\), sin exigir \(y\), cumple la misma estimación con un solo índice \(i\), longitud \(1/B\), sin \(d,e\), y coste \(B\) en lugar de \(B^2\).

**Demostración.** Sea \(x_0\) un representante del cruce módulo \(pr\). En cada tramo, el primer sitio congruente después de \(jL\) está a distancia \(pr\,u_j\), donde
\[
 u_j=\{x_0/(pr)-j\lambda_r\}_{(0,1]}
\]
usa el representante uno para el cero. Como \(pr>L\), hay a lo sumo una visita. Para los índices fijados, el test sobre \(u_j\) es pertenecer al intervalo \(\lambda_r(I_i\cap(I_{i'}-\tau+e))\). Se anulan en el peso los términos con \(j+d+e\ge M\). La dependencia en \(b\) es solo el origen de la rotación. Si el tramo de destino o las clases de \(Q_1\) se utilizaran para escoger un peso arbitrario distinto por cada \(r,b\), este paso ya no bastaría.


Para un intervalo circular de longitud \(l\), una fase inicial libre y pesos reales \(0\le c_j\le1\), el valor absoluto de la diferencia entre la cuenta ponderada y \(l\sum c_j\) es
\[
 \ll M n^{-0.06}+\sum_{1\le k\le n^{0.12}}\frac{|F(k\lambda_r)|}{k},
 \qquad F(v)=\sum_{j=0}^{M-1} c_j e^{2\pi i jv}.                       \tag{2}
\]
Para comprobarlo, ensanchar o contraer el intervalo en \(n^{-0.06}\) por cada extremo y convolucionar con el núcleo de Fejér \(m^{-1}|\sum_{0\le h<m}e^{2\pi i hv}|^2\), \(m=\lfloor n^{0.12}\rfloor\). Se permiten el círculo entero y el vacío. La masa fuera de distancia \(n^{-0.06}\) es \(O(n^{0.06}/m)\) por la cota \(1/(4m\|v\|^2)\). La longitud varía en \(O(n^{-0.06})\) y un coeficiente de orden \(k\ne0\) mide como máximo \(1/(\pi|k|)\). Esto da las dos desigualdades, incluidos los extremos del intervalo. Se descomponen los pesos complejos en cuatro partes no negativas.

Para cada \(k\) y cada \(F\) fijo de estos, los números reales \(k\lambda_r\) están en un intervalo de longitud \(O(k\lambda)\) y a distancia mutua al menos \(k\lambda/(4R)\) por su fórmula. Partiendo el intervalo en \(O(1+k\lambda)\) intervalos de longitud a lo sumo \(1/2\), resulta
\[
 \sum_{r\in S}|F(k\lambda_r)|^2
 \ll(1+k\lambda)(M+R/(k\lambda))M
 \ll R M(1+1/(k\lambda)).                                            \tag{3}
\]
En cada intervalo se usan arcos disjuntos de longitud \(k\lambda/(8R)\) en el círculo. El valor central de \(|F|^2\) no supera su media en el arco más la integral allí de \(2|FF'|\). Se suma y se aplica Parseval. La última desigualdad usa \(k\le n^{0.12}\), \(M\ll n^{0.137}\), \(R=n^{0.4975}\) y \(\lambda\ll n^{-0.0025}\).

Para los pesos que cambian con \(d\), se suman los cuadrados de (3) sobre \(O(1/\lambda)\) polinomios posibles, usando la cota de cada uno en todo \(S\). Por Cauchy, el segundo sumando de (2), en media sobre \(r\), queda acotado por
\[
 \ll\sqrt{M\log n/\lambda}\;(\log n+\lambda^{-1/2}).
\]
Como \(n^{-0.0035}\ll\lambda\ll n^{-0.0025}\), esto y el primer sumando son \(O(n^{-0.05}M\lambda)\). Se suma sobre los dos acarreos y las \(B^2\) parejas internas. Para una sola visita se usa el intervalo \(\lambda_r I_i\). Queda probado (1). El máximo de la estimación auxiliar puede tomarse incluso por \(p\), porque la cota no usa la fase inicial. Al aplicarla a (B) se sigue usando **el mismo** \(b_r\) para todas las filas. El lema por sí solo no explota la restricción entre distintos \(p\).


## 3. Qué queda de la suma firmada

Pongo \(W=W_{P\cup Q_1}\). La visita aislada del lema da, para \(v_{p,j,i}\in[0,1]\) independientes de \(r,b\), la estimación
\[
 \sum_{p,r}\sum_{\text{visitas en tramos completos}} v_{p,j,i}
 =
 s_S\sum_{p\in P}\frac L{pB}\sum_{j,i}v_{p,j,i}
 +O(n^{-0.05} B T_0).                                                \tag{4}
\]
En la izquierda se cuenta cada sitio con sus etiquetas. El error sale de \(\#S M\lambda\ll n s_S/p\). Vale a la vez para todas las elecciones de \(b\).

En cada parte interna tomar como peso la proporción \(h_{p,j,i}\) de marcas entre los sitios de la clase de \(p\) en ella. Esa clase tiene \(L/(pB)+O(1)\) sitios allí y \(pB/L\ll n^{-0.474}\). En consecuencia el término principal de (4) no supera
\[
 (1+o(1))s_S\sum_{x\in H}D_P(x)\le(1+o(1))s_S W .
\]
En efecto, en \(H\) ya está presente al menos una etiqueta de \(Q_1\). Esto sirve también con \(B=1\) para \(h_{p,J}\). Como cada extremo se puede cobrar a lo sumo dos veces, los mismos topes con factor dos sirven después de exigir tramos buenos, aun elegidos según los datos. Solo se está quitando de una suma de **pesos no negativos**.

Por tanto, con \(B=\lfloor n^{0.02}\rfloor\) y \(W=o(n)\), si \(x,y\) están en \(j,i\) y \(j',i'\), respectivamente,
\[
 \begin{split}
 U(b)&=C(b)+O(s_S W+n^{-0.05}T_0),\\
 U(b)&=\sum_{\mathcal E}
 (1_H(x)-h_{p,j,i})(1_H(y)-h_{p,j',i'})
       +O(s_S W+n^{-0.03}T_0).                                      \tag{5}
 \end{split}
\]
Para la primera igualdad, \(|g_{p,J}-1_H|\le 2h_{p,J}\). En la segunda no se divide por \(1-h_{p,j,i}\), que sí podría anularse. Todos los factores tienen módulo a lo sumo uno. Los errores son \(o(n/\log n)\) sin necesidad de \(W=o(n/\log n)\). Son uniformes en el vector entero de residuos y permiten tomar el máximo al final.


**Los dos acarreos tienen masa.** Antes de comprobar los tramos buenos, cada valor de \(e\) pesa \((1/2+o(1))T_0\), uniformemente en \(b\). Por (1) con \(B=1\), basta promediar \(\tau\) o \(1-\tau\) con pesos \(n/(pr)\). El coste de sustituir \(M-d-e\) por \(n/L\) es \(O(1)\) por pareja y \(\#P\,\#S=o(T_0)\). Para cada entero fijo \(k>0\), en un bloque \(X<p\le2X\) de \(P\), aun parcial en un extremo, se tiene
\[
 \left|\sum_p\frac1p\sum_{r\in S}\frac{e^{2\pi i kpr/L}}r\right|
 \ll_k \sqrt{\frac{X+L}{XR}}.
\]
En efecto, se aplica Cauchy en \(p\), se completa esa suma de cuadrados sobre todos los enteros del bloque y se usa la misma cota de arcos que en (3), por dualidad, sobre los puntos \(kr/L\), separados por al menos \(1/L\) y dentro de un semicírculo. La suma de \(1/r^2\) es \(O(1/R)\). Hay \(O(\log n)\) bloques con \(X\ge n^{0.368}/2\), así que el total es \(O_k(n^{-0.00125}\log n)=o(s_Ps_S)\). Los coeficientes negativos se tratan por conjugación. Se sigue el promedio de \(\tau\) por el criterio de Weyl, o mayorando y minorando la función parte fraccionaria por funciones continuas periódicas con integrales arbitrariamente próximas a \(1/2\), y aproximándolas por polinomios trigonométricos.

Esta conclusión mide la capacidad de cada tipo de salto. Todavía sería posible que ambos tipos enlazaran casi siempre marcas. La estimación (1) exige pesos fijos una vez dados los índices indicados. Una parte interna tiene longitud \(n^{0.843+o(1)}\), y las posiciones exactas dentro de ella no se pueden reemplazar gratuitamente por su media.


## 4. Al recuperar las posiciones exactas, qué paso falla

Se puede desarrollar el indicador de marca en los caracteres de los residuos de \(Q_1\). Pregunté si, después de conservar el orden real de todas las transiciones y sumar primero en **todos** los \(p,r,x\), bastaría tomar valores absolutos de los coeficientes restantes. Hay una obstrucción que usa solo los de soporte exactamente tres. Para las demás formas de aprovechar cancelación el problema queda abierto.

Fijar todos los datos de una asignación, incluidos \(b_r\), \(\mathcal E\) y las proporciones locales de (5). En el grupo \(G=\prod_{q\in Q_1}\mathbb Z/q\mathbb Z\) escribir
\[
 M_z(v)=1_{\{\sum_{q\in Q_1}1_{z_q\equiv v\bmod q}>K\}},\qquad
 F(z)=\sum_{\mathcal E} c_{p,r,x}\,
        (M_z(x)-a_{p,r,x})(M_z(y)-a'_{p,r,x}).
\]
Los coeficientes son fijos y cumplen \(1\le c_{p,r,x}\le4\), \(0\le a_{p,r,x},a'_{p,r,x}\le1\). Esta notación local para \(a,a'\) no modifica los residuos \(a_p,a_q\). Para \(a=h_{p,J},a'=h_{p,J'}\) y \(c=((1-a)(1-a'))^{-1}\), el valor en \(z=(a_q)\) es **exactamente** \(U(b)\). Para \(c=1\) y las medias de las partes internas se obtiene la suma de la segunda línea de (5). Se congelan las puertas y los pesos cuando se desarrolla la función de \(z\). No se afirma que al cambiar de asignación deban mantenerse los mismos pesos.

**Obstrucción.** Si \(\#\mathcal E\ge\gamma T_0\) para cualquier \(\gamma>0\) fijo, con \(\widehat F\) normalizada por la media de \(G\), se cumple
\[
 \sum_{\xi:\,|\operatorname{supp}\xi|=3}|\widehat F(\xi)|
 \ge (\kappa_K-o(1))\binom{\#Q_1}{3},\qquad
 \kappa_K=e^{-2s}\frac{s^{2K-1}}{K!(K-1)!}\left(1-\frac{s}{K}\right)>0,
 \quad s=\log(0.493/0.490).                                          \tag{6}
\]
El miembro derecho tiene orden \(n^{1.479}/\log^3 n\), muy superior a \(T_0\). Las puertas pueden seleccionar una subfamilia arbitraria con esa masa. La hipótesis de masa es necesaria para el caso de interés, pues \(U(b)\le\#\mathcal E\).


### 4.1. Una transición con grados moderados

Por el resto chino \(\sum D_S^2=O(n)\). Se tiene \(\sum D_P^3\ll n+n^{1.107}\) porque dos clases distintas cuestan \(n/(pp')+O(1)\), y tres clases distintas coinciden a lo sumo en un sitio por \(3\cdot0.368>1\). Por Cauchy,
\[
 \sum_{D_P>n^{0.12}}D_P D_S
 \le (n^{-0.12}\sum D_P^3\sum D_S^2)^{1/2}
 \ll n^{0.9935}.
\]
En \(D_P\le n^{0.12},D_S>n^{0.25}\), la misma cuenta de visitas cuesta a lo sumo \(n^{-0.13}\sum D_S^2\). Todo extremo puede ser inicial y final a lo sumo una vez por pareja. Las exclusiones cuestan \(o(T_0)\), así que hay una transición de referencia \(x_0,y_0=x_0+p_0r_0\) en \(\mathcal E\) con \(D_P D_S\le n^{0.37}\) en cada extremo. Ningún primo de \(Q_1\) divide \(y_0-x_0\).

### 4.2. Proyección sobre tres etiquetas

Sean \(A=\{q_1,q_2,q_3\}\subset Q_1\), \(E_q\) la media en la coordenada \(q\) y
\[
 P_A=\prod_{q\in A}(1-E_q)\prod_{q\notin A} E_q.
\]
En los caracteres esta es exactamente la proyección a soporte \(A\). Para una transición \(x,y\), los dos restos de cada \(q\) son distintos ya que \(q\nmid pr\). Si los residuos de \(Q_1\setminus A\) se distribuyen uniformemente, sean \(X,Y\) los números de sus aciertos en \(x,y\). Se tiene
\[
 \mathbb E\,u^X v^Y=\prod_{q\notin A}\left(1+\frac{u+v-2}{q}\right).
\]
El producto es sobre \(Q_1\setminus A\). Tiende a \(e^{s(u+v-2)}\) uniformemente en \(|u|,|v|\le1\) y en \(A\), por \(\sum 1/q^2=o(1)\). Convergen los coeficientes fijos por integración sobre los círculos unitarios.


Sea \(h(t)=1_{t>K}\), \(\Delta h(t)=h(t+1)-h(t)\). La contribución de la transición a \(P_A F\) es
\[
 c\sum_{\sigma:A\to\{x,y\}}
    \mathbb E\big[\Delta^{d}(h-a)(X)\Delta^{3-d}(h-a')(Y)\big]
    \prod_{q\in A}\big(1_{z_q\equiv\sigma(q)\bmod q}-1/q\big),\quad
 d=\#\sigma^{-1}(x).                                                \tag{7}
\]
En efecto, para cada \(q\) se opera sobre los dos contadores mediante la identidad más el indicador del acierto en \(x\) multiplicado por la diferencia en \(X\), más el análogo en \(y\). No hay cuarto caso de doble acierto. Al desarrollar, \(1-E_q\) exige que intervenga esa etiqueta y centra el indicador correspondiente.

Los coeficientes exteriores al producto son acotados absolutamente. Si \(d=1\) la esperanza es
\[
 \Pr(X=K,Y=K-1)-\Pr(X=K,Y=K)=\kappa_K+o(1),
\]
ya que \(\Delta h(t)=1_{t=K}\). El caso \(d=2\) es simétrico. En ambos, las constantes sustraídas por el centrado desaparecen y \(c\ge1\). El signo positivo es uniforme para todo \(n\) suficientemente grande dependiendo de \(K\).

### 4.3. Inversión en vez de contar trayectorias por separado

Tomar una terna ordenada de etiquetas distintas uniformemente. Evaluar (7) en \(z_{q_1}=x_0\bmod q_1\) y \(z_{q_i}=y_0\bmod q_i\) para \(i=2,3\). En cada producto expandido, llamo término completo al de tres indicadores.

En los términos completos con \(d=1,2\) todas las contribuciones son no negativas. La propia transición de referencia aporta al menos \(\kappa_K-o(1)\). Para \(d=0,3\) haría falta algún entero \(v\in I\) con \(v\equiv y_0\bmod q_2 q_3\) y \(v\equiv x_0\bmod q_1\). Fijados \(q_2,q_3\), hay a lo sumo \(1+n^{0.02}\) candidatos por la primera condición, todos distintos de \(x_0\). Cada diferencia \(v-x_0\) admite a lo sumo dos divisores primos de \(Q_1\). Se descarta así solo una fracción \(o(1)\) de las ternas.


En los términos con \(k\le2\) indicadores, los otros \(3-k\) factores cuestan a lo sumo \(n^{-0.49(3-k)}\). Hay \(O(n^{0.37})\) transiciones con algún extremo igual en los enteros a \(x_0\) o \(y_0\), por §4.1. En las demás, cada indicador pide un divisor primo de una diferencia fija no nula y cada uno tiene a lo sumo dos posibilidades. La media del coste absoluto total de estos términos sobre las ternas ordenadas, escribiendo \(N=\#Q_1\), es por tanto
\[
 \ll\sum_{k=0}^2 n^{-0.49(3-k)}
             (n^{0.37}+n N^{-k})=o(1).
\]
Esto incluye la expansión completa de todos los signos de (7), sin suponer independencia de las diferencias. Por inversión, la suma de módulos de los coeficientes con soporte \(A\) domina \(|P_A F(z_A)|\). Promediar sobre las ternas ordenadas y multiplicar por \(\binom N3\) demuestra (6). Los seis órdenes cuentan el mismo soporte con el mismo peso. El argumento no elige \(b\) de nuevo al pasar de una frecuencia a otra.

**Alcance del fallo.** El sobrecoste aparece al pasar de la fase real de cada coeficiente a su módulo. La evaluación en §4.3 es solo un certificado de la norma, con residuos que pueden variar entre soportes. No dice que una única asignación real produzca esas contribuciones. Tampoco descarta acotar una suma después de reunir los caracteres con las fases de las clases, ni tratar las puertas y proporciones como funciones de los residuos en una expansión diferente. Ni siquiera se necesita el supuesto \(W=o(n)\) para (6).


## 5. Comprobaciones y decisión

En `control.py`, con Python 3 normal y con `python3 -O`, se contrastaron el avance de los índices y la proyección (7) por recuentos enteros independientes de sus expansiones. Los ejemplos se escogieron para las identidades finitas, fuera de las franjas asintóticas. Hay 9.420 saltos, de ellos 259 con algún extremo en el último sitio de un tramo. Para (7), se compara la proyección por promedios sucesivos en \(3,5,7\) con las ocho asignaciones a los dos extremos tras integrar en \(11,13,17\), con \(K=2\). Se quitan los divisores comunes de normalización. En el caso alterado cambia el signo del coeficiente mixto con \(d=1\).

~~~text
python3 control.py
python3 -O control.py
CONTROL_OK saltos (9420, (3328, 6092), 259) proyección (255255, 105, (72, 72, 72))
python3 control.py --self-test
python3 -O control.py --self-test
VIOLATION: proyección sobre tres etiquetas
~~~

El código de salida fue 0 en ambos positivos y 10 en ambos alterados. SHA-256 de `control.py`, `780cb57b1be5f2636dc6157ec455f4539e1ac2701faa493f5dfac97267a697ca`. En la copia común `0d26ba1b93d78bc366e59849f1e552ef3e2fff73`, versiones `179/16/369`, pasaron `git diff --check` y `python3 -B tools/check_public.py`. El control público de esa copia aún no incluía la entrega aislada. El texto del ensayo citado conserva la huella de partida. La lectura de los antecedentes históricos fue parcial. Los lemas de esta entrega se prueban aquí y no dependen de informes sin revisión. No se ejecutó Lean.

**Decisión.** Los controles de acarreos y del coste de los promedios no dan una cota para la suma de las fluctuaciones de (5). La obstrucción (6) impide pagarlas por la norma absoluta descrita. La desigualdad (B) queda abierta y la cota general permanece en \(1/e\). Recomiendo cerrar el ensayo. La cancelación entre fases de los residuos reales tendría que recibir una estimación propia para plantear otra intervención. No se inicia aquí.
