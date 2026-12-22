#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(void)
{
    int s = socket(AF_INET, SOCK_DGRAM, 0);
    if (s < 0) { perror("socket"); return 1; }

    struct sockaddr_in serveur = {0};
    serveur.sin_family = AF_INET;
    serveur.sin_port = htons(5000);
    inet_pton(AF_INET, "127.0.0.1", &serveur.sin_addr);

    const char *msg = "salam ensb";
    sendto(s, msg, strlen(msg), 0, (struct sockaddr *)&serveur, sizeof serveur);

    char buf[100];
    int n = recvfrom(s, buf, sizeof buf - 1, 0, NULL, NULL);
    if (n < 0) { perror("recvfrom"); return 1; }
    buf[n] = '\0';
    printf("Client  : reponse \"%s\"\n", buf);
    close(s);
    return 0;
}
