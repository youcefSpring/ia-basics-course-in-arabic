package shop.ui;                                          // the screen

import shop.error.SaleException;                          // our exception
import shop.model.*;                                      // the products
import shop.service.*;                                    // the rules, the analysis
import shop.storage.*;                                    // the files
import java.awt.*;                                        // the layouts
import java.io.IOException;                               // the disk error
import javax.swing.*;                                     // the components

public class ShopWindow extends JFrame {                  // the main window
    private final Store store;                            // it computes nothing: it asks
    private final JTextArea list = new JTextArea();       // the displayed stock
    private final JComboBox<String> choice = new JComboBox<>();  // which product
    private final JTextField quantity = new JTextField("1", 4);  // how many
    private final JLabel message = new JLabel(" ", JLabel.CENTER);  // the answer

    public ShopWindow() throws IOException {              // I prepare it
        super("My shop");                                 // the title
        // reads the file
        store = new Store(new FileRepository("stock.csv"), new SalesJournal("sales.csv"));
        if (store.getProducts().isEmpty()) {              // first run
            store.add(new SimpleProduct("Bag", 3500, 4));  // an example
            store.add(new SaleProduct("Watch", 5000, 2));  // another one
        }                                                 // end of if
        for (Product p : store.getProducts()) {           // fills the list
            choice.addItem(p.getName());                  // one name per line
        }                                                 // end of for
        list.setEditable(false);                          // read only
        list.setFont(new Font(Font.MONOSPACED, Font.PLAIN, 13));  // letters of equal width
        JButton sell = new JButton("Sell");               // the button
        sell.addActionListener(e -> sell());              // on click: my method
        JButton analysis = new JButton("Analysis");       // the second button
        analysis.addActionListener(e -> analyze());       // on click: the figures
        JPanel bottom = new JPanel();                     // the bottom row
        bottom.add(choice);                               // the product
        bottom.add(quantity);                             // the quantity
        bottom.add(sell);                                 // the action
        bottom.add(analysis);                             // the figures
        add(message, BorderLayout.NORTH);                 // at the top
        add(new JScrollPane(list), BorderLayout.CENTER);  // in the middle
        add(bottom, BorderLayout.SOUTH);                  // at the bottom
        display();                                        // the starting stock
        setSize(460, 220);                                // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);          // the cross stops everything
    }                                                     // end of ShopWindow

    private void display() {                              // redraws the stock
        // the headings
        list.setText(String.format("%-10s %8s %6s%n", "Product", "Price", "Stock"));
        for (Product p : store.getProducts()) {           // each product
            // we prepare the line
            String name = p.getName();                    // the name
            // one line
            list.append(String.format("%-10s %8d %6d%n", name, p.netPrice(), p.getQuantity()));
        }                                                 // end of for
    }                                                     // end of display

    private void sell() {                                 // answer to the click
        try {                                             // three possible errors
            int n = Integer.parseInt(quantity.getText().trim());  // text -> integer
            // the store decides
            int total = store.sell((String) choice.getSelectedItem(), n);
            message.setText("Sold: " + total + " DA");    // success
            display();                                    // the stock has changed
        } catch (NumberFormatException e) {               // not a number
            message.setText("Quantity: type a number");   // help 1
        } catch (SaleException e) {                       // refusal by the store
            message.setText(e.getMessage());              // help 2
        } catch (IOException e) {                         // the disk
            message.setText("The file cannot be saved");  // help 3
        }                                                 // end of catch
    }                                                     // end of sell

    private void analyze() {                              // answer to the second click
        try {                                             // the journal may be unreadable
            Analysis a = store.analyze();                 // the store computes
            // two figures
            String figures = "Total " + a.getTotal() + " DA, mean " + a.averageCart() + " DA";
            message.setText(figures + ", best: " + a.best());  // and the winner
        } catch (IOException e) {                         // the disk
            message.setText("Journal unreadable");        // help
        }                                                 // end of catch
    }                                                     // end of analyze

    public static void main(String[] args) {              // start
        SwingUtilities.invokeLater(() -> {                // on the screen worker
            try {                                         // the file may be unreadable
                new ShopWindow().setVisible(true);        // I display
            } catch (IOException e) {                     // we say it in a small window
                // message
                JOptionPane.showMessageDialog(null, "File unreadable: " + e.getMessage());
            }                                             // end of catch
        });                                               // end of the listener
    }                                                     // end of main
}                                                         // end of class ShopWindow
