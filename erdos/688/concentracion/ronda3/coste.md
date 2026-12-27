# Cuánto pueden aportar los primos libres desde un sexto

Fijamos $b=\lceil n/2\rceil$, $L=\log n$, $y=n^{1/\rho^{-1}(\kappa/L)}$ como en [la construcción centrada](parejas.md). Sea $\kappa>0$ fijo. Exigimos la clase de $b$ para todos los primos $y<p\le n/6$. La siguiente es una condición necesaria escrita, con un [certificado entero](coste.json) y un [verificador exacto](coste.py). No se ha formalizado en Lean.

**Si la cobertura existe a lo largo de una sucesión infinita, entonces $\kappa\le 1230338104/1079999993 < 1.139202$.** La malla tiene paso $1/180$. Los 1500 tramos del certificado se han comprobado también de [forma independiente](revisiones/coste_check.py).

## El coste básico por paridad

Entre las distancias impares aún sin cubrir están los lisos impares y $\pm p$ para cada $n/6<p\le n/2$, salvo los extremos del intervalo. Por cada primo móvil el número de puntos de paridad dada es a lo sumo $\lceil n/(2p)\rceil$, pues distan al menos $2p$. En la franja $(n/6,n/4]$ se pueden ganar a lo sumo $3-2=1$ puntos respecto del centro, en $(n/4,n/2]$ se ganan como máximo $2-2=0$, y por encima se gana a lo sumo uno. El teorema de los números primos da $\kappa/2\le1/12+1/2$, o sea $\kappa\le7/6$. Los pesos siguientes incorporan la ubicación y el residuo de cada punto para mejorar este cálculo.

## Demanda de puntos y capacidad de una clase

Para $d\in\{1,2,3,6\}$ tomamos funciones continuas no negativas $w_d$ sobre $[0,1/2]$. Asignamos a una distancia entera con signo $u=m-b$ el peso $w_{(u,6)}(|u|/n)$, donde $(u,6)$ denota el máximo común divisor. Consideramos dos tipos de puntos que los primos fijos no pueden cubrir.

1. Los de distancia no nula $y$-lisa. En unidades de $n/L$ su peso total tiende a $\kappa A$, con
$$A=\frac{2}{6}\sum_{r=0}^{5}\int_0^{1/2} w_{(r,6)}(s)\,ds.$$
En efecto, para cada divisor fijo $d$ de 6 los lisos positivos de hasta $tn$ divisibles por $d$ son exactamente $\Psi(tn/d,y)$ cuando $y\ge6$. Tras normalizar se obtiene $\kappa t/d$ para $0<t\le1/2$, por la ley de los lisos usada en [parejas](parejas.md). La inclusión y exclusión da las frecuencias del máximo común divisor. Se pasa a pesos continuos aproximando por funciones escalonadas.
2. Los de distancia $\pm kp$ con $p>n/6$ primo y $k=1,2$, siempre que $kp\le n/2$. Estos puntos son distintos entre sí y de los anteriores. La posible discrepancia en el extremo afecta a lo sumo a un punto. Su peso normalizado tiende, por el teorema de los números primos y un cambio de variable, a
$$B=2\sum_{k=1}^2 \frac1k\int_{k/6}^{1/2} w_{(k,6)}(s)\,ds.$$

Si $t=p/n>1/6$, los puntos de una clase de $p$ tienen coordenadas con signo $x,x+t,\ldots,x+(k-1)t$ en $[-1/2,1/2]$, con $1\le k\le 6$. Sus máximos comunes divisores con 6 son $(r+i,6)$ para $0\le i<k$ y algún $r$ módulo 6. Basta multiplicar la primera distancia entera por el inverso de $p$ módulo 6. Al maximizar se puede olvidar la relación entre $r$ y $x$. Escribimos
$$M(t)=\max_{x,k,r}\sum_{i=0}^{k-1} w_{(r+i,6)}(|x+it|),$$
con las restricciones anteriores. La función es acotada y continua a trozos para los pesos del certificado. Por tanto cualquier cobertura exige
$$\kappa A+B\le \int_{1/6}^1 M(t)\,dt.$$
Esto cuenta incluso posiciones ya atendidas o que nunca pertenecen a la lista de obligaciones. Tal sobrecuenta es válida en la cota superior de capacidad.

## Cómo se certifica el máximo continuo

Los pesos se interpolan linealmente a partir de las listas de enteros en los nudos $j/N$, $0\le j\le N/2$. El normalizador $A$ es positivo. Las integrales $A,B$ se calculan exactamente por trapecios. Para la capacidad medimos las coordenadas en unidades de $1/N$ y ponemos $T=Nt$. Partimos $[N/6,N]$ en todos los racionales $a/h$ de denominador $1\le h\le5$.

En el interior de cada tramo, el número máximo de términos es constante, $K=1+\lfloor N/T\rfloor$. Para $r,k,T$ fijos la suma que se optimiza es lineal a trozos en el origen. El intervalo admisible tiene ambos extremos dados por posiciones de la progresión en los nudos de borde. Luego existe un máximo anclado en un nudo entero $j$, es decir, con origen $j-iT$ para algún índice $i$. La admisibilidad de cada anclaje y los trozos de interpolación de todas las posiciones solo cambian cuando $(i-i')T$ es entero para algún $1\le |i-i'|\le5$. Así, en el tramo abierto $M(T/N)$ es el máximo de funciones afines. Es convexa y la integral se acota superiormente por el trapecio de sus cotas en los extremos.

En cada extremo el verificador ancla en cada entero $j$ y extiende la progresión en ambos sentidos hasta los bordes. Los pesos son no negativos, luego esta extensión domina a cualquier subprogresión contigua con igual anclaje y residuos. Si se alcanzan $K+1$ posiciones en vez de $K$, se tocan ambos bordes y se elimina el extremo de menor peso. Se prueban las seis fases de residuos. Así se domina el límite interior en cada extremo incluso ante un salto. Los valores aislados de $M$ no afectan a la integral. Este control usa enteros y fracciones, sin depender de un optimizador ni de aproximaciones en coma flotante.
