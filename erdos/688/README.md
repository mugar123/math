# Erdős 688 · Coberturas por clases de primos

**Investigación en curso.** Las dos partes del [problema 688](https://www.erdosproblems.com/688) siguen abiertas. La cota general demostrada en este trabajo es $\limsup \varepsilon_n\le 1/e$. La reducción a $0{,}36$ es condicional.

Para $n\ge2$ y $c>0$ se elige una clase módulo cada primo $n^c<p\le n$. El número $\varepsilon_n$ es el supremo de los $c$ que permiten cubrir todos los enteros de $[1,n]$, o cero si no hay ninguno. Se pregunta por el orden de magnitud de $\varepsilon_n$ y por si tiende a cero.

## Qué leer primero

1. [La reducción a una séptima parte](research/packets/umbral_filas/informe.md) cuenta cada visita posterior a la primera y completa aleatoriamente algunos primos en un intervalo auxiliar. Si para $N=2^j$ toda elección de una clase por primo $N^2<q\le N^3$ ocupa al menos $(1/7-o(1))N^3$ puntos de $[1,N^3]$, entonces $\limsup\varepsilon_n\le0.35999$. Falta probar la hipótesis. [Alcance de la revisión](research/packets/umbral_filas/alcance.md).
2. [Cruces en dos tramos](research/packets/reciprocidad_cruces/informe.md) estudia qué tendría que ocurrir en dos partes separadas del intervalo si la pérdida de cobertura tendiese a cero. [Alcance](research/packets/reciprocidad_cruces/alcance.md).
3. [Cuotas simultáneas](research/packets/traslado_unico/informe.md) permite seleccionar subconjuntos de los sitios después del reparto. [Alcance](research/packets/traslado_unico/alcance.md).

## Comprobaciones

Desde este directorio, con Python 3.11 o posterior y su biblioteca estándar, ejecutar

~~~sh
for caso in umbral_filas reciprocidad_cruces traslado_unico
do
  python3 "research/packets/$caso/verificar.py" || exit 1
  codigo=0
  python3 -O "research/packets/$caso/verificar.py" --self-test || codigo=$?
  test "$codigo" -eq 10 || exit 1
done
~~~

El control ordinario imprime `CONTROL_OK`. El adversario debe detectar las modificaciones introducidas, imprimir `VIOLATION:` y devolver el código 10. Los programas prueban cálculos concretos. Los cuantificadores y los límites requieren la demostración escrita.

## Procedencia

Nicolás Muñoz García inició y dirigió el proyecto. Codex coordinó la investigación, redactó las demostraciones y desarrolló las comprobaciones. Agentes distintos revisaron los argumentos que se indican como revisados. Es una revisión interna por IA. Estas tres pruebas escritas aún no tienen formalización en Lean.

Esta primera entrega contiene los tres informes, sus controles y los resúmenes de revisión. Las referencias de Git de los informes corresponden al historial de trabajo original. Las dependencias y los dictámenes completos se incorporarán con el resto del proyecto.
