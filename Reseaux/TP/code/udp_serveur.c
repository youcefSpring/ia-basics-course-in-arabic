/* udp_serveur.c : serveur « écho » UDP sur 127.0.0.1:9000 */
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>   /* socket, sockaddr_in, htons, inet_ntoa */

int main(void) {
    int s = socket(AF_INET, SOCK_DGRAM, 0);          /* 1. une prise UDP */
    struct sockaddr_in moi = {0};
    moi.sin_family = AF_INET;
    moi.sin_port = htons(9000);                      /* port en ordre réseau */
    moi.sin_addr.s_addr = inet_addr("127.0.0.1");
    if (bind(s, (struct sockaddr *)&moi, sizeof moi) < 0) {  /* 2. réserver le port */
        perror("bind"); return 1;
    }
    printf("Serveur UDP pret sur 127.0.0.1:9000\n");
    fflush(stdout);
    for (int n = 0; n < 2; n++) {                    /* on traite 2 messages puis on s'arrête */
        char buf[100];
        struct sockaddr_in client;
        socklen_t lg = sizeof client;
        int r = recvfrom(s, buf, sizeof buf - 1, 0, (struct sockaddr *)&client, &lg);
        buf[r] = '\0';
        printf("Recu de %s:%d -> \"%s\"\n", inet_ntoa(client.sin_addr), ntohs(client.sin_port), buf);
        fflush(stdout);
        sendto(s, buf, r, 0, (struct sockaddr *)&client, lg);   /* 3. renvoyer (écho) */
    }
    close(s);
    return 0;
}
