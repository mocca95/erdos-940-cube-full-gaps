"""Finite tests for gaps.tex. Run with Python 3.10+ and assertions enabled."""
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod
import re


def sieve(n):
    flags = bytearray(b"\1") * (n + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p*p::p] = b"\0" * ((n - p*p)//p + 1)
    return flags


def cube_character(p):
    """Return exponents of a cubic character, with -1 for zero."""
    r = next(v for t in range(2, p) if (v := pow(t, (p-1)//3, p)) != 1)
    roots = {1: 0, r: 1, r*r % p: 2, 0: -1}
    return [roots[pow(t, (p-1)//3, p)] for t in range(p)]


def jacobi_traces(chi):
    """Integer traces 2 Re(J omega^{-i}) for i = 0,1,2."""
    p = len(chi)
    hist = Counter((chi[t] + chi[1-t]) % 3 for t in range(2, p))
    return [3*hist[i] - (p-2) for i in range(3)]


def residues(q, ds):
    # Repeated cyclic convolution of the exact one-variable histograms.
    out = Counter({0: 1})
    for d in ds:
        weights = Counter(d*x**3 % q for x in range(q))
        prev, out = out, Counter()
        for i, a in prev.items():
            for j, b in weights.items():
                out[(i+j) % q] += a*b
    assert sum(out.values()) == q**3
    return out


def local_tests():
    flags = sieve(199)
    classes = lifts = bad = 0
    for p in range(7, 200, 3):
        if not flags[p]:
            continue
        chi = cube_character(p)
        tr = jacobi_traces(chi)
        assert sum(t*t for t in tr) == 6*p
        # All character profiles, with actual canonical coefficients.
        reps = [next(t**4 for t in range(1, p) if chi[t] == i) for i in range(3)]
        for ds in product(reps, repeat=3):
            hist = residues(p, ds)
            assert hist[0] == p*p + (p-1)*tr[chi[prod(ds) % p]]
            for b in range(1, p):
                assert abs(hist[b] - p*p) <= 8*p
                if ds == (1, 1, 1) and chi[b]:
                    assert hist[b] == p*p - 3*p - tr[0] <= p*p-2*p
                classes += 1
            if p <= 19:
                lifted = residues(p*p, ds)
                for b in range(1, p*p):
                    assert lifted[b] == (hist[b % p] - int(b % p == 0))*p**2
                    lifts += 1
        if p <= 19:
            for j in (1, 2, 3):
                ds = (p**4,)*j + (1,)*(3-j)
                a, b = residues(p, ds), residues(p*p, ds)
                for v in range(1, p*p):
                    assert b[v] <= min(3*p**4, a[v % p]*p*p)
                    bad += 1
    print("Unit targets checked:", classes)
    print("Nonzero targets mod p^2 checked, good / bad:", lifts, bad)


def character_tests():
    # Orthogonality in the formal character group Z x (Z/3)^4.
    # A nonzero first coordinate represents a nontrivial infinity type.
    # Multiply V by 4, using four selected classes and sqrt(4)=2.
    vectors = list(product(range(3), repeat=4))
    chosen = [vectors[i] for i in (0, 1, 3, 5)]
    zero = (0,)*5

    def conj(t):
        return (-t[0],) + tuple(-v % 3 for v in t[1:])

    def add(t, v):
        return (t[0]+v[0],) + tuple((a+b) % 3 for a, b in zip(t[1:], v[1:]))

    terms = [zero, zero] + [(1,)+v for v in chosen]
    square = Counter(add(u, conj(v)) for u in terms for v in terms)
    assert square[zero] == 8
    for v in vectors:
        u = (1,)+v
        assert square[conj(u)] + square[u] == 4*int(v in chosen)
    print("Formal character profiles checked:", len(vectors))


def sample_bias():
    # Descriptive only. With four classes, the limiting target is 1 on
    # selected classes and 0 outside. Neither limit is tested numerically.
    flags = sieve(30000)
    selected, probes = [1, 2, 3, 4], [1, 2, 3, 4, 5, 6, 8]
    total, moment, count = 0., [0.]*len(probes), 0
    for p in range(15001, 30001, 3):
        if not flags[p]:
            continue
        chi = cube_character(p)
        tr = jacobi_traces(chi)
        def trace(d):
            return -tr[chi[d]] / p**0.5
        # The Jacobi factor cancels in U(c) conjugate(U(d)).
        quadratic = sum(2 if chi[c] == chi[d] else -1
                        for c, d in product(selected, repeat=2)) / 8
        weight = 1 + sum(map(trace, selected))/2 + quadratic
        assert 0 <= weight <= 9
        count += 1
        total += weight
        for i, d in enumerate(probes):
            moment[i] += weight*trace(d)
    print("Sample split primes in (15000,30000]:", count)
    print("Mean V (floating point): %.5f" % (total/count))
    print("Mean V*T(d) for d =", probes, "(8 is a cube)")
    print(" ".join("%.5f" % (s/count) for s in moment))


def cube_full(n):
    # Build each possible prime factorization directly.
    flags = sieve(1 + isqrt(n))
    seq = [1]
    for p in range(2, len(flags)):
        if p**3 > n:
            break
        if flags[p]:
            for u in seq.copy():
                v = u*p**3
                while v <= n:
                    seq.append(v)
                    v *= p
    return sorted(seq)


def canonical(n):
    # Independent factorization via b^4 c^5 x^3 with bc squarefree.
    def sf(v):
        return all(v % (p*p) for p in range(2, isqrt(v)+1))
    seq = []
    b = 1
    while b**4 <= n:
        c = 1
        while (d := b**4*c**5) <= n:
            if gcd(b, c) == 1 and sf(b) and sf(c):
                x = 1
                while d*x**3 <= n:
                    seq.append(d*x**3)
                    x += 1
            c += 1
        b += 1
    return sorted(seq)


def finite_intervals(n=10**6):
    seq = cube_full(n)
    assert seq == canonical(n)
    mask = (1 << (n+1)) - 1
    bits = 1
    for _ in range(3):
        prev = bits
        for d in seq:
            bits |= (prev << d) & mask
    # Compare against a literal three-fold sum on a smaller range.
    small = [0] + [v for v in seq if v <= 5000]
    direct = {a+b+c for a, b, c in product(small, repeat=3) if a+b+c <= 5000}
    assert direct == {i for i in range(5001) if bits >> i & 1}
    hit = bytes((bits >> i & 1) for i in range(8))  # first packed byte
    data = bits.to_bytes((n+8)//8, "little")
    table = [bytes((b >> i & 1) for i in range(8)) for b in range(256)]
    covered = b"".join(map(table.__getitem__, data))[:n+1]
    assert covered[:8] == hit
    primes = sieve(n)
    print("Finite data for S_3, inclusive endpoints")
    print("range | represented | missing | missing primes | longest missing interval | primes inside")
    for lo, hi in [(1, 1000), (1001, 10000), (10001, 100000), (100001, n)]:
        cnt = covered.count(b"\1", lo, hi+1)
        miss = sum(primes[i] and not covered[i] for i in range(lo, hi+1))
        gap = max(re.compile(rb"\x00+").finditer(covered, lo, hi+1),
                  key=lambda r: r.end()-r.start())
        a, b = gap.span()
        print(f"{lo}-{hi} | {cnt} | {hi-lo+1-cnt} | {miss} | {a}-{b-1} | {sum(primes[a:b])}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local_tests()
    character_tests()
    sample_bias()
    finite_intervals()
