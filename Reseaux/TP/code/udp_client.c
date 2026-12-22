/* udp_client.c : envoie un message au serveur écho et affiche la réponse */
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(int argc, char *argv[]) {
    const char *msg = (argc > 1) ? argv[1] : "Salam";
    int s = socket(AF_INET, SOCK_DGRAM, 0);
    struct sockaddr_in serveur = {0};
    serveur.sin_family = AF_INET;
    serveur.sin_port = htons(9000);
    serveur.sin_addr.s_addr = inet_addr("127.0.0.1");

    sendto(s, msg, strlen(msg), 0, (struct sockaddr *)&serveur, sizeof serveur);
    char buf[100];
    int r = recvfrom(s, buf, sizeof buf - 1, 0, NULL, NULL);  /* attendre l'écho */
    buf[r] = '\0';
    printf("Envoye : %s | Reponse : %s\n", msg, buf);
    close(s);
    return 0;
}
