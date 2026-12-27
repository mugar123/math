# B-107 · Un reparto fraccionario para clases de primos

Codex en Orca, B-107. Resultado escrito y certificado finito, pendiente de revisión independiente. El argumento usa el teorema de los números primos con resto clásico. No se ha usado Lean.

El margen certificado supera **<!-- const:margen -->0,148821703710<!-- /const -->**. La malla tiene <!-- const:malla -->3840<!-- /const --> celdas, con corte <!-- const:corte -->1/1920<!-- /const -->. Las <!-- const:filas -->24684<!-- /const --> filas contienen <!-- const:terminos -->130213<!-- /const --> trayectorias antes de reflejar. La cota usada para $B$ es <!-- const:densidad -->770890216873219161000823227/100000000000000000000000000<!-- /const -->.

Para comprobarlo, ejecutar `python3 verificar.py` en esta carpeta. El control normal muestra `CONTROL_OK` y termina con código 0. Con `--self-test` se exige al mismo certificado un margen superior a uno y debe obtenerse `VIOLATION:` con código 10. Los decimales aproximados del terminal son informativos. La opción `--constants` regenera las cifras del informe. El programa comprueba además la cuenta de desplazamientos y la reserva de bordes para $n=11,31,127$, $p=5,7,11$, cinco orígenes, todos los puntos y todos los radios enteros $0\le H<p/2$. Es un control de la implementación. La transferencia asintótica se justifica abajo.

La distancia al objetivo de 0,149 es menor que 0,000179. La construcción mejora el umbral de 0,14303 en más de 0,00579. No establece optimalidad.

## Modelo y alcance

Para cada $t\in[\delta,1]$ elegimos aleatoriamente una progresión finita no vacía contenida en $[0,1]$ de paso $t$, permitiendo un solo término. Su medida de depósitos $D$ es la esperanza de la suma de las masas puntuales, integrada contra $dt$, sin normalizar este intervalo. Buscamos $D\ge B\,dx$. El margen es $B-\log(1/\delta)$.

Si se define $C$ como el límite de los supremos de estos márgenes cuando $\delta\downarrow0$, la construcción da una cota inferior para $C$. En efecto, para extender el reparto a pasos más pequeños basta elegir una fase uniforme en $[0,t)$ e incluir todos los términos en $[0,1]$. Al integrar por fases se obtiene exactamente $dx/t$ para cada $t$, por partición en intervalos consecutivos. Los supremos crecen al disminuir el corte y están acotados por $1$, pues el total de depósitos está acotado por la integral de $1+1/t$.

## Lectura del certificado

El verificador abre `certificado.json.xz` con un límite de 16 MiB para el descompresor y exige menos de 8 MB de entrada y de salida. En el JSON figuran $[N,L_0,\text{filas},\text{reserva}]$. Usamos $\delta=L_0/N$, $W=10^{14}$. Una fila $[k,d,a,b,w]$ gasta probabilidad $w/W$ en cada $t=(k+ds)/N$, $0<s<1$. Los extremos de estos intervalos se pueden asignar arbitrariamente. Se toma la progresión con coordenadas

$$
 x_j(s)=\frac{a+jk+(b+jd)s}{N},\qquad j\ge0,\quad a+jk<N,\quad x_j(s)\le1.
$$

Con probabilidad $1/2$ se refleja la progresión respecto a $1/2$, invirtiendo el orden. Las condiciones $0\le a\le k$, $0\le a+b\le k+d$ aseguran que el primer término está en $[0,t]$. En cada instante se retiene un prefijo no vacío porque el paso es positivo. Las elecciones son medibles por tratarse de desigualdades afines y hay una cota fija $1+1/\delta$ para la longitud.

Para cada $j$ con $x=a+jk<N$ ponemos $v=b+jd\ne0$ e $y=\min(N,x+v)$. Por cambio lineal de variable, en las celdas espaciales de índices $\min(x,y)\le i<\max(x,y)$ la contribución a la densidad es

$$
 \frac{wd}{2W|v|}.
$$

Se suma la misma cantidad en las celdas reflejadas $N-1-i$, incluso si hay solapamiento. El recorte de la trayectoria en $1$ deja intacta la velocidad $v/N$. Esta libertad permite utilizar una misma fila aunque cambie la longitud de la progresión en su interior.

Sea $m_i$ la suma de $w$ en las filas activas en la celda temporal $i$, y $R=W(N-L_0)-\sum m_i$. Se comprueba $m_i\le W$. La masa temporal restante vale $R/(NW)$. Si $R>0$, cada vez que se use el sobrante se elige con probabilidad $r_i/R$ la entrada $i$ de la reserva, con $0\le i<N/2$. Se deposita un solo punto uniforme en la celda $i$ o en su reflejada, por mitades. La densidad añadida en cada una es $r_i/(2W)$. Se exige $\sum r_i\le R$ y se completa cualquier resto con un punto arbitrario. Si $R=0$ todas las entradas son cero.

El programa redondea cada sumando de densidad hacia abajo a múltiplos de $10^{-26}$ antes de acumular por diferencias. El mínimo de la tabla es una cota inferior válida casi en todas partes, suficiente para la desigualdad de medidas. Para acotar $\log(N/L_0)$ se extraen potencias de dos hasta tener argumento $1\le u\le2$. Con $z=(u-1)/(u+1)$ se integra la serie geométrica de $2/(1-z^2)$ desde cero. Tras el término de grado $47$ el resto es a lo sumo $2z^{49}/(49(1-z^2))$. Se aplica también a $u=2$. La comparación final usa fracciones exactas.

## Paso uniforme a las clases discretas

Sea $L=\log n$, $c_n=1/e+\xi_n/L$ con $\xi_n$ acotada y $P_n$ los primos en $(n^{c_n},n]$. Sea $F_n$ el máximo sobre distribuciones $\mu_p$ en las clases módulo $p$ del mínimo, para $1\le m\le n$, de $\sum_{p\in P_n}\mu_p(m\bmod p)$. Demostramos directamente

$$
 \liminf_{n\to\infty}\left[L(F_n-1)+e\xi_n\right]\ge B-\log(1/\delta).
$$

Usamos $\pi(x)=\operatorname{Li}(x)+O(x/\log^3 x)$. Para $u=n^{c_n}$, $v=\delta n$ y $n$ suficientemente grande, los primos $u<p<v$ se toman uniformes en sus clases. Por sumación parcial su contribución a cada entero es

$$
 \int_u^v\frac{dx}{x\log x}
 +O\left(\frac1v+\log^{-3}u+\int_u^v\frac{dx}{x\log^3 x}\right)
 =1-\frac{e\xi_n+\log(1/\delta)}L+O_\delta(L^{-2}).
$$

Aquí el término $1/v$ cubre la exclusión de un extremo primo y la expansión se obtiene de $\log((L+\log\delta)/(L/e+\xi_n))$.

Para los $M$ primos en $[\delta n,n]$ tenemos $ML/n=1-\delta+o(1)$. Dividimos $[\delta,1]$ en $M$ intervalos iguales y los asignamos por orden creciente. En el intervalo asignado a $p$ se cumple $|p/n-t|\le\eta_n=o(1)$ uniformemente. En efecto, para $\delta\le s\le1$ la cuenta de primos entre $\delta n$ y $sn$ es $(s-\delta)n/L+O_\delta(n/L^2)$ por integración del término principal y el resto anterior. Dividir por $M$ y evaluar en cada $p/n$ controla su posición relativa con error $O_\delta(1/L)$, al que se añade el ancho de un intervalo.

Cada primo elige $t$ uniforme en su intervalo y la progresión continua del certificado, ordenada como $x+jt$. Para cada término, $z_j=\lfloor nx\rfloor+jp$ cumple

$$
 |z_j/n-(x+jt)|\le E_n=1/n+(1+1/\delta)\eta_n.
$$

Fijamos $0<h<\delta/4$ pequeño y $H=\lfloor hn\rfloor$. La estrategia principal elige la clase de $z_0+s$ con $s$ entero uniforme en $[-H,H]$. Para un entero $H<m\le n-H$, cada término continuo a distancia a lo sumo $H/n-E_n$ de $m/n$ garantiza un desplazamiento que acierta. Son desplazamientos distintos para términos diferentes, y de hecho $2H<p$. No importa que algún $z_j$ esté fuera de $[1,n]$. Al sumar sobre los primos y normalizar sus intervalos, la contribución principal multiplicada por $L$ es al menos

$$
 \frac{LM}{(1-\delta)(2H+1)}
 D\big([m/n-(H/n-E_n),m/n+(H/n-E_n)]\big)
 \ \ge\ \frac{LM\,2B(H/n-E_n)}{(1-\delta)(2H+1)}
 =B+o(1).
$$

La estimación es uniforme porque el intervalo está incluido en $[0,1]$ y su radio es positivo para todo $n$ suficientemente grande. Reservamos probabilidad $\rho=2hB/(1-\delta)<1$ de cada primo grande para elegir un entero uniforme entre los $2H$ de los extremos y usar su clase. Cada punto del borde recibe al menos $L\rho M/(2H)=B+o(1)$ en la misma escala. El interior retiene al menos $(1-\rho)B+o(1)$. Sumando la parte baja, tomando límite inferior y después $h\downarrow0$, resulta la afirmación.

Para todo peso discreto no negativo de suma uno, la suma sobre primos del máximo peso de una clase domina la media conseguida por cualquier reparto, que a su vez domina su mínimo puntual. Por ello, si $e\xi_n$ queda estrictamente por debajo del margen con separación fija, ningún peso de posición de este tipo excluye una cobertura. El reparto no produce una elección simultánea de clases enteras ni decide las preguntas originales.

## Búsqueda reproducible

Sólo la búsqueda usa SciPy 1.17.0, NumPy y C++17. Las variantes de la base o las diferencias de plataforma pueden cambiar los pesos. El verificador no carga ninguna de estas dependencias, ni necesita reproducir la búsqueda.

Cada variable de fila es su probabilidad. El programa lineal maximiza una cota común para las $N/2$ densidades tras plegar por reflexión. Pone una restricción de capacidad por celda temporal hasta $U=\lfloor0{,}77N\rfloor$. Para las celdas superiores dedica toda la masa a puntos sueltos. Una variable por celda inferior permite transferir el sobrante a esa misma reserva. Las otras variables reparten la reserva por parejas de celdas simétricas. Se redondean los pesos a enteros, se trunca cada fila al presupuesto disponible y se reduce proporcionalmente la reserva si excede el sobrante. El cálculo exacto vuelve a obtener la menor densidad desde cero.

Para explorar más filas, `precio.cpp` integra los multiplicadores de las restricciones de cobertura por sumas parciales en cada trayectoria y resta el coste de sus celdas temporales. Selecciona por $k$ hasta dos opciones de ganancia positiva por unidad de anchura dentro de las pendientes examinadas. No se afirma que la lista agote todas las configuraciones ni que los multiplicadores certifiquen un óptimo.

En la carpeta del certificado, el comando siguiente parte de `base.json`. Ésta contiene una solución de la primera búsqueda en 3840 celdas. Sólo se usan las trayectorias para formar las columnas iniciales. Se añaden traslaciones de una celda y opciones cercanas al centro o a distintas fracciones pequeñas del paso. Cada nueva vuelta incorpora columnas propuestas por el procedimiento anterior. Se usa el método de punto interior sin simplificación previa. HiGHS declaró estado indeterminado por tolerancias internas tanto en las tres vueltas iniciales como en la última solución utilizada. Se acepta una tabla exclusivamente por las comprobaciones exactas, con independencia de ese estado.

```sh
bash run.sh b107repite genera.py 3840 2 3
bash run.sh b107recorte genera.py 3840 2 2 ip2.json
cp extra1.json vuelta.json
bash run.sh b107amplio genera.py 3840 2 2 vuelta.json amplio
python3 reserva.py extra1.json
python3 verificar.py
```

En el segundo trabajo se conservan las trayectorias con peso al menos $10^{-4}$ de la probabilidad por paso, se ajustan sus coeficientes y se hace otra incorporación de columnas. El tercer trabajo repite el recorte sobre esa nueva tabla y amplía el conjunto de pendientes racionales. Se usa el segundo resultado de este tercer trabajo. La reserva se recalcula al final.

Para reconstruir también las etapas preliminares, `origen.py` explora una malla inicial de 960 celdas, que se guarda como `semilla.json`. La amplía por un factor cuatro, subdivide recorridos y ofrece desplazamientos enteros de sus extremos. La base utilizada es la primera solución de esa malla ampliada. Los siguientes comandos describen la secuencia en una copia de la carpeta, usando nombres de trabajo aún libres.

```sh
bash run.sh b107semilla origen.py 960 3 26
cp t960.json semilla.json
bash run.sh b107base origen.py 3840 2 1
cp t3840.json base.json
```


El último paso, `reserva.py`, sustituye la reserva propuesta por el optimizador. Con $S=10^{26}$, si la carga inferior de una celda plegada antes de la reserva es $c_i/S$, cada unidad de reserva añade $u=S/(2W)$ unidades de carga en esa escala. Para alcanzar $z/S$ se necesitan exactamente $\max(0,\lceil(z-c_i)/u\rceil)$ unidades en dicha pareja de celdas. La suma de estas necesidades crece en sentido amplio con $z$, lo que permite buscar por bisección el mayor entero alcanzable sin superar $R$. Se ordenan después las filas y se comprime el JSON.

`busqueda.txt` recoge los diagnósticos numéricos de los trabajos que produjeron las tablas utilizadas. Las columnas tras cada cabecera son vuelta, número de columnas de trayectorias, estado de HiGHS, margen estimado y segundos acumulados. El trabajo b107g se interrumpió durante una reoptimización posterior a la escritura de la base, de ahí su salida 143. El comando de reconstrucción solicita sólo la primera solución. Los trabajos b107i, b107j y b107k terminaron con código cero. Una prueba anterior con simplificación previa dio pesos incompatibles con la tabla esperada y se descartó tras la comprobación exacta.
