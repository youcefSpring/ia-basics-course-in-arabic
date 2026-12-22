#include <stdio.h>
#include <string.h>
#include <netdb.h>
#include <arpa/inet.h>

/* Demander au systeme (et donc au DNS) l'adresse IP d'un nom. */
int main(void)
{
    struct addrinfo indice = {0}, *res, *p;
    indice.ai_family = AF_UNSPEC;          /* IPv4 ou IPv6 */
    indice.ai_socktype = SOCK_STREAM;

    int err = getaddrinfo("localhost", "80", &indice, &res);
    if (err != 0) { printf("Erreur : %s\n", gai_strerror(err)); return 1; }

    for (p = res; p != NULL; p = p->ai_next) {
        char texte[INET6_ADDRSTRLEN];
        void *adr;
        if (p->ai_family == AF_INET)
            adr = &((struct sockaddr_in *)p->ai_addr)->sin_addr;
        else
            adr = &((struct sockaddr_in6 *)p->ai_addr)->sin6_addr;
        inet_ntop(p->ai_family, adr, texte, sizeof texte);
        printf("localhost -> %s (%s)\n", texte, p->ai_family == AF_INET ? "IPv4" : "IPv6");
    }
    freeaddrinfo(res);
    return 0;
}
