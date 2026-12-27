public class MyException {                                // the program
    public static void main(String[] args) {              // start
        Item cable = new Item("Cable", 5);                // 5 in stock
        try {                                             // I try to sell
            cable.sell(3);                                // 5 - 3 = 2: possible
            cable.sell(4);                                // 4 > 2: refused
            System.out.println("All sold");               // skipped
        } catch (InsufficientStockException e) {          // my type of error
            System.out.println(e.getMessage());           // my message
            System.out.println("Missing: " + e.getMissing());  // my information
        }                                                 // end of catch
    }                                                     // end of main
}                                                         // end of class MyException

class InsufficientStockException extends Exception {      // an exception is a class
    private final int missing;                            // one more piece of information

    InsufficientStockException(String name, int missing) {  // constructor
        super("Not enough stock: " + name);               // the message, stored by the parent
        this.missing = missing;                           // keeps the number
    }                                                     // end of InsufficientStockException

    int getMissing() {                                    // getter
        return missing;                                   // returns the number
    }                                                     // end of getMissing
}                                                         // end of class

class Item {                                              // an item we sell
    private final String name;                            // its name
    private int stock;                                    // its quantity

    Item(String name, int stock) {                        // constructor
        this.name = name;                                 // fills the name
        this.stock = stock;                               // fills the stock
    }                                                     // end of Item

    void sell(int n) throws InsufficientStockException {  // throws: warns
        if (n > stock) {                                  // not enough
            throw new InsufficientStockException(name, n - stock);  // throw: throws the error
        }                                                 // end of if
        stock = stock - n;                                // otherwise, I remove
        System.out.println("Sold: " + n + ", left " + stock);  // I confirm
    }                                                     // end of sell
}                                                         // end of class Item
