"""Create one reproducible source archive from a clean, locally checked Git tree."""
import argparse
import os
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from check_public import ROOT, check, digest, require


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def package(output):
    files = sorted(check(full=True))
    require(not git("status", "--porcelain", "--untracked-files=all"),
            "Antes de empaquetar, integrar los cambios locales revisados")
    rev = git("rev-parse", "HEAD")
    tracked = set(git("ls-files", "-z").strip("\0").split("\0"))
    require(output.suffix == ".zip" and not output.resolve().is_relative_to(ROOT),
            "Usar una ruta de salida .zip externa al proyecto")
    manifest = []
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as tmp:
        path = Path(tmp.name)
    try:
        with ZipFile(path, "w", compression=ZIP_DEFLATED, compresslevel=9) as z:
            def write_file(name, data, executable=False):
                info = ZipInfo("Erdos688/" + name, (2026, 12, 26, 0, 0, 0))
                info.create_system = 3
                info.external_attr = (0o100755 if executable else 0o100644) << 16
                z.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
                manifest.append(digest(data) + "  " + name)
            for item in files:
                name = str(item.relative_to(ROOT))
                require(name in tracked, f"Fuera de la revisión de Git {name}")
                write_file(name, item.read_bytes(), name.endswith(".sh"))
            write_file("REVISION.txt", (rev + "\n").encode())
            write_file("SHA256SUMS", ("\n".join(manifest) + "\n").encode())
        with ZipFile(path) as z:
            require(z.testzip() is None and len(z.namelist()) == len(files)+2, "Archivo incompleto")
            for item in files:
                name = str(item.relative_to(ROOT))
                require(z.read("Erdos688/"+name) == item.read_bytes(), f"Fallo de reproducción {name}")
        require(rev == git("rev-parse", "HEAD") and not git("status", "--porcelain"), "Cambio durante el cierre")
        os.replace(path, output)
        print(rev, output.name, output.stat().st_size, digest(output.read_bytes()))
    finally:
        path.unlink(missing_ok=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    try:
        package(cli.parse_args().output.absolute())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
