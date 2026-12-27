package shop.storage;                                     // keep the data

import shop.model.*;                                      // the products
import java.io.*;                                         // the streams
import java.util.ArrayList;                               // a list
import java.util.List;                                    // its contract

// signs the contract, with a text file
public class FileRepository implements Repository {
    private final File file;                              // where to write

    public FileRepository(String name) {                  // constructor
        this.file = new File(name);                       // the name of the file
    }                                                     // end of FileRepository

    @Override                                             // I replace the inherited method
    public List<Product> load() throws IOException {      // I warn
        List<Product> products = new ArrayList<>();       // empty at the start
        if (!file.exists()) {                             // first run
            return products;                              // nothing to read
        }                                                 // end of if
        // closes alone
        try (BufferedReader in = new BufferedReader(new FileReader(file))) {
            String line = in.readLine();                  // first line
            while (line != null) {                        // until the end
                // a wrong line does not block the others
                try {
                    products.add(toProduct(line));        // a line -> an object
                // wrong line
                } catch (IllegalArgumentException | ArrayIndexOutOfBoundsException e) {
                    System.err.println("Line ignored: " + line);  // we say so
                }                                         // end of catch
                line = in.readLine();                     // next line
            }                                             // end of while
        }                                                 // end of try
        return products;                                  // the full list
    }                                                     // end of load

    private Product toProduct(String line) {              // simple;Bag;3500;4 -> object
        String[] m = line.split(";");                     // four parts
        int price = Integer.parseInt(m[2]);               // text -> integer
        int quantity = Integer.parseInt(m[3]);            // text -> integer
        if (m[0].equals("sale")) {                        // which kind?
            return new SaleProduct(m[1], price, quantity);  // on sale
        }                                                 // end of if
        return new SimpleProduct(m[1], price, quantity);  // normal
    }                                                     // end of toProduct

    @Override                                             // I replace the inherited method
    public void save(List<Product> products) throws IOException {  // I warn
        try (PrintWriter out = new PrintWriter(new FileWriter(file))) {  // erases and rewrites
            for (Product p : products) {                  // each product
                out.println(p.toLine());                  // one line
            }                                             // end of for
        }                                                 // end of try
    }                                                     // end of save
}                                                         // end of class FileRepository
