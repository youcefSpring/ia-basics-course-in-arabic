#include <stdio.h>

/* Even parity bit: we add one bit so that the number of 1s is even. */
int parity_bit(unsigned char byte)
{
    int ones = 0;
    for (int i = 0; i < 8; i++)
        ones += (byte >> i) & 1;           /* count the bits set to 1 */
    return ones % 2;                       /* 1 if the number of 1s is odd */
}

int main(void)
{
    unsigned char sent = 'C';              /* 'C' = 67 = 01000011 */
    int p = parity_bit(sent);
    printf("Sent     : 'C' = 0x%02X, parity bit = %d\n", sent, p);

    unsigned char received = sent ^ 0x08;  /* noise flips one bit */
    if (parity_bit(received) != p)
        printf("Received : 0x%02X -> wrong parity: ERROR detected\n", received);

    unsigned char received2 = sent ^ 0x0C; /* two bits flipped */
    if (parity_bit(received2) == p)
        printf("Received : 0x%02X -> parity OK, but 2 bits are wrong!\n", received2);
    return 0;
}
