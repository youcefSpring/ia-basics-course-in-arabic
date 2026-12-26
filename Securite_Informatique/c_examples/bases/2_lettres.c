#include <stdio.h>

int main(void)
{
    char c = 'C';
    int n = c - 'A';           /* lettre -> nombre */
    printf("%c vaut %d\n", c, n);
    c = 'A' + n + 3;           /* nombre -> lettre */
    printf("3 places plus loin : %c\n", c);
    printf("Code ASCII de A : %d\n", 'A');
    return 0;
}
