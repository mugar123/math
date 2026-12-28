"""Reproduce los controles independientes nuevos, incluidos sus casos adversarios."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
# El control de fibraslibres ya ejecuta internamente sus tres falsaciones.
CASES = (
    ("lectura_forzadas349/control.py", "CONTROL_OK", True),
    ("lectura_variacion348/control.py", "CONTROL_OK", True),
    ("lectura_activos347/control.py", "CONTROL_OK", True),
    ("lectura_ternas344/control.py", "CONTROL_OK", True),
    ("lectura_previas346/control.py", "CONTROL_OK", True),
    ("lectura_filas342/control.py", "CONTROL_OK", True),
    ("lectura_menus343/control.py", "CONTROL_OK", True),
    ("lectura_muestra345/control.py", "CONTROL_OK", True),
    ("lectura_cubo341/control.py", "CONTROL_OK", True),
    ("lectura_ciclos340/control.py", "CONTROL_OK", True),
    ("lectura_criba339/control.py", "CONTROL_OK", True),
    ("lectura_periodos338/control.py", "CONTROL_OK", True),
    ("lectura_rigidez337/control.py", "CONTROL_OK", True),
    ("lectura_septima/control.py", "CONTROL_OK", True),
    ("lectura_rectas333/control.py", "CONTROL_OK", True),
    ("lectura_traslado334/control.py", "CONTROL_OK", True),
    ("lectura_dos_tramos/control.py", "CONTROL_OK", True),
    ("lectura_filas323/control.py", "CONTROL_OK", True),
    ("lectura_descuento324/control.py", "CONTROL_OK", True),
    ("lectura_once326/control.py", "CONTROL_OK", True),
    ("lectura_local325/control.py", "CONTROL_OK", True),
    ("lectura_tablas322/control.py", "CONTROL_OK", True),
    ("lectura_trece320/control.py", "CONTROL_OK", True),
    ("lectura_siete319/control.py", "CONTROL_OK", True),
    ("lectura_arbol317/control.py", "CONTROL_OK", True),
    ("lectura_final315/control.py", "CONTROL_OK", True),
    ("lectura_puente316/control.py", "CONTROL_OK", True),
    ("lectura_precios311/control.py", "CONTROL_OK", True),
    ("lectura_cuatro314/control.py", "CONTROL_OK", True),
    ("lectura_grande312/control.py", "CONTROL_OK", True),
    ("lectura_tramos313/control.py", "CONTROL_OK", True),
    ("lectura_once308/control.py", "CONTROL_OK", True),
    ("lectura_mascara310/control.py", "CONTROL_OK", True),
    ("lectura_siete306/control.py", "CONTROL_OK", True),
    ("lectura_ramas309/control.py", "CONTROL_OK", True),
    ("lectura_tabla307/control.py", "CONTROL_OK", True),
    ("lectura_arcos/control.py", "CONTROL_OK", True),
    ("lectura_umbrales/control.py", "CONTROL_OK", True),
    ("lectura_mezcla/control.py", "CONTROL_OK", True),
    ("lectura_movimiento/control.py", "CONTROL_OK", True),
    ("lectura_paso/control.py", "CONTROL_OK", True),
    ("lectura_matriz/control.py", "CONTROL_OK", True),
    ("lectura_maximo/control.py", "CONTROL_OK", True),
    ("lectura_entropia/control.py", "CONTROL_OK", True),
    ("lectura_consultas/control.py", "CONTROL_OK", True),
    ("lectura_grado/control.py", "CONTROL_OK", True),
    ("lectura_opciones/control.py", "CONTROL_OK", True),
    ("lectura_cotangente/control.py", "CONTROL_OK", True),
    ("lectura_ofertas/control.py", "CONTROL_OK", True),
    ("lectura_analitica/control.py", "CONTROL_OK", True),
    ("lectura_cuadrado/control.py", "CONTROL_OK", True),
    ("lectura_suave/control.py", "CONTROL_OK", True),
    ("lectura_denominadores/control.py", "CONTROL_OK", True),
    ("lectura_signos/control.py", "CONTROL_OK", True),
    ("lectura_ondas/control.py", "CONTROL_OK", True),
    ("lectura_ventanas/control.py", "CONTROL_OK", True),
    ("lectura_energia_breve/control.py", "CONTROL_OK", True),
    ("lectura_multiplicador/control.py", "CONTROL_OK", True),
    ("lectura_proceso/control.py", "CONTROL_OK", True),
    ("lectura_operador/control.py", "CONTROL_OK", True),
    ("lectura_segmentos/control.py", "CONTROL_OK", True),
    ("lectura_cuatro/control.py", "CONTROL_OK", True),
    ("lectura_vecinos/control.py", "CONTROL_OK", True),
    ("lectura_giros/control.py", "CONTROL_OK", True),
    ("lectura_farey/control.py", "CONTROL_OK", True),
    ("lectura_superior/control.py", "CONTROL_OK", True),
    ("lectura_copias/control.py", "CONTROL_OK", True),
    ("lectura_descenso/control.py", "CONTROL_OK", True),
    ("lectura_localizacion/control.py", "CONTROL_OK", True),
    ("lectura_movil/control.py", "CONTROL_OK", True),
    ("lectura_masa_criba/control.py", "CONTROL_OK", True),
    ("lectura_criba/control.py", "CONTROL_OK", True),
    ("opus_paso/control.py", "CONTROL_OK", True),
    ("lectura_salto/control.py", "CONTROL_OK", True),
    ("opus_abel/control.py", "CONTROL_OK", True),
    ("opus_mertens/control.py", "CONTROL_OK", True),
    ("lectura_curvatura/control.py", "CONTROL_OK", True),
    ("lectura_dobles/control.py", "CONTROL_OK", True),
    ("lectura_flujo/control.py", "CONTROL_OK", True),
    ("lectura_efectivo/control.py", "CONTROL_OK", True),
    ("lectura_giro/control.py", "CONTROL_OK", True),
    ("lectura_momento/control.py", "CONTROL_OK", True),
    ("lectura_marcas/control.py", "CONTROL_OK", True),
    ("lectura_grupos/control.py", "CONTROL_OK", True),
    ("lectura_exponentes/control.py", "CONTROL_OK", True),
    ("lectura_brecha_parejas/control.py", "CONTROL_OK", True),
    ("lectura_defecto/control.py", "CONTROL_OK", True),
    ("lectura_incidencias/control.py", "CONTROL_OK", True),
    ("listas_globales/contraste.py", "CONTROL_OK", True),
    ("lectura_pares/control.py", "CONTROL_OK", True),
    ("todas_bandas/control.py", "CONTROL_OK", True),
    ("lectura_global/control.py", "CONTROL_OK", True),
    ("lectura_centro/control.py", "CONTROL_OK", True),
    ("frontera_mensaje/control.py", "CONTROL_OK", True),
    ("anclaje_bloques/control.py", "CONTROL_OK", True),
    ("cola_exacta/control.py", "CONTROL_OK", True),
    ("capacidad_fina/contraste.py", "CONTROL_OK", True),
    ("coste_mensaje/control.py", "CONTROL_OK", True),
    ("prueba_extremo/control.py", "CONTROL_OK", True),
    ("equilibrio/control.py", "CONTROL_OK", True),
    ("ecos_traslados/control.py", "CONTROL_OK", True),
    ("una_opcion/control.py", "CONTROL_OK", True),
    ("precision_alta/contraste.py", "CONTROL_OK", True),
    ("frontera_entera/control.py", "CONTROL_OK", True),
    ("topes_geometricos/control.py", "CONTROL_OK", True),
    ("entera_cuarta/control.py", "CONTROL_OK", True),
    ("precios_comunes/control.py", "CONTROL_OK", True),
    ("borde_sufijos/control.py", "CONTROL_OK", True),
    ("todos_residuos/control.py", "CONTROL_OK", True),
    ("tardios/control.py", "CONTROL_OK", True),
    ("choque/control.py", "CONTROL_OK", True),
    ("criticas/control.py", "CONTROL_OK", True),
    ("puntuacion/control.py", "CONTROL_OK", True),
    ("restriccion/control.py", "CONTROL_OK", True),
    ("segmentos/control.py", "CONTROL_OK", True),
    ("estrellas/control.py", "CONTROL_OK", True),
    ("reciprocos/control.py", "CONTROL_OK", True),
    ("separadas/control.py", "CONTROL_OK", True),
    ("doscentros/control.py", "CONTROL_OK", True),
    ("bits/control.py", "CONTROL_OK", True),
    ("muestras/control.py", "CONTROL_OK", True),
    ("tuplas/control.py", "CONTROL_OK", True),
    ("tapado/control.py", "CONTROL_OK", True),
    ("orden_borde/control.py", "CONTROL_OK", True),
    ("testigo_inversa/control.py", "CONTROL_OK", True),
    ("frontera_altos/control.py", "CONTROL_OK", True),
    ("inversa/control.py", "CONTROL_OK", True),
    ("prioridades/control.py", "CONTROL_OK", True),
    ("ley_altos/control.py", "CONTROL_OK", True),
    ("criba_altos/control.py", "CONTROL_OK", True),
    ("sitios/control.py", "CONTROL_OK", True),
    ("marcas_exactas/control.py", "CONTROL_OK", True),
    ("ley_grado/control.py", "CONTROL_OK", True),
    ("cuatro_once/control.py", "CONTROL_OK", True),
    ("marca_tercera/control.py", "CONTROL_OK", True),
    ("cuatroimpactos/control.py", "CONTROL_OK", True),
    ("perfiles/control.py", "CONTROL_OK", True),
    ("mascaras_mixtas/control.py", "CONTROL_OK", True),
    ("fibraslibres/control.py", "CONTROL_OK", False),
    ("reservacritica/control_revisor.py", "CONTROL_REVISOR_OK", True),
    ("cifraslibres/control.py", "CONTROL_OK", True),
    ("masafila/control.py", "CONTROL_OK", True),
    ("dosintrusos/control_revisor.py", "CONTROL_REVISOR_OK", True),
    ("estructura_filas/control.py", "CONTROL_OK", True),
)


def run(script, args, expected, marker):
    result = subprocess.run(
        [sys.executable, "-B", "-O", ROOT / "research" / "reviews" / script, *args],
        cwd=ROOT, text=True, capture_output=True, timeout=90, check=False,
    )
    # Solo estas falsaciones deliberadas escriben el diagnóstico en stderr.
    to_stderr = expected == 10 and script in {
        "cuatro_once/control.py", "cola_exacta/control.py",
        "lectura_localizacion/control.py", "lectura_movil/control.py",
    }
    primary, extra = ((result.stderr, result.stdout) if to_stderr
                      else (result.stdout, result.stderr))
    lines = primary.splitlines()
    if (result.returncode != expected or extra
            or not any(line.startswith(marker) for line in lines)
            or (not expected and "VIOLATION:" in result.stdout)):
        raise SystemExit(f"Regresión en {script} {args} ({result.returncode})\n"
                         f"{result.stdout[-400:]}\n{result.stderr[-400:]}")
    print(script, *args, lines[-1])


if __name__ == "__main__":
    for script, marker, negative in CASES:
        options = ["--compresion"] if script == "lectura_defecto/control.py" else []
        run(script, options, 0, marker)
        if negative:
            marker = "VIOLATION " if script == "cola_exacta/control.py" else "VIOLATION:"
            run(script, ["--self-test"], 10, marker)
    print(len(CASES), "controles de revisor reproducidos.")
