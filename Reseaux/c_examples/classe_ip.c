#include <stdio.h>

/* La classe d'une adresse IPv4 se lit sur son premier octet. */
char classe(int premier_octet)
{
    if (premier_octet < 128) return 'A';   /* 0xxxxxxx */
    if (premier_octet < 192) return 'B';   /* 10xxxxxx */
    if (premier_octet < 224) return 'C';   /* 110xxxxx */
    if (premier_octet < 240) return 'D';   /* 1110xxxx : multicast */
    return 'E';                            /* 1111xxxx : reservee  */
}

int main(void)
{
    int exemples[] = {10, 41, 172, 193, 224, 250};
    for (int i = 0; i < 6; i++)
        printf("%3d.x.x.x -> classe %c\n", exemples[i], classe(exemples[i]));
    return 0;
}
