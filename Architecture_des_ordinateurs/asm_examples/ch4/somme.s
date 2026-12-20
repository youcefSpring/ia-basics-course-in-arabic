# long somme(long a, long b) : retourne a + b   (convention System V : a=rdi, b=rsi)
.intel_syntax noprefix
.globl somme
somme:
    mov  rax, rdi        # rax <- a
    add  rax, rsi        # rax <- a + b
    ret                  # le résultat est renvoyé dans rax
