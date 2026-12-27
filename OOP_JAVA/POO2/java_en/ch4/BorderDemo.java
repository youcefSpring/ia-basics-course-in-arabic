//! capture=
import java.awt.BorderLayout;                             // five areas
import javax.swing.*;                                     // the components

public class BorderDemo extends JFrame {                  // a window
    BorderDemo() {                                        // I prepare it
        // the title; this layout is already there by default
        super("BorderLayout");
        add(new JButton("NORTH"), BorderLayout.NORTH);    // at the top
        add(new JButton("SOUTH"), BorderLayout.SOUTH);    // at the bottom
        add(new JButton("WEST"), BorderLayout.WEST);      // on the left
        add(new JButton("EAST"), BorderLayout.EAST);      // on the right
        add(new JButton("CENTER"), BorderLayout.CENTER);  // in the middle: takes the free space
        setSize(320, 170);                                // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);          // the cross stops everything
    }                                                     // end of BorderDemo

    public static void main(String[] args) {              // start
        SwingUtilities.invokeLater(() -> new BorderDemo().setVisible(true));  // I display
    }                                                     // end of main
}                                                         // end of class BorderDemo
