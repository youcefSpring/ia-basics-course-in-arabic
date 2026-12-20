/* Vérifie sur le vrai processeur les indicateurs des calculs 8 bits de la série 2 */
#include <stdio.h>
static void essai(unsigned char a, unsigned char b, int sous) {
    unsigned char r = a; unsigned long f;
    if (sous) __asm__ volatile("subb %2,%0\n\tpushfq\n\tpopq %1" : "+q"(r), "=r"(f) : "q"(b) : "cc");
    else      __asm__ volatile("addb %2,%0\n\tpushfq\n\tpopq %1" : "+q"(r), "=r"(f) : "q"(b) : "cc");
    printf("%02Xh %c %02Xh = %02Xh  Z=%lu S=%lu C=%lu O=%lu P=%lu\n", a, sous ? '-' : '+', b, r,
           (f >> 6) & 1, (f >> 7) & 1, f & 1, (f >> 11) & 1, (f >> 2) & 1);
}
int main(void) {
    essai(0x45,0x3A,0); essai(0x7F,0x01,0); essai(0xFF,0x01,0); essai(0x80,0x80,0);
    essai(0xC8,0x64,0); essai(0x30,0x50,1); essai(0x3A,0x3A,1); essai(0x69,0x2C,1); essai(0x14,0x32,1);
    essai(0x15,0x27,0);
    return 0;
}
