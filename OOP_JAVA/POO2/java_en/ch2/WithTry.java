public class WithTry {                                    // the program
    public static void main(String[] args) {              // start
        System.out.println("Start");                      // step 1
        try {                                             // I try
            int customers = 0;                            // no customer today
            int mean = 9000 / customers;                  // it breaks: we jump to the catch
            System.out.println("Average cart: " + mean);  // skipped
        } catch (ArithmeticException e) {                 // I catch this error
            System.out.println("Impossible: " + e.getMessage());  // I explain
        }                                                 // end of catch
        System.out.println("End");                        // the program continues
    }                                                     // end of main
}                                                         // end of class WithTry
