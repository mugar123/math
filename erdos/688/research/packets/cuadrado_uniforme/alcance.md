# B-277 · Sumar varias copias cambia el umbral suficiente

27 de diciembre de 2026 UTC. Tras la [lectura independiente de Codex](../../reviews/lectura_cuadrado/informe.md) se admite como prueba escrita el [informe](informe.md) para (1)–(21f) y para el coste, la obstrucción sin recorte y la consecuencia condicional de (22), con las precisiones de esta nota. Los anexos A y B del revisor se conservan aparte, pendientes de otra lectura.

## Cuánto se gana

Para $1/e<u<v<1/2$ y $2v<\alpha<1$ se toman los primos en $(n^u,n^v]$ y la media triangular de radio $N=\lfloor n^\alpha\rfloor$. La cantidad $\mathcal C$ del autor es el límite superior del cuarto momento de la función cuadrada sobre conjuntos de densidad decreciente, con entradas indicadoras disjuntas y divisor $n$. El límite en $n$ se toma antes de hacer decrecer la densidad. La cantidad $\mathcal C_1$ exige además que cada entrada esté contenida en una sola clase de su primo. Con $s=\log(v/u)$ se obtiene
$$
      \mathcal C\ \ge\frac{\mathcal C_1}{1-(1-s)^4}.
$$
Si la pérdida por sitio de las clases puede tender a cero a lo largo de una subsucesión, $\mathcal C_1=s^2$. En la franja de $0{,}368$ a $0{,}370$, con $\alpha=0{,}96$, bastaría por tanto acotar $\mathcal C$ por $0{,}001366$, más de 46 veces el umbral $s^2$ de una sola copia. Las otras dos alternativas de (5) corresponden a una misma entrada acotada o a listas de residuos de masa total a lo sumo uno en intervalos de $N$ sitios. **Siguen pendientes las tres cotas superiores.** Los ejemplos (14) y (16) importan al ensayar a densidad fija.

## Orden de las elecciones y controles

* Las listas, los pesos y las columnas de (17) y (21c) se fijan en el orden de cada enunciado antes de trasladar la primera lista. Los selectores especificados pueden variar después. En (21a) el resultado para las copias trasladadas concierne al valor esperado y requiere (21b). Para esos exponentes numéricos la segunda alternativa de (21b) admite hasta 100 copias. Nada obliga al traslado cero a ser típico.
* En (16) se usa la cota cuantitativa del §11 de [Green y Tao, versión 6 de 2007](https://arxiv.org/pdf/math/0404188v6), con positividad de la constante indicada en la página 1. Se ha cotejado el enunciado citado en el original. No se ha revisado su demostración. Es una entrada solo para el ejemplo de §6.
* Se repitieron el [programa de autor](verificar.py) y el [control independiente](../../reviews/lectura_cuadrado/control.py) con y sin optimización y con ambos casos negativos. En el §9 del autor, las 64 comparaciones de medias completas y las 124 dominaciones agrupadas de la función de traza corresponden a la disposición $(p,q),r$. El §10 del dictamen detalla la cobertura efectiva de las dos disposiciones, incluidos los intervalos incompletos. Permitir un peso elegido después de observar el traslado rompe una identidad del control.

La existencia de una cota uniforme para el tercer momento factorial de (22) tras retirar los grados extremos también sigue abierta. No se deduce una mejora de $1/e$ ni se añade un resultado en Lean.
