//! capture=
import java.awt.FlowLayout;                       // one after the other
import javax.swing.*;                             // the components

public class FlowDemo extends JFrame {            // a window
    FlowDemo() {                                  // I prepare it
        super("FlowLayout");                      // the title
        setLayout(new FlowLayout());              // like the words of a sentence
        for (int i = 1; i <= 5; i++) {            // five times
            add(new JButton("Button " + i));      // one button after the other
        }                                         // end of for
        // too narrow for 5: the rest goes to the next line
        setSize(320, 140);
        setDefaultCloseOperation(EXIT_ON_CLOSE);  // the cross stops everything
    }                                             // end of FlowDemo

    public static void main(String[] args) {      // start
        SwingUtilities.invokeLater(() -> new FlowDemo().setVisible(true));  // I display
    }                                             // end of main
}                                                 // end of class FlowDemo
