#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

/* UDP "echo" server : it sends back each message it gets, in capitals. */
int main(void)
{
    int s = socket(AF_INET, SOCK_DGRAM, 0);          /* SOCK_DGRAM = UDP */
    if (s < 0) { perror("socket"); return 1; }

    struct sockaddr_in me = {0};
    me.sin_family = AF_INET;
    me.sin_port = htons(5000);                       /* port 5000 */
    me.sin_addr.s_addr = htonl(INADDR_LOOPBACK);     /* 127.0.0.1 */
    if (bind(s, (struct sockaddr *)&me, sizeof me) < 0) { perror("bind"); return 1; }

    char buf[100];
    struct sockaddr_in client;
    socklen_t len = sizeof client;
    int n = recvfrom(s, buf, sizeof buf - 1, 0, (struct sockaddr *)&client, &len);
    if (n < 0) { perror("recvfrom"); return 1; }
    buf[n] = '\0';
    printf("Server : got \"%s\" from %s:%d\n", buf,
           inet_ntoa(client.sin_addr), ntohs(client.sin_port));

    for (int i = 0; i < n; i++)
        if (buf[i] >= 'a' && buf[i] <= 'z') buf[i] -= 32;
    sendto(s, buf, n, 0, (struct sockaddr *)&client, len);
    close(s);
    return 0;
}
