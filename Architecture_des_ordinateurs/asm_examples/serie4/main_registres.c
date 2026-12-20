#include <stdio.h>
unsigned long frag_a(void), frag_b(void), frag_c(void), frag_d(void),
              frag_e(void), frag_f_rax(void), frag_f_rbx(void);
int main(void) {
    printf("A : RAX = %016lX\n", frag_a());
    printf("B : RAX = %016lX\n", frag_b());
    printf("C : RAX = %016lX\n", frag_c());
    printf("D : RAX = %016lX\n", frag_d());
    printf("E : RAX = %016lX\n", frag_e());
    printf("F : RAX = %016lX\n", frag_f_rax());
    printf("F : RBX = %016lX\n", frag_f_rbx());
    return 0;
}
