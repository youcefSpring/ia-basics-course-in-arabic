#include <stdio.h>
unsigned long adr1(void), adr2(void), adr3(void), adr4(void), adr5(void);
int main(void) {
    printf("[rbx+8]         = %lXh\n", adr1());
    printf("[rbx+rsi*4]     = %lXh\n", adr2());
    printf("[rdi+rcx*8+16]  = %lXh\n", adr3());
    printf("[rbx+rsi*2-4]   = %lXh\n", adr4());
    printf("[rdi+rsi*8+4]   = %lXh\n", adr5());
    return 0;
}
