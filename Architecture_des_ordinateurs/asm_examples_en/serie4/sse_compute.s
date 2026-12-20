# Exercise 8: void compute(float *a, float *b, float *sum, float *product)
.intel_syntax noprefix
.globl compute
compute:
    movups xmm0, [rdi]       # xmm0 <- a[0..3]
    movups xmm1, [rsi]       # xmm1 <- b[0..3]
    movaps xmm2, xmm0        # copy of a
    addps  xmm0, xmm1        # 4 additions
    mulps  xmm2, xmm1        # 4 multiplications
    movups [rdx], xmm0       # sum[0..3]
    movups [rcx], xmm2       # product[0..3]
    ret
