# Compte les comparaisons entre éléments des tris du chapitre 4 (moyenne sur 20 tableaux au hasard)
import random
random.seed(1)
def insertion(T):
    c=0
    for i in range(1,len(T)):
        x=T[i];j=i
        while j>0:
            c+=1
            if T[j-1]<=x: break
            T[j]=T[j-1];j-=1
        T[j]=x
    return c
def selection(T): n=len(T);return n*(n-1)//2
def bulles(T):
    c=0;fin=len(T)-1;e=True
    while fin>0 and e:
        e=False
        for j in range(fin):
            c+=1
            if T[j]>T[j+1]:T[j],T[j+1]=T[j+1],T[j];e=True
        fin-=1
    return c
def fusion(T):
    def f(t):
        if len(t)<2:return t,0
        m=(len(t)+1)//2;a,x=f(t[:m]);b,y=f(t[m:]);r=[];c=x+y;i=j=0
        while i<len(a) and j<len(b):
            c+=1
            if a[i]<=b[j]:r.append(a[i]);i+=1
            else:r.append(b[j]);j+=1
        return r+a[i:]+b[j:],c
    return f(T)[1]
def rapide(T):
    c=0;p=[(0,len(T)-1)]
    while p:
        g,d=p.pop()
        if g>=d:continue
        k=g
        for j in range(g,d):
            c+=1
            if T[j]<T[d]:T[j],T[k]=T[k],T[j];k+=1
        T[k],T[d]=T[d],T[k];p+=[(g,k-1),(k+1,d)]
    return c
def tas(T):
    A=[0]+T;n=len(T);c=0
    def e(n,i):
        nonlocal c
        while 2*i<=n:
            f=2*i
            if f<n:
                c+=1
                if A[f+1]>A[f]:f+=1
            c+=1
            if A[i]>=A[f]:return
            A[i],A[f]=A[f],A[i];i=f
    for i in range(n//2,0,-1):e(n,i)
    for k in range(n,1,-1):A[1],A[k]=A[k],A[1];e(k-1,1)
    return c
for nom,f in [("insertion",insertion),("selection",selection),("bulles",bulles),("fusion",fusion),("rapide",rapide),("tas",tas)]:
    n=1000
    print(nom, sum(f([random.random() for _ in range(n)]) for _ in range(20))//20, "trié:",f(list(range(n))),"envers:",f(list(range(n,0,-1))))
f=lambda n:1 if n<2 else 1+f(n-1)+f(n-2)
print("appels Fib",[f(n) for n in (5,10,15,20,25)])
