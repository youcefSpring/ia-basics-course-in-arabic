/* Check (on x86-64) of the 8086 fragments of worksheet 3:
   8/16-bit instructions have the same effect on registers and flags.
   gcc -Wall -masm=intel -O0 check_registers.c -o check_registers && ./check_registers */
#include <stdio.h>
#include <stdint.h>

static void show(const char *name, uint16_t ax, uint16_t bx, uint16_t cx, uint64_t fl)
{
    printf("%-6s AX=%04X BX=%04X CX=%04X  ZF=%d CF=%d SF=%d OF=%d\n", name, ax, bx, cx,
           (int)(fl >> 6) & 1, (int)fl & 1, (int)(fl >> 7) & 1, (int)(fl >> 11) & 1);
}

#define FRAG(name, code)                                                    \
    do {                                                                   \
        uint16_t ax, bx, cx; uint64_t fl;                                  \
        __asm__ volatile("xor eax, eax\n xor ebx, ebx\n xor ecx, ecx\n"     \
                         code "\n pushfq\n pop %3\n"                       \
                         "mov %0, ax\n mov %1, bx\n mov %2, cx\n"          \
                         : "=r"(ax), "=r"(bx), "=r"(cx), "=r"(fl)          \
                         :: "eax", "ebx", "ecx", "edx", "cc");             \
        show(name, ax, bx, cx, fl);                                        \
    } while (0)

int main(void)
{
    /* exercise 2.1 */
    FRAG("ex2-1", "mov ax, 0xABCD\n mov ah, 0x12");
    FRAG("ex2-2", "mov ax, 0xABCD\n mov ah, 0x12\n mov bl, al");
    FRAG("ex2-3", "mov ax, 0xABCD\n mov ah, 0x12\n mov bl, al\n mov bh, ah");
    FRAG("ex2-4", "mov ax, 0xABCD\n mov ah, 0x12\n mov bl, al\n mov bh, ah\n xchg al, ah");
    FRAG("ex2-5", "mov ax, 0xABCD\n mov ah, 0x12\n mov bl, al\n mov bh, ah\n xchg al, ah\n inc bh");
    /* exercise 3: guess grid */
    FRAG("A", "mov al, 0xFF\n add al, 1");
    FRAG("B", "mov ax, 5\n sub ax, 7");
    FRAG("C", "mov al, 12\n mov bl, 10\n mul bl");
    FRAG("D", "mov ax, 100\n mov bl, 7\n div bl");
    FRAG("E", "mov al, 0xB5\n and al, 0xF0\n or al, 0x0C\n xor al, 0xFF");
    FRAG("F", "mov al, 0x81\n shl al, 1\n inc al");
    /* exercise 5.1: CMP */
    FRAG("cmp-a", "mov ax, 5\n mov bx, 5\n cmp ax, bx");
    FRAG("cmp-b", "mov ax, 0xFFFF\n mov bx, 1\n cmp ax, bx");
    FRAG("cmp-c", "mov ax, 0x8000\n mov bx, 0x7FFF\n cmp ax, bx");
    FRAG("cmp-d", "mov ax, 3\n mov bx, 9\n cmp ax, bx");
    /* exercise 5.2: |AX - BX| with AX = 3, BX = 10 */
    FRAG("abs", "mov ax, 3\n mov bx, 10\n cmp ax, bx\n jle 1f\n mov cx, ax\n sub cx, bx\n jmp 2f\n"
                "1: mov cx, bx\n sub cx, ax\n 2:");
    /* sum 1 + ... + 10 with LOOP (control; in 64-bit mode LOOP uses RCX) */
    FRAG("loop", "mov ecx, 10\n xor ax, ax\n 1: add ax, cx\n loop 1b");
    return 0;
}
