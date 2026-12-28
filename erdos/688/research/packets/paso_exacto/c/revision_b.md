# C revisa la dispersión de B

**B-382. Dictamen favorable a (B1)–(B9) en el dominio declarado.** Leí los seis apartados del [informe B](../b/informe.md) y el [control](../b/control.py), SHA-256 respectivos `0a87c7c60f37c8cc10b787d3aab71efe53298bc838672b1451acfae8b67376ad` y `8a154e3ea9f0086aaefd7b5242615d0c2f655ddcc2b9401a7fd6f7e27c699dbb`. Contrasté el uso de [B-381 D, §§1 y 4](../../compatibilidad_listas/d/informe.md). Es una revisión de prueba escrita y controles finitos, sin ejecución de Lean.

## Del paso al cociente

* (B1) cuenta a lo sumo dos antecedentes al fijar $p,r$ y el destino, uno por signo. El coste sigue siendo dos para un índice aleatorio independiente aunque su ley no sea uniforme. El extremo más lejano se aparta de $x$ a lo sumo $n/3+n/16<n/2$ hacia el interior.
* (B2) usa solo unidades porque cada factor es menor que cualquier primo de $T$. Al sumar sobre caracteres primitivos, el cuadrado de la normalización de Gauss aporta $1/D$ y ampliar la suma a todos los caracteres cuesta el factor $\varphi(D)$. El producto puede admitir muchas factorizaciones, pero la cota del divisor de orden fijo da $\sum c_l^2\le\max c_l\le H^{-j}n^{o(1)}$. Las fracciones reducidas se separan incluso al reunir módulos distintos. Si $H^j<D$, la congruencia de dos productos en el soporte equivale a igualdad.
* (B3) promedia sobre las unidades, por lo que hay que excluir el residuo del ancla. Los cuatro factores del numerador y los cuatro del denominador dan $|A(\chi)|^8$. En un bloque $Q$ el error agregado es $\ll n^{o(1)}(Q/H^4+1/Q)$ y $.493-.534=-.041$.
* (B4)–(B5) condicionan en $\mathcal I$, que exige $B\mid A$ y $A/B\le H$. La integridad sola equivale a $B\mid A$ porque $(B,pr)=1$. Un cociente mayor que $H$ podría aún caber en el intervalo. El recuento por divisores y el subsuceso explícito en que el cociente es $K_1$ encajonan ambas probabilidades en $n^{-.534+o(1)}$. Bajo $\mathcal I$ se conserva independencia respecto de la visita, suficiente para (B1). No se requiere uniformidad condicional del cociente. La separación de medias en (B5) compara cantidades promediadas en la visita y los índices.

## Potencias y testigos

En (B6), los términos de $\sum d^3$ con tres primos distintos cuestan a lo sumo $(\#P)^3$, y los restantes $O(n)$ por el resto chino. Esto da $(1.107-.12-1)/2=-.0065$ en la cola. En el resto, $\sum_q\mathbb E[\lambda_q(y)1_{d(y)\le n^{.12}}]/q\ll n^{.12}\sum_q q^{-2}=o(1)$. La cola se paga una sola vez, pues $\sum 1/q=O(1)$. Así se obtienen las opciones acotadas que excluyen el ancla.

En (B7), la diagonal positiva procede de igualar tanto la opción como el índice en el momento segundo. El carácter principal resta $1/(q-1)=o(1/H)$ tras normalizar. La medida $|c_\chi|^2/(q-1)$ tiene masa a lo sumo uno. Por Hölder su momento séptimo de $|A(\chi)|$ domina la potencia $7/2$ del segundo, y $|c_\chi|\ge |c_\chi|^2$. Sale $.490-7\cdot .1335/2=.02275$. Esto impide cerrar el cálculo sumando módulos. No es una cota inferior del error con signos.

Para (B8), si $\alpha,\beta$ son los exponentes respectivos de $E_{4l-1}$ y $\sum E_j$, el número de productos malos tiene exponente a lo sumo $\beta+(j-4l)\alpha+.008(j-4l+1)+o(1)$. Rehice los tres valores $.361,.468,.214$. Se multiplican por el coste de fijar los testigos **antes** de condicionar en su éxito. Al primero del subconjunto se aplica (B6), aunque no sea el de $x$. Cada nuevo índice independiente da probabilidad a lo sumo $1/H$ para el primo prescrito, pues cada residuo de su lista se visita a lo sumo una vez y el sorteo requiere $m\ge1$. Las potencias $-.009,-.0355,-.423$ y la cola de (B6) dejan margen frente a $-.004$. En los productos buenos, la separación por conductor cuenta cada carácter no principal una vez. Parseval y Cauchy dan el factor $1/4$ en la distancia al cuadrado. Para el límite por cardinal el caso ajustado es $11\cdot.1335=1.4685<1.470$.

En (B9), condicionados los primeros datos, si el ancla y los nuevos vecinos pasan el umbral y los índices nuevos son distintos, su producto pertenece a $\mathcal R$. Por ello la masa uniforme de su complemento está acotada por la probabilidad condicional de fallo más la distancia de (B8). Se integra con $1_{\mathcal G}$, sin dividir por $\Pr(\mathcal G)$. La imagen modular obtenida no suministra una visita adicional. La permutación del ejemplo abstracto en el primer cuarto sí impide que el ancla sea visita, ya que el desplazamiento allí es mayor que $n/4$ para $n$ grande.

## Reproducción

Ejecuté ambos controles con `python3 -B -I`, también con `-O`, con y sin `--self-test`. La salida coincidió entre modos y el canal de error quedó vacío. El control de B obtuvo siete módulos, 65.536 cocientes y 12.992 admitidos. Al olvidar el residuo del ancla dio `VIOLATION: modo principal del cociente`.

Mi [control independiente](control_b.py), SHA-256 `28c7bc367a6ca828ff81537d0ebdd341f83e1c71ac2b693bf5e91da423c8ed11`, usa fuera de las bandas $H=12$ y una fila de 192 visitas de paso $179\cdot181$. Comprueba la dominación de traslaciones en la fila entera. Para cada orientación, con listas vacías, unitarias y dobles, enumera la selección de los primeros testigos para una visita inicial fija. Las probabilidades de $\mathcal G$ son $1,1/8,1/144$ para $b=1,2,3$. Calcula por convolución la distribución exacta del producto con reemplazo y por subconjuntos la imagen de vecinos distintos para cortes $1,2,3$. Contrasta la distancia por colisiones y la desigualdad de cobertura anterior en doce familias, sumando 1.148 residuos en los recuentos. Al permitir repetir un primo dio `VIOLATION: testigos distintos para b=2`. Los aciertos dieron código 0 y las dos alteraciones el 10.

**Alcance.** Sigue faltando controlar la correlación de la divisibilidad con la marca en las filas auténticas. El ejemplo local de listas libres no refuta (D4).

## Precisión de C · Excluir los primos testigos en los demás sitios

Añado una consecuencia escrita, separada del dictamen. Si $\beta=\sum |L_q|/q=O(1)$, como en (D4) bajo $M(P)=o(1)$, (B9) sigue valiendo si se exige que cada testigo $q_i$ marque **solo su propio sitio** entre $x_1,\ldots,x_b,y,y_1,\ldots,y_{4b}$. En $\mathcal G$ se impone que $y$ y los demás $x_j$ no estén en ninguna opción de $L_{q_i}$, para cada $i$. En $\mathcal R$ se restringen además los vecinos realizadores a los que no estén en ninguna de esas listas. El ancla permanece fija con la fórmula original de B.

Para verlo, pongamos $D_L(z)=\sum_q1_{z\bmod q\in L_q}$. Por la misma cuenta de (B6),
$$
 \mu(D_L1_{d\le n^{.12}})\ll n^{.12}\beta .
$$
En cada pareja de testigo y sitio ajeno bastará perder $O(n^{-.0065+o(1)})$ de probabilidad antes de condicionar en $\mathcal G$.

1. Si el sitio ajeno es un $x_j$ con $j\ge2$ o un $y_j$, su índice uniforme es independiente de la elección de $q_i$ dada la visita inicial y los datos del propio $i$. Cuesta a lo sumo $|L_{q_i}|/H$ por distinción de los residuos. Fuera de la cola de $d(x_i)$, la probabilidad de elegir $q_i=q$ es $\ll n^{.12}/q$ por (B6). El coste agregado sin la cola es $\ll n^{.12}\beta/H$.
2. Para $i\ge2$ y sitio ajeno $z=x$ o $y$, fijar la visita inicial y sumar sobre los $D_L(z)$ primos posibles. Cada uno tiene probabilidad $\le1/H$ de ser el escogido por $i$. De nuevo el coste fuera de la cola de $d(z)$ es $\ll n^{.12}\beta/H$ por dominación y la cuenta anterior.
3. Para $q_1$ frente al ancla original se obtiene una cuenta entera más fuerte. Fijemos $q$, dos opciones $z,z'\in L_q$ y el signo $\epsilon$. Para que $x\equiv z$ e $y\equiv z'\pmod q$ es necesario que
   $$
   A=pr\lfloor n/(3pr)\rfloor\equiv\epsilon(z'-z)\pmod q,\qquad
   n/3-2n^{.8665}\le A\le n/3.
   $$
   Hay $O(n^{.8665}/q)$ candidatos enteros. Cada $A$ admisible determina a $p,r$, pues el cociente entero que multiplica a $pr$ es positivo y menor que $\min P$. Así $r,p$ son los dos mayores factores primos de $A$. Con estas etiquetas y $z$ hay a lo sumo un $x$ por $prq>n$. Si se elige $q_1=q$, su probabilidad condicional es a lo sumo $1/|L_q|$. Sumando en las dos opciones y los primos, la probabilidad total de este caso es $O(n^{.8665}\beta/V)=O(n^{-.1335}\log n)$.

Como $.12-.1335=-.0135$ y cada cola cuesta $O(n^{-.0065+o(1)})$ por (B6), la unión de estos sucesos cabe dentro del error de (B9). Las exclusiones sobre los $y_j$ se pagan al pasar del producto aleatorio a la imagen de las realizaciones, igual que las repeticiones. Esta precisión exige el presupuesto $\beta$ y no resuelve el paso del producto a la visita entera.
