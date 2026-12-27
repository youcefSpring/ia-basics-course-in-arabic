//! capture=texte:0:3,choix:1,clic:Express,clic:Compute
import java.awt.*;                                       // the layouts
import javax.swing.*;                                    // the components

public class Quote extends JFrame {                      // a window
    private final JTextField weight = new JTextField();  // to read later
    // the list
    private final JComboBox<String> city = new JComboBox<>(new String[] { "Alger", "Oran" });
    private final JCheckBox express = new JCheckBox("Express");  // an option
    private final JLabel result = new JLabel(" ", JLabel.CENTER);  // the answer

    Quote() {                                            // I prepare it
        super("Quote");                                  // the title
        JPanel fields = new JPanel(new GridLayout(3, 2, 5, 5));  // 3 rows, 2 columns
        fields.add(new JLabel("Weight (kg)"));           // row 1
        fields.add(weight);                              // row 1
        fields.add(new JLabel("City"));                  // row 2
        fields.add(city);                                // row 2
        fields.add(express);                             // row 3
        JButton button = new JButton("Compute");         // the button
        fields.add(button);                              // row 3
        button.addActionListener(e -> compute());        // on click: my method
        add(fields, BorderLayout.CENTER);                // in the middle
        add(result, BorderLayout.SOUTH);                 // at the bottom
        setSize(320, 170);                               // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);         // the cross stops everything
    }                                                    // end of Quote

    private void compute() {                             // the work
        try {                                            // the input may be wrong
            int p = Integer.parseInt(weight.getText().trim());  // text -> integer
            // depends on the city
            int price = 50 * p + (city.getSelectedItem().equals("Alger") ? 400 : 600);
            if (express.isSelected()) {                  // box checked?
                price = price + 300;                     // extra
            }                                            // end of if
            result.setText("Price: " + price + " DA");   // the answer
        } catch (NumberFormatException e) {              // not a number
            result.setText("Weight: type a number");     // some help
        }                                                // end of catch
    }                                                    // end of compute

    public static void main(String[] args) {             // start
        SwingUtilities.invokeLater(() -> new Quote().setVisible(true));  // I display
    }                                                    // end of main
}                                                        // end of class Quote
