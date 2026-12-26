#include <stdio.h>

int main(void)
{
    char word[30];
    int k;
    printf("Word? ");
    if (scanf("%29s", word) != 1) return 1;
    printf("Key? ");
    if (scanf("%d", &k) != 1) return 1;
    printf("%s with the key %d\n", word, k);
    return 0;
}
