//! capture=texte:0:1200,texte:1:3,clic:Compute
import java.awt.*;                                      // the layouts, Color
import javax.swing.*;                                   // the components

public class Checkout extends JFrame {                  // a small complete application
    private final JTextField price = new JTextField();  // to read later
    private final JTextField quantity = new JTextField();  // to read later
    private final JLabel result = new JLabel(" ", JLabel.CENTER);  // to write later

    Checkout() {                                        // I prepare it
        super("Checkout");                              // the title
        JPanel fields = new JPanel(new GridLayout(2, 2, 5, 5));  // a grid
        fields.add(new JLabel("Price (DA)"));           // row 1
        fields.add(price);                              // row 1
        fields.add(new JLabel("Quantity"));             // row 2
        fields.add(quantity);                           // row 2
        JButton compute = new JButton("Compute");       // the button
        compute.addActionListener(e -> compute());      // on click: my method
        add(fields, BorderLayout.NORTH);                // at the top
        JPanel middle = new JPanel();                   // keeps the button at its normal size
        middle.add(compute);                            // the button inside
        add(middle, BorderLayout.CENTER);               // in the middle
        add(result, BorderLayout.SOUTH);                // at the bottom
        setSize(320, 170);                              // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);        // the cross stops everything
    }                                                   // end of Checkout

    private void compute() {                            // the work, separate from the window
        try {                                           // the customer can type anything
            int p = Integer.parseInt(price.getText().trim());  // text -> integer
            int q = Integer.parseInt(quantity.getText().trim());  // text -> integer
            result.setForeground(new Color(0x2e7d32));  // green
            result.setText("Total: " + p * q + " DA");  // the result
        } catch (NumberFormatException e) {             // chapter 2!
            result.setForeground(Color.RED);            // red
            result.setText("Type two numbers");         // a clear help
        }                                               // end of catch
    }                                                   // end of compute

    public static void main(String[] args) {            // start
        SwingUtilities.invokeLater(() -> new Checkout().setVisible(true));  // I display
    }                                                   // end of main
}                                                       // end of class Checkout
