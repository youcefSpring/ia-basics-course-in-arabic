# long sum(long a, long b) : returns a + b   (System V convention: a=rdi, b=rsi)
.intel_syntax noprefix
.globl sum
sum:
    mov  rax, rdi        # rax <- a
    add  rax, rsi        # rax <- a + b
    ret                  # the result is returned in rax
