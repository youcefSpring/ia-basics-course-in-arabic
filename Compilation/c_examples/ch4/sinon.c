#include <stdio.h>

int main(void) {
    int majeur = 1, inscrit = 0;
    if (majeur)
        if (inscrit)
            printf("majeur et inscrit\n");
    else
        printf("majeur mais pas inscrit ?\n");
    return 0;
}
