package shop.model;                         // the data

public class SaleProduct extends Product {  // a product on sale
    public SaleProduct(String name, int price, int quantity) {  // constructor
        super(name, price, quantity);       // the parent fills
    }                                       // end of SaleProduct

    @Override                               // I replace the inherited method
    public int netPrice() {                 // 20% discount
        return getPrice() * 80 / 100;       // 80% is left
    }                                       // end of netPrice

    @Override                               // I replace the inherited method
    public String kind() {                  // the word in the file
        return "sale";                      // in small letters
    }                                       // end of kind
}                                           // end of class SaleProduct
