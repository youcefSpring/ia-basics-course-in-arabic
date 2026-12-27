//! capture=
import java.awt.GridLayout;                       // a table of equal boxes
import javax.swing.*;                             // the components

public class GridDemo extends JFrame {            // a window
    GridDemo() {                                  // I prepare it
        super("GridLayout");                      // the title
        // 2 rows, 3 columns, 5 pixels between the boxes
        setLayout(new GridLayout(2, 3, 5, 5));
        for (int i = 1; i <= 6; i++) {            // six boxes
            add(new JButton("" + i));             // filled from left to right
        }                                         // end of for
        setSize(320, 140);                        // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);  // the cross stops everything
    }                                             // end of GridDemo

    public static void main(String[] args) {      // start
        SwingUtilities.invokeLater(() -> new GridDemo().setVisible(true));  // I display
    }                                             // end of main
}                                                 // end of class GridDemo
