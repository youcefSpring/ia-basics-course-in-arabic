# Same instructions in 32 bits and in 64 bits (compare the machine codes)
.intel_syntax noprefix
mov eax, 5
add eax, ebx
inc eax
push ebp
jmp eax
