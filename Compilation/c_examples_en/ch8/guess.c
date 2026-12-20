#include <stdio.h>

int main(void) {
    int dividend = 7, divisor = 2;
    printf("%d\n", dividend / divisor * divisor);
    printf("%.1f\n", dividend / divisor * 2.0);
    printf("%.1f\n", dividend / (divisor * 2.0));
    printf("%d\n", 'a' - 'A');
    printf("%d\n", (int)2.7 + (int)-2.7);
    return 0;
}
