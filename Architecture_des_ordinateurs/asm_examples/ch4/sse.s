# void addition4(float *a, float *b, float *r) : r[i] = a[i] + b[i] pour i = 0..3
.intel_syntax noprefix
.globl addition4
addition4:
    movups xmm0, [rdi]       # charge 4 floats de a
    movups xmm1, [rsi]       # charge 4 floats de b
    addps  xmm0, xmm1        # 4 additions en une seule instruction
    movups [rdx], xmm0       # range les 4 résultats
    ret
