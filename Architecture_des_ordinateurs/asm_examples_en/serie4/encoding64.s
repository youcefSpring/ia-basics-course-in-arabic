# Exercise 5: 64-bit versions (as --64)
.intel_syntax noprefix
mov eax, ebx
mov rax, rbx
mov r8, rax
mov eax, r8d
add rax, 1
inc rcx
push rbp
push r12
.byte 0x4D, 0x01, 0xC8       # to decode
.byte 0x49, 0x89, 0xC0       # to decode
