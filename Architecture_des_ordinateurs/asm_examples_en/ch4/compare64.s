# The 64-bit versions (assemble with as --64)
.intel_syntax noprefix
mov eax, 5
mov rax, 5
add rax, rbx
add r8, r9
inc rax
push rbp
mov rax, [rip + 0x10]
mov rax, 0x1122334455667788
jmp rax
