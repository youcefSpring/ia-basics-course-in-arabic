public class StaticNested {                        // the program
    private static int number = 0;                 // shared counter

    static class Ticket {                          // static: no outer object needed
        int n;                                     // the number of this help ticket

        Ticket() {                                 // constructor
            // we only see the static members of the outer class
            number++;                              // one more ticket
            n = number;                            // I keep my number
        }                                          // end of Ticket
    }                                              // end of class Ticket

    public static void main(String[] args) {       // start
        Ticket a = new StaticNested.Ticket();      // full name: Outer.Inner
        Ticket b = new Ticket();                   // short name: we are in the class
        System.out.println(a.n + " then " + b.n);  // the two numbers

        // LOCAL record: it exists only in main
        record Review(int stars, String text) { }
        System.out.println(new Review(5, "Fast answer"));  // shows its two values
    }                                              // end of main
}                                                  // end of class StaticNested
