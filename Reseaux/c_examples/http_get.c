#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

/* Un mini-navigateur : envoie une requete HTTP GET et affiche la reponse. */
int main(void)
{
    int s = socket(AF_INET, SOCK_STREAM, 0);         /* HTTP utilise TCP */
    if (s < 0) { perror("socket"); return 1; }

    struct sockaddr_in serveur = {0};
    serveur.sin_family = AF_INET;
    serveur.sin_port = htons(8080);
    inet_pton(AF_INET, "127.0.0.1", &serveur.sin_addr);
    if (connect(s, (struct sockaddr *)&serveur, sizeof serveur) < 0) {
        perror("connect"); return 1;
    }

    const char *req = "GET /bienvenue.txt HTTP/1.0\r\n"
                      "Host: 127.0.0.1\r\n"
                      "\r\n";                        /* ligne vide = fin */
    write(s, req, strlen(req));

    char buf[1024];
    int n;
    while ((n = read(s, buf, sizeof buf - 1)) > 0) {
        buf[n] = '\0';
        printf("%s", buf);
    }
    close(s);
    return 0;
}
