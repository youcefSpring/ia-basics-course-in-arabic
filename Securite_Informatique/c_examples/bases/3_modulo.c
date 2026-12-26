#include <stdio.h>

int main(void)
{
    printf("29 %% 26 = %d\n", 29 % 26);
    printf("Y + 3 = %c\n", 'A' + (24 + 3) % 26);
    printf("-3 %% 26 = %d\n", -3 % 26);            /* piege ! */
    printf("(-3 + 26) %% 26 = %d\n", (-3 + 26) % 26);
    return 0;
}
