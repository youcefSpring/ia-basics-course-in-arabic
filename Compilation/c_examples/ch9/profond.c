#include <stdio.h>

void descendre(int n) {
    int local;
    if (n % 2 == 0 || n == 1)
        printf("niveau %d : &local = %p\n", n, (void *)&local);
    if (n < 4) descendre(n + 1);
}

int main(void) {
    descendre(1);
    return 0;
}
