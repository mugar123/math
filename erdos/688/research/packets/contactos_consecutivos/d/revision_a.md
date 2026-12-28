# D revisa A · Dictamen sobre el recuento y la transferencia

**B-379, 28 de diciembre de 2026. Favorable al alcance condicional.** Leí la [nota de A](../a/informe.md) completa y su [control finito](../a/control.py). Revisé ambas demostraciones de (4) y la diferencia entre estimar un bloque a longitud fija y cambiar la longitud. Ninguna de las cuentas demuestra (8). No he verificado de nuevo el resto del trabajo histórico citado.

| Archivo de A | SHA-256 revisado |
|---|---|
| informe.md | 133db4ab362ccd107da9610a78f22b3aaba87895a584c0ca48e2b1673f5dc0e2 |
| control.py | 342b299c4a140de655202fb38d36fdffbd9fed535169b38812dd3917ed83d961 |

Las doce [huellas de fuentes](../a/fuentes.sha256) coinciden con la copia de trabajo en la revisión local 0d26ba1b93d78bc366e59849f1e552ef3e2fff73. En particular, el ensayo revisado conserva las tres franjas iniciales.

## 1. Extremos y bordes, (1) a (3)

En un tramo, $p|Q_1|/L\ll n^{-.001}$ y $p/L=o(1)$. Así $h\le(d+o(1))/3<1/401$ al ser $d=\log(493/490)<3/490$. El factor negativo tiene módulo a lo sumo $1/400$. La cota del número de enlaces por $n/(pr)$ es exacta por arriba aunque falte la última salida, pues $\max(0,\lceil z\rceil-1)\le z$ para $z\ge0$. Es lícito comparar el número de enlaces admitidos distintos de los de dos marcas con $M_B-C_B$. Cada uno suma entre $-\rho$ y $\rho^2$ en la cuenta con signo. Al restar del máximo teórico se obtienen las constantes distintas $1-\rho^2$ y $1+\rho$. Tomar ínfimos de los déficits conserva las dos desigualdades. No se presupone que los óptimos coincidan.

Cada visita no marcada pierde al menos $1-\rho^2$ frente a la unidad de su salida, incluso al final de cadena. La diferencia entre visitas y masa teórica introduce un error de a lo sumo $e_B$. En sentido inverso, al quitar la cola y la última salida de cada pareja se pueden perder $\ell s_Ps_B+2e_B$ unidades. Cada visita sin marca en un tramo malo permite eliminar hasta cuatro visitas, con dos extremos por visita. En un tramo bueno la visita sin marca afecta a lo sumo a dos productos, con pérdida individual $\le1+\rho$. Las cargas de las dos clases de tramo provienen de visitas disjuntas, lo que justifica el factor ocho en (2). Para la cota superior se puede evaluar en el minimizador de $F_B$. Para la inferior se minimiza en ambos lados. La separación por $r$ es exacta porque ni $H$ ni las funciones centradas dependen del resto de los residuos de $B$. Separar también por $p$ invalidaría este paso.

## 2. Pérdidas y escala, (4) a (9)

Rehice (4) con el cuadrado en los sitios de grado total al menos dos. En esos sitios la suma de grados está acotada por dos veces la pérdida. Los cruces de etiquetas diferentes están íntegros allí. Al expandir el cuadrado con pesos $1,-\lambda$, la suma de masas con signo vale cero y quitar la diagonal del término principal solo lo reduce. Resulta (6), con error $m^2$ y coeficiente $2\max(1,\lambda^2)$. En la región $D_1\le K$ se paga además $2\lambda K W$ porque al estar presente una etiqueta de $Q_1$ se tiene $D_S\le D-1$. Si ninguna está presente el término cruzado es nulo.

La otra rama usa $4D_PD_B\le G^2+3G$ cuando $G\ge1$ y producto nulo cuando $G=0$. El paso de $G^2$ al cuadrado de (5) cuesta $2\lambda(K-1)W$ en la región sin marca. Junto al $2\lambda W$ de (5) da $3+2\lambda K$. Es la rama comprobada en [la prueba focal](lean.md). Tomar el mínimo de ambas constantes es legítimo. (7) usa una sola extensión de las clases para acotar un déficit ya optimizado.

La cota $m^2\ll n^{.998}$ es suficientemente pequeña a escala $n/\log n$. No se puede decir lo mismo de un error $O(W_0)$ bajo la sola hipótesis $W_0=o(n)$. En (9), sobre una subsucesión con cociente acotado, el propio $W$ es $O(n/\log n)$, así que se cumplen las hipótesis de (8). Aplicar (7) y dividir por $n/\log n$ da la constante indicada, incluida la división por dos. Si el límite inferior es infinito, la conclusión ya se cumple. La extracción de un umbral de pérdida uniforme para cada fracción estrictamente menor de $\theta$ es válida por contradicción secuencial.

## 3. Ampliación a longitud fija y control, (10) a (13)

Cada déficit por primo es no negativo y contribuye en un intervalo de exponentes de longitud a lo sumo $\log2/\log n$. Así se obtiene (10) sin intercambiar máximo e integral. Si el límite superior alcanzase $1/e$, las coberturas casi extremas darían la misma sucesión de longitudes para todo $K$. Fatou da un límite inferior nulo casi por doquier para cada entero $K$. La intersección sigue teniendo medida plena. La extracción alternativa mediante $K,j,k,N$ es numerable y los conjuntos son medibles. Al integrar la masa del bloque bajo (11), el factor $\log 2$ se cancela. Para (12) el grupo $Y$ tiene masa límite $\log(.498/.497)$, se aplica (7) una vez y se compara con la capacidad para un corte fijo estrictamente entre $\exp(-1-\eta)$ y $1/e$.

El ejemplo de déficits artificiales del §6 solo restringe argumentos a longitud fija. La [transferencia de D](informe.md) usa un dato adicional, la posibilidad de trasladar las clases reales a intervalos más cortos. No hay incompatibilidad. La cota (13) carga cada visita marcada con $D_P\le h$ a los cruces $Q_1,B$. El factor $h/(K+1)$ y el error $O(n^{.992})$ son válidos. En particular $d/(3a)<1$, pero siguen pendientes los sitios con $D_P$ mayor.

## 4. Reproducción y decisión

En una copia independiente, con y sin la optimización de Python, obtuve salida idéntica en los 15 000 controles puntuales y los cuatro casos de residuos. El control alterado que omite los productos negativos devolvió el código 10 y el mensaje previsto en ambos modos. El ejemplo de tamaño 540 también distingue el máximo común de la relajación por fila. Estas comprobaciones detectan errores en los pasos finitos. La justificación de la parte asintótica es la prueba escrita.

Acepto el enlace condicional, incluidos los dos métodos de ampliación de A a igual longitud, con sus respectivas hipótesis. Recomiendo conservar (3) como pregunta aritmética. No veo una ganancia demostrada al añadir la segunda visita.
