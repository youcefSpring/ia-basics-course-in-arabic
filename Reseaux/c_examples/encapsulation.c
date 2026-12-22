#include <stdio.h>
#include <string.h>

/* Chaque couche ajoute son en-tête devant les données de la couche du dessus. */
struct segment { int port_src, port_dst; char donnees[32]; };   /* couche 4 */
struct paquet  { char ip_src[16], ip_dst[16]; struct segment seg; }; /* couche 3 */
struct trame   { char mac_dst[18]; struct paquet pqt; int crc; };  /* couche 2 */

int main(void)
{
    struct trame t;
    strcpy(t.pqt.seg.donnees, "GET /notes");      /* message de l'application */
    t.pqt.seg.port_src = 50000;                   /* transport : les ports */
    t.pqt.seg.port_dst = 80;
    strcpy(t.pqt.ip_src, "192.168.1.10");         /* réseau : les adresses IP */
    strcpy(t.pqt.ip_dst, "193.194.83.10");
    strcpy(t.mac_dst, "08:00:27:3a:5b:7c");       /* liaison : l'adresse MAC */
    t.crc = 1234;                                 /* + le code de contrôle */

    printf("Application : %s\n", t.pqt.seg.donnees);
    printf("Transport   : [%d -> %d] %s\n", t.pqt.seg.port_src,
           t.pqt.seg.port_dst, t.pqt.seg.donnees);
    printf("Reseau      : [%s -> %s] [segment]\n", t.pqt.ip_src, t.pqt.ip_dst);
    printf("Liaison     : [%s] [paquet] [CRC %d]\n", t.mac_dst, t.crc);
    printf("Taille d'une trame en memoire : %zu octets\n", sizeof t);
    return 0;
}
