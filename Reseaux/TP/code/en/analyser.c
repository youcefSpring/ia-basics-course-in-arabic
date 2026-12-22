/* analyser.c: decode an Ethernet + IPv4 + UDP frame, field by field */
#include <stdio.h>
#include <stdint.h>

/* A UDP frame to port 53 (DNS), written by hand in hexadecimal */
uint8_t frame[] = {
    /* Ethernet: destination MAC, source MAC, EtherType */
    0x00,0x1a,0x2b,0x3c,0x4d,0x5e,  0x08,0x00,0x27,0x3a,0x5b,0x7c,  0x08,0x00,
    /* IPv4: 20 bytes */
    0x45,0x00,0x00,0x2e, 0x1c,0x46,0x40,0x00, 0x40,0x11,0x9b,0x1d,
    0xc0,0xa8,0x01,0x0a,  0xc0,0xa8,0x01,0x01,
    /* UDP: source port, destination port, length, checksum */
    0xd4,0x31, 0x00,0x35, 0x00,0x1a, 0x00,0x00,
    /* data (18 bytes) */
    'E','N','S','B',' ','n','e','t','w','o','r','k','s',' ','l','a','b','4'
};

/* read 2 bytes "big-endian" (network order) */
int read16(const uint8_t *p) { return (p[0] << 8) | p[1]; }

void mac(const char *name, const uint8_t *p) {
    printf("  %-16s %02x:%02x:%02x:%02x:%02x:%02x\n", name, p[0], p[1], p[2], p[3], p[4], p[5]);
}
void ip(const char *name, const uint8_t *p) {
    printf("  %-16s %d.%d.%d.%d\n", name, p[0], p[1], p[2], p[3]);
}

int main(void) {
    printf("Frame of %zu bytes\n", sizeof frame);
    for (size_t i = 0; i < sizeof frame; i++)        /* "hex" view */
        printf("%02x%s", frame[i], (i % 16 == 15) ? "\n" : " ");
    printf("\n");
    const uint8_t *eth = frame;
    printf("[Ethernet]\n");
    mac("Destination MAC", eth);
    mac("Source MAC", eth + 6);
    printf("  %-16s 0x%04x (%s)\n", "EtherType", read16(eth + 12),
           read16(eth + 12) == 0x0800 ? "IPv4" : "other");

    const uint8_t *ipv4 = frame + 14;
    int ihl = (ipv4[0] & 0x0F) * 4;                  /* header length in bytes */
    printf("[IPv4]\n");
    printf("  %-16s %d\n", "Version", ipv4[0] >> 4);
    printf("  %-16s %d bytes\n", "Header", ihl);
    printf("  %-16s %d bytes\n", "Total length", read16(ipv4 + 2));
    printf("  %-16s %d\n", "TTL", ipv4[8]);
    printf("  %-16s %d (%s)\n", "Protocol", ipv4[9],
           ipv4[9] == 17 ? "UDP" : ipv4[9] == 6 ? "TCP" : "other");
    printf("  %-16s 0x%04x\n", "Checksum", read16(ipv4 + 10));
    ip("Source IP", ipv4 + 12);
    ip("Destination IP", ipv4 + 16);

    const uint8_t *udp = ipv4 + ihl;
    printf("[UDP]\n");
    printf("  %-16s %d\n", "Source port", read16(udp));
    printf("  %-16s %d%s\n", "Dest. port", read16(udp + 2),
           read16(udp + 2) == 53 ? " (DNS)" : "");
    printf("  %-16s %d bytes\n", "Length", read16(udp + 4));
    printf("[Data] \"%.*s\"\n", read16(udp + 4) - 8, (const char *)(udp + 8));
    return 0;
}
