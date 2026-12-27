"""Enumerate perfect fooling matchings in a Paley tournament with loops for small prime orders."""
from argparse import ArgumentParser
def completions(n, limit):
    squares={x*x%n for x in range(n)}
    adj=[[int((j-i)%n in squares) for j in range(n)] for i in range(n)]
    choices=[sum(a<<j for j,a in enumerate(row)) for row in adj]
    p=[-1]*n
    def visit(remaining, allowed):
        if not remaining:
            yield tuple(p)
            return
        i=min(remaining,key=lambda r:allowed[r].bit_count())
        x=allowed[i]
        while x:
            y=x&-x
            x-=y
            j=y.bit_length()-1
            rest=remaining-{i}
            a=allowed[:]
            for k in rest:
                a[k] &= (~choices[i] if adj[k][j] else choices[i]) & ~y
            p[i]=j
            yield from visit(rest,a)
    from itertools import islice
    return list(islice(visit(set(range(n)),choices),limit))
if __name__=='__main__':
    a=ArgumentParser()
    a.add_argument('n',type=int,nargs='*',default=[3,7,11,19])
    a.add_argument('--limit',type=int,default=2000)
    args=a.parse_args()
    for n in args.n:
        out=completions(n,args.limit)
        print(n,len(out),'first 3',out[:3],flush=True)
