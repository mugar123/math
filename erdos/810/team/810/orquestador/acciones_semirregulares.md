# Dos acciones semirregulares y desplazamientos del conjugante

27-XII-2026. Argumento de investigación para el problema 810. Se usan las secciones 3 a 6 de [la nota cuadrática](recurrencia_cuadratica.md), con las mismas convenciones y sus dependencias externas. En esta versión los conjuntos permitidos pueden variar arbitrariamente de una fila a otra. Esta libertad es esencial en la [formulación del problema completo](../../../notes/commutators.md). Todavía se impone una hipótesis a las permutaciones de las filas.

## 1. La versión con acciones semirregulares es general

La [condición de traslaciones de Xiuzhi Yang](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/translation-equivariant-mappings/proof.md) se refiere a conjuntos de diferencias en un grupo abeliano, con la misma traslación en filas, columnas y colores. Aquí el grupo binario sólo etiqueta filas. Las permutaciones de estados y los dominios varían libremente en esta primera sección. En la aplicación cuadrática de más abajo, la energía de las parejas de parámetros de las filas es distinta de [la energía de la gráfica de un transversal de Yang](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/additive-energy-obstruction/proof.md).

Sean P_i permutaciones de un conjunto Y y D_i⊂Y con

    P_i D_j ∩ P_j D_i = ∅                     si i≠j.                    (1)

Se puede dar a las filas etiquetas en un grupo binario I ampliando su número a la siguiente potencia de dos. Se toma D_i vacío para cada fila nueva, en cuyo caso (1) se conserva con cualquier permutación en esa fila. En I×Y se definen

    U_d(i,s)=(i+d,s),      G(i,s)=(i,P_i s),      V_d=G⁻¹ U_d G.

Poniendo T={(i,s):s∈D_i}, la condición (1) equivale a

    T ∩ U_d V_d U_d T = ∅                     para d≠0.                  (2)

En efecto U_d V_d U_d(i,s)=(i+d,P_i⁻¹ P_{i+d}s). Ambas acciones son libres y tienen |Y| órbitas. A diferencia del [caso regular](recurrencia.md), (2) sí contiene el problema completo. Para estudiar una solución de densidad positiva habría que tener simultáneamente |T|≥δ|I||Y| e |I|≥δ|Y| para algún δ>0.

## 2. Un resultado sin hipótesis sobre los dominios

Sean V un espacio binario, n=|V| y Q:V→V una permutación de grado algebraico a lo sumo dos. Normalizamos Q(0)=0 restando una constante en la llegada. Denotamos por B la polarización de Q y por B_e la aplicación B(e,·). Supóngase

    dim ker B_e ≤ c                           para e≠0,                 (3)

con c fijo. Tómense I=Y=V y

    P_i(y)= Q(y+i)+i.                                                   (4)

**Proposición.** Para todo δ>0 existe κ=κ(c,δ)>0 tal que, para n suficientemente grande y cualquier familia D_i⊂V con ∑_i |D_i|≥δn²,

    E_{i,j} |P_i D_j ∩ P_j D_i| / n ≥ κ.                                 (5)

En particular (1) es imposible en estas condiciones. En el caso D_i+i independiente de i se recupera la recurrencia de [la nota anterior](recurrencia_cuadratica.md). La condición (1) exige disjunción en las permutaciones completas. En una tabla parcial en la que las entradas usadas coinciden con (4), no basta verificar la prohibición de los rectángulos sobre esas entradas para deducir (1).

## 3. Fourier en la fila

Escríbase f(i,s)=1_{D_i}(s+i). Con d=i+j, la igualdad de las dos imágenes corresponde a que

    Q(s+d)+Q(t+d)=d,

donde f(i,s)=f(j,t)=1. Para cada s el único t posible es

    R_d s=d+Q⁻¹(d+Q(s+d)).

La cantidad de (5) es por tanto E_{i,d,s} f(i,s) f(i+d,R_d s). Es no negativa incluso si se restringen los sumandos a cualesquiera desplazamientos e=R_d s+s.

Escribimos χ_ξ(s)=(−1)^{ξ(s)} y f_ξ(s)=E_i f(i,s)χ_ξ(i) para ξ∈V*. Si D⊂V es un conjunto de desplazamientos de la segunda coordenada, la cantidad restringida resulta

    ∑_ξ E_{e,s} 1_D(e) w_{e,ξ}(s) f_ξ(s) f_ξ(s+e),
    w_{e,ξ}(s)= ∑_{d:R_d s=s+e} χ_ξ(d).                                (6)

Siempre ∑_ξ ||f_ξ||₂² = E f² ≤1. Definimos T_e=I+B_e y C_ξ e=B_e*ξ, usando * para la traspuesta. Entonces

    w_{e,ξ}(s) = ∑_{v:T_e* v=C_ξ e} χ_{ξ+v}(Q(e)) χ_v(s).                (7)

En efecto el desplazamiento e exige T_e d=Q(e)+B_e s. En su indicador de igualdad se introduce un carácter η. La suma sobre d impone T_e*η=ξ, y B_e*η=η+ξ. Sustituir v=η+ξ da (7). El número de caracteres es a lo sumo |ker T_e|, y por (3)

    E_e |ker T_e| ≤ 1+2^c.                                              (8)

Para este último punto se cuentan las soluciones de B(e,x)=x fijando primero x≠0. Además |w_{e,ξ}|≤w_{e,0} y E_s w_{e,0}(s)=1 para cada e por el carácter constante de (7).

## 4. Las posibles frecuencias estructuradas

Se razona por contradicción en una sucesión n→∞ en la que (5) tiende a cero. Usamos directamente la construcción de las secciones 4 a 6 de [la nota anterior](recurrencia_cuadratica.md), con e en lugar de d. Se permite pasar a subsucesiones. Recordamos sus conclusiones, que no dependen de la función f.

* Hay como máximo c aplicaciones A_i:V→V* con la propiedad de la sección 4 de esa nota, independientes módulo rango acotado y maximales con esa condición. En lo sucesivo A sin subíndice recorre su espacio de combinaciones.
* Hay como máximo c formas independientes ζ_j con C_{ζ_j} de rango acotado y que forman un sistema maximal. Para cada combinación A se ha elegido, si es posible, η_A tal que A+C_{η_A} tenga rango acotado. Para A=0 se elige η_0=0. Las maximalidades y las imposibilidades se mantienen en toda subsucesión posterior.
* Hay un conjunto D de densidad positiva definido por un número acotado de ecuaciones escalares de grado a lo sumo dos que se satisfacen en cero. En D se cumplen B_e* A e=0, C_{ζ_j}e=0 y (A+C_{η_A})e=0 para todas las elecciones.

Para cada A con η_A elegido escribimos L_A=η_A+span{ζ_j}. Son conjuntos disjuntos para n grande. Si hubiese coincidencia, dos combinaciones distintas diferirían por una aplicación de rango acotado, imposible por la independencia. Para ξ∈L_A y e∈D se ve que v=A e es una de las frecuencias de (7), pues

    T_e* A e = A e = C_ξ e.

La llamaremos la frecuencia prevista de (7), y si ξ no está en ningún L_A no hay tal frecuencia.

**Afirmación.** En ninguna subsucesión puede haber ξ∈V*, una aplicación afín e↦A'e+ℓ y una proporción positiva de e de D en los que esa aplicación dé una frecuencia de (7) distinta de la prevista. Se incluyen las ξ sin frecuencia prevista. Aquí ξ y los coeficientes pueden variar con el término de la sucesión.

En efecto T_e*(A'e+ℓ+ξ)=ξ en los puntos seleccionados. El argumento de la sección 4 de la nota anterior confiere a A' la propiedad allí indicada, porque la constante añadida se cancela al polarizar. Por maximalidad, en una subsucesión A' difiere de una combinación A por una aplicación de rango acotado. En una proporción positiva de los puntos la frecuencia no prevista tiene por tanto la forma v=A e+η con η constante en e. Usando B_e* A e=0 en D se deduce

    (A+C_{η+ξ})e+η = 0.

Una fibra de densidad positiva da rango acotado a la aplicación lineal. Por la elección anterior existe η_A y C_{η+ξ+η_A} tiene rango acotado. En una subsucesión η+ξ+η_A es combinación de las ζ_j. Esto fuerza (A+C_{η+ξ})e=0 en todo D. De aquí η=0 y ξ∈L_A, de modo que v era precisamente la frecuencia prevista. Se obtiene la contradicción.

## 5. Preparar las ecuaciones de D

Podemos reducir D conservando densidad positiva y exigiendo que

    mín_λ E_e 1_D(e) χ_λ(e) ≥ −o(1).                                  (9)

En efecto, para cada una de las combinaciones de las ecuaciones cuadráticas de D, extraemos una subsucesión sobre la que el rango de la polarización es acotado o tiende a infinito. Para los casos de rango acotado tomamos un subespacio W de codimensión acotada donde todos esos polinomios se anulan. Se consigue intersectando sus radicales y anulando las correspondientes formas lineales en la intersección. Se ha usado que los polinomios se anulan en cero. Las restantes polarizaciones siguen teniendo rango tendiendo a infinito en W. Restringimos D a W. Al desarrollar el producto de los indicadores de las ecuaciones en caracteres de esos polinomios, los términos que se anulan en W dan múltiplos positivos del indicador de W. Los demás tienen todos los coeficientes de Fourier o(1), pues para un polinomio cuadrático q en W

    |E_{x∈W} (−1)^{q(x)+λ(x)}|² ≤ 2^{−rango polar(q)}.

Basta promediar el producto en x y en x+h, sumando primero en x. Esta prueba da (9), y el término de la combinación nula garantiza densidad positiva.

## 6. Las fases cúbicas

Para toda combinación no nula A de las A_i y todo polinomio cuadrático escalar q, se tiene uniformemente

    E_e (−1)^{(A e)(Q(e))+q(e)} = o(1).                                 (10)

Para probarlo, tomamos W de codimensión acotada donde B_e* A e se anula sobre W para e∈W, según la propiedad de la sección 4 de la nota anterior. La forma trilineal

    T(x,y,z)=(A x)(B(y,z))

es alternante en W porque se anula cuando dos argumentos coinciden. En característica dos es por tanto simétrica. La tercera diferencia del exponente de (10), sobre desplazamientos x,y,z∈W, es la suma de T(x,y,z), T(y,x,z) y T(z,x,y), es decir T(x,y,z).

Si fallara (10), el sesgo sería de módulo separado de cero en alguna clase lateral de W. Tomar una diferencia y elevar al cuadrado la media muestra que, para una proporción positiva de x∈W, la derivada en x tiene sesgo de módulo separado de cero sobre esa clase. Es cuadrática, con polarización T(x,·,·). La cota de la sección 5 da rango acotado para esas secciones. Por Bogolyubov y el argumento de selección de parejas de la sección 4 de la nota anterior, aplicado a R(x,y)=T(x,y,·), se obtiene un W'≤W de codimensión acotada en V con T nula en W'×W'×W'. En particular A(W') anula B(y,W') para cualquier y≠0 en W'. Pero B(y,W') tiene codimensión acotada por (3). Esto da rango acotado para A, contradicción. El desarrollo del indicador de D como en la sección 5 y (10) prueban que todos los coeficientes de Fourier de

    e ↦ 1_D(e)(−1)^{(A e)(Q(e))}

son o(1) para A≠0.

## 7. Control de los demás caracteres

Para K fijo llamemos buenos los e con |ker T_e|≤K. En (7) suprimamos la frecuencia prevista, si existe, y denotemos por r_{e,ξ} el resto. Afirmamos que

    sup_{ξ,||g||₂=1} |E_{e,s} 1_D(e) 1_bueno(e) r_{e,ξ}(s) g(s)g(s+e)| = o(1)    (11)

para g real. Supuesta una violación con módulo ≥ρ>0 en una subsucesión, se puede truncar g a cero donde |g|>M, con M constante suficientemente grande. En efecto el núcleo restante se acota por K y la masa L¹ descartada es ≤1/M, así que el coste es ≤2K/M. Se han usado la independencia de s y s+e antes de imponer las restricciones y la desigualdad ||g||₁≤1.

Para la función truncada quedan por lo menos ρ/2 en módulo. Como el resto es suma de a lo sumo K caracteres con coeficientes de módulo uno, para una proporción positiva de e buenos en D hay una frecuencia no prevista v_e con

    |E_s g(s)g(s+e) χ_{v_e}(s)| ≥ ρ/(4K).

La sección 3 de la nota anterior, aplicada a la truncación dividida por M, da un fragmento afín de tamaño Ω(n). Esa sección funciona para cualquier función real acotada en módulo por uno, porque sólo usa la identidad del cuadrado de la transformada de la derivada y Parseval. Se contradice la afirmación de la sección 4. Esto prueba (11).

## 8. Conclusión

Partimos de la cantidad restringida de (6) con D preparado como antes. Eliminar los e malos en la expresión original, no negativa en cada desplazamiento, proporciona una cota inferior. En los buenos, la suma de las contribuciones no previstas es o(1), pues (11) se aplica a cada f_ξ después de normalizar y ∑_ξ ||f_ξ||₂²≤1. Restituir la frecuencia prevista en los e malos cuesta a lo sumo (1+2^c)/K por (8), usando E_s |f_ξ(s) f_ξ(s+e)|≤||f_ξ||₂² para cada e.

Para ξ∈L_A y e∈D la contribución prevista es

    (−1)^{(A e)(Q(e))} g_ξ(s) g_ξ(s+e),       g_ξ(s)=f_ξ(s) χ_ξ(Q(s)).

En efecto C_ξ e=A e, y la polarización de Q da el término χ_{A e}(s) que aparece en (7). La suma sobre e,s, con el indicador de D, es una forma de convolución. En Fourier es la suma de los cuadrados de los coeficientes de g_ξ ponderados por los coeficientes del núcleo de la sección 6. Para A≠0 es o(1)||f_ξ||₂² en módulo. Para A=0 es al menos −o(1)||f_ξ||₂² por (9). Además, en el caso ξ=0 se puede retener el término de frecuencia cero, que vale

    (|D|/n) (E_{i,s} f(i,s))² ≥ (|D|/n) δ².

Como |D|/n se mantiene separado de cero, basta fijar K suficientemente grande. Se obtiene una cota inferior positiva en (5), contradicción. □

## 9. Un cambio de etiquetas de las filas

Esto también excluye una familia de Θ(n) permutaciones de la forma

    P_i(y)=Q(y+u_i)+a_i

satisfaciendo (1), con |D_i|≥δn, si los pares (u_i,a_i) tienen energía aditiva Ω(n³) contando índices. Para verlo, a u fijo hay a lo sumo 1/δ índices. Si u_i=u_j=u, (1) dice que los conjuntos Q(D_i+u)+a_i son disjuntos, aplicando la traslación por a_i+a_j a la intersección prohibida. A a fijo se obtiene lo mismo con D_i+u_i. Por tanto se puede pasar a los pares distintos conservando energía de orden n³.

Balog–Szemerédi–Gowers y Freiman–Ruzsa en el cuerpo binario dan Ω(n) de los pares en un espacio afín de tamaño O(n). Sus dos proyecciones tienen Ω(n) valores, luego las fibras de ambas proyecciones en el espacio son de dimensión acotada. Tomamos un subespacio de su dirección, de codimensión acotada en ella, disjunto de ambos núcleos fuera de cero. Basta tomar un complemento de la suma de ambos núcleos. Alguna de sus clases contiene Ω(n) pares. Esa clase queda en la gráfica de una aplicación afín invertible a=L u+b en V, prolongando el isomorfismo entre los dos subespacios proyectados. La traslación por b y el cambio lineal L⁻¹ en la llegada sustituyen Q por L⁻¹Q sin alterar (3). Conservando un índice por u y añadiendo dominios vacíos en las demás filas se contradice (5).

Queda abierta la posibilidad de energía o(n³) incluso en este modelo. Tampoco se sabe pasar de las permutaciones arbitrarias de (1) a la forma especial de esta sección, ni deducir (1) en una tabla parcial con un conjugante de grado dos sin cambiar las permutaciones en las celdas vacías.

## Verificación

Ejecutar `python3 -B acciones_semirregulares.py` en esta carpeta. El [programa](acciones_semirregulares.py) toma dominios aleatorios con semilla 810 en dimensiones tres y cinco, y compara por recuento directo la suma de las intersecciones de (5) con los retornos de la sección 3. Comprueba también (7) en cada posición y (6) por separado para cada desplazamiento e, siempre con aritmética entera. Se conserva la [salida](acciones_semirregulares.out). Los cálculos finitos no demuestran la cota asintótica.
