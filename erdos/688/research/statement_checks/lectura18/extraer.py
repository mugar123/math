"""Copia fiel de las definiciones y recorte de las declaraciones antes de la prueba."""
from pathlib import Path
import hashlib
import re
from argparse import ArgumentParser

root=Path(__file__).resolve().parents[3]
data=[("Bands","band"),("RealBridge","Erdos688Prop"),("CenterDistribution","normFactor"),
      ("RepairGreedy","Hit missed"),("RepairScale","Few"),("RecycleBands","lower layer"),
      ("RecyclePlay","released"),("RecycleFinish","cells"),("DilationDeal","Deal avg survive free"),
      ("DilationLayers","target Estimates"),("DilationBound","loss full_bound"),
      ("DilationNumber","exact_transfer")]
def recorte():
    inputs=[]
    sections=[]
    for stem,names in data:
        file=root/(stem+".lean")
        source=file.read_text()
        inputs.append(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {file.name}")
        for name in names.split():
            m=re.search(r"(?m)^(?:noncomputable )?(?:structure|def|theorem) "+name+r"\b",source)
            if not m: raise ValueError(name)
            block=source[m.start():].split("\n\n")[0]
            if block.startswith("theorem "):
                block=block.split(' :=')[0]
            sections.append(block)
    fragment="\n\n".join(sections)+"\n"
    return fragment,"\n".join(inputs)+"\n"+hashlib.sha256(fragment.encode()).hexdigest()+"  tipos.txt\n"
if __name__=="__main__":
    cli=ArgumentParser()
    cli.add_argument("--generar",action="store_true")
    args=cli.parse_args()
    for name,val in zip(("tipos.txt","fuentes.sha256"),recorte()):
        file=Path(__file__).with_name(name)
        if args.generar:
            file.write_text(val)
        if file.read_text()!=val: raise SystemExit("Recorte desactualizado "+name)
        print(name,hashlib.sha256(val.encode()).hexdigest())

