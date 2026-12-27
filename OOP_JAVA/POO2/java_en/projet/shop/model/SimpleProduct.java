package shop.model;                           // the data

public class SimpleProduct extends Product {  // the normal case
    public SimpleProduct(String name, int price, int quantity) {  // constructor
        super(name, price, quantity);         // the parent fills
    }                                         // end of SimpleProduct

    @Override                                 // I replace the inherited method
    public int netPrice() {                   // no discount
        return getPrice();                    // the basic price
    }                                         // end of netPrice

    @Override                                 // I replace the inherited method
    public String kind() {                    // the word in the file
        return "simple";                      // in small letters
    }                                         // end of kind
}                                             // end of class SimpleProduct
