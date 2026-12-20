# long total(long *tableau, long taille) : somme des éléments d'un tableau
.intel_syntax noprefix
.globl total
total:
    xor  rax, rax                    # total <- 0
    xor  rcx, rcx                    # indice <- 0
boucle:
    cmp  rcx, rsi                    # indice < taille ?
    jge  fin
    add  rax, [rdi + rcx*8]          # adressage base + indice*8
    inc  rcx
    jmp  boucle
fin:
    ret
