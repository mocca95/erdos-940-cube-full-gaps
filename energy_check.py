"""Finite tests for energy.tex. Standard Python 3.10+ with assertions enabled.

All multiplicity counts and all comparisons with the golden ratio use integers.
No random sampling or analytic bound is used as a correctness oracle.
"""
from array import array
from collections import Counter
from itertools import permutations, product
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run without -O so the cross-checks are enabled.")


def factors(n):
    assert n > 0
    p = 2
    while p*p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            yield p, e
        p += 1 if p == 2 else 2
    if n > 1:
        yield n, 1


def full(n, r=3):
    return n >= 1 and all(e >= r for p, e in factors(n))


def cube_full_sieve(limit):
    marked = bytearray(limit + 1)
    first = bytearray(b"\1") * (limit + 1)
    for p in range(2, limit+1):
        if not first[p]:
            continue
        if p*p <= limit:
            first[p*p::p] = b"\0" * ((limit-p*p)//p+1)
        p3 = p**3
        for n in range(p, limit+1, p):
            if n % p3:
                marked[n] = 1
    return [n for n in range(1, limit+1) if not marked[n]]


def triples(values, limit):
    """Count weakly sorted triples and use the exact permutation weights."""
    counts = array("I", [0]) * (limit+1)
    for i, a in enumerate(values):
        if a*3 > limit:
            break
        for j in range(i, len(values)):
            b = values[j]
            if a + 2*b > limit:
                break
            for k in range(j, len(values)):
                n = a + b + values[k]
                if n > limit:
                    break
                counts[n] += 1 if i == k else (3 if i == j or j == k else 6)
    return counts


def twice_m(n):
    exps = dict(factors(n))
    e = exps.pop(2, 0)
    if e in (0, 2, 3) or any(t < 3 for t in exps.values()):
        return 0
    b = 2**(1+(e-4)//6)
    for p, t in exps.items():
        b *= p**(t//6 - int(t % 6 in (1, 2)))
    return b


def dominant(n):
    # floor(tau*M) = floor((sqrt(5*(2M)^2) - 2M)/4)
    b = twice_m(n)
    return 6*((isqrt(5*b*b)-b)//4)


def rational_parameters(limit, allowed):
    """Enumerate all reduced positive parameters directly via divisibility.

    b1=n*a^6/q^6 integral implies q^6 divides n. Test membership of all
    entries independently. Permutations include the negative parameters.
    """
    by_n = Counter()
    seen = set()
    q = 2
    while q**6 <= limit:
        for a in range(1, q):
            if gcd(a, q) != 1 or a*a + a*q >= q*q:
                continue
            u, v = q*q+a*q-a*a, q*q-a*q-a*a
            assert 2*a**6 + u**3 + v**3 == 2*q**6
            for k in range(1, limit//q**6+1):
                if (k*u**3) % 2 or (k*v**3) % 2:
                    continue
                xyz = (k*a**6, k*u**3//2, k*v**3//2)
                if all(t in allowed for t in xyz):
                    assert sum(xyz) == k*q**6
                    for p in permutations(xyz):
                        assert p not in seen
                        seen.add(p)
                        by_n[sum(p)] += 1
        q += 1
    # If e=1 with no odd prime factors and n=2, M=1/2 produces no parameters.
    possible = allowed | {2*t for t in allowed if t % 2}
    assert set(by_n) <= possible
    for n in possible:
        if n <= limit:
            assert by_n[n] == dominant(n), (n, by_n[n], dominant(n))
    return by_n


def mahler_checks(limit):
    """Enumerate s=a/q via q^4|W, independently of the formula for J(W^3)."""
    tested = total = 0
    for w in range(1, limit+1):
        primes = dict(factors(w))
        three_j = 3**(1+(primes.pop(3, 0)-2)//4)
        for p, k in primes.items():
            three_j *= p**(k//4)
        expected = 0
        while 9*(expected+1)**3 < three_j**3:
            expected += 1
        q = 1
        unordered = set()
        while q**4 <= w:
            if w % q**4 == 0:
                for a in range(1, 2*q):
                    if a**3 >= 3*q**3 or gcd(a, q) != 1:
                        continue
                    if w*a**4 % (9*q**4) or w*a**3 % (3*q**3):
                        continue
                    x = w*a**4//(9*q**4)
                    y = w*a//q - x
                    z = w - w*a**3//(3*q**3)
                    assert min(x, y, z) > 0 and x**3+y**3+z**3 == w**3
                    assert len({x, y, z}) == 3
                    triple = tuple(sorted((x, y, z)))
                    assert triple not in unordered
                    unordered.add(triple)
            q += 1
        assert len(unordered) == expected
        tested += 1
        total += len(unordered)
    print("Mahler curve: cube targets tested and ordered triples", tested, 6*total)


def identity_checks():
    count = 0
    for q in range(1, 1001):
        assert twice_m(16*q**6) == 2*q
        for t in range(1, q//2+1):
            u, v = q*q+q*t-t*t, q*q-q*t-t*t
            assert v > 0
            assert 16*q**6 == 16*t**6 + 8*u**3 + 8*v**3
            count += 1
        for t in range(1, q//3+1):
            xyz = (9*t**4, q**4-9*q*t**3, 3*q**3*t-9*t**4)
            assert min(xyz) > 0 and sum(x**3 for x in xyz) == q**12
            count += 1
    print("identity and positivity checks:", count)


def denominator_checks(allowed, limit):
    pool = set(allowed)
    count = 0
    for d in (4, 5, 6, 7):
        denoms = {}
        q = 1
        while q**d <= limit:
            for a in allowed:
                n = a*q**d
                if n > limit:
                    break
                denoms.setdefault(n, []).append((q, a))
            q += 1
        for n, rows in denoms.items():
            for (q, a), (r, b) in product(rows, repeat=2):
                g = gcd(q, r)
                u, v, h = q//g, r//g, gcd(a, b)
                assert h in pool and n == (g*u*v)**d*h
                assert a == v**d*h and b == u**d*h
                count += 1
    print("denominator pair checks:", count)


def diagonal_form():
    """Track all triples in each complete root box, without truncating n."""
    print("x^3+2y^3+4z^3: B triples support singletons sum_R_squared maximum")
    for b in (10, 20, 40, 80, 160):
        cubes = [k**3 for k in range(1, b+1)]
        last = [4*c for c in cubes]
        counts = array("H", [0]) * (7*b**3 + 1)
        support = singles = energy = maximum = 0
        for x in cubes:
            for y in cubes:
                a = x + 2*y
                for z in last:
                    n = a + z
                    old = counts[n]
                    counts[n] = old+1
                    energy += 2*old+1
                    if old == 0:
                        support += 1
                        singles += 1
                    elif old == 1:
                        singles -= 1
                    if old >= maximum:
                        maximum = old+1
        assert support*energy >= b**6
        if b <= 20:
            check = Counter(x+2*y+4*z for x,y,z in product(cubes, repeat=3))
            assert all(counts[t] == k for t,k in check.items())
            assert sum(k*k for k in check.values()) == energy
            assert len(check) == support and sum(k == 1 for k in check.values()) == singles
        print(b, b**3, support, singles, energy, maximum)


def report(name, seq, limit):
    counts = triples(seq, limit)
    small = 5000
    brute = Counter(sum(p) for p in product([t for t in seq if t <= small], repeat=3))
    assert all(brute[n] == counts[n] for n in range(1, small+1))
    print(name, "alphabet:", len(seq))
    print("X support total sum_R_squared maximum first_max N>=6 N>=24 N>=60 N>=120")
    for x in [1000, 10000, 100000, 1000000, limit]:
        hist = Counter(counts[1:x+1])
        hi = max(hist)
        print(x, x-hist[0], sum(k*v for k,v in hist.items()),
              sum(k*k*v for k,v in hist.items()), hi, counts.index(hi),
              *(sum(v for k,v in hist.items() if k >= t) for t in [6, 24, 60, 120]))
    return counts


if __name__ == "__main__":
    limit = 2_000_000
    identity_checks()
    mahler_checks(50000)
    values = cube_full_sieve(limit)
    pool = set(values)
    assert all((n in pool) == full(n) for n in range(1, 100001))
    denominator_checks(values, limit)
    counts = report("cube-full", values, limit)
    by_n = rational_parameters(limit, pool)
    assert all(counts[n] >= k for n, k in by_n.items())
    print("dominant curve: targets and ordered triples", len(by_n), sum(by_n.values()))
    print("q n R(n) exact_curve_count")
    for q in range(2, 100):
        n = 16*q**6
        if n > limit:
            break
        print(q, n, counts[n], by_n[n])
    cubes = [x**3 for x in range(1, 1000) if x**3 <= limit]
    report("positive cubes", cubes, limit)
    diagonal_form()
