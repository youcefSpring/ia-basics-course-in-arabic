#include <stdio.h>
#include <ctype.h>

/* Caesar cipher: each letter moves k places forward in the alphabet. */
void caesar(char *text, int k)
{
    for (int i = 0; text[i] != '\0'; i++) {
        char c = text[i];
        if (isupper((unsigned char)c))
            text[i] = 'A' + (c - 'A' + k + 26) % 26;
    }
}

int main(void)
{
    char message[] = "SALAM AMINE";
    printf("Plain    : %s\n", message);
    caesar(message, 3);                 /* encrypt: +3 */
    printf("Cipher   : %s\n", message);
    caesar(message, -3);                /* decrypt: -3 */
    printf("Decrypted: %s\n", message);
    return 0;
}
