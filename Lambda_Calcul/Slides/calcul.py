"""Le moteur de calcul des diapos : lit un terme, fait UN pas, dit ce qui change, et refuse un pas faux.

Le réducteur du cours (../verification/lam.py) est réutilisé : mêmes classes V, L, A, même substitution.
Un terme s'écrit comme dans le cours :  (λx y. y x) a (λz. z)
  NOM en majuscules = abréviation (DEF) ; 0, 1, 2 = entiers de Church ; #5 = le nombre 5 de tous les jours ;
  {M | x := N} = substitution M[x := N]."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "verification"))
import lam  # noqa: E402
from lam import V, L, A  # noqa: E402


class Faux(SystemExit):
    """Un pas ou une affirmation est faux : la construction s'arrête."""


def affirme(ok, quoi):
    COMPTE["affirmations"] += 1
    if not ok:
        raise Faux(f"FAUX : {quoi}")


COMPTE = dict(affirmations=0, pas=0, reductions=0, lignes=0, types=0)
JOURNAL = []                    # (titre, [termes]) : relu par verifie.py

# mêmes définitions que le cours (chapitres 3 et 4)
DEF = dict(I="λx. x", K="λx y. x", S="λx y z. x z (y z)", TRUE="λx y. x", FALSE="λx y. y", IF="λb t e. b t e",
           NOT="λb. b FALSE TRUE", AND="λp q. p q FALSE", OR="λp q. p TRUE q", XOR="λp q. p (NOT q) q",
           PAIR="λa b f. f a b", FST="λp. p TRUE", SND="λp. p FALSE",
           SUCC="λn f x. f (n f x)", PLUS="λm n f x. m f (n f x)", MULT="λm n f. m (n f)",
           ISZERO="λn. n (λz. FALSE) TRUE", PRED="λn f x. n (λg h. h (g f)) (λu. x) (λu. u)", EVEN="λn. n NOT TRUE",
           Y="λf. (λx. f (x x)) (λx. f (x x))", G="λr n. IF (ISZERO n) 1 (MULT n (r (PRED n)))", FACT="Y G")


def church(n):
    return "λf x. " + "f (" * (n - 1) + ("f x" if n else "x") + ")" * (n - 1)


class Sub:
    """M[x := N], pas encore calculée."""
    def __init__(s, t, x, n):
        s.t, s.x, s.n = t, x, n


# ------------------------------------------------------------------ lire
TOK = re.compile(r"\s*(λ|:=|[.(){}|+]|#?\d+|[A-Za-z]+'*)")


def lire(s):
    t, i = [], 0
    s = s.strip()
    while i < len(s):
        m = TOK.match(s, i)
        if not m:
            raise Faux(f"terme illisible : {s!r} vers {s[i:]!r}")
        t.append(m[1])
        i = m.end()
    p = [0]
    voir = lambda: t[p[0]] if p[0] < len(t) else None

    def prend(x=None):
        c = voir()
        if c is None or (x and c != x):
            raise Faux(f"terme mal écrit : {s!r} (attendu {x})")
        p[0] += 1
        return c

    def terme():
        g = appli()
        while voir() == "+":
            prend()
            g = A(A(V("+"), g), appli())
        return g

    def appli():
        f = None
        while voir() not in (None, ")", "}", "|", "+"):
            if voir() == "λ":
                prend()
                vs = []
                while voir() != ".":
                    vs.append(prend())
                prend(".")
                x = terme()
                for v in reversed(vs):
                    x = L(v, x)
            elif voir() == "(":
                prend()
                x = terme()
                prend(")")
            elif voir() == "{":
                prend()
                m = terme()
                prend("|")
                v = prend()
                prend(":=")
                x = Sub(m, v, terme())
                prend("}")
            else:
                x = V(prend())
            f = x if f is None else A(f, x)
        if f is None:
            raise Faux(f"terme vide dans {s!r}")
        return f
    r = terme()
    if voir() is not None:
        raise Faux(f"terme mal fermé : {s!r}")
    return r


def plus(t):
    """x + y -> (x, y)"""
    return (t.f.a, t.a) if isinstance(t, A) and isinstance(t.f, A) and isinstance(t.f.f, V) and t.f.f.n == "+" else None


def ecrit(t):
    """Texte simple, avec le moins de parenthèses possible (conventions du cours)."""
    if isinstance(t, V):
        return t.n
    if isinstance(t, Sub):
        return "{" + f"{ecrit(t.t)} | {t.x} := {ecrit(t.n)}" + "}"
    if isinstance(t, L):
        vs, b = [t.v], t.b
        while isinstance(b, L):
            vs.append(b.v)
            b = b.b
        return "λ" + " ".join(vs) + ". " + ecrit(b)
    par = lambda z: f"({ecrit(z)})"
    if plus(t):
        x, y = plus(t)
        return (par(x) if isinstance(x, L) else ecrit(x)) + " + " + (par(y) if isinstance(y, L) or plus(y) else ecrit(y))
    return (par(t.f) if isinstance(t.f, L) or plus(t.f) else ecrit(t.f)) + " " + (ecrit(t.a) if isinstance(t.a, (V, Sub)) else par(t.a))


# ------------------------------------------------------------------ écrire en LaTeX, avec des couleurs
GREC = {"α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "σ": r"\sigma", "τ": r"\tau"}


def nom_tex(n, defs=DEF):
    if n.isdigit():
        return rf"\cn{{{n}}}"
    if n[0] == "#":
        return n[1:]
    if n in DEF and n != "G":
        return rf"\comb{{{n}}}"
    return n


def tex(t, m=None, toutes=False):
    """m : {id(nœud) ou (id(nœud), 'v'): macro} ; toutes : toutes les parenthèses."""
    m = m or {}
    t = lire(t) if isinstance(t, str) else t
    col = lambda k, s: rf"\{m[k]}{{{s}}}" if k in m else s

    def f(t):
        return col(id(t), g(t))

    def par(z):
        return col(id(z), "(" + g(z) + ")")

    def g(t):
        if isinstance(t, V):
            return nom_tex(t.n)
        if isinstance(t, Sub):
            c = f(t.t) if isinstance(t.t, V) else par(t.t)
            return rf"{c}\,\cro{{{t.x}}}{{{f(t.n)}}}"
        if isinstance(t, L):
            if toutes:
                return rf"\lambda {t.v}.\,{f(t.b) if isinstance(t.b, V) else par(t.b)}"
            s, b = [], t
            while True:
                s.append(col((id(b), "v"), b.v))
                if not isinstance(b.b, L) or id(b.b) in m:
                    break
                b = b.b
            un = (id(t), "v") in m              # le λ utilisé est coloré avec sa variable
            return (rf"\{m[(id(t), 'v')]}{{\lambda}}" if un else r"\lambda ") + r"\,".join(s) + r".\," + f(b.b)
        if plus(t):
            x, y = plus(t)
            return (par(x) if isinstance(x, L) else f(x)) + " + " + (par(y) if isinstance(y, L) or plus(y) else f(y))
        ouvre = isinstance(t.f, L) or plus(t.f) or (toutes and isinstance(t.f, A))
        return (par(t.f) if ouvre else f(t.f)) + r"\ " + (f(t.a) if isinstance(t.a, (V, Sub)) else par(t.a))
    return f(t)


# ------------------------------------------------------------------ se déplacer
def lieux(t, p=()):
    """Tous les sous-termes, de l'extérieur vers l'intérieur, de gauche à droite."""
    yield p, t
    for c in ("f", "a") if isinstance(t, A) else ("b",) if isinstance(t, L) else ():
        yield from lieux(getattr(t, c), p + (c,))


def pose(t, p, n):
    if not p:
        return n
    if isinstance(t, L):
        return L(t.v, pose(t.b, p[1:], n))
    return A(pose(t.f, p[1:], n), t.a) if p[0] == "f" else A(t.f, pose(t.a, p[1:], n))


def copie(t):
    return V(t.n) if isinstance(t, V) else L(t.v, copie(t.b)) if isinstance(t, L) else A(copie(t.f), copie(t.a))


est_redex = lambda t: isinstance(t, A) and isinstance(t.f, L)
redex = lambda t: [p for p, n in lieux(lire(t) if isinstance(t, str) else t) if est_redex(n)]
VL = lambda t: {x for x in lam.fv(evalue(lire(t) if isinstance(t, str) else t)) if x not in DEF and not x.isdigit()}


def occurrences(t, x):
    """Les x libres de t."""
    if isinstance(t, V):
        return [t] if t.n == x else []
    if isinstance(t, L):
        return [] if t.v == x else occurrences(t.b, x)
    return occurrences(t.f, x) + occurrences(t.a, x)


def capture(t, x, n):
    """Un λ de t capturerait-il une variable libre de n ?"""
    if isinstance(t, V) or not occurrences(t, x):
        return False
    if isinstance(t, L):
        return t.v in lam.fv(n) or capture(t.b, x, n)
    return capture(t.f, x, n) or capture(t.a, x, n)


def met(t, x, n, neufs):
    """Remplace les x libres par des copies de n (notées dans neufs, pour les colorer)."""
    if isinstance(t, V):
        if t.n != x:
            return V(t.n)
        c = copie(n)
        neufs.append(c)
        return c
    if isinstance(t, L):
        return L(t.v, copie(t.b) if t.v == x else met(t.b, x, n, neufs))
    return A(met(t.f, x, n, neufs), met(t.a, x, n, neufs))


def evalue(t):
    """Calcule les substitutions écrites {M | x := N} (avec renommage si besoin : lam.subst)."""
    if isinstance(t, Sub):
        return lam.subst(evalue(t.t), t.x, evalue(t.n))
    if isinstance(t, L):
        return L(t.v, evalue(t.b))
    if isinstance(t, A):
        return A(evalue(t.f), evalue(t.a))
    return t


def deplie(t, defs=None):
    """Remplace tous les noms par leur définition."""
    d = {**DEF, **(defs or {})}
    t = evalue(lire(t) if isinstance(t, str) else t)

    def f(t):
        if isinstance(t, V):
            return f(lire(church(int(t.n)))) if t.n.isdigit() else f(lire(d[t.n])) if t.n in d else t
        return L(t.v, f(t.b)) if isinstance(t, L) else A(f(t.f), f(t.a))
    return f(t)


def _db(t, env=()):
    """Écriture sans noms de variables liées (indices) : deux termes α-équivalents deviennent égaux."""
    if isinstance(t, V):
        return ("l", env.index(t.n)) if t.n in env else ("v", t.n)
    if isinstance(t, L):
        return ("λ", _db(t.b, (t.v,) + env))
    return ("@", _db(t.f, env), _db(t.a, env))


def alpha(a, b, defs=None):
    return _db(deplie(a, defs)) == _db(deplie(b, defs))


def forme_normale(t, defs=None, maxi=3000):
    """(forme normale, nombre d'étapes β) en stratégie normale, avec le réducteur du cours ; None si trop long."""
    return lam.nf(deplie(t, defs), maxi)


# ------------------------------------------------------------------ un pas
def applicatif(t):
    """Le rédex choisi par la stratégie applicative : le plus à gauche parmi les plus à l'intérieur."""
    for p, n in lieux(t):
        if est_redex(n) and not redex(n.f) and not redex(n.a):
            return p
    return None


def pas(op, avant, apres, defs=None, strat=None):
    """Vérifie un pas et dit ce qui change. Renvoie dict(m0, m1, après, ...) ou s'arrête."""
    d = {**DEF, **(defs or {})}
    t, but = lire(avant) if isinstance(avant, str) else avant, ecrit(lire(apres))
    COMPTE["pas"] += 1
    if op == "β":
        for p, r in lieux(t):
            if not est_redex(r):
                continue
            x, B, N, neufs = r.f.v, r.f.b, r.a, []
            n = pose(t, p, met(B, x, N, neufs))
            if ecrit(n) != but:
                continue
            if capture(B, x, N):
                raise Faux(f"CAPTURE : {ecrit(t)} -> {but} : renommer d'abord")
            if strat == "normale" and p != redex(t)[0] or strat == "applicative" and p != applicatif(t):
                raise Faux(f"ce n'est pas le rédex de la stratégie {strat} : {ecrit(t)}")
            # contrôle indépendant avec la substitution du cours
            if ecrit(pose(t, p, lam.subst(B, x, N))) != but:
                raise Faux(f"désaccord avec lam.py : {ecrit(t)} -> {but}")
            occ = occurrences(B, x)
            m0 = {id(r): "rdx", (id(r.f), "v"): "cle", id(N): "argu", **{id(o): "cle" for o in occ}}
            return dict(op=op, t=t, n=n, m0=m0, m1={id(c): "argu" for c in neufs}, x=x, N=N, k=len(occ))
    elif op == "δ":                       # un nom -> sa définition
        for p, r in lieux(t):
            if isinstance(r, V) and (r.n in d or r.n.isdigit()):
                D = lire(d[r.n] if r.n in d else church(int(r.n)))
                n = pose(t, p, D)
                if ecrit(n) == but:
                    return dict(op=op, t=t, n=n, m0={id(r): "nomme"}, m1={id(D): "nomme"}, x=r.n, N=D)
    elif op == "=":                       # une définition -> son nom
        n = lire(apres)
        for p, r in lieux(n):
            if isinstance(r, V) and (r.n in d or r.n.isdigit()):
                D = lire(d[r.n] if r.n in d else church(int(r.n)))
                for q, s in lieux(t):
                    if p == q and _db(s) == _db(D) and ecrit(pose(t, q, V(r.n))) == but:
                        return dict(op=op, t=t, n=n, m0={id(s): "nomme"}, m1={id(r): "nomme"}, x=r.n, N=s)
    elif op == "α":                       # renommer un λ
        for p, r in lieux(t):
            if isinstance(r, L):
                for y in sorted(set(re.findall(r"[a-z]+'*", but))):
                    neufs = []
                    if y == r.v or y in lam.fv(r.b) or capture(r.b, r.v, V(y)):
                        continue
                    R = L(y, met(r.b, r.v, V(y), neufs))
                    n = pose(t, p, R)
                    if ecrit(n) == but:
                        occ = occurrences(r.b, r.v)
                        if _db(evalue(t)) != _db(n):
                            raise Faux(f"pas α-équivalents : {ecrit(t)} et {but}")
                        return dict(op=op, t=t, n=n, m0={(id(r), "v"): "cle", **{id(o): "cle" for o in occ}},
                                    m1={(id(R), "v"): "nv", **{id(c): "nv" for c in neufs}}, x=r.v, N=V(y), k=len(occ))
    elif op == "η":
        for p, r in lieux(t):
            if isinstance(r, L) and isinstance(r.b, A) and isinstance(r.b.a, V) and r.b.a.n == r.v and r.v not in lam.fv(r.b.f):
                M = r.b.f
                n = pose(t, p, M)
                if ecrit(n) == but:
                    return dict(op=op, t=t, n=n, m0={(id(r), "v"): "cle", id(r.b.a): "cle", id(M): "argu"}, m1={id(M): "argu"}, x=r.v, N=M)
    elif op == "+":                       # calcul ordinaire : #5 + #1 = #6
        for p, r in lieux(t):
            if plus(r) and all(isinstance(z, V) and z.n[0] == "#" for z in plus(r)):
                N = V("#" + str(sum(int(z.n[1:]) for z in plus(r))))
                n = pose(t, p, N)
                if ecrit(n) == but:
                    return dict(op=op, t=t, n=n, m0={id(r): "nomme"}, m1={id(N): "nomme"}, x="+", N=N)
    raise Faux(f"PAS FAUX ({op}) : {ecrit(t)}  ->  {but}")


def suite(depart, defs=None, notes=None, maxi=60):
    """Tous les pas, un par un, en stratégie normale : le nom ou le rédex le plus à gauche d'abord.
    Les pas sont ensuite revérifiés par pas(). notes : {numéro du pas: note}."""
    d, t, out, notes = {**DEF, **(defs or {})}, lire(depart), [], notes or {}
    while len(out) < maxi:
        for p, r in lieux(t):
            if est_redex(r):
                if capture(r.f.b, r.f.v, r.a):       # d'abord renommer le λ dangereux
                    raise Faux(f"suite : renommer à la main dans {ecrit(t)}")
                op, n = "β", pose(t, p, met(r.f.b, r.f.v, r.a, []))
                break
            if isinstance(r, A) and isinstance(r.f, V) and (r.f.n in d or r.f.n.isdigit()):
                op, n = "δ", pose(t, p + ("f",), lire(d[r.f.n] if r.f.n in d else church(int(r.f.n))))
                break
        else:
            return out
        t = n
        out.append((op, ecrit(t)) + ((notes[len(out) + 1],) if len(out) + 1 in notes else ()))
    raise Faux(f"suite trop longue : {depart}")


# ------------------------------------------------------------------ ensembles de variables libres
class Ens:
    """Une expression d'ensemble : son écriture et sa valeur (deux lignes d'un calcul doivent avoir la même valeur)."""
    def __init__(s, t, v):
        s.tex, s.v = t, frozenset(v)

    def __or__(s, o):
        return Ens(rf"{s.tex} \cup {o.tex}", s.v | o.v)

    def __sub__(s, x):
        return Ens(rf"{s.tex} \setminus \{{{x}\}}", s.v - {x})

    def p(s):
        return Ens(rf"({s.tex})", s.v)


def vl(t):
    return Ens(rf"\VL({tex(t)})", VL(t))


def ens(*x):
    return Ens(r"\{" + ", ".join(x) + r"\}" if x else r"\emptyset", x)


# ------------------------------------------------------------------ types simples
def lire_type(s):
    t, p = re.findall(r"[α-ω]|→|\(|\)", s), [0]

    def ty():
        if t[p[0]] == "(":
            p[0] += 1
            a = ty()
            p[0] += 1
        else:
            a = t[p[0]]
            p[0] += 1
        if p[0] < len(t) and t[p[0]] == "→":
            p[0] += 1
            return (a, ty())
        return a
    return ty()


def type_principal(t, ctx=None):
    """Type le plus général (unification) ; None si le terme n'est pas typable."""
    s, k = {}, [0]

    def neuf():
        k[0] += 1
        return f"?{k[0]}"

    def r(a):
        while isinstance(a, str) and a in s:
            a = s[a]
        return a

    def dans(v, a):
        a = r(a)
        return a == v or isinstance(a, tuple) and (dans(v, a[0]) or dans(v, a[1]))

    def unif(a, b):
        a, b = r(a), r(b)
        if a == b:
            return True
        for u, w in ((a, b), (b, a)):
            if isinstance(u, str) and u[0] == "?":
                if dans(u, w):
                    return False
                s[u] = w
                return True
        return isinstance(a, tuple) and isinstance(b, tuple) and unif(a[0], b[0]) and unif(a[1], b[1])

    def inf(t, c):
        if isinstance(t, V):
            return c.setdefault(t.n, neuf())
        if isinstance(t, L):
            x = neuf()
            b = inf(t.b, {**c, t.v: x})
            return b and (x, b)
        f, a = inf(t.f, c), inf(t.a, c)
        o = neuf()
        return o if f and a and unif(f, (a, o)) else None

    def z(a):
        a = r(a)
        return (z(a[0]), z(a[1])) if isinstance(a, tuple) else a
    c = dict(ctx or {})
    x = inf(deplie(t), c)
    if ctx is not None:                 # le type annoncé doit être une instance du type trouvé
        return x, unif, z
    return z(x) if x else None


def meme_type(a, b):
    """Mêmes types à renommage près."""
    f, g = {}, {}

    def e(a, b):
        if isinstance(a, tuple) or isinstance(b, tuple):
            return isinstance(a, tuple) and isinstance(b, tuple) and e(a[0], b[0]) and e(a[1], b[1])
        return f.setdefault(a, b) == b and g.setdefault(b, a) == a
    return e(a, b)


def ty_tex(s):
    return re.sub(r"[α-ω]", lambda m: GREC[m[0]] + " ", s).replace("→", r"\to ")


def typ(ctx, t, ty=None):
    """Une ligne « ctx ⊢ t : ty », vérifiée. ctx = "f : α→β, x : α"."""
    COMPTE["types"] += 1
    c = {a.strip(): lire_type(b) for a, b in (z.split(":") for z in ctx.split(",") if z.strip())}
    x, unif, _ = type_principal(t, c)
    if not (x and unif(x, lire_type(ty))):
        raise Faux(f"TYPE FAUX : {ctx} ⊢ {t} : {ty}")
    g = ",\\ ".join(rf"{a} : {ty_tex(b.strip())}" for a, b in (z.split(":") for z in ctx.split(",") if z.strip()))
    return rf"{g} \vdash {tex(t)} : {ty_tex(ty)}"


def principal(t, ty):
    COMPTE["types"] += 1
    p = type_principal(t)
    if ty is None and p is not None or ty is not None and not (p and meme_type(p, lire_type(ty))):
        raise Faux(f"TYPE FAUX : {t} : {ty} (trouvé {p})")
