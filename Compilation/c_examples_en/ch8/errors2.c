struct Point { int x, y; };
struct Pixel { int x, y; };

int main(void) {
    struct Point point = {1, 2};
    struct Pixel pixel;
    double real = 7.5;
    int remainder = real % 2;   /* % requires two integers */
    pixel = point;              /* two structs with different names */
    int sum = point + 1;        /* + on a struct */
    return remainder + sum + pixel.x;
}
