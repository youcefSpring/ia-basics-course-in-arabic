public class Anonymous {                          // the program
    public static void main(String[] args) {      // start
        // a class with no name that signs Discount
        Discount bigSale = new Discount() {
            @Override                             // I replace the inherited method
            public int apply(int price) {         // the promised method
                return price / 2;                 // half price
            }                                     // end of apply
        // end of the class with no name; the ";" ends the statement
        };
        // the same idea, in one line: a lambda
        Discount loyal = price -> price - 300;

        System.out.println(bigSale.apply(4000));  // 4000 / 2
        System.out.println(loyal.apply(4000));    // 4000 - 300
        System.out.println(bigSale.getClass().getName());  // the name invented by Java
    }                                             // end of main
}                                                 // end of class Anonymous

interface Discount {                              // a contract with ONE single method
    int apply(int price);                         // price before -> price after
}                                                 // end of interface Discount
