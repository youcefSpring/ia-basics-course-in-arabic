/* ordre_octets.c : voir l'ordre des octets d'un nombre en mémoire */
#include <stdio.h>
#include <arpa/inet.h>   /* htons, htonl */

void afficher(const char *nom, const void *adr, int taille) {
    const unsigned char *o = adr;          /* on lit la mémoire octet par octet */
    printf("%-14s :", nom);
    for (int i = 0; i < taille; i++) printf(" %02X", o[i]);
    printf("\n");
}

int main(void) {
    unsigned short port = 8080;            /* 8080 = 0x1F90 */
    unsigned short port_reseau = htons(port);
    printf("port = %u (0x%04X)\n", port, port);
    afficher("en memoire PC", &port, 2);
    afficher("apres htons", &port_reseau, 2);
    printf("ntohs(...) = %u\n", ntohs(port_reseau));
    return 0;
}
