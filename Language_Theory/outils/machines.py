"""Les machines du cours : automates, grammaires, automates à pile, machines de Turing.
Chaque exemple du livre est vérifié ici sur TOUS les mots courts (voir verifie.py)."""
from itertools import product

EPS = "ε"


def mots(alphabet, n):
    for k in range(n + 1):
        for t in product(alphabet, repeat=k):
            yield "".join(t)


class Auto:
    """Automate fini. trans : liste (état, lettre ou ε, état). init : un état ou une liste."""

    def __init__(self, alphabet, init, finals, trans):
        self.alph, self.finals = alphabet, set(finals)
        self.init = [init] if isinstance(init, str) else list(init)
        self.trans = [(p, x, q) for p, l, q in trans for x in ([l] if l == EPS else l.split(","))]
        self.etats = []
        for e in self.init + [z for p, _, q in self.trans for z in (p, q)] + sorted(self.finals):
            if e not in self.etats:
                self.etats.append(e)

    def d(self, p, x):
        return [q for a, l, q in self.trans if a == p and l == x]

    def cloture(self, ens):
        pile, vu = list(ens), set(ens)
        while pile:
            for q in self.d(pile.pop(), EPS):
                if q not in vu:
                    vu.add(q)
                    pile.append(q)
        return frozenset(vu)

    def pas(self, ens, x):
        return self.cloture({q for p in ens for q in self.d(p, x)})

    def accepte(self, m):
        e = self.cloture(self.init)
        for x in m:
            e = self.pas(e, x)
        return bool(e & self.finals)

    def trace(self, m):
        """AFD : liste des états traversés (s'arrête si bloqué)."""
        e = [self.init[0]]
        for x in m:
            s = self.d(e[-1], x)
            if not s:
                break
            e.append(s[0])
        return e

    def deterministe(self):
        return len(self.init) == 1 and all(l != EPS for _, l, _ in self.trans) and all(len(self.d(p, x)) <= 1 for p in self.etats for x in self.alph)

    def complet(self):
        return all(self.d(p, x) for p in self.etats for x in self.alph)

    def complete(self, puits="P"):
        if self.complet():
            return self
        t = self.trans + [(p, x, puits) for p in self.etats + [puits] for x in self.alph if p == puits or not self.d(p, x)]
        return Auto(self.alph, self.init, self.finals, t)

    def determinise(self, nom=None):
        """(automate déterministe, lignes de la table dans l'ordre de découverte)."""
        nom = nom or (lambda s: "{" + ",".join(sorted(s)) + "}" if s else "∅")
        d0 = self.cloture(self.init)
        file, vus, t, lignes = [d0], [d0], [], []
        while file:
            e = file.pop(0)
            l = []
            for x in self.alph:
                f = self.pas(e, x)
                l.append(nom(f))
                t.append((nom(e), x, nom(f)))
                if f not in vus:
                    vus.append(f)
                    file.append(f)
            lignes.append((nom(e), l, bool(e & self.finals)))
        return Auto(self.alph, nom(d0), [nom(e) for e in vus if e & self.finals], t), lignes

    def accessibles(self):
        vu, pile = set(self.init), list(self.init)
        while pile:
            p = pile.pop()
            for a, _, q in self.trans:
                if a == p and q not in vu:
                    vu.add(q)
                    pile.append(q)
        return vu

    def moore(self):
        """Partitions successives (états accessibles, automate complet)."""
        acc = [e for e in self.etats if e in self.accessibles()]
        cl = {e: int(e in self.finals) for e in acc}
        etapes = []
        while True:
            etapes.append(sorted((sorted(e for e in acc if cl[e] == k) for k in set(cl.values()))))
            sig = {e: (cl[e], *[cl[self.d(e, x)[0]] for x in self.alph]) for e in acc}
            num = {s: i for i, s in enumerate(dict.fromkeys(sig[e] for e in acc))}
            nv = {e: num[sig[e]] for e in acc}
            if len(set(nv.values())) == len(set(cl.values())):
                return etapes
            cl = nv


class Gram:
    """Grammaire hors contexte : texte « S -> aSb | ε ». Majuscule (avec ' possible) = non-terminal."""

    def __init__(self, texte):
        self.r, self.ax = {}, None
        for l in texte.strip().split("\n"):
            g, d = [x.strip() for x in l.split("->")]
            self.ax = self.ax or g
            self.r.setdefault(g, []).extend(self.coupe(x.strip()) for x in d.split("|"))

    @staticmethod
    def coupe(s):
        out = []
        for c in s.replace(" ", ""):
            if c == "'" or c.isdigit() and out and out[-1][0].isupper():
                out[-1] += c
            elif c != EPS:
                out.append(c)
        return tuple(out)

    def langage(self, n, depuis=None):
        L = {A: set() for A in self.r}
        change = True
        while change:
            change = False
            for A, ps in self.r.items():
                for p in ps:
                    deb = {""}
                    for s in p:
                        fin = L.get(s, set()) if s in self.r or s[0].isupper() else {s}
                        deb = {u + v for u in deb for v in fin if len(u + v) <= n}
                    if not deb <= L[A]:
                        L[A] |= deb
                        change = True
        return L[depuis or self.ax]


def reecriture(regles, axiome, n):
    """Grammaire générale (types 0 et 1 croissants) : mots terminaux de longueur <= n."""
    vus, pile = {axiome}, [axiome]
    while pile:
        m = pile.pop()
        for g, d in regles:
            i = m.find(g)
            while i >= 0:
                x = m[:i] + d + m[i + len(g):]
                if len(x) <= n and x not in vus:
                    vus.add(x)
                    pile.append(x)
                i = m.find(g, i + 1)
    return {m for m in vus if m == m.lower()}


class Pile:
    """Automate à pile. trans : (p, lettre ou ε, sommet, q, γ). Le sommet est à GAUCHE. mode : 'final' ou 'vide'."""

    def __init__(self, init, fond, finals, trans, mode="final"):
        self.init, self.fond, self.finals, self.trans, self.mode = init, fond, set(finals), trans, mode

    def suite(self, c):
        q, m, g = c
        for p, x, s, r, y in self.trans:
            if p == q and g[:1] == s and (x == EPS or m[:1] == x):
                yield (r, m if x == EPS else m[1:], ("" if y == EPS else y) + g[1:])

    def fin(self, c):
        return c[1] == "" and (c[0] in self.finals if self.mode == "final" else c[2] == "")

    def calcul(self, m, borne=4000):
        """Un calcul acceptant (liste de configurations), ou None."""
        d = (self.init, m, self.fond)
        file, pere = [d], {d: None}
        while file and len(pere) < borne:
            c = file.pop(0)
            if self.fin(c):
                ch = []
                while c:
                    ch.append(c)
                    c = pere[c]
                return ch[::-1]
            for s in self.suite(c):
                if s not in pere and len(s[2]) <= 2 * len(m) + 4:
                    pere[s] = c
                    file.append(s)
        return None

    def bloque(self, m):
        """AP déterministe : le calcul jusqu'au blocage."""
        c, ch = (self.init, m, self.fond), []
        while c:
            ch.append(c)
            c = next(iter(self.suite(c)), None)
        return ch


class Turing:
    """trans : {(q, lu): (q', écrit, 'D'|'G'|'S')}. Blanc : □"""

    def __init__(self, init, finals, trans):
        self.init, self.finals, self.trans = init, set(finals), trans

    def calcul(self, m, borne=2000):
        """[(état, ruban, position)], puis True (accepté) ou False (bloqué) ou None (borne)."""
        r, i, q, ch = list(m) or ["□"], 0, self.init, []
        for _ in range(borne):
            ch.append((q, "".join(r), i))
            if q in self.finals:
                return ch, True
            t = self.trans.get((q, r[i]))
            if not t:
                return ch, False
            q, r[i], s = t
            i += {"D": 1, "G": -1, "S": 0}[s]
            if i < 0:
                r.insert(0, "□")
                i = 0
            if i == len(r):
                r.append("□")
        return ch, None
