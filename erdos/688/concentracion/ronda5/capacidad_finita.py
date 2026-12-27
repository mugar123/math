"""Cortes enteros máximos permitidos por los techos y por el perfil simétrico."""
from math import isqrt, lcm
from verificar_perfil import profile

scale = lcm(*(b-a for (a,_),(b,_) in zip(profile,profile[1:])))
lines = [(scale*y-a*((v-y)*scale//(b-a)), (v-y)*scale//(b-a))
         for (a,y),(b,v) in zip(profile,profile[1:])]

def weights(n):
    w = [min((n-1)*u+100*i*r for u,r in lines) for i in range((n+1)//2)]
    return w+w[:n//2][::-1]

def maximum(w,p):
    n = len(w)
    k = (n-1)//p+1
    def centered(j):
        if j==0:
            return 0
        a = (n-1-(j-1)*p)//2
        return sum(w[a:a+j*p:p])
    return max(centered(k),centered(k-1))

def cuts(n):
    assert n>=2
    primes = bytearray([1])*(n+1)
    for p in range(2,isqrt(n)+1):
        if primes[p]:
            primes[p*p::p] = bytes((n-p*p)//p+1)
    w = weights(n)
    deficit = [n,sum(w)]
    cut = [None,None]
    for p in range(n,1,-1):
        if not primes[p]:
            continue
        deficit[0] -= (n-1)//p+1
        deficit[1] -= maximum(w,p)
        for i in range(2):
            if deficit[i]<=0 and cut[i] is None:
                cut[i]=p-1
        if None not in cut:
            break
    return tuple(cut)

if __name__=="__main__":
    from sys import argv
    for n in range(2,120):
        w = weights(n)
        for p in range(1,n+1):
            assert maximum(w,p)==max(sum(w[a::p]) for a in range(p))
    print("n techos perfil")
    for arg in argv[1:]:
        print(arg,*cuts(int(arg)))
