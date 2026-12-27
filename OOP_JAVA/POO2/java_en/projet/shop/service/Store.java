package shop.service;                                // the business rules

import shop.error.SaleException;                     // our exception
import shop.model.Product;                           // the data
import shop.storage.Repository;                      // the contract, not the file
import shop.storage.SalesJournal;                    // the past sales
import java.io.IOException;                          // the disk error
import java.util.List;                               // a list

public class Store {                                 // everything goes through it
    private final SalesJournal journal;              // the sales
    private final Repository repository;             // where to keep
    private final List<Product> products;            // in memory

    // we give it a repository
    public Store(Repository repository, SalesJournal journal) throws IOException {
        this.journal = journal;                      // it keeps it too
        this.repository = repository;                // it keeps it
        this.products = repository.load();           // it reads the stock
    }                                                // end of Store

    public List<Product> getProducts() {             // for the display
        return products;                             // the list
    }                                                // end of getProducts

    public Analysis analyze() throws IOException {   // the figures of the moment
        return new Analysis(journal.read());         // reads the whole journal again
    }                                                // end of analyze

    public void add(Product p) throws IOException {  // a new product
        products.add(p);                             // in memory
        repository.save(products);                   // on the disk
    }                                                // end of add

    // returns the amount
    public int sell(String name, int n) throws SaleException, IOException {
        if (n <= 0) {                                // absurd quantity
            throw new SaleException("Invalid quantity: " + n);  // refusal 1
        }                                            // end of if
        for (Product p : products) {                 // I search
            if (p.getName().equals(name)) {          // found
                if (n > p.getQuantity()) {           // not enough
                    // refusal 2
                    throw new SaleException("Not enough stock: left " + p.getQuantity());
                }                                    // end of if
                p.remove(n);                         // in memory
                repository.save(products);           // on the disk
                int amount = n * p.netPrice();       // the amount
                journal.write(name, amount);         // one more line in the journal
                return amount;                       // for the display
            }                                        // end of if
        }                                            // end of for
        throw new SaleException("Unknown product: " + name);  // refusal 3
    }                                                // end of sell
}                                                    // end of class Store
