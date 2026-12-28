"""Contrôle : chaque PL du cours est résolu une deuxième fois par scipy ; chaque tableau est relu."""
import sys
sys.dont_write_bytecode = True
from scipy.optimize import linprog
from problemes import P
from simplexe import n

GM = 10 ** 6          # valeur donnée à M pour la comparaison
num = lambda v: float(n(v).a + GM * n(v).k)
nt = 0
for k, p in P.items():
    r = linprog([-num(c) for c in p.c], A_eq=[[num(v) for v in l] for l in p.A], b_eq=[num(v) for v in p.b], method="highs")
    if p.fin == "optimal":
        assert r.status == 0 and abs(-r.fun - num(p.H[-1]["Z"])) < 1e-6 * max(1, abs(r.fun)), k
    else:
        assert r.status == {"non borné": 3, "impossible": 2}[p.fin] or (r.status == 4 and p.fin == "non borné"), (k, r.status)
    for i, t in enumerate(p.H):       # A x = b, x base, Z = c x, E = 0 sur la base
        x = p.x(i)
        for l, b in zip(p.A, p.b):
            assert sum((a * v if n(v).k else v * a for a, v in zip(l, x)), n(0)) == b, (k, i)
        assert sum((c * v if not n(c).k else v * c for c, v in zip(p.c, x)), n(0)) == t["Z"]
        assert all(t["E"][j] == 0 for j in t["B"])
        nt += 1
print(len(P), "problèmes comparés avec scipy,", nt, "tableaux relus : tout est juste")
