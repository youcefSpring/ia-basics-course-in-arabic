#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(void)
{
    int s = socket(AF_INET, SOCK_STREAM, 0);
    if (s < 0) { perror("socket"); return 1; }

    struct sockaddr_in server = {0};
    server.sin_family = AF_INET;
    server.sin_port = htons(6000);
    inet_pton(AF_INET, "127.0.0.1", &server.sin_addr);

    /* connect() starts the handshake SYN, SYN-ACK, ACK */
    if (connect(s, (struct sockaddr *)&server, sizeof server) < 0) {
        perror("connect"); return 1;
    }
    const char *q = "student id 2024123";
    write(s, q, strlen(q));

    char buf[100];
    int n = read(s, buf, sizeof buf - 1);
    if (n < 0) { perror("read"); return 1; }
    buf[n] = '\0';
    printf("Client : reply \"%s\"\n", buf);
    close(s);
    return 0;
}
