struct Point { int x, y; };
struct Pixel { int x, y; };

int main(void) {
    struct Point point = {1, 2};
    struct Pixel pixel;
    double reel = 7.5;
    int reste = reel % 2;   /* % exige deux entiers */
    pixel = point;          /* deux struct de noms differents */
    int somme = point + 1;  /* + sur une struct */
    return reste + somme + pixel.x;
}
