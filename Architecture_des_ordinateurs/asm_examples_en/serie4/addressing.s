# Exercise 4: LEA computes the effective address without reading memory
# RBX = 0x1000, RSI = 3, RDI = 0x2000, RCX = 5
.intel_syntax noprefix
.globl adr1, adr2, adr3, adr4, adr5
.macro init
    push rbx
    mov rbx, 0x1000
    mov rsi, 3
    mov rdi, 0x2000
    mov rcx, 5
.endm
adr1:
    init
    lea rax, [rbx + 8]
    pop rbx
    ret
adr2:
    init
    lea rax, [rbx + rsi*4]
    pop rbx
    ret
adr3:
    init
    lea rax, [rdi + rcx*8 + 16]
    pop rbx
    ret
adr4:
    init
    lea rax, [rbx + rsi*2 - 4]
    pop rbx
    ret
adr5:
    init
    lea rax, [rdi + rsi*8 + 4]   # tab[3].grade, 8-byte structure
    pop rbx
    ret
