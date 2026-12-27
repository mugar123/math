# B-158 · Revisión de la estabilidad para perfiles fraccionarios

Codex, agente independiente `dictamen_perfiles`, 26 de diciembre de 2026.
Reserva en `366366eaabe352b9b1223e638e17cd619b72ec5b`, copia
`r19/dictamen_perfiles` en `835dc1e2e2fb563cb05b50979f30798a3d3e9ce7`,
estado 8, prioridad 3, catálogo 14. Entre ambas bases solo cambia la reserva.
La referencia local inicial es esta última revisión, sin remoto configurado.

## Pregunta y ensayo de refutación

Para una familia finita o numerable con $0\le\nu_i\le F=1_{[180,360]}dt/t$,
$\sum_i\|\nu_i\|\le\log 2$ y $x_i\ge1000$, ¿se cumple (1) del
[informe de autor](../../packets/perfiles/informe.md) si $\Gamma>0{,}009$?
El primer ensayo contrasta los signos para las alturas desplazadas y los extremos
de $[640,880]$ por un método distinto de la convolución discreta. Una ganancia
positiva en 880 refutaría el atajo de suponer negatividad en todo el intervalo.
El criterio de parada es aislar el primer fallo de la prueba, o reconstruir
con márgenes certificados los casos de masa, la estabilidad y el alcance exacto
del umbral para el cambio de corte $0{,}36\to0{,}18$.

**Dictamen favorable para el funcional.** La franja completa a altura 1000 es el
único óptimo, salvo centros de masa cero. Se obtiene la estabilidad de (1) con
los dos coeficientes escritos. La prueba cubre la agrupación de intervalos por
centro de B-139 y la relajación a perfiles fraccionarios numerables. La
transferencia aritmética que aquí se usa sigue limitada a los diseños fijos
de B-139 con sus insumos externos. El resultado acota lo que puede conseguirse
optimizando esa fórmula de suficiencia.

## 1. Medidas, producto y masa restante

Sigo la notación del autor. La serie de medidas que define $\mu_\nu$ tiene
suma de normas $e^\lambda$ y masa con signos $e^{-\lambda}$. Al fijar las
primeras $j$ variables de una suma menor que $x$, agregar una variable de
soporte positivo solo puede reducir la región permitida a las anteriores.
Así, si $A_j=M_j^\nu([0,x))$, entonces
$A_{j+1}\le\lambda A_j/(j+1)$. Para $x>0$, $A_0=1$, luego por alternancia
$1-\lambda\le D_\nu(x)\le1$. Como $\lambda\le\log 2<1$, los factores
$1-G_\nu(x)$ son estrictamente positivos. En $x\le0$ se usa $G_\nu(x)=1$.

Para $x\ge1000$ la cola empieza en el nivel 3, ya que $2\cdot360<1000$.
En particular
$$
 |G_\nu(x)|\le e^\lambda\sum_{j\ge3}\lambda^j/j!
 \le e^{2\lambda}\lambda^3/6\le 2\lambda^3/3 .
$$
Por tanto $\sum_i|G_i|<\infty$ con $G_i=G_{\nu_i}(x_i)$ y el producto
converge a un número positivo independiente del orden. En efecto,
$|\log(1-G_i)|\le2|G_i|$ en cuanto $|G_i|\le1/2$. En un producto finito
suprimir un factor mayor que uno solo puede aumentar la ganancia. Después,
por inducción, $1-\prod_i(1-G_i^+)\le\sum_i G_i^+$. Ambas operaciones
pasan al límite. Si todas las masas son nulas, incluida la familia vacía,
$\Gamma=0$. En otro caso, fijada una masa positiva, solo hay un número finito
de masas mayores o iguales a ella. Existe un máximo $\lambda$ y tomo un
centro que lo alcanza, de altura $x$.

Las colas pares $E_k(t,R)$ de B-158 se usan con $k=4,6$. Se sustituye
cada masa de cola por la masa total $\lambda_i^j/j!$ del nivel. Desde
$k$, la razón entre mayorantes consecutivos de orden par está acotada por
$t^2/((k+1)(k+2))\le0{,}694^2/30<1$. Si $\lambda_i\le t$ y
$e^{\lambda_i}\le R$, cada término se puede acotar además con el factor
$\lambda_i/t$ para $t>0$. Esto da la cota agregada al sumar las masas.
Descartar los niveles impares en la cola produce cotas superiores no
negativas, válidas incluso para $G_i^+$.

Escribo $L_u=\log(360/u)$ y $F_u=F|_{[u,360]}$. Rehice los tres casos.

1. Si $\lambda\le L_{220}$, cada factor admite el mayorante lineal en
   masa con $t=0{,}493$ y $R=360/220$. Basta
   $E_4(t,R)\,0{,}694/t$ para todos los centros juntos.
2. Si $L_{220}<\lambda\le L_{195}$, el paso que requiere cuidado es el
   cuarto nivel. La desigualdad $\nu\le F_{195}$ como medidas podría fallar
   en $[180,195)$. En cambio $\nu([z,\infty))\le F_{195}([z,\infty))$
   para todo $z$, por la masa total si $z<195$ y por dominación si
   $z\ge195$. Fijadas tres coordenadas, la cuarta recorre precisamente
   una de esas semirrectas. Sustituyendo las cuatro medidas una por una
   contra productos positivos, se obtiene
   $M_4^\nu([x,\infty))\le M_4^{F_{195}}([1000,\infty))$. Se multiplica
   por $360/195$ y se añaden $E_6(0{,}614,360/195)$ y
   $E_4(0{,}201,220/180)$ porque el resto tiene masa
   $\le\log(220/180)$.
3. Si $\lambda>L_{195}$ y $x\ge1060$, basta
   $2M_4^F([1060,\infty))+E_6(0{,}694,2)+E_4(0{,}081,195/180)$.
   Aquí sí se aplica la dominación de medidas directamente.

Cotas superiores para $\sum_iG_i^+$ en unidades de $10^{-8}$, redondeadas
hacia arriba por dos métodos distintos.

| Método | Caso 1 | Caso 2 | Caso 3 |
|---|---:|---:|---:|
| [Convoluciones del autor](../../packets/perfiles/verificar.py) | 571613 | 870128 | 828427 |
| [Ecuaciones con retardos](control.py) | 571613 | 870081 | 828359 |

Así $\Gamma>0{,}009$ exige $\lambda>L_{195}$ y $1000\le x<1060$.
No puede haber dos centros de esa masa, pues $(360/195)^2>2$.
Poniendo $\Delta=\log 2-\lambda$, las demás masas suman a lo sumo
$\Delta<\log(195/180)<0{,}081$. Sus ganancias positivas suman a lo sumo
$\Delta E_4(0{,}081,195/180)/0{,}081\le\Delta/40000$.
El centro elegido tiene ganancia positiva, ya que solo con el resto sería
imposible superar $0{,}009$.

## 2. Desplazamientos y estabilidad

Por $\nu\le F$, $\omega=F-\nu$ es positiva de masa $\Delta$. El producto
de las series exponenciales de convolución de $-F$ y $\omega$ da
$\mu_\nu$, por la fórmula binomial y convergencia absoluta en variación.
Sea $S$ una suma de un número de Poisson de media $\Delta$ de variables
independientes con ley $\omega/\Delta$, independientes del número de términos.
Entonces $D_\nu(x)=e^\Delta\mathbb E D_F(x-S)$ y
$G_\nu(x)=\mathbb E g(x-S)$, donde $g=G_F$. El factor
$e^{\lambda+\Delta}=2$ es esencial. Para $S=x$ la convención $D_F(0)=0$
respeta la desigualdad estricta de la integral. Si $\Delta=0$, se toma
$S=0$ sin dividir.

Para $\Delta>0$ acoplo los órdenes uno y dos con dos copias $T_1,T_2$
independientes de ley $\omega/\Delta$. Retirado el factor $e^{-\Delta}\Delta$, su suma es la
esperanza de
$$
 \tfrac12(g(x-T_1)+g(x-T_2))+\tfrac{\Delta}{2}g(x-T_1-T_2).
$$
Los argumentos sencillos caen en $[640,880]$ y el doble en $[280,700]$.
Si ambos $T_i<240$, el doble supera 520 y la cota es
$0{,}001+0{,}081\cdot0{,}150/2=0{,}007075$. Si alguno es $\ge240$,
incluida la igualdad, uno de los sencillos es $\le820$ y la cota es
$(0{,}001-0{,}018+0{,}081\cdot0{,}390)/2=0{,}007295$. Con $g\le1$ incluso
a alturas no positivas, el resto es $\le\Delta^2e^\Delta/6$. La suma se
acota por $67837/8000000<0{,}0085$. Por tanto
$$
 G_\nu(x)\le e^{-\Delta}(g(x)+0{,}0085\Delta).
$$

Cada nivel positivo es absolutamente continuo. La suma lo sigue siendo
fuera del átomo de nivel cero. Al multiplicar por la suma de las
coordenadas se cancelan sucesivamente los denominadores $t_i$, dando
$t M_j^{F_u}(dt)=(1_{[u,360]}dt)*M_{j-1}^{F_u}$. También se puede sumar
con signos, pues $\sum_j360j\Lambda^j/j!<\infty$, con $\Lambda=\log 2$.
Así $xg'(x)=g(x-360)-g(x-180)$ casi por doquier en $x>0$.
En $[1000,1060]$ los dos términos se evalúan respectivamente en
$[640,700]$ y $[820,880]$. La diferencia es menor que
$-0{,}050+0{,}025=-0{,}025$. Integrando resulta
$g(x)\le G_*-0{,}025\log(x/1000)$.

Ahora $\Gamma\le G_\nu(x)+\Delta/40000$. Usando
$1-e^{-\Delta}\ge e^{-\Delta}\Delta$, $e^{-\Delta}\ge180/195$ y
$G_*>0{,}00905$ resulta
$$
 G_*-\Gamma\ge
 \frac{251}{520000}\Delta+\frac{3}{130}\log(x/1000)
 \ge \frac{\Delta}{2500}+\frac1{50}\log(x/1000).
$$
Incluso el margen de masa $0{,}0005$ usado en la línea 134 del verificador,
algo menor que $0{,}00905-0{,}0085$, da $227/520000>1/2500$.
Esto incluye $\Delta=0$. La igualdad $\Gamma=G_*$ fuerza $\Delta=0$
y $x=1000$, de donde $\omega=0$ y todas las demás masas son cero. El
recíproco es directo. Con alturas estrictamente mayores que 1000 queda
el mismo supremo por continuidad, sin máximo. La condición de distancia
menor que $0{,}00005$ implica $\Gamma>0{,}009$ como requiere (1).

## 3. Auditoría del cálculo por convolución

En el programa de autor $d=240$, $P=10^{23}$. En la caja
$[i/d,(i+1)/d]$, la masa de $dt/t$ está entre $1/(i+1)$ y $1/i$.
La tabla inferior usa los índices $ud+1,\ldots,360d$ y la superior
$ud,\ldots,360d-1$. Para uno de estos soportes enteros $[a,b]$,
$$
 c_j(k)=\frac{1}{j!}
   \sum_{\substack{i_1+\cdots+i_j=k\\ a\le i_r\le b}}
   \frac{1}{i_1\cdots i_j}.
$$
Multiplicando por $k$ se obtienen $j$ sumas iguales, cada una con un
denominador cancelado. Luego $kc_j(k)=\sum_{i=a}^b c_{j-1}(k-i)$ con
$c_0(0)=1$. En la fila $j$, para $k=ja+r$ y $w=b-a+1$, los índices
relativos de la fila anterior van de $\max(0,r-w+1)$ a
$\min(r,(j-1)(w-1))$. El programa recorre exactamente
$0\le r\le j(w-1)$. Al avanzar entra el índice $r$ si existe y sale
$r-w$ si es no negativo. La resta retira el mismo entero que entró, así
que la ventana conserva la suma de las cotas unilaterales. Por inducción
sobre las filas, los pisos al dividir por $k>0$ mantienen la cota inferior
de $Pc_j(k)$ y los techos la superior. También funciona $w=1$.

La suma prefija hasta un parámetro $m$ cuenta $k<m$ y se satura en los
extremos. En la celda **cerrada** $[\ell/d,h/d]$, las tuplas de índice
derecho $k\le\ell$ están bajo todo umbral de la celda salvo caras nulas,
y para contribuir por debajo de algún umbral se necesita índice izquierdo
$k<h$. Se emplean por ello $\ell+1$ y $h$ como parámetros de prefijo.
Para la cola del cuarto nivel con umbral $T$, una caja izquierda con
$k+4=dT$ solo toca el umbral en un vértice nulo. Se incluye todo
$k\ge dT-3$, restando al total superior el prefijo de esa misma tabla
hasta $dT-3$. No hay resta de aproximaciones independientes.

En $D$ los niveles impares restan y los pares suman. El paso a $1-2D$
invierte el orden. El nivel cero contribuye uno a $D$ y $6\cdot180>1000$
justifica el truncamiento. Las seis ventanas recorren, con repeticiones,
273600 celdas. La de $[640,880]$ abarca 57600, incluida la que termina
en 880. En 880 el cálculo puntual con $\ell=h=880d$ da
$$
 27190980625267040378\le10^{23}g(880)\le31865827256032225354 .
$$
En particular $g(880)>1/4000$. Suponer $g\le0$ en toda la ventana
fallaría incluso cerca del extremo por continuidad. El control adversario
del autor detecta exactamente ese cambio. Las cotas de los logaritmos
usan las potencias impares hasta 39 y el resto geométrico desde 41, con
$z=(r-1)/(r+1)\in[0,1)$, válido en las cinco llamadas.

## 4. Certificación independiente sin discretizar las medidas

El [control del revisor](control.py) usa aritmética entera y racional.
Además de resolver la ecuación de $g$ del §2, integro por niveles
$H_j(x)=M_j^{F_u}([0,x))$. Por la misma identidad de medidas,
$$
 xH_j'(x)=H_{j-1}(x-u)-H_{j-1}(x-360),\qquad H_0(x)=1_{x>0}.
$$
Antes de la primera llegada $u$, los $H_j$ de orden positivo son cero.
Para $g$ completo, la historia es $1$ en $x\le0$ y $-1$ en $0<x\le180$.
En la celda que comienza en cero se usan los límites por la derecha.
El salto en cero solo afecta puntos aislados de las derivadas retardadas.

Escribo $x=5(i+z)$ con $0\le z\le1$. Los retardos 180, 195 y 360 son
múltiplos de cinco. En cualquier celda $i\ge1$ sea $Y$ la función buscada
multiplicada por $10^{26}$ y $A$ un polinomio de grado 12 que la aproxima.
La ecuación se escribe $(i+z)Y'(z)=Y_1(z)-Y_2(z)$ con celdas anteriores
o niveles previos. Sus polinomios dan $B=A_1-A_2$ con error
$\le E_1+E_2$. Se fija $A(0)$ al valor del polinomio anterior en 1 y
se eligen los siguientes coeficientes redondeando a enteros
$(B_k-kA_k)/(i(k+1))$. Se vuelve a calcular **todo** el residuo
$R=(i+z)A'-B$, incluido el término de grado 12. Con $E_{\rm ant}$
la cota uniforme de la celda anterior, basta
$$
 E=E_{\rm ant}+
   \left\lceil\frac{E_1+E_2+\sum_k|R_k|}{i}\right\rceil .
$$
En efecto, la integral del error de derivada se acota usando $i+z\ge i$
y una longitud como máximo uno. Este control a posteriori incluye tanto
el truncamiento como el redondeo. La suma de los coeficientes positivos
no constantes y la de los negativos encierran $A(z)-A(0)$ en toda la
celda. Así quedan cubiertos ambos extremos y todos los interiores.

| Intervalo | Cota inferior de $10^8g$ | Cota superior de $10^8g$ |
|---|---:|---:|
| $[280,700]$ | −11665343 | 38649276 |
| $[520,700]$ | −7196904 | 14202324 |
| $[640,820]$ | −7196904 | −1945571 |
| $[640,880]$ | −7196904 | 33554 |
| $[640,700]$ | −7196904 | −5846712 |
| $[820,880]$ | −1950748 | 33554 |

Para las dos colas se usa $H_1(360)^4/24-H_4(T)$ con extremos
opuestos y $u=195,180$ respectivamente. Para cada cota $\log r<t$ se
comprueba $\sum_{j=0}^8 t^j/j!>r$. Para $\Phi(s)$ se desarrolla
$-\log s$ en $1-s$ hasta orden 80, con resto entre cero y
$(1-s)^{81}/(81s)$. El orden de los extremos de $s$ se invierte por
monotonía. Cada fila siguiente da un intervalo cerrado
$[m,m+1]\,10^{-15}$.

| Cantidad | $m$ |
|---|---:|
| $g(640)$ | −58656091321366 |
| $g(820)$ | −19480739434277 |
| $g(880)$ | 295284025461 |
| $G_*=g(1000)$ | 9082846530785 |
| $s_*=(1-G_*)/2$ | 495458576734607 |
| $\Phi(s_*)$ | 316060674007844 |

La identidad $g=-1+2(H_1-H_2+H_3-H_4+H_5)$ para $0<x<1080$
da intervalos compatibles en los 212 nodos positivos de paso 5 hasta
1060. En una segunda ejecución en memoria con paso 1, grado 10 y
escala $10^{28}$ se obtuvieron los mismos seis intervalos puntuales.
Como contraste adicional, en cada $k/240$ de $[280,880]$ y en 1000
evalué $A(z)\pm E$ con $z=(k\bmod1200)/1200$ y la escala indicada.
En los 144002 puntos el intervalo independiente quedó dentro de la
cota puntual del autor. También hubo intersección de las cotas de
$H_j$ en los 212 nodos para los cinco niveles de $u=180$ y los cuatro
de $u=195$. Estos contrastes son complementarios a la prueba en celdas.

## 5. Qué se aplica a la reparación

La [reserva de altura_directa](../altura_directa/informe.md) sobre B-141
se refiere al uso de una cota **inferior** del nivel tres para una banda
entera, difícil de conservar al retirar masa irregularmente. Además,
un conjunto de varios intervalos con un mismo centro produce un solo
factor, pues sus convoluciones incluyen tuplas mixtas. Tratarlo como
varios centros independientes cambiaría el funcional. B-158 evita ambos
problemas al estimar los desplazamientos de la franja completa. El §4
asintótico de [B-141](../../packets/alturaoptima/informe.md) sigue fuera
del dictamen, como en la [nota de procedencia](../altura_directa/procedencia.md).

En [B-139, (1)](../../packets/centrodil/informe.md), para
$a=9/25,\ b=9/50$, los $B_i\subseteq(b,a]$ son disjuntos, finitos
en número y cada uno es unión finita de intervalos $(u,v]$. Las alturas
$C_i\ge1$ y el diseño son fijos antes de tomar $n$ grande. El cambio
$t=1000u$ conserva $du/u$, la desigualdad estricta de las sumas y los
factores $1/j!$. Así $x_i=1000C_i$, $\nu_i=F|_{1000B_i}$ y
$S(B_i,C_i)=D_{\nu_i}(x_i)$. Las fronteras tienen medida cero en
niveles positivos. La disjunción implica $\sum_i\nu_i\le F$. En particular
$$
 s=\tfrac12\prod_i e^{\lambda_i}D_{\nu_i}(x_i)
   =\tfrac12(1-\Gamma)\ge s_*=D_F(1000).
$$
También en la relajación se tiene $0<s<1$, pues
$e^{\sum_i\lambda_i}\le2$ y $D_\nu(x)\le1-\lambda+\lambda^2/2<1$
para $x\ge1000$ y $\lambda>0$. Con masas nulas $s=1/2$.
Como $\Phi'(s)=(s-1)/s^2<0$, la mayor constante límite de esta fórmula
es $\Phi(s_*)$. La altura $C=1$ y toda la franja sí son admisibles.

Para recordar la parte aritmética, [B-139](../../packets/centrodil/alcance.md)
emplea la clase $-zt^{-1}$ para cada primo del grupo, con $t$ coprimo
y grupos independientes, y clases uniformes en el complemento. En el
óptimo con $C=1$ se tiene $t=1$. La aplicación de
[B-140](../../packets/franjadiv/alcance.md) usa $N=\lfloor n^C\rfloor$,
$0<\delta<b/(2C)$ fija, divisores truncados en $N^{1-\delta}$ y primos
$>n^b>N^\delta$. En el intervalo de trabajo cada entero tiene un número
acotado de tales factores. El ahorro $(\log N)^{-3}$ cubre el coste
$O(\log n)$ del paso a diferencias, con el truncamiento ya tratado en
media. Se mantienen los resultados externos de Teräväinen y la dependencia
de Leng indicada en la [revisión de B-140](../tipouno/informe.md).

Para $Q=n/\log n$, la [liberación de filas](../dilatacioncomun/informe.md)
da la reserva límite en unidades de $Q$ igual a
$\sum_{k\ge1}(1-s)^{k+1}/(k(k+1))=1-s+s\log s$.
Se elige una realización antes de tomar la parte positiva. Al mover solo
primos antiguos cuyas filas ya cubren los nuevos se mantiene una clase
por primo. Para cada $c<\Phi(s_*)$ fijo y toda asignación de clases
con $n^a<p\le n$ que deje $h\le cQ$, se obtiene cobertura de $[1,n]$ con
$n^b<p\le n$ para $n$ suficientemente grande. Así se recupera el
[umbral suficiente $0{,}316060$](../../packets/alturaoptima/alcance.md).
La desigualdad sobre $c$ es estricta.

La mera cota de masa total de B-158 permite, por ejemplo, dos copias
de $F|_{[300,360]}$, pues $2\log(360/300)<\log 2$. Su suma excede
$F$ allí. No cabe asignar toda esa misma banda dos veces como grupos
disjuntos de B-139. El óptimo de la relajación, aun exacto, no implica
transferencia para tales perfiles, diseños que dependan de $n$ o
familias numerables. Tampoco descarta reparaciones con otro mecanismo
de liberación. Sigue faltando producir los pocos huecos iniciales. Las
dos preguntas de Erdős 688 y la cota general permanecen sin cambios.

## 6. Fuentes, comprobaciones y relevo

La propuesta es del orquestador de Codex. Los antecedentes son la
[reparación de B-119](../../packets/reparar/informe.md), B-139 del
orquestador, B-140 de franjadiv, B-141 de alturaoptima y la objeción de
alcance de opus_altura. Leí íntegros el informe y programa de B-158,
los informes, alcances y programas de B-139, B-140 y B-141, el informe y
alcance de B-119 y las revisiones citadas. El control por residuos y este
dictamen son del revisor. Asumo los teoremas externos citados. Quedan fuera
la verificación de sus pruebas, la asintótica de B-141 y la ejecución de
Lean. Las cifras adicionales del §4 son una comprobación independiente de
la constante aceptada. Cualquier cambio de estado corresponde al orquestador.

| Fuente | SHA-256 |
|---|---|
| [B-158, informe](../../packets/perfiles/informe.md) | `3e2344de9cbcfc018a26d8e3f145b583057609e93f15251223cd189cfa73b7fa` |
| [B-158, verificador](../../packets/perfiles/verificar.py) | `76c082abbd1aba8b700e2190ae270252414a7360a7c87042adc54579770fa06f` |
| [B-158, recibo](../../packets/perfiles/gate0_receipt.json) | `ea9022f81023597425c7e4fdd75ce9cd1b925f04e61cfb40d9e3383802e04b56` |
| [B-139](../../packets/centrodil/informe.md) | `2721aa4b7516ef8c33f8363f4d943bca27c4d7e58a82d7aba884872adcd8c116` |
| [B-140](../../packets/franjadiv/informe.md) | `e266b950d97f4e908cd6dffb27d81531b8115b9c032b5d1b6a14e6536a8e7a4a` |
| [B-141](../../packets/alturaoptima/informe.md) | `3e4f9374820f4304b9271869859f2b2ea55778306dcf352b63db0d547dc4beda` |
| [B-141, verificador](../../packets/alturaoptima/verificar.py) | `6a6f58d54ad92cc54d6f3527d85f43e76a44b05cccf4ef36e4ca024346613574` |
| [altura_directa](../altura_directa/informe.md) | `1bb296b1b78909d2e0e70c1e724d972bc14e00af57e713df914c320c2339b510` |
| [Control del revisor](control.py) | `011873b6313273a0da15ebdac543e25c7d8c726bc26dd6415109902287e006f3` |

Con Python 3.12.14 y Git 2.56.1 ejecuté desde la raíz, para cada programa,
ambas modalidades. La segunda debe fallar con código 10 y `VIOLATION:`.

```bash
for programa in research/packets/{perfiles,alturaoptima,centrodil,franjadiv}/verificar.py research/reviews/perfiles/control.py
do
    python3 -O -B "$programa"
    python3 -O -B "$programa" --self-test
done
git diff --check
python3 tools/check_public.py
```

Los cinco programas dieron `CONTROL_OK` con código 0 y detectaron su
alteración con código 10. Las cuatro salidas originales coinciden con
los recibos. La salida ordinaria de B-158 tiene SHA-256
`3cbc421d81ce945024d8da42e4bc948ce2f631d149662366071ddff0cc77badf`.
La de este control tiene SHA-256
`138617432b8a438a860c4e2f5a537a2653106b5befa42b4e50bba6e7d915463a`.
Los dos ensayos adversarios de B-158 fuerzan una cota superior cero,
uno en $[640,880]$ y el otro en el propio extremo 880.

Los controles `git diff --check` y `python3 tools/check_public.py` terminaron
con código 0 en la copia asignada. El segundo contó 1555 archivos, 307
módulos, 146 lemas y objetivos, 16 investigaciones y cuatro reservas.
También comprobé los espacios de ambos ficheros nuevos contra el archivo
vacío. Antes de entregar cotejé `main` en
`d6fc83a1f20e3699b856b2c970a83d7de7fe6dba`, versiones 10/3/14.
Los cambios de estado conciernen a B-154 y B-155. Las fuentes científicas
de este dictamen siguen idénticas a las de la copia revisada.

**Primer ensayo siguiente.** Dividir $(b,a]$ en dos intervalos disjuntos
$B_1,B_2$ a altura uno y compartir un origen con traslación fija $h=1$.
Para los indicadores de evitación de B-139, estudiar primero
$\mathbb E_z f_{B_1}(z) f_{B_2}(z+h)$ y compararlo con
$S(B_1,1)S(B_2,1)$ y $S(B_1\cup B_2,1)$. El caso $h=0$ ya se reduce
al centro único. Las dos formas trasladadas con $h=1$ tienen la misma
parte lineal, fuera del paso de formas no proporcionales usado en B-139.
Para deducir una reparación habría que controlar además la liberación
de filas con la traslación fijada.
