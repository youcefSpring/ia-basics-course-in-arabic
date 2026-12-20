
int main(void) {
    /* position = initial + rate * 60 */
    Node *right_side = binary('+', leaf("initial"),
                          binary('*', leaf("rate"), leaf("60.0")));
    char result[16];
    generate(right_side, result);
    printf("position = %s\n", result);
    return 0;
}
