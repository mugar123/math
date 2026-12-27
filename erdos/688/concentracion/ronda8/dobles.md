# Cadenas que cubren también dobles de primos retirados

## 1. Resultado

Usamos la misma escala $L=\log n$, $y=n^{1/\rho^{-1}(\kappa/L)}$ de [cadenas](../ronda3/cadenas.md), con $\rho$ la función de Dickman. Para todo $n$ suficientemente grande la construcción da
$$
 \varepsilon_n\ge\frac1{\rho^{-1}(\kappa/\log n)},\qquad \kappa=1,13045.
$$
Se mantiene el centro $b=\lceil n/2\rceil$ para todos los primos $y<p\le n/6$. La novedad es permitir que las distancias $2v$ de primos retirados se atiendan también dentro de cadenas de tres a seis posiciones, con una normalización común de las distancias pares que conserva las hipótesis de [transferencia](../ronda3/transferencia.md). La prueba es escrita y usa los insumos analíticos y de emparejamiento de esa nota, en particular la uniformidad de lisos hasta el orden seis de [lisosUk](../ronda3/lisosUk.md).

## 2. Obligaciones y coordenadas

Entre $n/6$ y $n/2$ se retiran del centro algunos primos, con probabilidad por celda indicada más abajo. Cada retirado $q$ crea en cada sentido una obligación A de distancia $q$. Si $q\le n/4$, crea además en cada sentido una obligación B de distancia $2q$. A estas se suman los lisos positivos hasta $n/2$ en ambos sentidos, con una posición ficticia de borde si hace falta. Los primos mayores que $n/2$ son libres. Estas obligaciones bastan por factorización de cada distancia no lisa y porque $3q>n/2$ para todo retirable. El propio centro sigue cubierto.

La unidad espacial es $n$, y la unidad de masa $n/L$. En cada cadena la clase del retirable activo $p$ cubre los desplazamientos $h+jp$, $0<h<p$, o sus reflejados, según la tabla de cadenas.

| Registro | Intervalo de $p/n$ | Valores de $j$ | Beneficio |
|---|---|---|---|
| A3 | $(1/4,1/2]$ | $-1,0,1$ | 3 |
| A4 | $(1/4,1/2]$ | $-2,-1,0,1$ | 4 |
| B5 | $(1/6,1/4]$ | $-2,-1,0,1,2$ | 5 |
| B6 | $(1/6,1/4]$ | $-3,-2,-1,0,1,2$ | 6 |

Cada obligación tiene por coordenada su distancia si es impar y su semidistancia si es par. En A y B esta coordenada es siempre el primo retirable subyacente. Un liso se identifica por una terna $(d,e,f)$, donde $d=1$ significa distancia impar, $d=2$ distancia congruente con dos módulo cuatro y $d=0$ distancia divisible por cuatro. Las otras dos entradas indican divisibilidad por tres y cinco. La coordenada debe ser lisa y ser impar si $d=1,2$ o par si $d=0$. Esto equivale a las condiciones de la distancia pues $y>2$. Denotemos por $R_t$ el conjunto de residuos módulo 30 de la coordenada del tipo $t$, usando las ocho unidades para cada papel primo.

En una cadena tomamos $j_0=0$ si $h$ es par y $j_0=1$ si es impar. Las coordenadas independientes son $p$ y $u=(h+j_0p)/2$. Para el sitio $j$, poniendo $s_j=1$ si $j\ge0$ y $s_j=-1$ en el resto, su forma es
$$ f_j(p,u)=s_j\frac{(j-j_0)p+2u}{r_j},\qquad
 r_j=\begin{cases}2&j\equiv j_0\pmod2,\\1&\text{en otro caso}.\end{cases} $$
Es entera y primitiva. La distancia real es $r_j f_j$, y $f_{j_0}=u$. Como el paso es primo impar, la paridad de la distancia es la prescrita. No se piden congruencias con denominadores fraccionarios.

En los registros F, de beneficio uno, se usan desplazamientos $-2u,z$ o sus reflejados, con $z$ impar y $P=2u+z>n/2$ primo libre. Las formas son $u,z,2u+z$. Se descuentan de antemano los libres gastados, por lo que su beneficio es una unidad por dos obligaciones.

## 3. Certificado racional

La verificación de [dobles120.json](../../research/packets/dobles/dobles120.json) se ejecuta con
~~~
python3 verificar_dobles.py 120 1.130516 1.13045
~~~
La malla de propuestas tiene $N=120$, $K=1,130516$. Cada registro tiene peso entero final $w$ en unidades de $10^{-10}$. Para los registros de retiro `a` el cociente $w/10^{10}$ es la probabilidad en la celda indicada de ancho $1/N$, antes del escalado. El resto de registros reparte masa $w/(10^{10}N)$ uniformemente a lo largo del segmento de parámetros y en partes iguales por orientaciones. Los registros de cadena indican los extremos $(p,h),(p+i,h+j)$ en unidades de $1/N$ y sus etiquetas sucesivas. En F los extremos son $(x,y),(x+1,y+1)$ en esas unidades, para $x$ la distancia par si es lisa, o la semidistancia si es B, e $y$ la distancia impar. Todas las coordenadas normalizadas se convierten en múltiplos de $1/(2N)$.

[El verificador](verificar_dobles.py) comprueba por aritmética racional que cada proyección es no constante y está en la franja requerida. En unidades de masa $1/N$ una celda normalizada de ancho $1/(2N)$ dispone de

* $a/2$ para el paso retirable si $a$ es su probabilidad de retiro, y $1/2$ para el paso libre,
* $a$ para cada multiplicador de retirable, sumando los dos signos,
* $K|R_t|/30$ para un liso del tipo $t$, sumando los dos signos.

Para cada sistema se verifica que ambas coordenadas figuran, que las formas son primitivas dos a dos independientes y que todos los divisores primos de sus determinantes están entre dos, tres y cinco. Se comprueban las 900 parejas de residuos de coordenadas módulo 30. Hay parejas admisibles y al promediar uniformemente sobre ellas cada forma se distribuye uniformemente en $R_t$.

Escribamos $a_*,b_*$ para las masas de retiros por encima y por debajo de $1/4$, respectivamente, y $G$ para la suma de las masas por sus beneficios. Los 766 registros satisfacen
$$ \frac12-\frac\kappa K(K+2a_*+4b_*-G)=\frac{764430653227}{27132384000000000}>\frac1{50000}.$$
La masa antes de escalar de cadenas que usan al menos una etiqueta B es superior a $0,0217$. La verificación solo requiere Python 3 con biblioteca estándar, también con la opción `-O`. Para reproducirla, ejecutar la orden anterior desde esta carpeta, manteniendo el árbol de archivos del proyecto. Deben aparecer 766 registros y el margen racional indicado. No interviene el optimizador que propuso los registros.

## 4. Paso a los enteros

Escalamos las probabilidades y masas por $\kappa/K$. Aplicamos la aproximación interior por rectángulos de transferencia §5 en las **coordenadas normalizadas**, con pérdida en beneficio menor que $1/50000$. Se cortan extremos y cruces con fronteras de celdas, se engrosa por un núcleo común a las piezas de cada registro y se aproxima por debajo. En el interior de cada soporte todas las formas son positivas de orden $n$, los signos se conservan y ninguna capacidad aumenta. Los cortes excluyen también $h=0,p$ y los bordes de los intervalos de primos.

Se aplica transferencia §§1–6 con $J=6$, $M=30$ y tres a siete formas. La única adaptación en su §5 es que los vértices lisos llevan, además del signo, su multiplicador uno o dos. Es una partición de las distancias por la paridad de la distancia real. Dos distancias $u$ y $2u$ son obligaciones diferentes aunque las formas de coordenada tengan el mismo valor. En un papel liso marcado de multiplicador dos la máscara de grado es una función de su semidistancia, exactamente como requiere la identidad (1) de transferencia. La capacidad de densidad por signo en esa variable es $\kappa |R_t|/30$, ya que se divide la masa por dos y se divide por el ancho $1/(2N)$. No hay un segundo factor de dos. Los vértices adicionales no afectan al argumento de codegrados pues para cada pareja de papeles la fijación de las dos coordenadas proyectadas determina a lo sumo un punto del plano. El número de vértices sigue siendo $O(n/L)$.

En una cadena las distancias son distintas pues $2h$ no es múltiplo del primo impar $p$. No pueden coincidir dos primos que deban retirarse dentro de la misma arista. En efecto $p$ no divide ninguna distancia y una igualdad entre un valor de A y uno de B implicaría $p\mid h$ o $p\mid3h$, imposible para $p>3$. En F tal igualdad daría $P=3u$. En particular las probabilidades de retiro se multiplican entre papeles distintos de cada arista. Los retiros y el emparejamiento del §6 de transferencia proporcionan beneficio total al menos $(\kappa/K)G-\eta-o(1)$ en las unidades elegidas, con $\eta<1/50000$. La carga inicial es $\kappa+(\kappa/K)(2a_*+4b_*)+o(1)$ por el recuento de lisos y de retiros. El certificado implica que las obligaciones restantes se asignan una a una con los primos libres aún disponibles. Esto prueba el resultado.
