# void add8(float *a, float *b, float *r) : 8 additions with AVX
.intel_syntax noprefix
.globl add8
add8:
    vmovups ymm0, [rdi]          # 8 floats of a
    vaddps  ymm0, ymm0, [rsi]    # + 8 floats of b
    vmovups [rdx], ymm0          # 8 results
    vzeroupper
    ret
