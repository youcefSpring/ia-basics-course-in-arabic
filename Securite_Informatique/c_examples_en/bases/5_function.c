#include <stdio.h>

int shift(int x, int k)  /* returns a number */
{
    return (x + k + 26) % 26;
}

void hide(char t[])      /* changes the text itself */
{
    for (int i = 0; t[i] != '\0'; i++)
        t[i] = '*';
}

int main(void)
{
    char pwd[] = "SALAM";
    printf("shift(24, 3) = %d\n", shift(24, 3));
    printf("shift(1, -3) = %d\n", shift(1, -3));
    hide(pwd);
    printf("pwd = %s\n", pwd);
    return 0;
}
