"""Reproduce el lema externo de proyecciones en el entorno de este proyecto.

Se requiere haber descargado arithmetic-kakeya-2776372.zip, Zenodo 25591969.
Uso desde la raíz con lake env python3 research/prior_work/reproducir_watson.py ARCHIVO.
El archivo se verifica antes de extraer solo las dependencias de Arithmetic.
No instala herramientas, no ejecuta scripts externos ni usa Challenge.
"""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
import zipfile

sha = "b8114c11b1eae386242c70b00bdb97e5bd3de97650f7d79d87cc666dda5d459f"
prefix = "mkwatson-arithmetic-kakeya-2776372/"
target = "KatzTao.Arithmetic"
decls = ["KatzTao.Adv.Path." + name for name in ("graph", "comparison", "arithmetic")]

def check(ok, err):
    if not ok:
        raise SystemExit(err)

def path(mod):
    check(re.fullmatch(r"KatzTao(?:\.[A-Za-z0-9_]+)+", mod), "Nombre inesperado " + mod)
    return Path(*mod.split(".")).with_suffix(".lean")

def extract(archive, work):
    done = []
    def visit(mod):
        if mod in done:
            return
        f = path(mod)
        data = archive.read(prefix + f.as_posix())
        source = data.decode("utf-8")
        check(not re.search(r"\b(?:sorry|admit|unsafe|axiom|native_decide|run_cmd|initialize|implemented_by)\b|#eval",
                            source), "Revisar " + mod)
        for dep in re.findall(r"^(?:public )?import (\S+)", source, re.M):
            if not dep.startswith("Mathlib."):
                visit(dep)
        (work / f).parent.mkdir(exist_ok=True, parents=True)
        (work / f).write_bytes(data)
        done.append(mod)
    visit(target)
    return done

def run(work, env, *cmd):
    result = subprocess.run(cmd, cwd=work, env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, timeout=360)
    if result.returncode:
        print(result.stdout[-3500:])
        raise SystemExit("Fallo en " + str(cmd))
    return result.stdout

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path)
    parser.add_argument("--solo-inventario", action="store_true")
    args = parser.parse_args()
    check(hashlib.sha256(args.archivo.read_bytes()).hexdigest() == sha, "ZIP no reconocido")
    check(shutil.which("lean") and shutil.which("leanchecker"), "Faltan ejecutables")
    print("Zenodo 25591969", sha, flush=True)
    env = os.environ.copy()
    env["LEAN_NUM_THREADS"] = "1"
    with TemporaryDirectory() as tmp, zipfile.ZipFile(args.archivo) as archive:
        work = Path(tmp)
        modules = extract(archive, work)
        print(len(modules), "módulos extraídos", flush=True)
        if args.solo_inventario:
            print(*modules)
            return
        env["LEAN_PATH"] = os.pathsep.join([tmp] + [str(Path(p).resolve()) for p in
                                     env["LEAN_PATH"].split(os.pathsep) if p])
        print(run(work, env, "lean", "--version").strip(), flush=True)
        for mod in modules:
            f = path(mod)
            result = run(work, env, "lean", "-o", str(f.with_suffix(".olean")), str(f))
            check("sorry" not in result, mod + " usa una prueba incompleta")
            print("lean", mod, "OK", flush=True)
        for mod in modules:
            result = run(work, env, "leanchecker", "-v", mod)
            check("replaying " + mod in result.splitlines(), "Sin comprobación para " + mod)
            print("leanchecker", mod, "OK", flush=True)
        audit = "import " + target + "\n" + "\n".join(
            "#check " + d + "\n#print axioms " + d for d in decls)
        (work / "AuditExternal.lean").write_text(audit+"\n")
        result = run(work, env, "lean", "AuditExternal.lean")
        print(result)
        for decl in decls:
            hit = re.search(re.escape(decl) + r"' depends on axioms: \[([^\]]*)\]", result)
            check(hit and set(hit.group(1).split(", ")) <=
                  {"propext","Classical.choice","Quot.sound"}, "Revisar axiomas " + decl)
        print("PROYECCIONES_OK", len(modules), len(decls))

if __name__ == "__main__":
    main()
