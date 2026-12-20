# Vérification des calculs de la série 5
seq=[0x00,0x04,0x14,0x40,0x08,0x44,0x1C,0x00,0x80,0x4C]
print("== direct 4 lignes x 16 o ==")
lines=[None]*4; h=0
for a in seq:
    off=a&0xF; idx=(a>>4)&3; tag=a>>6
    hit = lines[idx]==tag
    if hit: h+=1
    else: lines[idx]=tag
    print(f"{a:02X} {a:08b} tag={tag} idx={idx} off={off} {'S' if hit else 'D'} ", [None if t is None else f"{t}" for t in lines])
print("hits",h,"/",len(seq))
print("== 2 voies, 2 ensembles, LRU ==")
sets=[[],[]]; h=0
for a in seq:
    idx=(a>>4)&1; tag=a>>5
    s=sets[idx]
    if tag in s: hit=True; s.remove(tag); s.append(tag); h+=1; ev=None
    else:
        hit=False; ev=None
        if len(s)==2: ev=s.pop(0)
        s.append(tag)
    print(f"{a:02X} {a:08b} tag={tag} set={idx} {'S' if hit else 'D'} evict={ev} sets(LRU..MRU)={sets}")
print("hits",h)
# puissance
C=20e-9
for V,f in [(1.2,3e9),(1.4,4e9),(1.0,2e9)]: print("P",V,f,C*V*V*f)
print(156.8/86.4, 4/3)
# Amdahl
A=lambda p,n:1/((1-p)+p/n)
for n in [2,4,8,16]: print("A(0.8,%d)=%.4f"%(n,A(0.8,n)))
print("p for A=3,n=4:",(1-1/3)/0.75)
T={1:8.0,2:4.2,4:2.25,8:1.6}
for n in T: S=T[1]/T[n]; print(n,"S=%.4f E=%.4f"%(S,S/n))
S2=8/4.2; p=2*(1-1/S2); print("p from n=2:",p)
for n in [4,8]: print("pred",n,A(0.95,n))
# temps moyen
print(1+0.05*100, 1+0.05*(5+0.2*100), 2.25/0.5, (3-1)/100)
print(1880/2000, 2+0.06*50, 2000*5, 2000*50)
# découpage
import math
def split(size,line,ways,bits=32):
    nl=size//line; sets=nl//ways; o=int(math.log2(line)); i=int(math.log2(sets)); return nl,sets,o,i,bits-o-i
for c in [(16384,32,1),(32768,64,4),(8192,16,2),(4096,64,64)]: print(c,split(*c))
a=0x12345678; print("b:", hex(a&0x3F),(a>>6)&0x7F, hex(a>>13), f"{a:032b}")
a=0x0000A3C4; print("a:", a&0x1F,(a>>5)&0x1FF, hex(a>>14), f"{a:032b}")
for a in [0x00012340,0x00016340]: print(hex(a),(a>>5)&0x1FF, hex(a>>14))
print("wt", 10*1024*4, 10*1024, "wb", 4096//64*64)
print("rows misses", 1024*1024//16, "cols", 1024*1024)
