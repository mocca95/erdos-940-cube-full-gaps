"""Exact rational ideal tests used in profile.md, section 3.

Requires Python >= 3.10, SymPy 1.14.0. All the polynomials come from
the monic products themselves. All eliminations are over Q.
"""
import sympy as s

if not __debug__:
    raise RuntimeError("Run without -O so the checks are enabled.")

t, x, b, h, g, u, v, r, z, w = s.symbols("t x b h g u v r z w")


def shape(d, k):
    """Normalized raw coefficients m, and the necessary central relation."""
    f = s.Poly((t + (d-k))**k * (t-k)**(d-k), t)
    c = [f.nth(d-i) / s.binomial(d, i) for i in range(d+1)]
    assert c[1] == 0 and c[2] != 0 and ((c[3] == 0) == (2*k == d))
    m = [1, x, b, h*x+g]
    H, V = x*x-b, h*x+g-3*x*b+2*x**3
    d2 = H / (-c[2])
    if c[3] == 0:
        constraint = V
        d3 = 0
        assert all(c[j] == 0 for j in range(1, d+1, 2))
    else:
        constraint = V**2 - c[3]**2 * d2**3
        d3 = V/c[3]
    for j in range(4, d):
        central = c[j]*(d2**(j//2) if j%2 == 0 else d3*d2**((j-3)//2))
        lower = sum(s.binomial(j, i)*m[i]*(-x)**(j-i) for i in range(j))
        m.append(s.expand(central - lower))
    return m, s.expand(constraint)


def solve_linear(p, var):
    f = s.Poly(p, var)
    assert f.degree() == 1 and f.LC().is_Rational and f.LC() != 0
    return -f.nth(0)/f.LC()


def unit_system(equations, variables, charts, nonzero, name):
    """In every chart prove 1 belongs to the ideal including w*nonzero-1."""
    for chart in charts:
        args = [w]+[v0 for v0 in variables if v0 not in chart]
        system = [f.subs(chart).expand() for f in equations + [w*nonzero-1]]
        ideal = s.groebner(system, *args, order="grevlex", domain=s.QQ)
        assert list(ideal) == [s.Integer(1)], (name, chart, ideal)
        print(name, str(chart), "[1]", flush=True)


def same(d, k):
    m, e = shape(d, k)
    poly = x**3-u*x**2+v*x-r

    def rem(f, j):
        return s.Poly(s.rem(f, poly, x), x).nth(j)

    h0 = solve_linear(rem(m[4], 2), h)
    g0 = solve_linear(rem(m[5], 2).subs(h, h0), g)
    equations = [rem(m[j], 2) for j in range(6, d)] + [rem(e, j) for j in range(3)]
    equations = [f.subs(h, h0).subs(g, g0).expand() for f in equations]
    charts = [{u: 1}, {u: 0, v: 1}, {u: 0, v: 0, r: 1}]
    unit_system(equations, [r, v, b, u], charts, s.discriminant(poly, x),
                f"degree {d}, types {k},{k},{k}")


def mixed(k):
    m, e = shape(8, k)
    n, ell = shape(8, 9-k)
    poly = x**2-u*x+v
    equations = [(s.rem(m[j], poly, x)-n[j]).subs(x, z) for j in range(4, 8)]
    remainder = s.Poly(s.rem(e, poly, x), x)
    equations += [remainder.nth(0), remainder.nth(1), ell.subs(x, z)]
    if k == 4:
        sub = {h: solve_linear(remainder.nth(1), h), g: solve_linear(remainder.nth(0), g)}
    else:
        sub = {g: solve_linear(ell.subs(x, z), g)}
    equations = [f.subs(sub).expand() for f in equations]
    charts = [{z: 1}, {z: 0, u: 1}, {z: 0, u: 0, v: 1}]
    unit_system(equations, [j for j in [h, v, u, b, z] if j not in sub],
                charts, (u**2-4*v)*poly.subs(x, z), f"degree 8, types {k},{k},{9-k}")


if __name__ == "__main__":
    same(7, 4)
    same(8, 5)
    mixed(4)
    mixed(5)
