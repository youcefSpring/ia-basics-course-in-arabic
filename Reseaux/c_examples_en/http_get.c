#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

/* A tiny browser : sends an HTTP GET request and prints the reply. */
int main(void)
{
    int s = socket(AF_INET, SOCK_STREAM, 0);         /* HTTP uses TCP */
    if (s < 0) { perror("socket"); return 1; }

    struct sockaddr_in server = {0};
    server.sin_family = AF_INET;
    server.sin_port = htons(8080);
    inet_pton(AF_INET, "127.0.0.1", &server.sin_addr);
    if (connect(s, (struct sockaddr *)&server, sizeof server) < 0) {
        perror("connect"); return 1;
    }

    const char *req = "GET /welcome.txt HTTP/1.0\r\n"
                      "Host: 127.0.0.1\r\n"
                      "\r\n";                        /* empty line = end */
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
