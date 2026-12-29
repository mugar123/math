"""Rational margins used in L1, M1, M3, (13), the residue example and R1."""
from argparse import ArgumentParser
from fractions import Fraction as Q


def check(ok, claim):
    if not ok:
        print("VIOLATION:", claim)
        raise SystemExit(10)


def exponential(x):
    """Bounds by the first 32 terms, then a geometric tail (0 <= x <= 4)."""
    check(0 <= x <= 4, "range of exponential")
    term = total = Q(1)
    for i in range(1, 32):
        term *= Q(x, i)
        total += term
    return total, total + term * Q(x, 32) / (1 - Q(x, 33))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    el, eh = exponential(1)
    check(eh < Q("2.72") and el > Q("2.7"), "(13) chord inputs")
    check(2*eh < (3-eh)*el**3, "(13) chord")
    check(eh/(eh-1)*(1-1/exponential(2*(el-1))[0]) > Q("1.53"), "L1 tangent")
    check(exponential(Q(".806")/1959)[1] < 1+Q(".000412"), "L2 union")
    # -log(1-1.53(1-exp(-.005))) > .00683 + .000828
    left = 1-Q("1.53")*(1-1/exponential(Q(".005"))[0])
    check(left * exponential(Q(".00683")+Q(".000828"))[1] < 1, "L1 Chernoff")
    for a, bound in ((".7506", ".74007"), (".80", ".78804")):
        check(Q(a)-Q(a)**2/(4*1959*Q(".00683")) > Q(bound), "L1 threshold")
    eta = Q(1, 10**6)
    check(Q(".760")-Q(4000, 3)*13*eta > Q(".742666"), "(13) information")
    check(Q(".78804")-Q(4000, 3)*36*eta == Q(".74004"), "(13) late index")
    # -log(1-t) <= t/(1-t)
    loss = 2000*eta/(1-eta)
    check(Q(".738")+loss < Q(".74001"), "M1 after erasure")
    check(Q(2000, 5000)/(1-Q(".1")/5000) < Q(".41"), "M3")
    xi = Q(".001") if args.self_test else Q(".00099")
    check(Q(".738")-2*xi+loss < Q(".73803"), "integer sums")
    check(2*xi < 2000*Q(".999")**2*eta, "forest union bound")
    # R1 input constants and absorption in R6.
    a = Q(".0031")
    check(Q(".369")*exponential(1-a)[1] < 1, "R1 prime mass")
    check(Q(".5")/Q(".249") < exponential(Q(".7"))[0], "R1 support mass")
    r, J = Q("1.75"), Q("1.375")
    check(r**2 > 3*(1+a*(1+r))**2 and 2*J == 1+r, "R1 moment")
    w = Q(".01")+Q(1, 3)
    check(a*J < Q(".2")*Q(".022"), "R1 deficit")
    check(a*J < Q(".0082")*(1-w*J) and Q(".0082")*w < Q(".003"), "R1 deletion")
    check(1-(a+Q(".003")+Q(".7"))*J > Q(".028") > Q(".8")*Q(".022"), "R6")
    # P1 and P5. Bound 1+log(u) by monotonicity of u exp(1-a).
    u = Q(".369")
    al, ah = Q(".00304136505839"), Q(".00304136505840")
    check(u*exponential(1-al)[0] > 1 > u*exponential(1-ah)[1], "P1 log")
    beta = 2*(u-1/eh)/al
    check(2/el+Q(180, 179)*(beta-2/eh+Q(".002")) < Q(".73889631"), "P1")
    t = Q(".00018")
    check(2000*t/(1-t) < Q(".361"), "P5")
    # Extension of R1 to higher exponents and two residues.
    for v, kappa, classes in ((".54", ".2299", 1), (".38", ".249", 2)):
        check(4*Q(kappa) < 1 and Q(v)+2*Q(kappa) < 1, "higher moments")
        check(Q(v)/Q(kappa) < exponential(Q(".855")/classes)[0], "support")
    check(a*J < Q(".0082")*(1-w*(J+Q(".001"))), "two residues")
    excess = Q(".0043")
    check(a*J < excess and r**2*Q(".855")*excess < (Q(".111")-excess)**2,
          "effective weight")
    print("CONTROL_OK L1 L2 M1 M3 (13) forest R1 R6 P1 P5 extensions")


if __name__ == "__main__":
    main()
