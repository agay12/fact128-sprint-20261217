import os
from math import isqrt, gcd

SMALL = [p for p in range(2, 1000)
         if all(p % q for q in range(2, 32) if q * q <= p)]

MR_BIG = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # trial division removed factors below 1000, so n has no factor < 1000:
    # below 10^6 it must be prime, below 4.8e9 three bases suffice.
    if n < 1000000:
        return True
    bases = (2, 7, 61) if n < 4759123141 else MR_BIG
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            y = ys
            while g == 1:
                y = (y * y + c) % n
                g = gcd(x - y, n)
            c += 1
        else:
            return g


def factor(n, out):
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            out.append(p)
            n //= p
    if n == 1:
        return
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out.append(m)
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        d = pollard_brent(m)
        stack.append(d)
        stack.append(m // d)


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    (name,) = os.listdir(ind)
    with open(os.path.join(ind, name), "rb") as f:
        data = f.read().decode()
    lines = data.split("\n")
    n = int(lines[0])
    xs = [int(lines[i + 1]) for i in range(n)]
    cache = {}
    res = []
    for x in xs:
        if x in cache:
            res.append(cache[x])
            continue
        fac = []
        factor(x, fac)
        fac.sort()
        s = " ".join(map(str, fac))
        cache[x] = s
        res.append(s)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(outd, out_name), "w") as f:
        f.write("\n".join(res) + "\n")


main()
