#include <stdio.h>

/* The class of an IPv4 address is read from its first byte. */
char ip_class(int first_byte)
{
    if (first_byte < 128) return 'A';   /* 0xxxxxxx */
    if (first_byte < 192) return 'B';   /* 10xxxxxx */
    if (first_byte < 224) return 'C';   /* 110xxxxx */
    if (first_byte < 240) return 'D';   /* 1110xxxx : multicast */
    return 'E';                         /* 1111xxxx : reserved  */
}

int main(void)
{
    int examples[] = {10, 41, 172, 193, 224, 250};
    for (int i = 0; i < 6; i++)
        printf("%3d.x.x.x -> class %c\n", examples[i], ip_class(examples[i]));
    return 0;
}
