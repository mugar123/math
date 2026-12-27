# B-237 · Qué permite concluir el flujo por las filas

El 27 de diciembre de 2026 UTC el orquestador incorpora (1)–(25) de la [prueba escrita](informe.md) con los dominios del [dictamen independiente de Codex](../../reviews/lectura_flujo/informe.md). La implicación desde (26) está justificada. La existencia de los conjuntos de (26) sigue abierta. Se mantienen los requisitos sobre $u,v,\theta,\epsilon$, las celdas y el conjunto recortado de §1.

En una banda fija $1/3<u<v<1/2$, sea $D$ el número de clases que tocan cada posición y $w$ la media de $(D-1)_+$. Se observa el proceso $X\to i\to Y$ de §1, que elige una etiqueta de fila en el sitio de partida y vuelve a elegir un sitio condicionado a esa etiqueta. Incluye la posibilidad de volver al mismo sitio. La masa de los sitios en el recorte es proporcional a $D^2$. De $w\to0$ se siguen dos restricciones.

1. En el recorte $H_T$ de §1.1, el flujo conjunto mínimo $\Pr(X\in U,Y\notin U)$ para conjuntos de masa entre $1/4$ y $3/4$ es $3/16+o(1)$. La probabilidad condicionada a estar dentro requiere dividir por la masa de $U$.
2. Al observar $Y$ se puede elegir una unión de hasta $B=n^{1-2v+o(1)}$ intervalos para predecir $X$. La ventaja media sobre la ley marginal tiende a cero aun escogiendo el mejor conjunto por llegada. Para $B=\lfloor n^{1-2v}\rfloor$ y ventanas de radio $\delta n^{2v}$ esto limita los aciertos a $4\delta+o(1)$ en $H_T$ y a $2\delta+o(1)$ en el conjunto completo de sitios múltiples. Una ganancia fija sobre estos topes bajo pérdida pequeña excluiría esa sucesión.

El [contraejemplo del lector, §5.2](../../reviews/lectura_flujo/informe.md) exige mantener la condición de tamaño de celda en el ejemplo de un centro. El ensayo siguiente tendría que agrupar retornos de distintos primos usando la hipótesis $w\to0$. El mero recuento de ventanas de cada primo cuesta demasiado. Una distribución de filas sin la aritmética original tampoco basta para predecir las llegadas.

La huella SHA-256 del informe es `903e6275f9dc87393df8b742907cd42f730ae9617ebae754f6c4229dc99a85ba`. El [control independiente](../../reviews/lectura_flujo/control.py) distingue el máximo tomado antes y después de observar la llegada, con los códigos 0 y 10 esperados en su repetición normal y optimizada. Los controles finitos no implican (26).
