//! capture=clic:Buy,clic:Buy,clic:Buy
import java.awt.FlowLayout;                               // one after the other
import java.awt.event.*;                                  // ActionListener, ActionEvent
import javax.swing.*;                                     // the components

public class ButtonClick extends JFrame {                 // a window
    private int count = 0;                                // items in the cart
    private final JLabel text = new JLabel("Cart: 0");    // to change later: attribute

    ButtonClick() {                                       // I prepare it
        super("Cart");                                    // the title
        setLayout(new FlowLayout());                      // one after the other
        JButton b = new JButton("Buy");                   // the source of the event
        // I register a listener: anonymous class
        b.addActionListener(new ActionListener() {
            @Override                                     // I replace the inherited method
            public void actionPerformed(ActionEvent e) {  // called by Java at EACH click
                count++;                                  // one more
                text.setText("Cart: " + count);           // I update the screen
            }                                             // end of actionPerformed
        });                                               // end of the listener
        add(b);                                           // the button
        add(text);                                        // the text
        setSize(300, 100);                                // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);          // the cross stops everything
    }                                                     // end of ButtonClick

    public static void main(String[] args) {              // start
        SwingUtilities.invokeLater(() -> new ButtonClick().setVisible(true));  // I display
    }                                                     // end of main
}                                                         // end of class ButtonClick
