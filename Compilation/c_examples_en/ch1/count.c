#include <stdio.h>
#include <ctype.h>

int main(void) {
    const char *text = "total = a1 + 250;";
    int letter_count = 0, digit_count = 0, other_count = 0;
    for (int position = 0; text[position] != '\0'; position++) {
        char character = text[position];
        if (isalpha(character))       letter_count++;
        else if (isdigit(character))  digit_count++;
        else if (character != ' ')    other_count++;
    }
    printf("%d letters, %d digits, %d others\n", letter_count, digit_count, other_count);
    return 0;
}
