#include <stdio.h>

void advance(const char **cursor_address) {
    (*cursor_address)++;    /* move the reading cursor */
}

int main(void) {
    const char *source_text = "abc";
    const char *cursor = source_text;
    advance(&cursor);
    printf("%c\n", *cursor);
    return 0;
}
