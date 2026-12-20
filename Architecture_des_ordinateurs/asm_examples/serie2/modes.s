.code16
.intel_syntax noprefix
mov ax, [0x300]
add ax, [0x302]
mov [0x304], ax
mov ax, 0x1004
mov ax, si
mov ax, [0x1002]
mov ax, [bx]
mov ax, [bx+di]
mov ax, [bx+si+2]
mov ax, [si+0x1004]
mov ax, [bx+si+6]
add ax, [0x202]
