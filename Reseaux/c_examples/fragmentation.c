#include <stdio.h>

int main(void)
{
    int total = 4000;             /* taille du paquet IP (en-tete compris) */
    int entete = 20;              /* en-tete IPv4 sans options              */
    int mtu = 1500;               /* plus grand paquet accepte par Ethernet */

    int donnees = total - entete;              /* 3980 octets a envoyer */
    int par_fragment = (mtu - entete) / 8 * 8; /* multiple de 8 : 1480  */
    int deplacement = 0;                       /* en octets             */

    printf("Frag  Donnees  Offset(x8)  MF\n");
    for (int n = 1; donnees > 0; n++) {
        int part = donnees > par_fragment ? par_fragment : donnees;
        donnees -= part;
        printf("%4d  %7d  %10d  %2d\n", n, part, deplacement / 8, donnees > 0);
        deplacement += part;
    }
    return 0;
}
