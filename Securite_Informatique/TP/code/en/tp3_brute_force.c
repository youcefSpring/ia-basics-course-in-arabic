#include <stdio.h>
#include <ctype.h>

/* Try all 26 shifts on OUR OWN encrypted message. */
int main(void)
{
    const char *cipher = "TLLA TL HA AOL JSBI";
    for (int k = 0; k < 26; k++) {
        printf("k = %2d : ", k);
        for (int i = 0; cipher[i] != '\0'; i++) {
            char c = cipher[i];
            if (isupper((unsigned char)c))
                c = 'A' + (c - 'A' - k + 26) % 26;
            putchar(c);
        }
        putchar('\n');
    }
    return 0;
}
