/* Vérification (sur x86-64) des fragments 8086 de la série 3 :
   les instructions 8/16 bits ont le même effet sur les registres et les indicateurs.
   gcc -Wall -masm=intel -O0 verif_registres.c -o verif_registres && ./verif_registres */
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
    /* exercice 2 a) */
    FRAG("ex2-1", "mov ax, 0xABCD\n mov ah, 0x12");
    FRAG("ex2-2", "mov ax, 0xABCD\n mov ah, 0x12\n mov bl, al");
    FRAG("ex2-3", "mov ax, 0xABCD\n mov ah, 0x12\n mov bl, al\n mov bh, ah");
    FRAG("ex2-4", "mov ax, 0xABCD\n mov ah, 0x12\n mov bl, al\n mov bh, ah\n xchg al, ah");
    FRAG("ex2-5", "mov ax, 0xABCD\n mov ah, 0x12\n mov bl, al\n mov bh, ah\n xchg al, ah\n inc bh");
    /* exercice 3 : grille devine */
    FRAG("A", "mov al, 0xFF\n add al, 1");
    FRAG("B", "mov ax, 5\n sub ax, 7");
    FRAG("C", "mov al, 12\n mov bl, 10\n mul bl");
    FRAG("D", "mov ax, 100\n mov bl, 7\n div bl");
    FRAG("E", "mov al, 0xB5\n and al, 0xF0\n or al, 0x0C\n xor al, 0xFF");
    FRAG("F", "mov al, 0x81\n shl al, 1\n inc al");
    /* exercice 5 : CMP */
    FRAG("cmp-a", "mov ax, 5\n mov bx, 5\n cmp ax, bx");
    FRAG("cmp-b", "mov ax, 0xFFFF\n mov bx, 1\n cmp ax, bx");
    FRAG("cmp-c", "mov ax, 0x8000\n mov bx, 0x7FFF\n cmp ax, bx");
    FRAG("cmp-d", "mov ax, 3\n mov bx, 9\n cmp ax, bx");
    /* exercice 5 b) : |AX - BX| avec AX = 3, BX = 10 */
    FRAG("abs", "mov ax, 3\n mov bx, 10\n cmp ax, bx\n jle 1f\n mov cx, ax\n sub cx, bx\n jmp 2f\n"
                "1: mov cx, bx\n sub cx, ax\n 2:");
    /* somme 1 + ... + 10 avec LOOP (contrôle ; en mode 64 bits LOOP utilise RCX) */
    FRAG("loop", "mov ecx, 10\n xor ax, ax\n 1: add ax, cx\n loop 1b");
    return 0;
}
