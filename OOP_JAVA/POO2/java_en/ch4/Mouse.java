//! capture=souris:120:40
import java.awt.event.*;                              // MouseAdapter, MouseEvent
import javax.swing.*;                                 // the components

public class Mouse extends JFrame {                   // a window
    Mouse() {                                         // I prepare it
        super("Click in the area");                   // the title
        JLabel text = new JLabel("...");              // the answer
        JPanel area = new JPanel();                   // an empty surface
        area.add(text);                               // the text inside
        // adapter: I write only what I need
        area.addMouseListener(new MouseAdapter() {
            @Override                                 // I replace the inherited method
            public void mouseClicked(MouseEvent e) {  // a mouse click
                text.setText("x = " + e.getX() + ", y = " + e.getY());  // the place
            }                                         // end of mouseClicked
        });                                           // end of the listener
        add(area);                                    // in the centre
        setSize(300, 110);                            // the size
        setDefaultCloseOperation(EXIT_ON_CLOSE);      // the cross stops everything
    }                                                 // end of Mouse

    public static void main(String[] args) {          // start
        SwingUtilities.invokeLater(() -> new Mouse().setVisible(true));  // I display
    }                                                 // end of main
}                                                     // end of class Mouse
