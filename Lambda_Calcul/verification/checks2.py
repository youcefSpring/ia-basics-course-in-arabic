from checks import *
E['XOR']=r"\p q.p (NOT q) q"
for s in ["XOR TRUE TRUE","XOR TRUE FALSE","XOR FALSE TRUE","XOR FALSE FALSE","PLUS ONE TWO","MULT TWO TWO","ISZERO TWO",
          "(\\x.z) ((\\y.y y) (\\y.y y))","K I ((\\x.x x) (\\x.x x)) a","(\\x.x x) ((\\y.y) z)","OR FALSE FALSE","SND (PAIR TRUE FALSE)",
          "(\\x y z.x z (y z)) (\\a b.a) (\\c d.c)", "(\\n.n (\\b.NOT b) TRUE) TWO", "(\\n.n (\\b.NOT b) TRUE) THREE"]:
    t,k=ev(s); print(f"{s:40s} -> {show(t) if t else 'NO NF'} [{k}]", church(t) if t else "")
print("trace (\\x y.y x) a (\\z.z):"); ev("(\\x y.y x) a (\\z.z)",trace=True)
print("trace PRED ONE:"); ev("PRED ONE",trace=True)
