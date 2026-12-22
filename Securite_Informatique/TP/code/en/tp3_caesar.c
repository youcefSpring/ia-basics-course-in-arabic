#include <stdio.h>
#include <ctype.h>

/* Shift each capital letter by k places (k may be negative). */
void caesar(char *text, int k)
{
    for (int i = 0; text[i] != '\0'; i++)
        if (isupper((unsigned char)text[i]))
            text[i] = 'A' + (text[i] - 'A' + k % 26 + 26) % 26;
}

int main(void)
{
    char msg[] = "MEET ME AT THE CLUB";
    int k = 7;
    printf("Plain     : %s\n", msg);
    caesar(msg, k);
    printf("Encrypted : %s\n", msg);
    caesar(msg, -k);
    printf("Decrypted : %s\n", msg);
    return 0;
}
