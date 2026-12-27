import java.util.ArrayList;                              // the list
import java.util.Collections;                            // sort: to sort
import java.util.Comparator;                             // the contract "who goes first?"

public class E12 {                                       // the program
    public static void main(String[] args) {             // start
        ArrayList<Product> l = new ArrayList<>();        // three products
        l.add(new Product("Bag", 3500));                 // the first
        l.add(new Product("Cable", 500));                // the second
        l.add(new Product("Watch", 4200));               // the third
        Collections.sort(l, new Comparator<Product>() {  // anonymous class
            @Override                                    // I replace the inherited method
            public int compare(Product a, Product b) {   // Java calls it for each pair
                return a.price - b.price;                // negative: a goes before b
            }                                            // end of compare
        });                                              // end of the anonymous class
        for (Product p : l) {                            // in the new order
            System.out.println(p.name + " " + p.price);  // I display
        }                                                // end of for
    }                                                    // end of main
}                                                        // end of class E12

class Product {                                          // a simple product
    String name;                                         // its name
    int price;                                           // its price

    Product(String name, int price) {                    // constructor
        this.name = name;                                // fills the name
        this.price = price;                              // fills the price
    }                                                    // end of Product
}                                                        // end of class Product
