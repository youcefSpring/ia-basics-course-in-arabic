#include <stdio.h>
#include <stdint.h>

/* Internet checksum: add 16-bit words, fold the carries,
   then flip all the bits. */
uint16_t checksum(const uint16_t *words, int n)
{
    uint32_t sum = 0;
    for (int i = 0; i < n; i++)
        sum += words[i];
    while (sum >> 16)                           /* fold the carry */
        sum = (sum & 0xFFFF) + (sum >> 16);
    return (uint16_t)~sum;                      /* one's complement */
}

int main(void)
{
    uint16_t data[3] = {0x4500, 0x0030, 0xF4E1};
    uint16_t c = checksum(data, 3);
    printf("Checksum sent    : 0x%04X\n", c);

    uint16_t received[4] = {0x4500, 0x0030, 0xF4E1, c};  /* data + checksum */
    printf("Check on arrival : 0x%04X (0 = no error)\n", checksum(received, 4));

    received[1] = 0x0031;                                /* one bit changes */
    printf("With an error    : 0x%04X\n", checksum(received, 4));
    return 0;
}
