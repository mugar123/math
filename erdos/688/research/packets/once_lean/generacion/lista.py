"""Reproduce la última lista con el generador de B-308, ampliando su entrada."""
from pathlib import Path
from subprocess import run,check_output
from tempfile import TemporaryDirectory
import json

if __name__=="__main__":
    src=Path(__file__).resolve().parents[2]/"testigos_once"/"buscar.cpp"
    code=src.read_text().split("int main(")[0]
    code+="int main(){buscar(2502).emitir();cout<<endl;}\n"
    with TemporaryDirectory() as d:
        path=Path(d)/"buscar.cpp"
        path.write_text(code)
        exe=path.with_suffix("")
        run(["g++","-std=c++17","-Wall","-Wextra","-Werror","-O3",str(path),"-o",str(exe)],check=True)
        data=check_output([str(exe)])
    if json.loads(data)!=json.loads((Path(__file__).resolve().parents[1]/"2502.json").read_bytes()):
        raise RuntimeError("lista de 2502")
    print("Lista de 2502 reproducida")
