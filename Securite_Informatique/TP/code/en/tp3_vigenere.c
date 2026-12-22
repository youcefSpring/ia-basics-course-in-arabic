#include <stdio.h>
#include <string.h>

/* dir = +1 to encrypt, -1 to decrypt. Spaces do not move. */
void vigenere(char *text, const char *key, int dir)
{
    int n = strlen(key), j = 0;
    for (int i = 0; text[i] != '\0'; i++) {
        if (text[i] < 'A' || text[i] > 'Z') continue;
        int k = key[j % n] - 'A';
        text[i] = 'A' + (text[i] - 'A' + dir * k + 26) % 26;
        j++;
    }
}

int main(void)
{
    char msg[] = "THE CLUB SERVER";
    const char *key = "CLUB";
    printf("Plain     : %s\n", msg);
    vigenere(msg, key, +1);
    printf("Encrypted : %s\n", msg);
    vigenere(msg, key, -1);
    printf("Decrypted : %s\n", msg);
    return 0;
}
