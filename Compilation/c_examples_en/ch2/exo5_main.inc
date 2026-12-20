
int main(void) {
    Node *right_side = binary('*',
        binary('+', leaf("price"), leaf("tax")),
        binary('-', leaf("price"), leaf("discount")));
    char result[16];
    generate(right_side, result);
    printf("total_price = %s\n", result);
    return 0;
}
