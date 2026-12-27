public class Always {                                 // the program
    public static void main(String[] args) {          // start
        order("5");                                   // a good customer
        order("five");                                // a careless customer
    }                                                 // end of main

    static void order(String text) {                  // processes an order
        System.out.println("Connection open");        // at the start
        try {                                         // I try
            System.out.println("Quantity: " + Integer.parseInt(text));  // can break
        } catch (NumberFormatException e) {           // if the text is bad
            System.out.println("Invalid quantity");   // I explain
        } finally {                                   // in ALL cases
            System.out.println("Connection closed");  // I tidy up
        }                                             // end of finally
    }                                                 // end of order
}                                                     // end of class Always
