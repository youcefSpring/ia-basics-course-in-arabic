public class E23 {                                        // what will this program show?
    public static void main(String[] args) {              // start
        System.out.println(average(2));                   // first call
        System.out.println(average(0));                   // second call
    }                                                     // end of main

    static String average(int customers) {                // returns a text
        try {                                             // I try
            System.out.println("A " + 9000 / customers);  // breaks if customers is 0
            return "normal return";                       // normal end
        } catch (ArithmeticException e) {                 // customers was 0
            System.out.println("B");                      // trace
            return "catch return";                        // end after an error
        } finally {                                       // before giving back control, always
            System.out.println("C");                      // trace
        }                                                 // end of finally
    }                                                     // end of average
}                                                         // end of class E23
