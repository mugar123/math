"""Reproduce cada recibo finito en un directorio temporal y exige el control adversario."""
from pathlib import Path
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile
try:
    import resource
except ImportError:
    resource = None

root = Path(__file__).resolve().parent
kit = root.parent / "tools" / "verification"
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--kit",action="store_true",help="Repetir además el verificador de recibos incluido en el proyecto.")
parser.add_argument("names",nargs="*")
args = parser.parse_args()
required = {"encuentros_forzados","relaciones_enteras","entropia_maximo","desviacion_negativa","tuplas_lean","terceros_segmentos","divisores_completos","filas_modulo_q","optimo_anidado","cocientes_sin_excepciones","segmentos_propios","cola_logaritmica","cocientes_simultaneos","menores_centrales","primos_cofactores","divisor_fijo_lean","choques_comunes","rango_sin_segmentos","paridad_simultanea","bases_comprimidas","arcos_incidencias","denominadores_intervalos","cuatro_posiciones","umbral_general_lean","etiqueta_de_suma","anclas_rigidas","sumas_en_fila","sumas_conjuntas","filas_compartidas","variacion_filas","muestras_forzadas","pares_activos","ternas_bidireccionales","etiquetas_previas","patrones_cubos","filas_desiguales","semilla_global","septima_lean","union_escalas","ciclos_cubos","filas_periodicas","nucleo_rigido","cuotas_libres","umbral_filas","rectas_digitos","traslado_unico","dos_aciertos","ventanas_trece","tramos_trece","once_temprano","vecinos_fijos","encuentro_once","reciprocidad_cruces","energia_recortada","descuento_general","precios_filas","consistencia_local","once_lean","buscar_trece","tablas_lean","siete_lean","arbol_bits","puente_siete","intermedio_siete","precios_bits","arbol_grande","cuatro_trece","once_trece","testigos_once","mascara_primos","testigos_siete","vuelta_larga","ramas_cortas","tabla_fija","cuatro_saltos","diagonal_fija","arcos_cuadraticos","tercera_visita","dos_umbrales","mezcla_planos","crestas_filas","fases_por_pareja","cuentas_signo","dobles_reales","rango_producto","paso_primo","pendiente_alta","corte_singular","entropia_p","maximo_primos","grado_frec","consultas_distintas","traza_filas","ley_cotangente","ley_opciones","filas_recortadas","producto_analitico","ofertas_reales","tercero_recortado","operador_suave","cuadrado_uniforme","todos_denominadores","muestra_comun","ondas_exactas","signos_primos","vecinos_altos","ventanas_farey","energia_breve","multiplicador_primos","tres_raices","rectas_altas","dos_raices","operador_filas","agrupacion_filas","columnas_marcadas","cuatro_colores","proceso_colores","opus_particion","segmentos_crt","opus_varias_filas","momento_filas","paseo_doble","giros_comunes","espectro_farey","opus_superior","copias_filas","curvatura","listas_dobles","efectivo","flujo_real","marca_alta","cinco_primos","brecha_entera","energia_espectral","brecha_parejas","defecto_mitad","incidencias_altas","parejas_lean","paresfinales","todas_bandas","coste_mensaje","cola_exacta","capacidad_fina","prueba_extremo","ecos_traslados","una_opcion","precision_alta","etapas_potencia","comun_precio","sustitucion","cargos_tardios","choque_entre_bandas","penalizacion","estrellas_criticas","recuperacion","restriccion","soporte_critico","emparejadas","primer_libre","primer_acierto","listas_intervalo","ofertas_prefijo","omisiones2","ofertas_fijas","onceformal","poisson_minimo","poisson_altos","sitios","marcas_exactas","cuatro_once","diez_grupos","marca_tercera","perfiles","cuatroimpactos","mascaras_mixtas","estructura_filas","dosintrusos","cifraslibres","sintesis","arbitrajeL","arbitrajeW","armonicosp","acopladas","adversaria","adaptativa","universales","ritmo","sesgo","menus","unica","orden","listacritica","medidafilas","concatenar","reservaelem","alturaoptima","franjadiv","centrodil","admisible","cortedos","residuoexacto","sesgoreparar","cribareal","todoslistas","treslistas","cifrasesfera","compatibilidad","informacionlocal","restar","muestra","doblereparacion","reparar","estricta","todosaltos","subgrupos","triplesinducidos","ciclosprimos","aristascoste","tramoancho","fraccional","perfil","transicion","holgura","modulosaltos","huecosaltos","ordenexterior","cribasigno","extaltura","extproximo","intercaladas","recortefila","simultaneos","polimath","distancia","operadores","ternasbajas","desplazados","nivel","paseos","celda","exterior","aristasmixtas","seleccion","frontera_centro","trasladofila","centroslibres","dilataciones","truncados","alturas","arbol","precios","secuencia","adversario","maximal","pasos","desacuerdos","extension","hexagonos","traslaciones","escalera","comun","colineales","determinantes","rectangulos","catorce","filas","banda","corto","bloques","contraV","contraV/centros","cuarto","criba_revision","dobles","dual/control",
            "dual","giros","global","global/variante","transferencia","union","union/simultanea"}
direct = {"encuentros_forzados","relaciones_enteras","entropia_maximo","desviacion_negativa","tuplas_lean","terceros_segmentos","divisores_completos","filas_modulo_q","optimo_anidado","cocientes_sin_excepciones","segmentos_propios","cola_logaritmica","cocientes_simultaneos","menores_centrales","primos_cofactores","divisor_fijo_lean","choques_comunes","rango_sin_segmentos","paridad_simultanea","bases_comprimidas","arcos_incidencias","denominadores_intervalos","cuatro_posiciones","umbral_general_lean","etiqueta_de_suma","anclas_rigidas","sumas_en_fila","sumas_conjuntas","filas_compartidas","variacion_filas","muestras_forzadas","pares_activos","ternas_bidireccionales","etiquetas_previas","patrones_cubos","filas_desiguales","semilla_global","septima_lean","union_escalas","ciclos_cubos","filas_periodicas","nucleo_rigido","cuotas_libres","umbral_filas","rectas_digitos","traslado_unico","dos_aciertos","ventanas_trece","tramos_trece","once_temprano","vecinos_fijos","encuentro_once","reciprocidad_cruces","energia_recortada","descuento_general","precios_filas","consistencia_local","once_lean","buscar_trece","tablas_lean","siete_lean","arbol_bits","puente_siete","intermedio_siete","precios_bits","arbol_grande","cuatro_trece","once_trece","testigos_once","mascara_primos","testigos_siete","vuelta_larga","ramas_cortas","tabla_fija","cuatro_saltos","diagonal_fija","arcos_cuadraticos","tercera_visita","dos_umbrales","mezcla_planos","crestas_filas","fases_por_pareja","cuentas_signo","dobles_reales","rango_producto","paso_primo","pendiente_alta","corte_singular","entropia_p","maximo_primos","grado_frec","consultas_distintas","traza_filas","ley_cotangente","ley_opciones","filas_recortadas","producto_analitico","ofertas_reales","tercero_recortado","operador_suave","cuadrado_uniforme","todos_denominadores","muestra_comun","ondas_exactas","signos_primos","vecinos_altos","ventanas_farey","energia_breve","multiplicador_primos","tres_raices","rectas_altas","dos_raices","operador_filas","agrupacion_filas","columnas_marcadas","cuatro_colores","proceso_colores","opus_particion","segmentos_crt","opus_varias_filas","momento_filas","paseo_doble","giros_comunes","espectro_farey","opus_superior","copias_filas","curvatura","listas_dobles","efectivo","flujo_real","marca_alta","cinco_primos","brecha_entera","energia_espectral","brecha_parejas","defecto_mitad","incidencias_altas","parejas_lean","paresfinales","todas_bandas","coste_mensaje","cola_exacta","capacidad_fina","prueba_extremo","ecos_traslados","una_opcion","precision_alta","etapas_potencia","comun_precio","sustitucion","cargos_tardios","choque_entre_bandas","penalizacion","estrellas_criticas","recuperacion","restriccion","soporte_critico","emparejadas","primer_libre","primer_acierto","listas_intervalo","ofertas_prefijo","omisiones2","ofertas_fijas","onceformal","poisson_minimo","poisson_altos","sitios","marcas_exactas","cuatro_once","diez_grupos","marca_tercera","perfiles","cuatroimpactos","mascaras_mixtas","estructura_filas","dosintrusos","cifraslibres","arbitrajeL","armonicosp","acopladas","adversaria","adaptativa","universales","ritmo","sesgo","menus","unica","orden","listacritica","medidafilas","concatenar","reservaelem","alturaoptima","franjadiv","centrodil","admisible","cortedos","residuoexacto","sesgoreparar","cribareal","todoslistas","treslistas","cifrasesfera","compatibilidad","informacionlocal","restar","muestra","doblereparacion","reparar","estricta","todosaltos","subgrupos","triplesinducidos","ciclosprimos","aristascoste","tramoancho","fraccional","perfil","transicion","holgura","modulosaltos","huecosaltos","ordenexterior","cribasigno","extaltura","extproximo","intercaladas","recortefila","simultaneos","polimath","distancia","operadores","ternasbajas","desplazados","nivel","paseos","celda","exterior","aristasmixtas","seleccion","frontera_centro","trasladofila","centroslibres","dilataciones","truncados","alturas","arbol","precios","secuencia","adversario","maximal","pasos","desacuerdos","extension","hexagonos","traslaciones","escalera","comun","colineales","determinantes","rectangulos","catorce","filas","banda","corto","bloques","contraV","contraV/centros","cuarto","dual","dual/control","transferencia"}
def check(ok,why):
    if not ok:
        raise SystemExit(why)

def bound():
    v = 2*1024**3
    resource.setrlimit(resource.RLIMIT_AS,(v,v))

def run(cmd,cwd):
    return subprocess.run(cmd,cwd=cwd,timeout=10,capture_output=True,preexec_fn=bound if resource else None)

def prove(name,dst):
    orig=root/'packets'/name
    if name=="seleccion":
        check((orig/'datos.json').read_bytes()==(root.parent/'concentracion/ronda3/innovacion.json').read_bytes(),
              "C-15 copia del certificado divergente")
    data=json.loads((orig/'gate0_receipt.json').read_text())
    prog=data['script']
    script=dst/prog
    check(data['status']=='pass' and data['exit_code']==0,name+' estado')
    check((script.parent==dst and hashlib.sha256(script.read_bytes()).hexdigest()==data['script_sha256']),name+' fuente')
    if name=="arbol_bits":
        shutil.copyfile(root.parent/"PriceBranch.lean",dst.parents[2]/"PriceBranch.lean")
    if name=="siete_lean":
        for f in ("SevenCovers.lean","SevenPrices.lean"):
            shutil.copyfile(root.parent/f,dst.parents[2]/f)
    if name=="tablas_lean":
        for f in ("TableSeven.lean","TableEleven.lean","TablePrices.lean"):
            shutil.copyfile(root.parent/f,dst.parents[2]/f)
    if name=="once_lean":
        for f in ("WideThirteen.lean","WideMiddle.lean","WideLast.lean","WideExact.lean"):
            shutil.copyfile(root.parent/f,dst.parents[2]/f)
    if name=="precios_bits":
        shutil.copyfile(root.parent/"PriceBlocks.lean",dst.parents[2]/"PriceBlocks.lean")
    cmd=[sys.executable,'-O','-B',script]
    ctrl=run([*cmd,'--self-test'],dst)
    check(ctrl.returncode==(10 if name in direct else 0) and b'VIOLATION:' in (ctrl.stdout+ctrl.stderr) and
          (name in direct or b'CONTROL_OK' in ctrl.stdout),name+' calibración '+str(ctrl.returncode)+' '+repr((ctrl.stdout+ctrl.stderr)[-230:]))
    normal=run(cmd,dst)
    check(normal.returncode==0,name+' ejecución '+repr(normal.stderr[-140:]))
    check(hashlib.sha256(normal.stdout).hexdigest()==data['stdout_sha256'],name+' salida distinta')
    if name=="mascara_primos":
        for f in ('CoverData.lean','CoverRecords.lean'):
            shutil.copyfile(root.parent/f,dst.parents[2]/f)
    for entry in data.get("scripts",[]):
        f=dst/entry["script"]
        check(f.parent==dst and entry["exit_code"]==0 and entry["status"]=="pass",name+' auxiliar')
        check(hashlib.sha256(f.read_bytes()).hexdigest()==entry["script_sha256"],name+' fuente auxiliar')
        aux=run([sys.executable,"-O","-B",f],dst)
        check(aux.returncode==0 and hashlib.sha256(aux.stdout).hexdigest()==entry['stdout_sha256'],
              name+' salida auxiliar '+repr(aux.stderr[-140:]))
    if args.kit:
        tool=[sys.executable,kit/'packet_gate.py']
        receipt=dst.parent/(dst.name+'-repeticion.json')
        result=subprocess.run([*tool,'run','--script',script,'--out',receipt,'--timeout','10','--mem','2G'],cwd=dst,capture_output=True)
        check(result.returncode==0,name+' repetición '+repr(result.stdout[-200:]))
        repeated=json.loads(receipt.read_text())
        for field in ('script_sha256','stdout_sha256','status','exit_code'):
            check(data[field]==repeated[field],name+' '+field)
        flags=['--strict-warnings']
        if (dst/'constants.json').exists():flags+=['--require-constants']
        if 'fuzz_checks' in data:flags+=['--require-fuzz']
        result=subprocess.run([*tool,'check','--packet-dir',dst,*flags],cwd=dst,capture_output=True)
        check(result.returncode==0,name+' '+(result.stdout+result.stderr).decode()[:550])
    print(f"{name} · {data['stdout_sha256'][:16]} · {(ctrl.stdout+ctrl.stderr).count(b'VIOLATION:')} controles adversarios y salida exacta OK",flush=True)

with tempfile.TemporaryDirectory() as work:
    t=Path(work)/'research'/'packets'
    shutil.copytree(root/'packets',t)
    names=sorted(args.names or required)
    check(set(names)<=required,'Paquete no registrado')
    for name in names:prove(name,t/name)
    print(f"{len(names)} paquetes finitos comprobados"+" con el verificador local" * args.kit+".")
