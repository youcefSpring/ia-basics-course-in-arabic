#include <stdio.h>
#include <string.h>

/* Vigenere cipher: the shift changes with each letter (it follows the key). */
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
    char message[] = "EXAMEN DEMAIN";
    const char *key = "PFE";
    printf("Plain    : %s\n", message);
    vigenere(message, key, +1);
    printf("Cipher   : %s\n", message);
    vigenere(message, key, -1);
    printf("Decrypted: %s\n", message);
    return 0;
}
