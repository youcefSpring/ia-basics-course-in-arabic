#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

/* Serveur TCP : accepte UN client, lit sa question, repond. */
int main(void)
{
    int s = socket(AF_INET, SOCK_STREAM, 0);         /* SOCK_STREAM = TCP */
    if (s < 0) { perror("socket"); return 1; }
    int oui = 1;
    setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &oui, sizeof oui);

    struct sockaddr_in moi = {0};
    moi.sin_family = AF_INET;
    moi.sin_port = htons(6000);
    moi.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (bind(s, (struct sockaddr *)&moi, sizeof moi) < 0) { perror("bind"); return 1; }
    listen(s, 5);                                    /* file d'attente : 5 */
    printf("Serveur : j'attends sur le port 6000...\n");

    int c = accept(s, NULL, NULL);                   /* poignee de main finie */
    if (c < 0) { perror("accept"); return 1; }
    char buf[100];
    int n = read(c, buf, sizeof buf - 1);
    if (n < 0) { perror("read"); return 1; }
    buf[n] = '\0';
    printf("Serveur : question \"%s\"\n", buf);

    const char *rep = "Note du module Reseaux : 15/20";
    write(c, rep, strlen(rep));
    close(c);                                        /* fermeture (FIN) */
    close(s);
    return 0;
}
