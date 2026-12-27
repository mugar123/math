"""Control complementario de la aritmética y firmas solicitadas tras la primera revisión."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys
import re
from extraer import recorte, root

here = Path(__file__).resolve().parent
modules = ['ElevenPrefix','ElevenColumns','ElevenCost','ElevenNumber',
           'ElevenStair','ElevenBandCost','ElevenMass','ElevenSets']
extra = [('PrimeBridge','primes_nodup'),('PairCount','smallPrimes'),
         ('MassLower','smallPrimes_nodup'),('Rectangle','leftPrimes rightPrimes rect'),
         ('ExtraBand','extraLeft extraRight extraRect'),('ThreeCenters','crosses')]
dedup = Path("Mathlib/Data/Finset/Dedup.lean")
digest = "c9269f0f665730d613570e0cb9df81f5a14e7cad4ee2d33d71a96d99340e26f8"
signatures = [
    "theorem nodup_toList (s : Finset α) : s.toList.Nodup",
    "theorem toList_toFinset [DecidableEq α] (s : Finset α) : s.toList.toFinset = s",
]


def check(flag, why):
    if not flag:
        raise SystemExit(why)


def minor(x,y):
    # Misma cota de dos términos, con denominador común.
    return (2*(x-y)*(3*(x+y)**2+(x-y)**2))/(3*(x+y)**3)


def bounds(b,M,L,D):
    a=F(9,25)
    step=(1-a-b)/128
    sums=[minor(min(b,1-b-i*step),a)*minor(b+i*step,b+(i-1)*step)
          for i in range(1,128)]
    c=sum(sums)
    s=minor(b,a)
    check(s>F(M,10**5) and c>F(L,10**6),"Cota logarítmica insuficiente")
    slack=(M*M+10**5*L-6501704400)*D-3*10**11
    check(slack>0,"Margen insuficiente")
    tolerance=slack//(300*D)
    return (f"b={b}, masa x 10^12 en [{int(s*10**12)}, {int(s*10**12)+1}], "
            f"escalera x 10^12 en [{int(c*10**12)}, {int(c*10**12)+1}], "
            f"M={M}, L={L}, D={D}, holgura={slack}, "
            f"incremento permitido del numerador de capacidad en 10^9 = {tolerance}")


if __name__=="__main__":
    check(sys.argv[1:] in ([],["--generar"]), "Opción desconocida")
    fragment,manifest=recorte(extra,"suplemento")
    fragment += "\nFinset, mathlib 4.36.0, "+str(dedup)+"\n"+digest+"\n"
    fragment += "\n".join(signatures)+"\n"
    manifest = manifest.rsplit("\n",2)[0]+"\n"+sha256(fragment.encode()).hexdigest()+"  suplemento.txt\n"
    sums = "\n".join([bounds(F(89,200),21196,62544,1500),
                      bounds(F(227,500),23198,62144,1200)])+"\n"
    for filename,val in [("suplemento.txt",fragment),("suplemento.sha256",manifest),
                         ("margenes.txt",sums)]:
        f=here/filename
        if sys.argv[1:]:
            f.write_text(val)
        check(f.read_text()==val,"Cotejar "+filename)
    m=root/".lake/packages/mathlib"/dedup
    if m.exists():
        check(sha256(m.read_bytes()).hexdigest()==digest,"Cotejar mathlib")
        for t in signatures:
            check(t+" := by" in m.read_text(),"Cotejar "+t)
        print("Firmas de mathlib comprobadas en la dependencia local")
    else:
        print("Firmas de mathlib archivadas, sin cotejo del paquete local")
    decls=[]
    for name in modules:
        source=(root/(name+".lean")).read_text()
        decls.extend(re.findall(r"^#print axioms (\w+)$",source,re.M))
    actual=(here/"axiomas.txt").read_text().splitlines()
    check(len(actual)==len(set(decls))==len(decls)==39,"Número de declaraciones")
    for name,line in zip(decls,actual):
        check(line==f"'Erdos688.Prefix.{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
              or line==f"'Erdos688.Prefix.{name}' depends on axioms: [propext, Quot.sound]",
              "Cotejar el registro de "+name)
    print(sums,end="")
    print("39 salidas archivadas. El cotejo literal no sustituye al núcleo.")
