//! capture=clic:Blue
import java.awt.*;                                    // Color, FlowLayout
import java.awt.event.*;                              // ActionListener
import javax.swing.*;                                 // the components

public class E41 extends JFrame {                     // change the background colour
    E41() {                                           // I prepare the window
        super("Shop theme");                          // the title
        JPanel panel = new JPanel(new FlowLayout());  // the surface to colour
        ActionListener shared = e -> {                // one single listener for three buttons
            switch (e.getActionCommand()) {           // the text of the clicked button
                case "Pink" -> panel.setBackground(Color.PINK);  // first case
                case "Blue" -> panel.setBackground(new Color(0x9ec9f0));  // second case
                default -> panel.setBackground(Color.WHITE);  // all the others
            }                                         // end of switch
        };                                            // end of the listener
        for (String name : new String[] { "Pink", "Blue", "White" }) {  // three names
            JButton b = new JButton(name);            // one button per name
            b.addActionListener(shared);              // the same listener
            panel.add(b);                             // in the surface
        }                                             // end of for
        add(panel);                                   // in the centre of the window
        setSize(320, 110);                            // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);      // the cross stops everything
    }                                                 // end of E41

    public static void main(String[] args) {          // start
        SwingUtilities.invokeLater(() -> new E41().setVisible(true));  // I display
    }                                                 // end of main
}                                                     // end of class E41
