# Alcance y comprobaciones de la propuesta

[Resumen](README.md) · [Deducción de la implicación](d/informe.md) · [Controles de diseño](contraste.md)

**Sesión de diseño de 30 minutos, 28 de diciembre de 2026, 17:13:12 a 17:43:12 UTC.** Base local `5f3266125780619ccc576f71b555bcb7963fa201`, [versión pública anterior](https://github.com/mugar123/math/tree/3372870cd56bb0303523bb3ec3f4dbc81505f57e/erdos/688), estado 179, prioridades 16, catálogo 382. Hemos revisado el plan. El ensayo queda pendiente de aprobación. No se asignó una nueva tarea de demostración ni se cambió el estado de ningún resultado.

## Lecturas entre pares

Las cuatro aportaciones son de agentes de Codex con fuentes compartidas y revisión por un participante distinto del autor. Son lecturas internas de los argumentos, sin arbitraje externo.

| Autor | Aportación y revisión | Voto |
|---|---|---|
| A | [Dos proyecciones](a/informe.md). B contrastó los márgenes de los términos repetidos. A simplificó el enlace de B mediante el resto chino. | D con el ensayo de C |
| B | [Empaquetamiento de clases altas](b/informe.md). A revisó la comparación con el grado de las clases bajas. | D con el ensayo de C |
| C | [Árbol con parada](c/informe.md). D reconstruyó el recorte de B-253 y la contribución de los bordes. | D con el ensayo de C |
| D | [Potencial exponencial](d/informe.md). C revisó las tres secciones, incluida la normalización. A y B cotejaron las constantes y la aplicación de la gran criba. | D con el ensayo de C |

A, B y C cotejaron la síntesis `e53e23b1df27466984d2255b46c6abb9929c7af6a9c468960b21b73abbbca09d` y los ejemplos `0a600ecfd305388e215c1b6f75e06b1d4ea451194bc1c45e810f4b09049ea546`. Después se precisó la restricción de intervalos de B y se hizo explícita la notación en los ejemplos. Se añadió el paso cuantitativo de la pérdida al exponente, contrastado por C. Las [huellas finales](archivos.sha256) identifican las versiones publicadas.

## Qué se comprobó

* Se reprodujo el [inventario anterior](../estrategia-2026-12-28/historial.md) en la revisión local original `3942057e286418fa33e8a103fe26bdd4561d9850`, catálogo 368, con 1.616 huellas coincidentes. Corresponde a las 33 rondas anteriores a las siete sesiones. El inventario depende de la versión. No sirve como verificador del catálogo 382.
* Se revisaron las siete conclusiones, sus antecedentes relevantes y los relevos. Se repitieron los 43 programas distribuidos entre B-379 y B-385 con y sin optimización y con ejemplos alterados. Las salidas coincidieron con los registros de cada sesión. El recuento no equivale a verificar formalmente los argumentos escritos.
* [El control de esta propuesta](comprobar.py) usa fracciones y cotas de Taylor para las constantes, el signo de las dos mitades y las cuentas de los dos ejemplos artificiales. Se ejecutó también con `-O`. La opción `--self-test` cambia la hipótesis de 0,75 a 0,80 y debe rechazar la deducción numérica de 0,92 con las constantes usadas. [Salida ordinaria](control.log).
* El control no prueba la desigualdad sobre clases de primos. No se han añadido resultados a Lean. La reducción nueva es una comprobación matemática escrita de una condición suficiente. El trabajo pendiente es aritmético.

## Reproducción desde la raíz del proyecto 688

~~~sh
set -eu
f=docs/propuesta-dos-franjas
sha256sum --quiet -c "$f/archivos.sha256"
python3 -B "$f/comprobar.py"
python3 -B -O "$f/comprobar.py" | cmp - "$f/control.log"
for i in contactos_consecutivos visitas_aritmeticas compatibilidad_listas paso_exacto simultaneidad_r ciclos_centros masa_marcas
do
  d="research/packets/$i"
  if test -f "$d/archivos.sha256"
  then
    sha256sum --quiet -c "$d/archivos.sha256"
  fi
  python3 -B "$d/comprobar.py" | cmp - "$d/controles.log"
done
python3 tools/check_public.py --full
~~~
