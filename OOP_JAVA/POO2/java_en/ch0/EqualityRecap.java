public class EqualityRecap {                  // the program
    static int count = 0;                     // static: one single box for the whole class

    public static void main(String[] args) {  // start
        String a = new String("bag");         // a first object
        String b = new String("bag");         // a second object, same text
        System.out.println(a == b);           // the SAME object? no
        System.out.println(a.equals(b));      // the same CONTENT? yes
        count();                              // first call
        count();                              // second call
        System.out.println(count);            // the shared box holds 2
    }                                         // end of main

    static void count() {                     // called without an object
        count++;                              // adds 1
    }                                         // end of count
}                                             // end of class EqualityRecap
