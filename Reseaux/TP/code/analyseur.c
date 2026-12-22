/* analyseur.c : décoder une trame Ethernet + IPv4 + UDP, champ par champ */
#include <stdio.h>
#include <stdint.h>

/* Une trame UDP vers le port 53 (DNS), écrite à la main en hexadécimal */
uint8_t trame[] = {
    /* Ethernet : MAC destination, MAC source, EtherType */
    0x00,0x1a,0x2b,0x3c,0x4d,0x5e,  0x08,0x00,0x27,0x3a,0x5b,0x7c,  0x08,0x00,
    /* IPv4 : 20 octets */
    0x45,0x00,0x00,0x2e, 0x1c,0x46,0x40,0x00, 0x40,0x11,0x9b,0x1d,
    0xc0,0xa8,0x01,0x0a,  0xc0,0xa8,0x01,0x01,
    /* UDP : port source, port destination, longueur, somme de contrôle */
    0xd4,0x31, 0x00,0x35, 0x00,0x1a, 0x00,0x00,
    /* données (18 octets) */
    'E','N','S','B',' ','T','P',' ','r','e','s','e','a','u','x',' ','4','!'
};

/* lire 2 octets « gros-boutiste » (ordre réseau) */
int lire16(const uint8_t *p) { return (p[0] << 8) | p[1]; }

void mac(const char *nom, const uint8_t *p) {
    printf("  %-16s %02x:%02x:%02x:%02x:%02x:%02x\n", nom, p[0], p[1], p[2], p[3], p[4], p[5]);
}
void ip(const char *nom, const uint8_t *p) {
    printf("  %-16s %d.%d.%d.%d\n", nom, p[0], p[1], p[2], p[3]);
}

int main(void) {
    printf("Trame de %zu octets\n", sizeof trame);
    for (size_t i = 0; i < sizeof trame; i++)        /* vue « hexadécimale » */
        printf("%02x%s", trame[i], (i % 16 == 15) ? "\n" : " ");
    printf("\n");
    const uint8_t *eth = trame;
    printf("[Ethernet]\n");
    mac("MAC destination", eth);
    mac("MAC source", eth + 6);
    printf("  %-16s 0x%04x (%s)\n", "EtherType", lire16(eth + 12),
           lire16(eth + 12) == 0x0800 ? "IPv4" : "autre");

    const uint8_t *ipv4 = trame + 14;
    int ihl = (ipv4[0] & 0x0F) * 4;                  /* longueur de l'en-tête en octets */
    printf("[IPv4]\n");
    printf("  %-16s %d\n", "Version", ipv4[0] >> 4);
    printf("  %-16s %d octets\n", "En-tete", ihl);
    printf("  %-16s %d octets\n", "Longueur totale", lire16(ipv4 + 2));
    printf("  %-16s %d\n", "TTL", ipv4[8]);
    printf("  %-16s %d (%s)\n", "Protocole", ipv4[9],
           ipv4[9] == 17 ? "UDP" : ipv4[9] == 6 ? "TCP" : "autre");
    printf("  %-16s 0x%04x\n", "Checksum", lire16(ipv4 + 10));
    ip("IP source", ipv4 + 12);
    ip("IP destination", ipv4 + 16);

    const uint8_t *udp = ipv4 + ihl;
    printf("[UDP]\n");
    printf("  %-16s %d\n", "Port source", lire16(udp));
    printf("  %-16s %d%s\n", "Port destination", lire16(udp + 2),
           lire16(udp + 2) == 53 ? " (DNS)" : "");
    printf("  %-16s %d octets\n", "Longueur", lire16(udp + 4));
    printf("[Donnees] \"%.*s\"\n", lire16(udp + 4) - 8, (const char *)(udp + 8));
    return 0;
}
