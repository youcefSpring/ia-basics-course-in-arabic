# Vérification des calculs de la série 2 (indicateurs 8 bits, additionneur, complément à 2)
def flags(a, b, op):
    if op == '+':
        full = a + b; r = full & 0xFF; c = int(full > 0xFF)
        o = int(((a ^ r) & (b ^ r) & 0x80) != 0)
    else:
        full = a - b; r = full & 0xFF; c = int(a < b)
        o = int(((a ^ b) & (a ^ r) & 0x80) != 0)
    z = int(r == 0); s = r >> 7; p = int(bin(r).count('1') % 2 == 0)
    return r, z, s, c, o, p
sg = lambda x: x - 256 if x > 127 else x
for a, op, b in [(0x45,'+',0x3A),(0x7F,'+',0x01),(0xFF,'+',0x01),(0x80,'+',0x80),
                 (0xC8,'+',0x64),(0x30,'-',0x50),(0x3A,'-',0x3A),(0x69,'-',0x2C),(0x14,'-',0x32)]:
    r,z,s,c,o,p = flags(a,b,op)
    print(f"{a:02X}h {op} {b:02X}h = {r:02X}h ({r:08b}) uns {a}{op}{b}  sig {sg(a)}{op}{sg(b)}={sg(r)}  Z={z} S={s} C={c} O={o} P={p}")
# complément à deux
for a, b in [(0x69,0x2C),(0x14,0x32)]:
    nb = (~b) & 0xFF; c2 = (nb+1) & 0xFF; tot = a + c2
    print(f"B={b:08b} ~B={nb:08b} ~B+1={c2:08b}({c2:02X}h) A+~B+1={tot:09b} -> {tot&0xFF:02X}h carry_out={tot>>8}")
# additionneur 4 bits 1011 + 0110
a, b, cin = 0b1011, 0b0110, 0
for i in range(4):
    ai, bi = (a>>i)&1, (b>>i)&1
    s = ai ^ bi ^ cin; cout = (ai & bi) | (cin & (ai ^ bi))
    print(f"FA{i}: a={ai} b={bi} cin={cin} s={s} cout={cout}"); cin = cout
print("total", bin(a+b))
# table de vérité
for x in range(8):
    ai,bi,ci = x>>2&1, x>>1&1, x&1
    print(ai,bi,ci, ai^bi^ci, (ai&bi)|(ci&(ai^bi)), ai+bi+ci)
