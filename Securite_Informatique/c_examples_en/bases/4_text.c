#include <stdio.h>

int main(void)
{
    char m[] = "EXAMEN";
    int count = 0;
    for (int i = 0; m[i] != '\0'; i++) {
        printf("m[%d] = %c\n", i, m[i]);
        if (m[i] == 'E')
            count++;
    }
    printf("Number of E: %d\n", count);
    return 0;
}
