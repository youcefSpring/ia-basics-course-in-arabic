#include <stdio.h>

int main(void) {
    int adult = 1, enrolled = 0;
    if (adult) {
        if (enrolled)
            printf("adult and enrolled\n");
    } else
        printf("not adult\n");
    printf("end\n");
    return 0;
}
