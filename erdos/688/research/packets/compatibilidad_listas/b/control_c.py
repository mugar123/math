import sys
n, m = 5**7, 5
N = C = 0
for u, z in ((-2, 3), (2, 1), (1, 2), (-3, 2)):
    v = (z-u)*(n//2) + 1
    for x in range((v*pow(z-u, -1, z**m)) % (z**m) or z**m, n+1, z**m):
        if 4*abs((z-u)*x-v)*max(z**m, abs(u)**m) > n*abs(z-u)*z**m:
            continue
        N += 1
        Y = [x]
        for j in range(m):
            a, b = divmod(u*Y[-1]+v, z)
            if b or not 1 <= a <= n:
                print("VIOLATION: iteración")
                sys.exit(10)
            for q in (109, 113, 127):
                v0 = -v if "--self-test" in sys.argv else v
                if a % q != ((u*(Y[-1] % q)+v0)*pow(z, -1, q)) % q:
                    print("VIOLATION: clase afín")
                    sys.exit(10)
            for p in (101, 103, 107):
                for anterior in Y:
                    C += 1
                    if ((anterior-a) % p == 0) != (((z-u)*a-v) % p == 0):
                        print("VIOLATION: diagonal")
                        sys.exit(10)
            Y.append(a)
print("CONTROL_OK", N, C)
