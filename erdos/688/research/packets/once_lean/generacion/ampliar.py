from pathlib import Path
import re
root=Path(__file__).resolve().parents[4]
def cut(name,a,b="\nend Erdos688.Price"):
    text=(root/(name+".lean")).read_text()
    i=text.index(a)
    return text[i:text.index(b,i)].rstrip()+"\n\n"
def rename(s):
    pairs=[
        ("limit","limit19"),("masked","masked19"),("masked_eq","masked19_eq"),
        ("dig_masked","dig_masked19"),("total_small","total_small19"),
        ("prices","prices19"),("prices_ok","prices19_ok"),
        ("translate","translate19"),("reflect","reflect19"),
        ("struck","struck19"),("strikes","strikes19"),("struck_ok","struck19_ok"),
        ("strikes_ok","strikes19_ok"),("full","full19"),("exclude","exclude19")]
    for a,b in pairs:
        s=re.sub(r'\b'+a+r'\b',b,s)
    return s.replace("2048","4096").replace("2047","4095")
def build():
    return """import PriceCover

/-!
# Certificados de pesos para ventanas de hasta 4095 sitios

Especialización de los lemas de B-311 a cifras de 19 bits, conservando
las columnas de 32 bits y el umbral 2^31. El resto de la aritmética se
importa sin cambios. El programa de B-326 reproduce el fichero.
-/

namespace Erdos688.Wide
open Finset CoverMask Price

def limit19 : ℕ := 2^19

"""+rename(cut("PricePack","def masked (")+
         cut("PriceLeaf","def prices (")+
         cut("PriceWindow","theorem translate ","theorem reflect_sep ")+
         cut("PriceWindow","theorem reflect ")+
         cut("PriceCover","def struck (","theorem local_of_feasible ")+
         cut("PriceCover","theorem exclude "))+"end Erdos688.Wide\n"

if __name__=="__main__":
    import sys
    p=root/"WidePrice.lean"
    source=build()
    if "--escribir" in sys.argv:p.write_text(source)
    if p.read_text()!=source:raise ValueError("WidePrice")
    print("WidePrice",len(source.encode()))
