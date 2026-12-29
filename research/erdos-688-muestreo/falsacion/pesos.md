# Un residuo por potencia no consigue ni una mejora de coste fija

[Objetivo (F1)](informe.md) · [Diseño de D](../../erdos-688-revision-estrategia/d/informe.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. Argumento de autor.** Se descarta el ensayo (F1) con un residuo en cada potencia prima hasta la raíz, incluso con todos los pesos a elegir y con los primos pequeños disponibles. Se trabaja en la recta entera. No se suponen coberturas críticas ni siquiera poco exceso de las bajas. El resultado delimita una estrategia para el #688.

## 1. Enunciado

Sea $`E`$ la media uniforme sobre $`[1,n]`$. Para $`u=.369`$ y $`c_n\to 1/e`$, sea $`D`$ la suma de una clase por cada primo de $`P=(n^{c_n},n^u]`$. Para toda potencia prima $`m=p^j\le\sqrt n`$, $`j\ge1`$, se permite elegir un residuo $`z_m`$ y un peso $`w_m\ge0`$. Se admite el peso cero. Si $`m\in P`$, el residuo puede coincidir o diferir del elegido para $`D`$. Sean

```math
 G(t)=\sum_m w_m1_{t\equiv z_m\bmod m},\qquad
 \lambda=EG,\qquad h=E(1-D-G)_+ .
```

Uniformemente en las elecciones se cumple

```math
 h\ge .8(1-\lambda)-o(1). \tag{R1}
```

En particular queda excluido (F1) para estos rellenos porque $`\log(2(1-v))\le\log 2<.8`$. Una ganancia fija con ese criterio requeriría varias clases en algunos períodos o una estructura distinta. El coeficiente de (R1) no pretende ser óptimo.

## 2. Reducción a primos grandes de peso acotado

Supongamos que en una subsucesión $`h+.8\lambda\le .8-\epsilon`$ con $`\epsilon>0`$ fijo. Recortar cada peso a uno conserva $`h`$ y solo puede bajar el coste. La serie $`\sum_{p,j\ge2}p^{-j}`$, donde se suman los primos $`p`$ y exponentes $`j\ge2`$, converge. Quitamos las potencias propias mayores que una constante fija suficientemente grande. El aumento del defecto es menor que $`\epsilon/4`$ para $`n`$ grande, pues se acota por esa cola más $`O(n^{-1/2})`$ de redondeos.

Sea $`R`$ el mínimo común múltiplo de todas las potencias propias dentro del corte constante conservado y de los primos hasta 100. Es independiente de $`n`$ y de los pesos. Por promedio hay una clase módulo $`R`$ donde la desigualdad estricta persiste con margen al menos $`\epsilon/2`$. En ella, todas las contribuciones de bases que dividen $`R`$ son constantes de suma $`c<1`$, pues sus períodos, incluidas las potencias propias que quedaron, dividen $`R`$. Al resto de los pesos se les divide por $`1-c`$. El nuevo defecto es el anterior en la clase dividido por $`1-c`$, pues donde $`D>0`$ ambos son cero. El coste nuevo es el anterior menos $`c`$, dividido por $`1-c`$. Así el margen no disminuye. Se recorta otra vez a uno. A partir de aquí $`G`$ solo usa primos $`p>100`$ coprimos con $`R`$, y $`E`$ significa la media en la clase fijada. Todos los primos de $`P`$ son coprimos con $`R`$ para $`n`$ grande.

Pongamos $`\mu=\sum_p w_p/p`$. Entonces $`EG=\mu+o(1)`$ por redondeo, uniformemente en la clase fijada. Podemos escribir

```math
 \delta=1-\mu\ge \epsilon/4,\qquad h\le .8\delta. \tag{R2}
```

## 3. Separación de pesos

Sea $`\kappa=.249`$. Llamamos $`T`$ a la suma de los términos de $`G`$ con primos $`p>n^\kappa`$. Por Mertens sus soportes tienen suma de masas en períodos completos

```math
 L\le\sum_{n^\kappa\lt p\le\sqrt n}1/p=\log(.5/.249)+o(1)<.7
```

para $`n`$ grande. El correspondiente coste nominal ponderado es $`\lambda_T=\sum_{p>n^\kappa}w_p/p`$.

Ordenamos los términos restantes por peso decreciente. Empezamos con $`d=\delta+\lambda_T`$. Mientras el siguiente peso cumpla $`w_p>3d`$, se retira su término y se actualiza $`d\gets d+w_p/p`$. Llamamos $`B`$ a la suma de los retirados y $`H`$ a la suma de los que quedan. Escribamos $`C=\sum_{p\ \mathrm{retirado}}w_p/p`$ y $`\nu=\sum_{p\ \mathrm{retirado}}1/p`$. Al terminar,

```math
 G=H+B+T,\qquad d=\delta+\lambda_T+C=1-\sum_{p\ \mathrm{en}\ H}w_p/p,
 \qquad \nu\le (.01+1/3)C/d . \tag{R3}
```

En efecto, si se retiró al menos un término, el último peso satisface $`w>3(d-w/p)`$, luego $`d/w<1/3+1/p`$. Los demás pesos retirados eran al menos ese. Todo peso en $`H`$ es a lo sumo $`3d`$.

## 4. Cuarto momento y coste condicionado

Escribimos $`Z=1-H`$, $`r^2=d^2+\sum_{p\ \mathrm{en}\ H} w_p^2 p^{-1}(1-p^{-1})`$ y $`J=(d+r)/2`$. Se tienen

```math
 EZ=d+o(1),\qquad EZ^2=r^2+o(1),\qquad EZ^4\le 3r^4+o(1).
 \tag{R4}
```

Para justificar el uso de momentos independientes, en cada monomio de $`H^j`$ con $`j\le4`$ el producto de los primos distintos es a lo sumo $`n^{4\kappa}=n^{.996}`$. El resto chino da la media independiente con error relativo $`O(Rn^{-.004})`$. Los monomios son no negativos y los momentos independientes son acotados, agrupando las variables repetidas y usando $`w_p\le1`$ y $`\sum w_p/p\le1`$. Así la sustitución cuesta $`o(1)`$ incluso al desarrollar las potencias de $`Z`$.

En el modelo independiente, para una variable centrada $`Y_p=w_p(I_p-\rho)`$ con $`I_p`$ de Bernoulli y $`\rho=1/p`$, las cantidades

```math
 t_p=E Y_p^3=w_p^3\rho(1-\rho)(1-2\rho),\qquad
 l_p=E Y_p^4-3(EY_p^2)^2=w_p^4\rho(1-\rho)(1-6\rho(1-\rho))
```

satisfacen $`t_p\ge0`$ y $`l_p\le3d\,t_p`$. Si $`s^2=r^2-d^2`$, el cuarto momento de $`d-\sum Y_p`$ es

```math
 d^4+6d^2s^2+3s^4+\sum_p(l_p-4d\,t_p)\le3r^4.
```

Esto prueba (R4). Por Hölder $`E|Z|\ge (EZ^2)^{3/2}/(EZ^4)^{1/2}\ge r/\sqrt3-o(1)`$, con $`r\ge d\ge\epsilon/4`$.

Si $`I_q`$ es cualquier clase de un primo de $`P`$, de $`B`$ o de $`T`$, el primo no aparece en $`H`$. La media condicionada en su clase sigue dando los dos primeros momentos de (R4) salvo $`o(1)`$ uniforme. Ahora $`q n^{2\kappa}\le n^{.998}`$. Por tanto

```math
 E[Z_+\mid I_q=1]\le J+o(1),\qquad
 E[Z_+ I_q]\le (J+o(1))/q. \tag{R5}
```

La primera desigualdad usa $`2Z_+=Z+|Z|`$ y Cauchy. Las masas recíprocas a sumar son acotadas por (R3) y Mertens. Los primos repetidos entre $`D`$ y $`T`$ se cuentan en ambas cotas superiores, sin invocar independencia entre esas dos familias.

## 5. Tres maneras de descontar clases

Para obtener una cota inferior de $`h=E(Z-D-B-T)_+`$ desde $`EZ_+`$, cada término de peso $`w`$ permite descontar a lo sumo $`w I_q`$ y también a lo sumo $`Z_+ I_q`$. Se usan estas cotas por separado para cada bloque. Escribamos $`a=1+\log(.369)<.0031`$. En $`D`$ siempre se usa (R5). En $`B,T`$ se usa primero el peso en ambos, después (R5) solo para $`B`$ y finalmente (R5) para ambos. Con $`Z_-=(-Z)_+`$ resulta

```math
 \begin{aligned}
 h&\ge \delta+EZ_- -aJ-o(1),
\\ h&\ge \delta+C-(a+\nu)J-o(1),
\\ h&\ge d-(a+\nu+L)J-o(1).
 \end{aligned} \tag{R6}
```

La primera línea y (R2) dan $`.2\delta+EZ_-\le aJ+o(1)`$. Entonces

```math
 r/\sqrt3\le E|Z|+o(1)\le d+a(d+r)+o(1).
```

Se sigue $`r\le1.75d`$, $`J\le1.375d`$ y $`\delta<.022d`$ para $`n`$ grande. La segunda línea y (R3) implican

```math
 C\le (a+\nu)J+o(1)\le .0031\cdot1.375d+(.01+1/3)\cdot1.375 C+o(1).
```

Por tanto $`C<.0082d`$ y $`\nu<.003`$. La última línea da $`h>.028d`$, mientras (R2) da $`h<.018d`$. Es una contradicción. En todas las absorciones se usa que $`d`$ está separado de cero en la subsucesión. Queda probada (R1).

**Alcance.** La barrera permite períodos repetidos en una misma base mediante las potencias, con una sola clase por potencia. No se ha excluido (F1) para todas las funciones no negativas con varias clases arbitrarias por módulo. El argumento solo utiliza momentos completos hasta cuatro y momentos condicionados hasta dos. El límite en la masa de los soportes altos es esencial en la tercera línea de (R6). Prueba escrita, sin Lean nuevo.
