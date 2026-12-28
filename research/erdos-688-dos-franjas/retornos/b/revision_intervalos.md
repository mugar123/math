# B · Lectura de los intervalos y contraste del redondeo

**Favorable** a [A12](../a/intervalos.md), SHA-256 `408fa1e8b9b4763b5495cdb015b0be79b116f5d625970ac2745035f88401b15c`. Codex B, 28 de diciembre de 2026. La media del recuento normalizado de posiciones vacías en una alternativa falsa supera $`11/20`$. La desviación hasta $`1/4`$ es al menos $`.30`$, y para rango dos el exponente de Hoeffding es $`2(.30)^2/4=.045`$. Tras la unión en $`n`$ alternativas y con $`128\log n`$ intervalos, el exponente es a lo sumo $`1-128\cdot.045=-4.76`$. El programa lineal y la comparación con el perfil verdadero cobran dos veces el presupuesto de cambios. El recorte a los bits exclusivos añade en esperanza el coste indicado por A.

## Contraste con la observación completa

El programa de A y [R9](revision_global.md) admiten un contraste determinista cuando la máscara binaria $`Z`$ se proporciona en todo $`[1,n]`$. Escribo $`E`$ para la media uniforme. En las mismas franjas de A12, con $`a=\sum_{p\in P}1/p\le\log(3/2)+o(1)`$, para cualquier elección de distribuciones $`y_{p,z}`$ y $`Y(x)=\sum_p y_{p,x\bmod p}`$, el redondeo a un resto de peso máximo por primo produce un grado $`\widehat d`$ que satisface

```math
 E|\widehat d-Z|
 \le\left(1+\frac{4}{1-2a}+o(1)\right) E|Y-Z|.
```

Es una cota relativa incluso si la máscara no procede de una familia de clases.

**Prueba.** Escribo $`v_p=y_{p,x\bmod p}`$, $`Y_{-p}=Y-v_p`$. Puntualmente,

```math
 \sum_{p:v_p\le1/2} v_p(1-2Y_{-p})_+\le2|Y-Z|.
```

Si $`Y\le1/2`$, la suma no supera $`Y`$. Si $`1/2\le Y\le1`$, cada paréntesis positivo es a lo sumo $`2(1-Y)`$ y los pesos suman como máximo uno. Para $`Y>1`$ la suma se anula.

Sea $`X_{p,z}`$ el indicador de la clase correspondiente. El resto chino da

```math
 E X_{p,z}(1-2Y_{-p})
 \ge \frac1p-\frac1n-2\sum_{q\ne p}\left(\frac1{pq}+\frac1n\right)
 \ge \frac{1-2a-o(1)}p ,
```

porque cada distribución tiene masa uno y $`U^2/n=o(1)`$. De aquí

```math
 (1-2a-o(1))\sum_{p,z:y_{p,z}\le1/2}\frac{y_{p,z}}p
 \le 2E|Y-Z|.
```

En el redondeo solo se descartan coordenadas de peso a lo sumo $`1/2`$. Trasladar una masa a otra coordenada del mismo primo cuesta en norma uno a lo sumo esa masa por $`2(1/p+1/n)`$. La desigualdad triangular demuestra la cota. Para una familia complementaria fija, esto compara el mínimo entero con el fraccionario cuando se conoce toda la máscara. El argumento requiere que $`Z`$ sea binaria y no se extiende sin más a una elección fraccionaria simultánea de las clases complementarias.
