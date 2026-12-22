#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(void)
{
    int s = socket(AF_INET, SOCK_STREAM, 0);
    if (s < 0) { perror("socket"); return 1; }

    struct sockaddr_in serveur = {0};
    serveur.sin_family = AF_INET;
    serveur.sin_port = htons(6000);
    inet_pton(AF_INET, "127.0.0.1", &serveur.sin_addr);

    /* connect() lance la poignee de main SYN, SYN-ACK, ACK */
    if (connect(s, (struct sockaddr *)&serveur, sizeof serveur) < 0) {
        perror("connect"); return 1;
    }
    const char *q = "matricule 2024123";
    write(s, q, strlen(q));

    char buf[100];
    int n = read(s, buf, sizeof buf - 1);
    if (n < 0) { perror("read"); return 1; }
    buf[n] = '\0';
    printf("Client  : reponse \"%s\"\n", buf);
    close(s);
    return 0;
}
