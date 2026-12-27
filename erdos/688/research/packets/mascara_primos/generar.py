"""Emite las listas y las aplicaciones del lema comprobado por el núcleo."""
from math import isqrt
from pathlib import Path
import json
import sys

home = Path(__file__).resolve().parent
root = home.parents[2]
header = """import CoverCut

/-!
# {title}

Generado por research/packets/mascara_primos/generar.py. El núcleo comprueba
cada entrada, el primo que la acompaña y los bits 1 a r del resultado.
-/

namespace Erdos688.CoverMask

set_option maxRecDepth 8192
set_option maxHeartbeats 1500000

"""
tail = "\nend Erdos688.CoverMask\n"
glue = """private theorem join5 {a b c : ℕ}
    (left : ∀ n : ℕ, a ≤ n → n ≤ b → Feasible 5 n)
    (right : ∀ n : ℕ, b+1 ≤ n → n ≤ c → Feasible 5 n) :
    ∀ n : ℕ, a ≤ n → n ≤ c → Feasible 5 n := by
  intro n ha hc
  by_cases h : n ≤ b
  · exact left n ha h
  · exact right n (by omega) hc

"""

def merge(parts, depth=2):
    if len(parts)==1:
        return "block"+str(parts[0][1])
    i=len(parts)//2
    b=parts[i-1][1]
    if parts[i][0]!=b+1:
        raise ValueError('hueco entre tamaños')
    ind="\n"+" "*(depth+2)
    return "(join5 (b := "+str(b)+")"+ind+merge(parts[:i],depth+2)+ind+merge(parts[i:],depth+2)+")"

def declare(data,table=False):
    sections=[]
    parts=[]
    for row in data:
        q,r,A=row['q'],row['n'],row['residuos']
        P=[p for p in range(q,r+1) if all(p%d for d in range(2,isqrt(p)+1))]
        b=P[-1]
        if len(P)!=len(A) or (q!=5 and table):
            raise ValueError('primos')
        pairs=[f'({p},{a})' for p,a in zip(P,A)]
        grouped=[', '.join(pairs[i:i+7]) for i in range(0,len(P),7)]
        formatted=',\n   '.join(grouped)
        entry=f"private def w{r} : List (ℕ × ℕ) :=\n  [{formatted}]\n\n"
        k=isqrt(r)-1
        check=f"check_ok (q := {q}) (b := {b}) (r := {r}) (k := {k}) (ps := w{r})"
        if table:
            entry+=f"private theorem block{r} : ∀ n : ℕ, {b} ≤ n → n ≤ {r} → Feasible 5 n :=\n"
            entry+=f"  fun _ ha hb => {check}\n    (by decide +kernel) ha hb\n"
            parts.append((b,r))
        else:
            entry+=f"theorem cover_{r} : Feasible {q} {r} :=\n"
            entry+=f"  {check}\n    (by decide +kernel) (by decide) (by decide)\n\n"
            entry+=f"theorem exponent_{r} : Real.log {q} / Real.log {r} ≤ epsilonFunction {r} := by\n"
            entry+=f"  simpa only [Nat.cast_ofNat] using lower (by decide) (by decide) cover_{r}\n"
        sections.append(entry)
    if table:
        if parts[0][0]!=239 or parts[-1][1]!=682:
            raise ValueError('cortes')
        sections.append(glue+"theorem cover_239_682 : ∀ n : ℕ, 239 ≤ n → n ≤ 682 → Feasible 5 n :=\n  "+merge(parts)+"\n")
        sections.append("""theorem exponent_239_682 {n : ℕ} (h : 239 ≤ n) (h' : n ≤ 682) :
    Real.log 5 / Real.log n ≤ epsilonFunction n := by
  simpa only [Nat.cast_ofNat] using lower (by omega) (by decide) (cover_239_682 n h h')
""")
    return '\n'.join(sections)

def sources():
    table=json.loads((home.parent/"tabla_fija"/"coberturas.json").read_text())
    examples=json.loads((home/"ejemplos.json").read_text())
    return {
        "CoverRecords":header.format(title="Dos coberturas con cortes 7 y 11")+declare(examples)+tail,
        "CoverData":header.format(title="Coberturas desde el 5 para 444 tamaños consecutivos")+
                    declare(table,True)+tail
    }

if __name__=="__main__":
    for name,src in sources().items():
        target=root/(name+".lean")
        if "--escribir" in sys.argv:
            target.write_text(src,encoding="utf-8")
        if target.read_text(encoding="utf-8")!=src:
            raise ValueError("Texto distinto "+name)
        print(name,len(src.encode("utf-8")))
