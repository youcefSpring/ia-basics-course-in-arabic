#include <stdio.h>

/* N -> N b    N.val = 2 * N1.val + b.val
   N -> b      N.val = b.val                */
int binary_value(const char *digits) {
    int result = 0;
    for (int i = 0; digits[i] != '\0'; i++)
        result = 2 * result + (digits[i] - '0');
    return result;
}

int main(void) {
    const char *examples[] = { "101", "1101", "0", "11111111" };
    for (int i = 0; i < 4; i++)
        printf("%-9s -> %d\n", examples[i], binary_value(examples[i]));
    return 0;
}
