package shop.model;                           // 1st line: the folder of this class

public class Product {                        // public: visible in all packages
    private final String name;                // hidden
    private final int price;                  // hidden
    // nothing in front: visible only in shop.model
    int stock = 10;

    public Product(String name, int price) {  // public: we can make it elsewhere
        this.name = name;                     // fills the name
        this.price = price;                   // fills the price
    }                                         // end of Product

    public String getName() {                 // public getter
        return name;                          // returns the name
    }                                         // end of getName

    public int getPrice() {                   // public getter
        return price;                         // returns the price
    }                                         // end of getPrice
}                                             // end of class Product
