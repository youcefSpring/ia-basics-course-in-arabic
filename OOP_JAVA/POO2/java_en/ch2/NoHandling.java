//! plante
public class NoHandling {                               // the program
    public static void main(String[] args) {            // start
        System.out.println("Start");                    // is displayed
        int mean = averageCart(9000, 0);                // zero customers!
        System.out.println("End: " + mean);             // never executed
    }                                                   // end of main

    static int averageCart(int sales, int customers) {  // sales per customer
        return sales / customers;                       // division by zero: it breaks here
    }                                                   // end of averageCart
}                                                       // end of class NoHandling
