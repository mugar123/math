# B-295 · Aproximación acotada en cuatro coordenadas y coste de los sitios múltiples

Orquestador, producción `rango_producto`, lote 166. 27 de diciembre de 2026 UTC. Base de reserva `3eb74669bc08e36430e351c5d5a2d3deffb083a8`, copia `579b4fe8b21c3d67b7bd77260e3a3c7931c3e6e4`, versiones 107/13/214. Prueba escrita. Esta edición aplica las correcciones de normalización de la [revisión independiente](../../reviews/lectura_matriz/informe.md) en los §§6.1 y 6.3. Se conserva la [versión inicial](informe.md) para el cotejo. Los datos de ejecución del §8 se refieren a esa versión inicial.

**Pregunta.** ¿Se puede conservar una correlación de tamaño fijo con la etiqueta de los sitios simples al aproximarla por una matriz de rango bajo con valores acotados? Una respuesta positiva en el presupuesto de §1 forzaría una mejora de $1/e$. Parto de la [obstrucción de Hankel](../../../concentracion/ronda8/rango.md) y del [defecto cúbico](../../../concentracion/ronda8/cubico.md) de la ronda 8. Para poder usar más libertad que en el ensayo aditivo considero el entero $j+x\cdot y$, con $x,y$ vectores de cuatro enteros. Conservo además las cuatro coordenadas de $x$ módulo el primo que acierta. El rango de la representación de cada etiqueta utiliza los residuos verdaderos. La nueva matriz de control tiene segundo momento **escalar salvo error de norma que tiende a cero**, sobre todo el espacio de filas. El coste inferior no exige ninguna pérdida logarítmica al elegir las direcciones después de las clases.

**Qué se consigue y dónde termina la prueba.** Doy también una aproximación constructiva, mediante una sola matriz aleatoria compartida por todas las columnas. Determino así el error cuadrático del mejor aproximante, salvo $o(1)$, en el caso en que la dispersión de los grados de (7) tiende a cero. La respuesta en ese caso es compatible con exceso decreciente. Queda una brecha cuando las escalas no se concentran. La estimación necesaria (5) no requiere suponer concentración de los grados. El teorema es condicional en el sentido indicado, sin una cota nueva sobre el exponente.

## 1. Enunciado

Fijo
$$
 u=0{,}368,\quad v=0{,}369,\quad R=n^u,\quad P=n^v,\quad
 \mathcal P=(R,P]\cap\mathbb P,\qquad
 s=\sum_{p\in\mathcal P}1/p=\log(v/u)+o(1).
$$
Una clase $a_p$ por primo da en **todos** los enteros $X_p(t)=1_{t\equiv a_p\bmod p}$ y $D(t)=\sum_p X_p(t)$. La media $E$ sin otros índices es uniforme en $I=\{1,\ldots,n\}$. Pongo
$$
 w=E(D-1)_+,\quad h=E D1_{D\ge2},\quad
 \beta=(3v-1)/2=0{,}0535,\quad V_n=n^\beta/(\log n)^{5/2}.
$$
Así $w\le h\le2w$. Usaré las cantidades
$$
 \begin{split}
 A(t)&=(D(t)-1)1_{D(t)\le 3\sqrt P},\\
 G_p(t)&=1_I(t)X_p(t)(A(t)-s),\\
 C&=\sum_p E|G_p|^2=E D(A-s)^2.
 \end{split}                                                              \tag{1}
$$
El posible valor negativo de $A$ en grado cero se multiplica siempre por cero. En §2 se demuestra
$$
 C\ll V_n,\qquad C\gg 1/h\ \text{si } w\to0,\qquad h\gg 1/V_n .             \tag{2}
$$

**Índices y norma.** Tomo $H=\lfloor n^{0{,}48}\rfloor$, $Y=\lfloor n^{0{,}46}\rfloor$, $N=H^4$. Las filas, de igual peso, son $x\in\{0,\ldots,H-1\}^4$. La consulta $\omega=(j,y)$ se genera con
$$
 j\ \text{uniforme en }[1-4HY,n+4HY]\cap\mathbb Z,\qquad
 y_i=y_i^+-y_i^-,\quad
 y_i^\pm\ \text{uniformes en }\{0,\ldots,Y-1\}
$$
con todos los sorteos independientes. El coste de los extremos es $O(HY/n)=O(n^{-0{,}06})$. Para cada consulta hay coordenadas $l=(p,\xi)$ con $p\in\mathcal P$, $\xi\in(\mathbb Z/p\mathbb Z)^4$. Una matriz $M$ tiene filas $x$ y columnas $(\omega,l)$. Para cada $(x,\omega)$ veo el vector $M_\omega(x)$ con coordenadas $l$, con su norma euclídea. Uso
$$
 \langle M,M'\rangle=\frac1N\sum_x\mathbf E_\omega
       \sum_l M_\omega(x)_l\overline{M'_\omega(x)_l},\quad
 \|M\|^2=\langle M,M\rangle,\qquad
 \|M\|_{\max,2}=\max_{x,\omega}\|M_\omega(x)\|_2 .
$$
El rango es el ordinario con **todas** las columnas a la vez. Defino $t=j+x\cdot y$ y
$$
 \begin{split}
 F_\omega(x)_{p,\xi}&=1_{x\equiv\xi\bmod p}\,X_p(t),\\
 b_\omega(x)&=1_I(t)1_{D(t)=1} F_\omega(x),\\
 T_\omega(x)_{p,\xi}&=1_{x\equiv\xi\bmod p}\,G_p(t).
 \end{split}                                                              \tag{3}
$$
Así $b$ devuelve una etiqueta y el vector de restos, o el vector cero. Las identidades elementales de §2 dan
$$
 \operatorname{rank}F\le r_0=\sum_p p^4\le n^{1{,}845},\quad
 \|F\|^2=s+o(1),\quad \|F-b\|^2=h+o(h),\qquad \|b\|_{\max,2}\le1.            \tag{4}
$$
En particular $r_0=o(N/V_n)$. Un aproximante que no tiene cota fija sobre la longitud de los vectores está disponible si $w\to0$.

**Cota que bastaría romper.** Para todo $M$ de rango $\le m$ y $\|M\|_{\max,2}\le1$,
$$
       s|\langle M,b\rangle|
        \ll \sqrt{w}+\sqrt{(C+o(1))m/N} .                                  \tag{5}
$$
El $o(1)$ dentro de la raíz se puede tomar positivo uniforme. Basta demostrar que hay $\eta>0$ y $m=o(N/V_n)$ tales que todas las asignaciones admiten algún $M$ de ese presupuesto con $|\langle M,b\rangle|\ge\eta$ para todo $n$ grande. Sería suficiente también con $mC=o(N)$ en toda sucesión hipotética de pérdida decreciente. Multiplicar por una constante fija el límite admitido de la norma solo cambia la constante. Es posible escoger todo el espacio de columnas de $M$ viendo la tabla completa. También se permiten matrices que no sean funciones del entero $t$.

**Cuánto cuesta aproximar.** Escribo $\mathcal E(m)=\inf_M\|M-b\|^2$ con las dos restricciones de (5). Si $w\to0$, entonces simultáneamente para $0\le m\le N$, con $\delta=m/N$,
$$
 \boxed{\quad
     \frac{s^4}{s^3+C\delta}-o(1)
      \ \le\ \mathcal E(m)\ \le\
     \frac{s h}{s\delta+h}+o(1).
       \quad}                                                             \tag{6}
$$
En particular la separación en rango de (4)–(5) **no** puede interpretarse como una exigencia de rango de proporción positiva. Si $h\ll\delta$ y $h/\delta\to0$, el lado superior tiende a cero. Las dos funciones de (6) coinciden salvo $o(1)$ uniforme si
$$
                               Ch=s^4+o(1).                                \tag{7}
$$
La condición tiene una interpretación precisa. Con el sitio elegido con probabilidad proporcional a $D1_{D\ge2}$, (7) equivale, bajo $w\to0$, a que $hA$ tenga varianza $o(1)$. No se supone ni se concluye que (7) se cumpla en todas las asignaciones hipotéticas.

## 2. Cuentas de fila y de borde

Para primos distintos el resto chino da $E X_p X_q=1/(pq)+O(1/n)$. También $E X_p=1/p+O(1/n)$. Luego
$$
 E D=s+O(P/n),\qquad E D(D-1)=s^2+O(P^2/n+1/R).
$$
La suma de los grados superiores a $3\sqrt P$ se recorta con la siguiente versión de [B-253 (1)](../copias_filas/alcance.md),
$$
                 E D^2\min(D,3\sqrt P)\ll V_n.                             \tag{8}
$$
Parto en bloques diádicos $(Q,2Q]$ hacia abajo desde $P$, hasta $Q\ge R/2$. Sea $d$ el grado de un bloque y $k$ su número de etiquetas. Como $n<Q^3$ eventualmente y $3\sqrt P\le\lceil n/Q^2\rceil$, desde grado cuatro se puede usar la cota truncada $24k^2\sqrt{k\lceil n/Q^2\rceil}/n$ salvo un factor absoluto. Hasta grado tres basta una constante. Con $k\ll Q/\log n$ se obtiene
$$
          E d^2\min(d,3\sqrt P)\ll 1+(Q/P)^{3/2} V_n .
$$
La función $a\mapsto(a^2\min(a,3\sqrt P))^{1/3}$ es subaditiva en $a\ge0$, por tener cociente por $a$ decreciente. El triángulo en norma tres y la suma geométrica dan (8), ya que $(\log n)^3=o(V_n)$. Es la forma de sumar los bloques de [B-292 (18)](../entropia_p/informe.md) con otro umbral. Esta deducción solo necesita la desigualdad finita de B-253.

De (8), $C\ll V_n$ y $E D^2 1_{D>3\sqrt P}=o(1)$. Entonces $E D A=s^2+o(1)$. Por Cauchy
$$
  E D A^2\ge (s^2+o(1))^2/h,\qquad
  C=E D A^2-2s E D A+s^2 E D=E D A^2-s^3+o(1).
$$
Esto prueba (2) y la interpretación de (7). El rango de $F$ en (4) se obtiene sumando las dimensiones de los espacios de funciones de $x\bmod p$. La condición $X_p(j+x\cdot y)=1$ se decide con esos residuos y los datos de la consulta. Para cada $x,y$ varío $j$ y encuentro una vez cada entero de $I$. Fuera de $I$ solo hay intervalos de longitud total $8HY$, con $\sum D\le8HYs+2P$. Por ello, con
$$
                      c_n=\frac n{n+8HY}=1+O(n^{-0{,}06}),
$$
se cumple $\|F\|^2=c_n E D+O(n^{-0{,}06}+P/n)$ y $\|F-b\|^2=c_n h+O(n^{-0{,}06}+P/n)$. El error es $o(h)$ por (2). Esto demuestra (4).

## 3. Segundo momento de la matriz de control

Sea $\Sigma$ la matriz $N$ por $N$ de entradas
$$
   \Sigma(x,x')=\mathbf E_\omega
       \sum_l T_\omega(x)_l\overline{T_\omega(x')_l}.
$$
Probaré la estimación uniforme
$$
 \boxed{\quad\max_x\sum_{x'}|\Sigma(x,x')-C1_{x=x'}|
          \ll n^{-0{,}0065}+ n^{-0{,}018}(\log n)^4=o(1).\quad}               \tag{9}
$$
Implica la misma cota para la norma de operador euclídea por simetría. No aparece un factor de dimensión en el error.

Para $p$ fijo, denoto $g_p(k)=G_p(a_p+pk)$ sobre los enteros, $\widehat g_p(\theta)=\sum_k g_p(k)e(k\theta)$ con $e(t)=\exp(2\pi i t)$. El siguiente cálculo es el de [cúbico §2](../../../concentracion/ronda8/cubico.md) adaptado al corte (1).
$$
                  \sup_{p,\theta}|\widehat g_p(\theta)|\ll P\log^2 n.         \tag{10}
$$
Primero sin el corte, sobre los $M_p=n/p+O(1)$ índices consecutivos de la fila de $p$ cada otro primo $q$ acierta en una clase de índices módulo $q$. Quito la media $1/q$. Los armónicos de esta función tienen frecuencias $a/q$, $1\le a<q$ y amplitud $1/q$. Para $Q<q\le2Q$ todos estos puntos están separados en el círculo al menos por $1/(4Q^2)$. Al modular por $\theta$ sumo series geométricas sobre los índices. Doy a los dos puntos más próximos a la frecuencia opuesta el coste $M_p$ a cada uno y cuento los demás por distancia. Con los coeficientes el coste total del bloque es
$$
     \ll Q^{-1}\left(M_p+\sum_{1\le i\le4Q^2}Q^2/i\right)
     \ll M_p/Q+Q\log n .
$$
Queda la constante $-1/p$, de coste $O(M_p/p)$. Como $n/R^2<P$, cabe en (10).

Para justificar el recorte, sean $J$ los sitios de esa fila con $D>3\sqrt P$ y $A'$ la suma de $D-1$ en ellos. Dos sitios distintos de la fila comparten a lo sumo otro primo, pues tres darían una diferencia divisible por un producto mayor que $n$. Si $m_q$ es la cuenta en $J$ del primo $q\ne p$, se sigue
$$
  (A')^2/P\le\sum_{q\ne p}m_q^2\le A'+|J|^2,\qquad A'\ge 2\sqrt P |J|.
$$
Entonces $A'\ll P$. Este es el coste máximo en cualquier frecuencia. Se ha probado (10).

La diagonal de $\Sigma$ es $c_n C$, por la media en $j$. Para $x\ne x'$ solo pueden contribuir los primos tales que $x'-x=pz$ en las cuatro coordenadas. De nuevo para cada $y$ basta variar $j$ en el intervalo dado, pues el primer factor ya se anula si $j+x\cdot y\notin I$. La contribución del primo $p$ es exactamente
$$
 \frac{c_n}{n}\mathbf E_y\sum_k g_p(k)\overline{g_p(k+z\cdot y)}
 =\frac{c_n}{n}\int_0^1|\widehat g_p(\theta)|^2
             \prod_{i=1}^4 F_Y(z_i\theta)\,d\theta,\qquad
 F_Y(t)=Y^{-2}\left|\sum_{0\le a<Y}e(at)\right|^2.                          \tag{11}
$$
En particular, **cada sumando después de tomar la media es no negativo**. La integral del producto de los cuatro núcleos es la probabilidad de $z\cdot y=0$, con igualdad entera.

Para $0<\|z\|_\infty\le Z\le Y$ escribo $z=bz_0$ con $b\ge1$ entero y $z_0$ primitivo, $m=\|z_0\|_\infty$. Reservo un índice de coeficiente $\pm m$. Las otras tres coordenadas de $y$ tienen probabilidad $\le 3/m$ para cada resto módulo $m$, pues tienen soporte en $(-Y,Y)$ y probabilidad puntual $\le1/Y$. La congruencia para estas tres coordenadas tiene $m^2$ soluciones en restos por primitividad, también cuando $m=1$. Si se cumple, la coordenada reservada tiene a lo sumo un valor posible. Hay $O(m^3)$ vectores primitivos de norma $m$ y a lo sumo $Z/m$ múltiplos de cada uno. Por tanto
$$
   \Pr(z\cdot y=0)\le 27/(Ym),\qquad
   \sum_{0<\|z\|_\infty\le Z}\Pr(z\cdot y=0)\ll Z^3/Y.                         \tag{12}
$$
Aplico (10)–(12) con $Z=H/p\le Y$. Para toda fila,
$$
  \sum_{x'\ne x}|\Sigma(x,x')|
  \ll \frac{P^2\log^4 n}{nY}H^3\sum_{p>R}p^{-3}
  \ll n^{2v-1-0{,}46+3(0{,}48)-2u}\log^4 n
  =n^{-0{,}018}\,O(\log^4 n).
$$
El error diagonal es $O(n^{-0{,}06}V_n)$. Esto prueba (9).

## 4. Aplicación a todos los subespacios, incluida la elección posterior

Cualquier proyección ortogonal $\Pi$ en el espacio de filas, aplicada a todas las columnas, satisface por (9)
$$
 \|\Pi T\|^2=\frac1N\operatorname{tr}(\Pi\Sigma)
         =(C+o(1))\frac{\operatorname{rank}\Pi}N.                            \tag{13}
$$
La igualdad aproximada vale con error absoluto en el factor, uniformemente en la elección de $\Pi$.

Para $\|M\|_{\max,2}\le1$,
$$
 |\langle T+s b,M\rangle|
 \le c_n E 1_{D\ge2}\sqrt D\,|A-s|
 \ll \sqrt{h E D^2}\ll\sqrt w .                                              \tag{14}
$$
En efecto, el vector $T+s b$ es cero en el exterior y en grados cero y uno. Proyectar $T$ en el espacio de columnas de $M$ y usar $\|M\|\le1$ prueba (5). Para ver la consecuencia sobre el corte, si existieran los aproximantes de (5) en el presupuesto allí descrito, sería imposible una sucesión $w\to0$. Habría un $\epsilon>0$ con $w\ge\epsilon$ uniformemente para $n$ grande. Tomamos $c=\exp(-1-\epsilon/2)$. Por la suma recíproca de primos, todas las clases desde $n^c$ hasta $n$ aportarían a lo sumo $(1+\epsilon/2+o(1))n$ visitas con multiplicidad, incluido el coste $\pi(n)=o(n)$ de los extremos. Entre ellas las de $\mathcal P$ ya desperdiciarían al menos $\epsilon n$. No podrían cubrir $I$. Es una implicación, su premisa permanece abierta.

Supongamos ahora $w\to0$. Sea $\Pi$ la proyección en la suma de los espacios de columnas de $F$ y de un candidato $M$ de rango $\le m$. Pongo $B'=T+sF$. Por (4) y (13) con la proyección en las columnas de $F$, se tiene $|\langle T,F\rangle|=o(1)$, pues $Cr_0/N=o(1)$. Luego
$$
  \langle B',F\rangle=s^2+o(1),\quad
  \langle B',M\rangle=o(1),\quad
  \|\Pi B'\|^2\le C\delta+s^3+o(1).
$$
En el segundo cálculo usé (14) y $\|F-b\|=o(1)$. Cauchy con $F-M$ da
$$
 s^2-o(1)\le\sqrt{C\delta+s^3+o(1)}\,\|F-M\|.
$$
Como $\|F-M\|=\|b-M\|+o(1)$ y $s$ está separado de cero, se sigue la cota inferior de (6) con error uniforme.

## 5. Construcción de un aproximante acotado

En este apartado $w\to0$. Si $\delta\le n^{-0{,}058}$, se tiene $\delta/h=o(1)$ por (2), luego $M=0$ da la cota superior de (6). En el resto pongo
$$
     k=m-r_0,\qquad d=k/N=\delta(1+o(1)),\quad d\gg n^{-0{,}058},
     \quad k\gg n^{1{,}862}.
$$
Sea $B=F-b$. Para cada consulta, con $B_\omega$ la matriz de filas $x$ y columnas $l$, defino
$$
     h_\omega=N^{-1}\sum_x\|B_\omega(x)\|_2^2,\qquad
     s_\omega=N^{-1}\sum_x\|b_\omega(x)\|_2^2 .
$$
Por (4) y la equidistribución en una coordenada,
$$
      \mathbf E_\omega h_\omega=h+o(h),\qquad
      \mathbf E_\omega |s_\omega-s|=o(1).                                   \tag{15}
$$
En detalle, salvo probabilidad $\le\sum_p(1/p+1/Y)^4=o(1)$, para cada $p$ hay al menos una coordenada de $y$ no divisible por $p$. Es la cota obtenida condicionando cada $y_i^-$ y contando los posibles $y_i^+$ en un resto. Variando la coordenada correspondiente de $x$ se obtiene $N^{-1}\sum_x X_p(t)=1/p+O(1/H)$ para cada $j$. Sumando y usando la disyunción de $b$ y $B$ punto a punto, $s_\omega+h_\omega=s+O(P/H)$ en esas consultas. En las excepcionales, $s_\omega\le1$. Esto da (15) incluso con el corte en $I$.

**Una misma matriz para todas las consultas.** Hay una matriz real $L$ de tamaño $N$ y rango a lo sumo $k$ tal que, con $Z=(1-L)B$ donde $1$ representa la identidad, se tiene a la vez para cada $x,\omega$,
$$
   \left|\|Z_\omega(x)\|_2^2-h_\omega/d\right|=o(1),\qquad
   |\langle Z_\omega(x),b_\omega(x)\rangle|=o(1).                            \tag{16}
$$
La precisión es aditiva incluso cuando $h_\omega/d$ crece. Para demostrarlo tomo $L=UU^{\mathsf T}/k$ con $U$ de $N$ filas y $k$ columnas de normales reales estándar independientes. Uso que cada fila de $B_\omega$ tiene a lo sumo $P$ unos y cada columna a lo sumo $(1+H/R)^4$ unos. Así
$$
     \|B_\omega\|_{\mathrm{op}}^2\le P(1+H/R)^4\ll n^{0{,}817},
     \qquad h_\omega\le P .                                                 \tag{17}
$$
La primera desigualdad sale de Cauchy en cada fila y la cota en columnas.

Fijados $x,\omega$, condiciono por la fila $g=U_x$. Con probabilidad $\ge1-2\exp(-c k n^{-1{,}70})$ se cumple
$|\|g\|^2/k-1|\le n^{-0{,}85}$. La estimación se deduce de la cota para cuadrados que doy abajo. La contribución propia a $Z_\omega(x)$ es $(1-\|g\|^2/k)B_\omega(x)$, de longitud $\le n^{-0{,}85}\sqrt P$. La otra parte es un vector normal centrado de matriz de covarianza
$$
       Q=\frac{\|g\|^2}{k^2}\sum_{x'\ne x}B_\omega(x')^{\mathsf T}B_\omega(x').
$$
Por (17),
$$
 \begin{split}
 \|Q\|_{\mathrm{op}}&\ll n^{-1{,}045},\\
 \operatorname{tr} Q&=h_\omega/d+O(n^{-0{,}85}P/d+P/k)\ll n^{0{,}427},\\
 \operatorname{tr}Q^2&\ll n^{-0{,}618}.
 \end{split}
$$
El error en la traza tiende a cero. Si $\lambda_i$ son los valores propios de la covarianza de un vector normal centrado y $g_i$ normales estándar independientes, la desviación del cuadrado de la norma respecto a su media se distribuye como $\sum_i\lambda_i(g_i^2-1)$. Para $\lambda_i\ge0$ y $a>0$,
$$
 \Pr\left(\left|\sum_i\lambda_i(g_i^2-1)\right|>a\right)
 \le 2\exp\left(-c\min\left(\frac{a^2}{\sum_i\lambda_i^2},
                              \frac{a}{\max_i\lambda_i}\right)\right)
$$
si hay algún $\lambda_i>0$, y es cero en otro caso. En efecto, para $|t|\max\lambda_i\le1/4$ el logaritmo del momento exponencial es la suma de $-t\lambda_i-\log(1-2t\lambda_i)/2$, de módulo $\le C_0 t^2\sum_i\lambda_i^2$ por desarrollo en serie. Se aplica Markov con los dos signos y $|t|$ una constante suficientemente pequeña por el mínimo de $a/\sum\lambda_i^2$ y $1/\max\lambda_i$.

Aquí tomo $a=n^{-0{,}1}$. Para el producto escalar con $b_\omega(x)$ la varianza es $\le\|Q\|_{\mathrm{op}}$, con lo que la cota normal elemental con el mismo $a$ basta. Al reponer la contribución propia, su norma por $O(1+n^{0{,}427/2})$ todavía es $o(1)$. Finalmente hay a lo sumo $N(n+8HY)(2Y)^4$ parejas $(x,\omega)$. Todos los fallos tienen probabilidad $O(\exp(-c n^{0{,}1}))$ incluidos los de las filas $g$. La unión da (16) sin requerir independencia entre consultas.

**Acotación y ajuste de escala.** La matriz
$$
                       F-LB=b+Z
$$
tiene rango $\le r_0+k=m$. Pongo $\lambda_\omega=h_\omega/d$ y multiplico cada bloque de columnas de esa consulta por $a_\omega=s/(s+\lambda_\omega)$. Como $s<1$ eventualmente,
$$
  a_\omega^2(1+\lambda_\omega)\le1 .
$$
Por (16) las normas de los vectores resultantes son $\le 1+o(1)$ uniformemente. Un único factor adicional $1-o(1)$, si hace falta, las pone en la bola unidad, sin cambiar el rango y con coste $o(1)$ en norma. Para la matriz final $M$,
$$
 \begin{split}
 \|M-b\|^2
 &\le\mathbf E_\omega\big[(1-a_\omega)^2 s_\omega+
                         a_\omega^2\lambda_\omega\big]+o(1)\\
 &=\mathbf E_\omega\frac{s\lambda_\omega}{s+\lambda_\omega}+o(1)
 \le\frac{s h}{s\delta+h}+o(1).
 \end{split}
$$
Usé (15) primero para cambiar $s_\omega$ por $s$ y después para la media de $h_\omega$ por concavidad. El cambio relativo $1+o(1)$ en el argumento positivo de $s t/(s+t)$ tiene efecto $o(1)$ uniforme. Queda probada (6). Si se pide una matriz para cada $m$ se puede repetir la elección por separado. De hecho el número de valores de $m$ también es polinómico en $n$.

## 6. Qué se puede separar cuando hay varias escalas

Antes de sustituir la energía por $C$ se puede conservar **una energía por primo**, incluso si se eligen los pesos después de ver el aproximante. Para evitar efectos de los extremos pongo
$$
     r_p=1/p,\qquad
     H_p=pE X_p1_{D\ge2},\qquad C_p=pE X_p(A-s)^2,\qquad
     h=\sum_p r_p H_p,\quad C=\sum_p r_p C_p .
$$
En lo que sigue la letra $H_p$ no es el lado $H$ de la caja. Para $w\to0$, toda bola de radio fijo $T_0\ge1$ en la norma $\|\cdot\|_{\max,2}$ da, escribiendo $\mathcal E_{T_0}(m)$ para el correspondiente ínfimo,
$$
             \mathcal E_{T_0}(m)\ \ge\
                 \sum_p r_p\,\frac{s^2}{s^2+\delta C_p}-o(1).              \tag{18}
$$
La convexidad recupera la cota inferior de (6). Para $T_0=2$ hay una fórmula superior por filas,
$$
             \mathcal E_2(m)\ \le\
                 \sum_p r_p\,\frac{H_p}{\delta+H_p}+o(1).                  \tag{19}
$$
Se interpreta el cociente como uno si $\delta=H_p=0$. Eventualmente cada $H_p>0$. En particular, ambas fórmulas coinciden en el límite para radio dos si $H_p C_p\to s^2$ en medida de pesos $r_p$. La condición es de concentración **dentro de cada fila salvo peso decreciente**, sin imponer de antemano una multiplicidad común. En §6.3 se verá que en ese caso el acuerdo de las fórmulas se extiende al radio uno.

### 6.1. Prueba inferior

El subíndice $p$ en una matriz denota el bloque con esa etiqueta en todas las consultas. Para una misma proyección $\Pi$ del §4 se tiene
$$
   \sum_p\left|\|\Pi T_p\|^2-r_p C_p\,\operatorname{rank}(\Pi)/N\right|=o(1).
$$
En efecto, la desviación diagonal tiene el mismo signo para todas las etiquetas y las entradas no diagonales de sus segundos momentos son no negativas por (11). Se suma en $p$ el módulo dentro de la traza usando $|\Pi(x,x')|\le1$ y queda la cota de (9). También
$$
 \sum_p|\|F_p\|^2-r_p|=o(1),\qquad
 \sum_p|\langle T_p,F_p\rangle|=o(1),\qquad
 \sum_p|\langle B'_p,M_p\rangle|=o(1).
$$
Aquí los signos y aun las fases por etiqueta se pueden elegir libremente en los productos internos. Para la primera se suman los redondeos y los extremos del §2. Para la segunda se proyecta en el espacio total de $F$ y se aplica Cauchy. Para la tercera se aplica (14) con fases en $M$ sin aumentar la norma máxima, y se usa $\|F-b\|=o(1)$. Así
$$
 \begin{split}
 \sum_p|\langle B'_p,F_p-M_p\rangle-s r_p|&=o(1),\\
 \sum_p\left(\|\Pi B'_p\|^2-r_p(s^2+\delta C_p)\right)_+&=o(1).
 \end{split}
$$
El coste de aumentar el rango en $r_0$ viene acotado por $Cr_0/N=o(1)$. Para cada $p$ desarrollo el cuadrado de
$F_p-M_p-a_p^*\Pi B'_p$ con $a_p^*=s/(s^2+\delta C_p)\in[0,1/s]$. La cota es uniforme porque $s$ tiene límite positivo. La no negatividad de ese cuadrado da tras sumar
$$
 \|F-M\|^2\ \ge\
 \sum_p r_p \left(2s a_p^*-(s^2+\delta C_p)(a_p^*)^2\right)-o(1)
 =\sum_p r_p\,\frac{s^2}{s^2+\delta C_p}-o(1).
$$
Como $\|F-b\|=o(1)$, se obtiene (18).

### 6.2. Prueba superior

Hay una constante $c>0$ con $H_p C_p\ge c$ uniformemente para $n$ grande. En efecto $pE X_p A=s+o(1)$ por el recuento en la fila antes del corte, con error $O(1/R+P^2/n)$, y por el coste $O(P)$ en la prueba de (10). De Cauchy,
$$
 pE X_p A^2\ge(s+o(1))^2/H_p,\qquad
 C_p=pE X_p A^2-s^2+o(1).
$$
Como $H_p\le1+O(P/n)$ y $s<1/2$, se cumple siempre
$C_p\ge s^2(1/H_p-1)+o(1)/H_p$. Para garantizar la cota positiva incluso en las filas con $H_p$ cerca de uno, se usa además que $A$ es entero y $A^2\ge A$, luego $C_p\ge s-s^2+o(1)$. Así, cuando $\delta\le n^{-0{,}058}$ la diferencia del lado derecho de (19) con $s$ es a lo sumo $\delta C/c=o(1)$ en valor absoluto. Basta $M=0$.

Para $d=k/N$ como en §5 fijo multiplicadores de columnas que pueden depender de la consulta. Pongo
$$
     H_{\omega,p}=\frac{p}{N}\sum_x\|B_{\omega,p}(x)\|_2^2,\qquad
     e_{\omega,p}=\frac{d}{d+H_{\omega,p}} .
$$
Multiplico los bloques de $B$ por $e_{\omega,p}$ antes de aplicar (16). La prueba vale palabra por palabra, ya que las cotas en filas y columnas son las mismas para entradas de módulo $\le1$ sobre subconjuntos de los soportes, y las entradas son deterministas antes de elegir $L$. Llamo $Z^*$ al resultado de aplicar $1-L$ a esos bloques. Para **cada** consulta,
$$
      V_\omega=\sum_p r_p e_{\omega,p}^2 H_{\omega,p}/d\le s/4,
$$
pues $t/(1+t)^2\le1/4$. Así la matriz de bloques $(F-LB)_{\omega,p}e_{\omega,p}=b_{\omega,p} e_{\omega,p}+Z^*_{\omega,p}$ tiene rango $\le m$ y norma máxima $\le\sqrt{1+s/4+o(1)}\le2$. Usé el producto escalar de (16) con la versión multiplicada de $b$, también de norma puntual $\le1$.

Sean $s_{\omega,p}$ las partes de $s_\omega$ correspondientes a cada $p$. El argumento de (15), contando primero las clases de $F$ sin cortes para $y$ bueno, da
$$
 \mathbf E_\omega\sum_p|s_{\omega,p}-r_p|=o(1),\qquad
 \sum_p r_p|\mathbf E_\omega H_{\omega,p}-H_p|=O(n^{-0{,}06}+P/n).
$$
En la segunda igualdad se han sumado los errores de los extremos del §2. Por la primera y (16), el error del candidato es a lo sumo
$$
   \mathbf E_\omega\sum_p r_p\left((1-e_{\omega,p})^2+
                                 e_{\omega,p}^2 H_{\omega,p}/d\right)+o(1)
   =\sum_p r_p\mathbf E_\omega\frac{H_{\omega,p}}{d+H_{\omega,p}}+o(1).
$$
Para cada $p$ uso concavidad por separado. El coste de sustituir la media de $H_{\omega,p}$ por $H_p$ se absorbe tras sumar por la segunda igualdad y $n^{-0{,}06}/d=o(1)$. Cambiar $d$ por $\delta$ cuesta $o(1)$, lo que prueba (19).

### 6.3. Si hay concentración en cada fila, hay una escala común en masa

Supongamos $w\to0$ y $H_p C_p-s^2\to0$ en medida de pesos $r_p$. Los dos cocientes de (18) y (19) difieren en $o(1)$ en esa medida uniformemente en $\delta$ por continuidad uniforme al multiplicar el argumento por un factor que tiende a uno. Son acotados, lo que da la coincidencia anunciada. Más aún, existe $h_*=h_*(n)>0$ tal que $H_p/h_*\to1$ en la misma medida y
$$
            \mathcal E(m)=\frac{s h_*}{\delta+h_*}+o(1)
                  \qquad(0\le m\le N).                                      \tag{20}
$$

Para probarlo, con la ley en $I_p\cap\{D\ge2\}$ uniforme, la variable $H_p A$ tiene media $pE X_p A=s+o(1)$ y segundo momento $H_p pE X_p A^2=H_p C_p+H_p s^2+o(1)$. Como $\sum_p r_pH_p=h\to0$, su varianza tiende a cero en medida de pesos $r_p$. Uso ahora la terna uniforme $(p,q,t)$ con $p\ne q$ y $X_p(t)=X_q(t)=1$ en $I$. La ley de la pareja está a distancia de variación total $o(1)$ de dos muestras independientes con pesos $r_p/s$ por los recuentos del §2. Dada la primera etiqueta, el peso sobre los sitios tiene densidad proporcional a $D-1$. Cambiar $D-1$ por $A$ cuesta $o(1)$ en variación total uniformemente, de nuevo por la cuenta de los recortados de (10). En las filas con varianza pequeña la inclinación por $A$ altera la ley uniforme en los sitios múltiples en $o(1)$ por Cauchy, ya que la media de $H_p A$ se separa de cero. Se obtiene con la ley de ternas
$$
                   H_p A(t)=s+o_{\Pr}(1),\qquad H_q A(t)=s+o_{\Pr}(1).
$$
Así $H_p/H_q\to1$ en probabilidad, también para las dos muestras independientes. Por promediación o tomando una mediana se obtiene $h_*$. Por ejemplo se eligen radios decrecientes para que la probabilidad de $|H_p/H_q-1|$ mayor que el radio tienda a cero, y en cada $n$ se fija un $q$ con probabilidad condicional de fallo no superior a la media.

Tomo un subconjunto $\mathcal P'$ de peso $s-o(1)$ con $H_p/h_*=1+o(1)$ y $H_p C_p=s^2+o(1)$ uniformemente. Se sigue $h_*\gg 1/V_n$ por (2) al sumar $r_p C_p$ allí. La cota inferior de (20) viene de (18), pues en $\mathcal P'$ cada cociente es $h_*/(\delta+h_*)+o(1)$ y se suma con peso total $s+o(1)$. Para la superior uso §5 con solo las columnas de $\mathcal P'$, definiendo **todavía el grado y las etiquetas simples desde la banda completa**. La energía de $B$ en esas columnas es $(s+o(1))h_*$ con el coste de los extremos incluido. La media del módulo de la diferencia entre el nuevo $s_\omega$ y $s$ sigue en $o(1)$ por el peso excluido. Por ello la misma elección de multiplicador por consulta, con la energía agregada $h'=(s+o(1))h_*$ en §5, da $s h'/(s\delta+h')+o(1)=s h_*/(\delta+h_*)+o(1)$. Esto prueba el lado superior, completando con ceros las columnas retiradas, de coste $o(1)$ en error cuadrático. No se ha supuesto que las filas de peso decreciente contribuyan poco al tercer momento total.

Este razonamiento impide una forma de dispersión. No cabe que dos familias de peso fijo concentren casi todas las colisiones de cada fila al nivel de igualdad anterior pero a escalas separadas. Quedan fuera las dispersiones internas de las filas.

## 7. Un modelo con las mismas cuentas y el mismo segundo momento matricial

Voy a probar que las igualdades de tamaño, las parejas, las ternas únicas y la nueva propiedad (9) **juntas** no dan por sí solas una contradicción. La construcción permite cualquier masa límite $0<\sigma<1$, incluida $\log(v/u)$. Usa un solo tamaño efectivo de etiqueta, como [campoTernas](../../../concentracion/ronda8/campoTernas.md) y [B-70, armónicos](../armonicosp/informe.md). El modelo no tiene denominadores primos distintos. No usa la lectura aritmética $j+x\cdot y$ de (3). Conserva una única tabla inicial y cada fila la observa mediante permutaciones de sus posiciones. El resto que se devuelve por etiqueta es función solo de la fila. El grado y su recorte son los de esa misma tabla.

### 7.1. Tabla de puntos y líneas

Sea $q$ un primo grande, $3\le k\le q$ con $k/q\to\sigma$, y $K\subset\mathbb F_q$ de tamaño $k$. Hay $v_0=q^7$ etiquetas $i=(i_1,\ldots,i_7)$ sobre el cuerpo. Cada bloque tiene un nivel $a=1,\ldots,7$, un prefijo de $a-1$ coordenadas y los parámetros
$$
   J=(d,b,r)\in\mathbb F_q^*\times\mathbb F_q\times\mathbb F_q^3,\quad
   U,V\in\mathbb F_q^{7-a}.
$$
Si $a=1,2$ sea $C_J$ la imagen de $J$ por una inyección fija para ese nivel en $\mathbb F_q^{7-a}$, posible por tener al menos cinco coordenadas. Si $a\ge3$ sea $C_J=0$. Los bloques se distinguen por todos los parámetros, incluso si se repite el conjunto de etiquetas. Su lista activa son las $k$ etiquetas
$$
        i=(\text{prefijo},\,t,\,U+tV+t^2 C_J),\qquad t\in dK+b.             \tag{21}
$$
Se admiten vectores de longitud cero. Por bloque se toman $q^2$ posiciones distintas $(z_1,z_2)\in\mathbb F_q^2$. La etiqueta activa de parámetro $t$ acierta en la recta
$$
                  z_2-t z_1=
                 \begin{cases}
                     0 & (a=1,2),\\
                     t^2 & (a\ge3).
                 \end{cases}                                                \tag{22}
$$
Las demás etiquetas no aciertan. En los dos primeros niveles hay un único centro de grado $k$ por bloque. En los restantes cada punto tiene grado a lo sumo dos por la ecuación cuadrática en $t$.

Si dos etiquetas son distintas, solo pueden aparecer juntas en el nivel de su primera diferencia. Para sus dos valores $t\ne t'$ hay $k(k-1)$ transformaciones $dK+b$ que contienen los dos, contando parámetros. En efecto se eligen sus dos preimágenes distintas y se resuelve para $d,b$. Para cada elección y cada $r$, los dos sufijos fijan $U,V$ por las dos ecuaciones de (21). Hay un sitio común en ese bloque. En total cada pareja ocurre exactamente
$$
                 \lambda=k(k-1)q^3
$$
veces. Una terna común debe estar en uno de los dos primeros niveles. Sus tres valores de $t$ son distintos y obligan por interpolación a los mismos $U,V,C_J$. Como $C_J$ determina $J$, no puede haber una segunda aparición. La reparación de parejas en esta variante se ha incorporado a las propias líneas.

Cada etiqueta pertenece a $b_0=\lambda(v_0-1)/(k-1)$ bloques, al contar sus parejas dentro de ellos. Tiene $q b_0$ incidencias. Defino
$$
        P_0=q b_0/\lambda=\frac{q(v_0-1)}{k-1},\qquad
        n=\lceil \lambda P_0^2\rceil,\qquad
        s=\frac{v_0}{P_0}.
$$
El número de sitios de los bloques es $q^2 v_0 b_0/k\le\lambda P_0^2$ porque $v_0(k-1)\le k(v_0-1)$. Añado el resto de los sitios hasta $n$ como huecos. Así
$$
 \begin{split}
   n&=q^{19}(1+O(1/q)),\qquad P_0\asymp q^7,\qquad s\to\sigma,\\
   \#\{\text{aciertos de }i\}&=n/P_0+O(1/P_0),\\
   \#\{\text{aciertos de }i,i'\}&=n/P_0^2+O(1/P_0^2)\quad(i'\ne i).
 \end{split}                                                                \tag{23}
$$
En particular $u<7/19<v$. El tamaño efectivo $P_0$ es racional y solo se usa para fijar el peso. Si se prefiere que sea entero, basta tomar, por ejemplo, $k=1+(q-1)/2$ para $q$ impar y se obtiene $\sigma=1/2$ sin ningún redondeo en (23).

Para una etiqueta fija el número de bloques que la activan en el nivel $a$ es $k(q-1)q^3 q^{7-a}$, pues para el $t$ fijado se elige su preimagen en $K$, se fija $b$ tras elegir $d$, y queda un parámetro de sufijo libre. La fracción de sus bloques con $a\ge3$ es $O(q^{-2})$. En cada bloque de los dos primeros niveles la fracción de los aciertos de esa etiqueta que son múltiples es $1/q$. En los restantes es $(k-1)/q$. Por ello $w\le h\to0$, y más precisamente, para las fórmulas de (1) con el mismo $P=n^v$ y con $D,A$ de la tabla,
$$
               h\sim s/q,\qquad C\sim s^3 q,\qquad Ch=s^4+o(1).            \tag{24}
$$
En efecto $D\le q<3\sqrt P$, y, en cada bloque de los dos primeros niveles, el segundo momento de $A$ condicionado al acierto de la etiqueta es $(k-1)^2/q$. Los otros bloques solo dan un término acotado. La concentración también se cumple por etiqueta en el sentido de §6.3. Obsérvese que $q=o(V_n)$.

### 7.2. Etiquetas fijas de las filas y consultas

Tomo las mismas $N=H^4$ filas de §1. Para codificarlas uso $E_0=\mathbb F_{q^9}$ como espacio vectorial de dimensión nueve sobre $\mathbb F_q$. Basta cualquier extensión de grado nueve. Por ejemplo las raíces de $z^{q^9}=z$ en un cuerpo de descomposición son distintas y forman un cuerpo por la potencia de Frobenius. Elijo una inyección lineal $\iota$ de $\mathbb F_q^5$ en $E_0$. Numero las filas por
$$
           (X,Y_1,Y_2,Y_3,b_*)\in E_0^4\times\{1,\ldots,\lceil N/q^{36}\rceil\},
$$
usando todas las cuádruplas en cada copia salvo quizá la última. Sea $f(X)$ una partición en $\lceil q^{1/2}\rceil$ clases lo más iguales posible. El resto fijo para la etiqueta $i$ es la tupla
$$
 \xi_i(x)=\big(Y_1-i_1X,\ Y_2-i_2X,\ Y_3-\iota(i_3,\ldots,i_7)X,\ b_*,f(X)\big).
                                                                            \tag{25}
$$
Tiene a lo sumo $O(q^{27+0{,}48+0{,}5})\le P_0^4$ valores para $q$ grande. Una fibra tiene a lo sumo $O(q^{8{,}5})=O(n^{0{,}448})$ filas. Dos filas distintas en la misma fibra tienen $X$ distintos.

Una consulta es un sitio uniforme $j$ de la tabla junto con una forma lineal $\ell:E_0\to\mathbb F_q$ uniforme e independiente, incluida la forma cero. Cada fila permuta los sitios de cada plano por la traslación
$$
        (z_1,z_2)\mapsto(z_1+\ell(X),z_2+\ell(W_a)).
$$
Conserva los huecos añadidos. En los niveles uno y dos tomo $W_a=Y_a$. Para $a\ge3$ el vector de las cinco últimas letras de (21) es afín en $t$. Como incluye al propio $t$, la imagen por $\iota$ es $A_0+t B_0$ con $B_0\ne0$, dependiendo solo del bloque. En estos planos uso $W_a=(Y_3-A_0 X)/B_0$ con el cociente en $E_0$. Para toda etiqueta activa con parámetro $t$, el valor $W_a-t X$ se conoce desde (25) y el bloque. Por tanto **el acierto de cada etiqueta se decide exactamente por su resto y la consulta**, y en dos filas de igual resto los sitios consultados se separan por un desplazamiento en la dirección de la recta de esa etiqueta. Defino $F,b,T$ por (3) usando el sitio así permutado en vez del entero $j+x\cdot y$, y $\xi_i(x)$ en vez de $x\bmod p$. No hace falta extensión fuera del intervalo. Se cumple
$$
       \operatorname{rank}F\le v_0 P_0^4=O(q^{35})=o(N/V_n).
$$

### 7.3. Segundo momento en todo el espacio de filas

Como cada fila permuta los sitios, la diagonal es exactamente $C$. Para $x\ne x'$ solo contribuyen etiquetas de igual resto en las dos filas. En un bloque con tal etiqueta, el punto de la primera fila sigue siendo uniforme después de fijar $\ell$. La diferencia de primeras coordenadas es $\ell(X'-X)$, uniforme porque $X'\ne X$. Condicionado al acierto del primero, las dos posiciones son por tanto dos puntos uniformes independientes de la misma recta. En **cada** bloque activo, la media de $A$ sobre la recta es $(k-1)/q$. Esto es cierto también para las rectas no concurrentes. Por (23),
$$
               (k-1)/q-s=-1/P_0 .
$$
En el producto que define $\Sigma$ la contribución de la etiqueta en cuestión es su probabilidad de acierto por $1/P_0^2$. No depende de la elección concreta de $x,x'$ con igual resto. Por (25),
$$
       \max_x\sum_{x'\ne x}|\Sigma(x,x')|
             \ll q^{8{,}5}\,s/P_0^2\ll q^{-5{,}5}=o(1).                    \tag{26}
$$
Así se tiene la propiedad matricial fuerte (9). También (15) es válida. En efecto, en cualquier bloque para $\ell\ne0$, las copias completas de filas producen el plano uniforme, pues $X$ y $W_a$ se distribuyen uniformemente e independientemente al recorrer la copia. La fracción de una posible copia incompleta es $O(q^{-0{,}48})$. En los dos primeros niveles hay $k(q-1)$ simples por plano. El resto de los niveles, los huecos añadidos y la forma cero tienen probabilidad conjunta $o(1)$. La media con error $B$ da $h$ exactamente. Las cotas de los soportes de (17) se mantienen por (25) y el grado máximo. En consecuencia las pruebas de §§4–5 dan para esta tabla el valor de (6) con límites coincidentes por (24).

El contraste es más fuerte que fijar una tabla y consultar siempre la misma posición en todas las filas. Hay movimiento conjunto, las etiquetas simples admiten la aproximación sin cota de norma y el límite inferior sobre la aproximación con cota es alcanzable. La [separación por armónicos de B-70](../armonicosp/informe.md) trata otro tipo de imitación de las clases, por bloques de frecuencias en un ciclo. No la uso para deducir (26) ni afirmo que (21)–(25) tengan esa propiedad adicional. Las pruebas (10)–(12) para el intervalo usan los pasos de las verdaderas progresiones. Al guardarse solo su consecuencia (9) se pierde esa distinción.

## 8. Fuentes, controles y relevo

Trabajé en la copia del encabezado, sin remoto Git. Cotejé las indicaciones de los agentes, el procedimiento y la ficha de esta investigación, el estado, el obstáculo y los relevos pertinentes. La consulta del historial y de los antecedentes fuera de los pasos utilizados fue parcial. Para (8) he usado la desigualdad finita con recorte de [B-253](../copias_filas/informe.md) y el argumento por bloques de [B-292](../entropia_p/informe.md). Para (10) se ha dado la prueba con su nuevo corte. Los modelos y la obstrucción de la ronda 8 se emplean para comparar el alcance. Los demás paquetes de la ficha son antecedentes, no se presupone que sus criterios condicionales estén demostrados. Al cotejar la referencia local en la revisión final, `main` era `d3c0c974ad7b16e743faf44fc362ca1cc06af7e2` con versiones 108/13/218. No se modificaron las fuentes, los verificadores de la ficha ni los procedimientos respecto de la copia. La revisión de B-292 ya se había incorporado en esa referencia.

Huellas SHA-256 de las fuentes y del control.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
81569464d1e2a73644490ccc1a121e001b19d9e941941763aa9d6d090406f6a8  concentracion/ronda8/rango.md
855f21b2781232615d6a487a59d001544d2c34e90e60cc2e75bee1c848fb2061  concentracion/ronda8/cubico.md
32ce2fed7f9ca2605c9c3f71f747d97dc0a8046f3a5f73b9d671db18ce6e6b02  concentracion/ronda8/fuga.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
12346e5260387088df7ed29e3b73d537ba72cdc518884dd2d5feeb0df98a9e0e  research/packets/armonicosp/informe.md
aa29fc63affa596061bbcd228ac4edb6c6fb1b27ada4d299d7c4ee4f1c33f42b  research/packets/grado_frec/alcance.md
9233ee33e5a86c7e9ec285f13f38442cc5487428afb3c1914266641936985fb1  research/packets/cuadrado_uniforme/alcance.md
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
bb12bf634b0bbd592351d5f340e7a928edf2c5b0a84b61e1884edf5a7b802b78  research/packets/entropia_p/informe.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
155ed7d6ae012eab1771de1621c96699abfbb492182377c11b4bd2acc3403723  research/packets/rango_producto/verificar.py
~~~

En Linux x86_64, Python 3.12.14 y Git 2.56.1, para los directorios de los seis controles de la ficha y el propio, se usaron las órdenes siguientes cambiando el nombre de la carpeta.

~~~sh
for f in armonicosp grado_frec cuadrado_uniforme ondas_exactas copias_filas operador_filas rango_producto
do
  python3 "research/packets/$f/verificar.py"
  python3 -O "research/packets/$f/verificar.py"
  python3 "research/packets/$f/verificar.py" --self-test
  python3 -O "research/packets/$f/verificar.py" --self-test
done
git diff --cached --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/rango_producto --allow-no-receipt --strict-warnings
~~~

Códigos 0, 0, 10, 10 y marcadores de control y violación en cada directorio. El control de espacios preparado no dio diagnósticos. El control público de la copia dio 2642 archivos, 482 módulos, 279 lemas y objetivos, 153 investigaciones y 5 reservas. Compuerta estática sin errores ni avisos. Pruebas exactas del programa propio.

* En $n=173$, con $5,7,11,13$, $H=14$ y $Y=3$ y una posición inicial por primo, se contrastaron ocho pares de filas mediante suma directa con extremos y coeficiente constante del producto de Laurent en (11). Se obtuvieron 99 sitios vacíos, 62 simples, diez dobles y dos triples. En (12) se comprobaron todos los vectores no nulos con norma máxima hasta tres. El máximo de la probabilidad por $Y m$ fue uno. En el ensayo adversario se retiró una sola cuenta del coeficiente constante de los núcleos fuera de la diagonal. En la diferencia $(5,0,0,0)$ aparecieron $744202881657$ y $743886445818$ en lugar de la igualdad.
* Comprobé los márgenes de exponentes, los factores de escala y la coincidencia algebraica para tres valores de la masa y distintos cocientes, incluido el caso de energía nula en los ajustes de escala.
* En una miniatura de (21) con cuatro letras, $q=k=3$ y sin el parámetro $r$, se enumeraron 81 etiquetas, 3240 parejas de multiplicidad seis y 5832 ternas de multiplicidad uno. Cada etiqueta tiene 720 posiciones, 456 de ellas simples. Con $n=86400$ esto da peso $1/120$ y las parejas exactas. Se verificaron además 34 correlaciones en las dos geometrías de (22) para cuatro tamaños y 1728 contrastes de desplazamiento de las últimas letras sobre el cuerpo de nueve elementos. Los ensayos no sustituyen las pruebas de existencia y las estimaciones uniformes.

**Conclusión y siguiente prueba.** La separación cuantitativa entre rango con cota y sin cota de norma se demuestra al suponer $w\to0$, y hay igualdad asintótica en (6) bajo (7) o la precisión por filas de (20). La demostración no da un aproximante por debajo de (5). El ejemplo del §7 supera simultáneamente los controles de parejas, ternas y segundo momento matricial. Una prueba que solo conserve esas propiedades no puede bajar $1/e$.

Para atacar (5) queda por aprovechar que en (3), al fijar $y$ y variar la traslación $j$, **cada** acierto es una clase completa de $j$ con fase afín en $x$. En el ejemplo se eligen direcciones y etiquetas activas por plano. El ensayo siguiente sería contrastar simultáneamente dos consultas en la misma fibra de $p$ y varias traslaciones de $j$ por un paso $pq$ para conservar dos aciertos. Para cada $p,q$ se conserva el entero módulo ambos y se disponen $n/(pq)+O(1)$ traslaciones de toda la lista antes de recortar por grados. La estimación (9) ya ha promediado en $j$ antes de cotejar dos traslaciones y no da esa simultaneidad. Este ensayo queda abierto. No he ejecutado Lean para esta investigación escrita.
