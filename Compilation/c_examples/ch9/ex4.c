#include <stdio.h>
#include <stdlib.h>

int *bon(void) {
    int *bloc = malloc(sizeof(int));
    *bloc = 42;
    return bloc;       /* bloc pointe dans le tas : il survit */
}

int main(void) {
    int *resultat = bon();
    printf("%d\n", *resultat);
    free(resultat);
    return 0;
}
