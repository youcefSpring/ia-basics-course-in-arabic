#include <stdio.h>
#include <stdint.h>

/* Turn "a.b.c.d" into one 32-bit number. */
uint32_t ip_to_number(int a, int b, int c, int d)
{
    return ((uint32_t)a << 24) | (b << 16) | (c << 8) | d;
}

/* Print a 32-bit number as a.b.c.d */
void show(const char *name, uint32_t x)
{
    printf("%-10s: %u.%u.%u.%u\n", name,
           (x >> 24) & 255, (x >> 16) & 255, (x >> 8) & 255, x & 255);
}

int main(void)
{
    int a, b, c, d, prefix;
    sscanf("192.168.10.77/26", "%d.%d.%d.%d/%d", &a, &b, &c, &d, &prefix);

    uint32_t ip        = ip_to_number(a, b, c, d);
    uint32_t mask      = 0xFFFFFFFF << (32 - prefix);  /* 26 bits set to 1 */
    uint32_t network   = ip & mask;                    /* bitwise AND      */
    uint32_t broadcast = network | ~mask;              /* OR with the inverse */

    show("Address", ip);
    show("Mask", mask);
    show("Network", network);
    show("Broadcast", broadcast);
    printf("Hosts     : %u\n", (1u << (32 - prefix)) - 2);
    return 0;
}
