# Umbral variacional exacto del centro medio hasta un sexto

Esta caracterización utiliza las pruebas escritas de [transferencia](../../../concentracion/ronda3/transferencia.md) y [uniformidad de lisos](../../../concentracion/ronda3/lisosUk.md), con los mismos insumos analíticos que [cadenas](../../../concentracion/ronda3/cadenas.md). La dependencia es necesaria para el sentido de construcción. El sentido de obstrucción solo necesita el recuento de lisos en intervalos y el teorema de los números primos. No está formalizada en Lean.

## 1. Fórmula

Sean $L=\log n$, $b=\lceil n/2\rceil$, $y=n^{1/\rho^{-1}(\kappa/L)}$ para $\kappa>0$ fijo. Exigimos la clase de $b$ para $y<p\le n/6$ y una clase cualquiera para cada primo restante hasta $n$. El método de [coste](../../../concentracion/ronda3/coste.md) asigna un peso a las distancias. Aquí se usa el módulo **60** y se optimiza sobre todas las funciones continuas no negativas $w_d$ en $[0,1/2]$, una por divisor $d$ de 60. Sean $d(r)=\gcd(r,60)$ y
$$
 A(w)=\frac2{60}\sum_{r=0}^{59}\int_0^{1/2} w_{d(r)}(s)\,ds,\qquad
 B(w)=2\int_{1/6}^{1/2} w_1(s)\,ds+\int_{1/3}^{1/2}w_2(s)\,ds .
$$
Para $1/6\le t\le1$ definimos
$$
 M_w(t)=\max_{x,r,k}\sum_{j=0}^{k-1} w_{d(r+j)}(|x+jt|),
 \qquad 1\le k\le6,\quad 0\le r<60,\quad
 -1/2\le x\le 1/2-(k-1)t
$$
con $r,k$ enteros. Definimos el número
$$
 \boxed{\displaystyle K_6=\inf_{A(w)>0}\frac{\int_{1/6}^1 M_w(t)\,dt-B(w)}{A(w)}.}\tag{1}
$$

**Teorema.** Si $\kappa>K_6$, no hay cobertura con el centro prescrito para $n$ suficientemente grande. Si $0<\kappa<K_6$, existe tal cobertura para todo $n$ suficientemente grande. La igualdad no se decide. El ínfimo se puede calcular en principio con error arbitrario mediante dos sucesiones de certificados racionales. El valor concreto queda entre la construcción de [dobles](../../../concentracion/ronda8/dobles.md) y la cota superior por pesos, pues los pesos módulo seis son también pesos módulo 60.

Para la necesidad se aplica la prueba de coste. En efecto las obligaciones que dejan los primos fijos son las distancias positivas lisas en ambos signos, las distancias $q$ de primos $n/6<q\le n/2$ en ambos signos (tipo A) y las distancias $2q$ de primos $n/6<q\le n/4$ en ambos signos (tipo B). Se permite una posición ficticia de borde con error despreciable. Un paso $p>n/6$ encuentra a lo sumo seis sitios y es unidad módulo 60, de modo que normalizar los residuos por su inverso da la secuencia $r+j$. La distribución de los lisos en los tipos $d$ se deduce por inclusión-exclusión usando $\Psi(sn/e,y)$ para cada $e\mid60$. La función $M_w$ es continua en los tramos delimitados por $1/j$ porque cada máximo para $r,k$ fijos se toma en intervalos compactos que varían continuamente donde son no vacíos. Por tanto el máximo de capacidad da $\kappa A+B\le\int M_w$. Este argumento obliga a contabilizar **todos** los tipos A y B, incluso si al final algunos quedarán atendidos por su propio primo.

## 2. Del dual a un plan continuo

Fijemos $\kappa<K<K_6$. Sea $Y=[0,1/2]\times\{d:d\mid60\}$ y consideremos la medida de demanda $\mathcal D_K$ cuya integral contra $w$ es $K A(w)+B(w)$. Se descompone en las medidas de los tres tipos liso, A y B descritos en §1. Sea $\Omega$ la unión disjunta de los compactos de parámetros $(t,x,r,k)$ que figuran en la definición de $M_w$. Consideramos todas las medidas positivas $\lambda$ en $\Omega$ con proyección exacta $dt$ sobre $[1/6,1]$. A cada una asociamos la suma de las medidas imagen de sus posiciones, esto es
$$
 \Phi(\lambda)=\int_\Omega \sum_{j<k}\delta_{(|x+jt|,d(r+j))}\,d\lambda,
$$
donde los índices empiezan en cero. Las medidas posibles $\Phi(\lambda)$ forman un conjunto convexo compacto para la topología débil de medidas contra funciones continuas. En efecto la masa de $\lambda$ está fijada, los dominios son compactos, la condición marginal es cerrada y las proyecciones son continuas en cada componente.

Existe $\lambda$ con $\Phi(\lambda)\ge\mathcal D_K$. En caso contrario, separamos estrictamente el compacto de $\mathcal D_K$ más el cono cerrado de medidas positivas mediante Hahn–Banach. La separación da una función continua $w$ con
$$
 \sup_\lambda \int w\,d\Phi(\lambda)
 <\inf_{\nu\ge0}\int w\,d(\mathcal D_K+\nu).
$$
Necesariamente $w\ge0$ y $A(w)>0$, por tener el término liso soporte completo. El primer miembro es $\int M_w$. Basta parametrizar cada intervalo de $x$ por la fracción de su longitud, tomar mallas finitas cada vez más finas y elegir el primer máximo entre los candidatos admisibles en cada $t$. Las elecciones son medibles y los máximos convergen por continuidad uniforme. El segundo miembro es $K A+B$, contradicción.

Marcamos las posiciones del plan con su tipo de obligación, o las dejamos sin usar. Para cada tipo tomamos su derivada de Radon–Nikodym respecto a $\Phi(\lambda)$ y la usamos como probabilidad de ese tipo en cada posición con esa coordenada y ese divisor. La suma de esas probabilidades es a lo sumo uno casi en todas partes. Usando elecciones independientes condicionadas al parámetro, se descompone el plan en un número finito de familias por lista de marcas. Las proyecciones marcadas sumadas de cada tipo dan **exactamente** su medida de demanda. Se escinde también por los signos de las posiciones marcadas y por las dos franjas de activo $(1/6,1/2]$, $(1/2,1]$. Se añaden los reflejados a igual peso, de forma que cada tipo se reparte por mitad en ambos signos. Reflejar e invertir el orden sustituye $r$ por $-r-k+1$ y no cambia los divisores de los sitios correspondientes.

## 3. Parámetros, paridad y residuos

Solo se conservan las familias con al menos dos marcas. Si hay $l$ marcas se da **beneficio $l-1$**. Las de una marca ya tenían beneficio nulo y las de ninguna habrían tenido beneficio negativo. Como $B(1)=5/6$ y la masa de activos era $5/6$, el beneficio de las conservadas es al menos
$$
 \int (l-1)\,d\lambda=K+5/6-5/6=K,\tag{2}
$$
entendiendo en la integral el plan marcado completo. Un activo mayor que $1/2$ solo admite dos posiciones. En los demás se permiten subconjuntos de índices no consecutivos. Los sitios no marcados no imponen restricciones adicionales sobre los encuentros que se usarán.

Para cada familia sea $J$ su conjunto de índices marcados. Ponemos $c_j=2$ si $r+j$ es par y $c_j=1$ en el resto. Si hay una marca par elegimos una como $j_0$ y en otro caso usamos cualquier marca. Las dos coordenadas reales son
$$
 t,\qquad u=|x+j_0t|/c_{j_0}.
$$
Con $s_j$ el signo de $x+jt$ en la familia, las formas positivas de los sitios marcados son
$$
 f_j(t,u)=s_j((j-j_0)t+s_{j_0} c_{j_0}u)/c_j .
$$
Dan la distancia para los impares, la semidistancia para los pares, como en dobles. La forma del activo es $t$ y $f_{j_0}=u$. Son primitivas enteras. Si hay una marca par, los coeficientes del numerador en $t$ son pares en los sitios pares e impares en los impares. Si todas son impares, el coeficiente de $u$ tiene módulo uno. Cada determinante entre dos formas de obligación tiene módulo $c_{j_0}|j-j'|/(c_j c_{j'})$ y con el activo tiene módulo $c_{j_0}/c_j$. Todos son no nulos, con factores primos entre dos, tres y cinco.

Para cada unidad $a\bmod60$ damos la misma masa a las condiciones de residuos de coordenadas **módulo 30**
$$
 t\equiv a,\qquad u\equiv s_{j_0}(r+j_0)a/c_{j_0}\pmod {30}.
$$
Aquí se divide antes de reducir. Entonces $f_j\equiv s_j(r+j)a/c_j\pmod {30}$ y en las posiciones reales de la cadena se tiene el divisor con 60 prescrito. En efecto para $c_j=1$ la distancia es impar y el residuo módulo 30 determina sus divisibilidades por tres y cinco. Para $c_j=2$, $\gcd(2f_j,60)=2\gcd(f_j,30)$. Las unidades módulo 60 actúan transitivamente en los residuos con divisor fijo y los proyectan uniformemente. Así A y B corresponden a formas primas uniformes en las unidades módulo 30. Para el liso de divisor $d$ la forma es lisa, con distribución uniforme en
$$ R_d=\{v\bmod30:\gcd(v,30)=d/c_j\}.$$
En el caso impar el número de residuos de distancia módulo 60 es $2|R_d|$, y en el caso par es $|R_d|$. Los multiplicadores en dos son primos a todas las restricciones de lisura para $n$ grande en el sentido de que $2u$ es liso si y solo si $u$ lo es.

Las capacidades proyectadas se leen en las formas $t,f_j$ y por signo en las obligaciones. Para el activo la densidad es a lo sumo uno por $dt$. Para A y B por separado es a lo sumo uno en el primo de origen, pues B tiene densidad $1/2$ por signo en la distancia y se cambia a la semidistancia. Para un liso de divisor $d$ la densidad en la forma es a lo sumo $K|R_d|/30$ por signo, tanto en el caso par como en el impar. Las posiciones pares e impares distinguen vértices distintos aun si su forma normalizada coincide. Los divisores $d$ con igual multiplicador forman tipos disjuntos.
