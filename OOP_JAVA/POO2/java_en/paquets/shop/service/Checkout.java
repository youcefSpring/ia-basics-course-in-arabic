package shop.service;                       // another folder

import shop.model.Product;                  // I fetch Product from its package
import java.util.List;                      // and List from java.util

public class Checkout {                     // public: used by app
    public int total(List<Product> cart) {  // adds up the prices
        int sum = 0;                        // at the start
        for (Product p : cart) {            // each product
            sum = sum + p.getPrice();       // getPrice is public: allowed
        }                                   // end of for
        return sum;                         // the result
    }                                       // end of total
}                                           // end of class Checkout
