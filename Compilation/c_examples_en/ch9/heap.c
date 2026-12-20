#include <stdio.h>
#include <stdlib.h>

int *create_array(int size) {
    int *array = malloc(size * sizeof(int));     /* survives the function */
    if (array == NULL) exit(1);
    for (int i = 0; i < size; i++) array[i] = i * i;
    return array;
}

int main(void) {
    int *squares = create_array(5);
    for (int i = 0; i < 5; i++) printf("%d ", squares[i]);
    printf("\n");
    free(squares);      /* give the memory back */
    return 0;
}
