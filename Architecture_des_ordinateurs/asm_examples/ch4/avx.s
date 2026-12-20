# void addition8(float *a, float *b, float *r) : 8 additions avec AVX
.intel_syntax noprefix
.globl addition8
addition8:
    vmovups ymm0, [rdi]          # 8 floats de a
    vaddps  ymm0, ymm0, [rsi]    # + 8 floats de b
    vmovups [rdx], ymm0          # 8 résultats
    vzeroupper
    ret
