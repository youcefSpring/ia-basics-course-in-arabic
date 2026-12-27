package shop.storage;                         // keep the data

import shop.model.Product;                    // comes from model
import java.io.IOException;                   // the possible error
import java.util.List;                        // a list

// the contract: a file today, a database tomorrow
public interface Repository {
    List<Product> load() throws IOException;  // read everything

    void save(List<Product> products) throws IOException;  // write everything
}                                             // end of interface Repository
