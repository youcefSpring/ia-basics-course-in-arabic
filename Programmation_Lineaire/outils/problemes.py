"""Tous les programmes linéaires du cours. verifie.py compare chaque résultat avec scipy."""
from simplexe import PL, N

M = N(0, 1)
X = lambda *k: [f"x_{i}" for i in k]
P = {}
# la boutique : lots de t-shirts et de mugs (gains en milliers de DA)
P["boutique"] = PL([[2, 1, 1, 0, 0], [2, 3, 0, 1, 0], [3, 1, 0, 0, 1]], [18, 42, 24], [3, 2, 0, 0, 0], [2, 3, 4], X(1, 2, 3, 4, 5))
# sans fin
P["infini"] = PL([[-1, 1, 1, 0], [1, -2, 0, 1]], [2, 2], [1, 1, 0, 0], [2, 3], X(1, 2, 3, 4))
# les serveurs : min 2x1 + 3x2, x1+x2>=4, x1+3x2>=6
P["serveurs_M"] = PL([[1, 1, -1, 0, 1, 0], [1, 3, 0, -1, 0, 1]], [4, 6], [-2, -3, 0, 0, -M, -M], [4, 5], X(1, 2, 3, 4, 5, 6))
P["phase1"] = PL([[1, 1, -1, 0, 1, 0], [1, 3, 0, -1, 0, 1]], [4, 6], [0, 0, 0, 0, -1, -1], [4, 5], X(1, 2, 3, 4, 5, 6))
_t = P["phase1"].H[-1]
_o = sorted(range(2), key=lambda i: _t["B"][i])
P["phase2"] = PL([_t["A"][i][:4] for i in range(2)], _t["b"], [-2, -3, 0, 0], _t["B"], X(1, 2, 3, 4))
P["serveurs_D"] = PL([[-1, -1, 1, 0], [-1, -3, 0, 1]], [-4, -6], [-2, -3, 0, 0], [2, 3], X(1, 2, 3, 4), "dual")
# impossible : x1 + x2 <= 2 et x1 + x2 >= 3
P["vide_1"] = PL([[1, 1, 1, 0, 0], [1, 1, 0, -1, 1]], [2, 3], [0, 0, 0, 0, -1], [2, 4], X(1, 2, 3, 4, 5))
P["vide_D"] = PL([[1, 1, 1, 0], [-1, -1, 0, 1]], [2, -3], [-1, -1, 0, 0], [2, 3], X(1, 2, 3, 4), "dual")
# exercices
P["ex_simplexe"] = PL([[1, 1, 1, 0], [1, 3, 0, 1]], [6, 12], [2, 4, 0, 0], [2, 3], X(1, 2, 3, 4))
P["ex_trois"] = PL([[1, 1, 1, 1, 0], [2, 1, 0, 0, 1]], [10, 8], [3, 2, 1, 0, 0], [3, 4], X(1, 2, 3, 4, 5))
P["ex_phase1"] = PL([[1, 1, 1, 0, 0], [1, 0, 0, -1, 1]], [5, 2], [0, 0, 0, 0, -1], [2, 4], X(1, 2, 3, 4, 5))
_t = P["ex_phase1"].H[-1]
P["ex_phase2"] = PL([l[:4] for l in _t["A"]], _t["b"], [1, 3, 0, 0], _t["B"], X(1, 2, 3, 4))
P["ex_dual"] = PL([[-2, -1, 1, 0], [-1, -2, 0, 1]], [-6, -6], [-4, -3, 0, 0], [2, 3], X(1, 2, 3, 4), "dual")
# dual sans base de départ : contrainte artificielle x1 + x2 + x0 = M ; max 2x1 + x2, x1 + x2 <= 5, x1 >= 2
P["artif"] = PL([[1, 1, 1, 0, 0], [-1, 0, 0, 1, 0], [1, 1, 0, 0, 1]], [5, -2, M], [2, 1, 0, 0, 0], [2, 3, 4], X(1, 2, 3, 4) + ["x_0"], "dual", (2, 0))
# reprise : l'impression passe de 18 à 22 heures ; on repart du dernier tableau de la boutique
_p, _t = P["boutique"], P["boutique"].H[-1]
_inv = [[_t["A"][i][j] for j in (2, 3, 4)] for i in range(3)]
P["reprise"] = PL(_t["A"], [sum((l[k] * v for k, v in enumerate((22, 42, 24))), N()) for l in _inv], _p.c, _t["B"], _p.noms, "dual")


def reprise(p, b):
    """Le dernier tableau de p, avec de nouveaux nombres de droite b (les écarts sont les dernières colonnes)."""
    t, m = p.H[-1], len(b)
    q = len(p.c) - m
    return PL(t["A"], [sum((t["A"][i][q + k] * b[k] for k in range(m)), N()) for i in range(m)], p.c, t["B"], p.noms, "dual")


# séries d'exercices
P["s3a"] = PL([[6, 4, 1, 0], [1, 2, 0, 1]], [24, 6], [5, 4, 0, 0], [2, 3], X(1, 2, 3, 4))
P["s3b"] = PL([[1, 1, 1, 1, 0], [2, 1, 0, 0, 1]], [8, 10], [5, 4, 3, 0, 0], [3, 4], X(1, 2, 3, 4, 5))
P["s3c"] = PL([[1, 1, 0, 1], [1, 0, 1, 0]], [6, 4], [3, 2, 0, -M], [3, 2], X(1, 2, 3, 4))
P["s3d1"] = PL([[2, 1, -1, 0, 1, 0], [1, 2, 0, -1, 0, 1]], [8, 7], [0, 0, 0, 0, -1, -1], [4, 5], X(1, 2, 3, 4, 5, 6))
_t = P["s3d1"].H[-1]
P["s3d2"] = PL([l[:4] for l in _t["A"]], _t["b"], [-3, -2, 0, 0], _t["B"], X(1, 2, 3, 4))
P["s4a"] = PL([[-1, -1, 1, 0], [-2, -1, 0, 1]], [-5, -8], [-3, -2, 0, 0], [2, 3], X(1, 2, 3, 4), "dual")
P["s4b"] = reprise(P["s3a"], [24, 14])
P["s4c"] = PL([[1, 1, 1, 0, 0], [0, -1, 0, 1, 0], [1, 1, 0, 0, 1]], [6, -1, M], [1, 2, 0, 0, 0], [2, 3, 4], X(1, 2, 3, 4) + ["x_0"], "dual", (2, 1))
P["exam"] = PL([[2, 1, 1, 0], [1, 1, 0, 1]], [10, 7], [4, 3, 0, 0], [2, 3], X(1, 2, 3, 4))
P["exam_r"] = reprise(P["exam"], [10, 12])
for _k in ("phase1", "vide_1", "ex_phase1", "s3d1"):       # en phase 1, l'objectif s'appelle P
    P[_k].obj = "P"
if __name__ == "__main__":
    for k, p in P.items():
        print(k, p.fin, len(p.H), "tableaux", p.point(-1), "Z =", p.H[-1]["Z"], "|", [str(t["Z"]) for t in p.H])
