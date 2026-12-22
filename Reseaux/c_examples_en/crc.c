#include <stdio.h>
#include <string.h>

/* CRC: binary division with XOR. The remainder is added at the end of the frame. */
void division(const char *bits, const char *gen, char *rem)
{
    int n = strlen(bits), g = strlen(gen);
    char t[64];
    strcpy(t, bits);
    for (int i = 0; i <= n - g; i++)
        if (t[i] == '1')                       /* subtract (XOR) the generator */
            for (int j = 0; j < g; j++)
                t[i + j] = (t[i + j] == gen[j]) ? '0' : '1';
    strcpy(rem, t + n - (g - 1));              /* the last g-1 bits */
}

int main(void)
{
    const char *data = "1101011011", *gen = "10011";  /* G(x) = x^4 + x + 1 */
    char tmp[64], rem[16], frame[64];

    strcpy(tmp, data);
    strcat(tmp, "0000");                        /* add g-1 = 4 zeros */
    division(tmp, gen, rem);
    printf("Data            : %s\n", data);
    printf("Remainder (CRC) : %s\n", rem);

    strcpy(frame, data);
    strcat(frame, rem);                         /* frame sent */
    printf("Frame sent      : %s\n", frame);

    division(frame, gen, rem);
    printf("Remainder on arrival : %s (0000 = correct frame)\n", rem);

    frame[3] = (frame[3] == '1') ? '0' : '1';   /* noise flips one bit */
    division(frame, gen, rem);
    printf("With one wrong bit   : %s -> error detected\n", rem);
    return 0;
}
