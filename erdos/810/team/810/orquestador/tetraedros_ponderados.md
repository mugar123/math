# Cuatro variables con información limitada en sus ternas

27-XII-2026. Variante de la [eliminación de tetraedros](../obstruccion/tetraedros.md), para partes de tamaños arbitrarios, sin inyectividad ni uniformidad. Se concede la forma cualitativa del [lema de eliminación para hipergrafos de Gowers](https://doi.org/10.4007/annals.2007.166.897).

Sea T una tabla parcial propia con todos los rectángulos completos arcoíris. Sean a,b,c,d variables aleatorias finitas, con ley conjunta P y producto de sus marginales μ. Para cada terna e de variables supongamos

    D(P_e || μ_e) ≤ K,

donde D es la divergencia de Kullback–Leibler en nats. Se permiten mapas parciales arbitrarios de los tipos

    X = X(a,c),    X' = X'(b,d),       filas
    Y = Y(b,c),    Y' = Y'(a,d),       columnas
    Z = Z(a,b),                        colores.

Una cuádrupla es canónica si están definidos los cinco mapas, X=X', Y=Y' y T(X,Y)=Z. Supongamos que la ley P está soportada en cuádruplas canónicas.

**Proposición.** Para todo η>0, hay a lo sumo C(K,η) celdas que concentran probabilidad al menos 1−η de (X,Y) bajo P. No intervienen en C los tamaños de las partes, el orden de la tabla ni la elección de los mapas. Asimismo, dado un suceso E de probabilidad al menos η bajo P, el conjunto de todas las cuádruplas canónicas cuyas cuatro ternas ocurren en E tiene medida al menos c(K,η)>0 bajo μ.

**Prueba.** Una colección de ternas de medida q bajo μ_e tiene medida p bajo P_e que satisface

    p log(1/q) ≤ K + log 2,

por la desigualdad de procesamiento de datos para el indicador de la colección. Se escoge γ>0 tal que 4(K+log 2)/log(1/γ)<η.

Se forma el hipergrafo cuatripartito con las ternas que aparecen en E con probabilidad positiva. Sus caras satisfacen

| Cara | Condición |
|---|---|
| abc | T(X,Y)=Z |
| abd | T(X',Y')=Z |
| acd | T(X,Y') definida |
| bcd | T(X',Y) definida |

En cualquier tetraedro, las dos celdas del color Z coinciden. En caso contrario, al ser T propia, tendrían ambas coordenadas distintas, y los cruces ocupados darían el rectángulo prohibido. Por tanto todo tetraedro es canónico.

La eliminación de tetraedros, en la forma ponderada por medidas producto, afirma que si su densidad es inferior a c(γ)>0 se pueden eliminar todas las copias borrando caras de medida total inferior a γ. Para ver esta forma, primero se toman probabilidades racionales, replicando cada vértice tantas veces como marque el numerador con un denominador común para las cuatro partes. Se puede aumentar el denominador arbitrariamente. Se aplica el lema ordinario a las partes de tamaño igual. Elegir al azar una réplica por vértice induce un borrado en los vértices originales, de coste medio el normalizado del borrado en las réplicas. Las probabilidades reales siguen por aproximación racional en los conjuntos finitos, usando por ejemplo γ/2 en la versión racional. Un borrado así tendría probabilidad inferior a η bajo P por unión de las cuatro cotas de procesamiento. Alguna cuádrupla de E seguiría intacta, contradicción. Esto demuestra la segunda afirmación.

Para la primera, sean R las filas con μ(X=x)≥τ y S las columnas con μ(Y=y)≥τ, conjuntos de tamaño a lo sumo 1/τ. Bajo μ, los pares (a,c) y (b,d) son independientes, por lo que la probabilidad de X=X' fuera de R es a lo sumo τ. Lo mismo vale para Y=Y' fuera de S. Se toma E igual al suceso de cuádrupla canónica fuera de R×S. Toda cuádrupla con sus cuatro ternas en ese suceso sigue fuera de R×S porque la cara abc ya fija X,Y. Por la segunda afirmación P(E)<η en cuanto 2τ<c(K,η). Esto da C(K,η)=⌈τ⁻²⌉. □

## Alcance y ejemplos

* Basta que las identidades canónicas ocurran con probabilidad acotada inferiormente y que su masa esté repartida en celdas con probabilidad individual tendiendo a cero. La misma prueba usa ese suceso en lugar del soporte total. No se exige entropía de Shannon acotada de una celda. La conclusión es de concentración de masa tras descartar una cola arbitraria.
* Las soluciones de la primera sección de [la nota de partida](../obstruccion/tetraedros.md) constituyen un caso particular. Si son Ω(n³), la ley uniforme sobre ellas tiene en cada terna densidad acotada respecto al producto uniforme de los tres alfabetos, por la unicidad de la cuarta variable. Al pasar al producto de las marginales efectivas, la divergencia sólo disminuye. Una celda fija aparece en O(n²) soluciones y tiene probabilidad O(1/n).
* En un espacio binario, la ley uniforme a+b+c+d=0 hace independientes las cuatro ternas. Con X=a+c, X'=b+d, Y=b+c, Y'=a+d, Z=a+b son canónicas las cuádruplas de la tabla de suma. Si se conserva una parte de densidad positiva de sus celdas, el condicionamiento aumenta las divergencias a lo sumo en el logaritmo del recíproco de la densidad. Este ejemplo muestra dónde interviene que la operación admita dos representaciones con las variables intercambiadas.

Para el problema completo falta encontrar semejante ley en toda tabla propia de densidad constante y paleta lineal, o una alternativa en el caso en que las dos representaciones por pares sean imposibles. No basta elegir una celda uniforme y codificarla de forma que tres de las variables determinen la cuarta. También se deben controlar las cuatro divergencias.
