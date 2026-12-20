# void add4(float *a, float *b, float *r) : r[i] = a[i] + b[i] for i = 0..3
.intel_syntax noprefix
.globl add4
add4:
    movups xmm0, [rdi]       # load 4 floats of a
    movups xmm1, [rsi]       # load 4 floats of b
    addps  xmm0, xmm1        # 4 additions in a single instruction
    movups [rdx], xmm0       # store the 4 results
    ret
