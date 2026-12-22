#include <stdio.h>
#include <stdint.h>

/* En-tête d'une trame Ethernet (norme 802.3 / Ethernet II) : 14 octets. */
struct entete_ethernet {
    uint8_t  mac_dst[6];     /* adresse MAC de destination */
    uint8_t  mac_src[6];     /* adresse MAC de la source */
    uint16_t type;           /* 0x0800 = IPv4, 0x0806 = ARP, 0x86DD = IPv6 */
};

void afficher_mac(const char *nom, const uint8_t m[6])
{
    printf("%s : %02X:%02X:%02X:%02X:%02X:%02X", nom,
           m[0], m[1], m[2], m[3], m[4], m[5]);
    if (m[0] & 1)                                    /* bit I/G du 1er octet */
        printf("  (diffusion/groupe)");
    else
        printf("  (une seule carte, fabricant %02X:%02X:%02X)", m[0], m[1], m[2]);
    printf("\n");
}

int main(void)
{
    struct entete_ethernet e = {
        {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF},       /* à tout le monde */
        {0x08, 0x00, 0x27, 0x3A, 0x5B, 0x7C},
        0x0806 };
    afficher_mac("Destination", e.mac_dst);
    afficher_mac("Source     ", e.mac_src);
    printf("Type        : 0x%04X (ARP)\n", e.type);
    printf("Taille de l'en-tete : %zu octets\n", sizeof e);
    return 0;
}
