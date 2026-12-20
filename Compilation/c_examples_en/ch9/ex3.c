#include <stdio.h>

int global_counter = 5;

void modify(int copy, int *address) {
    copy = copy + 1;
    *address = *address + 1;
    global_counter = global_counter + 1;
}

int main(void) {
    int value = 1, target = 1;
    modify(value, &target);
    modify(value, &target);
    printf("value=%d target=%d global_counter=%d\n", value, target, global_counter);
    return 0;
}
