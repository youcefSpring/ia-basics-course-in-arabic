/* tcp_client.c: connects to the server, sends its name, prints the reply */
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

int main(int argc, char *argv[]) {
    const char *name = (argc > 1) ? argv[1] : "Amine";
    int s = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in server = {0};
    server.sin_family = AF_INET;
    server.sin_port = htons(9001);
    server.sin_addr.s_addr = inet_addr("127.0.0.1");
    if (connect(s, (struct sockaddr *)&server, sizeof server) < 0) {   /* handshake */
        perror("connect"); return 1;
    }
    send(s, name, strlen(name), 0);
    char buf[200];
    int r = recv(s, buf, sizeof buf - 1, 0);
    buf[r] = '\0';
    printf("%s\n", buf);
    close(s);
    return 0;
}
