#include <stdio.h>
#include <stdint.h>

/* Header of an Ethernet frame (802.3 / Ethernet II standard): 14 bytes. */
struct ethernet_header {
    uint8_t  dst_mac[6];     /* destination MAC address */
    uint8_t  src_mac[6];     /* source MAC address */
    uint16_t type;           /* 0x0800 = IPv4, 0x0806 = ARP, 0x86DD = IPv6 */
};

void print_mac(const char *name, const uint8_t m[6])
{
    printf("%s : %02X:%02X:%02X:%02X:%02X:%02X", name,
           m[0], m[1], m[2], m[3], m[4], m[5]);
    if (m[0] & 1)                                    /* I/G bit of the 1st byte */
        printf("  (broadcast/group)");
    else
        printf("  (one card, maker %02X:%02X:%02X)", m[0], m[1], m[2]);
    printf("\n");
}

int main(void)
{
    struct ethernet_header e = {
        {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF},       /* to everybody */
        {0x08, 0x00, 0x27, 0x3A, 0x5B, 0x7C},
        0x0806 };
    print_mac("Destination", e.dst_mac);
    print_mac("Source     ", e.src_mac);
    printf("Type        : 0x%04X (ARP)\n", e.type);
    printf("Header size : %zu bytes\n", sizeof e);
    return 0;
}
