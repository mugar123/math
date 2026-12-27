import importlib.util, json, lzma, copy, sys, io, contextlib
P='/workspace/Erdos688/.jobs/revision_plancontinuo/paquete/'
spec=importlib.util.spec_from_file_location('v', P+'verificar.py'); v=importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
data=json.loads(lzma.open(P+'certificado.json.xz').read())
def run(name, mut):
    d=copy.deepcopy(data); mut(d)
    buf=io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): v.verify(d, v.TARGET)
        r='ACEPTA'
    except SystemExit as e:
        r='RECHAZA '+[l for l in buf.getvalue().splitlines() if 'VIOLATION' in l][0]
    print(f'{name}: {r}')
def setrow(i,f):
    def m(d): d[2][i]=f(d[2][i])
    return m
run('sin cambios', lambda d: None)
run('quitar fila 0', lambda d: d[2].pop(0))
run('w+1 en fila 100', setrow(100, lambda r: r[:4]+[r[4]+1]))
run('w-1 en fila 100', setrow(100, lambda r: r[:4]+[r[4]-1]))
run('a=k+1 (fase fuera)', setrow(5, lambda r: [r[0],r[1],r[0]+1,r[3],r[4]]))
run('reserva +1', lambda d: d[3].__setitem__(0, d[3][0]+1))
run('reserva -1 en celda mínima', lambda d: d[3].__setitem__(min(1502,3839-1502), d[3][min(1502,3839-1502)]-1))
run('L=1 (corte menor)', lambda d: d.__setitem__(1,1))
run('pendiente cero', setrow(7, lambda r: [r[0],r[1],r[2],0,r[4]] if r[3]!=0 else r))
