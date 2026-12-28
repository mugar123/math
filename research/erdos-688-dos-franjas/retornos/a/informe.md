# Retornos enteros y direcciones de los cruces

A · Erdős 688 · [Seguimiento](https://github.com/mugar123/math/issues/2) · [Objetivo y notación](../../README.md)

**Alcance.** Bajo $`W=o(n)`$ deduzco una configuración de rectas enteras con una cantidad de cruces por segmento que tiende a infinito. Cada segmento se lee a paso **exactamente** $`p`$ en la fila de $`r`$. En un segmento todos los cruces marcados están en sitios distintos. En el lado de los primos mayores, ni dos direcciones vecinas pueden estar sobre una recta afín que pase por la dirección del propio segmento. Vale una exclusión más fuerte para cocientes de altura hasta $`n^{.05}`$. Queda por excluir la configuración completa. No se obtiene aún $`Q\le1.423V`$ ni una nueva cota para el problema.

La relación de congruencia en un cruce y la elevación por parte entera ya aparecen en [B-365, §§2–4](../../../../erdos/688/research/packets/segmentos_propios/informe.md). Allí se eligen pasos con multiplicadores. Aquí la separación entre dos subfranjas y una selección común en una fila dan el paso original, los cruces distintos y la restricción simultánea sobre las direcciones. El recorte de [pares con contactos repetidos](../../a/informe.md) trabajaba con diferencias pequeñas entre dos sitios. Aquí se usan contactos exactos, con las posiciones en la progresión completa de cada primo.

## 1. Enunciado

Sean $`P=(n^{.3688},n^{.369}]`$, $`B=(n^{.368},n^{.3682}]`$ y $`R=(n^{.370},n^{.371}]`$, siempre conjuntos de primos. Fijada una clase por primo, supongo que el exceso total sobre una incidencia por sitio en estas tres familias es $`o(n)`$. Esto se sigue de la misma hipótesis en las franjas originales. Hay una fila de la clase de $`r\in R`$, de enteros $`x=x_r+ir`$ con $`0\le i\lt M`$. Escribo

```math
 X=n^{.369},\qquad K=\lfloor M/X\rfloor,\qquad N=M/K^2.
```

Así $`n^{.629}-1\le M\le n^{.630}+1`$, $`K\asymp M/X`$, $`N\asymp X/K`$. Cada etiqueta $`t\in P\cup B`$ aparece en una progresión de índices de paso $`t`$ y longitud $`M/t+O(1)`$. Hay $`\alpha\in[0,1]`$ y etiquetas seleccionadas con $`v_t=(t,h_t)`$, $`1\le h_t\lt t`$, $`|\alpha t-h_t|\le1/(16K)`$. Se eleva cada índice a $`(i,\lfloor\alpha i\rfloor)`$. Para cada etiqueta seleccionada se **divide toda** su progresión en segmentos de paso $`v_t`$. Se cumplen las siguientes propiedades.

1. Hay $`O(N)`$ segmentos. Las direcciones distintas son a lo sumo $`O(N/\log n)`$, y las de $`B`$ a lo sumo $`O(Nn^{-.0008}/\log n)`$. Todas admiten un mismo cambio unimodular que deja ambas coordenadas de tamaño $`O(n^{.058})`$.
2. Hay $`\gg L N`$ cruces marcados, con $`L\to\infty`$ dado en §2. Cada uno enlaza segmentos de etiquetas $`p\in P`$, $`q\in B`$. Ningún par de etiquetas se repite. Los cruces marcados en cualquier etiqueta están en puntos distintos. En la etiqueta $`p`$ dos de ellos distan más de $`H=\lfloor n^{.0001}\rfloor`$ pasos de tamaño $`p`$, incluso entre segmentos distintos.
3. En cada cruce marcado en $`i`$, el término $`w_t=i h_t-t\lfloor\alpha i\rfloor`$ es constante en su segmento. Para $`d=q h_p-p h_q`$ se tiene

```math
  q w_p-p w_q=d i,\qquad
  d=\ell a,\qquad \ell\text{ primo},\quad
  \ell\gt n^{.1073},\quad 1\le a\le n^{.0004},\quad d\ll n^{.109}.
```

Los primos $`\ell`$ de todas las aristas de una misma **etiqueta** $`p`$ son distintos, incluso entre segmentos distintos. Para la etiqueta $`q`$ no se afirma esto.

4. Dados $`p`$ y dos etiquetas vecinas distintas $`q,q'`$ entre las aristas marcadas, cualesquiera dos vectores con los cuatro coeficientes enteros

```math
   A v_p+C v_q,\qquad A'v_p+C'v_{q'}
   \qquad
   (|A|,|A'|,|C|,|C'|\le n^{.05},\ CC'\ne0)
```

son linealmente independientes. En particular, para una forma lineal no nula $`f`$ con $`f(v_p)\ne0`$, a lo sumo una etiqueta vecina tiene $`f(v_q)/f(v_p)`$ racional de numerador y denominador de ese tamaño. Esto es simultáneo en todas las formas, también después del cambio de coordenadas.

## 2. Una fila con muchos contactos entre las dos subfranjas

Escribo $`d_P,d_B,s`$ para las multiplicidades de las tres familias y $`a_P,a_B,a_R`$ para sus masas recíprocas. Tienen límites positivos por Mertens. En los sitios $`E`$ con al menos dos incidencias,

```math
 \sum_E (d_P/a_P-d_B/a_B)^2\ll W+n^{.738}=o(n).
```

En efecto, la diagonal cuesta $`O(W)`$. En los productos de etiquetas distintas se puede sumar en todo el intervalo. El término principal del teorema chino de los restos es no positivo por la suma nula de los coeficientes ponderados por el recíproco del primo, y los redondeos cuestan $`O(n^{.738})`$. También $`\sum s^2=O(n)`$. Por Cauchy, $`\sum s|d_P/a_P-d_B/a_B|=o(n)`$, pues fuera de $`E`$ el producto es cero. Además $`\sum s1_{d_P+d_B\gt0}\le W`$. Como $`\sum s\sim n a_R`$, se puede elegir una fila en que ambas cantidades sumadas por índices, ya sin el peso $`s`$, sean $`o(M)`$.

En cualquier fila $`\sum_i d_P(x_r+ir)=M a_P+O(\#P)`$ por el paso exacto. Así, con $`m_i=\min(d_P,d_B)(x_r+ir)`$, $`U=\#\{i:m_i\gt0\}`$, tenemos

```math
 \sum_i m_i\gg M,\qquad U=o(M),\qquad
 \sum_i m_i^{5/4}\gg L M,\qquad L=(M/U)^{1/4}\to\infty .
```

La última cota sale de Hölder. Fijo en cada índice $`m_i`$ etiquetas de cada lado antes de elegir $`\alpha`$. Toda pareja cruzada se da a lo sumo una vez en la fila, pues $`pq\gt M`$.

## 3. Selección de una arista y de un primo para ella

Elijo $`\alpha`$ uniforme en el intervalo unidad y selecciono todas las etiquetas con $`h_t`$ como en §1. Sea $`c=1/16`$. Para dos etiquetas seleccionadas, $`d=q h_p-p h_q`$ es no nulo y $`|d|\le2c p/K`$. Cada $`d`$ determina $`h_p`$ módulo $`p`$ y por ello por completo, de manera que corresponde a un intervalo de medida a lo sumo $`2c/(Kp)`$.

En sentido inverso pongo $`D_p=\lfloor c p/(4K)\rfloor`$. Cada $`D_p/2\le d\le D_p`$ proporciona un intervalo de medida $`\gg1/(Kp)`$ en que ambas etiquetas se seleccionan. En efecto, determino $`1\le h_p\lt p`$ por $`q h_p\equiv d\bmod p`$ y tomo $`h_q=(q h_p-d)/p`$. Como $`0\lt d\lt q`$, resulta $`1\le h_q\lt q`$. Basta $`|\alpha-h_p/p|\le c/(4Kp)`$. Para distintos $`d`$ los intervalos son disjuntos.

Se tiene $`n^{.1078}\ll D_p\ll n^{.109}`$. Exijo que $`d`$ sea divisible por un primo

```math
  D_p n^{-.0004}\le\ell\le D_p n^{-.0002}.
```

Es único si existe. La masa recíproca de esos primos está acotada inferiormente por una constante positiva por Mertens, uniformemente en este rango de $`D_p`$. Cada primo aporta $`D_p/(2\ell)+O(1)`$ múltiplos y la suma de errores es $`o(D_p)`$, por lo que sobreviven $`\gg D_p`$ enteros. Excluyo además los que tengan $`\ell\mid A p+C q`$ para algún par de enteros de valor absoluto hasta $`n^{.05}`$, no ambos nulos. Cada combinación es no nula y tiene $`O(1)`$ factores primos de este tamaño. Por tanto se pierden $`O(n^{.1004})=o(D_p)`$ valores.

En §4 se impondrá una condición adicional sobre $`\alpha`$ a coste $`o(D_p)`$ por pareja. Llamo admisible a una pareja seleccionada que satisface todos estos requisitos. Cualquier pareja de las elegidas en §2 es admisible con probabilidad $`\gg1/K^2`$.

**Distinción de los primos y las direcciones.** Si dos vecinos $`q,q'`$ de $`p`$ compartieran $`\ell`$, reduciendo sus determinantes $`\ell a,\ell a'`$ módulo $`p`$ resultaría $`q a'\equiv q'a\bmod p`$. Ambos miembros son menores que $`p`$ por la separación de las subfranjas. La igualdad es imposible por primalidad y tamaño de los cofactores.

Ahora supónganse paralelos los dos vectores del punto 4 de §1. Sean múltiplos enteros de un mismo vector primitivo $`u`$. Para el primero el multiplicador es primo a $`\ell`$ por la condición sobre $`A p+C q`$ y para el segundo primo a $`\ell'`$. Por tanto

```math
  \ell\ell'\mid\det(v_p,u),\qquad
  0\lt|\det(v_p,u)|\le |C|d\ll n^{.159},
```

imposible al ser $`\ell\ell'\gt n^{.2146}`$. La fórmula del punto 3 sale por sustitución. Si el mismo segmento contiene dos índices, el paso $`v_t`$ hace constante el término $`w_t`$.

## 4. Direcciones cortas y número de segmentos

Para una buena reducción simultánea descarto los $`\alpha`$ para los que existan enteros $`u,v`$, con

```math
 1\le u\le\sqrt M\,n^{-.003},\qquad
 |u\alpha-v|\le n^{-.003}/\sqrt M.
```

Esta condición se debe comprobar **relativamente a cada pareja**. Si la pareja está seleccionada, $`e_t=u h_t-v t`$ para $`t=p,q`$ tiene tamaño $`O(\sqrt N\,n^{-.003})`$. Hay $`O(N n^{-.006})`$ pares de valores. Se cumple $`q e_p-p e_q=u d\ne0`$, por lo que cada par permite $`n^{o(1)}`$ valores de $`d`$ por la cota elemental de divisores. El coste es $`O(N n^{-.006+o(1)})=o(D_p)`$, pues $`X/p\le n^{.0002}`$. Así permanece la cota de probabilidad del §3.

La red de vectores $`(t/\sqrt M,\sqrt M(h-\alpha t))`$ para $`t,h`$ enteros tiene covolumen uno. Su vector no nulo más corto mide al menos $`n^{-.003}`$ y a lo sumo una constante absoluta, esta última cota por el principio del palomar aplicado a los múltiplos de $`\alpha`$ hasta $`\lceil\sqrt M\rceil`$. Es primitivo. Completo a una base y resto múltiplos de ese primer vector para que la proyección del segundo tenga longitud a lo sumo la mitad de la suya. La componente perpendicular mide el inverso de la longitud del primero. Por tanto la matriz de base y su inversa tienen norma $`O(n^{.003})`$. En las coordenadas de la base la transformación desde $`(t,h)`$ es unimodular entera, y los vectores seleccionados tienen tamaño $`O(\sqrt N\,n^{.003})=O(n^{.058})`$.

Para acotar segmentos y etiquetas, considero $`Y\lt t\le 2Y`$ en las subfranjas, con $`n^{.368}/2\le Y\le X`$. La región de $`(t,h)`$ con $`|\alpha t-h|\le c/K`$ es ahora un paralelogramo de área $`2cY/K`$ y perímetro $`O(n^{.058})`$. En estas coordenadas $`t`$ es una forma entera primitiva. Para todo entero positivo $`j`$ el número de puntos de la región con $`j\mid t`$ es

```math
   \frac{2cY}{Kj}+O(n^{.058}+j).
```

En cada cuadrado de lado $`j`$ de la cuadrícula, tomado semiabierto, hay exactamente $`j`$ puntos que satisfacen la congruencia. El número de cuadrados cortados por el borde es $`O(1+n^{.058}/j)`$, que da la fórmula, incluidas las convenciones de los extremos.

Detallo el ahorro logarítmico para los primos. Tomo $`Z=\lfloor n^{.005}\rfloor`$ y

```math
 G=\sum_{m\le Z}\mu(m)^2/\varphi(m),\quad
 y_m=\mu(m)/(\varphi(m)G),\quad
 \lambda_j=j\sum_{\substack{m\le Z\\j\mid m}}\mu(m/j)y_m.
```

Aquí $`\mu`$ es Möbius, $`\varphi`$ es Euler y $`G\gg\log Z`$ por la densidad positiva de los libres de cuadrados, que también se deduce descontando los múltiplos de $`k^2`$ con $`k\ge2`$. Tenemos $`\lambda_1=1`$, $`|\lambda_j|\le Z`$ y, por inversión y $`\sum_{d\mid m}\varphi(d)=m`$,

```math
 \sum_{j,k\le Z}\lambda_j\lambda_k/[j,k]
   =\sum_{d\le Z}\varphi(d)y_d^2=1/G
```

con $`[j,k]`$ el mínimo común múltiplo. Para primo $`t\gt Z`$ el peso $`(\sum_{j\mid t,\,j\le Z}\lambda_j)^2`$ vale uno. Aplicando la cuenta del paralelogramo con $`[j,k]`$, resulta una cota

```math
 O\left(\frac{Y}{K\log n}+Z^4(n^{.058}+Z^2)\right)
   =O\left(\frac{Y}{K\log n}\right)
```

porque $`Y/K\gg n^{.107}`$. Sumando en escalas diádicas se obtienen ambas cotas de etiquetas del punto 1. Para cada $`t`$ seleccionado, la parte entera de $`\alpha i`$ avanza en la progresión con incremento $`h_t`$ excepto cuando cruza un entero la corrección acumulada por el error $`\alpha t-h_t`$. Este error tiene signo fijo, de modo que hay $`O(1+M/(tK))`$ segmentos. Cada escala aporta $`O(N/\log n)`$, que prueba la cota global.

## 5. Ternas con una etiqueta común y pérdida por conflictos

La selección simultánea de tres etiquetas no es independiente. Ordeno una terna mixta de modo que $`p\in P`$ sea la mayor, tomo $`q\in B`$ y llamo $`t`$ a la tercera. Si las tres están seleccionadas, no necesariamente con aristas admisibles, pongo

```math
  d=q h_p-p h_q,\qquad e=t h_p-p h_t,\qquad
  t d\equiv q e\bmod p.
```

Ambos enteros son no nulos, de tamaño $`O(p/K)`$, pues $`t\lt p`$. La fracción $`e/d=B_0/A`$ es única para la terna. En efecto, dos posibilidades tendrían producto cruzado divisible por $`p`$ y de tamaño $`O((p/K)^2)=o(p)`$. Tomo la fracción reducida y $`A\gt0`$. Si $`Z_0=\max(A,|B_0|)`$, entonces

```math
  A t=B_0 q+C p,\qquad |C|\le 2Z_0,\qquad
  \Pr(p,q,t\text{ seleccionadas})\ll\frac1{K^2 Z_0}.
```

La probabilidad sale de los $`O(p/(K Z_0))`$ múltiplos enteros de $`(A,B_0)`$ posibles para $`(d,e)`$ y de la medida por $`d`$ del §3.

Primero trato dos pares con el mismo $`q`$ en un sitio de tamaño $`m=m_i`$, por lo que $`p,t`$ son las dos etiquetas de $`P`$. Fijadas $`p,t`$, hay $`O(z^2)`$ posibles $`q`$ con $`Z_0\le z`$. En efecto, $`q\mid A t-C p`$ y este entero no se anula, pues $`p\nmid A`$ y $`p\ne t`$. Se cuentan las $`O(z^2)`$ combinaciones y sus $`O(1)`$ factores primos en la subfranja. También hay a lo sumo $`m`$ opciones. Sumando en escalas diádicas la cota $`\min(m,z^2)/z`$ se obtiene $`O(\sqrt m)`$. Por tanto la suma de las probabilidades de selección sobre las ternas consideradas es $`O(m^{5/2}/K^2)`$.

Segundo trato los pares con el mismo $`p`$ en dos sitios $`i,i'=i+jp`$, $`|j|\le H`$, permitiendo $`j=0`$. Fijo la primera pareja $`p,q`$ de $`i`$. En $`i'`$ la competidora $`t\in B`$ ha de ser distinta de $`q`$ por unicidad del encuentro. Ahora hay dos cotas distintas.

* Como $`A t\ne B_0 q`$ por primalidad y tamaño de los coeficientes, $`C\ne0`$, luego $`Z_0\ge p/(2 n^{.3682})\ge n^{.0006}/2`$.
* Hay $`O(z^3)`$ posibles $`t`$ con $`Z_0\le z`$ al elegir $`A,B_0,C`$. Una $`t`$ dada no se repite en los sitios considerados porque $`pt\gt M`$.

Para los sitios competidores con $`k\le m_{i'}\lt2k`$ hay a lo sumo $`O(Hk)`$ opciones. La suma de sus probabilidades de selección junto a $`p,q`$ está así acotada por

```math
   \frac{O(1)}{K^2}
   \min\big((Hk)^{2/3},Hk n^{-.0006}\big).
```

La primera cota se obtiene sumando $`\min(Hk,z^3)/z`$ en escalas diádicas.

## 6. Marcado conjunto

Dada $`\alpha`$, conservo independientemente cada pareja admisible de un sitio con $`m\gt0`$ con probabilidad $`\gamma m^{-3/4}`$, para una constante positiva pequeña $`\gamma`$. La esperanza total inicial es al menos

```math
  c_1\frac{\gamma}{K^2}\sum_i m_i^{5/4}
```

para $`c_1\gt0`$ absoluto. Borro los extremos de todos los conflictos del §5. Por los conflictos con $`q`$ común se pierde en esperanza a lo sumo

```math
 \frac{O(\gamma^2)}{K^2}\sum_{i:m_i\gt0}m_i^{5/2}m_i^{-3/2}
 \le \frac{O(\gamma^2)}{K^2}\sum_i m_i^{5/4}.
```

Para los de $`p`$ común, sumo primero por la segunda pareja. El factor extra en la cota por primera pareja es, salvo una constante,

```math
 \gamma\sum_{k\ \text{diádico}}
        k^{-3/4}\min\big((Hk)^{2/3},Hk n^{-.0006}\big)
 \ll\gamma H^{3/4} n^{-.00015}
 \ll\gamma n^{-.000075}.
```

Las dos series geométricas se separan en $`Hk=n^{.0018}`$. Tras sumar las $`m_i^2`$ primeras parejas por sitio y su probabilidad de conservación, la pérdida es $`o(\gamma K^{-2}\sum_i m_i^{5/4})`$. Esta cuenta usa probabilidades **conjuntas** de las ternas y solo requiere independencia para los sorteos posteriores de conservación.

Elijo $`\gamma`$ suficientemente pequeña. Quedan en alguna realización al menos una constante por $`L M/K^2`$ aristas. Al haber alguna arista admisible, la condición de reducción simultánea ya se cumple. Las exclusiones, los pasos y la separación de los cruces prueban el enunciado.

## 7. Qué excluye el resultado

Por poda se puede exigir grado mínimo $`\gg L`$ a los segmentos restantes sin perder más de la mitad de las aristas. Las configuraciones con una concurrencia única por segmento no sirven. Tampoco bastan las familias de direcciones sobre rectas afines en las que cada etiqueta de $`P`$ tome sus vecinos de su misma recta. Más generalmente, si a cada $`p`$ se asignan $`o(L\log n)`$ formas lineales como en §1, la cantidad de cruces en los que alguna de ellas da un cociente de altura permitida es $`o(L N)`$. En efecto, cada forma permite un solo $`q`$ y ese par de etiquetas se cruza una sola vez. Las formas se pueden decidir después de ver las aristas. Aquí $`o(L\log n)`$ se entiende uniforme en $`p`$.

Sigue siendo posible a priori que muchas rectas se corten en sitios distintos sin esas relaciones entre direcciones. El recuento no hace pequeña la suma con signo de las dos mitades de una ventana y tampoco exhibe una asignación de clases con pérdida sublineal.

Hay además una restricción que se lee sin elevación. Para dos vecinos marcados $`q,q'`$ de $`p`$, toda relación

```math
 A p+B_1 q+B_2 q'=0,\qquad
 |A|,|B_1|,|B_2|\le K
```

con enteros implica $`\ell'\mid B_1`$ y $`\ell\mid B_2`$. En efecto, $`A h_p+B_1 h_q+B_2 h_{q'}`$ tiene valor absoluto a lo sumo $`3/16`$, luego se anula y $`B_1 d+B_2 d'=0`$. Cada uno de los dos primos supera los dos cofactores. Así en una relación no nula los dos últimos coeficientes tienen valor absoluto mayor que $`n^{.1073}`$. Esto restringe las proyecciones aritméticas de una misma estrella de cruces.

## 8. Comprobaciones

[El control](control.py) usa aritmética exacta para los márgenes de exponentes, la inversión de $`d`$, la unicidad del cociente de una terna, tres cruces pequeños en una misma progresión, los cambios de segmento, 1200 pares de combinaciones de vectores y la forma cuadrática de la criba para 39 cortes. Son controles finitos de pasos intermedios. El ejemplo pequeño usa límites propios para primos y coeficientes y no modela la hipótesis asintótica de pérdida sublineal.

Se ejecuta con `python3 control.py` y con `python3 -O control.py`. La opción `--self-test` sustituye un segmento por la fase adyacente y debe producir `VIOLATION` con código 10 en ambos modos. Sin ella se obtiene `CONTROL_OK` y código 0.
