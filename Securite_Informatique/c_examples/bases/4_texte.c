#include <stdio.h>

int main(void)
{
    char m[] = "EXAMEN";
    int nb = 0;
    for (int i = 0; m[i] != '\0'; i++) {
        printf("m[%d] = %c\n", i, m[i]);
        if (m[i] == 'E')
            nb++;
    }
    printf("Nombre de E : %d\n", nb);
    return 0;
}
