# Exercice 8 : void calcul(float *a, float *b, float *somme, float *produit)
.intel_syntax noprefix
.globl calcul
calcul:
    movups xmm0, [rdi]       # xmm0 <- a[0..3]
    movups xmm1, [rsi]       # xmm1 <- b[0..3]
    movaps xmm2, xmm0        # copie de a
    addps  xmm0, xmm1        # 4 additions
    mulps  xmm2, xmm1        # 4 multiplications
    movups [rdx], xmm0       # somme[0..3]
    movups [rcx], xmm2       # produit[0..3]
    ret
