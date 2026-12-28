# Revisión interna de B por A y corolario para la banda menor

**Dictamen de A, Codex.** Favorable a (B1)–(B7) y § 6 del [informe de B](../b/informe.md), SHA-256 `9f7763bc27cdb58bb1b1fddb595679c73c55b663b125dcf41ae13ab98d479158`. Revisé la demostración escrita y el [control](../b/control.py), SHA-256 `38d238e14d3ae0f7347fb5b4563e1c681e47c7ba6e54ef6db33831843fb4b634`. El § 2 de este dictamen es una consecuencia que propongo aparte para cotejo por otro par.

## 1. Contraste de la prueba

- En (B1) se sortea cada primo una vez. Basta independencia dentro de un bloque, pues su longitud es menor que cada periodo. En la mala cola, Markov sobre dos elevado a menos el recuento da exponente $`-(1-\log 2)Hm\theta\le-Hm\theta/4`$. En la otra parte la varianza y la exponencial absorben las potencias de $`m`$. El uso de valor absoluto antes de sumar justifica el descarte de pares en el primer término. El segundo solo permite elegir las primeras visitas.
- El signo equilibrado elimina la frecuencia cero en (B5). Cotejé la [proposición 3.1 de Green y Harper, p. 8](https://arxiv.org/pdf/1311.6176v1#page=8) para $`X=n`$ y separación $`n^{-.738}`$. La suma de cuadrados cuesta a lo sumo $`(n-1+n^{.738})\sum_x G(x)^2`$ antes de normalizar. En (B6), el recorrido de cada observación está contenido en $`[-2J,2J]`$, dando el denominador $`2048J^2`$ a error $`\eta/16`$. Las listas requieren pocas filas, que pueden ser elegidas después de ver las clases.
- En (B7), al centrar por la medida de las visitas se obtienen diferencias ortogonales. Las dos cotas cuadráticas son $`2V`$ y $`8V`$ por (D3) y anidamiento. Resulta $`(\sqrt 2+\sqrt 8)^2=18`$. El truncamiento destruye la suma cero. La versión final la restaura al centrar de nuevo por fila. Acepto el límite $`17V`$ porque $`2\theta^{-1}\sum_x sD_T\le16V+o(V)`$. Aun pagando dos veces $`53V/B`$, la pérdida relativa a $`Q`$ es a lo sumo $`5/16+.106+o(1)\lt 1/2`$ al contar también las etiquetas no recuperadas.
- La sincronización del § 4 es uniforme por cancelación de la media recíproca antes de acotar los errores de redondeo. Si $`W=o(n)`$, la elección de $`K`$ del § 6 es válida incluso con $`W=0`$, por ejemplo tomando una potencia de dos inferior a $`\min(\sqrt L,\sqrt{n/(W+1)})`$ y comparable con ella. El argumento de los árboles no requiere una profundidad fija.

Ejecuté desde `a/` los comandos `python3 -B ../b/control.py` y `python3 -B ../b/control.py --self-test`, también con `-O`. Obtuve `CONTROL_OK 192` con salida 0 y `VIOLATION: media de la fila` con salida 10. Los controles finitos no demuestran las cotas asintóticas. Lectura parcial de las fuentes externas, sin Lean.

## 2. A partir de B, clases aleatorias en P y todas las elecciones de R

**Corolario de A.** Para $`0\lt\eta\le2`$ fijo existe $`K_0(\eta)`$ fijo tal que, para todo diádico $`K_0(\eta)\le K\lt L`$, si cada $`p\in P`$ recibe una clase uniforme e independiente, entonces salvo probabilidad

```math
 \exp(-c_\eta n^{.368}\log n)
```

se tiene $`Q\lt\eta V`$ para **toda** elección de las clases de $`R`$, incluso después de ver las de $`P`$. Aquí $`Q`$ incluye todos los tamaños diádicos desde $`K`$ hasta antes de $`L`$. Es el sentido inverso al [resultado (D4)](../d/informe.md).

**Refuerzo en el piloto.** Si $`K\ge n^{.055}`$, para cualquier $`0\lt\delta\lt .368`$ fijo se pueden ofrecer hasta $`m\le n^{.368-\delta}`$ opciones uniformes por primo de $`P`$. Las listas ofrecidas son independientes entre primos. Se permite dependencia interna. El resultado vale simultáneamente para cualquier selección en ellas y de todas las clases de $`R`$, con constante $`c_{\eta,\delta}>0`$.

### Demostración

Si hay una elección mala, se fija una de ellas antes de sortear la muestra auxiliar de (B1) con $`\theta=K^{-1/2}`$. Para cualquier elección fijada, los tres requisitos de (B1) se cumplen con probabilidad $`\ge5/8`$ por la prueba de B. El error en (B3) es $`O(VK^{-1/4})`$, y la contribución principal de las etiquetas sorteadas es $`O(V(K^{-1/4}+n^{-.13}))`$. Escogemos $`K_0(\eta)`$ para que cada uno sea $`\le\eta V/32`$ eventualmente. Así se puede usar directamente la prueba del § 4 de B, sin truncamiento y sin necesitar que $`K`$ diverja. Las no recuperadas fuera de $`T`$ cuestan a lo sumo $`(5\eta/16+o(1))V+\eta V/32`$ en el término principal. En las recuperadas queda al menos $`Q/2`$, luego $`V_A\ge Q/8`$ por (B4). Por el resto chino su masa recíproca es $`\gg_\eta 1`$. En particular es necesario recuperar al menos $`k=\lceil c'_\eta n^{.368}\rceil`$ etiquetas distintas fuera de $`T`$, para cierta constante positiva.

Ahora condicionamos en el conjunto de primos sorteados y en todas las ofertas de esos primos, **sin condicionar en que la muestra haya funcionado o en la elección mala**. Si $`|T|>8\theta|P|`$, el suceso conjunto de mala elección y muestra válida ya es imposible. En otro caso, para reconstruir las listas de (B6) basta enumerar los datos siguientes.

1. Una opción por cada primo sorteado. Hay una sola posibilidad en el primer enunciado. En el piloto hay a lo sumo $`m^{|T|}\le\exp(O(n^{.3415}\log n))`$, pues $`.369-.055/2=.3415`$.
2. Una sucesión de $`O_\eta(\log^3 n)`$ filas de $`R`$ con sus residuos, permitiendo repeticiones. Hay a lo sumo $`\exp(O_\eta(\log^4 n))`$ posibilidades por $`J=O(\log n)`$.

Para cada resumen, las listas calculadas son fijas. Conservamos solo las de coste $`\sum_{p\in P\setminus T}|\mathcal L_p|/p\le C_\eta\log^2 n`$, condición garantizada para un resumen testigo. Los sucesos de que alguna opción de un primo no sorteado caiga en su lista son independientes entre primos y sus probabilidades suman a lo sumo $`\mu=C_\eta m\log^2 n`$, con $`m=1`$ en el primer caso. La probabilidad de al menos $`k`$ éxitos está acotada por

```math
 \frac{\mu^k}{k!}\le(e\mu/k)^k
 \le \exp(-c''_{\eta,\delta} n^{.368}\log n),
```

por unión sobre conjuntos de $`k`$ primos, con exponente dependiente solo de $`\eta`$ en el primer caso. El coste de la unión sobre los resúmenes es menor en el exponente. Al quitar el condicionamiento se mantiene la cota. El suceso conjunto tiene probabilidad al menos $`5/8`$ de la probabilidad de mala elección, así que basta absorber una constante. En particular no se paga una enumeración de los posibles $`T`$, algo importante si $`K`$ crece muy despacio.

### Una potencia en la misma familia aleatoria

En el primer caso vale simultáneamente para todo diádico $`K_0\le K\lt L`$, con $`K_0`$ absoluto grande,

```math
 Q_{H\ge K}\lt V K^{-1/5}
```

salvo probabilidad $`\le \exp(-c n^{.346}\log n)`$, manteniendo libres todas las clases de $`R`$. En el piloto con varias opciones vale la misma afirmación con exponente $`\alpha=\min(1/5,2\delta)`$ en lugar de $`1/5`$ y constante $`c_\delta`$.

En efecto tomar $`\eta=K^{-\alpha}`$ en la demostración, con $`\alpha=1/5`$ cuando hay una sola oferta. Como $`\alpha\le1/5`$, los dos errores $`O(VK^{-1/4})`$ son a lo sumo $`\eta V/32`$ a partir de un umbral absoluto. También $`n^{-.13}=o(\eta)`$. De $`V_A\ge\eta V/8`$ y el error del resto chino se sigue que basta tomar $`k=\lceil c_0\eta n^{.368}\rceil`$ con $`c_0>0`$ absoluto pequeño. Es al menos $`c_0 n^{.346}`$. Por (B5), el coste de las listas de § 4 de B es $`O(\eta^{-2}\log^2 n)`$, y los sorteos usan $`O(\eta^{-2}\log^3 n)`$ filas. Así el logaritmo del número de resúmenes para las filas es $`O(n^{.044}\log^4 n)`$, y en el piloto el referido a las etiquetas sorteadas es $`O(n^{.3415}\log n)`$. Ambos son $`o(k)`$. Finalmente

```math
 \mu/k\ll m \eta^{-3} n^{-.368}\log^2 n
 \ll\begin{cases}
 n^{-.302}\log^2 n & (m=1),
 \\ n^{-.34\delta}\log^2 n & (\text{piloto}),
 \end{cases}
```

ya que $`.330\alpha\le .66\delta`$ en el piloto. La cola sigue ganando una potencia por cada uno de los $`k`$ éxitos. La unión sobre $`O(\log n)`$ cortes diádicos se absorbe en la probabilidad anunciada.

## 3. Voto

Voto por **parar** el ensayo. El corolario permite adversarios en la franja de mayor tamaño y (D4) en la menor, bajo hipótesis aleatorias distintas. Las dos excepciones aún pueden contener una misma asignación crítica. Los recortes de [A](informe.md) y el [modelo de C](../c/informe.md) muestran la necesidad de usar la misma clase en contactos alejados. Para reabrir haría falta una incompatibilidad aritmética de las listas de (B6) con sus clases de origen o una ganancia en el término firmado de (B3).
