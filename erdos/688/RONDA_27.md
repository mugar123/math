# Ronda 27 · Una separación demostrada en Lean

[Problema original](https://www.erdosproblems.com/688) · [Enunciado formal](GapResult.lean) · [Demostración](research/packets/brecha_lean/informe.md) · [Lectura independiente](research/statement_checks/lectura27b/contraste.md) · [Ronda anterior](RONDA_26.md) · [Cuaderno](Erdos688.ipynb)

**Para cualquier tamaño suficientemente grande hay un mismo corte en el que repartir los primos permite cubrir y elegir una sola clase por primo obliga a dejar muchos enteros sin cubrir.** Ahora la comparación cuantitativa está demostrada en Lean. Las dos preguntas de Erdős siguen abiertas. La cota superior general de primer orden continúa siendo $1/e=0{,}36787944\ldots$.

## 1. Qué se compara

Fijados $n$ y $c$, se usan todos los primos $n^c<p\le n$. El extremo inferior es estricto. En el problema original se elige una clase módulo cada primo. En la relajación se distribuye una unidad de peso por primo entre sus clases y se pide una carga total de al menos uno en cada entero de $[1,n]$.

Los supremos de los exponentes positivos que permiten la cobertura son $\varepsilon_n$ y $\varepsilon_n^*$, respectivamente, con el convenio cero si no hay ninguno. Para una elección de clases $a$ denoto por $h(n,c,a)$ el número de enteros sin cubrir.

[GapRange](GapRange.lean) demuestra que $\varepsilon_n^*\to 1/e$. [GapProof](GapProof.lean) demuestra para cada $\rho>3/e-1=0{,}10363832\ldots$ fijo que, desde cierto $n$ que puede depender de $\rho$,

$$
 \varepsilon_n^*-\varepsilon_n>n^{-\rho},
 \qquad
 \forall c\ge \varepsilon_n^*-n^{-\rho}\quad\forall a,\qquad
 h(n,c,a)>n^{1-\rho}.
$$

En particular, en $c=\varepsilon_n^*-n^{-0{,}10364}$ hay cobertura fraccionaria y se dejan más de $n^{0{,}89636}$ huecos en toda elección entera. [GapResult](GapResult.lean) conserva la elección de $a$ después de especificar el corte y permite que cambien las posiciones de los huecos al cambiar $a$. La afirmación es eventual. El programa de Lean no calcula un primer tamaño a partir del cual valga.

La fracción de posiciones sin cubrir que garantiza el ejemplo es $n^{-0{,}10364}$, que tiende a cero. [La prueba escrita de la ronda 26](research/packets/brecha_entera/alcance.md) da una separación de los exponentes mayor que $0{,}09520\,n^{-(3/e-1)/2}/\sqrt{\log n}$ para tamaños suficientemente grandes. Esta última estimación es asintóticamente más fuerte y también tiende a cero. Ninguna permite deducir que la diferencia real tienda a cero ni que tenga un límite positivo.

## 2. La idea de la prueba

1. **Poner precio a cada entero.** En el propio corte fraccionario se ha perdido un primo de frontera si el supremo es positivo. Con el extremo inferior estricto ya no hay cobertura fraccionaria. [B-233](research/packets/dual_lean/informe.md) produce pesos no negativos que suman uno en el intervalo. La suma, sobre los primos disponibles, del mayor peso de una clase por primo es menor que uno. El mismo certificado vale para todas las elecciones enteras.
2. **Forzar intersecciones donde cuentan los pesos.** [B-235](research/packets/media_traslados/informe.md) traslada todas las clases a la vez. El promedio sobre un tramo corto de traslaciones fuerza muchos pares en la medida dada por los pesos. Para cada par de primos se cuenta una progresión aritmética. Los pesos permanecen en sus posiciones.
3. **Convertir pares en pérdida.** En la banda elegida, tres primos distintos pueden coincidir en un solo sitio como máximo. [B-234](research/packets/momento_ponderado/informe.md) emplea este límite para impedir que todos los pares se acumulen con una pérdida demasiado pequeña. Como la carga ponderada total es menor que uno, el exceso obliga a dejar masa sin cubrir. Hay una cota sobre el peso de cada sitio. Al deshacer la traslación se descuenta el tramo perdido en el extremo.
4. **Volver al corte que interesa.** [B-236](research/packets/brecha_lean/informe.md) acota cuántos huecos podrían llenar los primos que se incorporan al bajar el corte. Se aplica a la restricción de cada nueva elección al conjunto antiguo. Un exponente intermedio asegura la desigualdad estricta de los supremos aunque no se alcancen.

Las revisiones independientes [del dual](research/statement_checks/lectura27/contraste.md), [del momento](research/reviews/lectura_momento/informe.md), [de la traslación](research/reviews/lectura_giro/informe.md) y [de la separación](research/statement_checks/lectura27b/contraste.md) identifican las hipótesis de cada paso.

## 3. Umbrales de las pruebas escritas

En este apartado $L=\log n$ es el logaritmo natural. Escribamos $F=\varepsilon_n^*$, $E=\varepsilon_n$, $\delta=3/e-1$, $P=n^F$ y $R=n/P^3$.

Para **todo $L\ge1000$**, [B-240](research/packets/efectivo/alcance.md) y su [revisión independiente](research/reviews/lectura_efectivo/informe.md) demuestran

$$
 F-E>0{,}0007 n^{-\delta},\qquad
 \forall c\ge F-0{,}0005 n^{-\delta}\quad\forall a,\qquad
 h(n,c,a)>0{,}0005 n^{1-\delta}.
$$

En particular, $L\ge4\,600\,000$ es suficiente para el ejemplo de Lean con $\rho=0{,}10364$. Son tamaños enormes. El objetivo del umbral es precisar las dependencias de la prueba.

**Por qué funcionan dos franjas.** El primer grupo de primos abarca $(P,1{,}21P]$. El segundo va de $n^{0{,}37}$ a $n^{0{,}44}$. Consideramos una posición escogida al azar con los pesos del certificado y una traslación uniforme e independiente, la misma para todas las clases. Sean $x,y$ los números de impactos de cada grupo y $Y$ el promedio de $(x+y-1)_+$. Al cruzarse los dos grupos el exceso en ese sitio paga cada uno de los impactos del segundo. Se deduce
$$
 (\mathbb E xy)^3\le\mathbb E(x^3)\,\big(\mathbb E[y(y-1)]+Y\big)\,Y.
$$
Esta desigualdad conserva el ahorro que se perdería al contar todas las coincidencias dentro del primer grupo. Para volver al tamaño del conjunto de huecos se acota el peso de cualquier sitio por $3{,}05/n$. Una criba elemental controla cuántos primos se añaden al bajar el corte. Las secciones 131 y 132 del [cuaderno](Erdos688.ipynb) permiten examinar el cruce y los márgenes de las constantes.

**Una mejora con un umbral explícito.** [B-241](research/packets/curvatura/alcance.md) y su [revisión independiente](research/reviews/lectura_curvatura/informe.md) cuentan cuántas ternas ordenadas de primos del primer grupo pueden coincidir en posiciones de grado a lo sumo dos veces la raíz del tamaño del grupo. Cada pareja determina una progresión. El argumento representa la progresión como un punto del plano y la coincidencia con un tercer primo mediante una recta en una reducción modular. En ciertas curvas hay que apartar rectas que podrían hacer fallar la estimación del determinante. El numerador de la curvatura controla cuántas rectas de ese tipo pasan por cada punto. El §3 trata por separado las rectas reales, los puntos singulares y los de curvatura nula.

Con $\sigma=n^{-\delta/2}/\sqrt{L}$, para **todo $L\ge1000$** se obtiene

$$
 F-E>0{,}000028\sigma,\qquad
 \forall c\ge F-0{,}000020\sigma\quad\forall a,\qquad
 h(n,c,a)>0{,}000020 n\sigma.
$$

En particular, en $F-n^{-0{,}067}$ se cubre fraccionariamente y cualquier elección entera deja **más de $n^{0{,}933}$ sitios sin cubrir**. Se da el umbral para este enunciado por escrito. La constante asintótica de B-228 para la separación sigue siendo la más alta de las demostradas en el proyecto.

## 4. Dos restricciones sobre la concentración

Para mejorar $1/e$ se necesita todavía impedir, entre otras posibilidades, que las clases de muchos primos se crucen en una fracción minúscula del intervalo. Dos resultados escritos delimitan este escenario.

* **Cómo se distribuyen los saltos.** Las dos revisiones pendientes de la ronda 26 quedan resueltas en [B-227](research/packets/energia_espectral/alcance.md) y [B-231](research/packets/marca_alta/alcance.md). [B-237](research/packets/flujo_real/alcance.md) permite que, después de ver un sitio de llegada, se elija dónde buscar el de partida. En una banda de exponentes $1/3<u<v<1/2$ con exceso $o(n)$, incluso la mejor unión de $n^{1-2v+o(1)}$ intervalos tendría una ventaja media que tiende a cero respecto a la distribución sin mirar la llegada. Se especifica el muestreo en el §1 del informe. Aún hay que probar una ventaja positiva con ese presupuesto.
* **Cuántas parejas distintas harían falta.** En una franja $(n^u,bn^u]$ con $1/e\le u\le0{,}37$, si el exceso total fuera a lo sumo $n^{1-(3u-1)/2+o(1)}$, [B-239](research/packets/listas_dobles/alcance.md) exigiría $n^{4u-o(1)}$ parejas distintas de productos de primos con condiciones aritméticas simultáneas. La conclusión vale tras trasladar y seleccionar las listas del teorema, con el recorte de B-218 y el teorema 3 de Rudnev. Los [ejemplos del revisor](research/reviews/lectura_dobles/informe.md) muestran por qué hay que seleccionar. Falta demostrar que no caben tantas parejas.

La primera restricción estudia un exceso $o(n)$ sin tasa. La segunda exige una escala de potencia concreta. Para el objetivo $0{,}36$ bastaría que los aciertos desperdiciados superaran uniformemente $(\log(25/9)-1)n$ con margen proporcional a $n$. El recuento de parejas por sí solo no da ese margen.

## 5. Qué se comprobó

* En Lean 4.36.0 y Mathlib se añadieron 30 módulos con 101 teoremas públicos. [Auditoría de las fuentes](AUDITORIA.md) de 2.173 teoremas en 436 módulos y [reproducción con leanchecker](research/lean/436-serial.log) con 887 comprobaciones suplementarias de axiomas. El resultado matemático nuevo que ratifican estas comprobaciones es el del §1.
* Para comparar las declaraciones con el problema se prepararon dos colecciones de definiciones y firmas. Las [lecturas de los tipos del dual](research/statement_checks/lectura27/lectura.md) y [de la separación](research/statement_checks/lectura27b/lectura.md) precedieron al contraste con las demostraciones. La [guía de formalización](LEANMARATHON.md) contiene el orden de las dependencias.
* Se ejecutaron 156 programas de [controles de autor](research/comprobar.py) y 68 [controles de revisor](scripts/test_reviews.py), con los casos adversarios registrados. Los programas verifican aritmética, ejemplos y errores concretos. Los argumentos generales escritos necesitan su propia lectura matemática.
* El [cuaderno](Erdos688.ipynb) contiene 133 celdas de código ejecutadas. Las secciones 125–133 reproducen un certificado de 16 sitios, las traslaciones, las desigualdades de momentos, las escalas asintóticas y algunos pasos de la prueba efectiva. Para repetir todo el proyecto se puede ejecutar `bash verificar.sh` según los [pasos de instalación](README.md). La reproducción del núcleo se ejecuta por separado con `bash research/lean/compuerta.sh --serial`.

**Trabajo en curso al cerrar esta entrega.** El intento de B-238 sobre clases de primos por encima de $\sqrt n$ no aporta todavía un dictamen. Las formalizaciones B-242 y siguientes se integrarán y auditarán en la próxima ronda. Los resultados de esta entrega no dependen de esos trabajos.
