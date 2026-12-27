public class Payments {                             // the program
    public static void main(String[] args) {        // start
        pay(new EdahabiaCard(), 2500);              // an object that can pay
        pay(new Cash(), 2500);                      // another one, very different
    }                                               // end of main

    static void pay(Payment payment, int amount) {  // accepts ANY Payment object
        // without knowing which one
        System.out.println(payment.name() + ": " + payment.total(amount) + " DA");
    }                                               // end of pay
}                                                   // end of class Payments

// a contract: the list of what you must be able to do
interface Payment {
    String name();                                  // promise 1: give its name

    int fee(int amount);                            // promise 2: give the fee

    default int total(int amount) {                 // default: method already written, free
        return amount + fee(amount);                // uses promise 2
    }                                               // end of total
}                                                   // end of interface Payment

class EdahabiaCard implements Payment {             // I sign the contract
    @Override                                       // I replace the inherited method
    public String name() {                          // public is required here
        return "Edahabia card";                     // promise 1 kept
    }                                               // end of name

    @Override                                       // I replace the inherited method
    public int fee(int amount) {                    // promise 2
        return 0;                                   // no fee in our example
    }                                               // end of fee
}                                                   // end of class EdahabiaCard

class Cash implements Payment {                     // another one who signs
    @Override                                       // I replace the inherited method
    public String name() {                          // promise 1
        return "Cash on delivery";                  // its name
    }                                               // end of name

    @Override                                       // I replace the inherited method
    public int fee(int amount) {                    // promise 2
        return amount * 2 / 100;                    // 2%: the driver carries the money
    }                                               // end of fee
}                                                   // end of class Cash
