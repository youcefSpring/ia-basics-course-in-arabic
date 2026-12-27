public class Jumps {                             // follow the path of an exception
    public static void main(String[] args) {     // start
        try {                                    // the net is here
            report();                            // I call report
        } catch (ArithmeticException e) {        // the first net found
            System.out.println("main catches");  // the error ends here
        }                                        // end of catch
        System.out.println("next");              // the program continues
    }                                            // end of main

    static void report() {                       // no net
        average();                               // I call average
        System.out.println("report ends");       // skipped
    }                                            // end of report

    static void average() {                      // no net
        int customers = 0;                       // no customer
        System.out.println(9000 / customers);    // 9000 / 0: it breaks
        System.out.println("average ends");      // skipped
    }                                            // end of average
}                                                // end of class Jumps
