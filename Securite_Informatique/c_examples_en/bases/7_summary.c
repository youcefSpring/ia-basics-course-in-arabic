#include <stdio.h>

int shift(int x, int k)                 /* a function */
{
    return (x + k) % 26;                /* % : the remainder of the division */
}

int main(void)
{
    char m[] = "PC 2027";               /* a text = array of letters */
    int count = 0;                      /* a counter */
    for (int i = 0; m[i] != '\0'; i++)  /* each letter, until the end */
        if (m[i] >= 'A' && m[i] <= 'Z') {
            int n = m[i] - 'A';         /* letter -> number (A = 0) */
            printf("%c = %d, then %d = %c\n", m[i], n,
                   shift(n, 3), 'A' + shift(n, 3));
            count++;
        }
    printf("%d capital letters\n", count);
    return 0;
}
