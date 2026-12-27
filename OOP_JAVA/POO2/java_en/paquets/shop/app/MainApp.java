package shop.app;                             // the package of the program

import shop.model.Product;                    // comes from model
import shop.service.Checkout;                 // comes from service
import java.util.List;                        // comes from Java

public class MainApp {                        // the class to run
    public static void main(String[] args) {  // start
        // 2 products
        List<Product> cart = List.of(new Product("Bag", 3500), new Product("Watch", 4200));
        // the service computes
        System.out.println("Total: " + new Checkout().total(cart) + " DA");
    }                                         // end of main
}                                             // end of class MainApp
