/* tcp_serveur.c : serveur « heure du serveur » TCP sur 127.0.0.1:9001 */
#include <stdio.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(void) {
    int s = socket(AF_INET, SOCK_STREAM, 0);         /* 1. une prise TCP */
    int oui = 1;
    setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &oui, sizeof oui);
    struct sockaddr_in moi = {0};
    moi.sin_family = AF_INET;
    moi.sin_port = htons(9001);
    moi.sin_addr.s_addr = inet_addr("127.0.0.1");
    if (bind(s, (struct sockaddr *)&moi, sizeof moi) < 0) { perror("bind"); return 1; }
    listen(s, 5);                                    /* 2. accepter jusqu'à 5 en attente */
    printf("Serveur TCP en ecoute sur 127.0.0.1:9001\n");
    fflush(stdout);
    for (int n = 0; n < 2; n++) {                    /* 2 clients puis on s'arrête */
        struct sockaddr_in client;
        socklen_t lg = sizeof client;
        int c = accept(s, (struct sockaddr *)&client, &lg);   /* 3. un client arrive */
        char nom[50];
        int r = recv(c, nom, sizeof nom - 1, 0);     /* 4. lire son nom */
        nom[r] = '\0';
        char rep[120];
        time_t t = time(NULL);
        strftime(rep, sizeof rep, "%H:%M:%S", localtime(&t));
        char msg[200];
        snprintf(msg, sizeof msg, "Salam %s, il est %s au serveur", nom, rep);
        send(c, msg, strlen(msg), 0);                /* 5. répondre */
        printf("Client %s:%d (%s) servi\n", inet_ntoa(client.sin_addr), ntohs(client.sin_port), nom);
        fflush(stdout);
        close(c);                                    /* 6. fermer CETTE connexion */
    }
    close(s);
    return 0;
}
