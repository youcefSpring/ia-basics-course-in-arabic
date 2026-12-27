public class ClassRecap {                          // the program
    public static void main(String[] args) {       // start
        Product p = new Product("Charger", 1500);  // new makes an object
        p.lower(200);                              // I ask the object to change its price
        System.out.println(p);                     // Java calls p.toString()
        p.lower(5000);                             // refused: the price would be negative
        System.out.println(p.getPrice());          // I read the price with the getter
    }                                              // end of main
}                                                  // end of class ClassRecap

class Product {                                    // the mould
    private String name;                           // hidden attribute
    private int price;                             // hidden attribute, in dinars

    Product(String name, int price) {              // constructor: fills the object
        // this.name = the attribute; name = the parameter
        this.name = name;
        this.price = price;                        // same for the price
    }                                              // end of Product

    int getPrice() {                               // getter: read, do not change
        return price;                              // returns the value
    }                                              // end of getPrice

    void lower(int amount) {                       // a method: an action
        if (amount <= price) {                     // I protect the attribute
            price = price - amount;                // new price
        }                                          // end of if
    }                                              // end of lower

    @Override                                      // I replace the inherited method
    public String toString() {                     // the text of the object
        return name + ": " + price + " DA";        // example: Charger: 1300 DA
    }                                              // end of toString
}                                                  // end of class Product
