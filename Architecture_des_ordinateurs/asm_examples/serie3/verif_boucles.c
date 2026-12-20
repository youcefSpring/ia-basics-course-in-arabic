/* Vérification (sur x86-64) des boucles de l'exercice 6 de la série 3.
   Même algorithme que le code 8086 ; en mode 64 bits, LOOP utilise RCX (d'où mov ecx)
   et l'adresse du tableau est dans RSI.
   gcc -Wall -masm=intel -O0 verif_boucles.c -o verif_boucles && ./verif_boucles */
#include <stdio.h>
#include <stdint.h>

uint16_t tab_mots[5] = {120, 45, 300, 7, 28};
uint8_t notes[6] = {12, 7, 15, 10, 9, 18};
uint8_t tab[6] = {23, 67, 12, 89, 45, 3};
char source[] = "ARCHI$";
char destination[6];

int main(void)
{
    uint16_t somme, compte, maxi, n;
    __asm__ volatile("lea rsi, tab_mots[rip]\n mov ecx, 5\n xor ax, ax\n"
                     "1: add ax, [rsi]\n add rsi, 2\n loop 1b\n mov %0, ax"
                     : "=r"(somme) :: "rax", "rcx", "rsi", "cc", "memory");
    __asm__ volatile("lea rsi, notes[rip]\n mov ecx, 6\n xor dx, dx\n"
                     "1: cmp byte ptr [rsi], 10\n jb 2f\n inc dl\n 2: inc rsi\n loop 1b\n mov %0, dx"
                     : "=r"(compte) :: "rdx", "rcx", "rsi", "cc", "memory");
    __asm__ volatile("lea rsi, tab[rip]\n xor ax, ax\n mov al, [rsi]\n mov ecx, 5\n"
                     "1: inc rsi\n cmp [rsi], al\n jbe 2f\n mov al, [rsi]\n 2: loop 1b\n mov %0, ax"
                     : "=r"(maxi) :: "rax", "rcx", "rsi", "cc", "memory");
    __asm__ volatile("lea rsi, source[rip]\n lea rdi, destination[rip]\n xor cx, cx\n"
                     "1: mov al, [rsi]\n mov [rdi], al\n inc rsi\n inc rdi\n inc cx\n cmp al, '$'\n jne 1b\n mov %0, cx"
                     : "=r"(n) :: "rax", "rcx", "rsi", "rdi", "cc", "memory");
    printf("somme = %u (%04Xh)\n", somme, somme);
    printf("notes >= 10 : %u\n", compte);
    printf("maximum = %u (%02Xh)\n", maxi, maxi);
    printf("copie : %.6s en %u tours\n", destination, n);
    return 0;
}
