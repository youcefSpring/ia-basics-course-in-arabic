# petit réducteur λ (ordre normal), pour vérifier le cours
import itertools, re
class V:
    def __init__(s,n): s.n=n
class L:
    def __init__(s,v,b): s.v=v; s.b=b
class A:
    def __init__(s,f,a): s.f=f; s.a=a
def tok(s): return re.findall(r"\\|λ|\.|\(|\)|[A-Za-z_][A-Za-z0-9_']*",s)
def parse(s,env={}):
    t=tok(s); i=[0]
    def peek(): return t[i[0]] if i[0]<len(t) else None
    def nxt(): i[0]+=1; return t[i[0]-1]
    def term():
        if peek() in ('\\','λ'):
            nxt(); vs=[]
            while peek()!='.': vs.append(nxt())
            nxt(); b=term()
            for v in reversed(vs): b=L(v,b)
            return b
        f=atom()
        while peek() not in (None,')'):
            if peek() in ('\\','λ'): f=A(f,term()); break
            f=A(f,atom())
        return f
    def atom():
        x=nxt()
        if x=='(':
            r=term(); nxt(); return r
        if x in env: return parse(env[x],env)
        return V(x)
    return term()
def fv(t):
    if isinstance(t,V): return {t.n}
    if isinstance(t,L): return fv(t.b)-{t.v}
    return fv(t.f)|fv(t.a)
cnt=itertools.count()
def subst(t,x,n):
    if isinstance(t,V): return n if t.n==x else t
    if isinstance(t,A): return A(subst(t.f,x,n),subst(t.a,x,n))
    if t.v==x: return t
    if t.v in fv(n) and x in fv(t.b):
        nv=t.v+"'"
        while nv in fv(n)|fv(t.b): nv+="'"
        return L(nv,subst(subst(t.b,t.v,V(nv)),x,n))
    return L(t.v,subst(t.b,x,n))
def step(t):
    if isinstance(t,A):
        if isinstance(t.f,L): return subst(t.f.b,t.f.v,t.a)
        r=step(t.f)
        if r is not None: return A(r,t.a)
        r=step(t.a)
        if r is not None: return A(t.f,r)
    if isinstance(t,L):
        r=step(t.b)
        if r is not None: return L(t.v,r)
    return None
def show(t):
    if isinstance(t,V): return t.n
    if isinstance(t,L):
        vs=[t.v]; b=t.b
        while isinstance(b,L): vs.append(b.v); b=b.b
        return "λ"+" ".join(vs)+". "+show(b)
    f=show(t.f) if not isinstance(t.f,L) else "("+show(t.f)+")"
    a=show(t.a) if isinstance(t.a,V) else "("+show(t.a)+")"
    return f+" "+a
def nf(t,maxs=10000,trace=False):
    k=0
    while True:
        if trace: print("  ",show(t))
        r=step(t)
        if r is None: return t,k
        t=r; k+=1
        if k>maxs: return None,k
def church(t):
    # reconnaît λf x. f (f ... x)
    if isinstance(t,L) and isinstance(t.b,L):
        f,x=t.v,t.b.v; b=t.b.b; n=0
        while isinstance(b,A) and isinstance(b.f,V) and b.f.n==f: b=b.a; n+=1
        if isinstance(b,V) and b.n==x: return n
    return None
