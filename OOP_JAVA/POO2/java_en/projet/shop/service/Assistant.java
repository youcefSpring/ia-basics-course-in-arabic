package shop.service;                                  // the package

import shop.model.Product;                             // a product
import java.io.IOException;                            // unreadable journal

// the shop agent: it chooses a tool, then it replies
public class Assistant {
    private final Store store;                         // its data

    // the possible decisions
    private sealed interface Decision permits SeeStock, SeeSales, Help { }

    private record SeeStock(String name) implements Decision { }  // look for a product

    private record SeeSales() implements Decision { }  // analyze the journal

    private record Help() implements Decision { }      // explain

    public Assistant(Store store) {                    // constructor
        this.store = store;                            // keeps the store
    }                                                  // end of Assistant

    private Decision choose(String question) {         // the simulated brain
        for (Product p : store.getProducts()) {        // is a product named?
            // capital letters do not matter
            if (question.toLowerCase().contains(p.getName().toLowerCase())) {
                return new SeeStock(p.getName());      // tool: the stock
            }                                          // end of if
        }                                              // end of for
        return question.contains("sale") ? new SeeSales() : new Help();  // otherwise
    }                                                  // end of choose

    public String reply(String question) throws IOException {  // question -> answer
        return switch (choose(question)) {             // which decision?
            case SeeStock v -> v.name() + ": left " + quantity(v.name());  // the stock
            // the sales
            case SeeSales v -> "Total: " + store.analyze().getTotal() + " DA";
            case Help a -> "Name a product, or ask for the sales.";  // some help
        };                                             // end of switch
    }                                                  // end of reply

    private int quantity(String name) {                // how many are left
        for (Product p : store.getProducts()) {        // each product
            if (p.getName().equals(name)) {            // the right one
                return p.getQuantity();                // its quantity
            }                                          // end of if
        }                                              // end of for
        return 0;                                      // missing
    }                                                  // end of quantity
}                                                      // end of class Assistant
