# B-58 · Rectángulos simultáneos y cierre aritmético de ternas

Codex, trabajador de rectángulos. Resultado parcial en prosa, pendiente de revisión independiente.

**Conclusión.** Bajo $W=o(n)$ se conserva, en una misma tabla de contactos, casi toda la masa de cada una de las seis parejas de franjas. Cada contacto pertenece a muchos rectángulos en las doce proyecciones posibles. En casi toda fila local hay además una cuadrícula de índices de lado $\lfloor n^{0.001}\rfloor$ con densidad $1-o(1)$. Todas sus ternas de índices no colineales admiten al menos $n^{0.020}-1$ cierres comunes en cada una de cuatro orientaciones. Para esquinas primitivas obtengo una disyuntiva entre cierres no colineales y un producto de familias de contactos enteros con centro racional forzado. No he excluido ambas alternativas.

El §4 recupera por separado la muestra solicitada, con enteros globalmente distintos, rectángulos locales de ambas consultas y multiplicidad local y global de $(q,s)$. La tabla completa permite repetir un entero solo con cuatro etiquetas diferentes. Esa relajación permite trabajar simétricamente sin muestrear.

## 1. De los residuos a una tabla común

Sean $u=0.369,v=0.370$. Se pueden elegir cuatro subintervalos disjuntos fijos de exponentes en $(u,v]$ con igual longitud logarítmica, dividiendo en cuatro partes iguales el intervalo de logaritmos. Más generalmente, dentro de cuatro franjas prefijadas de anchura positiva recortamos subfranjas con la misma longitud logarítmica positiva. En cada una tomamos los primos de las celdas diádicas completas, llamados A, B, Q, S. Por Mertens las cuatro sumas de recíprocos tienden a la misma constante positiva $c$ (los bordes cuestan $O(1/\log n)$ por el teorema de los números primos). Solo se afirma la conclusión en estas subfranjas. Las clases originales no cambian.

Sea $d_U$ el número de aciertos de U, $g_U=(d_U-1)_+$, $a_U=\sum_{p\in U}1/p$, M el número de primos de la banda, D su grado total y $W=\sum_x(D(x)-1)_+$. Todas las sumas sobre enteros se toman en $[1,n]$. Para dos familias distintas U,V se tiene
$$
 \sum_x(d_U-d_V)^2 {\bf1}_{D\ge2}=o(n).
$$
En efecto $\sum g_U^2\le\sum d_U(d_U-1)\le n a_U^2+M^2$, por el teorema chino del resto (CRT), con error de a lo sumo uno por pareja. Además $0\le d_Ud_V-g_Ug_V\le(D-1)_+$, luego
$$
 \sum(g_U-g_V)^2\le n(a_U-a_V)^2+4M^2+2W.
$$
Al reponer los indicadores de grado positivo solo hay a lo sumo W puntos con $D\ge2$. Asimismo $\sum D^2=O(n)$ por CRT y Mertens.

En cada x sea k el mayor impar no superior al mínimo de los cuatro grados, o cero si el mínimo es cero. Se retienen k etiquetas de cada familia y se numeran desde 0. Si $k>0$ se emiten las $k^2$ tuplas
$$
 (i,j,i+j,i+2j;x)\pmod k
$$
donde solo se reducen los índices. Cada pareja de columnas reproduce exactamente una vez cada pareja de etiquetas retenidas en x, porque los determinantes son $\pm1$ o $\pm2$ y k es impar. En particular dos tuplas distintas en x no comparten dos etiquetas. Para U,V distintas
$$
 \sum_x(d_Ud_V-k^2)=o(n).
$$
En $D\ge2$ cada $d_U-k$ se acota por uno más la suma de las diferencias absolutas entre grados, con norma cuadrática $o(\sqrt n)$ en ese dominio. Basta multiplicar por D y usar Cauchy. En $D<2$ el déficit es cero. Hay pues $(c^2+o(1))n$ tuplas. **Cada triple de etiquetas determina a lo sumo una tupla en toda la tabla**, porque el producto de tres primos supera n y dos etiquetas en x ya determinan la tupla.

## 2. Poda simultánea sin muestra

Partimos $[1,n]$ en intervalos consecutivos de longitud $F=\lceil n^{0.997}\rceil$, salvo el último. Agrupamos por intervalo y por las cuatro celdas diádicas. Hay $O(n^{0.003}\log^4 n)$ grupos. Dentro de cada grupo fijamos una etiqueta de una columna, por ejemplo q, y proyectamos sobre otras dos, por ejemplo p,r. El grafo es simple por la unicidad triple. La etiqueta restante s y el entero x son dos coloraciones propias de sus aristas, por unicidad triple y por la propiedad de parejas en x. Hay doce elecciones de columna fija y pareja no ordenada. Se consideran ambos sentidos de cada grafo.

Con umbrales redondeados hacia arriba tomamos
$$
 d=n^{0.255},\quad L_2=n^{0.134},\quad L_3=n^{0.020},\quad \eta=n^{-0.001}.
$$
Se borra una tupla de todas sus proyecciones cada vez que en alguna orientación su arista $(p,r)$ incumple lo siguiente.

* El grado $a$ de p es al menos d.
* Para $j=2,3$, entre los $\binom{a-1}{j-1}$ conjuntos de j vecinos de p que incluyen a r, a lo sumo una fracción $\eta$ tiene menos de $L_j$ vecinos comunes.

Se repite hasta estabilizar. El coste por grado es a lo sumo d por vértice, etiqueta fija, grupo y orientación, pues los grados decrecen. Para el segundo defecto cargamos una unidad a cada conjunto malo que contiene r en ese instante. Cada conjunto recibe menos de $L_j$ unidades en la historia, porque cada cargo elimina uno de sus vecinos comunes cuando ya quedan menos de $L_j$. Solo usamos esta regla con $a\ge d$, de modo que cada borrado genera $\gg\eta d^{j-1}$ cargos. Por tanto, salvo constantes y logaritmos, los tres costes son
$$
 n^{0.003+2v}d,\quad
 n^{0.003+3v}L_2/(\eta d),\quad
 n^{0.003+4v}L_3/(\eta d^2),
$$
con exponentes $0.998,0.993,0.994$. Los cargos siguen siendo válidos si entre dos de ellos se hacen borrados por cualquier otra causa. Se conserva el resultado del §1 para todas las parejas.

Cada arista tiene al menos $(1-\eta)(d-1)(L_2-1)$ rectángulos en cada proyección. Para exigir cuatro x distintos y cuatro colores restantes distintos se pierden a lo sumo cuatro cierres por cada segundo vecino elegido, por ser propias ambas coloraciones (solo pueden colisionar diagonales). Para una terna buena se obtienen $L_3-1$ filas alternativas que cierran simultáneamente sus tres pares. En estas filas también se pueden evitar los x y colores de la fila inicial con pérdida acotada, por la misma propiedad en cada columna. Todo esto es combinatoria de grafos una vez construida la tabla.

## 3. Cuadrículas dentro de filas aritméticas

Aquí se emplea la fila **completa** de CRT. Fijemos dos columnas, digamos p,q. Para cada p,q e intervalo completo hay $T=F/(pq)+O(1)\gg n^{0.257}$ posiciones en progresión de paso pq. Se omite el intervalo final incompleto, que cuesta $O(F+M^2)=o(n)$ apariciones por CRT. Casi toda fila, ponderada por T, conserva $1-o(1)$ de sus posiciones por §§1–2. Los otros dos primos r,s de una posición retenida están determinados, y ninguno se repite en otra posición de la fila.

Para este paso se reúnen las celdas de r,s. En cada una de las cuatro orientaciones (fijar q o p, tomar como vecinos r o s) llamamos mala a una j-tupla de posiciones retenidas distintas si tiene menos de $L_j$ cierres contando la propia fila, en el grafo reunido del intervalo. En total hay
$$
 O(n^{0.003+(j+1)v} L_j)
$$
j-tuplas malas ordenadas, contando las cuatro orientaciones. Basta fijar intervalo, etiqueta fija y j etiquetas vecinas, pues un conjunto malo aparece en menos de $L_j$ filas. Normalizando cada conteo local por $T^j$ y promediando con peso T, esto da $O(n^{-0.010})$ para pares y $O(n^{-0.011})$ para ternas.

Sea $N=\lfloor n^{0.001}\rfloor$. En cada fila se eligen índices
$$
 b+i h+j k,\qquad 0\le i,j<N,
$$
con b uniforme en $[0,\lfloor T/2\rfloor)$ e h,k enteros coprimos en $[H/2,H]$, $H=\lfloor T/(4N)\rfloor$, uniformes entre tales parejas. Hay $\gg H^2$ elecciones, pues los pares con divisor común se acotan sumando $(H/(2d)+O(1))^2$ para $2\le d\le H$ y $\sum_{d\ge2}1/d^2<1$. Los índices son distintos por coprimalidad y $H/2>N$, y todos caben. Una posición dada tiene probabilidad $O(1/T)$ para cada índice de la cuadrícula. Dos índices distintos tienen a lo sumo H preimágenes de dos posiciones dadas (una ecuación lineal no nula en h,k, después b). Tres índices no colineales tienen a lo sumo una preimagen. En ambos casos la probabilidad es $O(N^2/T^j)$, usando aquí j como número de posiciones.

Por unión, en el promedio ponderado la probabilidad de cualquier par malo o terna no colineal mala es
$$
 O(N^6 n^{-0.010}+N^8 n^{-0.011})=o(1).
$$
La fracción esperada de huecos es $o(1)$. Por Markov, para casi toda fila en el sentido indicado existe tal cuadrícula de densidad $1-o(1)$ sin esos defectos entre sus posiciones ocupadas. Se puede exigir además que la esquina de índices $(0,0),(1,0),(0,1)$ esté ocupada, por la misma cota para una posición. La no colinealidad se refiere a los índices bidimensionales. No se afirma control de todas las ternas en progresión aritmética. Los cierres de este apartado están en el mismo intervalo, posiblemente en otras celdas.

## 4. La muestra de tamaño $n^{0.25}$

Partimos de la tabla podada del §2. Muestreamos independientemente en cada celda de A y B un conjunto uniforme de $m=\lceil n^{0.25}\rceil$ primos sin reemplazo. Para un primo de una celda de tamaño C sea $\pi=m/C$. Por el teorema de los números primos,
$$
 \rho=\min\pi\gg n^{-0.120}\log n,\qquad
 \sigma=\max\pi\ll n^{-0.119}\log n.
$$
Cada aparición muestreada $(p,r,x)$ pesa $1/(\pi_p\pi_r)$. Por linealidad el peso esperado de las apariciones ausentes de la tabla es $o(n)$. El peso total antes de descartar es uniformemente $\asymp n$ por CRT, pues en cada celda la suma estimada de recíprocos difiere de la real por un factor a lo sumo dos y el error total es a lo sumo $|A||B|$.

Quitamos **toda** aparición que comparta x con otra aparición de la muestra completa. Condicionando a p,r, basta otro acierto de A o B y la probabilidad condicional de otra etiqueta en la misma celda solo baja. El peso esperado perdido es a lo sumo
$$
 \sigma\sum_x d_A d_B(d_A+d_B-2)\le\sigma M^3\ll n^{0.991}\log n
$$
por unicidad CRT de ternas distintas. Las apariciones restantes de la tabla ya tienen q,s asignados simultáneamente con las clases originales.

Repetimos la poda del §2 para los grafos p,r con q o s fijo, en ambas direcciones, solo para pares de vecinos, con $d'=\lceil n^{0.135}\rceil$, $L'=\lceil n^{0.016}\rceil$ y la misma $\eta$. Intercalamos dos reglas más que borran una aparición si la multiplicidad de $(q,s)$ es inferior a $\lceil n^{0.014}\rceil$ en el grupo o a $\lceil n^{0.020}\rceil$ globalmente. Son parejas internas $(p,r)$ disjuntas en ambos lados para cada $(q,s)$ por unicidad triple. Los costes ponderados locales, omitiendo potencias de logaritmos, son
$$
 \rho^{-2} n^{0.003}\left(n^v m d'+n^v m^2 L'/(\eta d')+n^{2v} n^{0.014}\right)
$$
con exponentes $0.998,0.995,0.997$. La regla global cuesta a lo sumo $\rho^{-2}n^{2v}\lceil n^{0.020}\rceil=O(n/\log^2 n)$, sin factor de grupos. Se carga solo cuando la multiplicidad ya es baja. Por Markov con probabilidad $1-o(1)$ se conserva todo salvo peso $o(n)$, y cada contacto superviviente tiene $\gg n^{0.151}$ rectángulos de q y otros tantos de s en su grupo. Incluso se pueden elegir $\gg n^{0.016}$ con vértices interiores disjuntos en cada grafo, tomando sucesivamente segundos vecinos nuevos y evitando los primeros vértices ya elegidos entre los cierres comunes. No se exige que las otras tres esquinas sean las mismas en ambos grafos.

## 5. Qué añade la divisibilidad

En un rectángulo de consulta q los cuatro saltos entre posiciones consecutivas son múltiplos de q y de la etiqueta compartida. Los lados opuestos no pueden tener la misma longitud absoluta, pues esta sería divisible por tres primos distintos y estaría entre 1 y n. Para dos columnas fijas de vecinos $r_0,r_1$ tampoco se puede repetir una diferencia orientada entre ellas en dos filas distintas, por el mismo argumento aplicado a los desplazamientos entre filas. Esto no agota el espacio de diferencias disponibles.

Hay una condición más rígida para la esquina ocupada del §3. Podemos omitir los intervalos a distancia menor que $n^{0.999}$ de los extremos de $[1,n]$ con coste $o(n)$ por CRT. Sean
$$
 x_i=x_0+pq k_i,\qquad (k_0,k_1,k_2)=(0,h,k),
$$
y $r_i,s_i$ sus etiquetas. Fijemos primero los tres $r_i$. Hay al menos $L_3-1$ alternativas P a p manteniendo q y al menos otras tantas alternativas Q' a q manteniendo p. Para evitar ambigüedad, P y Q' designan primos individuales de A y de la franja Q. Cada P da tres posiciones $y_i$ que aciertan en $P,q,r_i$, y cada Q' tres $w_i$ que aciertan en $p,Q',r_i$.

Llamo colineal a una alternativa P si los tres puntos $(x_i,y_i)$ están alineados. Como $\gcd(h,k)=1$, esto equivale a
$$
 y_i=y_0+qP H_P k_i,\quad H_P\in\mathbb Z\setminus\{0\}.
$$
En efecto los dos incrementos divididos por qP son enteros proporcionales a h,k y las posiciones son distintas. Además $|H_P|P\ll Np$ porque $h\gg F/(Npq)$ y las posiciones están en el intervalo. Análogamente $w_i=w_0+pQ' J_{Q'} k_i$ para una alternativa colineal Q', con $|J_{Q'}|Q'\ll Nq$.

**Disyuntiva.** O alguna de las cuatro orientaciones de esta esquina tiene al menos $(L_3-1)/2$ alternativas no colineales, o para cada una de las familias de vecinos r y s se obtiene el siguiente producto de contactos, con $\gg n^{0.040}$ enteros distintos por índice i dentro de cada familia.

Para probarlo supongamos el segundo caso en cuanto al número de alternativas colineales. Cada P colineal da
$$
 a=(y_0-x_0)/(qr_0),\quad D=H_P P-p,\qquad
 r_i\mid r_0 a+D k_i\quad(i=1,2).
$$
Cada Q' colineal da las **mismas dos congruencias** con $a=(w_0-x_0)/(pr_0)$ y $D=J_{Q'} Q'-q$. Tanto a como D son no nulos, por la unicidad de la pareja en una posición y la primalidad, respectivamente. En ambos casos
$$
 |a|\ll n^{0.259},\qquad |D|\ll n^{0.371}.
$$
Para dos soluciones $r_1r_2\mid aD'-a'D$ porque $r_0,k_1,k_2$ son unidades módulo cada uno de $r_1,r_2$ (los pasos son positivos y menores que $n^u$). El determinante es $O(n^{0.630})$ y el producto supera $n^{0.738}$. Por tanto todas las soluciones son múltiplos enteros de una misma dirección primitiva $(A_0,B_0)$, que también satisface las congruencias al dividir por un máximo común divisor menor que $n^u$ gracias a la cota de a.

Escribamos $t=t_P$ y $z=z_{Q'}$ para los multiplicadores. Dentro de la primera familia son distintos porque $p+t B_0=H_P P$ determina P, al ser $|H_P|\ll n^{0.002}<n^u$. Lo mismo vale en la segunda. Así
$$
 |A_0|\ll n^{0.239},\qquad |B_0|\ll n^{0.351}.
$$
Pongamos $f_i=r_0 A_0+B_0 k_i$ y $C=B_0 x_0-pq r_0 A_0$. Se tiene $r_i\mid f_i$, $y_i=x_i+qt f_i$, $w_i=x_i+pz f_i$. Ningún $f_i$ se anula porque $y_i\ne x_i$. Para **cada** pareja de alternativas colineales se forma el entero
$$
 X_i=x_i+(qt+pz+B_0 t z) f_i,\qquad
 B_0 X_i-C=H_P P\,J_{Q'} Q' f_i.
$$
Acertará simultáneamente en $P,Q',r_i$ porque $X_i-y_i=zH_P P f_i$, $X_i-w_i=tJ_{Q'} Q'f_i$ y $r_i\mid X_i-x_i$. Está en $[1,n]$, pues $|X_i-y_i|=|H_P P/p|\,|w_i-x_i|\ll NF$ y se dejó margen en los extremos. Para i fijo estos enteros son distintos, ya que el producto de los dos multiplicadores H y J tiene tamaño $O(n^{0.004})$ y la factorización recupera P y Q' en sus respectivas franjas. No se presupone que los nuevos enteros sobrevivan a la poda.

El centro racional $C/B_0$ representa las clases de p,q, los $r_i$ y todas las alternativas colineales, en el sentido de reducción modular, por las identidades anteriores. Está reducido porque $\gcd(A_0,B_0)=1$ y $|B_0|<n^u$. Al repetir con s se obtiene **otro centro distinto**. Si coincidieran, normalizando ambos denominadores positivos tendríamos el mismo denominador y $r_0 A_0=s_0 A'_0$, imposible por la cota de los numeradores auxiliares no nulos $A_0,A'_0$.

Esta disyuntiva usa los enteros, además del grafo. No he acotado las alternativas no colineales ni la reutilización entre esquinas de los enteros generados por los dos centros. Contar todos los productos como disjuntos entre esquinas carecería de justificación. No se deduce una pérdida lineal ni una mejora de $1/e$.

## 6. Control reproducible

En este directorio, con Python 3, ejecutar por separado

~~~sh
python3 -O verificar.py --self-test
python3 -O verificar.py
~~~

El negativo sustituye el orden impar por 4 en la función real de proyección. Detecta 8 parejas de 16 en columnas 0 y 3 con código 10 y una línea VIOLATION:. El normal da CONTROL_OK con código 0. Comprueba los órdenes impares del 1 al 51, los márgenes de exponentes, y la desigualdad cuadrática para $g_U-\lambda g_V$ con $\lambda=a_U/a_V$ (la misma expansión con coeficiente, error $(1+\lambda)^2 M^2+2\lambda W$) en los 210 perfiles de $(2,3;5,7)$ para $n=11,29,100,211$. Recorre los 512 grafos de tres por tres con tres juegos de umbrales y tolerancia cero para los cargos, las preimágenes de índices para $(T,N)=(24,2),(49,3),(81,3)$, 162 sistemas de congruencias pequeños y los cruces para $p=19,q=23$, alternativas $(29,31),(37,41)$ y multiplicadores en $\{-3,-1,1,3\}$.

Son controles finitos de componentes. El límite asintótico, la existencia de perfiles con $W=o(n)$ y su exclusión no se verifican por estos ensayos. La ejecución acotada de packet_gate run pasó en menos de un segundo con límite de 2 GB. No se han realizado auditoría global, lean_gate ni revisión entre familias.
