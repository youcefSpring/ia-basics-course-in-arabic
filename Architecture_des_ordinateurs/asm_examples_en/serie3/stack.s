# Worksheet 3, exercise 8: instruction addresses (check)
.code16
.intel_syntax noprefix
.org 0x100
    push ax
    push bx
    call proc1
    pop cx
    pop bx
.org 0x110
proc1:
    push cx
    mov cx, 0
    pop cx
    ret
# parts 3-4: procedure rect
rect:
    push bp
    mov bp, sp
    mov ax, [bp+6]
    mul word ptr [bp+4]
    pop bp
    ret 4
main_b:
    mov ax, 12
    push ax
    mov ax, 5
    push ax
    call rect
