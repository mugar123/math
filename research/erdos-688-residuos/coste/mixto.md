# Separación efectiva con reparto libre en todos los primos hasta la raíz cuadrada

[B-240, §§3–7](../../../erdos/688/research/packets/efectivo/informe.md) · [B-241, (4) y §6](../../../erdos/688/research/packets/curvatura/informe.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. Argumento de autor a partir de la propuesta de D.** D sugirió el modelo mixto, el control de los coeficientes pequeños por traslación y la transferencia a B-241. Aquí se verifica la propuesta con umbral explícito, se recorta la franja auxiliar para controlar el borde y se incorpora su grado ponderado a Hölder. Esto evita pagar el redondeo en la constante de la cota de exceso. La prueba toma como insumos los resultados escritos citados de B-240 y B-241.

## 1. Resultado

En los enteros $`I=[1,n]\cap\mathbb Z`$ tomamos los primos $`n^c\lt p\le n`$. A cada uno se asignan coeficientes $`z_{p,a}\ge0`$, indexados por los residuos $`a\bmod p`$, de suma uno. Para $`p\gt\sqrt n`$ exigimos que sean enteros. Sean $`d(i)=\sum_p z_{p,i\bmod p}`$, $`G=\sum_{i\in I}(1-d(i))_+`$ y $`E_{\rm mix}`$ el supremo de los cortes positivos para los que se consigue $`G=0`$, con valor cero en vacío. Sea $`F`$ el mismo supremo sin exigir integridad para ningún primo.

Escribimos

```math
 L=\log n,\quad \alpha=1/e,\quad \delta=3\alpha-1,\quad
 \sigma=\frac{n^{-\delta/2}}{\sqrt L},\quad
 r=n^F,\quad R=n/r^3,\quad U=.0175\sqrt{R/L}.
```

Para **todo** $`L\ge1000`$ se cumple

```math
 \boxed{F-E_{\rm mix}\gt .000022\,\sigma,\qquad
 c\ge F-.000016\,\sigma\quad\Longrightarrow\quad
 G\gt .000016\,n\sigma.} \tag{M1}
```

La segunda conclusión vale para todas las asignaciones mixtas. De hecho, si $`0\le\kappa\le .0246/8.3`$, se tiene

```math
 c\ge F-\kappa U\quad\Longrightarrow\quad
 \frac Gn\gt\frac{.0246-8.3\kappa}{3.05}\,U. \tag{M2}
```

En particular, (M1) garantiza también más de $`.000016\,n\sigma`$ sitios con carga inferior a uno. La escala $`\sigma`$ tiende a cero. Esto no mejora la constante principal $`1/e`$.

## 2. Un precio y una ventana de traslaciones

Por monotonía basta probar (M2) con $`c=F-\kappa U`$. Si se añaden los primos que falten en un corte superior, puede usarse una clase entera por primo y el defecto no aumenta. Fijamos ese $`c`$ y suponemos que $`G/n\le(.0246-8.3\kappa)U/3.05`$.

Por B-240, §§3–4 y B-241, §6,

```math
 \alpha-1.12/L\lt F,\qquad
 r\le(7/4)n^\alpha\lt n^{.3685},\qquad
 U\gt .00755\,\sigma,\qquad
 1\lt\lambda=U/R,\qquad U\le10^{-9}/L^3 .
```

El certificado de B-240 en el corte $`F`$ es una probabilidad $`w_i`$ sobre $`I`$ que satisface

```math
 w_i\le 3.05/n,\qquad
 \sum_{r\lt p\le n}\max_{a\bmod p}
       \sum_{i\equiv a\bmod p} w_i\lt1 .
```

Tomamos $`h=\lceil n^{.929}\rceil`$ y la medida $`w_i/h`$ sobre $`(i,j)\in I\times[1,h]`$ con ambos índices enteros. Denotamos su media por $`\mathbb E`$. Todos los primos se trasladan por el **mismo** $`j`$. Escribimos $`Z_p=z_{p,(i-j)\bmod p}`$ y descomponemos la carga trasladada en

```math
 f=\sum_{p\le\sqrt n}Z_p,\qquad H=\sum_{p\gt\sqrt n}Z_p\in\mathbb Z_{\ge0},
 \qquad D=\mathbb E(1-f-H)_+,\qquad A=\mathbb E(f+H-1)_+ .
```

Todas las sumas sobre primos se restringen a los disponibles en el corte. Para cada $`j`$ las cargas de los primos mayores que $`r`$ tienen precio conjunto menor que uno por convexidad. Para $`n^c\lt p\le r`$ el precio medio es a lo sumo $`1/p+1/h`$, también para un reparto fraccionario. La criba de B-240, (19)–(20) y §7, da el mismo coste total $`\lt8.3(\kappa+2\cdot10^{-6})U`$ porque nuestra ventana es más larga. Se usa allí el intervalo de $`\lceil(\kappa+10^{-6})LrU\rceil`$ enteros hasta $`r`$, que incluye al primo de frontera si entra. Por tanto

```math
 A\lt D+8.3(\kappa+2\cdot10^{-6})U,\qquad
 D\le 3.05(G+h)/n .
```

La segunda desigualdad se obtiene trasladando los defectos originales cuando $`i\gt j`$ y cobrando uno en los $`i\le j`$. Aquí se necesita que el borde sea pequeño **ya desde el umbral explícito**. Se cumple

```math
 \frac h{nU}\le\frac{2\sqrt L}{.00755}
      \exp\big(-(.071-\delta/2)L\big)\lt .00004 .
```

Basta $`\delta/2\lt.05182`$ y evaluar la cota decreciente en $`L=1000`$. La hipótesis de contradicción da

```math
 D\le (.0246-8.3\kappa+.000122)U,\qquad
 A\lt .0248U,\qquad D+A\lt .05U . \tag{M3}
```

## 3. Cuánta masa no está en coeficientes grandes

Tomamos las franjas disjuntas de primos

```math
 S=(r,1.21r]\cap\mathbb P,\qquad
 T=(n^{.37},n^{.425}]\cap\mathbb P,\qquad
 m=\sum_{p\in S}\frac1p,\qquad
 \beta=\sum_{p\in T}\frac1p .
```

Por B-240, (10), (13)–(14), con $`s=|S|`$,

```math
 s\gt .02\,r/L,\quad m\ge s/(1.21r)\gt .016/L,\qquad
 \beta\ge\log(.425/.37)-1.107/(.37L)\gt.135 .
```

También $`m,\beta\lt1`$ por el certificado. Sea $`\mathcal Q`$ el conjunto de primos en $`(n^c,\sqrt n]`$. Por $`c\gt\alpha-1.121/L\gt.36675`$ y B-240, (10),

```math
 b=\sum_{q\in\mathcal Q}1/q
 \le\log(.5/c)+1.107/(cL)\lt.314 .
```

Para $`p\in S\cup T`$ definimos $`u_p=\sum_{a:z_{p,a}\le .6} z_{p,a}`$, $`t=\sum_{p\in S\cup T}u_p/p`$ y $`B_p=Z_p 1_{Z_p\le .6}`$. Para cada sitio $`i`$, entre los $`h`$ traslados una clase de $`p`$ aparece con frecuencia $`1/p\pm1/h`$. Una clase de $`p`$ y otra de $`q\in\mathcal Q\setminus\{p\}`$ aparecen juntas con frecuencia $`1/(pq)\pm1/h`$ por el teorema chino de los restos. Así

```math
 \mathbb E\sum_p B_p\ge(1-n^{.425}/h)t,\qquad
 \mathbb E\sum_p B_p(f-Z_p)
 \le (1+n^{.925}/h)bt .
```

Aquí y en el siguiente cálculo se suma $`p`$ sobre $`S\cup T`$. En el segundo miembro se usó $`\sum_a z_{q,a}=1`$, con independencia del número de residuos de peso positivo. Por integridad de $`H`$,

```math
 \begin{aligned}
 .4\sum_p B_p
 &\le\sum_p B_p(1-Z_p)
\\ &=(1-f)\sum_p B_p+\sum_p B_p(f-Z_p)
\\ &\le |1-f-H|+\sum_p B_p(f-Z_p).
 \end{aligned}
```

En efecto, si $`0\le f\le1`$, el primer término es a lo sumo $`f(1-f)`$, menor o igual que $`1-f`$ y que $`f`$. Si $`f\gt1`$ es no positivo. Se sigue

```math
 \big[.4(1-n^{.425}/h)-(1+n^{.925}/h)b\big]t\le D+A.
```

El coeficiente supera $`.079`$ pues $`n^{.925}/h\le e^{-4}\lt.019`$. En particular, por (M3),

```math
 t\lt U . \tag{M4}
```

## 4. Cruce con el grado ponderado

Por cada primo de las franjas elegimos una clase de peso máximo $`v_p=\max_a z_{p,a}`$, con indicadora trasladada $`X_p`$. Llamamos buenos a los primos con $`v_p\gt.6`$. Para los demás $`u_p=1`$ y para los buenos $`u_p=1-v_p`$. Usamos los grados

```math
 x_0=\sum_{p\in S} X_p,\qquad
 x=\sum_{\substack{p\in S\\p\ {\rm bueno}}}X_p,\qquad
 y=\sum_{\substack{p\in T\\p\ {\rm bueno}}}v_pX_p .
```

Aplicando el mismo recuento en $`j`$ y (M4),

```math
 \mathbb E[xy]\ge(1-n^{.795}/h)(m-t)(\beta-t),\qquad
 \mathbb E[y^2-y]\le\beta^2+n^{.85}/h .
```

En la segunda desigualdad las diagonales aportan $`v_p^2-v_p\le0`$. Por el certificado, $`\mathbb E y\lt1`$, luego $`\mathbb E y^2\lt3`$.

Ponemos $`\Omega=\{x_0\le 2\sqrt s,\ x\ge2\}`$. En los sitios con $`x=1`$ e $`y\gt0`$ la carga es mayor que $`.6+y`$ y $`y\gt .6`$. Por tanto $`y\le 3(f+H-1)_+`$ en $`x=1`$. La pérdida en el cruce al quitar $`x\le1`$ es a lo sumo $`3A`$. En $`x\ge2`$ el aporte de $`S`$ ya supera uno y se tiene $`y\le(f+H-1)_+`$, **sin pérdida de constante**.

En cada traslado la parte $`x_0\gt2\sqrt s`$ satisface $`\sum_{i:x_0\gt2\sqrt s}x_0(i,j)^2\le2s^2`$ por B-240, §7. Dos sitios distintos no pueden compartir más de dos primos de $`S`$ porque $`r^3\gt n`$. Por el tope de $`w_i`$ y Cauchy, la pérdida de este extremo en el cruce es a lo sumo $`\sqrt{2\cdot3.05\cdot3}\,s/\sqrt n\lt5s/\sqrt n`$. En conjunto

```math
 \mathbb E[xy1_\Omega]\ge.999m\beta . \tag{M5}
```

En efecto, la pérdida relativa a $`m\beta`$ es a lo sumo

```math
 n^{-.134}+\frac{UL}{.016}+\frac{U}{.135}
   +\frac{3\cdot.0248\,UL}{.016\cdot.135}
   +\frac{5\cdot1.21}{.135}n^{-.1315}
 \lt .001
```

por $`U\le 10^{-9}/L^3`$. En la diagonal del grado de apoyo,

```math
 \mathbb E[y^2 1_\Omega]
 \le\beta^2+n^{.85}/h+A
 \le1.001\beta^2 . \tag{M6}
```

Para justificar la primera desigualdad de (M6) se suman los productos de primos distintos sin recorte y se acota la diagonal **en** $`\Omega`$ por $`y`$.

## 5. Ternas y cierre

Se aplica B-241, (4) y §6, en cada traslado, con **toda** la franja $`S`$, incluidas las clases elegidas de los primos descartados al definir $`x`$. Se cumple $`x\le x_0`$ y el recorte de $`\Omega`$ está hecho sobre $`x_0`$. Por tanto

```math
 \begin{aligned}
 \mathbb E[x^3 1_\Omega]
 &\le \mathbb E[x_0^3 1_{x_0\le 2\sqrt s}]
\\ &\le 3.05\,s^3/(n\lambda)+3(m^2+s^2/h)+1
\\ &\le 3.051\,s^3/(n\lambda).
 \end{aligned} \tag{M7}
```

El término cúbico factorial se ha estimado con $`w_i\le3.05/n`$ y B-241. Se contaron los pares por traslación y se usó $`\mathbb E x_0\lt1`$ por el certificado. La última línea usa que $`s^3/(n\lambda)\ge .02^3/(L^3 U)\ge8000`$ y $`s\le r`$.

Hölder en $`\Omega`$ con los factores $`x,y^{2/3},y^{1/3}`$ y (M5)–(M7) dan

```math
 (.999m\beta)^3
 \le \mathbb E[x^3 1_\Omega]\,\mathbb E[y^2 1_\Omega]\,\mathbb E[y 1_\Omega]
 \le 3.051\,\frac{s^3}{n\lambda}\,1.001\beta^2 A .
```

Así

```math
 A\ge\frac{.999^3\,\beta}{3.051\cdot1.001\cdot1.21^3}\,U
 \gt .0248\,U ,
```

que contradice (M3). Queda probado (M2). Con $`\kappa=.0246/8.3`$ hay defecto positivo incluso en la frontera, de modo que

```math
 F-E_{\rm mix}\ge(.0246/8.3)U\gt .000022\,\sigma .
```

Para la otra afirmación basta $`\kappa=.0246/(8.3+3.05)`$. Con este valor, $`\kappa U\gt .000016\,\sigma`$ y $`(.0246-8.3\kappa)/3.05=\kappa`$. Esto prueba (M1).

**Alcance de la revisión.** Se ha comprobado el uso de los precios, la criba del descenso y el recorte de B-240 y B-241. La cota de curvatura de B-241 se usa tal como está demostrada allí. El argumento nuevo admite concentraciones arbitrarias de la carga alta en los sitios de exceso y no requiere repartir uniformemente los primos pequeños. No se ha formalizado en Lean.
