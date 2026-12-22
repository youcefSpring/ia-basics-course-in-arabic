#include <stdio.h>
#include <string.h>

/* Encrypt: write in rows of L letters, read by columns. */
void encrypt(const char *plain, int L, char *out)
{
    int n = strlen(plain), rows = (n + L - 1) / L, k = 0;
    for (int col = 0; col < L; col++)
        for (int row = 0; row < rows; row++)
            if (row * L + col < n)
                out[k++] = plain[row * L + col];
    out[k] = '\0';
}

/* Decrypt: put each letter back in its place in the grid. */
void decrypt(const char *cipher, int L, char *out)
{
    int n = strlen(cipher), rows = (n + L - 1) / L, k = 0;
    for (int col = 0; col < L; col++)
        for (int row = 0; row < rows; row++)
            if (row * L + col < n)
                out[row * L + col] = cipher[k++];
    out[n] = '\0';
}

int main(void)
{
    const char *plain = "EXAMTOMORROWATEIGHTAM";
    char c[64], d[64];
    int L = 4;
    encrypt(plain, L, c);
    decrypt(c, L, d);
    printf("Plain     : %s\n", plain);
    printf("Encrypted : %s\n", c);
    printf("Decrypted : %s\n", d);
    return 0;
}
