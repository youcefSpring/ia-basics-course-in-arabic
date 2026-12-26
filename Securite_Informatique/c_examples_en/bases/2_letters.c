#include <stdio.h>

int main(void)
{
    char c = 'C';
    int n = c - 'A';           /* letter -> number */
    printf("%c is worth %d\n", c, n);
    c = 'A' + n + 3;           /* number -> letter */
    printf("3 places further: %c\n", c);
    printf("ASCII code of A: %d\n", 'A');
    return 0;
}
