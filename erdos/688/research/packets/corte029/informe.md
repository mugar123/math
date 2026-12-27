# B-154 · Una condición cuantitativa para el corte 9/25

Orquestador de Codex, 26 de diciembre de 2026. La [formalización](../../../CrossCut.lean) tiene dos afirmaciones incondicionales sobre las incidencias y una **reducción condicional** para el exponente. La abundancia de cruces de grado bajo es un problema pendiente.

## Qué habría que demostrar

Para cada entero $n$ y cada elección de una clase por primo permitido fijemos dos conjuntos disjuntos $A,B$ de primos de $(n^{9/25},n]$. Pueden elegirse a la vista de las clases. Sean $j(x)=D_A(x)$ y $k(x)=D_B(x)$ sus multiplicidades. Definimos
$$
 J_{\le4}(A,B)=\sum_{x=1}^n j(x)k(x)\,1_{j(x)+k(x)\le4}.
$$
Una pareja que se cruza en varios puntos se cuenta en cada uno. En un punto de grado dos más dos se cuentan cuatro cruces. Las clases ajenas a $A\cup B$ no afectan al corte de grado.

Basta demostrar que para **todo** $n$ suficientemente grande y **toda** asignación que cubra $[1,n]$ hay dos conjuntos como los anteriores con
$$
 1000 J_{\le4}(A,B)\ge29n. \tag{1}
$$
También basta demostrarlo para los dos conjuntos concretos de primos
$$
 A=(n^{9/25},n^{42/100}],\qquad B=(n^{42/100},n^{57/100}].
$$
El extremo común pertenece solo a la primera franja. Un primo en el extremo inferior global queda fuera. El objetivo está formalizado en los tipos de `limsup_of_low` y `limsup_of_split`.

## Cálculo y controles

* Por [B-150](../masafila/informe.md), el cociente entre el producto y la pérdida puntual, a grado entre dos y cuatro, está acotado por $4/3$. Se alcanza en $(j,k)=(2,2)$. Para grado cero o uno el producto es cero. En los grados mayores que cuatro se descarta la contribución a $J_{\le4}$ y se retiene la pérdida. La disjunción permite sumar los grados. El lema `lost_le_total` usa monotonía y la lista de primos sin repeticiones.
* Si $h$ es el número de huecos para **toda** la asignación y $C$ la suma de las longitudes máximas de sus clases, [Rows](../../../Rows.lean) da
$$
 3 J_{\le4}+4n\le4(C+h).
$$
Según [ColorTight](../../../ColorTight.lean), para $n$ suficientemente grande $10^9 C\le1021651248 n$. Luego si hay cobertura,
$$
 3000000000 J_{\le4}\le86604992 n.
$$
Esta cota superior vale para todos los $A,B$ permitidos, independientemente de (1). Por otro lado, (1) implica, para toda asignación que la cumpla,
$$
 10^9h\ge98752 n.
$$
El margen proviene de $3\cdot29/4000-21651248/10^9=98752/10^9$. En particular es incompatible con una cobertura para $n$ grande y positivo.
* Para $n>1$, [CutBridge](../../../CutBridge.lean) prueba que existe cobertura al corte si y solo si $\varepsilon_n>9/25$. Así (1), con sus cuantificadores, da primero $\varepsilon_n\le9/25$ finalmente y después la misma cota para el límite superior. No se necesita una hipótesis separada sobre los demás solapamientos.

Para las dos franjas indicadas, el teorema chino del resto y Mertens dan, por escrito,
$$
 \sum_x j(x)k(x)=n\left(\log(42/36)\log(57/42)+o(1)\right).
$$
Por pareja de primos distintos se cuenta $n/(pq)+O(1)$. Hay como máximo $n^{0{,}99}$ parejas. El coeficiente es aproximadamente $0{,}04707479$. Por ello (1) pide cerca del $61{,}6041\%$ del total en grado bajo. Estos decimales orientan el siguiente ensayo. La prueba formal no los usa. Un total grande por sí solo permite que la mayor parte del producto recaiga en puntos de grado alto.

Como contraste finito, para $n=17$, $A=\{3,5\}$, $B=\{7,11\}$ y todas las clases iguales a uno, las cuatro parejas solo se cruzan en el punto uno y se alcanza la igualdad puntual. Son primos admitidos para el enunciado general. Se trata de un ensayo de multiplicidad con conjuntos libres. Contar ese punto una sola vez cambiaría la magnitud estudiada.

## Relevo

Base científica `48401ebcf06e8cab9f335d4b65344eefbe3edb60`, estado 3, prioridad 2, catálogo 7. Copia de trabajo `102c0bd8ffc95567ca5a5ad6f5dc70b242829566`. Mientras se comprobaba, la rama principal avanzó a `6cb51f57cb2bacf08232d0f2966d36659b35b5f0`. Las fuentes de las demostraciones utilizadas se conservaron. La compilación focalizada desde la rama principal con Lean 4.36.0 y `lake env lean -DwarningAsError=true` sobre el fichero aislado terminó con código 0. Los 11 controles de axiomas solo enumeran extensionalidad proposicional, elección y cocientes. Huella SHA-256 de la fuente:

`1bcd7d04a2e4d292d77e107b96957eaa6f9a8740fd728f4f282f12ae442ecbd0`.

Quedan separados el contraste independiente del enunciado y la comprobación completa en integración. La siguiente pregunta matemática es si la cota superior para $J_{\le4}$ que impone una cobertura obliga a demasiados cruces de grado al menos cinco para ser compatible con las mismas clases en todas las filas.
