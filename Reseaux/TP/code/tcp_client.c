/* tcp_client.c : se connecte au serveur, envoie son nom, affiche la réponse */
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(int argc, char *argv[]) {
    const char *nom = (argc > 1) ? argv[1] : "Amine";
    int s = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in serveur = {0};
    serveur.sin_family = AF_INET;
    serveur.sin_port = htons(9001);
    serveur.sin_addr.s_addr = inet_addr("127.0.0.1");
    if (connect(s, (struct sockaddr *)&serveur, sizeof serveur) < 0) {  /* poignée de main */
        perror("connect"); return 1;
    }
    send(s, nom, strlen(nom), 0);
    char buf[200];
    int r = recv(s, buf, sizeof buf - 1, 0);
    buf[r] = '\0';
    printf("%s\n", buf);
    close(s);
    return 0;
}
