//! capture=
import javax.swing.*;                                // JFrame, JLabel...

public class FirstWindow extends JFrame {            // my class IS a window
    FirstWindow() {                                  // the constructor prepares the window
        setTitle("My shop");                         // the text of the title bar
        setSize(340, 150);                           // width, height in pixels
        setLocationRelativeTo(null);                 // in the middle of the screen
        setDefaultCloseOperation(EXIT_ON_CLOSE);     // the cross stops the program
        add(new JLabel("Welcome!", JLabel.CENTER));  // a text, centred
    }                                                // end of FirstWindow

    public static void main(String[] args) {         // start
        SwingUtilities.invokeLater(() -> new FirstWindow().setVisible(true));  // I display
    }                                                // end of main
}                                                    // end of class FirstWindow
