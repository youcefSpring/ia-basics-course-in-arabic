from lam import *
E=dict(
 I=r"\x.x", K=r"\x y.x", KI=r"\x y.y", S=r"\x y z.x z (y z)",
 TRUE=r"\x y.x", FALSE=r"\x y.y", IF=r"\b t e.b t e",
 NOT=r"\b.b FALSE TRUE", AND=r"\p q.p q FALSE", OR=r"\p q.p TRUE q",
 PAIR=r"\a b f.f a b", FST=r"\p.p TRUE", SND=r"\p.p FALSE",
 ZERO=r"\f x.x", ONE=r"\f x.f x", TWO=r"\f x.f (f x)", THREE=r"\f x.f (f (f x))",
 SUCC=r"\n f x.f (n f x)", PLUS=r"\m n f x.m f (n f x)", MULT=r"\m n f.m (n f)",
 POW=r"\m n.n m", ISZERO=r"\n.n (\x.FALSE) TRUE",
 PRED=r"\n f x.n (\g h.h (g f)) (\u.x) (\u.u)",
 SUB=r"\m n.n PRED m",
 Y=r"\f.(\x.f (x x)) (\x.f (x x))",
 FACT=r"Y (\r n.IF (ISZERO n) ONE (MULT n (r (PRED n))))",
)
def ev(s,trace=False):
    t,k=nf(parse(s,E),trace=trace); return t,k
tests=[
 "I I","K a b","KI a b","S K K a","(\\x.x x) (\\y.y)",
 "NOT TRUE","NOT FALSE","AND TRUE FALSE","AND TRUE TRUE","OR FALSE TRUE","IF TRUE a b","IF FALSE a b",
 "FST (PAIR a b)","SND (PAIR a b)",
 "SUCC TWO","PLUS TWO THREE","MULT TWO THREE","POW TWO THREE","ISZERO ZERO","ISZERO ONE",
 "PRED THREE","PRED ZERO","SUB THREE ONE","FACT THREE",
 "(\\x y.x) y", "(\\x.\\y.x y) y", "(\\x.x) ((\\y.y) z)", "(\\x y.y x) a (\\z.z)",
 "(\\f x.f (f x)) (\\y.y) a",
]
for s in tests:
    t,k=ev(s)
    c=church(t) if t else None
    print(f"{s:30s} -> {show(t) if t else 'NO NF'}   [{k} étapes]" + (f"  = {c}" if c is not None and 'FALSE' not in s and 'ISZERO' not in s else ""))
