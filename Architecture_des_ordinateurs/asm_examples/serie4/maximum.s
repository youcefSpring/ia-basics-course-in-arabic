# Exercice 7 : long maximum(long *tableau, long taille)   (taille >= 1)
# tableau dans rdi, taille dans rsi, résultat dans rax
.intel_syntax noprefix
.globl maximum
maximum:
    mov  rax, [rdi]                  # max <- tableau[0]
    mov  rcx, 1                      # indice <- 1
boucle:
    cmp  rcx, rsi                    # indice < taille ?
    jge  fin
    mov  rdx, [rdi + rcx*8]          # rdx <- tableau[indice]
    cmp  rdx, rax                    # tableau[indice] > max ?
    jle  suivant
    mov  rax, rdx                    # nouveau maximum
suivant:
    inc  rcx
    jmp  boucle
fin:
    ret
