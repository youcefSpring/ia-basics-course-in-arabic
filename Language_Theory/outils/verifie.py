#!/usr/bin/env python3
"""Vérifie TOUS les exemples du livre sur tous les mots courts. Aucune erreur = livre juste."""
import re
import sys
sys.dont_write_bytecode = True
from exemples import AF, AP, MT
from machines import Gram, mots, reecriture

nb = 0


def ok(c, m):
    global nb
    nb += 1
    assert c, m


def meme(f, g, alph, n, nom):
    for m in mots(alph, n):
        ok(bool(f(m)) == bool(g(m)), (nom, m))


af = lambda k: AF[k][0].accepte
R = lambda e: (lambda m: re.fullmatch(e, m))
anbn = lambda m, k=0: len(m) % 2 == 0 and m == "a" * (len(m) // 2) + "b" * (len(m) // 2) and len(m) // 2 >= k
C = {
 "pair_a": lambda m: m.count("a") % 2 == 0, "fin_ab": lambda m: m.endswith("ab"), "contient_aa": lambda m: "aa" in m,
 "mult3": lambda m: int(m or "0", 2) % 3 == 0, "ident": R("l[lc]*"), "ab_etoile": R("ab*"), "ab_etoile_complet": R("ab*"), "ab_etoile_compl": lambda m: not re.fullmatch("ab*", m),
 "afn_fin_ab": lambda m: m.endswith("ab"), "afd_fin_ab": lambda m: m.endswith("ab"), "afn_avant": R("[ab]*a[ab]"), "afd_avant": R("[ab]*a[ab]"),
 "afn_eps": R("a*b*"), "afd_eps": R("a*b*"), "impair_b": lambda m: m.count("b") % 2 == 1, "produit": lambda m: m.count("a") % 2 == 0 and m.count("b") % 2 == 1,
 "gram_aut": R("a*bb*"), "ex4_b": lambda m: "aba" in m, "ex4_long": lambda m: len(m) % 3 == 0, "ex4_afn": R("aa*bb*"), "ex4_afd": R("aa*bb*"),
 "thompson": R("a[bc]*"), "thompson_afd": R("a[bc]*"), "thompson_min": R("a[bc]*"), "arden2": R("a*ba*"), "etoile": R("ab(ab)*c"), "ex5_kleene": R("(ab)*"),
 "min6": lambda m: m.endswith("abb"), "min6_ok": lambda m: m.endswith("abb"), "min_b": R("[ab]b*a[ab]*"), "min_b_ok": R("[ab]b*a[ab]*"),
 "tourniquet": lambda m: m.endswith("p"), "ex6": R("[ab][ab]*a"), "ex6_ok": R("[ab][ab]*a")}
for k, (a, _, _) in AF.items():
    if C[k]:
        meme(a.accepte, C[k], a.alph, 9 if len(a.alph) == 2 else 7, k)
    d, _ = a.determinise()
    meme(a.accepte, d.accepte, a.alph, 7, k + " déterminisé")
meme(R("(b|ab*a)*"), af("pair_a"), "ab", 10, "Arden 1")
print("moore min6", AF["min6"][0].moore()); print("moore min_b", AF["min_b"][0].moore()); print("moore ex6", AF["ex6"][0].moore())

# automates à pile
def bien(m):
    n = 0
    for x in m:
        n += 1 if x == "(" else -1
        if n < 0:
            return False
    return n == 0
PREF = Gram("E -> +EE | n").langage(7)
P = {"ap_anbn": ("ab", 9, lambda m: anbn(m, 1)), "ap_paren": ("()", 10, bien), "ap_wcw": ("abc", 7, lambda m: m.count("c") == 1 and m == m[::-1]), "ap_ww": ("ab", 8, lambda m: len(m) % 2 == 0 and m == m[::-1]),
     "ap_vide": ("ab", 9, lambda m: anbn(m, 1)), "ap_gram": ("ab", 8, anbn), "ap_prefixe": ("+n", 7, lambda m: m in PREF), "ap_a2b": ("ab", 9, lambda m: any(m == "a" * k + "b" * 2 * k for k in range(1, 5)))}
for k, (al, n, f) in P.items():
    meme(lambda m: AP[k][0].calcul(m) is not None, f, al, n, k)

# machines de Turing
r = lambda k, m: MT[k][0].calcul(m)
for m in mots("01", 7):
    ch, a = r("mt_inverse", m)
    ok(a and ch[-1][1].strip("□") == m.translate(str.maketrans("01", "10")), m)
    if m:
        ch, a = r("mt_plus1", m)
        ok(a and int(ch[-1][1].strip("□"), 2) == int(m, 2) + 1, m)
meme(lambda m: r("mt_anbn", m)[1], lambda m: anbn(m, 1), "ab", 9, "mt_anbn")
meme(lambda m: r("mt_anbncn", m)[1], lambda m: any(m == "a" * k + "b" * k + "c" * k for k in range(1, 4)), "abc", 9, "mt_anbncn")
meme(lambda m: r("mt_pair", m)[1], lambda m: len(m) % 2 == 0, "a", 9, "mt_pair")

# grammaires : (texte, alphabet, longueur, langage attendu)
def eg(t, al, n, f):
    ok(Gram(t).langage(n) == {m for m in mots(al, n) if f(m)}, t)
def meme_g(t1, t2, n, sauf_eps=False):
    a, b = Gram(t1).langage(n), Gram(t2).langage(n)
    ok(a - {""} == b - {""} if sauf_eps else a == b, (t1, t2, sorted(a ^ b)[:5]))
G = {}
exec(open(__file__.replace("verifie.py", "grammaires.py"), encoding="utf-8").read())
CS = [("S", "aSBC"), ("S", "aBC"), ("CB", "BC"), ("aB", "ab"), ("bB", "bb"), ("bC", "bc"), ("cC", "cc")]
ok(reecriture(CS, "S", 9) == {"abc", "aabbcc", "aaabbbccc"}, "type 1")
print(f"{nb} vérifications, aucune erreur")
