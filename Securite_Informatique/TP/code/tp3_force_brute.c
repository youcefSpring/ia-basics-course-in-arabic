#include <stdio.h>
#include <ctype.h>

/* On essaie les 26 décalages possibles sur NOTRE propre message chiffré. */
int main(void)
{
    const char *chiffre = "YLUKLG CVBZ HB JSBI";
    for (int k = 0; k < 26; k++) {
        printf("k = %2d : ", k);
        for (int i = 0; chiffre[i] != '\0'; i++) {
            char c = chiffre[i];
            if (isupper((unsigned char)c))
                c = 'A' + (c - 'A' - k + 26) % 26;
            putchar(c);
        }
        putchar('\n');
    }
    return 0;
}
