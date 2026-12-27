//! capture=texte:0:Bag,texte:1:3500
import java.awt.*;                                // the layouts
import javax.swing.*;                             // the components

public class NestedPanels extends JFrame {        // a window
    NestedPanels() {                              // I prepare it
        super("New product");                     // the title
        JPanel fields = new JPanel(new GridLayout(2, 2, 5, 5));  // panel 1: a grid
        fields.add(new JLabel("Name"));           // row 1, column 1
        fields.add(new JTextField());             // row 1, column 2
        fields.add(new JLabel("Price"));          // row 2, column 1
        fields.add(new JTextField());             // row 2, column 2
        JPanel buttons = new JPanel(new FlowLayout(FlowLayout.RIGHT));  // panel 2: on the right
        buttons.add(new JButton("Cancel"));       // first button
        buttons.add(new JButton("Save"));         // second button
        add(fields, BorderLayout.CENTER);         // panel 1 in the middle
        add(buttons, BorderLayout.SOUTH);         // panel 2 at the bottom
        setSize(330, 150);                        // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);  // the cross stops everything
    }                                             // end of NestedPanels

    public static void main(String[] args) {      // start
        // I display
        SwingUtilities.invokeLater(() -> new NestedPanels().setVisible(true));
    }                                             // end of main
}                                                 // end of class NestedPanels
