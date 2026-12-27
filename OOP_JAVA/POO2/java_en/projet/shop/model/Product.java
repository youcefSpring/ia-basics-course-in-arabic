package shop.model;                       // the data

public abstract class Product {           // abstract: you must choose a kind
    private final String name;            // never changes
    private final int price;              // in dinars
    private int quantity;                 // changes at each sale

    protected Product(String name, int price, int quantity) {  // called by the children
        if (price < 0 || quantity < 0) {  // absurd values
            throw new IllegalArgumentException("negative value: " + name);  // I refuse
        }                                 // end of if
        this.name = name;                 // fills the name
        this.price = price;               // fills the price
        this.quantity = quantity;         // fills the quantity
    }                                     // end of Product

    public abstract int netPrice();       // empty box: each kind has its own calculation

    public abstract String kind();        // empty box: the word written in the file

    public String getName() {             // getter
        return name;                      // returns the name
    }                                     // end of getName

    public int getPrice() {               // getter
        return price;                     // returns the basic price
    }                                     // end of getPrice

    public int getQuantity() {            // getter
        return quantity;                  // returns the quantity
    }                                     // end of getQuantity

    public void remove(int n) {           // after a sale
        quantity = quantity - n;          // the store has already checked
    }                                     // end of remove

    public String toLine() {              // the object -> a line of the file
        // example: simple;Bag;3500;4
        return kind() + ";" + name + ";" + price + ";" + quantity;
    }                                     // end of toLine
}                                         // end of class Product
