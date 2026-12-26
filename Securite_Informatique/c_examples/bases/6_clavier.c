#include <stdio.h>

int main(void)
{
    char mot[30];
    int k;
    printf("Mot ? ");
    if (scanf("%29s", mot) != 1) return 1;
    printf("Cle ? ");
    if (scanf("%d", &k) != 1) return 1;
    printf("%s avec la cle %d\n", mot, k);
    return 0;
}
