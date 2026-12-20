#include <stdio.h>

int main(void) {
    int dividende = 7, diviseur = 2;
    printf("%d\n", dividende / diviseur * diviseur);
    printf("%.1f\n", dividende / diviseur * 2.0);
    printf("%.1f\n", dividende / (diviseur * 2.0));
    printf("%d\n", 'a' - 'A');
    printf("%d\n", (int)2.7 + (int)-2.7);
    return 0;
}
