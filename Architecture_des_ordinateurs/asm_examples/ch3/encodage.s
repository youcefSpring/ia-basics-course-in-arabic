# Codes machine 8086 utilisés dans le chapitre 3
# Vérification : as --32 encodage.s -o encodage.o && objdump -d -M intel,i8086 encodage.o
.code16
.intel_syntax noprefix
mov ax, 0x1234
mov bx, ax
mov al, 5
mov cl, 3
add ax, bx
add ax, 10
sub cx, 1
inc si
dec cx
mul bl
cmp ax, bx
and al, 0x0F
or  al, 0x30
xor ax, ax
not al
shl ax, 1
mov ax, [0x0200]
mov ax, [bx]
mov ax, [bx+si]
mov ax, [bx+si+4]
mov [di], al
push ax
pop bx
call 0x40
ret
int 0x21
iret
in  al, 0x60
out 0x43, al
nop
hlt
push cx
mov cx, 5
xchg al, ah
lea si, [bx+2]
mov ax, [bp+4]
ret 4
cmp byte ptr [si], 0
