# Cuatro patrones de cobertura y un certificado módulo 60

Se verifica la parte finita del argumento del centro para $\kappa=541/500=1.082$. Se usan [centro60.json](centro60.json) y [verificar_centro60.py](verificar_centro60.py), ejecutando `python3 verificar_centro60.py` sin opciones de optimización. Solo se requiere la biblioteca estándar y se usa aritmética exacta. La parte de transferencia para los lisos adicionales se trata en [lisosU3](lisosU3.md). Aquí se detallan el certificado y su interfaz con esa parte.

## Asignaciones

Se mantienen los primos del centro hasta $n/6$ y se sigue la convención de [sexto](sexto.md). Las dos familias de primos retirados son $A\subset(n/4,n/2]$, $B\subset(n/6,n/4]$, $C=A\cup B$. Se paga la obligación de ambos signos de $q$ para $q\in C$ y de ambos signos de $2v$ para $v\in B$, además de las distancias lisas. Los pesos iniciales se calculan con $K=108279/100000$. La escala es $1/n$ para longitudes y $\log(n)/n$ para cardinalidades. Se reflejan los desplazamientos de cada registro con probabilidad $1/2$.

Los tipos enteros $0,1,2,3$ representan distancias positivas lisas $d$ con $\min(d\bmod 6,(-d)\bmod6)$ igual al tipo. La letra `A` en la posición de un tipo representa una obligación de distancia prima en $C$, incluso si pertenece a $B$. Las letras `I`, `B`, `P` del verificador representan respectivamente el primo retirado que actúa, el primo $v\in B$ que genera la obligación doble, y el primo libre $P>n/2$ que actúa.

En la tabla se muestran los parámetros de los segmentos. En cada registro se añaden tres campos finales $e,z,m$. Las formas se dan en el orden que determina el reparto de residuos. En las dos primeras filas la coordenada del primo activo se llama $p$ y la segunda $h$. En las dos últimas son $x,d$ y $v,d$ respectivamente.

|Registro|Desplazamientos con signo|Formas positivas y tipos, en orden|
|---|---|---|
|`amplia,p,h,i,j,r,s,t,u`|$h,-(p-h),p+h$ y, solo si $s\ne-1$, $-(2p-h)$|$p\in A$, $h:r$, $p-h:t$, $p+h:u$, opcional $2p-h:s$|
|`odd5,p,h,i,j`|$h,2p+h,-(2p-h),p+h,-(p-h)$|$p\in B$, $h:3$, $2p+h,2p-h\in C$, $p+h:2$, $p-h:2$|
|`free,i,j,r,t`|$-x,d$|$x:r$, $d:t$, $P=x+d$|
|`twice,i,j,t`|$-2v,d$|$v\in B$, $d:t$, $P=2v+d$|

En las dos primeras filas los desplazamientos son congruentes a $h$ módulo $p$. En las dos últimas su diferencia es $P$. En `amplia` los tipos $r,s$ presentes son pares y $t,u$ son impares o primos. En `free` el tipo $r$ es par y $t$ impar o primo. En `twice` el tipo $t$ es impar liso. Cada fila usa a lo sumo tres lisos y seis formas, todas primitivas e independientes dos a dos con determinantes de valor absoluto de 1 a 4.

## Malla y residuos

La malla tiene $N=60$ celdas por unidad. Los registros `a,i,m` y `b,i,m` fijan en la celda $i$ la probabilidad $a_i=m/10^{10}$ de selección del primo en la familia respectiva, sumando si hay repeticiones y tomando cero donde no se indica nada. Cada otra fila tiene masa $m/(10^{10}N)$ uniforme en el segmento de origen $(p,h)$ y dirección $(i,j)$, o bien de origen $(i,j)$ y dirección $(1,1)$ para las dos últimas familias, en unidades de malla. Los segmentos usan el parámetro abierto $(0,1)$. Todas las formas proyectadas son no constantes y recorren intervalos interiores a sus respectivos rangos. Una proyección de longitud $a$ celdas carga densidad $m/(10^{10}a)$ en cada una.

El campo $e$ es el resto módulo 4 del primer liso par de la lista, si lo hay. Si hay dos lisos pares, el segundo tiene resto $2-e$, obligado porque los dos suman $2p$. El campo $z$ es el índice, empezando en cero y contando **solo** las formas lisas, de la única divisible por 5, o $-1$ cuando ninguna lo es. En `odd5` necesariamente una es divisible por 5. La regla se comprueba enumerando los 3600 pares de residuos módulo 60, exigiendo unidad para todas las formas primas y todas las restricciones para las lisas. Se exige que haya algún par admisible y que el promedio uniforme sobre ellos tenga cada marginal uniforme sobre todos sus residuos permitidos.

La capacidad de clase retirada en la celda $i$ es $a_i$, la de obligaciones de distancia prima es $2a_i$ y la de obligaciones dobles, computada en $v$, es $2a_i$ cuando procede. La capacidad de clase libre es 1. Para cada tipo liso subdividido por $e$ si procede y por divisibilidad por 5, de conjunto de residuos $R$, la capacidad es $2K|R|/60$ sumando los dos signos. Con estas restricciones se comprueba en particular el equilibrio de los dos extremos $p\pm h$ de `odd5` sin presuponer que se repartan a partes iguales en cada celda. La reserva de lisos múltiplos de cinco es necesaria porque la corrección por factores locales de sexto tendría denominador cero para seis formas en ese primo.

## Coste y transferencia

Sea $G$ el beneficio total, igual al número de desplazamientos de cada clase retirada y a uno por cada clase libre utilizada, ponderados por sus masas. Si $a_*,b_*$ son las masas retiradas de las dos familias, los 355 registros dan
$$
\frac{\kappa}K(K+2a_*+4b_*-G)=
\frac{54100226061719}{108279000000000}<
\frac12-\frac1{3000}.
$$
Se multiplican todas las masas y probabilidades de selección por $\kappa/K$. La pérdida al cortar y engrosar los segmentos y al aproximar sus densidades por debajo se puede hacer estrictamente menor que $1/3000$, manteniendo el reparto de residuos de cada registro. Se sigue el argumento de [sexto](sexto.md) con módulo 60 en vez de 12, normalización $60^2/(60/\varphi(60))^k$ para $k$ formas primas por par de residuos y corrección de primos desde $7$ en adelante. Para $k+s\le6$ hay $\ell-k+1-s\ge2$ posibilidades ordinarias en cada primo $\ell\ge7$. Para la sustitución en seis formas se requiere uniformidad de orden cinco del peso primo. Al sustituir los primos sin máscara quedan como máximo tres lisos y una forma enmascarada, al alcance de la estimación de orden tres. El certificado racional por sí solo comprueba las asignaciones, márgenes y capacidades. El paso a coberturas enteras requiere la estimación analítica y el emparejamiento.
