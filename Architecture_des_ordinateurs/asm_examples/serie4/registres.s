# Exercice 3 : chaque fragment est une fonction qui renvoie RAX (ou RBX)
.intel_syntax noprefix
.globl frag_a, frag_b, frag_c, frag_d, frag_e, frag_f_rax, frag_f_rbx
frag_a:
    mov rax, -1
    mov eax, 0x12345678
    ret
frag_b:
    mov rax, -1
    mov ax, 0x1234
    ret
frag_c:
    mov rax, -1
    mov al, 0
    mov ah, 0x5A
    ret
frag_d:
    mov rax, 0xFFFFFFFF
    add eax, 1
    ret
frag_e:
    mov rax, 0xFFFFFFFF
    add rax, 1
    ret
frag_f_rax:
    push rbx                 # rbx doit être conservé (convention)
    mov rbx, 0x1122334455667788
    mov eax, ebx
    shr rbx, 32
    pop rbx
    ret
frag_f_rbx:
    push rbx
    mov rbx, 0x1122334455667788
    mov eax, ebx
    shr rbx, 32
    mov rax, rbx             # renvoie RBX
    pop rbx
    ret
