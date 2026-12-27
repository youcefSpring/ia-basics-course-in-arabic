package shop.app;                                         // the start-up

import shop.error.SaleException;                          // our exception
import shop.model.*;                                      // the products
import shop.service.*;                                    // the rules, the analysis
import shop.storage.*;                                    // the files
import java.io.File;                                      // to delete
import java.io.IOException;                               // the disk error

public class Trials {                                     // checks everything, without a window
    public static void main(String[] args) throws IOException {  // start
        new File("test.csv").delete();                    // we start from zero
        new File("test_sales.csv").delete();              // same for the journal
        SalesJournal journal = new SalesJournal("test_sales.csv");  // the sales
        Store m = new Store(new FileRepository("test.csv"), journal);  // an empty store
        m.add(new SimpleProduct("Bag", 3500, 4));         // 4 bags
        m.add(new SaleProduct("Watch", 5000, 2));         // 2 watches on sale
        tryToSell(m, "Bag", 3);                           // possible
        tryToSell(m, "Watch", 1);                         // possible, with a discount
        tryToSell(m, "Bag", 2);                           // 1 is left
        tryToSell(m, "Bike", 1);                          // does not exist
        tryToSell(m, "Bag", -1);                          // absurd
        Analysis a = m.analyze();                         // the data science part
        // two figures
        System.out.println("Total " + a.getTotal() + ", average cart " + a.averageCart());
        System.out.println("Best product: " + a.best());  // the winner
        Assistant assistant = new Assistant(m);           // the shop agent
        // it looks in the stock
        System.out.println(assistant.reply("Is there a bag left?"));
        System.out.println(assistant.reply("How many sales?"));  // it reads the journal
        System.out.println(assistant.reply("Hello"));     // it explains
        // as after a restart
        Store reloaded = new Store(new FileRepository("test.csv"), journal);
        for (Product p : reloaded.getProducts()) {        // the reloaded stock
            System.out.println("Reloaded: " + p.toLine());  // must be up to date
        }                                                 // end of for
    }                                                     // end of main

    private static void tryToSell(Store m, String name, int n) throws IOException {  // a sale
        try {                                             // can be refused
            System.out.println(n + " x " + name + " = " + m.sell(name, n) + " DA");  // accepted
        } catch (SaleException e) {                       // refused
            System.out.println(n + " x " + name + ": " + e.getMessage());  // why
        }                                                 // end of catch
    }                                                     // end of tryToSell
}                                                         // end of class Trials
